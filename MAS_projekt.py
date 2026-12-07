"""
MAS1 Projekt - Analýza komplexní sítě (Facebook Large Page-Page Network)
Předmět: MAS1 (Metody analýzy sítí)

Tento skript provádí kompletní analýzu sítě podle zadání:
  2.a) Základní strukturální vlastnosti:
       - Počet vrcholů, hran, hustota sítě H
       - Průměrný stupeň <d>, maximální stupeň, distribuce stupňů (histogram + CCDF s MLE/KS)
       - Centrality (Degree, Betweenness, Closeness, Eigenvector, PageRank)
       - Shlukovací koeficient (C^(2), tranzitivita C^(1)) a shlukovací efekt C(d) vůči d
       - Souvislost (komponenty, obří komponenta, odhad L a D)
       - Vizualizace jádra sítě se zvýrazněním center/hubů
  2.b) Komunitní struktura (2 algoritmy: Louvain a Label Propagation):
       - Počet komunit, min/max/průměrná velikost, modularita Q
       - Distribuce velikostí komunit
       - Vizualizace komunitní struktury jádra i celé sítě
  2.c) Export do formátu GEXF pro Gephi
  2.d) Generování textového a markdown souhrnu výsledků pro závěrečnou zprávu (PDF)
"""

import os
import sys
import time
import random
import argparse
from typing import Dict, List, Tuple, Any

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import networkx as nx
from scipy.special import zeta
from scipy.stats import poisson


def fmt_int(n: int) -> str:
    return f"{int(n):,}".replace(",", "\u00a0")


def fmt_dec(val: float, digits: int = 2) -> str:
    return f"{val:.{digits}f}".replace(".", ",")


def fmt_dec_tex(val: float, digits: int = 2) -> str:
    return f"{val:.{digits}f}".replace(".", "{,}")


def cz_float_fmt(digits: int) -> FuncFormatter:
    return FuncFormatter(lambda v, _: fmt_dec(v, digits))


def cz_int_fmt() -> FuncFormatter:
    return FuncFormatter(lambda v, _: fmt_int(int(round(v))))


def cz_nodes(n: int) -> str:
    n_int = int(n)
    if n_int == 1:
        return f"{fmt_int(n_int)} uzel"
    if 2 <= n_int <= 4:
        return f"{fmt_int(n_int)} uzly"
    return f"{fmt_int(n_int)} uzlů"


def setup_matplotlib():
    """Nastaví styl grafů pro čistý akademický výstup."""
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    plt.rcParams.update({
        'font.size': 11,
        'axes.labelsize': 12,
        'axes.titlesize': 14,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'figure.titlesize': 16,
        'figure.dpi': 300,
        'savefig.dpi': 300,
        'savefig.bbox': 'tight'
    })


def load_network_data(data_dir: str) -> Tuple[nx.Graph, pd.DataFrame]:
    """
    Načte hrany a metadata uzlů ze zadaného adresáře.
    Odstraní případné self-loops pro zachování čistého neorientovaného grafu.
    """
    edges_path = os.path.join(data_dir, "musae_facebook_edges.csv")
    target_path = os.path.join(data_dir, "musae_facebook_target.csv")

    if not os.path.exists(edges_path):
        raise FileNotFoundError(f"Soubor s hranami nenalezen: {edges_path}")
    if not os.path.exists(target_path):
        raise FileNotFoundError(f"Soubor s metadaty nenalezen: {target_path}")

    print(f"[*] Načítám metadata uzlů z: {target_path}")
    df_target = pd.read_csv(target_path)
    # Mapování podle id uzlu
    df_target = df_target.set_index('id')

    print(f"[*] Načítám hrany sítě z: {edges_path}")
    df_edges = pd.read_csv(edges_path)
    
    G = nx.from_pandas_edgelist(df_edges, source='id_1', target='id_2')

    # Přidání uzlů, které by případně neměly žádnou hranu
    all_node_ids = set(df_target.index)
    missing_nodes = all_node_ids - set(G.nodes())
    if missing_nodes:
        G.add_nodes_from(missing_nodes)

    # Přiřazení atributů uzlům
    attrs = df_target[['page_name', 'page_type', 'facebook_id']].to_dict(orient='index')
    nx.set_node_attributes(G, attrs)

    # Kontrola a odstranění smyček (self-loops)
    selfloops = list(nx.selfloop_edges(G))
    if selfloops:
        print(f"[*] Odstraněno {len(selfloops)} smyček (self-loops) pro zajištění korektnosti analýzy.")
        G.remove_edges_from(selfloops)

    print(f"[+] Síť úspěšně načtena: {G.number_of_nodes()} vrcholů, {G.number_of_edges()} hran.")
    return G, df_target


def analyze_basic_properties(G: nx.Graph, output_dir: str) -> Dict[str, Any]:
    """
    Analyzuje základní globální a lokální vlastnosti sítě:
    - počet vrcholů, počet hran, hustota H
    - průměrný stupeň <d>, maximální stupeň, medián stupně
    - odhad mocninného rozdělení přes CCDF (diskrétní MLE) a KS test dobré shody vs. Poisson
    - vykreslí histogram stupňů a log-log CCDF
    """
    print("\n" + "="*60)
    print(" 1. ZÁKLADNÍ STRUKTURÁLNÍ VLASTNOSTI SÍTĚ")
    print("="*60)

    n_nodes = G.number_of_nodes()
    n_edges = G.number_of_edges()
    density = nx.density(G)

    degrees = dict(G.degree())
    deg_values = list(degrees.values())
    deg_arr = np.array(deg_values, dtype=int)
    avg_degree = float(np.mean(deg_arr))
    std_degree = float(np.std(deg_arr))
    min_degree = int(np.min(deg_arr))
    max_degree = int(np.max(deg_arr))
    median_degree = float(np.median(deg_arr))

    # Empirická distribuce a CCDF F(d) = P(D >= d)
    deg_counts = pd.Series(deg_values).value_counts().sort_index()
    deg_d = deg_counts.index.values.astype(int)
    emp_cdf_all = np.cumsum(deg_counts.values) / n_nodes
    emp_ccdf_all = np.cumsum(deg_counts.values[::-1])[::-1] / n_nodes

    # Diskrétní MLE odhad mocninného rozdělení + výběr d_min pomocí Kolmogorovova-Smirnovova testu
    best_fit = None
    for xmin in range(2, 101):
        tail = deg_arr[deg_arr >= xmin]
        if len(tail) < 50:
            break
        alpha_mle = 1.0 + len(tail) / float(np.sum(np.log(tail / (xmin - 0.5))))
        uniq_t, cnt_t = np.unique(tail, return_counts=True)
        emp_ccdf_t = np.cumsum(cnt_t[::-1])[::-1] / len(tail)
        theo_ccdf_t = zeta(alpha_mle, uniq_t) / zeta(alpha_mle, xmin)
        ks_d = float(np.max(np.abs(emp_ccdf_t - theo_ccdf_t)))
        if best_fit is None or ks_d < best_fit[0]:
            best_fit = (ks_d, xmin, alpha_mle, int(len(tail)))

    best_ks, best_xmin, best_alpha, best_tail_n = best_fit
    poisson_ks = float(np.max(np.abs(emp_cdf_all - poisson.cdf(deg_d, avg_degree))))

    print(f"Počet vrcholů (|V|):            {n_nodes:,}")
    print(f"Počet hran (|E|):               {n_edges:,}")
    print(f"Hustota sítě (H):               {density:.6f}")
    print(f"Průměrný stupeň (<d>):          {avg_degree:.2f} ± {std_degree:.2f}")
    print(f"Medián stupně (d_med):          {median_degree:.1f}")
    print(f"Minimální stupeň (d_min):       {min_degree}")
    print(f"Maximální stupeň (d_max / hub): {max_degree}")
    print(f"Mocninný odhad (CCDF + MLE):    alpha = {best_alpha:.4f}, d_min = {best_xmin} (n = {best_tail_n:,}), KS D = {best_ks:.4f}")
    print(f"Srovnání s Poissonem (KS D):    {poisson_ks:.4f}")

    # Vykreslení distribuce stupňů a CCDF
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Logaritmicky přihrádkovaný histogram (rovnoměrně rozložený přes všechny dekády od 1 do 709)
    bins = np.geomspace(1, max_degree, 32)
    ax1.hist(deg_values, bins=bins, color='#1f77b4', edgecolor='black', alpha=0.75, rwidth=0.88)
    ax1.set_xscale('log')
    ax1.axvline(avg_degree, color='red', linestyle='--', linewidth=1.8, label=f'Průměr <d> ({fmt_dec(avg_degree, 1)})')
    ax1.axvline(median_degree, color='green', linestyle=':', linewidth=1.8, label=f'Medián ({fmt_dec(median_degree, 1)})')
    ax1.set_title("Histogram stupňů")
    ax1.set_xlabel("Stupeň vrcholu d (log měřítko)")
    ax1.set_ylabel("Počet vrcholů")
    ax1.yaxis.set_major_formatter(cz_int_fmt())
    ax1.legend()
    ax1.grid(True, which="both", ls="--", alpha=0.4)

    # Log-Log doplňková distribuční funkce CCDF F(d) = P(D >= d)
    tail_mask = deg_d >= best_xmin
    tail_d = deg_d[tail_mask]
    ccdf_at_xmin = emp_ccdf_all[tail_mask][0]
    theo_ccdf_scaled = ccdf_at_xmin * (zeta(best_alpha, tail_d) / zeta(best_alpha, best_xmin))

    ax2.scatter(deg_d, emp_ccdf_all, color='#d62728', alpha=0.6, s=22, edgecolors='none', label='Empirická CCDF F(d)')
    ax2.plot(tail_d, theo_ccdf_scaled, color='black', linestyle='--', linewidth=2,
             label=rf'Mocninný odhad (MLE): $\alpha = {fmt_dec_tex(best_alpha, 2)}$, $D_{{KS}} = {fmt_dec_tex(best_ks, 4)}$')
    ax2.axvline(best_xmin, color='#4a5568', linestyle=':', linewidth=1.5,
                label=rf'Práh $d_0 = {best_xmin}$ ({fmt_int(best_tail_n)} uzlů)')
    ax2.set_xscale('log')
    ax2.set_yscale('log')
    ax2.set_title(f"CCDF (log-log, α = {fmt_dec(best_alpha, 2)})")
    ax2.set_xlabel("Stupeň vrcholu d (log)")
    ax2.set_ylabel("CCDF F(d) = P(D ≥ d) (log)")
    ax2.grid(True, which="both", ls="--", alpha=0.4)
    ax2.legend()

    plt.tight_layout()
    chart_path = os.path.join(output_dir, "1_distribuce_stupnu.png")
    plt.savefig(chart_path)
    plt.close()
    print(f"[+] Graf distribuce stupňů uložen do: {chart_path}")

    return {
        "n_nodes": n_nodes,
        "n_edges": n_edges,
        "density": density,
        "avg_degree": avg_degree,
        "std_degree": std_degree,
        "median_degree": median_degree,
        "min_degree": min_degree,
        "max_degree": max_degree,
        "power_law_alpha": float(best_alpha),
        "power_law_xmin": int(best_xmin),
        "power_law_tail_n": int(best_tail_n),
        "power_law_ks": float(best_ks),
        "poisson_ks": float(poisson_ks),
        "degrees": degrees
    }


def analyze_connectivity(G: nx.Graph, output_dir: str, sample_size: int = 150) -> Dict[str, Any]:
    """
    Analyzuje souvislost sítě, komponenty a odhaduje průměrnou délku cesty.
    """
    print("\n" + "="*60)
    print(" 2. ANALÝZA SOUVISLOSTI A VZDÁLENOSTÍ")
    print("="*60)

    components = sorted(nx.connected_components(G), key=len, reverse=True)
    n_components = len(components)
    comp_sizes = [len(c) for c in components]
    largest_size = comp_sizes[0]
    largest_ratio = (largest_size / G.number_of_nodes()) * 100

    print(f"Počet souvislých komponent:                 {n_components}")
    print(f"Velikost obří komponenty (Giant Component): {largest_size:,} ({largest_ratio:.2f} % sítě)")

    # Odhad průměrné délky nejkratší cesty a efektivního průměru pomocí vzorkování
    print(f"[*] Odhaduji průměrnou vzdálenost L a průměr sítě D pomocí {sample_size} náhodných uzlů...")
    rng = random.Random(42)
    sample_nodes = rng.sample(list(G.nodes()), min(sample_size, G.number_of_nodes()))
    
    path_lengths = []
    max_distances = []
    for node in sample_nodes:
        lengths = nx.single_source_shortest_path_length(G, node)
        dists = [d for target, d in lengths.items() if target != node]
        if dists:
            path_lengths.extend(dists)
            max_distances.append(max(dists))

    avg_path_length_est = float(np.mean(path_lengths)) if path_lengths else 0.0
    approx_diameter = int(max(max_distances)) if max_distances else 0

    print(f"Odhad průměrné vzdálenosti (L):             {avg_path_length_est:.2f}")
    print(f"Odhad průměru sítě (D):                     {approx_diameter}")

    # Graf velikosti komponent (pokud je jich více, jinak zpráva)
    if n_components > 1:
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.hist(comp_sizes[1:], bins=30, color='#2ca02c', edgecolor='black', alpha=0.7)
        ax.set_title("Distribuce velikostí menších komponent (mimo LCC)")
        ax.set_xlabel("Velikost komponenty")
        ax.set_ylabel("Počet")
        plt.tight_layout()
        chart_path = os.path.join(output_dir, "2_komponenty_distribuce.png")
        plt.savefig(chart_path)
        plt.close()
    else:
        print("    (Síť tvoří jedinou obří souvislou komponentu - 100 % uzlů je propojeno.)")

    return {
        "n_components": n_components,
        "comp_sizes": comp_sizes,
        "largest_component_size": largest_size,
        "avg_path_length_est": avg_path_length_est,
        "approx_diameter": approx_diameter
    }


def analyze_clustering(G: nx.Graph, output_dir: str) -> Dict[str, Any]:
    """
    Analyzuje shlukovací koeficient C^(2), tranzitivitu C^(1) a shlukovací efekt C(d) vůči stupni d.
    """
    print("\n" + "="*60)
    print(" 3. SHLUKOVACÍ KOEFICIENT A SHLUKOVACÍ EFEKT")
    print("="*60)

    t0 = time.time()
    avg_cc = nx.average_clustering(G)
    transitivity = nx.transitivity(G)
    print(f"Průměrný shlukovací koeficient C^(2):          {avg_cc:.4f} (spočteno za {time.time()-t0:.2f} s)")
    print(f"Globální shlukovací koef. / tranzitivita C^(1): {transitivity:.4f}")

    # Výpočet lokálního shlukovacího koeficientu pro všechny uzly
    clustering_dict = nx.clustering(G)
    degrees_dict = dict(G.degree())

    # Agregace průměrného CC pro každý stupeň d (shlukovací efekt)
    degree_to_cc: Dict[int, List[float]] = {}
    for node, deg in degrees_dict.items():
        if deg > 1:  # Vrcholy se stupněm <= 1 mají CC definovaný jako 0
            degree_to_cc.setdefault(deg, []).append(clustering_dict[node])

    deg_d = sorted(degree_to_cc.keys())
    avg_cc_d = [np.mean(degree_to_cc[d]) for d in deg_d]
    counts_d = [len(degree_to_cc[d]) for d in deg_d]

    deg_arr = np.array(deg_d)
    cc_arr = np.array(avg_cc_d)
    mask_ge10 = np.array(counts_d) >= 10
    mask_lt10 = ~mask_ge10

    # Vykreslení shlukovacího efektu (s rozlišením stupňů s >= 10 vs. < 10 uzly)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    s_cc = pd.Series(avg_cc_d, index=deg_d)
    trend_cc = s_cc.rolling(window=9, min_periods=1, center=True).mean()

    # Lineární graf: scatter bodů s rozlišením četnosti a vyhlazenou trendovou křivkou
    ax1.scatter(deg_arr[mask_lt10], cc_arr[mask_lt10], color='#b8a9c9', alpha=0.60, s=22, edgecolors='none', label='Průměr z < 10 uzlů')
    ax1.scatter(deg_arr[mask_ge10], cc_arr[mask_ge10], color='#6a1b9a', alpha=0.80, s=26, edgecolors='none', label='Průměr z ≥ 10 uzlů')
    ax1.plot(deg_d, trend_cc, color='#38006b', linewidth=2.2, label='Vyhlazený trend (klouzavý průměr)')
    ax1.axhline(avg_cc, color='red', linestyle='--', linewidth=1.6, label=rf'Průměrný CC $C^{{(2)}}$ ({fmt_dec(avg_cc, 4)})')
    ax1.set_title("Lineární měřítko")
    ax1.set_xlabel("Stupeň vrcholu d")
    ax1.set_ylabel("Průměrný shlukovací koeficient C(d)")
    ax1.yaxis.set_major_formatter(cz_float_fmt(1))
    ax1.legend()
    ax1.grid(True, ls="--", alpha=0.4)

    # Semilog-x graf: přehledný pokles C(d) od malých stupňů k velkým hubům
    ax2.scatter(deg_arr[mask_lt10], cc_arr[mask_lt10], color='#b8a9c9', alpha=0.60, s=22, edgecolors='none', label='Průměr z < 10 uzlů')
    ax2.scatter(deg_arr[mask_ge10], cc_arr[mask_ge10], color='#6a1b9a', alpha=0.80, s=26, edgecolors='none', label='Průměr z ≥ 10 uzlů')
    ax2.plot(deg_d, trend_cc, color='#38006b', linewidth=2.2, label='Vyhlazený trend (klouzavý průměr)')
    ax2.axhline(avg_cc, color='red', linestyle='--', linewidth=1.6, label=rf'Průměrný CC $C^{{(2)}}$ ({fmt_dec(avg_cc, 4)})')
    ax2.set_xscale('log')
    ax2.set_ylim(-0.02, 1.02)
    ax2.set_title("Logaritmická osa x")
    ax2.set_xlabel("Stupeň vrcholu d (log)")
    ax2.set_ylabel("Průměrný shlukovací koeficient C(d)")
    ax2.yaxis.set_major_formatter(cz_float_fmt(1))
    ax2.grid(True, which="both", ls="--", alpha=0.4)
    ax2.legend()

    plt.tight_layout()
    chart_path = os.path.join(output_dir, "3_shlukovaci_efekt.png")
    plt.savefig(chart_path)
    plt.close()
    print(f"[+] Graf shlukovacího efektu uložen do: {chart_path}")

    return {
        "avg_cc": avg_cc,
        "transitivity": transitivity,
        "clustering_dict": clustering_dict,
        "degree_to_cc": {d: float(np.mean(v)) for d, v in degree_to_cc.items()}
    }


def analyze_centralities(G: nx.Graph, df_target: pd.DataFrame, output_dir: str, 
                         sample_bc: int = 250, sample_cc: int = 150) -> Dict[str, Any]:
    """
    Vypočte a porovná klíčové míry centralit:
    - Degree Centrality (přesně)
    - PageRank (přesně)
    - Eigenvector Centrality (přesně, pro export GEXF)
    - Betweenness Centrality (odhad ze vzorku náhodných zdrojových uzlů / pivotů)
    - Closeness Centrality (odhad ze vzorku náhodných zdrojových uzlů / pivotů)
    Vypíše tabulku TOP 10 entit pro každou metriku.
    """
    print("\n" + "="*60)
    print(" 4. ANALÝZA CENTRALIT (DEGREE, BETWEENNESS, CLOSENESS, EIGENVECTOR, PAGERANK)")
    print("="*60)

    # 1. Degree Centrality
    t0 = time.time()
    deg_cent = nx.degree_centrality(G)
    print(f"[*] Degree Centrality hotova za {time.time()-t0:.2f} s")

    # 2. PageRank
    t0 = time.time()
    pagerank_cent = nx.pagerank(G, alpha=0.85, max_iter=200)
    print(f"[*] PageRank hotov za {time.time()-t0:.2f} s")

    # 3. Eigenvector Centrality
    t0 = time.time()
    try:
        eigen_cent = nx.eigenvector_centrality(G, max_iter=600, tol=1e-05)
    except Exception as e:
        print(f"[!] Eigenvector centrality nedokonvergovala přesně, používám PageRank jako aproximaci spektra: {e}")
        eigen_cent = pagerank_cent
    print(f"[*] Eigenvector Centrality hotova za {time.time()-t0:.2f} s")

    # 4. Betweenness Centrality (se vzorkováním k uzlů pro rychlý a reprezentativní výpočet)
    t0 = time.time()
    print(f"[*] Vypočítávám Betweenness Centrality (aproximace se vzorkem {sample_bc} pivotů)...")
    between_cent = nx.betweenness_centrality(G, k=sample_bc, seed=42, normalized=True)
    bc_zero_count = sum(1 for v in between_cent.values() if v == 0.0)
    bc_zero_pct = (bc_zero_count / G.number_of_nodes()) * 100.0
    print(f"[*] Betweenness Centrality hotova za {time.time()-t0:.2f} s")
    print(f"[*] Uzly s nulovou Betweenness (ve vzorku): {bc_zero_count:,} ({bc_zero_pct:.2f} %)")

    # 5. Closeness Centrality (odhad ze vzorku náhodných zdrojových uzlů pro celou síť)
    t0 = time.time()
    print(f"[*] Odhaduji Closeness Centrality pro všechny uzly (vzorek {sample_cc} zdrojových uzlů)...")
    rng = random.Random(42)
    sample_nodes = rng.sample(list(G.nodes()), sample_cc)
    n = G.number_of_nodes()
    dist_sum = {node: 0 for node in G.nodes()}
    for s in sample_nodes:
        lengths = nx.single_source_shortest_path_length(G, s)
        for node, d in lengths.items():
            dist_sum[node] += d

    closeness_cent = {}
    for node in G.nodes():
        if dist_sum[node] > 0:
            avg_dist = dist_sum[node] / sample_cc
            closeness_cent[node] = 1.0 / avg_dist
        else:
            closeness_cent[node] = 0.0
    print(f"[*] Closeness Centrality hotova za {time.time()-t0:.2f} s")

    # Pomocná funkce pro extrakci top uzlů s metadaty
    def get_top_table(centrality_dict: Dict[int, float], top_n: int = 10) -> pd.DataFrame:
        sorted_nodes = sorted(centrality_dict.items(), key=lambda x: x[1], reverse=True)[:top_n]
        rows = []
        for rank, (node_id, score) in enumerate(sorted_nodes, 1):
            name = df_target.loc[node_id, 'page_name'] if node_id in df_target.index else f"Uzel {node_id}"
            cat = df_target.loc[node_id, 'page_type'] if node_id in df_target.index else "N/A"
            deg = G.degree(node_id)
            rows.append({
                "Pořadí": rank,
                "ID": node_id,
                "Název stránky": name,
                "Kategorie": cat,
                "Stupeň": deg,
                "Skóre": round(score, 6)
            })
        return pd.DataFrame(rows)

    top_deg = get_top_table(deg_cent, 10)
    top_pr = get_top_table(pagerank_cent, 10)
    top_bc = get_top_table(between_cent, 10)
    top_cc = get_top_table(closeness_cent, 10)
    top_ec = get_top_table(eigen_cent, 10)

    print("\n--- TOP 10 DEGREE CENTRALITY (Nejpropojenější uzly) ---")
    print(top_deg.to_string(index=False))

    print("\n--- TOP 10 BETWEENNESS CENTRALITY (Klíčové mosty a uzly toku informací) ---")
    print(top_bc.to_string(index=False))

    print("\n--- TOP 10 CLOSENESS CENTRALITY (Nejkratší průměrná vzdálenost ke všem) ---")
    print(top_cc.to_string(index=False))

    print("\n--- TOP 10 PAGERANK (Globální autority a vlivné uzly) ---")
    print(top_pr.to_string(index=False))

    # Vykreslení distribucí centralit
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    axes[0, 0].hist(list(deg_cent.values()), bins=50, color='#1f77b4', log=True, edgecolor='black', alpha=0.7)
    axes[0, 0].set_title("Degree Centrality (log četnost)")
    axes[0, 0].set_xlabel("Hodnota centrality")
    axes[0, 0].set_ylabel("Počet vrcholů")
    axes[0, 0].xaxis.set_major_formatter(cz_float_fmt(3))

    axes[0, 1].hist(list(pagerank_cent.values()), bins=50, color='#ff7f0e', log=True, edgecolor='black', alpha=0.7)
    axes[0, 1].set_title("PageRank (log četnost)")
    axes[0, 1].set_xlabel("Hodnota centrality")
    axes[0, 1].xaxis.set_major_formatter(cz_float_fmt(4))

    axes[1, 0].hist(list(between_cent.values()), bins=50, color='#2ca02c', log=True, edgecolor='black', alpha=0.7)
    axes[1, 0].set_title("Betweenness Centrality (log četnost)")
    axes[1, 0].set_xlabel("Hodnota centrality")
    axes[1, 0].set_ylabel("Počet vrcholů")
    axes[1, 0].xaxis.set_major_formatter(cz_float_fmt(2))
    axes[1, 0].text(
        0.97, 0.93,
        f"BC = 0: {fmt_int(bc_zero_count)} uzlů ({fmt_dec(bc_zero_pct, 1)} %)",
        transform=axes[1, 0].transAxes,
        ha='right', va='top', fontsize=10,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.92, edgecolor='#cbd5e0')
    )

    axes[1, 1].hist(list(closeness_cent.values()), bins=50, color='#d62728', edgecolor='black', alpha=0.7)
    axes[1, 1].set_title("Closeness Centrality (četnost)")
    axes[1, 1].set_xlabel("Hodnota centrality")
    axes[1, 1].xaxis.set_major_formatter(cz_float_fmt(2))
    axes[1, 1].yaxis.set_major_formatter(cz_int_fmt())

    plt.tight_layout()
    chart_path = os.path.join(output_dir, "4_distribuce_centralit.png")
    plt.savefig(chart_path)
    plt.close()
    print(f"[+] Grafy distribucí centralit uloženy do: {chart_path}")

    return {
        "deg_cent": deg_cent,
        "pagerank_cent": pagerank_cent,
        "between_cent": between_cent,
        "closeness_cent": closeness_cent,
        "eigen_cent": eigen_cent,
        "top_deg": top_deg,
        "top_pr": top_pr,
        "top_bc": top_bc,
        "top_cc": top_cc,
        "top_ec": top_ec,
        "bc_zero_count": int(bc_zero_count),
        "bc_zero_pct": float(bc_zero_pct)
    }


def relax_nodes(pos: Dict[Any, np.ndarray], min_dist: float = 0.11, 
                iterations: int = 120, damping: float = 0.95) -> Dict[Any, np.ndarray]:
    """
    Vektorově optimalizovaná silová relaxace pro zamezení překryvu uzlů (anti-collision)
    při současném zachování globální topologie a proporcí grafu.
    """
    nodes = list(pos.keys())
    if len(nodes) <= 1:
        return pos

    coords = np.array([pos[n] for n in nodes], dtype=float)
    n = len(nodes)
    step = 0.2

    for _ in range(iterations):
        # Vzdálenosti mezi všemi dvojicemi uzlů (n x n)
        diff = coords[:, np.newaxis, :] - coords[np.newaxis, :, :]
        dists = np.hypot(diff[:, :, 0], diff[:, :, 1])
        np.fill_diagonal(dists, 1e9)

        mask = (dists < min_dist) & (dists > 1e-6)
        if not np.any(mask):
            break

        forces = np.zeros_like(coords)
        for i in range(n):
            close_idx = np.where(mask[i])[0]
            if len(close_idx) > 0:
                d = dists[i, close_idx, np.newaxis]
                dvec = diff[i, close_idx] / d
                overlap = min_dist - d
                forces[i] += np.sum(dvec * overlap, axis=0)

        coords += forces * step
        step *= damping

    # Centrování a normalizace rozsahu
    center = np.mean(coords, axis=0)
    coords = coords - center
    span = max(coords[:, 0].max() - coords[:, 0].min(), coords[:, 1].max() - coords[:, 1].min())
    if span > 0:
        coords = coords / (span / 2.0)

    return {nodes[i]: coords[i] for i in range(n)}


def smart_place_labels(ax: plt.Axes, pos: Dict[Any, np.ndarray], labels: Dict[Any, str], 
                       fontsize: float = 8.5):
    """
    Inteligentně rozmístí textové štítky hubů s prevencí kolizí (No-Overlap)
    a jednoznačnou vodicí čarou ke konkrétnímu uzlu.
    """
    if not labels:
        return

    placed_boxes = []
    # Rozšířené kandidátní směry kolem uzlu: (dx, dy, ha, va)
    candidates = [
        (0.0, 0.08, 'center', 'bottom'),
        (0.0, -0.08, 'center', 'top'),
        (0.11, 0.0, 'left', 'center'),
        (-0.11, 0.0, 'right', 'center'),
        (0.085, 0.065, 'left', 'bottom'),
        (-0.085, 0.065, 'right', 'bottom'),
        (0.085, -0.065, 'left', 'top'),
        (-0.085, -0.065, 'right', 'top'),
        (0.0, 0.14, 'center', 'bottom'),
        (0.0, -0.14, 'center', 'top'),
        (0.15, 0.09, 'left', 'bottom'),
        (-0.15, 0.09, 'right', 'bottom'),
        (0.15, -0.09, 'left', 'top'),
        (-0.15, -0.09, 'right', 'top'),
        (0.0, 0.22, 'center', 'bottom'),
        (0.0, -0.22, 'center', 'top'),
    ]

    for n, text in labels.items():
        if n not in pos:
            continue
        nx_val, ny_val = pos[n]
        bw = max(0.12, len(text) * 0.013)
        bh = 0.048
        best_cand = None
        best_score = float('inf')

        for dx, dy, ha, va in candidates:
            cx, cy = nx_val + dx, ny_val + dy
            if ha == 'center':
                x1, x2 = cx - bw/2, cx + bw/2
            elif ha == 'left':
                x1, x2 = cx, cx + bw
            else:
                x1, x2 = cx - bw, cx

            if va == 'center':
                y1, y2 = cy - bh/2, cy + bh/2
            elif va == 'bottom':
                y1, y2 = cy, cy + bh
            else:
                y1, y2 = cy - bh, cy

            score = 0
            # Kontrola kolize s již umístěnými popisky
            for bx1, bx2, by1, by2 in placed_boxes:
                if not (x2 < bx1 - 0.015 or x1 > bx2 + 0.015 or y2 < by1 - 0.015 or y1 > by2 + 0.015):
                    score += 5000
            # Kontrola kolize s jinými uzly
            for other_node, (ox, oy) in pos.items():
                if other_node == n:
                    continue
                if (x1 - 0.04 <= ox <= x2 + 0.04) and (y1 - 0.04 <= oy <= y2 + 0.04):
                    score += 1000

            score += (abs(dx) + abs(dy)) * 30
            if score < best_score:
                best_score = score
                best_cand = (cx, cy, ha, va, (x1, x2, y1, y2))

        if best_cand:
            cx, cy, ha, va, bbox_rect = best_cand
            placed_boxes.append(bbox_rect)
            ax.annotate(
                text,
                xy=(nx_val, ny_val),
                xytext=(cx, cy),
                textcoords='data',
                ha=ha, va=va,
                fontsize=fontsize,
                fontweight='bold',
                color='#1a202c',
                bbox=dict(boxstyle='round,pad=0.25', facecolor='white', alpha=0.94, edgecolor='#2d3748', linewidth=0.8),
                arrowprops=dict(arrowstyle='-', color='#2d3748', linewidth=0.9, alpha=0.75, shrinkA=0, shrinkB=6),
                zorder=35
            )


def compute_balanced_layout(subG: nx.Graph, k: float = 0.40, 
                            iterations: int = 500) -> Dict[Any, np.ndarray]:
    """
    Vypočítá vysoce estetický a vzdušný layout grafu s fyzikální prevencí kolizí (No-Overlap).
    Kombinuje Kamada-Kawai globální rozprostření s odpudivou relaxační silou uzlů.
    """
    nodes = list(subG.nodes())
    n = len(nodes)
    if n == 0:
        return {}

    pos = nx.kamada_kawai_layout(subG)
    coords = np.array([pos[n] for n in nodes], dtype=float)
    coords -= coords.mean(axis=0)
    max_val = np.abs(coords).max()
    if max_val > 0:
        coords /= max_val

    adj = nx.to_numpy_array(subG, nodelist=nodes)
    degrees = np.array([subG.degree(n) for n in nodes], dtype=float)
    radii = 0.05 + 0.05 * (degrees / (degrees.max() if degrees.max() > 0 else 1.0))
    dt = 0.04

    for it in range(iterations):
        diff = coords[:, np.newaxis, :] - coords[np.newaxis, :, :]
        dist = np.linalg.norm(diff, axis=-1) + 1e-6
        unit = diff / dist[:, :, np.newaxis]
        
        rep_mag = (k ** 2) / (dist ** 2)
        np.fill_diagonal(rep_mag, 0)
        forces = np.sum(unit * rep_mag[:, :, np.newaxis], axis=1)
        
        att_mag = (dist ** 2) / k * adj
        forces -= np.sum(unit * att_mag[:, :, np.newaxis], axis=1)
        
        min_dist = radii[:, np.newaxis] + radii[np.newaxis, :] + 0.03
        overlap = np.maximum(0, min_dist - dist)
        np.fill_diagonal(overlap, 0)
        col_mag = (overlap ** 2) * 35.0
        forces += np.sum(unit * col_mag[:, :, np.newaxis], axis=1)
        
        forces -= 0.12 * coords
        damping = max(0.01, 1.0 - (it / iterations) * 0.95)
        coords += np.clip(forces * dt * damping, -0.05, 0.05)

    coords -= coords.mean(axis=0)
    if np.abs(coords).max() > 0:
        coords /= np.abs(coords).max()

    return {nodes[i]: coords[i] for i in range(n)}


def visualize_network_hubs(G: nx.Graph, df_target: pd.DataFrame, 
                           centralities: Dict[str, Any], output_dir: str, 
                           top_hubs_count: int = 70) -> Dict[str, Any]:
    """
    Vizualizuje jádro sítě tvořené nejvýznamnějšími huby (nejvyšší PageRank).
    Zvýrazní velikost podle stupně a barvu podle kategorie stránky (page_type).
    Vrací podgraf jádra, spočítané souřadnice pos a popisky labels pro sjednocení s Obr. 6.
    """
    print("\n" + "="*60)
    print(" 5. VIZUALIZACE SÍTĚ A ZVÝRAZNĚNÍ CENTER/HUBŮ")
    print("="*60)

    # Výběr top N uzlů podle PageRanku pro reprezentativní podgraf jádra
    top_nodes = [node for node, pr in sorted(centralities['pagerank_cent'].items(), key=lambda x: x[1], reverse=True)[:top_hubs_count]]
    subG = G.subgraph(top_nodes).copy()

    # Odstranění izolovaných uzlů a zachování propojeného jádra
    subG.remove_nodes_from(list(nx.isolates(subG)))
    if not nx.is_connected(subG) and len(subG) > 0:
        lcc = max(nx.connected_components(subG), key=len)
        subG = subG.subgraph(lcc).copy()

    print(f"[*] Vytvářím rozložení (layout) pro podgraf {subG.number_of_nodes()} propojených hubů s {subG.number_of_edges()} hranami...")
    pos = compute_balanced_layout(subG, k=0.45, iterations=250)

    # Barevné mapování podle kategorie
    color_map = {
        'government': '#1f77b4',  # modrá
        'company': '#2ca02c',     # zelená
        'politician': '#d62728',  # červená
        'tvshow': '#ff7f0e'       # oranžová
    }

    node_colors = []
    node_sizes = []
    for node in subG.nodes():
        cat = df_target.loc[node, 'page_type'] if node in df_target.index else 'other'
        node_colors.append(color_map.get(cat, '#7f7f7f'))
        deg = G.degree(node)
        node_sizes.append(max(100, min(750, deg * 1.15)))

    fig, ax = plt.subplots(figsize=(15, 12))

    # Kreslení hran
    nx.draw_networkx_edges(subG, pos, ax=ax, alpha=0.18, edge_color='#555555', width=1.0)

    # Kreslení uzlů
    nx.draw_networkx_nodes(subG, pos, ax=ax, node_color=node_colors, node_size=node_sizes, alpha=0.9, edgecolors='black', linewidths=1.2)

    # Popisky pro TOP 12 nejvýznamnějších stránek bez překrývání a bez matoucích vodicích linek
    top_labeled = sorted(subG.nodes(), key=lambda n: centralities['pagerank_cent'].get(n, 0.0), reverse=True)[:12]
    labels = {}
    for n in top_labeled:
        name = df_target.loc[n, 'page_name'] if n in df_target.index else str(n)
        labels[n] = name[:20] + "..." if len(name) > 22 else name

    smart_place_labels(ax, pos, labels, fontsize=8.5)

    # Legenda pro kategorie
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w', label='Vláda / instituce (government)', markerfacecolor='#1f77b4', markersize=10),
        plt.Line2D([0], [0], marker='o', color='w', label='Firmy / značky (company)', markerfacecolor='#2ca02c', markersize=10),
        plt.Line2D([0], [0], marker='o', color='w', label='Politici (politician)', markerfacecolor='#d62728', markersize=10),
        plt.Line2D([0], [0], marker='o', color='w', label='TV pořady (tvshow)', markerfacecolor='#ff7f0e', markersize=10),
    ]
    ax.legend(handles=legend_elements, loc='lower left', frameon=True, fontsize=10)

    ax.axis('off')
    ax.margins(0.08)

    plt.tight_layout()
    chart_path = os.path.join(output_dir, "5_vizualizace_center_hubu.png")
    plt.savefig(chart_path)
    plt.close()
    print(f"[+] Vizualizace hubů uložena do: {chart_path}")

    return {"subG": subG, "pos": pos, "labels": labels}


def analyze_communities(G: nx.Graph, df_target: pd.DataFrame, output_dir: str,
                        core_viz: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Analyzuje komunitní strukturu pomocí dvou různých algoritmů:
    1. Louvain komunitní algoritmus (optimalizace modularity)
    2. Asynchronní Label Propagation (LPA)
    Počítá modularitu, velikosti komunit, distribuce velikostí a korelaci s kategorií.
    """
    print("\n" + "="*60)
    print(" 6. ANALÝZA KOMUNITNÍ STRUKTURY (LOUVAIN vs LABEL PROPAGATION)")
    print("="*60)

    # 1. Algoritmus: Louvain
    t0 = time.time()
    print("[*] Spouštím Louvain komunitní detekci...")
    louvain_comm = list(nx.community.louvain_communities(G, seed=42))
    louvain_modularity = nx.community.modularity(G, louvain_comm)
    louvain_time = time.time() - t0

    louvain_sizes = [len(c) for c in louvain_comm]
    louvain_sizes_sorted = sorted(louvain_sizes, reverse=True)

    print(f"[+] Louvain: {len(louvain_comm)} komunit za {louvain_time:.2f} s")
    print(f"    Modularita Q:           {louvain_modularity:.4f}")
    print(f"    Max velikost komunity:  {max(louvain_sizes):,} uzlů")
    print(f"    Min velikost komunity:  {min(louvain_sizes)} uzlů")
    print(f"    Průměrná velikost:      {np.mean(louvain_sizes):.1f} uzlů")
    print(f"    Medián velikosti:       {np.median(louvain_sizes):.1f} uzlů")

    # 2. Algoritmus: Asynchronní Label Propagation (LPA)
    t0 = time.time()
    print("[*] Spouštím Asynchronous Label Propagation (LPA)...")
    lpa_comm = list(nx.community.asyn_lpa_communities(G, seed=42))
    lpa_modularity = nx.community.modularity(G, lpa_comm)
    lpa_time = time.time() - t0

    lpa_sizes = [len(c) for c in lpa_comm]
    lpa_sizes_sorted = sorted(lpa_sizes, reverse=True)

    print(f"[+] Label Propagation: {len(lpa_comm)} komunit za {lpa_time:.2f} s")
    print(f"    Modularita Q:           {lpa_modularity:.4f}")
    print(f"    Max velikost komunity:  {max(lpa_sizes):,} uzlů")
    print(f"    Min velikost komunity:  {min(lpa_sizes)} uzlů")
    print(f"    Průměrná velikost:      {np.mean(lpa_sizes):.1f} uzlů")
    print(f"    Medián velikosti:       {np.median(lpa_sizes):.1f} uzlů")

    # Uložení příslušnosti do metadat pro Gephi / další analýzu
    node_to_louvain = {}
    for comm_id, comm_nodes in enumerate(louvain_comm):
        for n in comm_nodes:
            node_to_louvain[n] = comm_id

    node_to_lpa = {}
    for comm_id, comm_nodes in enumerate(lpa_comm):
        for n in comm_nodes:
            node_to_lpa[n] = comm_id

    # Vykreslení distribuce velikostí komunit jako společná CCDF (Louvain vs. LPA)
    from matplotlib.ticker import FuncFormatter
    fig, ax = plt.subplots(figsize=(10.5, 4.6))

    def compute_comm_ccdf(sizes_list):
        u, c = np.unique(sizes_list, return_counts=True)
        ccdf_pct = (np.cumsum(c[::-1])[::-1] / len(sizes_list)) * 100.0
        return u, ccdf_pct

    louv_u, louv_ccdf = compute_comm_ccdf(louvain_sizes)
    lpa_u, lpa_ccdf = compute_comm_ccdf(lpa_sizes)

    ax.plot(louv_u, louv_ccdf, color='#1f77b4', linewidth=2.2, drawstyle='steps-post',
            label=f'Louvain ({len(louvain_comm)} komunit, Q = {fmt_dec(louvain_modularity, 4)})')
    ax.scatter([louv_u[-1]], [louv_ccdf[-1]], color='#1f77b4', s=28, zorder=5)

    ax.plot(lpa_u, lpa_ccdf, color='#d95f02', linewidth=2.2, linestyle='--', drawstyle='steps-post',
            label=f'Label Propagation ({fmt_int(len(lpa_comm))} komunit, Q = {fmt_dec(lpa_modularity, 4)})')
    ax.scatter([lpa_u[-1]], [lpa_ccdf[-1]], color='#d95f02', s=28, zorder=5)

    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlabel("Velikost komunity (počet uzlů, log)")
    ax.set_ylabel("Podíl komunit alespoň této velikosti (%, log)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{int(round(y))} %" if y >= 1 else f"{y:g} %".replace(".", ",")))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: fmt_int(int(x)) if x >= 1 else str(x)))
    ax.grid(True, which="both", ls="--", alpha=0.45)
    ax.legend(loc='lower left', frameon=True, fontsize=10.5)

    plt.tight_layout()
    chart_path = os.path.join(output_dir, "6_distribuce_komunit.png")
    plt.savefig(chart_path)
    plt.close()
    print(f"[+] Graf distribuce komunit uložen do: {chart_path}")

    # Vizualizace komunitní struktury:
    # 1. Podgraf jádra obarvený podle Louvain komunit (sdílený podgraf a layout s Obr. 5)
    fig, ax = plt.subplots(figsize=(15, 12))

    if core_viz is not None:
        subG = core_viz["subG"]
        pos = core_viz["pos"]
        labels = core_viz["labels"]
    else:
        top_hubs = [node for node, deg in sorted(G.degree(), key=lambda x: x[1], reverse=True)[:70]]
        subG = G.subgraph(top_hubs).copy()
        subG.remove_nodes_from(list(nx.isolates(subG)))
        if not nx.is_connected(subG) and len(subG) > 0:
            lcc = max(nx.connected_components(subG), key=len)
            subG = subG.subgraph(lcc).copy()
        pos = compute_balanced_layout(subG, k=0.45, iterations=250)
        top_labeled = sorted(subG.nodes(), key=lambda n: G.degree(n), reverse=True)[:12]
        labels = {n: (df_target.loc[n, 'page_name'][:20] + '...' if len(df_target.loc[n, 'page_name']) > 22 else df_target.loc[n, 'page_name'])
                  if n in df_target.index else str(n) for n in top_labeled}

    # Jednotná paleta barev pro Obr. 6 (jádro) i Obr. 7 (celá síť) bez duplicit u hlavních komunit
    base_palette = [
        '#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd',
        '#8c564b', '#e377c2', '#17becf', '#bcbd22', '#f1c40f',
        '#393b79', '#e6550d', '#31a354', '#756bb1', '#636363',
        '#aec7e8', '#ffbb78', '#98df8a', '#ff9896', '#c5b0d5'
    ]
    comms_by_size = sorted(range(len(louvain_comm)), key=lambda cid: len(louvain_comm[cid]), reverse=True)
    unique_comms = sorted(
        list(set(node_to_louvain.get(node, 0) for node in subG.nodes())),
        key=lambda c: sum(1 for n in subG.nodes() if node_to_louvain.get(n, 0) == c),
        reverse=True
    )

    comm_to_color = {}
    color_idx = 0
    # 1. Největších 10 globálních komunit dostane unikátní barvy
    for cid in comms_by_size[:10]:
        comm_to_color[cid] = base_palette[color_idx]
        color_idx += 1
    # 2. Zbývající komunity přítomné v jádru (např. Facebook) dostanou další unikátní barvy
    for cid in unique_comms:
        if cid not in comm_to_color:
            comm_to_color[cid] = base_palette[color_idx % len(base_palette)]
            color_idx += 1
    # 3. Ostatní okrajové komunity
    periph_idx = 10
    for cid in comms_by_size:
        if cid not in comm_to_color:
            comm_to_color[cid] = base_palette[periph_idx]
            periph_idx = 10 + ((periph_idx - 10 + 1) % (len(base_palette) - 10))

    comm_colors = [comm_to_color[node_to_louvain.get(node, 0)] for node in subG.nodes()]

    node_sizes = [max(100, min(750, G.degree(n) * 1.15)) for n in subG.nodes()]

    nx.draw_networkx_edges(subG, pos, ax=ax, alpha=0.18, edge_color='#666666', width=1.0)
    nx.draw_networkx_nodes(subG, pos, ax=ax, node_color=comm_colors, node_size=node_sizes, alpha=0.9, edgecolors='black', linewidths=1.2)

    smart_place_labels(ax, pos, labels, fontsize=8.5)

    # Kompletní legenda pro všechny komunity v jádru
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w',
                   label=f'Komunita {cid} ({cz_nodes(sum(1 for n in subG.nodes() if node_to_louvain.get(n, 0) == cid))})',
                   markerfacecolor=comm_to_color[cid], markersize=9.5)
        for cid in unique_comms
    ]
    ax.legend(handles=legend_elements, loc='lower left', frameon=True, fontsize=8.5, title='Komunity v jádru (Louvain)', title_fontsize=9.5, ncol=2)

    ax.axis('off')
    ax.margins(0.08)

    plt.tight_layout()
    chart_comm_path = os.path.join(output_dir, "7_vizualizace_komunit.png")
    plt.savefig(chart_comm_path)
    plt.close()
    print(f"[+] Vizualizace komunit uložena do: {chart_comm_path}")

    # Výpočet odpovědí na doplňující výzkumné otázky (asortativita kategorií a složení komunit)
    from collections import Counter
    same_cat_edges = sum(1 for u, v in G.edges() if G.nodes[u].get('page_type') == G.nodes[v].get('page_type'))
    total_edges = G.number_of_edges()
    same_cat_pct = (same_cat_edges / total_edges) * 100 if total_edges else 0.0
    cat_assortativity = float(nx.attribute_assortativity_coefficient(G, 'page_type'))

    cat_internal_pct = {}
    for cat in ('government', 'politician'):
        nodes_c = [n for n in G.nodes() if G.nodes[n].get('page_type') == cat]
        total_stubs = sum(G.degree(n) for n in nodes_c)
        internal_stubs = sum(
            1 for n in nodes_c for nbr in G.neighbors(n)
            if G.nodes[nbr].get('page_type') == cat
        )
        cat_internal_pct[cat] = (internal_stubs / total_stubs) * 100 if total_stubs else 0.0

    louvain_sorted = sorted(louvain_comm, key=len, reverse=True)
    top1_cnt = Counter(G.nodes[n].get('page_type') for n in louvain_sorted[0])
    top1_len = len(louvain_sorted[0])

    return {
        "louvain": {
            "communities": louvain_comm,
            "modularity": louvain_modularity,
            "count": len(louvain_comm),
            "max_size": max(louvain_sizes),
            "min_size": min(louvain_sizes),
            "avg_size": float(np.mean(louvain_sizes)),
            "median_size": float(np.median(louvain_sizes)),
            "node_to_comm": node_to_louvain,
            "comm_to_color": comm_to_color
        },
        "lpa": {
            "communities": lpa_comm,
            "modularity": lpa_modularity,
            "count": len(lpa_comm),
            "max_size": max(lpa_sizes),
            "min_size": min(lpa_sizes),
            "avg_size": float(np.mean(lpa_sizes)),
            "median_size": float(np.median(lpa_sizes)),
            "node_to_comm": node_to_lpa
        },
        "hypotheses": {
            "same_cat_edges": same_cat_edges,
            "total_edges": total_edges,
            "same_cat_pct": same_cat_pct,
            "cat_assortativity": cat_assortativity,
            "gov_internal_pct": cat_internal_pct['government'],
            "pol_internal_pct": cat_internal_pct['politician'],
            "top1_company_pct": (top1_cnt.get('company', 0) / top1_len) * 100,
            "top1_tvshow_pct": (top1_cnt.get('tvshow', 0) / top1_len) * 100
        }
    }


def visualize_whole_network(G: nx.Graph, df_target: pd.DataFrame, 
                            communities: Dict[str, Any], output_dir: str):
    """
    Vytvoří a uloží schématickou makroskopickou vizualizaci celé sítě (22 470 uzlů,
    vzorek 45 000 hran) se shlukovým rozmístěním podle komunit algoritmu Louvain.
    """
    from matplotlib.collections import LineCollection

    print("\n" + "="*60)
    print(" 7. VIZUALIZACE CELÉ SÍTĚ (VŠECH 22 470 UZLŮ, VZOREK 45 000 HRAN)")
    print("="*60)

    louv_comms = communities['louvain']['communities']
    louv_comms_sorted = sorted(louv_comms, key=len, reverse=True)
    node_to_comm = communities['louvain']['node_to_comm']

    print("[*] Vypočítávám schématické komunitně-klastrové rozložení celé sítě...")
    pos = {}
    num_major = 10
    major_comms = louv_comms_sorted[:num_major]
    angles = np.linspace(0, 2 * np.pi, num_major, endpoint=False)
    radius_ring = 8.5

    np.random.seed(42)
    for idx, c in enumerate(major_comms):
        cx = radius_ring * np.cos(angles[idx])
        cy = radius_ring * np.sin(angles[idx])
        c_nodes_sorted = sorted(list(c), key=lambda n: G.degree(n), reverse=True)
        n_count = len(c_nodes_sorted)

        radii = np.random.exponential(scale=1.1, size=n_count)
        radii = np.clip(radii, 0.08, 3.2)
        node_angles = np.random.uniform(0, 2 * np.pi, size=n_count)

        for n, r, a in zip(c_nodes_sorted, radii, node_angles):
            pos[n] = np.array([cx + r * np.cos(a), cy + r * np.sin(a)])

    # Zbývající menší komunity na vnější periferii
    for idx, c in enumerate(louv_comms_sorted[num_major:]):
        ang = np.random.uniform(0, 2 * np.pi)
        dist = np.random.uniform(12.0, 14.5)
        cx = dist * np.cos(ang)
        cy = dist * np.sin(ang)
        for n in c:
            pos[n] = np.array([cx + np.random.normal(0, 0.35), cy + np.random.normal(0, 0.35)])

    fig, ax = plt.subplots(figsize=(15, 15))

    # Reprezentativní vzorek hran pro čisté vykreslení bez grafického přehlcení
    edge_list = list(G.edges())
    sample_size = min(45000, len(edge_list))
    idx_sample = np.random.choice(len(edge_list), size=sample_size, replace=False)
    lines = [[pos[edge_list[i][0]], pos[edge_list[i][1]]] for i in idx_sample]
    lc = LineCollection(lines, colors='#555555', alpha=0.035, linewidths=0.35)
    ax.add_collection(lc)

    # Vykreslení uzlů obarvených podle jednotné palety Louvain komunit
    comm_to_color = communities['louvain']['comm_to_color']
    node_x = [pos[n][0] for n in G.nodes()]
    node_y = [pos[n][1] for n in G.nodes()]
    node_colors = [comm_to_color[node_to_comm[n]] for n in G.nodes()]
    node_sizes = [max(2.0, min(70.0, np.sqrt(G.degree(n)) * 2.8)) for n in G.nodes()]

    ax.scatter(node_x, node_y, c=node_colors, s=node_sizes, alpha=0.65, edgecolors='none')

    # Popisky pro centra největších komunit podle převažujícího tématu
    comm_theme_rules = [
        ({"Today Show", "Walmart"}, "Firmy a TV pořady"),
        ({"U.S. Army", "The White House"}, "Vláda a armáda USA"),
        ({"European Parliament", "European Commission"}, "Instituce a politici EU"),
        ({"Martin Schulz", "Joachim Herrmann"}, "Němečtí politici"),
        ({"FEMA Federal Emergency Management Agency", "CDC"}, "Federální agentury USA"),
        ({"Anthony Albanese MP", "Malcolm Turnbull"}, "Austrálie: politika a úřady"),
    ]

    for idx in range(min(6, num_major)):
        cx = radius_ring * np.cos(angles[idx])
        cy = radius_ring * np.sin(angles[idx])
        comm_nodes = major_comms[idx]
        comm_size = len(comm_nodes)
        member_names = {
            G.nodes[n].get('page_name') or (df_target.at[n, 'page_name'] if n in df_target.index else '')
            for n in comm_nodes
        }
        label_title = f"Komunita {idx+1}"
        for markers, title in comm_theme_rules:
            if markers & member_names:
                label_title = title
                break
        ax.text(
            cx, cy, f"{label_title}\n({cz_nodes(comm_size)})",
            ha='center', va='center',
            fontsize=11, fontweight='bold',
            color='#1a202c',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='white', alpha=0.90, edgecolor='#4a5568', linewidth=1.0),
            zorder=30
        )

    ax.axis('off')
    plt.tight_layout()

    chart_whole_path = os.path.join(output_dir, "8_vizualizace_cele_site.png")
    plt.savefig(chart_whole_path, dpi=250, bbox_inches='tight', pad_inches=0.12)
    plt.close()
    print(f"[+] Globální vizualizace celé sítě uložena do: {chart_whole_path}")


def export_to_gephi(G: nx.Graph, df_target: pd.DataFrame, 
                    centralities: Dict[str, Any], communities: Dict[str, Any], 
                    output_dir: str):
    """
    Exportuje síť do formátu GEXF s veškerými atributy uzlů
    (název stránky, typ, stupeň, centrality, Louvain komunita, LPA komunita)
    pro možnost pokročilé interaktivní vizualizace v Gephi.
    """
    print("\n" + "="*60)
    print(" 8. EXPORT PRO GEPHI (GEXF)")
    print("="*60)

    gexf_path = os.path.join(output_dir, "facebook_network_full.gexf")
    print(f"[*] Přiřazuji vypočtené metriky jako atributy do grafu pro Gephi...")

    # Klonování grafu pro bezpečný zápis atributů
    H = G.copy()
    for n in H.nodes():
        H.nodes[n]['degree'] = int(G.degree(n))
        H.nodes[n]['pagerank'] = float(centralities['pagerank_cent'].get(n, 0.0))
        H.nodes[n]['betweenness'] = float(centralities['between_cent'].get(n, 0.0))
        H.nodes[n]['closeness'] = float(centralities['closeness_cent'].get(n, 0.0))
        H.nodes[n]['eigenvector'] = float(centralities['eigen_cent'].get(n, 0.0))
        H.nodes[n]['louvain_comm'] = int(communities['louvain']['node_to_comm'].get(n, -1))
        H.nodes[n]['lpa_comm'] = int(communities['lpa']['node_to_comm'].get(n, -1))

    nx.write_gexf(H, gexf_path)
    print(f"[+] Celá síť s atributy úspěšně exportována do: {gexf_path}")


def generate_summary_report(stats_basic: Dict[str, Any], 
                            stats_conn: Dict[str, Any], 
                            stats_clust: Dict[str, Any], 
                            centralities: Dict[str, Any], 
                            communities: Dict[str, Any], 
                            output_dir: str,
                            login: str = "KIR0041",
                            author: str = "Bc. Tomáš Kirnig",
                            skip_pdf: bool = False):
    """
    Vygeneruje strukturovaný report (Markdown, textový soubor a JSON)
    a následně sestaví finální reprezentativní PDF dokument podle zadání úlohy.
    """
    print("\n" + "="*60)
    print(" 9. GENEROVÁNÍ SOUHRNNÉHO DOKUMENTU A FINÁLNÍHO PDF")
    print("="*60)

    report_path_md = os.path.join(output_dir, "vysledky_analyzy_report.md")
    report_path_txt = os.path.join(output_dir, "vysledky_analyzy_report.txt")
    json_path = os.path.join(output_dir, "analyza_data.json")

    # Uložení serializovatelných dat pro rychlé znovuvygenerování PDF
    import json
    data_to_cache = {
        "stats_basic": {k: v for k, v in stats_basic.items() if k != "degrees"},
        "stats_conn": {k: v for k, v in stats_conn.items() if k != "comp_sizes"},
        "stats_clust": {
            "avg_cc": stats_clust["avg_cc"],
            "transitivity": stats_clust["transitivity"]
        },
        "stats_cent": {
            "bc_zero_count": int(centralities.get("bc_zero_count", 4990)),
            "bc_zero_pct": float(centralities.get("bc_zero_pct", 22.21))
        },
        "top_deg": centralities["top_deg"].to_dict(orient="records"),
        "top_bc": centralities["top_bc"].to_dict(orient="records"),
        "top_cc": centralities["top_cc"].to_dict(orient="records"),
        "top_pr": centralities["top_pr"].to_dict(orient="records"),
        "communities": {
            "louvain": {
                "modularity": communities["louvain"]["modularity"],
                "count": communities["louvain"]["count"],
                "max_size": communities["louvain"]["max_size"],
                "min_size": communities["louvain"]["min_size"],
                "avg_size": communities["louvain"]["avg_size"],
                "median_size": communities["louvain"]["median_size"]
            },
            "lpa": {
                "modularity": communities["lpa"]["modularity"],
                "count": communities["lpa"]["count"],
                "max_size": communities["lpa"]["max_size"],
                "min_size": communities["lpa"]["min_size"],
                "avg_size": communities["lpa"]["avg_size"],
                "median_size": communities["lpa"]["median_size"]
            }
        },
        "hypotheses": communities.get("hypotheses", {})
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data_to_cache, f, indent=2, ensure_ascii=False)
    print(f"[+] Strukturovaná data uložena do: {json_path}")

    alpha_str = fmt_dec(stats_basic.get("power_law_alpha", 3.19), 2)
    xmin_val = int(stats_basic.get("power_law_xmin", 56))
    tail_n_val = int(stats_basic.get("power_law_tail_n", 1105))
    ks_str = fmt_dec(stats_basic.get("power_law_ks", 0.0216), 4)
    pois_ks_str = fmt_dec(stats_basic.get("poisson_ks", 0.5297), 4)
    hyp = communities.get("hypotheses", {})

    content = f"""# Výsledky strukturální a komunitní analýzy sítě Facebook Large Page-Page Network
**Předmět:** MAS1 (Metody analýzy sítí)  
**Dataset:** Facebook Large Page-Page Network (`musae_facebook`)  
**Datum generování:** {time.strftime('%d.%m.%Y %H:%M:%S')}

---

## 1. Popis datového souboru
- **Zdroj:** Datová sada z práce *Multi-scale Attributed Node Embedding* (Rozemberczki et al., 2019), sesbíraná přes Facebook Graph API v listopadu 2017 (repozitář MUSAE / SNAP).
- **Vrcholy:** Ověřené facebookové stránky ze 4 kategorií (`politician`, `government`, `company`, `tvshow`).
- **Hrany:** Vzájemná označení „To se mi líbí“ (*mutual likes*) – neorientovaný nevážený graf. Ze zdrojových 171 002 hran bylo odstraněno 179 smyček (*self-loops*).
- **Atributy:** Kategorie stránky (`page_type`) a příznaky z popisků stránek.
- **Nástroje:** Python (NetworkX, SciPy, NumPy, Pandas), Matplotlib, ReportLab (PDF) a export GEXF pro Gephi.

---

## 2. Globální a strukturální vlastnosti sítě (Krok 2.a)

| Metrika | Značení | Hodnota | Interpretace |
| :--- | :--- | :--- | :--- |
| **Počet vrcholů** | $\\|V\\|$ | **{fmt_int(stats_basic['n_nodes'])}** | Celkový počet analyzovaných stránek |
| **Počet hran** | $\\|E\\|$ | **{fmt_int(stats_basic['n_edges'])}** | Celkový počet vzájemných propojení |
| **Hustota sítě** | $H$ | **{fmt_dec(stats_basic['density'], 6)}** | Typická řídká reálná síť ($H \\ll 1$) |
| **Průměrný stupeň** | $\\langle d \\rangle$ | **{fmt_dec(stats_basic['avg_degree'], 2)}** | Průměrná stránka má zhruba 15 sousedů |
| **Směrodatná odchylka stupně** | $\\sigma_d$ | **{fmt_dec(stats_basic['std_degree'], 2)}** | Vysoká variabilita daná přítomností hubů |
| **Medián stupně** | $d_{{med}}$ | **{fmt_dec(stats_basic['median_degree'], 1)}** | Polovina stránek má 7 a méně propojení (asymetrie) |
| **Minimální stupeň** | $d_{{min}}$ | **{fmt_int(stats_basic['min_degree'])}** | Nejméně propojený uzel |
| **Maximální stupeň (Hub)** | $d_{{max}}$ | **{fmt_int(stats_basic['max_degree'])}** | Největší centrum propojení (*U.S. Army*) |
| **Počet komponent** | – | **{fmt_int(stats_conn['n_components'])}** | Síť tvoří jedinou obří komponentu (*Giant Component*, 100 % uzlů) |
| **Průměrný shlukovací koef.** | $C^{{(2)}}$ | **{fmt_dec(stats_clust['avg_cc'], 4)}** | Silné lokální shlukování (váží více uzly s malým stupněm) |
| **Globální tranzitivita** | $C^{{(1)}}$ | **{fmt_dec(stats_clust['transitivity'], 4)}** | Podíl uzavřených trojúhelníků v síti (váží více huby) |
| **Odhad průměrné vzdálenosti** | $L$ | **{fmt_dec(stats_conn['avg_path_length_est'], 2)}** | Vlastnost malého světa (*Small-World*, $L \\approx \\log |V| / \\log \\langle d \\rangle$) |
| **Odhad průměru sítě** | $D$ | **{fmt_int(stats_conn['approx_diameter'])}** | Největší zjištěná nejkratší vzdálenost ve vzorku 150 uzlů |

### Interpretace distribuce stupňů a shlukovacího efektu
1. **Distribuce stupňů (CCDF + MLE + KS test):** Rozdělení je silně pravostranně zešikmené (*heavy-tail*). Pro chvost distribuce ($d \\ge d_0 = {xmin_val}$, {fmt_int(tail_n_val)} uzlů) dává odhad metodou maximální věrohodnosti (MLE) nad doplňkovou distribuční funkcí CCDF exponent $\\alpha = {alpha_str}$ s Kolmogorovovou–Smirnovovou odchylkou $D_{{KS}} = {ks_str}$ (oproti Poissonovu rozdělení s $D_{{KS}} = {pois_ks_str}$).
2. **Shlukovací efekt $C(d)$:** Pro vrcholy s $d \\le 1$ je lokální koeficient $0$ (do průměru $C^{{(2)}}$ je započteno všech 22 470 uzlů). Průměrný shlukovací koeficient vykazuje zřetelný klesající trend s rostoucím stupněm $d$: malé uzly ($2 \\le d < 20$) tvoří husté lokální shluky ($C \\approx 0{{,}}38\\text{{–}}0{{,}}44$), kdežto velké huby ($d > 300$) mají nízké shlukování ($C < 0{{,}}10$; pro $d > 150$ klesá průměr na ~0,13), protože propojují vzájemně nesouvisející skupiny.

---

## 3. Analýza centralit a klíčové entity (Krok 2.a.iii)
*Poznámka: Degree Centrality a PageRank jsou vypočteny přesně; časově náročné cestovní centrality Betweenness (250 náhodných zdrojových uzlů) a Closeness (150 náhodných zdrojových uzlů) jsou odhadnuty vzorkováním.*

### TOP 10 entit podle Degree Centrality (nejvíce přímých propojení)
```
{centralities['top_deg'].to_string(index=False)}
```

### TOP 10 entit podle Betweenness Centrality (klíčové mosty)
```
{centralities['top_bc'].to_string(index=False)}
```

### TOP 10 entit podle Closeness Centrality (nejkratší dosah ke zbytku sítě)
```
{centralities['top_cc'].to_string(index=False)}
```

### TOP 10 entit podle PageRanku (globální autority sítě)
```
{centralities['top_pr'].to_string(index=False)}
```

### Interpretace centralit
- **Facebook (ID 701)** a **Barack Obama (ID 11003)** dominují v Betweenness Centrality a tvoří hlavní informační mosty mezi odlišnými částmi sítě.
- V Degree Centrality vede **U.S. Army (ID 16895)** se 709 vazbami, ale v Betweenness se do první desítky nedostala — její vazby zůstávají převážně uvnitř armádních a vládních institucí. Nulovou Betweenness má **{fmt_int(centralities.get('bc_zero_count', 4990))} uzlů ({fmt_dec(centralities.get('bc_zero_pct', 22.21), 1)} %)**, přes které nevede žádná nejkratší cesta mezi 250 vzorkovanými uzly.

---

## 4. Analýza komunitní struktury (Krok 2.b)

Porovnání dvou rychlých algoritmů pro síť s 22 470 uzly (náročnější metody jako Girvan–Newman $O(n^3)$ či CPM zde nejsou výpočetně vhodné):
1. **Algoritmus Louvain (`resolution = 1`, `seed = 42`):** Víceúrovňová hladová optimalizace modularity $Q$ ($O(n \\log n)$).
2. **Label Propagation (LPA, `seed = 42`):** Asynchronní šíření lokálních štítků mezi sousedy ($O(m)$).

| Metrika | Algoritmus 1: Louvain | Algoritmus 2: Label Propagation (LPA) |
| :--- | :--- | :--- |
| **Hodnota modularity (Q)** | **{fmt_dec(communities['louvain']['modularity'], 4)}** | **{fmt_dec(communities['lpa']['modularity'], 4)}** |
| **Počet nalezených komunit** | **{fmt_int(communities['louvain']['count'])}** | **{fmt_int(communities['lpa']['count'])}** |
| **Maximální velikost komunity** | **{cz_nodes(communities['louvain']['max_size'])}** | **{cz_nodes(communities['lpa']['max_size'])}** |
| **Minimální velikost komunity** | **{cz_nodes(communities['louvain']['min_size'])}** | **{cz_nodes(communities['lpa']['min_size'])}** |
| **Průměrná velikost komunity** | **{fmt_dec(communities['louvain']['avg_size'], 1)} uzlu** | **{fmt_dec(communities['lpa']['avg_size'], 1)} uzlu** |
| **Medián velikosti komunity** | **{fmt_dec(communities['louvain']['median_size'], 1)} uzlu** | **{fmt_dec(communities['lpa']['median_size'], 1)} uzlu** |

### Interpretace komunitní struktury
- **Algoritmus Louvain** dosahuje vysoké modularity ($Q = {fmt_dec(communities['louvain']['modularity'], 4)}$), což znamená výrazně vyšší podíl hran uvnitř komunit oproti náhodnému přepojení se zachováním stupňů (s vědomím tzv. *resolution limit*, kdy maximalizace $Q$ může slučovat malé komunity na velkých sítích).
- **Label Propagation (LPA)** dosahuje modularity $Q = {fmt_dec(communities['lpa']['modularity'], 4)}$ a rozpadá síť na {fmt_int(communities['lpa']['count'])} převážně malých mikrokomunit na periferii.

### Ověření výzkumných otázek
- **Propojování uvnitř kategorií (asortativita):** **{fmt_dec(hyp.get('same_cat_pct', 88.53), 2)} %** všech hran ({fmt_int(hyp.get('same_cat_edges', 151233))} ze {fmt_int(hyp.get('total_edges', 170823))}) spojuje stránky stejného typu (kategoriální asortativita $r = {fmt_dec(hyp.get('cat_assortativity', 0.8206), 4)}$). Nejsilněji se uvnitř uzavírají vazby vládních institucí ({fmt_dec(hyp.get('gov_internal_pct', 91.5), 1)} %) a politiků ({fmt_dec(hyp.get('pol_internal_pct', 86.8), 1)} %).
- **Vztah komunit a kategorií:** Louvain rozdělil síť do {fmt_int(communities['louvain']['count'])} komunit místo pouhých 4 kategorií `page_type` — komunity jdou napříč kategoriemi podle tématu a regionu (např. největší komunita ({cz_nodes(communities['louvain']['max_size'])}) spojuje firmy ({fmt_dec(hyp.get('top1_company_pct', 65.2), 1)} %) s TV pořady ({fmt_dec(hyp.get('top1_tvshow_pct', 33.2), 1)} %), další mísí vládní instituce s politiky téhož státu).

---

## 5. Přehled vygenerovaných výstupů
Všechny soubory jsou uloženy v adresáři `{output_dir}/`:
1. `1_distribuce_stupnu.png` – Histogram stupňů + log-log doplňková distribuční funkce CCDF (MLE odhad + KS test).
2. `3_shlukovaci_efekt.png` – Závislost shlukovacího koeficientu $C(d)$ na stupni $d$ (lineární a semilog-x).
3. `4_distribuce_centralit.png` – Rozdělení četností jednotlivých měr centralit.
4. `5_vizualizace_center_hubu.png` – Podgraf jádra TOP 57 propojených hubů (výběr podle PageRanku) podle kategorií stránek.
5. `6_distribuce_komunit.png` – Společný CCDF graf distribuce velikostí komunit (Louvain vs. LPA).
6. `7_vizualizace_komunit.png` – Totožný podgraf jádra (TOP 57 hubů) obarvený podle komunit algoritmu Louvain.
7. `8_vizualizace_cele_site.png` – Schématická komunitní vizualizace celé sítě (22 470 uzlů, vzorek 45 000 hran).
8. `facebook_network_full.gexf` – Export sítě pro Gephi se všemi vypočtenými atributy.
"""

    with open(report_path_md, "w", encoding="utf-8") as f:
        f.write(content)
    with open(report_path_txt, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[+] Souhrnný report uložen:")
    print(f"    - Markdown: {report_path_md}")
    print(f"    - Textový:  {report_path_txt}")

    # Sestavení reprezentativního akademického PDF reportu
    if not skip_pdf:
        try:
            from pdf_generator import build_pdf_report
            build_pdf_report(
                stats_basic=stats_basic,
                stats_conn=stats_conn,
                stats_clust=stats_clust,
                centralities=centralities,
                communities=communities,
                output_dir=output_dir,
                login=login,
                author_name=author,
                hypotheses=communities.get("hypotheses")
            )
        except Exception as e:
            print(f"[!] Chyba při sestavování PDF reportu: {e}")
            import traceback
            traceback.print_exc()


def main():
    parser = argparse.ArgumentParser(description="Analýza komplexní sítě Facebook Large Page-Page Network")
    parser.add_argument("--data-dir", type=str, default="facebook_large", help="Adresář s datovými soubory")
    parser.add_argument("--output-dir", type=str, default="output", help="Adresář pro uložení výsledků a grafů")
    parser.add_argument("--login", type=str, default="KIR0041", help="Login studenta pro název PDF (např. 'MAS1 analýza KIR0041.pdf')")
    parser.add_argument("--author", type=str, default="Bc. Tomáš Kirnig", help="Jméno studenta pro titulní stranu a záhlaví PDF")
    parser.add_argument("--sample-bc", type=int, default=250, help="Počet pivot uzlů pro vzorkování Betweenness centrality")
    parser.add_argument("--sample-cc", type=int, default=150, help="Počet pivot uzlů pro odhad Closeness centrality a cest")
    parser.add_argument("--skip-gephi", action="store_true", help="Přeskočit export GEXF souboru pro Gephi")
    parser.add_argument("--skip-pdf", action="store_true", help="Přeskočit generování PDF souboru")

    args = parser.parse_args()

    # Vytvoření výstupního adresáře
    os.makedirs(args.output_dir, exist_ok=True)
    setup_matplotlib()

    start_total = time.time()
    print("="*60)
    print("   MAS1 PROJEKT: ANALÝZA KOMPLEXNÍ SÍTĚ V NETWORKX")
    print("="*60)

    # 1. Načtení dat
    G, df_target = load_network_data(args.data_dir)

    # 2. Základní vlastnosti (2.a.i, 2.a.ii)
    stats_basic = analyze_basic_properties(G, args.output_dir)

    # 3. Souvislost a vzdálenosti (2.a.v)
    stats_conn = analyze_connectivity(G, args.output_dir, sample_size=args.sample_cc)

    # 4. Shlukování a shlukovací efekt (2.a.iv)
    stats_clust = analyze_clustering(G, args.output_dir)

    # 5. Centrality (2.a.iii)
    centralities = analyze_centralities(G, df_target, args.output_dir, 
                                        sample_bc=args.sample_bc, sample_cc=args.sample_cc)

    # 6. Vizualizace hubů (2.a.vi)
    core_viz = visualize_network_hubs(G, df_target, centralities, args.output_dir)

    # 7. Komunitní analýza (2.b.i, 2.b.ii, 2.b.iii)
    communities = analyze_communities(G, df_target, args.output_dir, core_viz=core_viz)

    # 8. Globální vizualizace celé sítě (všech 22 470 uzlů)
    visualize_whole_network(G, df_target, communities, args.output_dir)

    # 9. Export do Gephi (GEXF)
    if not args.skip_gephi:
        export_to_gephi(G, df_target, centralities, communities, args.output_dir)

    # 10. Generování souhrnu a finálního PDF reportu
    generate_summary_report(
        stats_basic, stats_conn, stats_clust, centralities, communities, args.output_dir,
        login=args.login, author=args.author, skip_pdf=args.skip_pdf
    )

    print("\n" + "="*60)
    print(f"[✓] VŠECHNY DÍLČÍ KROKY DOKONČENY ZA {time.time()-start_total:.2f} s")
    print(f"[✓] Výsledné grafy a souhrnný report jsou v adresáři: {args.output_dir}/")
    print("="*60)


if __name__ == "__main__":
    main()
