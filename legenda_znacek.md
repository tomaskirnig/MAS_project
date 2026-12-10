# MAS I — Kompletní legenda značek a symbolů

> Přehled všech velkých, malých a řeckých písmen používaných v [priprava_na_zk.md](file:///C:/Users/tomki/Desktop/Ing_wannabe/MAS_1/MAS_project/priprava_na_zk.md) a [alt_form.md](file:///C:/Users/tomki/Desktop/Ing_wannabe/MAS_1/MAS_project/alt_form.md).

---

## 1. Velká písmena (A–Z)

| Značka | Význam v kurzu MAS I | Kde se používá |
|---|---|---|
| **$A, A_{ij}$** | Matice sousednosti ($n \times n$) a její prvek ($1$ = hrana $i \to j$, $0$ = bez hrany) | `pr1`–`pr4`, `pr10` |
| **$A, B$** | Dvě disjunktní skupiny vrcholů při bipartici v algoritmu Kernighan–Lin | `pr4` |
| **$B, B_{ij}$** | Matice incidence ($n \times m$: $\{0,1\}$ / $\{1,-1,0\}$); hranice komunity (*boundary*) a počty hraničních hran $B_{\text{in\_edge}}, B_{\text{out\_edge}}$ (Zaiane); Bellovo číslo $B_n$ | `pr1`, `pr4`, `pr5` |
| **$C$** | Lokální shlukovací koeficient $C_i$ / $C(v_i)$; globální tranzitivita $C^{(1)}$ a průměrný lokální koeficient $C^{(2)}$; Closeness $C_i$ a Harmonic $C_i'$; Edge Betweenness $C_B(e)$; jádro komunity (*core*, Zaiane); kapacita uzlu $C_j = (1+\alpha)L_j$; konstanta $C$ v $p(d) \approx Cd^{-\alpha}$; shlukování $C_{\text{WS}}(p), C_{\text{WN}}(p)$ | `pr2`–`pr5`, `pr7`, `pr8`, `pr11` |
| **$D$** | Průměr sítě (*diameter*, i $d(G)$); rozdíl vnějších a vnitřních nákladů uzlu $D_a, D_b$ (Kernighan–Lin); objevená komunita (*discovered*, Zaiane); Kolmogorov–Smirnovova statistika $D(P, Q)$ | `pr2`, `pr4`, `pr5`, `pr7`, `pr9`, `pr10` |
| **$E, E_S, E(U, V-U)$** | Množina hran grafu ($\lvert E\rvert = m$); indukované hrany vzorku $E_S$; hrany řezu mezi $U$ a $V - U$ | `pr1`, `pr4`, `pr9` |
| **$F_X(x), \bar{F}_X(x), F(x)$** | Kumulativní distribuční funkce CDF $P(X \le x)$ a doplňková CCDF $P(X > x)$ / $P(X \ge x)$ | `pr8` |
| **$G, G_0, G_{n,p}, G_{n,m}, G_{n'}$** | Graf; počáteční graf v BA modelu ($G_0$); náhodný graf Gilbert ($G_{n,p}$) a Erdős–Rényi ($G_{n,m}$); vzorek grafu ($G_{n'}$) | `pr1`, `pr6`–`pr9` |
| **$H$** | Hustota sítě $H = \frac{2m}{n(n-1)} \in [0, 1]$ | `pr2` |
| **$K(x, y)$** | Gaussovo RBF jádro podobnosti dvou objektů $x, y$ | `pr5`, `pr6` |
| **$KV, PV$** | Koncový a počáteční vrchol orientované hrany (v matici sousednosti/incidence) | `pr1` |
| **$L, L_j, L_{\text{sw}}, L_{\text{rand}}$** | Průměrná nejkratší vzdálenost v síti (též $\mu_L$); zatížení (*load*) uzlu $j$ v modelu kaskádového selhání | `pr2`, `pr7`, `pr11` |
| **$N, N_k, \mathcal{N}(v_i)$** | Celkový počet uzlů po $t$ krocích v BA modelu ($N = t + n_0$); počet uzlů se stupněm $k$; okolí vrcholu $v_i$ při konstrukci sítě | `pr2`, `pr6`, `pr8` |
| **$O(\cdot)$** | Horní asymptotická mez časové nebo paměťové složitosti | `pr1`–`pr9` |
| **$P, P(\cdot), P_\infty$** | Pravděpodobnost; první ze dvou porovnávaných CDF v KS testu; podíl / pravděpodobnost příslušnosti k obří komponentě $P_\infty$ | `pr7`–`pr11` |
| **$Q, Q_{\max}$** | Modularita komunitního rozdělení $Q \in [-0{,}5; 1)$ a její maximum v kategoriální asortativitě; druhá CDF v KS testu $D(P, Q)$ | `pr4`, `pr5`, `pr9`, `pr10` |
| **$R$** | Ostrost hranice (*sharpness*) komunity v algoritmu Zaiane $R \in (0, 1)$ | `pr5` |
| **$S$** | Plášť komunity (*shell*, Zaiane); spotřebič (*sink*, Max-Flow); Stirlingovo číslo 2. druhu $S(n, k)$; nosič hodnot v KS testu | `pr4`, `pr5`, `pr9` |
| **$U, U(0, 1)$** | Podmnožina vrcholů při definici min-cutu; rovnoměrné rozdělení na $(0, 1)$ v RWMH | `pr4`, `pr10` |
| **$V, V_1, V_2, V_S$** | Množina vrcholů grafu ($\lvert V\rvert = n$); dvě části rozdělení v řezech; vybrané uzly vzorku | `pr1`, `pr4`, `pr9` |
| **$\operatorname{Vol}(V_1)$** | Objem množiny vrcholů $\sum_{i \in V_1} k_i$ v Normalized a Quotient cutu | `pr4` |
| **$W_{ij}$** | Prvek vážené matice podobností při konstrukci sítě ($\varepsilon$-radius) | `pr6` |
| **$X$** | Náhodná proměnná v definicích PMF, CDF a CCDF | `pr8` |
| **$Z$** | Zdroj (*source*) v Max-Flow min-cut | `pr4` |

---

## 2. Malá písmena (a–z)

| Značka | Význam v kurzu MAS I | Kde se používá |
|---|---|---|
| **$a, b$** | Vyměňovaná dvojice uzlů ($a \in A, b \in B$) v Kernighan–Lin; konstanta $b$ v $f(x) = bx^\alpha$; stupeň v $b$-matching | `pr4`, `pr6`, `pr8` |
| **$c, c_i, c_{ij}, c(v_i)$** | Střední stupeň $c = \langle d \rangle$ v Poissonově rozdělení; ID komunity nebo kategorie uzlu $i$; cena/váha hrany mezi $i$ a $j$; pravděpodobnost restartu/skoku $c \approx 0{,}15$ v RWR/RWJ; *eccentricity centrality* $c(v_i) = 1/e(v_i)$ | `pr2`, `pr4`, `pr7`, `pr9`, `pr10` |
| **$d, d_i, d(u), \deg(u), d_{ij}, d(G)$** | Stupeň vrcholu ($d_i, d(u), \deg(u)$); nejkratší vzdálenost $d_{ij}$ / $d(v_i, v_j)$; průměr grafu $d(G) = \max_i e(v_i)$ | `pr1`–`pr3`, `pr7`–`pr10` |
| **$e, e_{ij}, e(v_i)$** | Hrana grafu; váha/existence hrany v řezu; excentricita vrcholu $e(v_i) = \max_j d(v_i, v_j)$; Eulerovo číslo $e$ | `pr2`, `pr4`, `pr5`, `pr7` |
| **$f, f_c, f(k), f(x)$** | Podíl odebraných uzlů/hran a kritický práh rozpadu $f_c$; empirická distribuce stupňů $f(k) = N_k/n$; škálovací funkce $f(\cdot)$ | `pr2`, `pr6`–`pr8`, `pr11` |
| **$g, g_{st}, g_{ab}$** | Velikost $g$-klik v NNN; počet všech nejkratších cest $s \to t$ ($g_{st}$); zisk výměny dvojice $(a,b)$ v Kernighan–Lin ($g_{ab}$) | `pr2`, `pr4`, `pr6` |
| **$h_j$** | $j$-tá hrana grafu (sloupec matice incidence $B$) | `pr1` |
| **$i, j$** | Indexy vrcholů (příp. řádku a sloupce v maticích) | `pr1`–`pr11` |
| **$k, k_i$** | Stupeň vrcholu $i$ (v modularitě, asortativitě, řezech); velikost kliky ($k$-klika), graphletu, počet sousedů v $k$-NN / Snowballu; počet komunit v $S(n, k)$ | `pr4`, `pr6`, `pr9`, `pr10` |
| **$l_i$** | Průměrná nejkratší vzdálenost uzlu $i$ ke všem ostatním ($C_i = 1/l_i$) | `pr2` |
| **$m, m_i, m_{\max}$** | Celkový počet hran grafu $\lvert E\rvert$; počet hran mezi sousedy uzlu $i$ v lokálním CC; počet hran nového uzlu v BA ($m \le n_0$); max možný počet hran $m_{\max}$ | `pr1`–`pr4`, `pr8` |
| **$n, n_i, n_{ij}, n_{st}^i, n_0, n'$** | Celkový počet vrcholů $\lvert V\rvert$; počet sousedů uzlu $i$; společní sousedé $i,j$; nejkratší cesty $s \to t$ přes $i$; počáteční uzly BA ($n_0$); velikost vzorku ($n'$) | `pr1`–`pr4`, `pr8`, `pr9` |
| **$p, p_i, p(d), p_d, p_1, p_2$** | Pravděpodobnost hrany v $G_{n,p}$ či přepojení/zkratky v WS/WN; pst připojení v BA ($p_i$); rozdělení stupňů $p(d)$; pst návštěvy v RWS ($p_d$); pst hoření v FFS; náhodné číslo $p \sim U(0,1)$ v RWMH | `pr7`–`pr10` |
| **$r, r_i, r_{\text{kat}}$** | Globální a lokální reciprocita ($r, r_i$); koeficient asortativity stupňů či atributů ($r, r_{\text{kat}}$) | `pr3`, `pr10` |
| **$s, t$** | Počáteční (*source*) a koncový (*target*) uzel nejkratší cesty v Betweenness; časový krok $t$ růstu v BA modelu | `pr2`, `pr4`, `pr8` |
| **$u, v, v_i, v_0$** | Obecné vrcholy grafu; $i$-tý vrchol $v_i$; startovní (*seed*) vrchol $v_0$ v RWR | `pr1`–`pr10` |
| **$x, x_i, x_{\min}, y$** | Betweenness centralita uzlu $i$ ($x_i$); spojitý atribut uzlu $i$; body $x, y$ v RBF jádru; průměr zapálených sousedů $x = p/(1-p)$ v FFS; dolní mez mocninného chvostu $x_{\min}$ | `pr2`, `pr5`, `pr6`, `pr8`–`pr10` |

---

## 3. Řecká písmena a speciální zápisy

| Symbol | Název | Význam v kurzu MAS I | Kde se používá |
|---|---|---|---|
| **$\alpha$** | alfa | Exponent mocninného rozdělení $p(d) \approx C d^{-\alpha}$ (u BA $\alpha = 3$); parametr tolerance kapacity $C_j = (1 + \alpha)L_j$ | `pr8`, `pr11` |
| **$\beta$** | beta | Kritický exponent rozpadu obří komponenty $P_\infty \sim \lvert f - f_c\rvert^\beta$ při perkolaci | `pr11` |
| **$\delta(c_i, c_j), \delta_{ij}$** | malé delta | Kroneckerovo delta ($1$, pokud $c_i = c_j$ resp. $i = j$; jinak $0$) | `pr4`, `pr10` |
| **$\Delta, \#\Delta$** | velké delta | Přírůstek/změna (např. $\Delta Q$ v Louvainu); počet trojúhelníků ($\#\Delta$) | `pr2`, `pr5` |
| **$\varepsilon$** | epsilon | Prahová vzdálenost v metodě konstrukce sítě $\varepsilon$-radius ($d(v_i, v_j) < \varepsilon$) | `pr6` |
| **$\Theta(\cdot)$** | velké théta | Těsná asymptotická mez (dolní i horní současně, např. paměť $\Theta(n+m)$) | `pr1`, `pr7` |
| **$\mu, \mu_L$** | mí | Vážený průměr spojitého atributu $\mu$ (asortativita); průměrná nejkratší vzdálenost v síti $\mu_L$ | `pr2`, `pr10` |
| **$\sigma, \sigma_{ij}, \sigma_{st}$** | sigma | Šířka Gaussova RBF jádra ($\sigma$); kosinová podobnost uzlů ($\sigma_{ij}$); počet nejkratších cest $s \to t$ v *edge betweenness* ($\sigma_{st}$) | `pr3`–`pr6` |
| **$\langle d \rangle$** | ostré závorky | Průměrný stupeň sítě $\langle d \rangle = \frac{2m}{n}$ | `pr2`, `pr7` |
| **$\lVert x - y \rVert$** | norma | Euklidovská vzdálenost mezi vektorovými objekty $x$ a $y$ | `pr5`, `pr6` |
| **$\sum$** | suma | Součet přes indexy (např. $\sum_j A_{ij}$, $\sum_{ij}$) | `pr2`–`pr10` |

---

## 4. Pozor na kolize písmen (zkontroluj kontext!)

| Značka | Možné významy, které se pletou | Jak je spolehlivě odlišit |
|---|---|---|
| **$C$** | Shlukování ($C^{(1)}, C^{(2)}, C(v_i)$) vs. Closeness ($C_i, C_i'$) vs. Kapacita ($C_j$) vs. Jádro (Zaiane) | Kaskády mají $C_j = (1+\alpha)L_j$; shlukování má $C^{(1)}, C^{(2)}$; Closeness má v čitateli $n$ nebo $1/d_{ij}$ |
| **$c$** | Střední stupeň v Poissonu ($c = \langle d \rangle$) vs. ID komunity ($c_i$) vs. cena hrany ($c_{ij}$) vs. restart RWR ($c = 0{,}15$) | Podívej se, jestli je v exponentu $e^{-c}$, uvnitř $\delta(c_i, c_j)$, nebo u náhodné procházky |
| **$D$** | Průměr grafu vs. zisk/náklad v Kernighan–Lin ($D_a$) vs. komunita v Zaiane vs. KS statistika $D(P, Q)$ | KS test má v závorce dvě distribuce $D(P, Q)$; diameter je jedno číslo $D$ nebo $d(G)$ |
| **$d$** | Stupeň vrcholu ($d_i, \langle d \rangle$) vs. vzdálenost ($d_{ij}, d(v_i, v_j)$) vs. průměr grafu $d(G)$ | Jeden index $d_i$ = stupeň; dva indexy $d_{ij}$ = vzdálenost; argument graf $d(G)$ = průměr |
| **$L$** | Průměrná vzdálenost v síti ($L$, $L_{\text{sw}}$) vs. zatížení uzlu v kaskádách ($L_j$) | Bez indexu nebo s textovým indexem = vzdálenost; s indexem uzlu $j$ u $C_j$ = zátěž |
| **$r$** | Reciprocita ($r = \frac{1}{m}\sum A_{ij}A_{ji}$) vs. asortativita ($r \in [-1, 1]$) | Orientované vazby $A_{ij}A_{ji}$ = reciprocita; výraz s $(A_{ij} - \frac{k_i k_j}{2m})$ = asortativita |
| **$\alpha$** | Mocninný exponent ($d^{-\alpha}$) vs. tolerance kaskád ($C_j = (1+\alpha)L_j$) | V BA / scale-free je $\alpha \approx 2\text{–}3$; v kaskádách je $\alpha \ge 0$ u kapacity |
| **$\sigma$** | Kosinová podobnost ($\sigma_{ij}$) vs. počet nejkratších cest ($\sigma_{st}$) vs. šířka RBF jádra ($\sigma$) | Dolní indexy $i, j$ u podobnosti vs. $s, t$ v *edge betweenness* vs. $2\sigma^2$ ve jmenovateli $\exp(\dots)$ |
