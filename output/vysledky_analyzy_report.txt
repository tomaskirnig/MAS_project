# Výsledky strukturální a komunitní analýzy sítě Facebook Large Page-Page Network
**Předmět:** MAS1 (Metody analýzy sítí)  
**Dataset:** Facebook Large Page-Page Network (`musae_facebook`)  
**Datum generování:** 25.11.2026 20:41:23

---

## 1. Popis datového souboru
- **Zdroj:** Datová sada z práce *Multi-scale Attributed Node Embedding* (Rozemberczki et al., 2019), sesbíraná přes Facebook Graph API v listopadu 2017 (repozitář MUSAE / SNAP).
- **Vrcholy:** Ověřené facebookové stránky ze 4 kategorií (`politician`, `government`, `company`, `tvshow`).
- **Hrany:** Vzájemná označení „To se mi líbí“ (*mutual likes*) – neorientovaný nevážený graf. Ze zdrojových 171 002 hran bylo odstraněno 179 smyček (*self-loops*).
- **Atributy:** Kategorie stránky (`page_type`) a příznaky z popisků stránek.

---

## 2. Globální a strukturální vlastnosti sítě (Krok 2.a)

| Metrika | Hodnota | Interpretace |
| :--- | :--- | :--- |
| **Počet vrcholů (\|V\|)** | **22 470** | Celkový počet analyzovaných stránek |
| **Počet hran (\|E\|)** | **170 823** | Celkový počet vzájemných propojení |
| **Hustota sítě (Density)** | **0,000677** | Typická řídká reálná síť (density << 1) |
| **Průměrný stupeň** | **15,20** | Průměrná stránka má zhruba 15 sousedů |
| **Směrodatná odchylka stupně** | **26,41** | Vysoká variabilita daná přítomností hubů |
| **Medián stupně** | **7,0** | Polovina stránek má 7 a méně propojení (asymetrie) |
| **Minimální stupeň** | **1** | Nejméně propojený uzel |
| **Maximální stupeň (Hub)** | **709** | Největší centrum propojení (*U.S. Army*) |
| **Počet komponent** | **1** | Síť je plně souvislá (100 % uzlů) |
| **Průměrný shlukovací koef. (CC)** | **0,3597** | Silné lokální shlukování (typické pro sociální sítě) |
| **Globální tranzitivita** | **0,2323** | Podíl uzavřených trojúhelníků v síti |
| **Odhad průměrné délky cesty** | **4,93** | Vlastnost malého světa (*Small-World*) |
| **Odhad průměru sítě (Diameter)** | **13** | Největší zjištěná vzdálenost ve vzorku |

### Interpretace distribuce stupňů a shlukovacího efektu
1. **Distribuce stupňů:** Je silně pravostranně zešikmená (*heavy-tail*) s mocninným zákonem $P(k) \sim k^{-2,28}$. Většina stránek má jen několik vazeb, zatímco malá skupina hubů dosahuje stovek hran (bezškálová síť / *scale-free*).
2. **Shlukovací efekt $C(k)$:** Průměrný shlukovací koeficient klesá s rostoucím stupněm $C(k) \sim k^{-0,70}$. To dokazuje **hierarchickou modularitu**: malé uzly tvoří husté lokální shluky, kdežto velké huby propojují různorodé skupiny navzájem.

---

## 3. Analýza centralit a klíčové entity (Krok 2.a.iii)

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
- V Degree Centrality vede **U.S. Army (ID 16895)** se 709 vazbami, ale v Betweenness se do první desítky nedostala — její vazby zůstávají převážně uvnitř armádních a vládních institucí.

---

## 4. Analýza komunitní struktury (Krok 2.b)

Porovnání dvou odlišných komunitních algoritmů:
1. **Algoritmus Louvain:** Víceúrovňová optimalizace modularity $Q$.
2. **Label Propagation (LPA):** Asynchronní šíření lokálních štítků mezi sousedy.

| Metrika | Algoritmus 1: Louvain | Algoritmus 2: Label Propagation (LPA) |
| :--- | :--- | :--- |
| **Hodnota modularity (Q)** | **0,8074** | **0,7340** |
| **Počet nalezených komunit** | **60** | **1 411** |
| **Maximální velikost komunity** | **3 830 uzlů** | **3 080 uzlů** |
| **Minimální velikost komunity** | **6 uzlů** | **2 uzly** |
| **Průměrná velikost komunity** | **374,5 uzlu** | **15,9 uzlu** |
| **Medián velikosti komunity** | **154,0 uzlu** | **4,0 uzlu** |

### Interpretace komunitní struktury
- **Algoritmus Louvain** dosahuje velmi vysoké modularity ($Q = 0,8074$), což potvrzuje silné rozdělení sítě do 60 tematických a institucionálních makrokomunit.
- **Label Propagation (LPA)** dosahuje modularity $Q = 0,7340$ a rozpadá síť na 1 411 převážně malých mikrokomunit na periferii.

### Ověření výzkumných otázek
- **Propojování uvnitř kategorií:** **88,53 %** všech hran (151 233 ze 170 823) spojuje stránky stejného typu (asortativita $r = 0,8206$). Nejsilněji se uvnitř uzavírají vládní instituce (84,3 %) a politici (76,7 %).
- **Vztah komunit a kategorií:** Čistota Louvain komunit vůči `page_type` je **68,84 %**, ale normalizovaná vzájemná informace je nízká ($NMI = 0,2600$) – největší komunita spojuje firmy (65,2 %) s TV pořady (33,2 %) a další mísí vlády s politiky téhož regionu.

---

## 5. Přehled vygenerovaných výstupů
Všechny soubory jsou uloženy v adresáři `output/`:
1. `1_distribuce_stupnu.png` – Histogram stupňů + log-log distribuce (mocninný zákon).
2. `3_shlukovaci_efekt.png` – Závislost shlukovacího koeficientu $C(k)$ na stupni $k$.
3. `4_distribuce_centralit.png` – Rozdělení četností jednotlivých měr centralit.
4. `5_vizualizace_center_hubu.png` – Podgraf jádra nejvýznamnějších hubů podle kategorií stránek.
5. `6_distribuce_komunit.png` – Porovnání distribuce velikostí komunit (Louvain vs. LPA).
6. `7_vizualizace_komunit.png` – Vizualizace jádra sítě obarvená podle komunit algoritmu Louvain.
7. `8_vizualizace_cele_site.png` – Makroskopická mapa celé sítě (všech 22 470 uzlů).
8. `facebook_network_full.gexf` – Export sítě pro Gephi se všemi vypočtenými atributy.
