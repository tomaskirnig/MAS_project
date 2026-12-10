# MAS I — Zkouškový Sprint (ADHD edice)

> ⚡ **Teď hned (60 s):** Přeskoč omáčku, sjeď rovnou na **LEVEL 1**, přečti analogii Excel vs. kontakty a odškrtni první Mini-boss.
> 🧠 **Pravidlo:** Nečti v kuse. Dej **1 Level → Mini-boss → odškrtni `[x]` → 2 min pauza**. Všechny těžké odvození a obří tabulky jsou schované v `📦 Plný detail` (rozklikni jen když chceš).

## 🗺️ Mapa sprintu (~50 min jádro)

- [ ] 🟢 **LEVEL 1 (5 min):** Matice vs. Seznam sousedů + TOP složitosti
- [ ] 🔵 **LEVEL 2 (10 min):** Super otázka — Lokální vs. Globální vlastnosti
- [ ] 🟣 **LEVEL 3 (8 min):** Modularita $Q$ + TOP 5 komunitních algoritmů
- [ ] 🟠 **LEVEL 4 (8 min):** 4 Modely sítí + fázový přechod $G_{n,p}$
- [ ] 🔴 **LEVEL 5 (5 min):** Odolnost sítí — Chyba vs. Útok vs. Domino
- [ ] 🟡 **LEVEL 6 (7 min):** Tabulka → Síť (konstrukce) + Sampling
- [ ] 🏆 **FINAL BOSS (7 min):** 12 vzorců ve 3 blocích + 5 zkouškových kill-shotů

---

## 🟢 LEVEL 1 (5 min): Matice vs. Seznam sousedů

> 🎯 **Co chce u zkoušky:** Srovnat reprezentace grafu, paměť, složitosti operací a výhody/nevýhody.

### ⚡ Jádro: Excel vs. Kontakty v mobilu
- **Matice sousednosti** = **obří Excel tabulka $n \times n$**. Víš okamžitě ($O(1)$), jestli se $u$ a $v$ znají, ale pro 1M lidí platíš terabajty prázdných nul ($\Theta(n^2)$).
- **Seznam sousedů** = **kontakty v mobilu**. U každého člověka máš jen jeho reálné kamarády ($\Theta(n+m)$), ale ověřit jedno konkrétní jméno chvíli trvá ($O(\deg(u))$).
- **Zbylé 2 jedním dechem:** **Matice incidence** ($n \times m$, hodnoty $\{0,1\}$ / $\{1,-1,0\}$, umí multigrafy a orientaci, ale obří paměť $\Theta(nm)$) · **Seznam hran** ($\Theta(m)$, super na uložení/streamy, pomalý dotaz na sousedy).

| TOP 5 operací | Matice sousednosti | Seznam sousedů | Kdo vyhrává? |
|---|---|---|---|
| **Paměť (prostor)** | $\Theta(n^2)$ | $\Theta(n + m)$ | 🟢 **Seznam** *(pro řídké)* |
| **Je $(u)$ spojen s $(v)$?** | $O(1)$ | $O(\deg(u))$ *(setříděný $O(\lg n)$)* | 🟢 **Matice** |
| **Přidání vrcholu** | $O(n^2)$ *(nový řádek+sloupec)* | $O(1)$ amort. | 🟢 **Seznam** |
| **Sousedé vrcholu $(v)$** | $O(n)$ *(celý řádek)* | $O(1) + O(\deg(v))$ | 🟢 **Seznam** |
| **Průchod všech hran** | $O(n^2)$ | $O(n + m)$ | 🟢 **Seznam** |

> 💀 **Chyták:** Reálné sítě jsou téměř vždy **řídké** ($m = O(n)$) → skoro vždy vítězí **Seznam sousedů**! Matice se vyplatí jen pro **husté grafy** ($m = \Theta(n^2)$) nebo maticové výpočty (centrality, mocniny $A$).

<details>
<summary>📦 Plný detail L1: Celá 11-řádková tabulka (pr1 Slide 41), definice matic, úvodní pojmy a všechny časové složitosti (pr1–pr9)</summary>

#### Přesné definice matic (`pr1`)
- **Matice sousednosti ($A$, $n\times n$):** Neorientovaný $A_{ij}=1$ (sousedí), $0$ (jindy). Orientovaný ($PV$=počáteční, $KV$=koncový vrchol): $A_{ij}=1$ ($v_i=PV, v_j=KV$), $0$ (jindy). Odvozené: **matice cen** a **matice vzdáleností** (výstup Floyd–Warshalla).
- **Matice incidence ($B$, $n\times m$):** Neorientovaný $B_{ij}=1$ ($v_i$ inciduje s $h_j$), $0$ (jindy). Orientovaný: $1$ ($v_i=PV$), $-1$ ($v_i=KV$), $0$ (jindy).

#### Kompletní tabulka z `pr1` (Slide 41)
| Operace | Adjacency Matrix | Adjacency List (seznam) |
|---|---|---|
| Přidání vrcholu | $O(n^2)$ *(nový řádek+sloupec)* | $O(1)$ amort. *(přidám prázdný seznam)* |
| Smazání vrcholu | $O(n^2)$ *(nová matice)* | $O(\deg(v))$ až $O(n)$ |
| Přidání hrany | $O(1)$ | $O(1)$ amort. *(do $(u)$; u neor. i do $(v)$)* |
| Smazání hrany | $O(1)$ | $O(\deg(u))$ *(najít a vyhodit)* |
| Je $(u)$ spojen s $(v)$? | $O(1)$ | $O(\deg(u))$ *(setříděný $O(\lg n)$ dle `pr9`)* |
| Seznam sousedů $(v)$ | $O(n)$ *(celý řádek)* | $O(1)$ ukazatel + $O(\deg(v))$ iterace |
| Stupeň $\deg(v)$ | $O(n)$ *(jedničky v řádku)* | $O(1)$ *(pokud držím délku)*, jinak $O(\deg(v))$ |
| Iterace přes všechny hrany | $O(n^2)$ | $O(n + m)$ |
| Vyhledání libovolné hrany | $O(n^2)$ | $O(n + m)$ |
| Inicializace ($n$ vrcholů) | $O(n^2)$ | $O(n)$ |
| Prostor (paměť) | $\Theta(n^2)$ | $\Theta(n + m)$ |

#### Úvodní pojmy (`pr1`, `pr2`)
- **Vektorová vs. síťová data:** Vektorová = nezávislé instance (tabulka); síťová = uzly ($n=\lvert V\rvert$) propojené hranami ($m=\lvert E\rvert$), obojí s atributy.
- **Komplexní síť:** Nepravidelná, dynamická, s netriviální topologií (ne mřížka, ne čistě náhodný graf).
- **4 typy sítí:** Sociální (přátelství, spolupráce), Informační/znalostní (WWW, citační, sémantické), Technologické/dopravní (Internet, energetika, aerolinie), Biologické (PPI, metabolické, potravní).
- **Terminologie:** Matematika (*vertices/nodes, edges/arcs*), CS (*routers, links*), Fyzika (*sites, bonds*), Sociologie (*actors, ties/relations*).
- **Preprocessing:** Určit orientovanost → odstranit smyčky a multihrany (*simple graph*) → hustota (husté grafy zpomalují alg.) → souvislost (obří komponenta vs. všechny).

#### Přehled časových složitostí z přednášek (`pr2`–`pr9`)
| Úloha / Algoritmus | Složitost | Zdroj |
|---|---|---|
| Výpočet centralit (best) | $O(mn)$ | `pr9` |
| Floyd–Warshall | $O(n^3)$ | `pr1`, `pr2` |
| BFS (komponenty / sampling) | $O(n+m)$ / $O(n')$ | `pr3`, `pr9` |
| Počítání trojúhelníků | $O(m^{1.41})$ | `pr9` |
| Počítání graphletů velikosti $k$ | $O(n^k)$ | `pr9` |
| Eigenvector / PageRank / spektrální dekompozice | $O(n^3)$ | `pr9` |
| Nalezení kliky velikosti $k$ | $O(n^k k^2)$ | `pr4` |
| Maximální kliky (Bron–Kerbosch s pivotováním) | $O(3^{n/3})$ | `pr4` |
| Girvan–Newman | $O(n^3)$ na krok (až $m\times$) / $O(m^2 n)$ | `pr4`, `pr9` |
| Louvain | $O(n \log n)$ | `pr5` |
| Konstrukce sítě z dat | min $O(n^2)$, vysoká dimenze $O(n^3)$ | `pr6` |
| Generování $G_{n,p}$ | $\Theta(n^2)$ | `pr7` |
| Simulace BA modelu (pole výskytů) | $O(n)$ | `pr8` |

</details>

### 🎮 Mini-boss L1 (30 s — odpověz z hlavy!)
1. Máme sociální síť: 1 milion lidí, průměrně 50 přátel. Matice nebo seznam? Proč?
   <details>
   <summary>✅ Odpověď</summary>

   <b>Seznam sousedů</b> ($\Theta(n+m)$). Síť je řídká ($m \approx 2{,}5 \cdot 10^7 \ll 10^{12}$), matice by potřebovala $\Theta(n^2) = 10^{12}$ políček.

   </details>
2. Jaká je časová složitost zjištění „je $u$ spojen s $v$?“ v matici vs. v seznamu sousedů?
   <details>
   <summary>✅ Odpověď</summary>

   Matice: $O(1)$. Seznam: $O(\deg(u))$ (nebo $O(\lg n)$ při setříděném seznamu).

   </details>
3. Jakou složitost má přidání vrcholu v matici vs. v seznamu?
   <details>
   <summary>✅ Odpověď</summary>

   Matice: $O(n^2)$ (nový řádek + sloupec). Seznam: $O(1)$ amortizovaně.

   </details>

- [ ] **Level 1 splněn!** *(Dej si 1 min pauzu a skoč na Level 2)*

---

## 🔵 LEVEL 2 (10 min): Super otázka — Lokální vs. Globální vlastnosti

> 🎯 **Co chce u zkoušky:** Jaké vlastnosti (lokální i globální) zkoumáme, jak (vzorec) a proč jsou zajímavé.

### Kolo 2A — LOKÁLNÍ (co vidí JEDEN uzel)
1. 👑 **Stupeň (*Degree*):** $d_i = \sum_j A_{ij}$ *(orient.: in/out)* → kolik máš přímých sousedů = lokální vliv / hub.
2. 📢 **Closeness (*blízkost*):** $C_i = \frac{1}{l_i} = \frac{n}{\sum_j d_{ij}}$ *(kde $l_i = \frac{1}{n}\sum_j d_{ij}$)* → **jak rychle od tebe letí drb** ke všem ostatním. Záplata pro nesouvislé grafy = **Harmonic** $C_i' = \frac{1}{n-1}\sum_{j\neq i}\frac{1}{d_{ij}}$ ($d_{ij}=\infty \Rightarrow 0$).
3. 🌉 **Betweenness (*most*):** $x_i = \sum_{st}\frac{n_{st}^i}{g_{st}}$ *(norm. $\frac{1}{n^2}\dots$)* → kolik nejkratších cest jde přes tebe. **Jsi úzké hrdlo / most mezi partami.** Velký rozptyl ($\max/\min \cong \frac{1}{2}n$) = stabilní žebříček lídrů.
4. 🔺 **Lokální shlukování (CC):** $C(v_i) = \frac{2m_i}{n_i(n_i-1)}$ → **znají se tvoji kámoši mezi sebou?** (hustota trojúhelníků kolem uzlu).
5. 👯 **Podobnost & Reciprocita:** Kosinová $\sigma_{ij} = \frac{n_{ij}}{\sqrt{d_i d_j}}$ (sdílíme kámoše), Reciprocita $r_i = \frac{1}{d_i}\sum_j A_{ij}A_{ji}$ (obousměrné followy = *co-links*). *(+ Excentricita $e(v_i)=\max_j d(v_i,v_j)$, Eigenvector/Katz = záleží na prestiži sousedů).*

### Kolo 2B — GLOBÁLNÍ (pohled z dronu na CELOU síť)
1. 🕸️ **Hustota & Prům. stupeň:** $H = \frac{2m}{n(n-1)} \in [0,1]$, $\langle d \rangle = \frac{2m}{n}$ → odliší řídkou síť ($m=O(n)$) od husté ($m=\Theta(n^2)$).
2. 📏 **Průměr $D$ vs. Prům. vzdálenost $\mu_L$:** $d(G)=\max_i e(v_i)$ vs. $\mu_L=\frac{2}{n(n-1)}\sum_{i<j} d(v_i,v_j)$ → testuje **malý svět** ($L \approx \frac{\log n}{\log\langle d\rangle}$).
3. 🔺 **$C^{(1)}$ vs. $C^{(2)}$:** $C^{(2)} = \frac{1}{n}\sum_i C_i$ (průměr uzlů — **tahají nahoru malí uzly**) vs. Tranzitivita $C^{(1)} = \frac{3\cdot\#\text{trojúhelníků}}{\#\text{spojených trojic}}$ (**tahají dolů huby**).
4. 🏝️ **Souvislost & Distribuce stupňů:** Existuje **obří komponenta** (*Giant Component*, blokově diagonální $A$); distribuce $f(k)=N_k/n$ odhalí, jestli jsou v síti **huby** (mocninná) nebo jsou si uzly rovny (Poisson).
5. 🤝 **Asortativita $r$ & Substruktury:** *Vrána k vráně* ($r>0$: sociální sítě = jádro+periferie) vs. *protiklady* ($r<0$: Internet, biologie = hvězdy). **Graphlets** = všechny souvislé podgrafy vel. $k$ (otisk sítě), **Motifs** = podgrafy výrazně častější než náhodou.

> 💀 **3 smrtící chytáky L2:**
> 1. **Průměr sítě (*diameter*)** = **MAX**, NIKOLIV aritmetický průměr!
> 2. **Closeness má 2 problémy:** (a) v malém světě jsou si hodnoty $l_i \sim \log n$ moc blízko (malý poměr $\max/\min$, např. IMDB $3{,}6$ vs. BC $1000$) → nestabilní pořadí; (b) v nesouvislé síti je $d_{ij}=\infty \Rightarrow C_i=0$ (a dělení na komponenty uměle zvýhodní malé komponenty) → řešení = **Harmonic closeness**.
> 3. **Centrality nejsou metriky** (porušují symetrii/trojúhelníkovou nerovnost) a **obecně spolu nekorelují** (most mezi dvěma klikami má stupeň jen 2, ale obří Betweenness!).

<details>
<summary>📦 Plný detail L2: Všechny přesné vzorce (Excentricita, BC meze, Kosinová odvození, Globální reciprocita, celá Asortativita)</summary>

- **Excentricita & Eccentricity centrality (`pr2`):** $e(v_i) = \max_j \{d(v_i, v_j)\}$, $c(v_i) = \frac{1}{e(v_i)}$. Pokud $e(v_i) = d(G)$, je $v_i$ *outlier*.
- **Betweenness meze (`pr2`):** Jediná cesta: $x_i = \sum_{st} n_{st}^i$. Více cest: $x_i = \sum_{st} \frac{n_{st}^i}{g_{st}}$, normalizovaná $x_i = \frac{1}{n^2}\sum_{st} \frac{n_{st}^i}{g_{st}}$. Min v souvislém grafu $= 2n-1$, max ve hvězdě $= n^2-n+1$.
- **Strukturální vs. dynamická důležitost (`pr2`):** Strukturální = pozice v grafu; dynamická = změna uzlu $u$ mění mnoho dalších (šíření nemocí). Eigenvector/Katz na slidech pouze vizuálně (`pr2` Slide 31: Eigenvector = silná koncentrace v nejhustším shluku, Katz = plynulejší šíření).
- **Kosinová podobnost (`pr3`):** Počet společných sousedů $n_{ij} = \sum_k A_{ik}A_{kj}$. Protože $A_{ik}\in\{0,1\}$, platí $A_{ik}^2=A_{ik}$, tedy $\sum_k A_{ik}^2 = d_i$ a $\sigma_{ij} = \frac{\sum_k A_{ik}A_{kj}}{\sqrt{d_i d_j}} = \frac{n_{ij}}{\sqrt{d_i d_j}}$. Další míry: Jaccard, Pearson, Spearman.
- **Globální reciprocita (`pr3`):** $r = \frac{1}{m}\sum_{ij} A_{ij}A_{ji}$.
- **Asortativita (`pr10`):**
  - **Kategoriální ($c_i \in \{1,\dots,n_c\}$):**
    $$Q_{\max} = \frac{1}{2m}\left(2m - \sum_{ij}\frac{k_i k_j}{2m}\delta(c_i,c_j)\right), \qquad \frac{Q}{Q_{\max}} = \frac{\sum_{ij}\left(A_{ij}-\frac{k_i k_j}{2m}\right)\delta(c_i,c_j)}{2m-\sum_{ij}\frac{k_i k_j}{2m}\delta(c_i,c_j)}$$
  - **Spojité atributy ($x_i$):** $\mu = \frac{1}{2m}\sum_i k_i x_i$, $\operatorname{cov}(x_i,x_j) = \frac{1}{2m}\sum_{ij}\left(A_{ij}-\frac{k_i k_j}{2m}\right)x_i x_j$,
    $$r = \frac{\sum_{ij}\left(A_{ij}-\frac{k_i k_j}{2m}\right)x_i x_j}{\sum_{ij}\left(k_i\delta_{ij}-\frac{k_i k_j}{2m}\right)x_i x_j}$$
  - **Korelace stupňů ($x_i = k_i$):** Dosazení $k_i, k_j$ za $x_i, x_j$. Dle tabulky Newman 2003 (`pr10` Slide 29): sociální sítě mají $r > 0$, technologické a biologické $r < 0$.

</details>

### 🎮 Mini-boss L2 (30 s — odpověz z hlavy!)
1. Uzel má stupeň 2, ale spojuje dvě velké oddělené kliky. Kterou centralitu bude mít obří a kterou malou?
   <details>
   <summary>✅ Odpověď</summary>

   Obří <b>Betweenness</b> (most pro všechny cesty mezi klikami), ale malý <b>Degree</b> (jen 2 sousedé).

   </details>
2. Proč u téže sítě vyjde globální $C^{(2)}$ jinak než tranzitivita $C^{(1)}$?
   <details>
   <summary>✅ Odpověď</summary>

   $C^{(2)} = \frac{1}{n}\sum C_i$ váží každý uzel stejně (tahají to malé uzly s vysokým CC), kdežto $C^{(1)} = \frac{3\cdot\#\Delta}{\#\text{trojic}}$ dává větší váhu hubům (mají hodně otevřených trojic).

   </details>
3. Jaké 2 problémy má Closeness centrality a jak je řeší Harmonic Closeness?
   <details>
   <summary>✅ Odpověď</summary>

   (1) Úzký rozptyl ($\sim\log n$, nestabilní žebříček), (2) nesouvislé grafy ($d=\infty \Rightarrow C_i=0$). Harmonic $\frac{1}{n-1}\sum_{j\neq i}\frac{1}{d_{ij}}$ dává pro $d_{ij}=\infty$ nulu.

   </details>

- [ ] **Level 2 splněn!** *(Dej si 2 min pauzu a skoč na Level 3)*

---

## 🟣 LEVEL 3 (8 min): Modularita $Q$ + Komunitní algoritmy

> 🎯 **Co chce u zkoušky:** Modularita jednoduše + vzorec + chytáky; u algoritmů kroky, co optimalizují a složitost.

### ⚡ Modularita $Q$ za 15 sekund (`pr4`)
- **Slovně:** $Q = (\text{podíl hran uvnitř komunit}) - (\text{kolik by jich tam padlo náhodou při stejných stupních})$
- **Vzorec:**
  $$Q = \frac{1}{2m}\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right)\delta(c_i, c_j) \in [-0.5, 1)$$
- **Škála:** $Q = 0$ (vše v 1 komunitě) · $Q > 0$ (víc vnitřních hran než náhodně = dobré komunity) · $Q < 0$ (horší než náhoda).

> 💀 **2 pasti modularity:** (1) **Resolution limit** — maximalizace $Q$ někdy slévá malé komunity pod práh do větších (nebo trhá velké). (2) **Nesrovnávej $Q$** mezi různě velkými sítěmi (max $Q$ roste s velikostí sítě a počtem komunit).

### TOP 5 komunitních algoritmů (`pr3`–`pr5`)

| Algoritmus | Co optimalizuje / hledá | Kroky (v kostce) | Složitost |
|---|---|---|---|
| **Louvain** 🏆 (`pr5`) | **Maximalizuje modularitu $Q$** (hladově) | **Fáze I:** přesouvej uzly k sousedům pro max $\Delta Q$ → **Fáze II:** sbal komunity do superuzlů (vážené smyčky+hrany) → opakuj | **$O(n \log n)$** |
| **Girvan–Newman** ✂️ (`pr4`) | **Divizivní:** maže hrany s max **edge betweenness**; řez dle max $Q$ | Spočítej $C_B(e)$ všech hran → odstřihni nejvyšší → **přepočti $C_B(e)$** → opakuj | **$O(n^3)$/krok** *(až $m\times$; celkem $O(m^2 n)$ — jen stovky uzlů)* |
| **CPM** 🔺 (`pr4`) | **Překrývající se** $k$-clique komunity ($k-1$ sdílených uzlů) | Najdi max kliky (Bron–Kerbosch) → *overlap matrix* → prahuj ($\text{diag}\ge k$, $\text{mimo}\ge k-1$) → komponenty | **$O(3^{n/3})$** *(klika $k$: $O(n^k k^2)$)* |
| **Kernighan–Lin** ⚖️ (`pr4`) | **Min řez** pro 2 skupiny **pevné velikosti** | Prohazuj páry $(a,b)$ s max ziskem $g_{ab}=D_a+D_b-2c_{ab}$ (každý uzel 1× za průchod) → vrať se do nejlepšího mezistavu → opakuj | Heuristika *(nevhodné pro nestejné komunity)* |
| **Walktrap & Zaiane** 🚶 (`pr5`) | **Walktrap:** náhodné procházky + $Q$<br>**Zaiane:** ostrost hranice $R$ | **Walktrap:** opilec uvízne v partě → slučuj nejbližší komunity.<br>**Zaiane:** od 1 seedu přidávej uzly z pláště $S$, dokud roste $R = \frac{B_{in\_edge}}{B_{out\_edge}+B_{in\_edge}}$ | Walktrap poly / Zaiane lokální |

<details>
<summary>📦 Plný detail L3: Odvození Q, 4 vzorce řezů, Max-Flow, Kernighan–Lin aktualizace D, Hierarchické shlukování, NP-těžkost (Stirling/Bell), Floyd–Warshall & BFS</summary>

- **Odvození modularity (`pr4`):** Skutečné vnitřní hrany $=\frac{1}{2}\sum_{ij}A_{ij}\delta(c_i,c_j)$. V náhodné síti s $2m$ konci hran (*stubs*) je šance napojení $i\to j$ rovna $\frac{k_j}{2m}$, krát $k_i$ hran uzlu $i \Rightarrow$ očekávaně $\frac{k_i k_j}{2m}$. Odečteme a vydělíme $m$.
- **NP-těžkost dělení (`pr4`):** Bi-partition: $\frac{n!}{n_1!n_2!}$. Do $k$ tříd: Stirlingova čísla 2. druhu $S(n,k)=\frac{1}{k!}\sum_{j=0}^k (-1)^j \binom{k}{j}(k-j)^n$. Všechny rozklady: Bellovo číslo $B_n=\sum_{k=1}^n S(n,k)$.
- **4 vzorce řezů (`pr4` Slide 16):**
  - Graph cut: $\text{cut}(V_1,V_2)=\sum_{i\in V_1, j\in V_2} e_{ij}$ *(min-cut $\min_U E(U,V-U)$ — bez normalizace odřezává 1 uzel!)*
  - Ratio cut: $\frac{\text{cut}}{\|V_1\|}+\frac{\text{cut}}{\|V_2\|}$
  - Normalized cut: $\frac{\text{cut}}{\text{Vol}(V_1)}+\frac{\text{cut}}{\text{Vol}(V_2)}$, kde $\text{Vol}(V_1)=\sum_{i\in V_1} k_i$
  - Quotient cut (conductance): $\frac{\text{cut}}{\min(\text{Vol}(V_1),\text{Vol}(V_2))}$
- **Min-cut přes Max-Flow (`pr4`):** Max tok mezi zdrojem $Z$ a spotřebičem $S$ = cena min řezu. `+` umí orientované grafy; `−` neznáme $Z,S$, velikosti ani počet komunit.
- **Kernighan–Lin aktualizace po výměně $(a,b)$ (`pr4` Slide 20):** $D'_x = D_x + 2c_{xa} - 2c_{xb}$ ($\forall x\in A-\{a\}$), $D'_y = D_y + 2c_{yb} - 2c_{ya}$ ($\forall y\in B-\{b\}$).
- **Girvan–Newman vzorec:** Edge betweenness $C_B(e)=\sum_{s\neq t}\frac{\sigma_{st}(e)}{\sigma_{st}}$.
- **Hierarchické shlukování (`pr3`):** Každý uzel = komunita → slučuj nejpodobnější → aktualizuj matici (*Single linkage* $\min$, *Complete* $\max$, *Average / Ravasz* $\text{avg}$) → řež dendrogram.
- **Floyd–Warshall (`pr2`, $O(n^3)$):** Trojitý cyklus $k,i,j$; když $c_{ij} > c_{ik}+c_{kj}$, nastav $c_{ij}:=c_{ik}+c_{kj}$ (trojúhelníková nerovnost; detekuje záporné cykly).
- **BFS komponenty (`pr3`, $O(n+m)$):** Z náhodného uzlu BFS a označ štítkem $n=1$; pokud zbývají neoznačené uzly, zvyš $n$ a opakuj BFS.

</details>

### 🎮 Mini-boss L3 (30 s — odpověz z hlavy!)
1. Jak v jedné větě vysvětlíš modularitu $Q$ laikovi?
   <details>
   <summary>✅ Odpověď</summary>

   Rozdíl mezi skutečným podílem hran uvnitř komunit a tím, kolik by jich tam vzniklo čistě náhodou při zachování stupňů uzlů.

   </details>
2. Proč Girvan–Newman nefunguje na síť s 20 000 uzly, ale Louvain ano?
   <details>
   <summary>✅ Odpověď</summary>

   Girvan–Newman v každém kroku přepočítává nejkratší cesty všech dvojic ($O(n^3)$ na krok, celkem $O(m^2 n)$ — max stovky uzlů). Louvain má jen $O(n\log n)$.

   </details>
3. Který z TOP 5 algoritmů najde **překrývající se** komunity a co hledá?
   <details>
   <summary>✅ Odpověď</summary>

   <b>CPM (Clique Percolation Method)</b> — hledá maximální řetězce $k$-klik, které sdílejí $k-1$ uzlů.

   </details>

- [ ] **Level 3 splněn!** *(Dej si 2 min pauzu a skoč na Level 4)*

---

## 🟠 LEVEL 4 (8 min): 4 Modely sítí — Příběh evoluce

> 🎯 **Co chce u zkoušky:** Jak modely vznikají, jejich vlastnosti ($C$, $L$, distribuce stupňů, huby), kde selhávají + fázový přechod v $G_{n,p}$.

### ⚡ Příběh ve 4 krocích (proč vznikly)
1. **Pravidelná mřížka:** Super shluky (u $\Delta$), ale z kraje na kraj jdeš věčně (velké $L$). ❌
2. **Náhodný graf $G_{n,p}$ (ER / Gilbert):** Hoď mincí s pstí $p$ pro každou dvojici → **svět se zmenšil** ($L\approx\frac{\log n}{\log\langle d\rangle}$), ale **zničil shluky** ($C=p\to 0$) a **nemá huby** (Poisson).
3. **Malý svět (Watts–Strogatz / Watts–Newman):** Vezmi kruhovou mřížku a s malou pstí $p$ přepoj (WS) nebo přidej (WN) zkratky → **vysoké $C$ + malé $L$**, ale pořád **nemá huby**!
4. **Bezškálový (Barabási–Albert):** **Síť roste + bohatí bohatnou** ($p_i = \frac{d_i}{2mt}$) → **mocninné rozdělení $p(d)\approx d^{-\alpha}$ ($\alpha=3$) + vznikají huby**! (Jen nízké $C$.)

| Model | Distribuce stupňů | Vzdálenost $L$ | Shlukování $C$ | Huby? |
|---|---|---|---|---|
| **Mřížka** (`pr6`) | Konstantní (regulární) | ❌ Velká | ✅ Vysoké ($\Delta$) / $0$ ($\square$) | ❌ Ne |
| **Náhodný $G_{n,p}$** (`pr6`, `pr7`) | **Poissonova** | ✅ Malá ($\frac{\log n}{\log\langle d\rangle}$) | ❌ Nízké ($C=p\to 0$) | ❌ Ne |
| **Malý svět WS / WN** (`pr7`) | Podobná Poissonově | ✅ Malá ($L_{\text{sw}}\sim L_{\text{rand}}$) | ✅ Vysoké (v $\langle p_1, p_2\rangle$) | ❌ Ne |
| **Bezškálový BA** (`pr8`) | **Mocninná** ($\alpha = 3$) | ✅ Velmi malá | ❌ Nízké (klesá s $n$) | ✅ **Ano** |

### 🪜 Fázový přechod $G_{n,p}$ ve 4 schodech (`pr7`)
- $\langle d \rangle < 1$: samé malé ostrůvky (stromy / max 1 cyklus), největší nejvýše $O(\log n)$.
- $\langle d \rangle = 1$: ⚡ **perkolační práh!** Zrodí se **obří komponenta** $O(n^{2/3})$ + průměr $D$ je na maximu.
- $\langle d \rangle > 1$: obří komponenta má $\Theta(n)$ uzlů, druhá největší jen $O(\log n)$ (od $\langle d \rangle > 3{,}5$ platí $L\approx\frac{\log n}{\log\langle d\rangle}$).
- $\langle d \rangle > \log n$ *(min $\frac{n\log n}{2}$ hran)*: téměř každý graf je **souvislý**.

> 💀 **Chytáky L4:**
> - **Scale-free** ($\alpha \le 3$) = neexistuje typické měřítko (průměr nic neříká); v **log-log** grafu tvoří přímku se sklonem $\alpha$.
> - Pro odhad mocninného rozdělení použij **VŽDY CCDF** $F(x) = P(X \ge x)$!
> - **WS vs. WN:** WS hrany přepojuje (může vytvořit izolované komponenty); WN hrany jen přidává (vždy souvislý).

<details>
<summary>📦 Plný detail L4: G_{n,m} vs G_{n,p}, Binomické/Poisson, BA simulace O(n), PMF/CDF/CCDF, experimenty & WS/WN vzorce</summary>

- **$G_{n,m}$ vs. $G_{n,p}$:** $G_{n,m}$ (Erdős–Rényi) má pevně $m$ hran ($\langle d \rangle=\frac{2m}{n}$). $G_{n,p}$ (Gilbert, colloquially ER) má každou hranu s pstí $p$, generování trvá $\Theta(n^2)$, $m=p\frac{n(n-1)}{2}$, $\langle d \rangle=(n-1)p\approx np$.
- **Distribuce v $G_{n,p}$:** Binomická $p(d)=\binom{n-1}{d}p^d(1-p)^{n-1-d} \approx$ Poisson $p(d)=\frac{c^d}{d!}e^{-c}$ ($c=\langle d \rangle$), chvost klesá jako $1/d!$, stupně v rozsahu $\langle d \rangle \pm \sqrt{\langle d \rangle}$.
- **Experimenty (`pr7`, `pr8`):** Milgram 1967 ($L=5{,}5, D=12$, "6 stupňů odloučení"), Dodds/Watts 2003 e-maily ($L=4{,}05$), Erdősovo & Baconovo číslo; Gladwell (Manhattan), Barabási WWW `nd.edu` (důkaz hubů).
- **WS & WN vzorce (`pr7`, pozn. přednášející: „není potřeba znát“):**
  $$C_{\text{WS}}(p)=\frac{3(\langle d \rangle-1)}{2(2\langle d \rangle-1)}(1-p)^3, \quad C_{\text{WN}}(p)=\frac{3(\langle d \rangle-1)}{2(2\langle d \rangle-1)+4\langle d \rangle p(p+2)}, \quad L(n,p)=\frac{n}{\langle d \rangle}f(n\langle d \rangle p)$$
  *(pokles $L$ začíná od $p \ge \frac{2}{n\langle d \rangle}$; ultra-small-world: $L \ll \log n$).*
- **BA model (`pr8`):** Vstup souvislý $G_0$ ($n_0$ uzlů), $m \le n_0$. Po $t$ krocích $N=t+n_0$ uzlů, cca $n_0+mt$ hran. Pst připojení k $i$: $\frac{d_i}{\sum_j d_j}=\frac{d_i}{2mt}$. Exponent $\alpha=3$ (nezávislý na $m$), struktura *core–periphery*. Simulace v $O(n)$ přes pole výskytů uzlů.
- **Mocninný zákon & funkce distribuce:** $f(x)=bx^\alpha \iff \log f(x)=\log b + \alpha\log x$; pro stupně $p(d)\approx C d^{-\alpha}$ ($2\le\alpha\le 3$, často od $x_{\min}$). PMF: $P(X=x)$, CDF: $P(X\le x)$, CCDF: $\bar{F}_X(x)=P(X>x)=1-F_X(x)$.

</details>

### 🎮 Mini-boss L4 (30 s — odpověz z hlavy!)
1. Při jakém průměrném stupni $\langle d \rangle$ vzniká v $G_{n,p}$ obří komponenta a kdy je graf souvislý?
   <details>
   <summary>✅ Odpověď</summary>

   Obří komponenta vzniká na perkolačním prahu $\langle d \rangle = 1$; graf je téměř jistě souvislý od $\langle d \rangle > \log n$.

   </details>
2. Jaké dva mechanismy dělají BA model bezškálovým?
   <details>
   <summary>✅ Odpověď</summary>

   1. Neustálý <b>růst</b> sítě (přibývají uzly), 2. <b>Preferenční připojování</b> ($p_i = d_i / 2mt$, bohatí bohatnou).

   </details>
3. Co chybí modelu Watts–Strogatz, aby odpovídal reálným sítím?
   <details>
   <summary>✅ Odpověď</summary>

   Chybí mu <b>huby</b> (má distribuci stupňů podobnou Poissonově, ne mocninnou).

   </details>

- [ ] **Level 4 splněn!** *(Dej si 1 min pauzu a skoč na Level 5)*

---

## 🔴 LEVEL 5 (5 min): Odolnost sítí — Chyba vs. Útok vs. Domino (`pr11`)

> 🎯 **Co chce u zkoušky:** Inverzní perkolace, proč bezškálová síť přežije chyby ale padne na cílený útok, a kaskádová selhání.

### ⚡ 1 věta, co vyhraje otázku
Bezškálová síť je **nesmrtelná proti náhodným chybám** ($f_c \to 1$, trefíš skoro vždy bezvýznamný okrajový uzel), ale **zhroutí se po pár % cíleného útoku na huby** (sestřelíš hlavní letiště / páteřní routery).

- **Inverzní perkolace:** *Site percolation* (mažeme uzly) vs. *Bond percolation* (mažeme hrany). Kritický podíl $f_c$ = bod rozpadu obří komponenty ($P_\infty \sim \lvert f - f_c\rvert^\beta$).
- **$G_{n,p}$ vs. Bezškálová (SF):**
  - **$G_{n,p}$:** Všechny uzly podobné → náhodná chyba i cílený útok bolí dost podobně (odebírání uzlů ničí rychleji než odebírání hran).
  - **Bezškálová (SF):** Náhodné poruchy téměř neškodí ($f_c \to 1$); cílený útok na top stupně / edge betweenness má **extrémně nízké $f_c$** *(např. Gnutella: vyřazení $2{,}8\,\%$ hubů zmenší obří komponentu z 574 na 301 uzlů)*.
- **Kaskádové selhání (domino efekt):** Každý uzel má zatížení $L_j$ a kapacitu:
  $$C_j = (1 + \alpha) L_j \qquad (\alpha \ge 0 \text{ parametr tolerance})$$
  Výpadek uzlu přelije jeho zatížení na zbývající → přetížení ($L_{\text{nové}} > C_j$) shodí další → blackouty, DoS, finanční krize, Twitter kaskády.

### 🎮 Mini-boss L5 (20 s — odpověz z hlavy!)
1. Proč u bezškálové sítě platí pro náhodné selhání $f_c \to 1$, ale pro cílený útok je $f_c$ malinké?
   <details>
   <summary>✅ Odpověď</summary>

   Většina uzlů má malý stupeň, takže náhodná chyba trefuje jen okraje a huby drží síť vcelku. Cílený útok trefí přímo huby a síť se okamžitě rozpadne.

   </details>
2. Kdy selže sousední uzel při kaskádovém selhání?
   <details>
   <summary>✅ Odpověď</summary>

   Když po přerozdělení zátěže překročí jeho nové zatížení jeho kapacitu $C_j = (1 + \alpha) L_j$.

   </details>

- [ ] **Level 5 splněn!** *(Dej si 1 min pauzu a skoč na poslední Level 6)*

---

## 🟡 LEVEL 6 (7 min): Tabulka → Síť + Sampling (`pr5`, `pr6`, `pr9`, `pr10`)

> 🎯 **Co chce u zkoušky:** $k$-NN vs. $\varepsilon$-radius vs. kombinovaná, odhad distribuce (KS test), proč sampling a jak RWMH opraví zkreslení.

### Kolo 6A — Z tabulky do sítě (min $O(n^2)$, vysoká dimenze $O(n^3)$)
1. **Podobnost (Gaussian RBF kernel):** $K(x,y) = \exp\left(-\frac{\|x-y\|^2}{2\sigma^2}\right)$ ($\sigma>0$, $K(x,x)=1$) → úplný graf → **sparsifikace**:
2. **$k$-NN:** Hrana $v_i \to v_j$ ke $k$ nejbližším sousedům. **Pozor: obecně ORIENTOVANÁ!** V řídkých oblastech nutí spojit vzdálené nepodobné body.
3. **$\varepsilon$-radius:** Hrana když $d(v_i,v_j) < \varepsilon$. **Obecně NEORIENTOVANÁ** ($W_{ij}=W_{ji}$). Citlivá na $\varepsilon$ → v řídkých místech izolované uzly!
4. **Kombinovaná metoda:** $\mathcal{N}(v_i) = \begin{cases} \varepsilon\text{-radius}(v_i), & \text{pokud } \lvert\varepsilon\text{-radius}(v_i)\rvert > k \\ k\text{-NN}(v_i), & \text{jinak} \end{cases}$ *(hustá oblast = $\varepsilon$-radius, řídká = $k$-NN)*.
5. **Další & kvalita:** $b$-matching (pravidelná ❌), NNN (vzájemně nejbližší + sloučení $g$-klik), LRNet (lokální reprezentativnost $f(N, NN)$). Hodnocení: Modularita + **Silueta** $\in[-1,1]$ ($1$=super, $0$=překryv, $<0$=špatně).

### Kolo 6B — Odhad distribuce & Sampling
- **Odhad distribuce (3 kroky):** (1) Kandidáti → (2) Fitting (**MLE / MME**) → (3) Shoda (**KS test** $D(P,Q)=\max_{x\in S}\lvert P(x)-Q(x)\rvert \in [0,1]$, $\chi^2$, AIC/BIC).
- **Problém většiny metod samplingu:** Skoro všechny (**RDN, RE, BFS, RWS, RWJ**) nadhodnocují **huby** (uzly s vysokým stupněm)!
- **2 čisté metody bez zkreslení stupňů:**
  1. **RN (Random Node):** Uniformní výběr uzlů ($\frac{1}{n}$) + indukované hrany — ale potřebuješ **plný přístup** k celé síti v paměti.
  2. **RWMH (Metropolis–Hastings Random Walk)** 🏆 — stačí **omezený přístup**! Ze současného uzlu $v$ vyber náhodného souseda $u$, hoď náhodné $p \sim U(0,1)$ a přejdi do $u$ jen když **$p \le \frac{d(v)}{d(u)}$** *(jinak zůstaň ve $v$)*. Část skoků na huby zamítne → uniformní návštěvy!

<details>
<summary>📦 Plný detail L6: Všech 10 metod samplingu, proč sampling (FB 800 GB), normalizace KS testu, Task-dependent vs independent</summary>

- **Task-independent vs. Task-dependent (`pr5`):** Unlabeled (unsupervised) vs. labeled + unlabeled.
- **Proč sampling (`pr9`):** Složitost alg. (miliardy uzlů neřešitelné), velikost (FB: $10^9 \times 100 \times 8\text{ B}=800\text{ GB}$), skrytá síť (soukromí), dynamika, vizualizace, skryté populace, sparsifikace. Přístupy: plný / omezený / stream; cíle: *scaledown* ($n'\ll n$), *back-in-time* ($G_{n'}$), *local substructures*.
- **Normalizace KS testu u vzorků (`pr10`):** Obě distribuce převést na kumulativní (CDF) → logaritmická osa $x$ → normalizace do $[0,1]$ vydělením maximem.

| Metoda samplingu | Princip & pravděpodobnost | Zkreslení / poznámka |
|---|---|---|
| **RN** *(Random Node)* | Uniformní uzel $\frac{1}{n}$ + hrany $E_S=\{(u,v)\in E\mid u,v\in V_S\}$ | **Nezkreslený** odhad stupňů. |
| **RDN / RPN** | Výběr uzlu $\propto \frac{d(u)}{2m}$ (resp. PageRank) | Zkresleno k hubům (RPN méně). |
| **RE** *(Random Edge)* | Uniformní výběr hran → oba konce ($p\sim \frac{d(u)}{2m}$) | Hrany OK, **uzly k hubům**; ničí komunity/souvislost. |
| **RNE** *(Node-Edge)* | Uniformní uzel → náhodná jeho hrana | Hrany u hubů **podhodnoceny**. |
| **BFS / DFS** | Do šířky ($O(n')$) / do hloubky ze seedu | Lokální (BFS) / daleké (DFS); **zkresleno k hubům**. |
| **Snowball (SBS)** | Jako BFS, ale jen **$k$** nenavštívených sousedů | Skryté populace; zkresleno jako BFS. |
| **Forest Fire (FFS)** | Zapálí $k\sim\text{Geom}(p)$ sousedů, průměr $x=\frac{p}{1-p}$ ($p=0{,}7\Rightarrow 2{,}33$; $p=1\Rightarrow$ BFS) | Nízké celkové zkreslení, ale může skončit předčasně. |
| **RWS** *(Random Walk)* | Z $v_k$ k sousedovi s $\frac{1}{d(v_k)}$ | Ve vzorku s $p_d=\frac{d(u)}{2m}$ (**k hubům**); může uváznout. |
| **RWR / RWJ** | S pstí $c$ (obv. $0{,}15$) zpět do $v_0$ (**RWR**) / skok na náhodný uzel (**RWJ**) | RWR zkreslen okolím $v_0$; RWJ neuvázne, preferuje huby. |
| **RWMH** | Návrh souseda $u$, $p\sim U(0,1)$, přejdi když $p \le \frac{d(v)}{d(u)}$ | **Eliminuje zkreslení k hubům** (uniformní MCMC). |

</details>

### 🎮 Mini-boss L6 (30 s — odpověz z hlavy!)
1. Proč je $k$-NN síť obecně orientovaná a $\varepsilon$-radius neorientovaná?
   <details>
   <summary>✅ Odpověď</summary>

   $j$ může být mezi $k$ nejbližšími sousedy $i$, ale $i$ nemusí být mezi $k$ nejbližšími $j$. U $\varepsilon$-radius je vzdálenost symetrická ($W_{ij}=W_{ji} < \varepsilon$).

   </details>
2. Jak přesně funguje RWMH a co opravuje?
   <details>
   <summary>✅ Odpověď</summary>

   Navrhne náhodného souseda $u$ uzlu $v$, hodí $p\sim U(0,1)$ a přejde jen pokud $p \le d(v)/d(u)$ (jinak zůstane ve $v$). Opravuje zkreslení RWS směrem k hubům.

   </details>
3. Co měří Kolmogorov–Smirnovův test $D(P,Q)$?
   <details>
   <summary>✅ Odpověď</summary>

   Maximální svislý rozdíl mezi dvěma kumulativními distribučními funkcemi: $D(P,Q)=\max_{x\in S}\lvert P(x)-Q(x)\rvert \in [0,1]$ ($0$ = totožné).

   </details>

- [ ] **Level 6 splněn!** *(Už jen Final Boss — posledních 7 minut!)*

---

## 🏆 FINAL BOSS: Rychlý tahák vzorců + 5 kill-shot otázek

### 1. Míry a centrality
| Pojem | Vzorec |
|---|---|
| **Hustota & prům. stupeň** | $H = \frac{2m}{n(n-1)} \in [0,1]$, $\quad \langle d \rangle = \frac{2m}{n}$ |
| **Degree / Closeness / Harmonic** | $d_i = \sum_j A_{ij}$, $\quad C_i = \frac{n}{\sum_j d_{ij}}$, $\quad C_i' = \frac{1}{n-1}\sum_{j\neq i}\frac{1}{d_{ij}}$ |
| **Betweenness (uzel & hrana)** | $x_i = \sum_{st}\frac{n_{st}^i}{g_{st}}$ *(norm. $\frac{1}{n^2}\dots$)*, $\quad C_B(e) = \sum_{s\neq t}\frac{\sigma_{st}(e)}{\sigma_{st}}$ |
| **Shlukování & Reciprocita & Kosinus** | $C_i = \frac{2m_i}{n_i(n_i-1)}$, $\quad C^{(2)}=\frac{1}{n}\sum C_i$, $\quad C^{(1)}=\frac{3\cdot\#\Delta}{\#\text{trojic}}$, $\quad r = \frac{1}{m}\sum_{ij}A_{ij}A_{ji}$, $\quad \sigma_{ij} = \frac{\sum_k A_{ik}A_{kj}}{\sqrt{d_i d_j}}$ |

### 2. Komunity a asortativita
| Pojem | Vzorec |
|---|---|
| **Modularita $Q$** | $Q = \frac{1}{2m}\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right)\delta(c_i,c_j) \in [-0.5, 1)$ |
| **Asortativita (kat. / spoj. / stupně)** | $r_{\text{kat}} = \frac{Q}{Q_{\max}}$, $\quad r = \frac{\sum_{ij}\left(A_{ij}-\frac{k_i k_j}{2m}\right)x_i x_j}{\sum_{ij}\left(k_i\delta_{ij}-\frac{k_i k_j}{2m}\right)x_i x_j}$ *(pro stupně $x_i=k_i$)* |
| **Řezy (Ratio / Norm / Quotient)** | $\frac{\text{cut}}{\lVert V_1\rVert}+\frac{\text{cut}}{\lVert V_2\rVert}$, $\quad \frac{\text{cut}}{\text{Vol}(V_1)}+\frac{\text{cut}}{\text{Vol}(V_2)}$, $\quad \frac{\text{cut}}{\min(\text{Vol}(V_1),\text{Vol}(V_2))}$ |
| **Kernighan–Lin & Zaiane $R$** | $g_{ab} = D_a + D_b - 2c_{ab}$, $\quad R = \frac{B_{in\_edge}}{B_{out\_edge}+B_{in\_edge}} \in (0,1)$ |

### 3. Modely, konstrukce, sampling a kaskády
| Pojem | Vzorec |
|---|---|
| **Modely ($G_{n,p}$ Poisson & BA)** | $p(d)=\frac{c^d}{d!}e^{-c}$, $\quad p(d)\approx d^{-\alpha}$, $\quad P_{\text{BA}}(i)=\frac{d_i}{2mt}$ |
| **Konstrukce (RBF) & KS test** | $K(x,y) = \exp\left(-\frac{\lVert x-y\rVert^2}{2\sigma^2}\right)$, $\quad D(P,Q) = \max_{x\in S}\lvert P(x)-Q(x)\rvert$ |
| **Sampling (RWMH & FFS)** | $p \le \frac{d(v)}{d(u)}$ *(RWMH)*, $\quad x = \frac{p}{1-p}$ *(FFS)* |
| **Kaskádové selhání** | $C_j = (1 + \alpha) L_j$ |

### 🎯 5 zkouškových kill-shotů (odpověz nahlas před rozkliknutím!)
1. **Reprezentace grafů:** Srovnej matici sousednosti a seznam sousedů (paměť, test hrany, přidání vrcholu, průchod hran, výhody/nevýhody).
   <details>
   <summary>Odpověď</summary>

   Matice: paměť $\Theta(n^2)$, test/přidání/smazání hrany $O(1)$, přidání/smazání vrcholu a průchod hran $O(n^2)$ — pro husté grafy a maticové operace. Seznam: paměť $\Theta(n+m)$, přidání vrcholu/hrany $O(1)$ amort., test hrany $O(\deg(u))$ (setříděný $O(\lg n)$), průchod hran $O(n+m)$ — pro řídké reálné sítě.

   </details>
2. **Vlastnosti sítí:** Vyjmenuj alespoň 4 lokální a 4 globální vlastnosti, jejich vzorce a proč nás zajímají.
   <details>
   <summary>Odpověď</summary>

   Lokální: stupeň $d_i=\sum_j A_{ij}$ (vliv), closeness $C_i=n/\sum_j d_{ij}$ a harmonic $C'_i$ (rychlost dosahu), betweenness $x_i=\sum_{st} n_{st}^i/g_{st}$ (mosty), lokální CC $C_i=\frac{2m_i}{n_i(n_i-1)}$ (trojúhelníky). Globální: hustota $H=\frac{2m}{n(n-1)}$ (řídkost), distribuce stupňů (huby), průměr $d(G)$ a prům. vzdálenost $\mu_L$ (malý svět), $C^{(1)}$ vs. $C^{(2)}$ (vážení hubů vs. malých uzlů), modularita $Q$ (komunity), asortativita $r$ (homofilie).

   </details>
3. **Algoritmy komunit:** Srovnej Louvain, Girvan–Newman, CPM a Kernighan–Lin (kroky, co optimalizují, složitost).
   <details>
   <summary>Odpověď</summary>

   Louvain: hladová 2-fázová optimalizace $Q$ (přesuny + agregace), $O(n\log n)$. Girvan–Newman: odebírá hrany s max edge betweenness a přepočítává, řeže dle max $Q$, $O(n^3)$/krok ($O(m^2 n)$ celkem). CPM: překrývající se $k$-kliky přes Bron–Kerbosch $O(3^{n/3})$ + overlap matrix. Kernighan–Lin: bi-partition pevných velikostí minimalizací řezu přes $g_{ab}=D_a+D_b-2c_{ab}$.

   </details>
4. **Modely + Odolnost:** Srovnej $G_{n,p}$, WS a BA model a vysvětli rozdíl v odolnosti proti chybě vs. útoku.
   <details>
   <summary>Odpověď</summary>

   $G_{n,p}$: Poisson, malé $L$, nízké $C=p$, fázový přechod $\langle d \rangle=1$. WS: vysoké $C$, malé $L$, bez hubů. BA: růst + preferenční připojování → power-law ($\alpha=3$, huby), nízké $C$. Bezškálová síť přežije náhodné chyby ($f_c\to 1$, trefují se okraje), ale padne po pár % cíleného útoku na huby.

   </details>
5. **Konstrukce + Sampling:** Jak kombinovaná metoda spojuje $k$-NN a $\varepsilon$-radius a proč je RWMH lepší než RWS?
   <details>
   <summary>Odpověď</summary>

   Kombinovaná použije $\varepsilon$-radius v hustých oblastech ($\lvert\varepsilon\text{-radius}(v_i)\rvert > k$) a $k$-NN v řídkých, čímž brání izolovaným uzlům i spojování vzdálených bodů. RWS zkresluje výběr k hubům ($p_d = d(u)/2m$); RWMH akceptuje přesun jen při $p \le d(v)/d(u)$, čímž dává uniformní vzorek.

   </details>

- [ ] 🏆 **FINAL BOSS PORAŽEN — Jdeš na zkoušku!**
