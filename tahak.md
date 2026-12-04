# Tahák k obhajobě projektu MAS1: Analýza sítě Facebooku + přehled pojmů

> **Jak používat:** Část 1 vysvětluje přímo tvůj projekt (`musae_facebook`). Část 2 shrnuje obecné pojmy, vzorce a modely z MAS1 ke zkoušce nebo doplňujícím otázkám.

---

## ⚡ Obhajoba za 60 sekund

1. **Data:** Neorientovaná, nevážená jednoduchá síť **22 470** ověřených facebookových stránek propojených **170 823** vzájemnými lajky (po odstranění 179 smyček).
2. **Bezškálový malý svět:** Hustota je jen $H = 0{,}068\,\%$, ale síť tvoří jedinou obří komponentu a odhad průměrné vzdálenosti je $L = 4{,}93$ kroku; konec distribuce stupňů (CCDF + MLE pro $d \ge 56$) má $\alpha = 3{,}19$ ($D_{KS} = 0{,}0216$ oproti Poissonu $0{,}5297$).
3. **Shlukování:** Průměrný lokální koeficient $C^{(2)} = 0{,}3597$ ($C^{(1)} = 0{,}2323$) je **přes 530× vyšší** než v náhodné síti a $C(d)$ klesá s rostoucím stupněm $d$.
4. **Centrality:** V počtu sousedů vede *U.S. Army* (**709**), ale hlavní informační mosty (Betweenness) jsou *Facebook* (**0,11183**) a *Barack Obama* (**0,08721**).
5. **Komunity:** **Louvain** rozdělil síť do **60** tematických makrokomunit ($Q = 0{,}8074$), kdežto **LPA** ji na periferii rozpadl na **1 411** malých skupin ($Q = 0{,}7340$).

---

# ČÁST 1: Vysvětlení projektu (`musae_facebook`)

## 1.1 Dataset v 5 bodech

1. **Zdroj:** `musae_facebook` (Rozemberczki et al., 2019), sesbíráno přes Facebook Graph API v listopadu 2017 (MUSAE / SNAP).
2. **Vrcholy ($|V|$):** **22 470** oficiálních ověřených facebookových stránek.
3. **Hrany ($|E|$):** **170 823** vzájemných označení „To se mi líbí“ (*mutual likes*) po odstranění **179 smyček** (*self-loops*) ze zdrojových 171 002 hran.
4. **Typ grafu:** Neorientovaný, nevážený, jednoduchý (*simple graph* – bez smyček a multihran).
5. **Kategorie (`page_type`):** `politician` (politici), `government` (vládní/mezinárodní instituce, armáda), `company` (firmy a značky), `tvshow` (TV pořady).

---

## 1.2 Globální vlastnosti a struktura sítě

| Metrika | Naměřená hodnota | Co to znamená v praxi |
| :--- | :--- | :--- |
| **Vrcholy / Hrany** | $|V| = 22\,470$, $|E| = 170\,823$ | Velikost analyzované sítě stránek a vzájemných lajků |
| **Hustota ($H$)** | **0,000677** (**0,068 %**) | Typická řídká síť (*sparse*) – existuje zlomek možných hran |
| **Stupeň ($d$)** | Průměr $\langle d \rangle = \mathbf{15{,}20 \pm 26{,}41}$, medián **7,0**, min **1**, max **709** | Většina stránek má do 7 vazeb, maximum má *U.S. Army* (709) |
| **Mocninný odhad (CCDF)** | $\alpha = \mathbf{3{,}19}$ (MLE pro $d \ge 56$, $n = 1\,105$), $D_{KS} = \mathbf{0{,}0216}$ | Konec distribuce sedí na mocninné rozdělení (Poisson má $D_{KS} = \mathbf{0{,}5297}$) |
| **Souvislost** | **1 obří komponenta** (*Giant Component*, 100 % uzlů), $L = \mathbf{4{,}93}$, $D = \mathbf{13}$ | Plně propojený **malý svět** (*small-world*); 13 je **spodní odhad** ze vzorku 150 uzlů |
| **Shlukování** | $C^{(2)} = \mathbf{0{,}3597}$ (36,0 %), $C^{(1)} = \mathbf{0{,}2323}$ (23,2 %) | **> 530× vyšší** než náhodný graf ($\approx H = 0{,}00068$); $CC = 0$ pro $d \le 1$ (průměr ze všech 22 470 uzlů) |

* **Proč je průměr (15,20) víc než dvojnásobný oproti mediánu (7,0)?** Polovina stránek má 7 a méně sousedů, ale malá skupina hubů se stovkami vazeb táhne průměr vysoko nahoru.
* **Proč shlukování $C(d)$ klesá se stupněm $d$?** Malé uzly ($d < 20$) mají $C \approx 0{,}40\text{–}0{,}50$ uvnitř uzavřených skupin; velké huby ($d > 150$) mají $C < 0{,}10$, protože propojují vzájemně nesouvisející skupiny. Vyšší rozptyl nad $d = 112$ je dán malým počtem uzlů (`< 10` uzlů pro stupeň).

---

## 1.3 Centrality: kdo vyhrál a proč

| Typ centrality | Co měří | Výpočet v projektu | TOP výsledky v datech |
| :--- | :--- | :--- | :--- |
| **Degree** | Počet přímých sousedů | Přesně | 1. **U.S. Army** (709; 0,03156)<br>2. **The White House** (678; 0,03018)<br>3. **The Obama White House** (659) |
| **Betweenness** | Podíl nejkratších cest přes uzel (most) | Odhad: vzorek 250 zdrojových uzlů | 1. **Facebook** (0,11183; d=380)<br>2. **Barack Obama** (0,08721; d=341)<br>3. **The White House** (0,03811) |
| **Closeness** | Převrácená průměrná vzdálenost ke všem | Odhad: vzorek 150 zdrojových uzlů | 1.–3. **The White House**, **The Obama White House**, **Facebook** (shodně **0,32258**) |
| **PageRank** | Prestiž uzlu podle významu odkazujících | Přesně ($\alpha = 0{,}85$) | 1. **Facebook** (0,00133)<br>2. **Sir Peter Bottomley MP** (0,00121; d=174)<br>3. **Harish Rawat** (0,00106; d=44) |

* **Klíčový kontrast:** *U.S. Army* má nejvyšší stupeň (709), ale není v TOP 10 Betweenness — její vazby zůstávají uvnitř armádních a vládních stránek USA. Nulovou Betweenness má **4 990 uzlů (22,2 %)**, přes které nevede žádná nejkratší cesta mezi 250 vzorkovanými uzly. *Eigenvector centrality* se v kódu počítá pouze pro export do `.gexf`.

---

## 1.4 Komunity: Louvain vs. Label Propagation (LPA)

| Metrika | 1. Louvain | 2. Label Propagation (LPA) |
| :--- | :--- | :--- |
| **Princip** | Víceúrovňová optimalizace modularity $Q$ (`resolution = 1`, `seed = 42`) | Lokální přebírání nejčastějšího štítku sousedů (`seed = 42`) |
| **Modularita ($Q$)** | **0,8074** | **0,7340** |
| **Počet komunit** | **60** | **1 411** |
| **Max / Min velikost** | **3 830** / **6** uzlů | **3 080** / **2** uzly |
| **Průměr / Medián velikosti** | **374,5** / **154,0** uzlu | **15,9** / **4,0** uzlu |

* **Závěr:** Louvain dává **60** přehledných tematických makrokomunit ($Q = 0{,}8074$ výrazně převyšuje nulu = mnohem více vnitřních hran než v náhodně přepojeném grafu se stejnými stupni), kdežto LPA se na řídké periferii rozpadá na stovky drobných dvojic a mikrokomunit.

---

## 1.5 Dvě vlastní výzkumné otázky

1. **Lajkují se stránky hlavně uvnitř stejné kategorie?**
   **Ano:** **88,53 %** všech hran (151 233 ze 170 823) vede uvnitř téhož `page_type` (kategoriální asortativita $r = 0{,}8206$, viz `pr10`). Nejvíc uzavřené jsou `government` (**84,3 %**) a `politician` (**76,7 %**).
2. **Kopírují Louvain komunity jen 4 kategorie `page_type`?**
   **Ne:** Louvain rozdělil síť do **60** jemnějších komunit podle tématu a regionu. Největší komunita (3 830 uzlů) mísí firmy (**65,2 %**) s TV pořady (**33,2 %**) a další spojují vládní instituce s politiky téhož regionu.

---

## 1.6 Přehled výstupů a grafů

1. **Odevzdávaný PDF report a data:** `MAS1 analýza KIR0041.pdf` (7 stran), `output/vysledky_analyzy_report.md`, `output/analyza_data.json`.
2. **Grafy distribucí:** `1_distribuce_stupnu.png` (histogram + log-log CCDF), `3_shlukovaci_efekt.png` ($C(d)$ lineárně i semilog-x s rozlišením průměrů z `< 10` / `≥ 10` uzlů), `4_distribuce_centralit.png` (vč. `BC = 0: 22,2 %`), `6_distribuce_komunit.png` (společný log-log CCDF graf Louvain vs. LPA) *(pozn.: `2_komponenty_distribuce.png` záměrně neexistuje, protože síť má jedinou komponentu)*.
3. **Vizualizace jádra a celé sítě:** `5_vizualizace_center_hubu.png` a `7_vizualizace_komunit.png` (totožný podgraf jádra 57 propojených hubů podle PageRanku – barva podle `page_type`, resp. Louvainu), `8_vizualizace_cele_site.png` (schématická komunitní mapa všech 22 470 uzlů se vzorkem 45 000 hran).
4. **Export pro Gephi:** `output/facebook_network_full.gexf` (uzly se stupněm, všemi 5 centralitami i ID komunit).

---

## 1.7 Nejčastější záludné otázky u obhajoby

<details>
<summary><b>1. Proč je průměr sítě 13 jen spodní odhad?</b></summary>

Počítal se jako maximum ze nejkratších cest z náhodného vzorku **150 uzlů**. Přesný výpočet všech dvojic pro 22 470 uzlů ($O(|V|(|V|+|E|))$) by trval příliš dlouho; skutečný průměr může být $\ge 13$, nikdy ne menší.
</details>

<details>
<summary><b>2. Proč se vzorkovaly Betweenness (250 uzlů) a Closeness (150 uzlů)?</b></summary>

Přesný výpočet všech nejkratších cest (All-Pairs BFS) má na neváženém grafu složitost $\mathcal{O}(n(n+m))$, což by na 22 470 uzlech trvalo desítky minut. Náhodné vzorkování zdrojových uzlů (viz `pr9` sampling) zrychlí výpočet na sekundy při zachování hlavních lídrů. V úzkém intervalu Closeness (důsledek malého světa $\sim \log n$, viz `pr2`) ale vzorkování vysvětluje i shodu TOP 3 na hodnotě `0,32258`.
</details>

<details>
<summary><b>3. Proč U.S. Army vede v Degree (709), ale není v TOP 10 Betweenness?</b></summary>

Protože většina jejích sousedů leží uvnitř téže oblasti (armáda a vládní instituce USA). Nejkratší cesty mezi různými komunitami vedou přes univerzální mosty jako *Facebook* nebo *Barack Obama*.
</details>

<details>
<summary><b>4. Jak může být Harish Rawat (stupeň 44) třetí v PageRanku?</b></summary>

PageRank (v `pr2` uveden mezi centralitami vycházejícími ze stupňů) nehodnotí jen počet hran, ale vážený vliv sousedů dělený jejich stupněm ($\alpha = 0{,}85$). Uzavřená skupina nebo napojení na důležité uzly s málo odchozími vazbami dává vysoké skóre i při nižším stupni.
</details>

<details>
<summary><b>5. Proč LPA místo Girvan–Newman, CPM nebo Walktrap?</b></summary>

Zadání požaduje alespoň dva různé komunitní algoritmy. Girvan–Newman má složitost $\mathcal{O}(n^3)$ (až $m$-krát přepočet edge betweenness, v `pr4` jen pro stovky uzlů) a CPM hledá maximální kliky ($\mathcal{O}(3^{n/3})$). **LPA** má lineární složitost $\mathcal{O}(m)$ na iteraci (asynchronně přebírá nejčastější štítek sousedů) a vytváří ostrý kontrast k Louvainu: na řídké periferii se rozpadne na **1 411** mikrokomunit, zatímco Louvain globálně optimalizuje modularitu do **60** makrokomunit.
</details>

<details>
<summary><b>6. Co je „resolution limit“ modularity a proč Q = 0,8074 nelze srovnávat s jinou sítí?</b></summary>

Dle `pr4` (slidy 20–21) maximální možná modularita roste s velikostí sítě a počtem dobře oddělených komunit, proto se $Q$ nemá srovnávat mezi sítěmi velmi odlišných velikostí. Zároveň má maximalizace modularity tzv. **resolution limit**: může slučovat malé komunity pod určitý práh (závislý na $m$ a propojenosti) do větších celků, nebo naopak dělit velké komunity.
</details>

<details>
<summary><b>7. Proč je C^(2) = 0,3597 větší než tranzitivita C^(1) = 0,2323?</b></summary>

Dle `pr3` (slidy 4–5) $C^{(2)} = \frac{1}{n}\sum_i C_i$ přikládá stejnou váhu každému uzlu (tedy zvýhodňuje četné uzly s malým stupněm, které mají vysoký CC kolem 0,4–0,5), zatímco $C^{(1)} = \frac{3 \times \text{počet trojúhelníků}}{\text{počet spojených trojic}}$ dává větší váhu uzlům s vysokým stupněm (hubům, které mají CC nízký, pod 0,1).
</details>

<details>
<summary><b>8. Jak vznikl Obrázek 7 (celá síť)?</b></summary>

Nejde o force-directed layout přes všech 22 470 uzlů (ten by byl nečitelný), ale o **schématické komunitní rozmístění**: 10 největších Louvain komunit na kružnici (zbytek na okraji) + vykreslení náhodného vzorku **45 000 hran** (z celkových 170 823) pro čitelnost meziskupinových vazeb.
</details>

<details>
<summary><b>9. Jak vysvětlit CCDF, d_min = 56, MLE (α = 3,19) a D_KS = 0,0216 na Obr. 1?</b></summary>

* **CCDF $F(d) = P(D \ge d)$:** Podíl stránek s **alespoň** $d$ sousedy — sčítání vyhlazuje šum u velkých stupňů (`pr8` vyžaduje pro power-law použít CCDF).
* **Práh $d_{\min} = 56$ ($n = 1\,105$ uzlů):** Reálné sítě sledují mocninný zákon až na chvostu; skript zkusil prahy $2\text{–}100$ a vybral ten s nejmenší odchylkou $D_{KS}$.
* **MLE + KS test (`pr9`):** Metoda maximální věrohodnosti odhadne $\alpha = 3{,}19$; Kolmogorovův–Smirnovův test $D_{KS} = \max_d |F_{\text{emp}} - F_{\text{theo}}| = 0{,}0216$ (2,2 % odchylka oproti 53,0 % u Poissonova rozdělení $D_{KS} = 0{,}5297$).
</details>

<details>
<summary><b>10. Co znamenají tmavé vs. světlé body na Obr. 2 („Průměr z ≥ 10 uzlů“ vs. „&lt; 10 uzlů“)?</b></summary>

Barva neříká velikost stupně $d$, ale **z kolika stránek** je daný bod $C(d)$ zprůměrován. Tmavé body = průměr z alespoň 10 stránek (spolehlivý trend až po $d = 112$), světlé body = průměr jen z 1–9 stránek (proto u vyšších stupňů roste rozptyl).
</details>

<details>
<summary><b>11. Co přesně měří kategoriální asortativita r = 0,8206 v sekci 8.1?</b></summary>

Přímo `pr10`: normalizovaná modularita $r = Q / Q_{\max} \in [-1, 1]$ spočítaná přes atribut `page_type`. Měří, o kolik více hran spojuje stránky stejné kategorie oproti náhodnému přepojení se zachováním stupňů (*homofilie*).
</details>

---
---

# ČÁST 2: Pojmy a obecné základy analýzy sítí (MAS1)

## 2.1 Základní pojmy a vzorce

1. **Graf a čištění (*simple graf*):** Skládá se z vrcholů ($n = |V|$) a hran ($m = |E|$). Před analýzou odstraňujeme **smyčky** (*self-loops*, hrana z uzlu do sebe) a **multihrany** (paralelní hrany).
2. **Hustota ($H$):** Poměr existujících a možných hran: $H = \frac{2m}{n(n-1)} \in [0, 1]$. **Řídký graf** (*sparse*) má $m = \mathcal{O}(n)$ (téměř všechny reálné sítě); **hustý** (*dense*) má $m = \Theta(n^2)$.
3. **Stupeň vrcholu ($d_i$):** Počet přímých sousedů (u orientovaných sítí *in-degree* a *out-degree*). Průměrný stupeň neorientované sítě je $\langle d \rangle = \frac{2m}{n}$.
4. **Souvislost a komponenty:** Souvislá komponenta je samostatný „ostrov“, kde mezi každými dvěma uzly vede cesta. Reálné sítě mívají jednu **obří komponentu** (*Giant Component*).

### Vzdálenosti v síti (příklad na `A — B — C — D`)

| Pojem | Pro koho | Operace | Česky / intuice | Příklad na `A—B—C—D` |
| :--- | :--- | :--- | :--- | :--- |
| **Vzdálenost** $d(u,v)$ | **2 uzly** | nejkratší cesta | Kolik kroků z $u$ do $v$? | $d(A, C) = 2$, $d(A, D) = 3$ |
| **Excentricita** $e(v)$ | **1 uzel** | **MAX** | Nejdál z uzlu $v$ ($\max_u d(v,u)$) | $e(B) = 2$, $e(A) = 3$ |
| **Prům. vzdálenost uzlu** $l_i$ | **1 uzel** | **PRŮMĚR** | Průměrně daleko z uzlu $v$ *(převrácená = Closeness)* | $l_B = \frac{1+1+2}{3} = 1{,}33$ |
| **Průměr sítě** (*diameter*) $D$ | **celá síť** | **MAX** | Nejdelší cesta v síti ($\max_v e(v)$) | $D = 3$ *(poloměr $= \min e(v) = 2$)* |
| **Průměrná vzdálenost sítě** $\mu_L$ | **celá síť** | **PRŮMĚR** | Průměr všech dvojic: $\mu_L = \frac{2}{n(n-1)}\sum_{i<j} d(v_i, v_j)$ | $\mu_L = \frac{1+1+1+2+2+3}{6} = 1{,}67$ |

* **Hlavní chyták v češtině:** **Průměr sítě (*diameter*)** = jako průměr kružnice (**MAX**); **Průměrná vzdálenost ($\mu_L$)** = **aritmetický průměr** všech cest.

---

## 2.2 Tři pilíře reálných sítí

1. **Bezškálovost (*Scale-Free*, mocninný zákon):** Stupně se neřídí Gaussovým zvonem, ale $p(d) \sim d^{-\alpha}$ (u reálných sítí typicky $2 \le \alpha \le 3$, často až od $d_{\min}$). Rozdělení je silně pravostranně zešikmené (*heavy-tail*), v log-log grafu tvoří přímku a průměr není reprezentativní měřítko (*scale*).
   * *Tři způsoby zápisu distribuce:* **PMF** $P(X = d)$, **CDF** $P(X \le d)$ a **CCDF** $P(X \ge d)$ — pro odhad mocninného zákona použijeme **CCDF** (`pr8`) + MLE a Kolmogorovův–Smirnovův test $D = \max_x |P(x) - Q(x)|$ (`pr9`).
2. **Malý svět (*Small-World*):** Průměrná vzdálenost roste jen logaritmicky s velikostí sítě ($L \approx \frac{\log n}{\log \langle d \rangle} \ll n$), přestože je síť řídká a vysoce shlukovaná („6 stupňů odloučení“).
3. **Shlukování:** Lokální shlukovací koeficient $C_i = \frac{2e_i}{d_i(d_i - 1)}$ měří hustotu trojúhelníků u uzlu $i$. Průměrný CC je $C^{(2)} = \frac{1}{n}\sum_i C_i$ (váží malé uzly), globální **tranzitivita** je $C^{(1)} = \frac{3 \times \text{počet trojúhelníků}}{\text{počet spojených trojic}}$ (váží huby). Pokles $C(d)$ ukazuje, že malé uzly tvoří husté shluky, zatímco huby propojují různé skupiny.

---

## 2.3 Centrality — srovnání a pasti

| Centralita | Intuice a vzorec | Výhoda | Slabina / past |
| :--- | :--- | :--- | :--- |
| **Degree** | Počet přímých hran ($k_i$) | Okamžitý, triviální výpočet | Vidí jen přímé sousedy (ignoruje globální polohu) |
| **Closeness** | $C_i = \frac{n}{\sum_j d_{ij}}$ (rychlost dosahu ke všem) | Měří rychlost šíření zpráv z uzlu | Malý rozptyl hodnot (nestabilní pořadí); selhává při nesouvislosti ($d=\infty \Rightarrow C_i=0$) |
| **Harmonic Closeness** | $C'_i = \frac{1}{n-1}\sum_{j\neq i}\frac{1}{d_{ij}}$ | Funguje i v nesouvislých sítích ($\frac{1}{\infty}=0$) | V praxi méně rozšířená |
| **Betweenness** | $x_i = \sum_{s,t}\frac{n_{st}^i}{g_{st}}$ (podíl nejkratších cest přes $i$) | Najde klíčové **mosty**; velký rozptyl = stabilní pořadí | Výpočetně drahá (na velkých grafech se vzorkuje) |
| **Eigenvector / PageRank** | Váha uzlu roste s váhou jeho sousedů | Odlíší skutečnou autoritu od pouhého počtu vazeb | PageRank dělí vliv výstupním stupněm a přidává tlumicí faktor $\alpha \approx 0{,}85$ (řeší „slepé uličky“) |

> **Důležité pravidlo:** Centrality **nejsou formálně metriky** a **obecně spolu nekorelují** — uzel spojující dvě velké kliky může mít stupeň pouze 2 (nízký Degree), ale obrovský Betweenness.

---

## 2.4 Komunity, modularita a asortativita (4 body)

1. **Komunita:** Podskupina uzlů s hustými vazbami uvnitř a řídkými vazbami navenek.
2. **Modularita ($Q$):** $Q = \frac{1}{2m}\sum_{i,j}\left(A_{ij}-\frac{d_i d_j}{2m}\right)\delta(c_i,c_j) \in [-0{,}5; 1)$. Porovnává podíl hran uvnitř komunit oproti náhodnému přepojení se zachováním stupňů; pozor na *resolution limit* (slučování malých komunit) a nesrovnatelnost napříč různě velkými sítěmi.
3. **Hlavní algoritmy:** **Louvain** (hladová víceúrovňová optimalizace $Q$, $\mathcal{O}(n\log n)$), **Walktrap** (náhodná procházka), **Girvan–Newman** (odebírání hran s nejvyšším edge betweenness, $\mathcal{O}(n^3)$, max stovky uzlů), **CPM** (překrývající se $k$-kliky), **Kernighan–Lin** (dělení grafu na 2 části); mimo přednášky pak rychlý lokální **LPA** ($\mathcal{O}(m)$).
4. **Asortativita ($r \in [-1, 1]$):** Sklon uzlů spojovat se s podobnými uzly (podle stupně nebo kategoriálního atributu jako $Q/Q_{\max}$, *homofilie*). $r > 0$ = asortativní (sociální sítě), $r < 0$ = disasortativní (Internet, biologické sítě).

---

## 2.5 Modely sítí, odolnost a síť z tabulky

| Model sítě | Jak vzniká | Shlukování ($C$) | Prům. cesta ($L$) | Distribuce stupňů |
| :--- | :--- | :--- | :--- | :--- |
| **Pravidelná mřížka** | Pevní nejbližší sousedé | Vysoké | Velká | Konstantní (bez hubů) |
| **Erdős–Rényi ($G_{n,p}$)** | Každá hrana nezávisle s pstí $p$ | Nízké ($C \approx p$) | Malá ($\approx \frac{\log n}{\log \langle k \rangle}$) | Poissonovo (bez hubů); práh obří komponenty při $\langle k \rangle = 1$ |
| **Watts–Strogatz** | Kruhová mřížka + přepojení s pstí $p$ | Vysoké pro malé $p$ | Malá (zkratky) | Podobné Poissonu (bez hubů) |
| **Barabási–Albert (BA)** | Růst + preferenční připojování ($p_i \propto k_i$) | Nízké (klesá s $n$) | Velmi malá | Mocninné ($\gamma \approx 3$), **vznikají huby** |

* **Odolnost bezškálových sítí:** Proti **náhodným selháním** jsou velmi odolné (většina uzlů jsou bezvýznamné okraje), ale proti **cílenému útoku na huby** se rychle rozpadnou po odebrání malého procenta nejpropojenějších uzlů.
* **Tvorba sítě z tabulky (vektorová data):**
  1. **Gaussovské jádro:** $K(x,y) = \exp\left(-\frac{\|x-y\|^2}{2\sigma^2}\right)$ převede vzdálenost na podobnost v $(0, 1]$.
  2. **$k$-NN:** Hrana vznikne, pokud je $i$ v $k$ nejbližších sousedech $j$ (nebo obráceně) — nikdo nezůstane izolovaný.
  3. **$\epsilon$-radius:** Hrana pro $\|x_i - x_j\| \le \epsilon$ — v řídkých oblastech vznikají izolované uzly, v hustých přebytek hran.
