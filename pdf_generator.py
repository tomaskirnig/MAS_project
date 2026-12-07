"""
pdf_generator.py - Generátor finálního PDF reportu pro projekt MAS1
Autor: Bc. Tomáš Kirnig (Login: KIR0041)
Předmět: Metody analýzy sítí (MAS1)
"""

import os
import json
from typing import Dict, Any

import pandas as pd
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


def fmt_int(n: int) -> str:
    return f"{int(n):,}".replace(",", "\u00a0")


def fmt_dec(val: float, digits: int = 2) -> str:
    return f"{val:.{digits}f}".replace(".", ",")


def cz_nodes(n: int) -> str:
    n_int = int(n)
    if n_int == 1:
        return f"{fmt_int(n_int)} uzel"
    if 2 <= n_int <= 4:
        return f"{fmt_int(n_int)} uzly"
    return f"{fmt_int(n_int)} uzlů"


class NumberedCanvas(canvas.Canvas):
    """Dvouprůchodové plátno pro číslování stran v zápatí ('Strana X z Y')."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont('Arial', 8.5)
        self.setFillColor(colors.HexColor('#718096'))
        self.drawRightString(595 - 44, 24, f"Strana {self._pageNumber} z {page_count}")
        self.restoreState()


def register_fonts():
    """Registruje systémové TrueType fonty Arial včetně rodiny pro tagy <b> a <i>."""
    fonts_dir = "C:/Windows/Fonts"
    regular = os.path.join(fonts_dir, "arial.ttf")
    bold = os.path.join(fonts_dir, "arialbd.ttf")
    italic = os.path.join(fonts_dir, "ariali.ttf")
    bold_italic = os.path.join(fonts_dir, "arialbi.ttf")

    if os.path.exists(regular):
        pdfmetrics.registerFont(TTFont('Arial', regular))
    if os.path.exists(bold):
        pdfmetrics.registerFont(TTFont('Arial-Bold', bold))
    if os.path.exists(italic):
        pdfmetrics.registerFont(TTFont('Arial-Italic', italic))
    if os.path.exists(bold_italic):
        pdfmetrics.registerFont(TTFont('Arial-BoldItalic', bold_italic))

    pdfmetrics.registerFontFamily(
        'Arial',
        normal='Arial',
        bold='Arial-Bold',
        italic='Arial-Italic',
        boldItalic='Arial-BoldItalic' if os.path.exists(bold_italic) else 'Arial-Bold',
    )


def get_proportional_image(path: str, max_w: float, max_h: float) -> Image:
    """Načte obrázek se zachováním původního poměru stran."""
    if not os.path.exists(path):
        return None
    with PILImage.open(path) as img:
        orig_w, orig_h = img.size
    aspect = orig_w / orig_h
    w = max_w
    h = w / aspect
    if h > max_h:
        h = max_h
        w = h * aspect
    rep_img = Image(path, width=w, height=h)
    rep_img.hAlign = 'CENTER'
    return rep_img


def _make_table(rows, col_widths, center_indices, th_style, td_style, td_center,
                header_hex='#2b6cb0', pad_v=3.5):
    wrapped = []
    for r_i, row in enumerate(rows):
        r_res = []
        for c_i, val in enumerate(row):
            style = th_style if r_i == 0 else (td_center if c_i in center_indices else td_style)
            r_res.append(Paragraph(str(val), style))
        wrapped.append(r_res)

    tbl = Table(wrapped, colWidths=col_widths)
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(header_hex)),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7fafc')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
        ('TOPPADDING', (0, 0), (-1, -1), pad_v),
        ('BOTTOMPADDING', (0, 0), (-1, -1), pad_v),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    return tbl


def build_pdf_report(stats_basic: Dict[str, Any],
                     stats_conn: Dict[str, Any],
                     stats_clust: Dict[str, Any],
                     centralities: Dict[str, Any],
                     communities: Dict[str, Any],
                     output_dir: str,
                     login: str = "KIR0041",
                     author_name: str = "Bc. Tomáš Kirnig",
                     hypotheses: Dict[str, Any] = None) -> str:
    """Sestaví finální 7stránkový PDF report a uloží jej do output_dir i kořenového adresáře."""
    register_fonts()

    filename = f"MAS1 analýza {login}.pdf"
    pdf_path_output = os.path.join(output_dir, filename)
    pdf_path_root = os.path.join(os.getcwd(), filename)

    doc = SimpleDocTemplate(
        pdf_path_output,
        pagesize=A4,
        leftMargin=44,
        rightMargin=44,
        topMargin=38,
        bottomMargin=38
    )

    title_style = ParagraphStyle(
        'DocTitle',
        fontName='Arial-Bold',
        fontSize=17.5,
        leading=21.5,
        textColor=colors.HexColor('#1a365d'),
        spaceAfter=4
    )
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        fontName='Arial',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#2b6cb0'),
        spaceAfter=8
    )
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        fontName='Arial-Bold',
        fontSize=11.8,
        leading=15,
        textColor=colors.HexColor('#1a365d'),
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )
    h2_style = ParagraphStyle(
        'Heading2_Custom',
        fontName='Arial-Bold',
        fontSize=9.4,
        leading=12.5,
        textColor=colors.HexColor('#2d3748'),
        spaceBefore=7,
        spaceAfter=3.5,
        keepWithNext=True
    )
    body_style = ParagraphStyle(
        'Body_Custom',
        fontName='Arial',
        fontSize=9.0,
        leading=13.2,
        textColor=colors.HexColor('#2d3748'),
        spaceAfter=6
    )
    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=body_style,
        leftIndent=14,
        firstLineIndent=-10,
        leading=13.0,
        spaceAfter=4.5
    )
    caption_style = ParagraphStyle(
        'Caption_Custom',
        fontName='Arial-Italic',
        fontSize=8.0,
        leading=11,
        textColor=colors.HexColor('#4a5568'),
        alignment=1,
        spaceBefore=4,
        spaceAfter=8
    )

    th_style = ParagraphStyle('TH', fontName='Arial-Bold', fontSize=8.2, leading=10.5, textColor=colors.white, alignment=0)
    td_style = ParagraphStyle('TD', fontName='Arial', fontSize=8.1, leading=10.5, textColor=colors.HexColor('#2d3748'), alignment=0)
    td_center = ParagraphStyle('TDC', fontName='Arial', fontSize=8.1, leading=10.5, textColor=colors.HexColor('#2d3748'), alignment=1)

    elements = []

    alpha_val = stats_basic.get('power_law_alpha', 3.19)
    xmin_val = int(stats_basic.get('power_law_xmin', 56))
    tail_n_val = int(stats_basic.get('power_law_tail_n', 1105))
    ks_val = stats_basic.get('power_law_ks', 0.0216)
    pois_ks_val = stats_basic.get('poisson_ks', 0.5297)

    # =========================================================================
    # STRANA 1: ÚVOD, METADATA, DATASET, ZÁKLADNÍ VLASTNOSTI
    # =========================================================================
    elements.append(Paragraph("MAS1: Analýza komplexní sítě", title_style))
    elements.append(Paragraph("Strukturální a komunitní analýza sítě Facebook Large Page-Page Network", subtitle_style))
    elements.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor('#1a365d'), spaceAfter=8))

    meta_table_raw = [
        [f"<b>Autor:</b> {author_name}", "<b>Předmět:</b> Metody analýzy sítí (MAS1)"],
        [f"<b>Login:</b> {login}", "<b>Dataset:</b> Facebook Large Page-Page (musae)"]
    ]
    meta_table = Table(
        [[Paragraph(cell, body_style) for cell in row] for row in meta_table_raw],
        colWidths=[240, 267]
    )
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f7fafc')),
        ('BOX', (0, 0), (-1, -1), 0.7, colors.HexColor('#cbd5e0')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#edf2f7')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    elements.append(meta_table)
    elements.append(Spacer(1, 6))

    elements.append(Paragraph("1. Popis datového souboru", h1_style))
    elements.append(Paragraph(
        "Dataset pochází z práce <i>Multi-scale Attributed Node Embedding</i> (Rozemberczki et al., 2019). "
        "Data byla sesbírána přes Facebook Graph API v listopadu 2017 a jsou veřejně dostupná v repozitáři MUSAE / SNAP.",
        body_style
    ))
    elements.append(Paragraph(
        "Vrcholy reprezentují ověřené facebookové stránky ve 4 kategoriích: <b>politici</b> (<i>politician</i>), "
        "<b>vládní instituce</b> (<i>government</i>), <b>firmy a značky</b> (<i>company</i>) a <b>televizní pořady</b> (<i>tvshow</i>). "
        "Neorientované nevážené hrany představují vzájemná označení „To se mi líbí“ (<i>mutual likes</i>). "
        "Ze zdrojových 171\u00a0002 hran bylo odstraněno 179 smyček (<i>self-loops</i>) pro korektní výpočet metrik. "
        "Analýza proběhla v jazyce Python (NetworkX, SciPy, NumPy, Pandas), grafy vznikly v Matplotlibu a PDF v ReportLabu.",
        body_style
    ))

    elements.append(Paragraph("2. Základní strukturální vlastnosti sítě", h1_style))
    basic_raw = [
        ["Metrika sítě", "Značení", "Naměřená hodnota", "Význam a interpretace"],
        ["Počet vrcholů", "|V|", fmt_int(stats_basic['n_nodes']), "Celkový počet analyzovaných facebookových stránek"],
        ["Počet hran", "|E|", fmt_int(stats_basic['n_edges']), "Celkový počet vzájemných propojení"],
        ["Hustota sítě (density)", "<i>H</i>", fmt_dec(stats_basic['density'], 6), f"Velmi řídká síť (existuje jen {fmt_dec(stats_basic['density']*100, 3)} % možných hran)"],
        ["Průměrný stupeň", "&lt;<i>d</i>&gt;", f"{fmt_dec(stats_basic['avg_degree'], 2)} ± {fmt_dec(stats_basic['std_degree'], 2)}", "Průměrná stránka má zhruba 15 přímých vazeb"],
        ["Medián stupně", "<i>d</i><sub>med</sub>", fmt_dec(stats_basic['median_degree'], 1), "Polovina stránek má 7 a méně propojení (silná asymetrie)"],
        ["Minimální stupeň", "<i>d</i><sub>min</sub>", fmt_int(stats_basic['min_degree']), "Nejméně propojený uzel sítě"],
        ["Maximální stupeň (hub)", "<i>d</i><sub>max</sub>", fmt_int(stats_basic['max_degree']), f"Nejpropojenější uzel (<i>U.S. Army</i> se {fmt_int(stats_basic['max_degree'])} propojeními)"],
    ]
    elements.append(_make_table(basic_raw, [115, 48, 105, 239], [1, 2], th_style, td_style, td_center))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        f"<b>Zhodnocení asymetrie:</b> Průměrný stupeň ({fmt_dec(stats_basic['avg_degree'], 1)}) převyšuje medián "
        f"({fmt_dec(stats_basic['median_degree'], 1)}) více než dvojnásobně. "
        "Tento rozdíl způsobují velké centrální uzly (huby), které zvyšují průměr, zatímco většina stránek má jen jednotky vazeb.",
        body_style
    ))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 2: DISTRIBUCE STUPŇŮ + SOUVISLOST SÍTĚ
    # =========================================================================
    elements.append(Paragraph("2.1 Distribuce stupňů a bezškálovost sítě", h1_style))
    img_deg = get_proportional_image(os.path.join(output_dir, "1_distribuce_stupnu.png"), max_w=505, max_h=175)
    if img_deg:
        elements.append(img_deg)
        elements.append(Paragraph(
            "<b>Obrázek 1:</b> Distribuce stupňů vrcholů. Vlevo: histogram s logaritmickým dělením osy x. "
            "Vpravo: doplňková distribuční funkce CCDF <i>F(d) = P(D ≥ d)</i> v log-log měřítku s odhadem mocninného rozdělení (MLE).",
            caption_style
        ))

    elements.append(Paragraph(
        "<b>Mocninné rozdělení (power-law):</b> Zatímco běžné veličiny nebo náhodný graf (Poissonovo rozdělení) se soustředí kolem průměru, "
        "distribuce stupňů v této síti je silně pravostranně zešikmená (<i>heavy-tail</i>): většina stránek má jen několik vazeb, ale malá skupina hubů "
        "(<i>U.S. Army</i>, <i>The White House</i>, <i>Facebook</i>) jich má stovky.",
        body_style
    ))
    elements.append(Paragraph(
        f"<b>Odhad přes CCDF a test dobré shody (KS):</b> Odhad metodou maximální věrohodnosti (MLE) nad chvostem doplňkové distribuční funkce CCDF "
        f"(pro <i>d</i> ≥ <i>d</i><sub>0</sub> = {xmin_val}, {fmt_int(tail_n_val)} uzlů) dává mocninný exponent <b>α = {fmt_dec(alpha_val, 2)}</b> s velmi nízkou "
        f"Kolmogorovovou–Smirnovovou odchylkou <b><i>D</i><sub>KS</sub> = {fmt_dec(ks_val, 4)}</b> (oproti Poissonovu rozdělení s <i>D</i><sub>KS</sub> = {fmt_dec(pois_ks_val, 4)}). "
        "To potvrzuje bezškálový charakter konce distribuce vzniklý preferenčním připojováním k zavedeným stránkám.",
        body_style
    ))

    elements.append(Paragraph("3. Souvislost sítě a fenomén malého světa", h1_style))
    conn_raw = [
        ["Metrika souvislosti", "Naměřená hodnota", "Interpretace a význam v síti"],
        ["Počet souvislých komponent", fmt_int(stats_conn['n_components']), "Síť je 100% souvislá, netvoří izolované ostrovy"],
        ["Obří komponenta (Giant Component)", cz_nodes(stats_conn['largest_component_size']), f"Všech {fmt_int(stats_conn['largest_component_size'])} stránek je vzájemně propojeno"],
        ["Odhad průměrné vzdálenosti (<i>L</i>)", f"{fmt_dec(stats_conn['avg_path_length_est'], 2)} kroku", "Vlastnost malého světa (<i>Small-World</i>, <i>L</i> ≈ log |<i>V</i>| / log &lt;<i>d</i>&gt;)"],
        ["Odhad průměru sítě (<i>D</i>)", f"{fmt_int(stats_conn['approx_diameter'])} kroků", "Největší zjištěná nejkratší vzdálenost ve vzorku 150 uzlů"]
    ]
    elements.append(_make_table(conn_raw, [165, 95, 247], [1], th_style, td_style, td_center))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        f"<b>Interpretace:</b> Navzdory velkému rozsahu sítě a nízké hustotě ({fmt_dec(stats_basic['density']*100, 3)} %) "
        f"dělí dvě náhodné stránky v průměru necelých <b>5 kliknutí</b> (<i>L</i> = {fmt_dec(stats_conn['avg_path_length_est'], 2)}). "
        "To potvrzuje fenomén malého světa, kde centrální huby fungují jako zkratky mezi vzdálenými částmi sítě.",
        body_style
    ))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 3: SHLUKOVÁNÍ, SHLUKOVACÍ EFEKT A CENTRALITY
    # =========================================================================
    elements.append(Paragraph("4. Shlukovací koeficient a shlukovací efekt", h1_style))
    elements.append(Paragraph(
        f"Průměrný lokální shlukovací koeficient činí <b><i>C</i><sup>(2)</sup> = {fmt_dec(stats_clust['avg_cc'], 4)}</b> "
        f"({fmt_dec(stats_clust['avg_cc']*100, 1)} %) a globální tranzitivita <b><i>C</i><sup>(1)</sup> = {fmt_dec(stats_clust['transitivity'], 4)}</b> "
        f"({fmt_dec(stats_clust['transitivity']*100, 1)} %); vrcholům se stupněm <i>d</i> ≤ 1 byl přiřazen koeficient 0 (průměr zahrnuje všech {fmt_int(stats_basic['n_nodes'])} uzlů). "
        f"Rozdíl plyne ze způsobu výpočtu: <i>C</i><sup>(2)</sup> dává stejnou váhu každému uzlu (převažují tedy početné malé uzly), "
        f"zatímco <i>C</i><sup>(1)</sup> počítá přes všechny trojice a větší vliv v něm mají uzly s vysokým stupněm. "
        f"Oproti Erdősovu–Rényiho náhodnému grafu stejné hustoty (<i>C</i><sub>rand</sub> ≈ <i>H</i> = {fmt_dec(stats_basic['density'], 6)}) je shlukování "
        "více než <b>530× vyšší</b>, což dokládá silnou tendenci tvořit uzavřené trojice (trojúhelníky).",
        body_style
    ))

    img_clust = get_proportional_image(os.path.join(output_dir, "3_shlukovaci_efekt.png"), max_w=505, max_h=165)
    if img_clust:
        elements.append(img_clust)
        elements.append(Paragraph(
            "<b>Obrázek 2:</b> Shlukovací efekt <i>C(d)</i> v závislosti na stupni <i>d</i> (pro <i>d</i> ≥ 2; tmavé body: průměr z ≥ 10 uzlů, světlé: z &lt; 10 uzlů). "
            "Vlevo: lineární měřítko s vyhlazeným trendem. Vpravo: logaritmická osa x zvýrazňující pokles shlukování u velkých hubů.",
            caption_style
        ))

    elements.append(Paragraph("<b>Interpretace shlukovacího efektu:</b>", body_style))
    elements.append(Paragraph(
        "• <b>Malé uzly (2 ≤ <i>d</i> &lt; 20):</b> Mají vysoké shlukování (<i>C</i> ≈ 0,38–0,44). "
        "Patří do semknutých lokálních komunit (např. regionálních politiků), kde je většina sousedů propojena i mezi sebou.",
        bullet_style
    ))
    elements.append(Paragraph(
        "• <b>Velké huby (<i>d</i> &gt; 300):</b> Vykazují výrazný pokles shlukování (<i>C</i> &lt; 0,10; pro <i>d</i> &gt; 150 klesá průměr na ~0,13), "
        "protože propojují navzájem nesouvisející skupiny (armádu, firmy, zahraniční politiky).",
        bullet_style
    ))
    elements.append(Paragraph(
        "Zřetelný klesající trend <i>C(d)</i> ukazuje, že malé stránky drží v těsných lokálních skupinách, zatímco velké huby slouží jako meziskupinové mosty.",
        body_style
    ))

    elements.append(Paragraph("5. Analýza centralit", h1_style))
    elements.append(Paragraph(
        "Centralita hodnotí strukturální význam uzlu ze čtyř hledisek (Degree a PageRank jsou spočteny přesně; "
        "výpočetně náročné cestovní centrality Betweenness a Closeness jsou odhadnuty ze vzorku 250, resp. 150 náhodných zdrojových uzlů):",
        body_style
    ))
    elements.append(Paragraph("• <b>Degree Centrality:</b> Počet přímých sousedů (okamžitá popularita a přímý dosah).", bullet_style))
    elements.append(Paragraph("• <b>Betweenness Centrality:</b> Podíl nejkratších cest procházejících uzlem (role informačního mostu).", bullet_style))
    elements.append(Paragraph("• <b>Closeness Centrality:</b> Převrácená průměrná vzdálenost ke všem ostatním uzlům (rychlost šíření zpráv).", bullet_style))
    elements.append(Paragraph("• <b>PageRank:</b> Prestiž uzlu odvozená od významu stránek, které na něj odkazují.", bullet_style))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 4: TABULKY TOP CENTRALIT A DISTRIBUCE
    # =========================================================================
    elements.append(Paragraph("5.1 Klíčové entity podle jednotlivých centralit", h1_style))

    top_deg = centralities.get('top_deg', pd.DataFrame())
    top_bc = centralities.get('top_bc', pd.DataFrame())
    top_pr = centralities.get('top_pr', pd.DataFrame())

    def make_top_rows(df, metric_name, n=5):
        rows = [["#", "Název stránky", "Kategorie", "Stupeň", metric_name]]
        for _, row in df.head(n).iterrows():
            name = str(row['Název stránky'])
            short_name = name[:45] + "..." if len(name) > 48 else name
            score_str = fmt_dec(row['Skóre'], 5) if isinstance(row['Skóre'], float) else str(row['Skóre'])
            rows.append([str(row['Pořadí']), short_name, str(row['Kategorie']), fmt_int(row['Stupeň']), score_str])
        return rows

    elements.append(Paragraph("<b>TOP 5: Degree Centrality (nejvíce přímých vazeb)</b>", h2_style))
    elements.append(_make_table(make_top_rows(top_deg, "Degree C."), [20, 235, 95, 52, 105], [0, 3, 4], th_style, td_style, td_center, '#2b6cb0', pad_v=2.2))
    elements.append(Spacer(1, 3))

    elements.append(Paragraph("<b>TOP 5: Betweenness Centrality (klíčové mosty, odhad z 250 uzlů)</b>", h2_style))
    elements.append(_make_table(make_top_rows(top_bc, "Betweenness"), [20, 235, 95, 52, 105], [0, 3, 4], th_style, td_style, td_center, '#2ca02c', pad_v=2.2))
    elements.append(Spacer(1, 3))

    elements.append(Paragraph("<b>TOP 5: PageRank (globální autority)</b>", h2_style))
    elements.append(_make_table(make_top_rows(top_pr, "PageRank"), [20, 235, 95, 52, 105], [0, 3, 4], th_style, td_style, td_center, '#d62728', pad_v=2.2))
    elements.append(Spacer(1, 5))

    img_cent = get_proportional_image(os.path.join(output_dir, "4_distribuce_centralit.png"), max_w=360, max_h=225)
    if img_cent:
        elements.append(img_cent)
        elements.append(Paragraph(
            "<b>Obrázek 3:</b> Rozdělení četností čtyř měr centralit (Closeness má symetrický průběh, ostatní tři jsou silně zešikmené).",
            caption_style
        ))

    bc_zero_cnt = int(centralities.get('bc_zero_count', 4990))
    bc_zero_pct = float(centralities.get('bc_zero_pct', 22.21))
    elements.append(Paragraph("<b>Interpretace výsledků:</b>", body_style))
    elements.append(Paragraph(
        f"• <b>Rozdíl mezi Degree a Betweenness:</b> Stránka <i>U.S. Army</i> má nejvíce přímých vazeb (709), "
        "ale do první desítky Betweenness se nedostala – její kontakty leží převážně uvnitř armádních a vládních institucí. "
        "V Betweenness naopak vedou <b>Facebook</b> (0,1118) a <b>Barack Obama</b> (0,0872), kteří propojují odlišné komunity; "
        f"naopak <b>{fmt_int(bc_zero_cnt)} uzlů ({fmt_dec(bc_zero_pct, 1)} %)</b> má nulovou Betweenness (neleží na žádné nejkratší cestě mezi 250 vzorkovanými uzly).",
        bullet_style
    ))
    elements.append(Paragraph(
        "• <b>Closeness Centrality:</b> Nejvyšší hodnoty (TOP 10) leží v úzkém intervalu 0,298–0,323, zatímco většina sítě se pohybuje kolem 0,17–0,24 (medián ~0,21; důsledek malého světa <i>L</i> ~ log |<i>V</i>|, tedy Closeness ~ 1 / log |<i>V</i>|); "
        "shodu prvních tří stránek (<i>The White House</i>, <i>The Obama White House</i> a <i>Facebook</i> na 0,323) ovlivňuje i odhad ze vzorku 150 uzlů.",
        bullet_style
    ))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 5: KOMUNITNÍ STRUKTURA (LOUVAIN vs. LPA)
    # =========================================================================
    elements.append(Paragraph("6. Analýza komunitní struktury sítě", h1_style))
    elements.append(Paragraph(
        "Komunitní detekce vyhledává skupiny uzlů s hustými vnitřními a řídkými vnějšími vazbami. "
        "Protože výpočetně náročné metody (např. Girvan–Newman či exponenciální CPM) jsou pro 22\u00a0470 uzlů nevhodné, porovnali jsme dva škálovatelné algoritmy:",
        body_style
    ))
    elements.append(Paragraph("• <b>Algoritmus Louvain (<i>O</i>(<i>n</i> log <i>n</i>), <i>resolution</i> = 1, <i>seed</i> = 42):</b> Víceúrovňová hladová optimalizace modularity <i>Q</i>.", bullet_style))
    elements.append(Paragraph("• <b>Label Propagation (LPA, <i>O</i>(<i>m</i>), <i>seed</i> = 42):</b> Asynchronní lokální šíření nejčastějších štítků mezi sousedy.", bullet_style))
    elements.append(Spacer(1, 4))

    louv = communities.get('louvain', {})
    lpa = communities.get('lpa', {})

    comm_raw = [
        ["Metrika komunitní struktury", "Louvain", "Label Propagation (LPA)", "Srovnání a zhodnocení"],
        ["Hodnota modularity (Q)", fmt_dec(louv.get('modularity', 0), 4), fmt_dec(lpa.get('modularity', 0), 4), "Louvain dosahuje výrazného oddělení komunit"],
        ["Počet nalezených komunit", fmt_int(louv.get('count', 0)), fmt_int(lpa.get('count', 0)), "LPA se fragmentuje na okraji sítě"],
        ["Maximální velikost komunity", cz_nodes(louv.get('max_size', 0)), cz_nodes(lpa.get('max_size', 0)), "U Louvainu převážně firmy a TV pořady; u LPA převážně vládní instituce"],
        ["Minimální velikost komunity", cz_nodes(louv.get('min_size', 0)), cz_nodes(lpa.get('min_size', 0)), "LPA tvoří stovky drobných okrajových dvojic"],
        ["Průměrná velikost komunity", f"{fmt_dec(louv.get('avg_size', 0), 1)} uzlu", f"{fmt_dec(lpa.get('avg_size', 0), 1)} uzlu", "Louvain tvoří souvislé tematické celky"],
        ["Medián velikosti komunity", f"{fmt_dec(louv.get('median_size', 0), 1)} uzlu", f"{fmt_dec(lpa.get('median_size', 0), 1)} uzlu", "U LPA má polovina komunit nejvýše 4 uzly"]
    ]
    elements.append(_make_table(comm_raw, [120, 95, 115, 177], [1, 2], th_style, td_style, td_center))
    elements.append(Spacer(1, 6))

    img_comm = get_proportional_image(os.path.join(output_dir, "6_distribuce_komunit.png"), max_w=465, max_h=180)
    if img_comm:
        elements.append(img_comm)
        elements.append(Paragraph(
            "<b>Obrázek 4:</b> Srovnání distribuce velikostí komunit obou algoritmů jako doplňková distribuční funkce CCDF (podíl komunit alespoň dané velikosti v log-log měřítku).",
            caption_style
        ))

    elements.append(Paragraph("<b>Interpretace komunitní struktury:</b>", body_style))
    elements.append(Paragraph(
        f"• <b>Vysoká modularita Louvainu (<i>Q</i> = {fmt_dec(louv.get('modularity', 0), 4)}):</b> "
        "Modularita výrazně převyšuje nulu, tedy uvnitř komunit leží podstatně více hran než při náhodném přepojení se zachováním stupňů "
        "(s vědomím tzv. <i>resolution limit</i>, kdy maximalizace <i>Q</i> na velkých sítích může slučovat menší komunity).",
        bullet_style
    ))
    elements.append(Paragraph(
        f"• <b>Srovnání s LPA:</b> LPA neoptimalizuje globální modularitu, ale pouze lokálně přebírá nejčastější označení sousedů. "
        f"Výsledkem je proto {fmt_int(lpa.get('count', 0))} komunit, z nichž většinu tvoří drobné skupinky na okraji sítě; Louvain poskytuje podstatně přehlednější dělení.",
        bullet_style
    ))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 6: VIZUALIZACE JÁDRA A KOMUNIT
    # =========================================================================
    elements.append(Paragraph("7. Vizualizace sítě: jádro a komunity", h1_style))

    img_hubs = get_proportional_image(os.path.join(output_dir, "5_vizualizace_center_hubu.png"), max_w=400, max_h=280)
    if img_hubs:
        elements.append(img_hubs)
        elements.append(Paragraph(
            "<b>Obrázek 5:</b> Jádro sítě – TOP 57 propojených hubů (výběr podle PageRanku; velikost uzlu = stupeň, barva = kategorie stránky).",
            caption_style
        ))

    img_comm_core = get_proportional_image(os.path.join(output_dir, "7_vizualizace_komunit.png"), max_w=400, max_h=280)
    if img_comm_core:
        elements.append(img_comm_core)
        elements.append(Paragraph(
            "<b>Obrázek 6:</b> Totožný podgraf jádra (TOP 57 hubů ve stejném rozložení) obarvený podle komunit algoritmu Louvain.",
            caption_style
        ))

    elements.append(Paragraph(
        "<b>Vizuální interpretace jádra:</b> Grafy potvrzují těsnou provázanost amerických institucí "
        "(<i>The White House</i>, <i>U.S. Army</i>, <i>FEMA</i>) na levé straně jádra a evropských institucí "
        "(<i>European Parliament</i>, <i>European Commission</i>) s evropskými politiky (<i>Manfred Weber</i>, "
        "<i>Joachim Herrmann</i>) napravo, přičemž <i>Barack Obama</i> propojuje střed směrem k americké komunitě. "
        "Komerční stránka <i>Facebook</i> leží na horním okraji amerického jádra jako jediný zástupce své komunity – "
        "roli hlavního mostu plní v celé síti, kde propojuje vládní instituce se 187 firmami, politiky i TV pořady.",
        body_style
    ))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 7: CELÁ SÍŤ A ZÁVĚREČNÉ SHRNUTÍ
    # =========================================================================
    elements.append(Paragraph("7.1 Makroskopická mapa celé sítě", h1_style))

    img_whole = get_proportional_image(os.path.join(output_dir, "8_vizualizace_cele_site.png"), max_w=440, max_h=395)
    if img_whole:
        elements.append(img_whole)
        elements.append(Paragraph(
            f"<b>Obrázek 7:</b> Schématická komunitní vizualizace celé sítě ({fmt_int(stats_basic['n_nodes'])} uzlů, vzorek 45\u00a0000 hran) – barvy odpovídají komunitám algoritmu Louvain.",
            caption_style
        ))

    elements.append(Paragraph("8. Závěrečné shrnutí výsledků", h1_style))
    elements.append(Paragraph("Analýza sítě Facebook Large Page-Page Network prokázala pět hlavních vlastností:", body_style))

    elements.append(Paragraph(
        f"1. <b>Bezškálový konec distribuce:</b> Odhad přes CCDF a MLE (<i>d</i> ≥ <i>d</i><sub>0</sub> = {xmin_val}) dává exponent "
        f"<b>α = {fmt_dec(alpha_val, 2)}</b> (<i>D</i><sub>KS</sub> = {fmt_dec(ks_val, 4)} oproti Poissonu {fmt_dec(pois_ks_val, 4)}); konektivitu zajišťují huby.",
        bullet_style
    ))
    elements.append(Paragraph(
        f"2. <b>Fenomén malého světa (small-world):</b> Při hustotě pouhých <i>H</i> = {fmt_dec(stats_basic['density'], 6)} ({fmt_dec(stats_basic['density']*100, 3)} %) "
        f"činí odhad průměrné vzdálenosti <i>L</i> = {fmt_dec(stats_conn['avg_path_length_est'], 2)} kroku a odhad průměru <i>D</i> = {fmt_int(stats_conn['approx_diameter'])}.",
        bullet_style
    ))
    elements.append(Paragraph(
        f"3. <b>Shlukování a pokles <i>C(d)</i>:</b> Průměrné shlukování <i>C</i><sup>(2)</sup> = {fmt_dec(stats_clust['avg_cc'], 4)} (<i>C</i><sup>(1)</sup> = {fmt_dec(stats_clust['transitivity'], 4)}) "
        "je přes 530× vyšší než v náhodné síti. Pokles <i>C(d)</i> s rostoucím stupněm ukazuje, že malé uzly tvoří těsné shluky, zatímco huby propojují různé skupiny.",
        bullet_style
    ))
    elements.append(Paragraph(
        "4. <b>Informační mosty v Betweenness:</b> V centralitě mezilehlosti jasně vedou stránky <i>Facebook</i> (0,1118) "
        "a <i>Barack Obama</i> (0,0872), které propojují oddělené komunity.",
        bullet_style
    ))
    elements.append(Paragraph(
        f"5. <b>Výrazná komunitní struktura:</b> Algoritmus Louvain dosáhl modularity <i>Q</i> = {fmt_dec(louv.get('modularity', 0), 4)}, "
        "což dokládá silné členění sítě do ucelených tematických a institucionálních komunit.",
        bullet_style
    ))

    hyp = hypotheses or {}
    elements.append(Paragraph("8.1 Ověření vlastních výzkumných otázek", h2_style))
    elements.append(Paragraph(
        f"1. <b>Propojování uvnitř kategorií:</b> <i>Lajkují se stránky přednostně uvnitř stejné kategorie, nebo napříč?</i> "
        f"Data potvrzují silné uzavírání uvnitř kategorií – <b>{fmt_dec(hyp.get('same_cat_pct', 88.53), 2)} %</b> všech hran "
        f"({fmt_int(hyp.get('same_cat_edges', 151233))} ze {fmt_int(hyp.get('total_edges', 170823))}) spojuje stránky stejného typu "
        f"(asortativita <i>r</i> = <b>{fmt_dec(hyp.get('cat_assortativity', 0.8206), 4)}</b>). Nejsilnější uzavřenost vazeb mají vládní instituce "
        f"({fmt_dec(hyp.get('gov_internal_pct', 91.5), 1)} %) a politici ({fmt_dec(hyp.get('pol_internal_pct', 86.8), 1)} %).",
        bullet_style
    ))
    elements.append(Paragraph(
        f"2. <b>Vztah komunit a kategorií:</b> <i>Kopírují komunity algoritmu Louvain pouze 4 kategorie stránek?</i> "
        f"Ne – Louvain nalezl {fmt_int(louv.get('count', 60))} jemnějších komunit podle tématu a regionu, nikoliv jen 4 hrubé kategorie. "
        f"Největší komunita ({cz_nodes(louv.get('max_size', 3830))}) spojuje firmy ({fmt_dec(hyp.get('top1_company_pct', 65.2), 1)} %) s TV pořady "
        f"({fmt_dec(hyp.get('top1_tvshow_pct', 33.2), 1)} %) a další mísí vládní instituce s politiky téhož regionu.",
        bullet_style
    ))

    doc.build(elements, canvasmaker=NumberedCanvas)

    import shutil
    shutil.copyfile(pdf_path_output, pdf_path_root)

    print("\n[✓] FINÁLNÍ PDF REPORT ÚSPĚŠNĚ VYGENEROVÁN:")
    print(f"    - {pdf_path_output}")
    print(f"    - {pdf_path_root}")

    return pdf_path_root


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generátor PDF reportu pro MAS1")
    parser.add_argument("--login", type=str, default="KIR0041", help="Login studenta pro název PDF souboru")
    parser.add_argument("--author", type=str, default="Bc. Tomáš Kirnig", help="Celé jméno studenta")
    parser.add_argument("--output-dir", type=str, default="output", help="Adresář s výstupními grafy a daty")
    args = parser.parse_args()

    json_path = os.path.join(args.output_dir, "analyza_data.json")
    if os.path.exists(json_path):
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        build_pdf_report(
            stats_basic=data['stats_basic'],
            stats_conn=data['stats_conn'],
            stats_clust=data['stats_clust'],
            centralities={
                'top_deg': pd.DataFrame(data['top_deg']),
                'top_bc': pd.DataFrame(data['top_bc']),
                'top_cc': pd.DataFrame(data['top_cc']),
                'top_pr': pd.DataFrame(data['top_pr']),
                'bc_zero_count': data.get('stats_cent', {}).get('bc_zero_count', 4990),
                'bc_zero_pct': data.get('stats_cent', {}).get('bc_zero_pct', 22.21)
            },
            communities=data['communities'],
            output_dir=args.output_dir,
            login=args.login,
            author_name=args.author,
            hypotheses=data.get('hypotheses')
        )
    else:
        print("[!] Pro plné generování nejprve spusťte MAS_projekt.py, který spočítá a uloží metriky.")
