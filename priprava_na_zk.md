# MAS I — Příprava na zkoušku (Metody analýzy sítí I)

> **Začni teď (2 min):** Otevři **Sekci 1**, zakryj si pravý sloupec tabulky složitostí a zkus z hlavy říct složitost testu hrany $u\text{–}v$, smazání vrcholu a paměti pro matici vs. seznam sousedů.

## Rychlý studijní plán (cca 105 min celkem)

- [ ] **1. Reprezentace grafů + všechny složitosti** (~15 min) → Sekce 1
- [ ] **2. Lokální a globální vlastnosti sítí + vzorce + proč jsou zajímavé** (~25 min) → Sekce 2
- [ ] **3. Algoritmy: kroky, složitost, co optimalizují** (~25 min) → Sekce 3
- [ ] **4. Modely sítí + odolnost sítí** (~20 min) → Sekce 4
- [ ] **5. Kompaktní tahák všech vzorců** (~5 min) → Sekce 5
- [ ] **6. Zkouškový dril — 10 otázek bez koukání** (~15 min) → Sekce 6

---

## 1. Reprezentace grafů a složitosti (`pr1`, `pr4`–`pr9`)

### Základní kontext (`pr1`)
- **Vektorová vs. síťová data:** Vektorová = instance nezávislé na sobě; síťová = entity (uzly $n=|V|$) propojené vazbami (hranami $m=|E|$), obojí může mít atributy.
- **Komplexní síť:** Nepravidelná, dynamická struktura s netriviálními topologickými vlastnostmi (ne mřížka, ne čistě náhodný graf).
- **4 hlavní typy sítí:** Sociální (přátelství, spolupráce), Informační/znalostní (WWW, citační, sémantické), Technologické/dopravní (Internet, energetika, aerolinie), Biologické (PPI, metabolické, potravní).
- **Terminologie:** Matematika (*vertices/nodes, edges/arcs*), Informatika (*routers, links*), Fyzika (*sites, bonds*), Sociologie (*actors, ties/relations*).
- **Preprocessing (`pr2`):** Určit orientovanost → odstranit multihrany a smyčky (*simple graph*) → změřit hustotu (pro husté jsou některé alg. neefektivní) → zkontrolovat souvislost (pracovat s obří komponentou, nebo se všemi?).

### 4 reprezentace grafu (`pr1`)
1. **Matice sousednosti (*Adjacency Matrix* $A$, $n \times n$):**
   - Neorientovaný: $A_{ij} = 1$ (sousedí), $0$ (jindy). Symetrická.
   - Orientovaný ($PV$ = počáteční vrchol, $KV$ = koncový vrchol): $A_{ij} = 1$ ($v_i = PV, v_j = KV$), $0$ (jindy).
   - Odvozené matice: **matice cen** (váhy hran) a **matice vzdáleností** (výstup nejkratších cest, např. Floyd–Warshall).
2. **Matice incidence (*Incidence Matrix* $B$, $n \times m$):**
   - Neorientovaný: $B_{ij} = 1$ ($v_i$ inciduje s $h_j$), $0$ (jindy).
   - Orientovaný: $B_{ij} = 1$ ($v_i = PV$ hrany $h_j$), $-1$ ($v_i = KV$ hrany $h_j$), $0$ (jindy).
3. **Seznam sousedů (*Adjacency List*):** Pro každý vrchol seznam sousedních vrcholů (příp. s cenou/vahou).
4. **Seznam hran (*Edge List*):** Výčet dvojic $(v_i, v_j)$ (příp. s cenou).

### Matice sousednosti vs. Seznam sousedů — přesná tabulka složitostí (`pr1`, Slide 41)

| Operace | Adjacency Matrix | Adjacency List (seznam) |
|---|---|---|
| **Přidání vrcholu** | $O(n^2)$ *(nový řádek + sloupec)* | $O(1)$ amort. *(přidám prázdný seznam)* |
| **Smazání vrcholu** | $O(n^2)$ *(nová matice)* | $O(\deg(v))$ až $O(n)$ |
| **Přidání hrany** | $O(1)$ | $O(1)$ amort. *(vložit do $(u)$; u neor. i do $(v)$)* |
| **Smazání hrany** | $O(1)$ | $O(\deg(u))$ *(najít a vyhodit prvek)* |
| **Je $(u)$ spojen s $(v)$?** | $O(1)$ | $O(\deg(u))$ *(setříděný seznam $\to O(\lg n)$ dle `pr9`)* |
| **Seznam sousedů vrcholu $(v)$** | $O(n)$ *(projít celý řádek)* | $O(1)$ ukazatel + $O(\deg(v))$ iterace |
| **Stupeň $\deg(v)$** | $O(n)$ *(spočítat jedničky v řádku)* | $O(1)$ *(pokud držím délku)*, jinak $O(\deg(v))$ |
| **Iterace přes všechny hrany** | $O(n^2)$ *(projdu celou matici)* | $O(n + m)$ |
| **Vyhledání libovolné hrany** | $O(n^2)$ | $O(n + m)$ |
| **Inicializace ($n$ vrcholů)** | $O(n^2)$ | $O(n)$ |
| **Prostor (paměť)** | $\Theta(n^2)$ | $\Theta(n + m)$ |

### Výhody a nevýhody reprezentací
- **Matice sousednosti:** `+` test existence hrany, přidání/smazání hrany v $O(1)$, přímé maticové výpočty (centrality, mocniny $A$); `−` paměť $\Theta(n^2)$ zabíjí velké řídké sítě, změna $n$ stojí $O(n^2)$, pomalý průchod sousedů $O(n)$.
- **Seznam sousedů:** `+` paměť $\Theta(n+m)$ ideální pro řídké reálné sítě ($m = O(n)$), rychlá iterace přes sousedy i všechny hrany $O(n+m)$; `−` test hrany trvá $O(\deg(u))$ (nebo $O(\lg n)$ při setřídění).
- **Matice incidence (`pr1`):** `+` přirozeně reprezentuje multigrafy a orientaci; `−` paměť $\Theta(n \cdot m)$ obrovská pro velké sítě.
- **Seznam hran (`pr1`):** `+` nejúspornější pro uložení / streamy dat $\Theta(m)$; `−` pomalé dotazy na sousedy i stupeň $O(m)$.

### Souhrn složitostí algoritmů z celého semestru (`pr2`–`pr9`)

| Úloha / Algoritmus | Časová složitost | Přednáška / poznámka |
|---|---|---|
| **Výpočet centralit (best)** | $O(mn)$ | `pr9` (přes nejkratší cesty) |
| **Floyd–Warshall** | $O(n^3)$ | `pr1`, `pr2` (trojitý cyklus $k, i, j$) |
| **BFS (komponenty / sampling)** | $O(n + m)$ / $O(n')$ | `pr3`, `pr9` (lineární k velikosti vzorku) |
| **Počítání trojúhelníků** | $O(m^{1.41})$ | `pr9` |
| **Počítání graphletů velikosti $k$** | $O(n^k)$ | `pr9` |
| **Eigenvector / PageRank / spektrální dekompozice** | $O(n^3)$ | `pr9` (vlastní vektory/čísla) |
| **Nalezení kliky velikosti $k$** | $O(n^k k^2)$ | `pr4` (pro řídké grafy) |
| **Všechny maximální / největší klika (Bron–Kerbosch s pivotováním)** | $O(3^{n/3})$ | `pr4` |
| **Girvan–Newman (betweenness clustering)** | $O(n^3)$ na krok (až $m\times$) / celkem $O(m^2 n)$ | `pr4`, `pr9` (jen pro stovky uzlů) |
| **Louvain method** | $O(n \log n)$ | `pr5` |
| **Konstrukce sítě z vektorových dat** | min $O(n^2)$, vysoká dimenze $O(n^3)$ | `pr6` |
| **Generování náhodného grafu $G_{n,p}$** | $\Theta(n^2)$ | `pr7` (přes $\binom{n}{2}$ dvojic) |
| **Simulace BA modelu (pole výskytů)** | $O(n)$ | `pr8` |

---

## 2. Super otázka: Vlastnosti sítí (lokální vs. globální), vzorce a proč jsou zajímavé (`pr2`–`pr4`, `pr9`–`pr10`)

> **Strukturální vs. dynamická důležitost (`pr2`):** Strukturální = pozice v topologii; dynamická = změna uzlu $u$ vyvolá změnu u mnoha dalších (vliv, šíření nemocí). **Centrality nejsou metriky** (porušují symetrii / trojúhelníkovou nerovnost v orient. grafech) a **obecně spolu nekorelují**.

### A. Lokální vlastnosti (popisují jednotlivý uzel nebo dvojici uzlů)

| Vlastnost | Přesný vzorec | Proč je zajímavá / co odhalí |
|---|---|---|
| **Stupeň / Degree centrality** | $d_i = \sum_j A_{ij}$ *(orient.: in-degree, out-degree)* | Lokální konektivita/vliv (sociální síť = vlivný člověk; citační = in-degree = vliv publikace). |
| **Excentricita & Eccentricity c.** | $e(v_i) = \max_j \{d(v_i, v_j)\}$, $c(v_i) = \frac{1}{e(v_i)}$ | Nejhorší dostupnost z uzlu. Pokud $e(v_i) = d(G)$ (průměru), je to **outlier**. Málo se používá. |
| **Průměrná vzdálenost uzlu** | $l_i = \frac{1}{n} \sum_j d_{ij}$ | Jak blízko má uzel $i$ k ostatním (malá hodnota = rychlý přístup k informacím). Inverzní vůči ostatním centralitám. |
| **Closeness centrality** | $C_i = \frac{1}{l_i} = \frac{n}{\sum_j d_{ij}}$ | Rychlost šíření/ovlivnění ze strany uzlu $i$ (převrácená hodnota $l_i$, aby větší = centrálnější). |
| **Harmonic closeness** | $C_i' = \frac{1}{n - 1} \sum_{j (\neq i)} \frac{1}{d_{ij}}$ *($d_{ij}=\infty \Rightarrow 0$)* | Řeší nesouvislé sítě; přirozeně dává větší váhu blízkým uzlům. V praxi málo užívaná. |
| **Betweenness centrality** | $x_i = \sum_{st} \frac{n_{st}^i}{g_{st}}$ *(jediná cesta: $\sum_{st} n_{st}^i$)*<br>Norm.: $x_i = \frac{1}{n^2} \sum_{st} \frac{n_{st}^i}{g_{st}}$ | Měří roli **mostu / úzkého hrdla** (podíl nejkratších cest $s\to t$ přes $i$). Min v souvislém grafu $2n-1$, max ve hvězdě $n^2-n+1$. Velký poměr $\max/\min \cong \frac{1}{2}n \Rightarrow$ stabilní žebříček lídrů. |
| **Eigenvector & Katz c.** | *(na slidech bez vzorce — vizuální srovnání `pr2`)* | Důležitost roste s důležitostí sousedů (založené na stupních). Eigenvector koncentruje váhu v nejhustším shluku, Katz ji plynuleji šíří. |
| **Lokální shlukovací koef. (CC)** | $C(v_i) = \frac{m_i}{\binom{n_i}{2}} = \frac{2 m_i}{n_i(n_i - 1)}$ | Hustota trojúhelníků kolem $v_i$ ($n_i$ = počet sousedů, $m_i$ = počet hran mezi nimi). Ukazuje uzavřenost okolí (*"přítel mého přítele je můj přítel"*). |
| **Lokální reciprocita** | $r_i = \frac{1}{d_i} \sum_j A_{ij} A_{ji}$ | Podíl obousměrných vazeb (*co-links*) v orient. grafu (cykly délky 2). |
| **Strukturální podobnost** | Spol. sousedé: $n_{ij} = \sum_k A_{ik} A_{kj}$<br>Kosinová: $\sigma_{ij} = \frac{n_{ij}}{\sqrt{d_i d_j}} = \frac{\sum_k A_{ik}A_{kj}}{\sqrt{d_i d_j}}$ | *Structural equivalence* = dva uzly sdílejí stejné sousedy (kosinová odvozena přes $A_{ik}^2=A_{ik}$). Další: Jaccard, Pearson, Spearman. Vstup pro aglomerativní shlukování. |

> **Chyták — 2 problémy Closeness centrality (`pr2`):**
> 1. **Malý rozptyl hodnot:** $l_i$ roste jen jako $\log n$ → poměr $\max/\min$ je malý (např. IMDB $3{,}6$ vs. BC $1000$) → hodnoty si jsou blízké a malá změna sítě rozhází pořadí.
> 2. **Nesouvislé sítě:** $d_{ij}=\infty \Rightarrow C_i=0$. Omezení na jednotlivé komponenty dá uzlům v malých komponentách nesmyslně vyšší $C_i$ než ve velké komponentě → řešení = **Harmonic closeness**.

### B. Globální vlastnosti (popisují celou síť)

| Vlastnost | Přesný vzorec | Proč je zajímavá / co odhalí |
|---|---|---|
| **Hustota ($H$)** | $H = \frac{m}{\frac{1}{2} n(n - 1)} \in [0, 1]$ | Řídká ($m=O(n)$) vs. hustá ($m=\Theta(n^2)$). Reálné sítě jsou řídké ($m \ll m_{\max}$); pro husté selhávají některé komunitní algoritmy. |
| **Průměrný stupeň** | $\langle d \rangle = \mu_d = \frac{2m}{n} = \frac{\sum_i d_i}{n}$ | Základní hustota propojení na uzel; určuje perkolační přechody v $G_{n,p}$. |
| **Distribuce stupňů** | $f(k) = P(X=k) = \frac{N_k}{n}$ | Odliší náhodnou síť (Poisson, uzly kolem průměru) od bezškálové (mocninný zákon $p(d)\approx d^{-\alpha}$, přítomnost hubů). |
| **Souvislost & komponenty** | Blokově diagonální matice $A$ (`pr3`) | Reálné sítě bývají nesouvislé s jednou **obří komponentou** (*giant component*, $\Theta(n)$). Určuje dosažitelnost a výběr podgrafu k analýze. |
| **Průměr sítě (*diameter*)** | $d(G) = \max_i \{e(v_i)\} = \max_{i,j} \{d(v_i, v_j)\}$ | Nejdelší nejkratší cesta v grafu (horní mez vzdáleností). |
| **Průměrná vzdálenost** | $\mu_L = \frac{2}{n(n-1)} \sum_i \sum_{j > i} d(v_i, v_j)$ | Testuje **fenomén malého světa**: $L \approx \frac{\log n}{\log \langle d \rangle} \ll n$. |
| **Globální shlukování** | $C^{(2)} = \frac{1}{n} \sum_i C_i$<br>$C^{(1)} = \frac{3 \times \#\text{trojúhelníků}}{\#\text{spojených trojic}}$ | Reálné sítě mají vysoké shlukování oproti $G_{n,p}$. **$C^{(2)}$** dává vyšší váhu uzlům s **nízkým stupněm**, **$C^{(1)}$** (tranzitivita) dává vyšší váhu uzlům s **vysokým stupněm**. |
| **Globální reciprocita** | $r = \frac{1}{m} \sum_{ij} A_{ij} A_{ji}$ | Míra vzájemného propojení v celé orientované síti (např. co-links na webu). |
| **Modularita ($Q$)** | $Q = \frac{1}{2m} \sum_{ij} \left(A_{ij} - \frac{k_i k_j}{2m}\right) \delta(c_i, c_j) \in [-0.5, 1)$ | Kvalita rozdělení do komunit (nebo shody kategoriálních atributů). Viz detailní vysvětlení níže. |
| **Asortativita ($r$)** | Kategoriální: $\frac{Q}{Q_{\max}}$<br>Spojitá / Stupně: viz blok níže | *Homofilie* ($r>0$: podobné s podobným, sociální sítě mají jádro–periferii) vs. *Heterofilie* ($r<0$: Internet, biologické sítě mají hvězdicovou strukturu). |
| **Lokální substruktury** | **Graphlets** (všechny souvislé podgrafy velikosti $k$)<br>**Motifs** (častější než v náhodné síti) | **Graphlets** tvoří otisk (*fingerprint*) sítě (detekce anomálií, rozlišení domén); **Motifs** odhalují funkční stavební bloky nad rámec náhody. |

> **Chyták v češtině:** **Průměr sítě (*diameter*, $D$)** = **MAX** (nejdelší z nejkratších cest). **Průměrná vzdálenost ($\mu_L, L$)** = **PRŮMĚR** všech dvojic!

### Modularita $Q$ — jednoduše i přesně (`pr4`, `pr10`)
- **Jednoduché vysvětlení:**
  $$Q = (\text{podíl hran uvnitř komunit}) - (\text{očekávaný podíl hran uvnitř komunit v náhodné síti se stejnými stupni})$$
- **Odvození krok za krokem:**
  1. Počet hran uvnitř komunit: $\frac{1}{2}\sum_{ij} A_{ij}\delta(c_i,c_j)$ (Kroneckerovo $\delta(c_i,c_j)=1$ pro $c_i=c_j$, jinak $0$; $\frac{1}{2}$ protože v neorient. grafu každou hranu počítáme dvakrát).
  2. Náhodný graf se stejnými stupni má $2m$ konců hran (*stubs*). Uzel $i$ má $k_i$ hran, šance že druhý konec padne na jeden z $k_j$ konců uzlu $j$ je $\frac{k_j}{2m}$ → očekávaný počet hran mezi $i,j$ je $\frac{k_i k_j}{2m}$.
  3. Odečteme skutečné minus očekávané a vydělíme $m$ (podíl hran):
     $$Q = \frac{1}{2m}\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right)\delta(c_i, c_j)$$
- **Hodnoty a pasti:**
  - $Q \in [-0.5, 1)$; vše v 1 komunitě $\Rightarrow \delta=1 \Rightarrow Q = 0$; $Q < 0$ = méně vnitřních hran než náhodně (např. každý uzel sám).
  - **Nesrovnávat sítě různé velikosti:** max $Q$ roste s velikostí sítě a počtem dobře oddělených komunit.
  - **Resolution limit problem:** maximalizace $Q$ někdy rozbíjí velké komunity, jindy slévá malé komunity pod práh (závislý na $m$ a propojenosti) do větších.

### Asortativita (*Assortative Mixing*, `pr10`)
1. **Kategoriální (diskrétní) atributy ($c_i \in \{1,\dots,n_c\}$):**
   - Modularita $Q$ nedosáhne $1$ ani když jsou všechny vrcholy stejného typu → normalizace přes $Q_{\max}$ (případ $\delta(c_i,c_j)=1$ pro všechny hrany $A_{ij}=1$):
     $$Q_{\max} = \frac{1}{2m}\left(2m - \sum_{ij}\frac{k_i k_j}{2m}\delta(c_i, c_j)\right), \qquad \frac{Q}{Q_{\max}} = \frac{\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right)\delta(c_i, c_j)}{2m - \sum_{ij}\frac{k_i k_j}{2m}\delta(c_i, c_j)}$$
2. **Spojité atributy ($x_i$):**
   - Vážený průměr přes hrany: $\mu = \frac{1}{2m}\sum_i k_i x_i$.
   - Kovariance: $\operatorname{cov}(x_i, x_j) = \frac{1}{2m}\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right) x_i x_j$ *(stejná struktura jako $Q$!)*.
   - Normalizovaný koeficient $r$ (varianta Pearsona):
     $$r = \frac{\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right) x_i x_j}{\sum_{ij}\left(k_i \delta_{ij} - \frac{k_i k_j}{2m}\right) x_i x_j}$$
3. **Korelace stupňů ($x_i = k_i$):**
   - Dosadíme $k_i, k_j$ místo $x_i, x_j$:
     $$\operatorname{cov}(k_i, k_j) = \frac{1}{2m}\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right) k_i k_j, \qquad r = \frac{\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right) k_i k_j}{\sum_{ij}\left(k_i \delta_{ij} - \frac{k_i k_j}{2m}\right) k_i k_j}$$
   - **Závěr z tabulky (`pr10`, M. Newman 2003):** Sociální sítě téměř vždy asortativní ($r > 0$), technologické a biologické sítě disasortativní ($r < 0$).

---

## 3. Algoritmy: kroky, složitost, co optimalizují/hledají

### 3.1 Cesty a souvislost (`pr2`, `pr3`)
1. **Floyd–Warshall (`pr2`):**
   - **Co hledá:** Nejkratší cesty mezi všemi dvojicemi vrcholů (převádí matici cen na matici vzdáleností) + detekuje záporný cyklus.
   - **Princip:** Trojúhelníková nerovnost $c_{ij} \le c_{ik} + c_{kj}$, relaxace při $c_{ij} > c_{ik} + c_{kj}$.
   - **Kroky:** Pro $k=1\dots n$: pro $i=1\dots n$: pro $j=1\dots n$: když $c_{ij} > c_{ik} + c_{kj}$, nastav $c_{ij} := c_{ik} + c_{kj}$.
   - **Složitost:** $O(n^3)$.
2. **Komponenty souvislosti přes BFS (`pr3`):**
   - **Co hledá:** Všechny souvislé komponenty grafu.
   - **Kroky:** (1) Z náhodného uzlu $i$ spusť BFS a označ dosažené uzly $n=1$. (2) Pokud označeno všech $N$ uzlů → souvislý, konec; jinak krok 3. (3) Zvyš $n \to n+1$, vyber neoznačený uzel $j$, spusť BFS a označ dosažené uzly štítkem $n$, vrať se na krok 2.
   - **Složitost:** $O(n+m)$.

### 3.2 Detekce komunit (`pr3`–`pr5`)
- **Rozdělení metod:** Shora dolů (divizivní — hledají slabá místa/řezy) vs. Zdola nahoru (aglomerativní — z $K_2$ na větší celky); nepřekrývající se vs. překrývající se. Snadná jen pro **řídké grafy** ($m = O(n)$).
- **Kombinatorická náročnost (`pr4`):** Přesné dělení je **NP-těžké**. Bi-partition: $\frac{n!}{n_1! n_2!}$; do $k$ tříd: Stirlingova čísla 2. druhu $S(n,k) = \frac{1}{k!}\sum_{j=0}^k (-1)^j \binom{k}{j}(k-j)^n$; všech rozkladů: Bellovo číslo $B_n = \sum_{k=1}^n S(n,k)$.

| Algoritmus | Co hledá / optimalizuje | Jednotlivé kroky | Složitost | Omezení / poznámka |
|---|---|---|---|---|
| **Hierarchické shlukování** (`pr3`) | Vnořené shluky (dendrogram) na základě strukturální podobnosti $\text{sim}_{ij}$ (např. kosinová). | 1. Každý uzel = vlastní komunita, spočítej $\text{sim}_{ij}$.<br>2. Sluč dvojici komunit s nejvyšší podobností.<br>3. Aktualizuj podobnosti (Single: $\min$, Complete: $\max$, Average/Ravasz: $\text{avg}$).<br>4. Opakuj do 1 komunity; řež dendrogram na zvolené úrovni. | Závisí na matici podobnosti a aktualizaci | Řez může být subjektivní (často se vybírá přes $Q$). |
| **Kliky & CPM (Clique Percolation)** (`pr4`) | **Překrývající se** $k$-clique komunity (maximální řetězce $k$-klik sdílejících $k-1$ uzlů). | 1. Najdi všechny **maximální kliky** (Bron–Kerbosch s pivotováním).<br>2. Sestroj *clique–clique overlap matrix* (diag = velikost kliky, mimo = sdílené uzly).<br>3. Prahuj matici: diag $\ge k \to 1$, mimo $\ge k-1 \to 1$, jinak $0$.<br>4. Souvislé komponenty = $k$-clique komunity. | Kliky v řídkém grafu: vel. $k$: $O(n^k k^2)$, max. kliky (Bron–Kerbosch): $O(3^{n/3})$ | Pattern matching; nevhodné pro velké grafy; přehlédne vizuálně jasné, ale ne-klikové komunity. |
| **Graph Cuts & Max-Flow Min-Cut** (`pr4`) | **Minimalizuje řez** mezi skupinami ($V_1, V_2$), aby uvnitř zůstalo max hran. | **Vzorce řezů:**<br>- Graph cut: $\text{cut}(V_1,V_2) = \sum_{i\in V_1, j\in V_2} e_{ij}$ (min-cut: $\min_U E(U, V-U)$)<br>- Ratio cut: $\frac{\text{cut}}{\|V_1\|} + \frac{\text{cut}}{\|V_2\|}$<br>- Normalized cut: $\frac{\text{cut}}{\text{Vol}(V_1)} + \frac{\text{cut}}{\text{Vol}(V_2)}$, $\text{Vol}(V_1)=\sum_{i\in V_1} k_i$<br>- Quotient cut (conductance): $\frac{\text{cut}}{\min(\text{Vol}(V_1),\text{Vol}(V_2))}$<br>**Max-flow:** najdi max tok mezi $Z$ a $S$ $\to$ cena min řezu. | NP-těžké přesně; max-flow polynomiální, ale nutná iterativní bisekce | Min-cut bez normalizace odřezává 1 izolovaný uzel! Max-flow umí orientované grafy, ale neznáme $Z, S$, velikosti ani počet komunit. |
| **Kernighan–Lin** (`pr4`) | **Bi-partition** se zachováním daných velikostí skupin; minimalizuje velikost řezu (optimalizuje funkci $g$). | 1. Náhodně rozděl uzly do 2 skupin $A, B$ daných velikostí.<br>2. Pro všechny nezaměněné páry $(a\in A, b\in B)$ spočítej zisk $g_{ab} = D_a + D_b - 2c_{ab}$.<br>3. Trvale (pro daný průchod) vyměň pár s max $g_{ab}$ (i kdyby řez mírně zhoršil) a aktualizuj $D'_x = D_x + 2c_{xa} - 2c_{xb}$, $D'_y = D_y + 2c_{yb} - 2c_{ya}$.<br>4. Po vyčerpání tahů vyber nejlepší mezistav ze sekvence.<br>5. Opakuj celé průchody do konvergence. | Heuristika (na slidech bez $O()$) | Zachovává velikost skupin, což u reálných nerovnoměrných komunit vadí; řeší jen 2 skupiny (pak rekurze). |
| **Girvan–Newman** (`pr4`) | **Divizivní** rozklad odstraňováním mostů; počet komunit určuje přes **max modularitu $Q$**. | 1. Spočítej *edge betweenness* $C_B(e) = \sum_{s\neq t}\frac{\sigma_{st}(e)}{\sigma_{st}}$ všech hran.<br>2. Odstraň hranu s nejvyšším $C_B(e)$.<br>3. **Přepočti** $C_B(e)$ zbývajících hran.<br>4. Opakuj do prahu / prázdna; vyber řez dendrogramem s nejvyšší modularitou $Q$. | $O(n^3)$ na krok (až $m\times$) / celkem $O(m^2 n)$ | Extrémně pomalé → použitelné jen pro několik set uzlů. |
| **Louvain method** (`pr5`) | **Hladová víceúrovňová optimalizace modularity $Q$** (nepřekrývající se). | 1. Každý uzel = vlastní komunita.<br>2. **Fáze I:** Pro každý uzel $i$ zkus přesun do komunity souseda $j$; vyber tu s max nárůstem $Q$. Opakuj do lokálního maxima.<br>3. **Fáze II:** Slouč komunity do superuzlů (vnitřní hrany → váha smyčky, mezi komunitami → součet vah).<br>4. Opakuj Fázi I+II, dokud $Q$ roste. | $O(n \log n)$ | Rychlý na velkých sítích, ale podléhá *resolution limit* modularity. |
| **Walktrap** (`pr5`) | **Hierarchické shlukování** založené na délce náhodné procházky (náhodná procházka zůstává v hustých podgrafech); počet komunit dle $Q$. | 1. Každý uzel = vlastní komunita.<br>2. Spočítej vzdálenosti mezi sousedními vrcholy pomocí náhodných procházek.<br>3. Sluč 2 nejbližší komunity.<br>4. Aktualizuj vzdálenosti mezi komunitami.<br>5. Opakuj $n-1$ kroků do 1 komunity; vyber řez dle $Q$. | Polynomiální (na slidech bez $O()$) | Kvalitní hierarchie díky dynamice náhodné procházky. |
| **Lokální expanze — Zaiane et al. (2009)** (`pr5`) | Lokální komunita $D = C \cup B$ kolem seedu; maximalizuje **ostrost hranice (*sharpness*) $R$**. | 1. Start z 1 seedu $v_i \Rightarrow D=B=\{v_i\}$, plášť $S=$ sousedé $v_i$.<br>2. Pro každý uzel v $S$ spočítej ostrost hranice $R = \frac{B_{in\_edge}}{B_{out\_edge}+B_{in\_edge}} \in (0,1)$ ($B_{in}$: $B\leftrightarrow D$, $B_{out}$: $B\leftrightarrow S$, hrany uvnitř jádra $C$ se nepočítají).<br>3. Přidej uzel s max $R$ (pokud nové $R >$ současné $R$), aktualizuj $D, B, S$.<br>4. Opakuj, dokud $R$ roste. | Lokální (nezná celý graf) | Závisí na výběru seedu; vhodné pro obří sítě, kde nelze načíst celý graf. |

### 3.3 Konstrukce sítí z vektorových dat (`pr5`, `pr6`)
- **Dva přístupy:** *Task-independent* (unsupervised, jen unlabeled data) vs. *Task-dependent* (labeled + unlabeled).
- **Postup:** Funkce podobnosti/vzdálenosti (Gaussian RBF kernel, kosinová, korelace, co-occurrence, Eukleidovská) $\to$ úplný graf $\to$ **sparsifikace** (pravidlo přidání hran).
- **Gaussian RBF kernel:**
  $$K(x, y) = \exp\left\{-\frac{\|x - y\|^2}{2\sigma^2}\right\}, \qquad \sigma > 0, \quad K(x, x) = 1$$
- **Pravidla tvorby hran:**
  - **$k$-NN:** Hrana $v_i \to v_j$, pokud $v_j$ je mezi $k$ nejbližšími sousedy $v_i$. Obecně **orientovaná**! *Slabina:* v řídkých oblastech nutí spojit vzdálené nepodobné body; v hustých může odříznout stejně blízké.
  - **$\varepsilon$-radius:** Hrana když $d(v_i, v_j) < \varepsilon$. Obecně **neorientovaná** ($W_{ij}=W_{ji}$). *Slabina:* citlivá na $\varepsilon$ — v řídkých oblastech vznikají izolované uzly a nesouvislé komponenty, v hustých přebytek hran.
  - **Kombinovaná metoda:** $\mathcal{N}(v_i) = \begin{cases} \varepsilon\text{-radius}(v_i), & \text{pokud } |\varepsilon\text{-radius}(v_i)| > k \\ k\text{-NN}(v_i), & \text{jinak} \end{cases}$
  - **$b$-matching:** Každý uzel má přesně $b$ sousedů → pravidelná síť (nemá vlastnosti reálných sítí).
  - **NNN (*Nearest Neighbor Networks*):** (1) Spoj vzájemně nejbližší ($o_i \in N(o_j) \land o_j \in N(o_i)$ → neorient. graf). (2) Najdi $g$-kliky. (3) Slouč překrývající se kliky do shluků.
  - **LRNet:** (1) Matice podobnosti $S$. (2) Lokální reprezentativnost $f(N, NN)$ ($N$ = stupeň, $NN$ = počet uzlů, jimž je nejbližším sousedem). (3) Uzly $V$. (4) Hrana $(v_i,v_j)$ pokud je $o_j$ reprezentativním sousedem $o_i$ (různý počet hran).
- **Kvalita shlukování (`pr6`):** Modularita, **Silueta (*Silhouette score*)** $\in [-1, 1]$ ($1$ = správný shluk, $0$ = překryv, $<0$ = špatně přiřazeno), profily průměrných hodnot markerů.
- **Složitost konstrukce + detekce:** min **$O(n^2)$**, u vysoké dimenze **$O(n^3)$**.

### 3.4 Odhad distribuce a Vzorkování / Sampling (`pr9`, `pr10`)
- **Odhad distribuce (3 kroky):** (1) Výběr kandidátů (Poisson, Power-law, Exp) → (2) Fitting parametrů (**MLE** = Maximum Likelihood Estimation, **MME** = Moment Matching) → (3) Goodness-of-fit ($\chi^2$, **Kolmogorovův–Smirnovův test**, AIC, BIC).
- **KS test:** Neparametrický test na shodu distribucí pomocí maximálního svislého rozdílu CDF:
  $$D(P, Q) = \max_{x \in S} |P(x) - Q(x)| \in [0, 1] \qquad (D = 0 \iff P = Q)$$
  *Normalizace pro vzorky (`pr10`):* převod na kumulativní distribuci (CDF) $\to$ logaritmická osa $x$ $\to$ vydělení maximem do $[0,1]$.
- **Proč vzorkování:** Složitost alg. (miliardy uzlů neřešitelné), velikost dat (FB: $10^9 \times 100 \times 8\text{ B} = 800\text{ GB}$), skrytá síť (soukromí), dynamika v čase, vizualizace, skryté populace, sparsifikace.
- **Přístupy dle dostupnosti:** Plný přístup (v paměti) / Omezený přístup (crawling po sousedech) / Stream (pevně velký rezervoár).
- **Přístupy dle cíle:** *Scaledown* ($n' \ll n$, zachovat vlastnosti), *Back-in-time* (napodobit $G_{n'}$), *Local substructures* (odhad četnosti graphletů/motivů).

| Metoda vzorkování | Princip a pravděpodobnost | Zkreslení / vlastnost |
|---|---|---|
| **RN** *(Random Node)* | Každý uzel vybrán s uniformní pstí $\frac{1}{n}$, hrany $E_S = \{(u,v)\in E \mid u,v \in V_S\}$. | **Nezkreslený** odhad prům. stupně a distribuce stupňů. |
| **RDN / RPN** *(Degree / PageRank)* | Výběr uzlu úměrný $\frac{d(u)}{2m}$ (resp. PageRanku). | Zkresleno pro **uzly s vysokým stupněm** (RPN méně než RDN). |
| **RE** *(Random Edge)* | Uniformní výběr hran → oba krajní uzly ($p \sim \frac{d(u)}{2m}$). | Hrany nezkreslené, **uzly zkreslené k hubům**; ničí komunity a souvislost. |
| **RNE** *(Node-Edge)* | Uniformní uzel → náhodná jeho hrana. | Hrany u vysokých stupňů **podhodnoceny**, u nízkých nadhodnoceny. |
| **BFS / DFS** | Prohledávání do šířky ($O(n')$) / do hloubky ze seedu. | Lokální oblast (BFS) / vzdálené uzly (DFS); **zkresleno k hubům**. |
| **Snowball (SBS)** | Jako BFS, ale z každého uzlu vybírá jen **$k$** nenavštívených sousedů. | Skryté populace; podobné zkreslení uzlů jako BFS. |
| **Forest Fire (FFS)** | Pravděpodobnostní BFS: zapálí $k \sim \text{Geom}(p)$ sousedů, průměr $x = \frac{p}{1-p}$ (doporučeno $p=0.7 \Rightarrow 2.33$; $p=1 \Rightarrow$ BFS). | Nízké celkové zkreslení v BA testu (`pr10`), ale může **skončit předčasně**. |
| **RWS** *(Random Walk)* | Z $v_k$ přechod k sousedovi s pstí $\frac{1}{d(v_k)}$. | Uzel ve vzorku s $p_d = \frac{d(u)}{2m}$ → **zkresleno k hubům**; může uváznout v malé komponentě. |
| **RWR / RWJ** *(Restart / Jump)* | S pstí $c$ (obv. $0.15$) skok zpět do $v_0$ (**RWR**), nebo na náhodný uzel $v\in V$ (**RWJ**). | RWR zkreslen okolím $v_0$; RWJ neuvázne v komponentě, stále preferuje huby. |
| **RWMH** *(Metropolis–Hastings)* | Z $v$ vyber souseda $u$, náhodné $p \sim U(0,1)$; přesuň se do $u$, **pokud $p \le \frac{d(v)}{d(u)}$**, jinak zůstaň ve $v$. | **Eliminuje zkreslení k hubům** (MCMC → uniformní návštěvy bez znalosti celého grafu!). |

---

## 4. Modely sítí a Odolnost sítí (`pr6`–`pr8`, `pr11`)

### Srovnání 4 základních modelů

| Vlastnost | Pravidelná mřížka (`pr6`) | Náhodný graf $G_{n,p}$ (`pr6`, `pr7`) | Malý svět WS / WN (`pr7`) | Bezškálový BA (`pr8`) |
|---|---|---|---|---|
| **Jak vzniká** | Pevné lokální vazby | Každá dvojice spojena nezávisle s pstí $p$ | Kruhová mřížka + přepojení (WS) nebo přidání (WN) s pstí $p$ | **Růst** + **preferenční připojování** ($p_i = \frac{d_i}{2mt}$) |
| **Distribuce stupňů** | Konstantní (regulární) | Binomická $\approx$ **Poissonova** (homogenní kolem $\langle d \rangle$) | Podobná Poissonově | **Mocninná** $p(d) \approx d^{-\alpha}$, $\alpha = 3$ |
| **Prům. vzdálenost $L$** | Velká | Malá ($L \approx \frac{\log n}{\log \langle d \rangle}$ pro $\langle d \rangle > 3.5$) | Malá ($L_{\text{sw}} \sim L_{\text{rand}}$) | Velmi malá (ultra-small pro $\alpha < 3$) |
| **Shlukování $C$** | Vysoké ($\Delta$) nebo $0$ ($\square$) | Nízké ($C = p = \frac{\langle d \rangle}{n-1} \to 0$) | **Vysoké** ($C_{\text{sw}} \gg C_{\text{rand}}$ v $\langle p_1,p_2\rangle$) | Nízké (klesá s $n$) |
| **Huby (centra)** | Ne | Ne (chvost klesá jako $1/d!$) | Ne | **Ano** (starší uzly bohatnou) |
| **Souvislost** | Vždy souvislá | Až od $\langle d \rangle > \log n$ | WS může rozbít; WN vždy souvislý | Vždy souvislý (z souvislého $G_0$) |

### Detaily k modelům, na které se ptá zkouška
1. **Náhodný graf ($G_{n,m}$ vs. $G_{n,p}$, `pr6`, `pr7`):**
   - $G_{n,m}$ (Erdős–Rényi): pevně $m$ hran ($\langle d \rangle = \frac{2m}{n}$). $G_{n,p}$ (Gilbert, colloquially ER): každá z $\binom{n}{2}$ hran s pstí $p$ ($\Theta(n^2)$ generování, $\langle d \rangle = (n-1)p \approx np$).
   - Binomická distribuce $p(d) = \binom{n-1}{d} p^d (1-p)^{n-1-d} \approx$ Poisson $p(d) = \frac{c^d}{d!}e^{-c}$ ($c=\langle d \rangle$).
   - **Fázový přechod (perkolace) v $G_{n,p}$:**
     - $\langle d \rangle < 1$: malé komponenty (stromy / 1 cyklus), max $O(\log n)$.
     - $\langle d \rangle = 1$: **perkolační práh** → vznik obří komponenty $O(n^{2/3})$, špička průměru $D$.
     - $\langle d \rangle > 1$: obří komponenta $\Theta(n)$, druhá největší $O(\log n)$; od $\langle d \rangle > 3.5$: $L \approx \frac{\log n}{\log \langle d \rangle}$.
     - $\langle d \rangle > \log n$ (min $\frac{n\log n}{2}$ hran): téměř každý graf souvislý.
   - **Proč nevyhovuje reálným sítím:** nemá power-law stupně (žádná centra), má příliš nízké shlukování ($C=p \to 0$) a nemá komunity.
2. **Model malého světa (`pr7`):**
   - Experimenty: Milgram 1967 ($L=5.5, D=12$, "6 stupňů odloučení"), Dodds/Watts 2003 e-maily ($L=4.05$), Erdősovo a Baconovo číslo.
   - **WS (1998):** pro $p=0$ mřížka, pro $p=1$ náhodný graf; v širokém intervalu $\langle p_1, p_2 \rangle$ klesá $L$ prudce, ale $C$ pomalu → vysoké $C$ + malé $L$.
   - **WN (1999):** hrany jen přidává (nemaže mřížku) → nevznikají izolované komponenty, snazší analýza.
   - *(Vzorce ze slidu — poznámka přednášející: „není potřeba znát“)*:
     $$C_{\text{WS}}(p) = \frac{3(\langle d \rangle-1)}{2(2\langle d \rangle-1)}(1-p)^3, \qquad C_{\text{WN}}(p) = \frac{3(\langle d \rangle-1)}{2(2\langle d \rangle-1)+4\langle d \rangle p(p+2)}, \qquad L(n,p) = \frac{n}{\langle d \rangle}f(n\langle d \rangle p)$$
3. **Bezškálový graf & BA model (`pr8`):**
   - **Mocninný zákon:** $f(x) = bx^\alpha \iff \log f(x) = \log b + \alpha \log x$ (přímka v log-log grafu se sklonem $\alpha$). Pro stupně: $p(d) \approx C d^{-\alpha}$ (typicky $2 \le \alpha \le 3$, často až od $x_{\min}$).
   - **Co znamená *scale-free*:** Heavy-tailed / right-skewed rozdělení → pro $\alpha \le 3$ neexistuje charakteristické měřítko (průměr nemá vypovídací hodnotu; škálování $d \to Cd$ jen posune přímku v log-log grafu).
   - **BA model:** Vstup souvislý $G_0$ ($n_0$ uzlů) a $m \le n_0$. V každém kroku $t$ přibude 1 uzel s $m$ hranami; připojí se k $i$ s pstí $\frac{d_i}{\sum_j d_j} = \frac{d_i}{2mt}$. Výsledek: $N = t+n_0$, cca $n_0 + mt$ hran, $\alpha = 3$ (nezávisle na $m$), struktura *core–periphery*. Simulace v $O(n)$ přes pole výskytů uzlů.
   - **PMF / CDF / CCDF (`pr8`):**
     - PMF: $p_X(x) = P(X = x)$ | CDF: $F_X(x) = P(X \le x)$ | CCDF: $\bar{F}_X(x) = P(X > x) = 1 - F_X(x)$.
     - **Chyták:** Pro odhad mocninného zákona použij vždy **CCDF** $F(x) = P(X \ge x)$!

### Odolnost sítí (`pr11`)
- **Inverzní perkolace:** *Site percolation* (odstraňování vrcholů) vs. *Bond percolation* (odstraňování hran). Hledáme kritický podíl odstraněných $f_c$, kdy zmizí obří komponenta ($P_\infty \sim |f - f_c|^\beta$).
- **Náhodná selhání** (odstranění s pstí $1-p$) vs. **Cílený útok** (vrcholy s max degree nebo hrany s max edge betweenness).

| Typ sítě | Náhodné selhání | Cílený útok (na huby) |
|---|---|---|
| **Náhodný graf ($G_{n,p}$)** | Rozpad pomalý (vrcholy ničí rychleji než hrany). | Podobně citlivý jako při selhání (stupně jsou homogenní, nemá super-huby). |
| **Bezškálová síť (SF)** | **Extrémně odolná** ($f_c \to 1$): drtivá většina uzlů má malý stupeň, huby náhodný zásah přežijí. | **Extrémně zranitelná** (velmi nízké $f_c$): vyřazení pár % hubů rozbije celou síť (např. Gnutella: $2{,}8\,\%$ hubů zmenší obří komponentu téměř na polovinu). |

- **Kaskádová selhání:** Každý uzel má zatížení $L_j$ a kapacitu:
  $$C_j = (1 + \alpha) L_j \qquad (\alpha \ge 0 \text{ parametr tolerance})$$
  Selhání uzlu přerozdělí jeho zatížení na zbývající uzly → pokud u některého $L_{\text{nové}} > C_j$, selže také → řetězová reakce (blackouty, DoS, finanční krize, kaskády na Twitteru).

---

## 5. Kompaktní tahák všech důležitých vzorců

| Téma | Vzorec |
|---|---|
| **Hustota & prům. stupeň** | $H = \frac{2m}{n(n-1)} \in [0,1]$, $\quad \langle d \rangle = \frac{2m}{n}$ |
| **Degree / Closeness / Harmonic** | $d_i = \sum_j A_{ij}$, $\quad l_i = \frac{1}{n}\sum_j d_{ij}$, $\quad C_i = \frac{n}{\sum_j d_{ij}}$, $\quad C_i' = \frac{1}{n-1}\sum_{j\neq i}\frac{1}{d_{ij}}$ |
| **Betweenness (uzel & hrana)** | $x_i = \sum_{st}\frac{n_{st}^i}{g_{st}}$ *(norm. $\frac{1}{n^2}\dots$)*, $\quad C_B(e) = \sum_{s\neq t}\frac{\sigma_{st}(e)}{\sigma_{st}}$ |
| **Shlukování & Tranzitivita** | $C_i = \frac{2m_i}{n_i(n_i-1)}$, $\quad C^{(2)} = \frac{1}{n}\sum_i C_i$, $\quad C^{(1)} = \frac{3\cdot\#\text{trojúhelníků}}{\#\text{spojených trojic}}$ |
| **Reciprocita & Kosinová pod.** | $r = \frac{1}{m}\sum_{ij}A_{ij}A_{ji}$, $\quad r_i = \frac{1}{d_i}\sum_j A_{ij}A_{ji}$, $\quad \sigma_{ij} = \frac{\sum_k A_{ik}A_{kj}}{\sqrt{d_i d_j}}$ |
| **Modularita $Q$** | $Q = \frac{1}{2m}\sum_{ij}\left(A_{ij} - \frac{k_i k_j}{2m}\right)\delta(c_i,c_j) \in [-0.5, 1)$ |
| **Asortativita (kat. / spoj. / st.)** | $r_{\text{kat}} = \frac{Q}{Q_{\max}}$, $\quad r = \frac{\sum_{ij}\left(A_{ij}-\frac{k_i k_j}{2m}\right)x_i x_j}{\sum_{ij}\left(k_i\delta_{ij}-\frac{k_i k_j}{2m}\right)x_i x_j}$ *(pro stupně $x_i=k_i$)* |
| **Řezy (Ratio / Norm / Quotient)** | $\frac{\text{cut}}{\|V_1\|}+\frac{\text{cut}}{\|V_2\|}$, $\quad \frac{\text{cut}}{\text{Vol}(V_1)}+\frac{\text{cut}}{\text{Vol}(V_2)}$, $\quad \frac{\text{cut}}{\min(\text{Vol}(V_1),\text{Vol}(V_2))}$ |
| **Kernighan–Lin & Zaiane $R$** | $g_{ab} = D_a + D_b - 2c_{ab}$, $\quad R = \frac{B_{in\_edge}}{B_{out\_edge}+B_{in\_edge}} \in (0,1)$ |
| **Konstrukce & Distribuce** | $K(x,y) = \exp\left(-\frac{\|x-y\|^2}{2\sigma^2}\right)$, $\quad D(P,Q) = \max_{x\in S}\lvert P(x)-Q(x)\rvert$ |
| **Modely ($G_{n,p}$, BA) & Kaskáda** | $p(d)=\frac{c^d}{d!}e^{-c}$, $\quad p(d)\approx d^{-\alpha}$, $\quad P_{\text{BA}}(i)=\frac{d_i}{2mt}$, $\quad C_j=(1+\alpha)L_j$ |
| **Sampling (RWMH & FFS)** | $p \le \frac{d(v)}{d(u)}$ *(RWMH)*, $\quad x = \frac{p}{1-p}$ *(FFS)* |

---

## 6. Zkouškový dril — Active Recall (10 otázek)

1. **Srovnej matici sousednosti a seznam sousedů (paměť, časové složitosti operací, výhody a nevýhody).**
   <details><summary>Odpověď</summary>
   Matice: paměť $\Theta(n^2)$, test hrany / přidání / smazání hrany $O(1)$, přidání/smazání vrcholu a průchod všech hran $O(n^2)$, seznam sousedů a stupeň $O(n)$ — dobrá pro husté grafy a maticové operace. Seznam: paměť $\Theta(n+m)$, přidání vrcholu/hrany $O(1)$ amort., test hrany a smazání hrany $O(\deg(u))$ (setříděný $O(\lg n)$), seznam sousedů $O(1+\deg(v))$, průchod hran $O(n+m)$ — standard pro velké řídké reálné sítě.
   </details>

2. **Vyjmenuj hlavní lokální a globální vlastnosti sítí, uveď vzorec a proč je zkoumáme.**
   <details><summary>Odpověď</summary>
   Lokální: stupeň $d_i=\sum_j A_{ij}$ (vliv), excentricita $e(v_i)=\max_j d(v_i,v_j)$ (outliery), closeness $C_i=n/\sum_j d_{ij}$ a harmonic $C'_i$ (rychlost dosahu), betweenness $x_i=\sum_{st} n_{st}^i/g_{st}$ (mosty), lokální CC $C_i=\frac{2m_i}{n_i(n_i-1)}$ (trojúhelníky), reciprocita $r_i$ (co-links), kosinová podobnost $\sigma_{ij}$. Globální: hustota $H=\frac{2m}{n(n-1)}$ (výběr alg.), distribuce stupňů (Poisson vs. power-law huby), souvislost/giant component, průměr $d(G)=\max e(v_i)$ a prům. vzdálenost $\mu_L$ (malý svět), $C^{(1)}$ vs. $C^{(2)}$ (tranzitivita vs. průměr), modularita $Q$ (komunity), asortativita $r$ (homofilie).
   </details>

3. **Vysvětli modularitu jednoduše, napiš vzorec a uveď její dvě hlavní úskalí.**
   <details><summary>Odpověď</summary>
   Slovně: rozdíl mezi skutečným podílem hran uvnitř komunit a očekávaným podílem v náhodné síti se stejnými stupni uzlů. Vzorec: $Q = \frac{1}{2m}\sum_{ij}\left(A_{ij}-\frac{k_i k_j}{2m}\right)\delta(c_i,c_j) \in [-0.5, 1)$. Úskalí: (1) *resolution limit* (slévá malé komunity pod práh nebo dělí velké), (2) nelze srovnávat $Q$ napříč sítěmi velmi odlišných velikostí.
   </details>

4. **Porovnej Girvan–Newman, Louvain, CPM a Kernighan–Lin (kroky, co optimalizují, složitost).**
   <details><summary>Odpověď</summary>
   Girvan–Newman: divizivní, odebírá hrany s max *edge betweenness* a přepočítává, řeže dle max $Q$; $O(n^3)$ na krok / $O(m^2 n)$ celkem. Louvain: hladová 2-fázová optimalizace $Q$ (lokální přesuny + agregace do superuzlů); $O(n\log n)$. CPM: hledá překrývající se $k$-clique komunity přes Bron–Kerbosch $O(3^{n/3})$ + *overlap matrix*. Kernighan–Lin: iterativní bi-partition pevných velikostí minimalizací řezu přes swap gain $g_{ab}=D_a+D_b-2c_{ab}$.
   </details>

5. **Jaký je rozdíl mezi globálním $C^{(1)}$ a $C^{(2)}$ a proč dávají u téže sítě různé číslo?**
   <details><summary>Odpověď</summary>
   $C^{(2)} = \frac{1}{n}\sum_i C_i$ průměruje lokální koeficienty — každý uzel má stejnou váhu, takže výsledek táhnou četné uzly s nízkým stupněm. $C^{(1)} = \frac{3\cdot\#\text{trojúhelníků}}{\#\text{spojených trojic}}$ dává větší váhu uzlům s vysokým stupněm (hubům, které tvoří mnoho otevřených trojic).
   </details>

6. **Jaké dva problémy má Closeness centrality a jak je řeší Harmonic Closeness?**
   <details><summary>Odpověď</summary>
   (1) V malém světě je $l_i \sim \log n$, rozptyl hodnot je malý a pořadí nestabilní. (2) V nesouvislé síti je $d_{ij}=\infty \Rightarrow C_i=0$ (a omezení na komponenty nadhodnocuje malé komponenty). Harmonic closeness $C_i' = \frac{1}{n-1}\sum_{j\neq i}\frac{1}{d_{ij}}$ dává pro $d_{ij}=\infty$ nulu a řeší nesouvislost.
   </details>

7. **Srovnej modely $G_{n,p}$, Watts–Strogatz a Barabási–Albert + popiš fázový přechod v $G_{n,p}$.**
   <details><summary>Odpověď</summary>
   $G_{n,p}$: náhodné hrany s pstí $p$ → Poisson stupně (bez hubů), malé $L$, nízké $C=p$. WS: přepojení kruhové mřížky s pstí $p$ → vysoké $C$ a malé $L$, ale stále bez hubů (Poisson-like). BA: růst + preferenční připojování ($p_i = d_i/2mt$) → mocninné rozdělení ($\alpha=3$, huby), malé $L$, nízké $C$. Fázový přechod v $G_{n,p}$: při $\langle d \rangle < 1$ malé stromy $O(\log n)$, v $\langle d \rangle = 1$ vznik obří komponenty $O(n^{2/3})$ (špička $D$), pro $\langle d \rangle > 1$ obří komponenta $\Theta(n)$, pro $\langle d \rangle > \log n$ graf souvislý.
   </details>

8. **Jak se liší $k$-NN, $\varepsilon$-radius a kombinovaná metoda při konstrukci sítě z dat?**
   <details><summary>Odpověď</summary>
   $k$-NN je obecně **orientovaná** a v řídkých oblastech spojuje nepodobné vzdálené body. $\varepsilon$-radius je **neorientovaná** ($W_{ij}=W_{ji}$), ale při špatném $\varepsilon$ tvoří izolované uzly nebo příliš husté shluky. Kombinovaná metoda použije $\varepsilon$-radius, pokud je v něm $> k$ sousedů (hustá oblast), jinak přepne na $k$-NN (řídká oblast).
   </details>

9. **Proč Random Walk Sampling (RWS) zkresluje stupně uzlů a jak přesně to opravuje RWMH?**
   <details><summary>Odpověď</summary>
   V RWS je pravděpodobnost návštěvy uzlu úměrná jeho stupni $p_d = d(u)/2m$ (preferuje huby). RWMH (Metropolis–Hastings) navrhne náhodného souseda $u$ uzlu $v$, vygeneruje $p \sim U(0,1)$ a přejde do $u$ jen když $p \le d(v)/d(u)$ (jinak zůstane ve $v$). Tím část přechodů na huby zamítá a zajišťuje uniformní rozdělení návštěv bez znalosti celého grafu.
   </details>

10. **Proč je bezškálová síť odolná proti náhodným selháním, ale křehká při cíleném útoku? Co přidává kaskádové selhání?**
    <details><summary>Odpověď</summary>
    Drtivá většina uzlů má malý stupeň, takže náhodné selhání zasáhne hlavně okrajové uzly a huby udrží síť pohromadě ($f_c \to 1$). Cílený útok vyřadí přímo huby s nejvyšším stupněm a síť se rychle rozpadne (nízké $f_c$). Kaskádové selhání zohledňuje tok $L_j$ a kapacitu $C_j = (1+\alpha)L_j$: po vyřazení uzlu se zátěž přerozdělí, přetíží další uzly ($L > C_j$) a spustí řetězový kolaps.
    </details>
