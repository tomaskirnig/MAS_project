# Výsledky strukturální a komunitní analýzy sítě Facebook Large Page-Page Network
**Předmět:** MAS1 (Metody analýzy sítí)  
**Dataset:** Facebook Large Page-Page Network (`musae_facebook`)  
**Datum generování:** 06.12.2026 17:03:38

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
| **Počet vrcholů** | $\|V\|$ | **22 470** | Celkový počet analyzovaných stránek |
| **Počet hran** | $\|E\|$ | **170 823** | Celkový počet vzájemných propojení |
| **Hustota sítě** | $H$ | **0,000677** | Typická řídká reálná síť ($H \ll 1$) |
| **Průměrný stupeň** | $\langle d \rangle$ | **15,20** | Průměrná stránka má zhruba 15 sousedů |
| **Směrodatná odchylka stupně** | $\sigma_d$ | **26,41** | Vysoká variabilita daná přítomností hubů |
| **Medián stupně** | $d_{med}$ | **7,0** | Polovina stránek má 7 a méně propojení (asymetrie) |
| **Minimální stupeň** | $d_{min}$ | **1** | Nejméně propojený uzel |
| **Maximální stupeň (Hub)** | $d_{max}$ | **709** | Největší centrum propojení (*U.S. Army*) |
| **Počet komponent** | – | **1** | Síť tvoří jedinou obří komponentu (*Giant Component*, 100 % uzlů) |
| **Průměrný shlukovací koef.** | $C^{(2)}$ | **0,3597** | Silné lokální shlukování (váží více uzly s malým stupněm) |
| **Globální tranzitivita** | $C^{(1)}$ | **0,2323** | Podíl uzavřených trojúhelníků v síti (váží více huby) |
| **Odhad průměrné vzdálenosti** | $L$ | **4,93** | Vlastnost malého světa (*Small-World*, $L \approx \log |V| / \log \langle d \rangle$) |
| **Odhad průměru sítě** | $D$ | **13** | Největší zjištěná nejkratší vzdálenost ve vzorku 150 uzlů |

### Interpretace distribuce stupňů a shlukovacího efektu
1. **Distribuce stupňů (CCDF + MLE + KS test):** Rozdělení je silně pravostranně zešikmené (*heavy-tail*). Pro chvost distribuce ($d \ge d_0 = 56$, 1 105 uzlů) dává odhad metodou maximální věrohodnosti (MLE) nad doplňkovou distribuční funkcí CCDF exponent $\alpha = 3,19$ s Kolmogorovovou–Smirnovovou odchylkou $D_{KS} = 0,0216$ (oproti Poissonovu rozdělení s $D_{KS} = 0,5297$).
2. **Shlukovací efekt $C(d)$:** Pro vrcholy s $d \le 1$ je lokální koeficient $0$ (do průměru $C^{(2)}$ je započteno všech 22 470 uzlů). Průměrný shlukovací koeficient vykazuje zřetelný klesající trend s rostoucím stupněm $d$: malé uzly ($2 \le d < 20$) tvoří husté lokální shluky ($C \approx 0{,}38\text{–}0{,}44$), kdežto velké huby ($d > 300$) mají nízké shlukování ($C < 0{,}10$; pro $d > 150$ klesá průměr na ~0,13), protože propojují vzájemně nesouvisející skupiny.

---

## 3. Analýza centralit a klíčové entity (Krok 2.a.iii)
*Poznámka: Degree Centrality a PageRank jsou vypočteny přesně; časově náročné cestovní centrality Betweenness (250 náhodných zdrojových uzlů) a Closeness (150 náhodných zdrojových uzlů) jsou odhadnuty vzorkováním.*

### TOP 10 entit podle Degree Centrality (nejvíce přímých propojení)
```
 Pořadí    ID                                   Název stránky  Kategorie  Stupeň    Skóre
      1 16895                                       U.S. Army government     709 0.031555
      2 19743                                 The White House government     678 0.030175
      3 21729                           The Obama White House government     659 0.029329
      4 14497                        U.S. Army Chaplain Corps government     650 0.028929
      5  1387 Honolulu District, U.S. Army Corps of Engineers government     504 0.022431
      6 10379                        U.S. Department of State government     468 0.020829
      7 19347        FEMA Federal Emergency Management Agency government     448 0.019939
      8 21120                             European Parliament government     417 0.018559
      9  2442                     Army Training Network (ATN) government     408 0.018158
     10  8139                       Defense Commissary Agency government     387 0.017224
```

### TOP 10 entit podle Betweenness Centrality (klíčové mosty)
```
 Pořadí    ID            Název stránky  Kategorie  Stupeň    Skóre
      1   701                 Facebook    company     380 0.111830
      2 11003             Barack Obama politician     341 0.087209
      3 19743          The White House government     678 0.038109
      4 21729    The Obama White House government     659 0.037728
      5 21120      European Parliament government     417 0.033251
      6 18819              Niels Annen politician     199 0.026812
      7 13294      European Commission government     330 0.019748
      8 17983                      CNN    company     167 0.018722
      9  8482                     NATO government     222 0.017390
     10 10379 U.S. Department of State government     468 0.016649
```

### TOP 10 entit podle Closeness Centrality (nejkratší dosah ke zbytku sítě)
```
 Pořadí    ID              Název stránky  Kategorie  Stupeň    Skóre
      1 19743            The White House government     678 0.322581
      2 21729      The Obama White House government     659 0.322581
      3   701                   Facebook    company     380 0.322581
      4 11003               Barack Obama politician     341 0.319149
      5 22171        U.S. Embassy Ottawa government     330 0.307377
      6 10379   U.S. Department of State government     468 0.306748
      7 17983                        CNN    company     167 0.305499
      8  8482                       NATO government     222 0.301205
      9 16895                  U.S. Army government     709 0.298805
     10 11657 U.S. Embassy in Mozambique government     199 0.298211
```

### TOP 10 entit podle PageRanku (globální autority sítě)
```
 Pořadí    ID          Název stránky  Kategorie  Stupeň    Skóre
      1   701               Facebook    company     380 0.001325
      2 16809 Sir Peter Bottomley MP politician     174 0.001208
      3 10440           Harish Rawat politician      44 0.001057
      4 19743        The White House government     678 0.001011
      5 21729  The Obama White House government     659 0.000984
      6 11003           Barack Obama politician     341 0.000922
      7 20415       Joachim Herrmann politician     320 0.000921
      8 16895              U.S. Army government     709 0.000896
      9 21120    European Parliament government     417 0.000878
     10 14650          Manfred Weber politician     326 0.000865
```

### Interpretace centralit
- **Facebook (ID 701)** a **Barack Obama (ID 11003)** dominují v Betweenness Centrality a tvoří hlavní informační mosty mezi odlišnými částmi sítě.
- V Degree Centrality vede **U.S. Army (ID 16895)** se 709 vazbami, ale v Betweenness se do první desítky nedostala — její vazby zůstávají převážně uvnitř armádních a vládních institucí. Nulovou Betweenness má **4 990 uzlů (22,2 %)**, přes které nevede žádná nejkratší cesta mezi 250 vzorkovanými uzly.

---

## 4. Analýza komunitní struktury (Krok 2.b)

Porovnání dvou rychlých algoritmů pro síť s 22 470 uzly (náročnější metody jako Girvan–Newman $O(n^3)$ či CPM zde nejsou výpočetně vhodné):
1. **Algoritmus Louvain (`resolution = 1`, `seed = 42`):** Víceúrovňová hladová optimalizace modularity $Q$ ($O(n \log n)$).
2. **Label Propagation (LPA, `seed = 42`):** Asynchronní šíření lokálních štítků mezi sousedy ($O(m)$).

| Metrika | Algoritmus 1: Louvain | Algoritmus 2: Label Propagation (LPA) |
| :--- | :--- | :--- |
| **Hodnota modularity (Q)** | **0,8074** | **0,7340** |
| **Počet nalezených komunit** | **60** | **1 411** |
| **Maximální velikost komunity** | **3 830 uzlů** | **3 080 uzlů** |
| **Minimální velikost komunity** | **6 uzlů** | **2 uzly** |
| **Průměrná velikost komunity** | **374,5 uzlu** | **15,9 uzlu** |
| **Medián velikosti komunity** | **154,0 uzlu** | **4,0 uzlu** |

### Interpretace komunitní struktury
- **Algoritmus Louvain** dosahuje vysoké modularity ($Q = 0,8074$), což znamená výrazně vyšší podíl hran uvnitř komunit oproti náhodnému přepojení se zachováním stupňů (s vědomím tzv. *resolution limit*, kdy maximalizace $Q$ může slučovat malé komunity na velkých sítích).
- **Label Propagation (LPA)** dosahuje modularity $Q = 0,7340$ a rozpadá síť na 1 411 převážně malých mikrokomunit na periferii.

### Ověření výzkumných otázek
- **Propojování uvnitř kategorií (asortativita):** **88,53 %** všech hran (151 233 ze 170 823) spojuje stránky stejného typu (kategoriální asortativita $r = 0,8206$). Nejsilněji se uvnitř uzavírají vazby vládních institucí (91,5 %) a politiků (86,8 %).
- **Vztah komunit a kategorií:** Louvain rozdělil síť do 60 komunit místo pouhých 4 kategorií `page_type` — komunity jdou napříč kategoriemi podle tématu a regionu (např. největší komunita (3 830 uzlů) spojuje firmy (65,2 %) s TV pořady (33,2 %), další mísí vládní instituce s politiky téhož státu).

---

## 5. Přehled vygenerovaných výstupů
Všechny soubory jsou uloženy v adresáři `output/`:
1. `1_distribuce_stupnu.png` – Histogram stupňů + log-log doplňková distribuční funkce CCDF (MLE odhad + KS test).
2. `3_shlukovaci_efekt.png` – Závislost shlukovacího koeficientu $C(d)$ na stupni $d$ (lineární a semilog-x).
3. `4_distribuce_centralit.png` – Rozdělení četností jednotlivých měr centralit.
4. `5_vizualizace_center_hubu.png` – Podgraf jádra TOP 57 propojených hubů (výběr podle PageRanku) podle kategorií stránek.
5. `6_distribuce_komunit.png` – Společný CCDF graf distribuce velikostí komunit (Louvain vs. LPA).
6. `7_vizualizace_komunit.png` – Totožný podgraf jádra (TOP 57 hubů) obarvený podle komunit algoritmu Louvain.
7. `8_vizualizace_cele_site.png` – Schématická komunitní vizualizace celé sítě (22 470 uzlů, vzorek 45 000 hran).
8. `facebook_network_full.gexf` – Export sítě pro Gephi se všemi vypočtenými atributy.
