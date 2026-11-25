# Tahák k projektu MAS1: Analýza sítě Facebooku

> **Cíl:** Vysvětlit každou metriku, vzorec a graf stručně a srozumitelně, aby se dal projekt snadno obhájit u prezentace nebo zkoušky.

---

## 0. O čem je dataset?

* **Zdroj:** Síť ověřených facebookových stránek z listopadu 2017 (`musae_facebook`, Rozemberczki et al., 2019).
* **Vrchol (uzel):** Jedna oficiální stránka (např. *Barack Obama*, *Facebook*, *The White House*, *European Parliament*). Celkem **22 470 stránek**.
* **Hrana (spojení):** Vzájemné označení „To se mi líbí“ (*mutual like*) mezi dvěma stránkami. Po odstranění 179 smyček ze zdrojových 171 002 hran zbývá **170 823 hran**.
* **Orientace:** Neorientovaný, nevážený graf (hrany nemají šipky ani váhy).
* **Kategorie stránek:**
  1. `politician` – politici
  2. `government` – státní a mezinárodní instituce, armáda, ambasády
  3. `company` – firmy a značky
  4. `tvshow` – televizní pořady a média

---

## 1. Globální vlastnosti sítě

### A. Počet vrcholů ($|V|$) a hran ($|E|$)
* **Naměřeno:** $|V| = 22\,470$, $|E| = 170\,823$.
* **Význam:** Udává velikost sítě – kolik máme stránek a kolik vzájemných propojení mezi nimi vede.

### B. Hustota sítě ($\rho$)
* **Vzorec:** $\rho = \frac{2 \cdot |E|}{|V| \cdot (|V| - 1)}$
* **Naměřeno:** $0{,}000677$ (cca $0{,}068\ \%$).
* **Význam:** Kolik procent ze všech teoreticky možných propojení reálně existuje. Kdyby každá stránka lajkovala každou, byla by hustota $1{,}0$ (100 %). Hodnota $0{,}068\ \%$ znamená typickou **řídkou síť** (*sparse network*).

### C. Stupeň vrcholu ($k$)
* **Co to je:** Počet přímých sousedů dané stránky.
* **Naměřeno:**
  * **Průměrný stupeň $\langle k \rangle$:** $15{,}20$
  * **Medián stupně:** $7{,}0$
  * **Minimální stupeň:** $1$
  * **Maximální stupeň (hub):** $709$ (*U.S. Army*)
* **Proč je průměr (15,2) více než dvojnásobný oproti mediánu (7,0)?**
  Polovina stránek má 7 a méně sousedů. Průměr táhne nahoru malá skupina velmi propojených uzlů (**hubů**), které mají stovky vazeb.

### D. Distribuce stupňů a bezškálovost (*Scale-Free*, *Power-Law*)
* **Graf:** `1_distribuce_stupnu.png`
* **Význam:**
  * Běžné veličiny (např. tělesná výška) mají Gaussovo rozdělení kolem průměru.
  * Komplexní sítě mají **silně pravostranně zešikmené** rozdělení (*heavy-tail*): většina uzlů má jen pár vazeb, ale existují huby se stovkami propojení.
  * V **log-log** měřítku se vyšší stupně ($k \in [5; 200]$) blíží přímce se směrnicí $\gamma \approx 2{,}28$ ($P(k) \sim k^{-2{,}28}$). Síť je tedy **bezškálová** (*scale-free*).

---

## 2. Souvislost a vzdálenosti v síti

### A. Souvislé komponenty
* **Naměřeno:** $1$ komponenta ($100\ \%$ uzlů).
* **Význam:** Síť se nerozpadá na izolované ostrovy. Z libovolné stránky vede cesta ke každé jiné stránce v síti.

### B. Průměrná délka cesty
* **Naměřeno:** odhad $4{,}93$ kroku (vzorek 150 uzlů).
* **Význam:** Fenomén **malého světa** (*small-world*) – dvě náhodné stránky dělí v průměru necelých 5 kliknutí.

### C. Průměr sítě (*Diameter*)
* **Naměřeno:** odhad $13$ kroků (největší zjištěná nejkratší vzdálenost ve vzorku).
* **Význam:** Dva nejvzdálenější uzly na opačných koncích sítě dělí nejvýše 13 kroků.

---

## 3. Shlukování (*Clustering*)

### A. Průměrný shlukovací koeficient ($\langle CC \rangle$)
* **Vzorec pro uzel $i$:** $C_i = \frac{2 \cdot e_i}{k_i \cdot (k_i - 1)}$, kde $e_i$ je počet hran mezi sousedy uzlu $i$.
* **Naměřeno:** $\langle CC \rangle = 0{,}3597$ (cca $36{,}0\ \%$).
* **Význam:** Měří, jak moc se sousedé dané stránky znají mezi sebou. V náhodné síti stejné hustoty by $CC_{\text{rand}} \approx 0{,}00068$. Naměřená hodnota je **více než 530× vyšší než v náhodné síti**.

### B. Globální tranzitivita
* **Naměřeno:** $0{,}2323$ ($23{,}2\ \%$).
* **Význam:** Podíl uzavřených trojúhelníků vůči všem otevřeným trojicím v síti.

### C. Shlukovací efekt $C(k)$ vůči stupni $k$ (hierarchická modularita)
* **Graf:** `3_shlukovaci_efekt.png`
* **Význam:**
  * **Malé uzly ($k < 20$):** Mají vysoké shlukování ($C \approx 0{,}40\text{–}0{,}50$). Žijí v uzavřených lokálních skupinách, kde se většina stránek vzájemně sleduje.
  * **Velké huby ($k > 150$):** Mají nízké shlukování ($C < 0{,}10$). Huby (např. *Facebook* nebo *Barack Obama*) spojují úplně odlišné skupiny, jejichž členové se navzájem nesledují.
  * Mocninný pokles $C(k) \sim k^{-0{,}70}$ potvrzuje **hierarchickou modularitu sítě**.

---

## 4. Centrality (kdo má v síti největší vliv?)

| Typ centrality | Stručné vysvětlení | Význam v praxi | Vítěz v datech |
| :--- | :--- | :--- | :--- |
| **Degree Centrality** | Počet přímých sousedů uzlu. | Nejvíce přímých kontaktů a největší lokální dosah. | **U.S. Army** (709)<br>**The White House** (678) |
| **Betweenness Centrality** | Podíl nejkratších cest procházejících přes uzel. | Klíčový informační most mezi různými komunitami. | **Facebook** (0,1118)<br>**Barack Obama** (0,0872) |
| **Closeness Centrality** | Převrácená průměrná vzdálenost k ostatním uzlům. | Nejrychlejší šíření informace do celé sítě. | **The White House** (0,323)<br>**The Obama White House** (0,323)<br>**Facebook** (0,323) |
| **PageRank / Eigenvector** | Váha uzlu podle toho, jak významní jsou jeho sousedé. | Globální autorita – vazba na důležitý uzel má vyšší váhu. | **Facebook** (0,00133)<br>**Sir Peter Bottomley MP** (0,00121) |

---

## 5. Komunitní detekce

* **Komunita:** Skupina uzlů s hustým propojením uvnitř a řídkým propojením ven.
* **Modularita ($Q$):** Kvalita rozdělení do komunit (rozsah $-0{,}5$ až $+1{,}0$; hodnoty nad $0{,}3$ značí zřetelné komunity, hodnoty **nad $0{,}7$ jsou mimořádně vysoké**).

| Vlastnost | 1. Algoritmus Louvain | 2. Label Propagation (LPA) |
| :--- | :--- | :--- |
| **Princip** | Víceúrovňová globální optimalizace modularity $Q$. | Lokální šíření štítků – uzel přebírá nejčastější štítek sousedů. |
| **Modularita $Q$** | **$0{,}8074$** (velmi čisté oddělení) | **$0{,}7340$** |
| **Počet komunit** | **60** makrokomunit | **1 411** převážně malých mikrokomunit |
| **Největší komunita** | 3 830 uzlů | 3 080 uzlů |
| **Průměrná velikost** | 374,5 uzlu | 15,9 uzlu |
| **Zhodnocení** | Vystihuje hlavní tematické bloky (vláda USA, evropské instituce, média). | Na řídké periferii se rozpadá na stovky drobných skupin a dvojic. |

---

## 6. Přehled vizualizací v `output/`

1. **`1_distribuce_stupnu.png`** – Vlevo histogram s logaritmickou osou $x$; vpravo log-log graf dokládající mocninný zákon.
2. **`3_shlukovaci_efekt.png`** – Pokles shlukovacího koeficientu $C(k)$ s rostoucím stupněm $k$ (hierarchická modularita).
3. **`4_distribuce_centralit.png`** – Rozdělení četností centralit (silně asymetrické kromě Closeness).
4. **`5_vizualizace_center_hubu.png`** – Jádro nejvýznamnějších hubů obarvené podle kategorií stránek.
5. **`6_distribuce_komunit.png`** – Srovnání velikostí komunit u Louvainu (60 celků) a LPA (1 411 fragmentů).
6. **`7_vizualizace_komunit.png`** – Jádro sítě obarvené podle komunit algoritmu Louvain.
7. **`8_vizualizace_cele_site.png`** – Makroskopická mapa všech 22 470 uzlů rozdělených podle Louvain komunit.
8. **`facebook_network_full.gexf`** – Export sítě se všemi metrikami pro interaktivní analýzu v programu **Gephi**.

---

## 7. Stručné shrnutí k obhajobě

1. *„Analyzovali jsme neorientovanou síť 22 470 ověřených facebookových stránek propojených 170 823 vzájemnými lajky.“*
2. *„Síť je bezškálový malý svět: hustota je pouze 0,068 %, ale průměrná cesta mezi dvěma stránkami činí jen 4,93 kroku.“*
3. *„Stupně se řídí mocninným zákonem ($P(k) \sim k^{-2{,}28}$): většina stránek má pár vazeb, zatímco huby jako U.S. Army nebo The White House jich mají přes 650.“*
4. *„V Betweenness Centrality vedou Facebook a Barack Obama – tvoří hlavní informační mosty mezi oddělenými částmi sítě.“*
5. *„Průměrné shlukování je přes 530× vyšší než v náhodné síti a pokles $C(k)$ potvrzuje hierarchickou modularitu.“*
6. *„Algoritmus Louvain rozdělil síť do 60 komunit s vysokou modularitou $Q = 0{,}8074$, zatímco LPA síť silně fragmentuje na periferii.“*

---

## 8. Vlastní výzkumné otázky (ověřené v datech)

1. **Propojování uvnitř kategorií:** Lajkují se stránky hlavně v rámci stejné kategorie?
   * **Ano:** **88,53 %** všech hran (151 233 ze 170 823) vede mezi stránkami stejného `page_type` (asortativita $r = 0{,}8206$). Nejvíc uzavřené jsou vládní instituce (84,3 %) a politici (76,7 %).
2. **Vztah komunit a kategorií:** Kopírují Louvain komunity jen 4 kategorie `page_type`?
   * **Jen částečně:** Čistota 60 komunit vůči kategoriím je **68,84 %**, ale $NMI = 0{,}2600$. Největší komunita (3 830 uzlů) spojuje firmy (65,2 %) a TV pořady (33,2 %) a další mísí vládní instituce s politiky stejného regionu.
