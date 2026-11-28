# Tahák k obhajobě projektu MAS1: Analýza sítě Facebooku + přehled pojmů

> **Jak používat:** Část 1 vysvětluje přímo tvůj projekt (`musae_facebook`). Část 2 shrnuje obecné pojmy, vzorce a modely z MAS1 ke zkoušce nebo doplňujícím otázkám.

---

## ⚡ Obhajoba za 60 sekund

1. **Data:** Neorientovaná, nevážená síť **22 470** ověřených facebookových stránek propojených **170 823** vzájemnými lajky (po odstranění 179 smyček).
2. **Bezškálový malý svět:** Hustota je jen **0,068 %**, ale síť je 100% souvislá a průměrná cesta měří **4,93** kroku; stupně sledují mocninný zákon $P(k) \sim k^{-2{,}28}$.
3. **Shlukování a hierarchie:** Průměrné shlukování $\langle CC \rangle = 0{,}3597$ je **přes 530× vyšší** než v náhodné síti a klesá jako $C(k) \sim k^{-0{,}70}$.
4. **Centrality:** V počtu sousedů vede *U.S. Army* (**709**), ale hlavní informační mosty (Betweenness) jsou *Facebook* (**0,11183**) a *Barack Obama* (**0,08721**).
5. **Komunity:** **Louvain** rozdělil síť do **60** čistých makrokomunit ($Q = 0{,}8074$), kdežto **LPA** ji na periferii rozpadl na **1 411** malých skupin ($Q = 0{,}7340$).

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
| **Hustota ($\rho$)** | **0,000677** (**0,068 %**) | Typická řídká síť (*sparse*) – existuje zlomek možných hran |
| **Stupeň ($k$)** | Průměr **15,20 ± 26,41**, medián **7,0**, min **1**, max **709** | Většina stránek má do 7 vazeb, maximum má *U.S. Army* (709) |
| **Mocninný zákon** | $P(k) \sim k^{-2{,}28}$ pro $k \in [5; 200]$ | Síť je **bezškálová** (*scale-free*) – má silný *heavy-tail* a huby |
| **Souvislost** | **1 komponenta** (100 % uzlů), cesta **4,93**, průměr **13** | Plně propojený **malý svět** (*small-world*); 13 je **spodní odhad** ze vzorku 150 uzlů |
| **Shlukování** | $\langle CC \rangle = 0{,}3597$ (36,0 %), tranzitivita **0,2323** (23,2 %) | **> 530× vyšší** než náhodný graf ($\approx 0{,}00068$); pokles $C(k) \sim k^{-0{,}70}$ ($k \ge 20$) |

* **Proč je průměr (15,20) víc než dvojnásobný oproti mediánu (7,0)?** Polovina stránek má 7 a méně sousedů, ale malá skupina hubů se stovkami vazeb táhne průměr vysoko nahoru.
* **Proč shlukování $C(k)$ klesá se stupněm $k$?** Malé uzly ($k < 20$) mají $C \approx 0{,}40\text{–}0{,}50$ uvnitř uzavřených skupin; velké huby ($k > 150$) mají $C < 0{,}10$, protože propojují nesouvisející skupiny. To dokazuje **hierarchickou modularitu**.

---

## 1.3 Centrality: kdo vyhrál a proč

| Typ centrality | Co měří | Výpočet v projektu | TOP výsledky v datech |
| :--- | :--- | :--- | :--- |
| **Degree** | Počet přímých sousedů | Přesně | 1. **U.S. Army** (709; 0,03156)<br>2. **The White House** (678; 0,03018)<br>3. **The Obama White House** (659) |
| **Betweenness** | Podíl nejkratších cest přes uzel (most) | Odhad: vzorek 250 pivotů | 1. **Facebook** (0,11183; k=380)<br>2. **Barack Obama** (0,08721; k=341)<br>3. **The White House** (0,03811) |
| **Closeness** | Převrácená průměrná vzdálenost ke všem | Odhad: vzorek 150 pivotů | 1.–3. **The White House**, **The Obama White House**, **Facebook** (shodně **0,32258**) |
| **PageRank** | Prestiž podle významu odkazujících uzlů | Přesně ($\alpha = 0{,}85$) | 1. **Facebook** (0,00133)<br>2. **Sir Peter Bottomley MP** (0,00121; k=174)<br>3. **Harish Rawat** (0,00106; k=44) |

* **Klíčový kontrast:** *U.S. Army* má nejvyšší stupeň (709), ale není v TOP 10 Betweenness — její vazby zůstávají uvnitř armádních a vládních stránek USA. *Eigenvector centrality* se v kódu počítá pouze pro export do `.gexf`.

---

## 1.4 Komunity: Louvain vs. Label Propagation (LPA)

| Metrika | 1. Louvain | 2. Label Propagation (LPA) |
| :--- | :--- | :--- |
| **Princip** | Víceúrovňová optimalizace modularity $Q$ | Lokální přebírání nejčastějšího štítku sousedů |
| **Modularita ($Q$)** | **0,8074** | **0,7340** |
| **Počet komunit** | **60** | **1 411** |
| **Max / Min velikost** | **3 830** / **6** uzlů | **3 080** / **2** uzly |
| **Průměr / Medián velikosti** | **374,5** / **154,0** uzlu | **15,9** / **4,0** uzlu |

* **Závěr:** Louvain dává **60** přehledných tematických makrokomunit ($Q > 0{,}7$ = mimořádně silná struktura), kdežto LPA se na řídké periferii rozpadá na stovky drobných dvojic a mikrokomunit.

---

## 1.5 Dvě vlastní výzkumné otázky

1. **Lajkují se stránky hlavně uvnitř stejné kategorie?**
   **Ano:** **88,53 %** všech hran (151 233 ze 170 823) vede uvnitř téhož `page_type` (asortativita kategorií $r = 0{,}8206$). Nejvíc uzavřené jsou `government` (**84,3 %**) a `politician` (**76,7 %**).
2. **Kopírují Louvain komunity jen 4 kategorie `page_type`?**
   **Jen částečně:** Čistota (*purity*) 60 komunit vůči kategoriím je **68,84 %**, ale normalizovaná vzájemná informace je nízká ($NMI = 0{,}2600$). Největší komunita (3 830 uzlů) míchá firmy (**65,2 %**) s TV pořady (**33,2 %**) a další spojují vlády s politiky téhož regionu.

---

## 1.6 Přehled výstupů a grafů

1. **Odevzdávaný PDF report a data:** `MAS1 analýza KIR0041.pdf` (7 stran), `output/vysledky_analyzy_report.md`, `output/analyza_data.json`.
2. **Grafy distribucí:** `1_distribuce_stupnu.png` (histogram + log-log), `3_shlukovaci_efekt.png` ($C(k)$ vs. $k$), `4_distribuce_centralit.png`, `6_distribuce_komunit.png` *(pozn.: `2_komponenty_distribuce.png` záměrně neexistuje, protože síť má jedinou komponentu)*.
3. **Vizualizace jádra a celé sítě:** `5_vizualizace_center_hubu.png` (jádro podle `page_type`), `7_vizualizace_komunit.png` (jádro podle Louvainu), `8_vizualizace_cele_site.png` (mapa všech 22 470 uzlů).
4. **Export pro Gephi:** `output/facebook_network_full.gexf` (uzly se stupněm, všemi 5 centralitami i ID komunit).

---

## 1.7 5 nejčastějších záludných otázek u obhajoby

<details>
<summary><b>1. Proč je průměr sítě 13 jen spodní odhad?</b></summary>

Počítal se jako maximum ze nejkratších cest z náhodného vzorku **150 uzlů**. Přesný výpočet všech dvojic pro 22 470 uzlů ($O(|V|(|V|+|E|))$) by trval příliš dlouho; skutečný průměr může být $\ge 13$, nikdy ne menší.
</details>

<details>
<summary><b>2. Proč se vzorkovaly Betweenness (250 pivotů) a Closeness (150 pivotů)?</b></summary>

Exact Brandes / All-Pairs BFS na grafu se 170 tisíci hranami trvá desítky minut. Vzorkování pivotů (Brandes / Eppstein-Wang) zrychlí výpočet na sekundy při zachování pořadí hlavních lídrů.
</details>

<details>
<summary><b>3. Proč U.S. Army vede v Degree (709), ale není v TOP 10 Betweenness?</b></summary>

Protože většina jejích sousedů leží uvnitř téže oblasti (armáda a vládní instituce USA). Nejkratší cesty mezi různými komunitami vedou přes univerzální mosty jako *Facebook* nebo *Barack Obama*.
</details>

<details>
<summary><b>4. Jak může být Harish Rawat (stupeň 44) třetí v PageRanku?</b></summary>

PageRank nerozhoduje jen počet hran, ale vliv sousedů a to, na kolik dalších stránek tito sousedé odkazují. Uzavřená klika nebo napojení na důležité uzly s málo výstupy dává vysoké skóre i při nižším stupni.
</details>

<details>
<summary><b>5. Proč LPA našlo 1 411 komunit, ale Louvain jen 60?</b></summary>

Louvain globálně maximalizuje modularitu $Q$ a spojuje řídké okraje k větším celkům. LPA jen lokálně šíří nejčastější štítky sousedů, takže se na periferii rozpadá na stovky dvojic a trojic.
</details>

---
---

# ČÁST 2: Pojmy a obecné základy analýzy sítí (MAS1)

## 2.1 Základní pojmy a vzorce

1. **Graf a čištění (*simple graf*):** Skládá se z vrcholů ($n = |V|$) a hran ($m = |E|$). Před analýzou odstraňujeme **smyčky** (*self-loops*, hrana z uzlu do sebe) a **multihrany** (paralelní hrany).
2. **Hustota ($\rho$):** Poměr existujících a možných hran: $\rho = \frac{2m}{n(n-1)} \in [0, 1]$. **Řídký graf** (*sparse*) má $m = \mathcal{O}(n)$ (téměř všechny reálné sítě); **hustý** (*dense*) má $m = \Theta(n^2)$.
3. **Stupeň vrcholu ($k_i$):** Počet přímých sousedů (u orientovaných sítí *in-degree* a *out-degree*). Průměrný stupeň neorientované sítě je $\langle k \rangle = \frac{2m}{n}$.
4. **Souvislost a komponenty:** Souvislá komponenta je samostatný „ostrov“, kde mezi každými dvěma uzly vede cesta. Reálné sítě mívají jednu **obří komponentu** (*Giant Component / LCC*).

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

1. **Bezškálovost (*Scale-Free*, mocninný zákon):** Stupně se neřídí Gaussovým zvonem, ale $P(k) \sim k^{-\gamma}$ (u reálných sítí typicky $2 \le \gamma \le 3$). Rozdělení je silně pravostranně zešikmené (*heavy-tail*), v log-log grafu tvoří přímku a průměr není reprezentativní měřítko (*scale*).
   * *Tři způsoby zápisu distribuce:* **PMF/PDF** $P(X = k)$, **CDF** $P(X \le k)$ a **CCDF** $P(X \ge k)$ — pro odhad mocninného zákona je nejlepší **CCDF**, protože vyhlazuje šum na konci rozdělení.
2. **Malý svět (*Small-World*):** Průměrná vzdálenost roste jen logaritmicky s velikostí sítě ($L \approx \frac{\log n}{\log \langle k \rangle} \ll n$), přestože je síť řídká a vysoce shlukovaná („6 stupňů odloučení“).
3. **Shlukování a hierarchická modularita:** Lokální shlukovací koeficient $C_i = \frac{2e_i}{k_i(k_i - 1)}$ měří, kolik párů sousedů uzlu $i$ je propojeno mezi sebou („přítel mého přítele je můj přítel“). Globální **tranzitivita** je $\frac{3 \times \text{počet trojúhelníků}}{\text{počet trojic}}$. Pokles $C(k) \sim k^{-\alpha}$ značí **hierarchickou modularitu**.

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

## 2.4 Komunity, modularita a asortativita (5 bodů)

1. **Komunita:** Podskupina uzlů s hustými vazbami uvnitř a řídkými vazbami navenek.
2. **Modularita ($Q$):** $Q = \frac{1}{2m}\sum_{i,j}\left(A_{ij}-\frac{k_i k_j}{2m}\right)\delta(c_i,c_j) \in [-0{,}5; 1]$. Porovnává podíl hran uvnitř komunit oproti náhodnému přepojení; $Q > 0{,}3$ značí zřetelné komunity, $Q > 0{,}7$ mimořádně silnou strukturu.
3. **Hlavní algoritmy:** **Louvain** (hladová víceúrovňová optimalizace $Q$, $\mathcal{O}(n\log n)$), **LPA** (lokální šíření štítků, extrémně rychlý, ale fragmentuje periferii), **Walktrap** (náhodná procházka – „opilec zůstane dlouho v hospodě“), **Girvan–Newman** (odebírání hran s nejvyšším edge betweenness, pomalý).
4. **Asortativita ($r \in [-1, 1]$):** Sklon uzlů spojovat se s podobnými uzly (podle stupně nebo kategorie). $r > 0$ = asortativní (sociální sítě, homofilie), $r < 0$ = disasortativní (huby se pojí s malými uzly – technické a biologické sítě), $r \approx 0$ = neutrální.
5. **Shoda komunit s kategoriemi (Čistota vs. NMI):** **Čistota** (*purity*) měří podíl nejčastější třídy v komunitách (roste, když komunit je hodně). **NMI** $\in [0, 1]$ (normalizovaná vzájemná informace) férově penalizuje rozsekání málo kategorií do mnoha komunit.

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
