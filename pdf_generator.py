"""
pdf_generator.py - Generátor finálního PDF reportu pro projekt MAS1
Autor: Bc. Tomáš Kirnig (Login: KIR0041)
Předmět: Metody analýzy sítí (MAS1)

Generuje reprezentativní PDF dokument podle všech požadavků zadání:
- Všechny texty v tabulkách jsou obaleny v Paragraph s fontem Arial (nulové čtverečky a žádné přetékání)
- Zachování přesných poměrů stran (aspect ratio) všech obrázků a grafů
- Zápatí s korektním textem a číslováním "Strana X z Y"
- Výstupní název: "MAS1 analýza KIR0041.pdf"
"""

import os
import sys
import json
import time
from typing import Dict, Any, List

import pandas as pd
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """
    Dvouprůchodové plátno pro dynamické vložení celkového počtu stran (Strana X z Y)
    v zápatí dokumentu.
    """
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
        # Čisté zápatí: pouze elegantní číslování stránek vpravo dole
        self.setFont('Arial', 8.5)
        self.setFillColor(colors.HexColor('#718096'))
        page_str = f"Strana {self._pageNumber} z {page_count}"
        self.drawRightString(595 - 44, 24, page_str)
        self.restoreState()


def register_fonts():
    """Registruje systémové české TrueType fonty (Arial)."""
    fonts_dir = "C:/Windows/Fonts"
    regular = os.path.join(fonts_dir, "arial.ttf")
    bold = os.path.join(fonts_dir, "arialbd.ttf")
    italic = os.path.join(fonts_dir, "ariali.ttf")

    if os.path.exists(regular):
        pdfmetrics.registerFont(TTFont('Arial', regular))
    if os.path.exists(bold):
        pdfmetrics.registerFont(TTFont('Arial-Bold', bold))
    if os.path.exists(italic):
        pdfmetrics.registerFont(TTFont('Arial-Italic', italic))


def get_proportional_image(path: str, max_w: float, max_h: float) -> Image:
    """
    Načte obrázek a spočte jeho rozměry tak, aby byl 100% zachován původní poměr stran
    (aspect ratio) a obrázek nebyl ani vteřinu zdeformován či roztažen.
    """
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


def build_pdf_report(stats_basic: Dict[str, Any],
                     stats_conn: Dict[str, Any],
                     stats_clust: Dict[str, Any],
                     centralities: Dict[str, Any],
                     communities: Dict[str, Any],
                     output_dir: str,
                     login: str = "KIR0041",
                     author_name: str = "Bc. Tomáš Kirnig") -> str:
    """
    Sestaví kompletní reprezentativní zprávu v PDF formátu (přesně 7 vyvážených stran).
    Uloží ji jak do output_dir, tak do kořenového adresáře.
    """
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

    styles = getSampleStyleSheet()

    # Definice stylů s českým fontem Arial
    title_style = ParagraphStyle(
        'DocTitle',
        fontName='Arial-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#1a365d'),
        spaceAfter=3
    )
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        fontName='Arial',
        fontSize=11,
        leading=14.5,
        textColor=colors.HexColor('#2b6cb0'),
        spaceAfter=9
    )
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        fontName='Arial-Bold',
        fontSize=11.5,
        leading=14.5,
        textColor=colors.HexColor('#1a365d'),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )
    h2_style = ParagraphStyle(
        'Heading2_Custom',
        fontName='Arial-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#2d3748'),
        spaceBefore=5,
        spaceAfter=3,
        keepWithNext=True
    )
    body_style = ParagraphStyle(
        'Body_Custom',
        fontName='Arial',
        fontSize=8.3,
        leading=11.5,
        textColor=colors.HexColor('#2d3748'),
        spaceAfter=4
    )
    caption_style = ParagraphStyle(
        'Caption_Custom',
        fontName='Arial-Italic',
        fontSize=7.6,
        leading=10,
        textColor=colors.HexColor('#4a5568'),
        alignment=1,
        spaceBefore=3,
        spaceAfter=5
    )
    callout_style = ParagraphStyle(
        'Callout_Custom',
        fontName='Arial',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#1a365d'),
        backColor=colors.HexColor('#ebf8ff'),
        borderColor=colors.HexColor('#bee3f8'),
        borderWidth=1,
        borderPadding=5,
        spaceBefore=3,
        spaceAfter=4
    )

    # Styly pro tabulky (zajišťují korektní češtinu a zalamování)
    th_style = ParagraphStyle('TH', fontName='Arial-Bold', fontSize=7.8, leading=9.8, textColor=colors.white, alignment=0)
    td_style = ParagraphStyle('TD', fontName='Arial', fontSize=7.6, leading=9.6, textColor=colors.HexColor('#2d3748'), alignment=0)
    td_center = ParagraphStyle('TDC', fontName='Arial', fontSize=7.6, leading=9.6, textColor=colors.HexColor('#2d3748'), alignment=1)
    td_bold = ParagraphStyle('TDB', fontName='Arial-Bold', fontSize=7.6, leading=9.6, textColor=colors.HexColor('#1a202c'), alignment=0)

    def wrap_table_cells(matrix, is_header=True, center_indices=None):
        center_indices = center_indices or []
        res = []
        for r_i, row in enumerate(matrix):
            r_res = []
            for c_i, val in enumerate(row):
                text = str(val)
                if r_i == 0 and is_header:
                    r_res.append(Paragraph(text, th_style))
                elif c_i in center_indices:
                    r_res.append(Paragraph(text, td_center))
                else:
                    r_res.append(Paragraph(text, td_style))
            res.append(r_res)
        return res

    elements = []

    # =========================================================================
    # STRANA 1: ÚVOD, METADATA, DATASET, STRUKTURÁLNÍ VLASTNOSTI
    # =========================================================================
    elements.append(Paragraph("MAS1: Metody analýzy sítí – Analýza komplexní sítě", title_style))
    elements.append(Paragraph("Strukturální a komunitní analýza webgraphu Facebook Large Page-Page Network", subtitle_style))
    elements.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor('#1a365d'), spaceAfter=7))

    meta_table_raw = [
        [
            f"<b>Autor:</b> {author_name}",
            f"<b>Předmět:</b> Metody analýzy sítí (MAS1)"
        ],
        [
            f"<b>Login:</b> {login}",
            "<b>Dataset:</b> Facebook Large Page-Page (musae)"
        ]
    ]
    meta_table = Table(
        [[Paragraph(cell, body_style) for cell in row] for row in meta_table_raw],
        colWidths=[240, 267]
    )
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f7fafc')),
        ('BOX', (0, 0), (-1, -1), 0.7, colors.HexColor('#cbd5e0')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#edf2f7')),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    elements.append(meta_table)
    elements.append(Spacer(1, 5))

    # 1. Popis datového souboru
    elements.append(Paragraph("1. Popis datového souboru", h1_style))
    p1 = (
        "Dataset představuje webový graf vzájemných sympatií (<i>mutual likes</i>) mezi ověřenými Facebook stránkami, "
        "publikovaný v práci <i>Multi-scale Attributed Node Embedding (Rozemberki et al., 2019)</i>. "
        "Zachyceny jsou oficiální entity ze 4 kategorií: <b>politici</b> (<i>politician</i>), "
        "<b>vládní a mezinárodní instituce</b> (<i>government</i>), <b>firmy/značky</b> (<i>company</i>) "
        "a <b>média/TV pořady</b> (<i>tvshow</i>).<br/>"
        "Vrcholy představují stránky a neorientované nevážené hrany vznikají oboustranným lajkem. "
        "Graf je zbaven smyček (self-loops) pro zajištění korektnosti metrik."
    )
    elements.append(Paragraph(p1, body_style))

    # 2. Základní strukturální vlastnosti
    elements.append(Paragraph("2. Základní strukturální vlastnosti sítě", h1_style))
    basic_raw = [
        ["Metrika sítě", "Značení", "Naměřená hodnota", "Význam a interpretace"],
        ["Počet vrcholů", "|V|", f"{stats_basic['n_nodes']:,}", "Celkový počet analyzovaných Facebook stránek"],
        ["Počet hran", "|E|", f"{stats_basic['n_edges']:,}", "Celkový počet vzájemných propojení (lajků)"],
        ["Hustota sítě (Density)", "ρ", f"{stats_basic['density']:.6f}", "Extrémně řídká síť (existuje pouze 0.068 % možných hran)"],
        ["Průměrný stupeň", "&lt;k&gt;", f"{stats_basic['avg_degree']:.2f} ± {stats_basic['std_degree']:.2f}", "Průměrná stránka má cca 15 přímých vazeb"],
        ["Medián stupně", "k_med", f"{stats_basic['median_degree']:.1f}", "Polovina stránek má 7 a méně propojení (silná asymetrie)"],
        ["Minimální stupeň", "k_min", f"{stats_basic['min_degree']}", "Nejméně propojený uzel sítě"],
        ["Maximální stupeň (Hub)", "k_max", f"{stats_basic['max_degree']:,}", "Největší uzel (U.S. Army s 709 propojeními)"],
    ]
    t_basic = Table(wrap_table_cells(basic_raw, center_indices=[1, 2]), colWidths=[110, 48, 105, 244])
    t_basic.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2b6cb0')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7fafc')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(t_basic)
    elements.append(Spacer(1, 4))

    p_basic_note = (
        "<b>Zhodnocení asymetrie:</b> Průměrný stupeň (15.2) převyšuje medián (7.0) více než dvojnásobně. "
        "Tento rozdíl způsobuje přítomnost velkých centrálních uzlů (hubů), které táhnou průměr nahoru, "
        "ačkoliv většina stránek má jen jednotky propojení."
    )
    elements.append(Paragraph(p_basic_note, body_style))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 2: DISTRIBUCE STUPŇŮ (POWER-LAW) + SOUVISLOST SÍTĚ
    # =========================================================================
    elements.append(Paragraph("2.1 Distribuce stupňů a bezškálovost sítě", h1_style))
    chart_deg_path = os.path.join(output_dir, "1_distribuce_stupnu.png")
    img_deg = get_proportional_image(chart_deg_path, max_w=505, max_h=175)
    if img_deg:
        elements.append(img_deg)
        elements.append(Paragraph("<b>Obrázek 1:</b> Distribuce stupňů vrcholů. Vlevo: Sloupcový histogram (s logaritmickým dělením osy x). Vpravo: Log-Log měřítko s proloženou přímkou mocninného zákona (Power-Law).", caption_style))

    p_deg_interp = (
        "<b>Interpretace a vysvětlení Power-Law (Mocninného zákona):</b><br/>"
        "V běžném světě (např. tělesná výška dospělých lidí) následují veličiny normální (Gaussovo) rozdělení, "
        "kde se většina populace koncentruje kolem průměru. "
        "Reálné komplexní sítě se však řídí <b>mocninným zákonem (Power-Law)</b>: <i>P(k) ~ k^(-γ)</i>. "
        "Platí zde pravidlo těžkého chvostu (Heavy-Tail) – naprostá většina stránek má jen pár spojení, ale existují "
        "hvězdy (huby jako <i>U.S. Army</i>, <i>The White House</i>, <i>Facebook</i>), které jich mají stovky.<br/>"
        "<b>Význam grafu napravo (Log-Log):</b> V logaritmických souřadnicích se mocninný zákon promítá jako klesající "
        "přímka se směrnicí <b>γ ≈ 2.28</b>. Skutečnost, že empirická data na této přímce přesně leží, dokazuje, "
        "že síť je <b>bezškálová (Scale-Free)</b>. Tato struktura vzniká preferenčním připojováním "
        "(„bohatí bohatnou“), kdy nově vznikající stránky přednostně odkazují na již populární autority."
    )
    elements.append(Paragraph(p_deg_interp, body_style))
    elements.append(Spacer(1, 5))

    # 3. Souvislost sítě a fenomén malého světa
    elements.append(Paragraph("3. Souvislost sítě a fenomén malého světa", h1_style))
    conn_raw = [
        ["Metrika souvislosti", "Naměřená hodnota", "Interpretace a význam v síti"],
        ["Počet souvislých komponent", f"{stats_conn['n_components']}", "Síť je 100% souvislá, netvoří žádné izolované ostrovy"],
        ["Velikost hlavní komponenty (LCC)", f"{stats_conn['largest_component_size']:,} uzlů", "Všech 22 470 stránek je vzájemně propojeno"],
        ["Odhad průměrné délky cesty (&lt;d&gt;)", f"{stats_conn['avg_path_length_est']:.2f} kroků", "Vlastnost Small-World („Šest stupňů odloučení“)"],
        ["Maximální naměřená vzdálenost (Diameter)", f"{stats_conn['approx_diameter']} kroků", "Dva nejvzdálenější uzly sítě dělí nejvýše 13 přeskoků"]
    ]
    t_conn = Table(wrap_table_cells(conn_raw, center_indices=[1]), colWidths=[165, 95, 247])
    t_conn.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2b6cb0')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7fafc')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(t_conn)
    elements.append(Spacer(1, 4))

    p_conn_interp = (
        "<b>Interpretace:</b> Ačkoliv je síť rozsáhlá (přes 22 tisíc stránek) a hustota činí pouhých 0.07 %, průměrná cesta mezi "
        "dvěma náhodnými stránkami je necelých <b>5 kliknutí</b> (&lt;d&gt; = 4.93). "
        "To potvrzuje <b>Small-World fenomén</b>, kde centrální huby fungují jako komunikační zkratky mezi vzdálenými kouty sítě."
    )
    elements.append(Paragraph(p_conn_interp, body_style))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 3: SHLUKOVÁNÍ, SHLUKOVACÍ EFEKT A HIERARCHICKÁ MODULARITA
    # =========================================================================
    elements.append(Paragraph("4. Shlukovací koeficient a shlukovací efekt", h1_style))
    p_clust_intro = (
        f"Průměrný shlukovací koeficient sítě činí <b>&lt;CC&gt; = {stats_clust['avg_cc']:.4f}</b> (cca 36.0 %) a globální tranzitivita "
        f"je <b>{stats_clust['transitivity']:.4f}</b> (23.2 %). "
        f"V náhodném grafu Erdős-Rényi by shlukování odpovídalo hustotě sítě (<i>CC_rand ≈ 0.00068</i>). "
        f"Naše naměřená hodnota je <b>více než 530× vyšší než v náhodné síti</b>, což dokazuje silnou tendenci stránek "
        f"vytvářet semknuté trojúhelníkové aliance („přátelé mých přátel jsou i mými přáteli“)."
    )
    elements.append(Paragraph(p_clust_intro, body_style))

    chart_clust_path = os.path.join(output_dir, "3_shlukovaci_efekt.png")
    img_clust = get_proportional_image(chart_clust_path, max_w=505, max_h=175)
    if img_clust:
        elements.append(img_clust)
        elements.append(Paragraph("<b>Obrázek 2:</b> Shlukovací efekt C(k) v závislosti na stupni k. Vlevo: Bodový scatter s vyhlazenou trendovou křivkou. Vpravo: Log-Log měřítko zachycující hierarchický rozpad C(k) ~ k^(-α).", caption_style))

    p_clust_interp = (
        "<b>Interpretace shlukovacího efektu (Hierarchická modularita):</b><br/>"
        "Shlukovací efekt popisuje, jak lokální propojenost závisí na stupni vrcholu k:<br/>"
        "1. <b>Malé uzly (stupeň k < 20):</b> Dosahují vysokého shlukování (C ≈ 0.40 - 0.50). "
        "Patří do malých semknutých lokálních komunit (např. regionální politici), kde se všichni navzájem znají.<br/>"
        "2. <b>Velké huby (stupeň k > 150):</b> Vykazují propad shlukovacího koeficientu (C < 0.10). "
        "Důvod: centrální huby (<i>Facebook</i>, <i>Barack Obama</i>, <i>The White House</i>) propojují vzájemně zcela odlišné "
        "skupiny (armádu, komerční značky, zahraniční politiky), jejichž zástupci mezi sebou žádné vazby nemají.<br/>"
        "Mocninný pokles <b>C(k) ~ k^(-0.69)</b> je empirickým důkazem <b>hierarchické organizace sítě</b>."
    )
    elements.append(Paragraph(p_clust_interp, body_style))
    elements.append(Spacer(1, 5))

    # Úvod k centralitám
    elements.append(Paragraph("5. Analýza centralit a významné autority", h1_style))
    p_cent_def = (
        "Centralita vyjadřuje strukturální význam a vliv uzlu z různých perspektiv:<br/>"
        "• <b>Degree Centrality:</b> Počet přímých sousedů (okamžitá popularita a přímý dosah).<br/>"
        "• <b>Betweenness Centrality:</b> Podíl nejkratších cest procházejících přes uzel (role klíčového mostu a informační brány).<br/>"
        "• <b>Closeness Centrality:</b> Převrácená hodnota průměrné vzdálenosti ke všem ostatním (rychlost šíření zprávy).<br/>"
        "• <b>PageRank:</b> Prestiž uzlu odvozená od toho, kolik dalších významných autorit na něj odkazuje."
    )
    elements.append(Paragraph(p_cent_def, body_style))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 4: TABULKY TOP CENTRALIT, GRAF CENTRALIT, INTERPRETACE
    # =========================================================================
    elements.append(Paragraph("Klíčové entity podle jednotlivých centralit", h1_style))

    top_deg = centralities.get('top_deg', pd.DataFrame())
    top_bc = centralities.get('top_bc', pd.DataFrame())
    top_pr = centralities.get('top_pr', pd.DataFrame())

    def make_top_subtable_raw(df, metric_name, n=5):
        rows = [["#", "Název Facebook stránky", "Kategorie", "Stupeň", metric_name]]
        for idx, row in df.head(n).iterrows():
            name = str(row['Název stránky'])
            short_name = name[:27] + "..." if len(name) > 29 else name
            score_str = f"{row['Skóre']:.5f}" if isinstance(row['Skóre'], float) else str(row['Skóre'])
            rows.append([str(row['Pořadí']), short_name, str(row['Kategorie']), str(row['Stupeň']), score_str])
        return rows

    # TOP 5 Degree
    elements.append(Paragraph("<b>TOP 5: Degree Centrality (Nejvíce přímých vazeb v síti)</b>", h2_style))
    t_d = Table(wrap_table_cells(make_top_subtable_raw(top_deg, "Degree C."), center_indices=[0, 3, 4]), colWidths=[20, 235, 95, 52, 105])
    t_d.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2b6cb0')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7fafc')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(t_d)
    elements.append(Spacer(1, 3))

    # TOP 5 Betweenness
    elements.append(Paragraph("<b>TOP 5: Betweenness Centrality (Klíčové mosty a uzly toku informací)</b>", h2_style))
    t_b = Table(wrap_table_cells(make_top_subtable_raw(top_bc, "Betweenness"), center_indices=[0, 3, 4]), colWidths=[20, 235, 95, 52, 105])
    t_b.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2ca02c')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7fafc')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(t_b)
    elements.append(Spacer(1, 3))

    # TOP 5 PageRank
    elements.append(Paragraph("<b>TOP 5: PageRank (Globální reputační autority sítě)</b>", h2_style))
    t_p = Table(wrap_table_cells(make_top_subtable_raw(top_pr, "PageRank"), center_indices=[0, 3, 4]), colWidths=[20, 235, 95, 52, 105])
    t_p.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#d62728')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7fafc')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(t_p)
    elements.append(Spacer(1, 5))

    chart_cent_path = os.path.join(output_dir, "4_distribuce_centralit.png")
    img_cent = get_proportional_image(chart_cent_path, max_w=378, max_h=270)
    if img_cent:
        elements.append(img_cent)
        elements.append(Paragraph("<b>Obrázek 3:</b> Frekvenční distribuce měr centralit (logaritmické frekvence odhalují extrémní asymetrii).", caption_style))

    p_cent_interp = (
        "<b>Interpretace výsledků:</b><br/>"
        "1. <b>Rozdíl mezi Degree a Betweenness:</b> Stránka <i>U.S. Army</i> dominuje v počtu přímých vazeb (709), ale v Betweenness "
        "se do TOP 10 nedostala. Naopak v centralitě mezilehlosti suverénně dominují oficiální stránka <b>Facebook (skóre 0.1118)</b> "
        "a profil <b>Barack Obama (0.0872)</b>. Tyto dva uzly představují nenahraditelné <b>informační mosty</b> propojující odlišné komunity.<br/>"
        "2. <b>Closeness:</b> <i>The White House</i> a <i>Facebook</i> (0.323) dosahují nejkratší průměrné vzdálenosti ke zbytku sítě."
    )
    elements.append(Paragraph(p_cent_interp, body_style))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 5: KOMUNITNÍ STRUKTURA (LOUVAIN vs LPA)
    # =========================================================================
    elements.append(Paragraph("6. Analýza komunitní struktury sítě", h1_style))
    p_comm_intro = (
        "Komunitní detekce identifikuje přirozené shluky uzlů s vysokou vnitřní a nízkou vnější hustotou vazeb. "
        "Porovnali jsme <b>dva rozdílné přístupy</b>:<br/>"
        "1. <b>Louvain algoritmus:</b> Globální víceúrovňová optimalizace modularity Q.<br/>"
        "2. <b>Label Propagation (LPA):</b> Asynchronní lokální šíření většinových popisků uzly sítě."
    )
    elements.append(Paragraph(p_comm_intro, body_style))

    louv = communities.get('louvain', {})
    lpa = communities.get('lpa', {})

    comm_raw = [
        ["Metrika komunitní struktury", "Algoritmus 1: Louvain", "Algoritmus 2: Label Propagation (LPA)", "Srovnání a zhodnocení"],
        ["Hodnota modularity (Q)", f"{louv.get('modularity', 0):.4f}", f"{lpa.get('modularity', 0):.4f}", "Louvain dosahuje mimořádně silné separace"],
        ["Počet nalezených komunit", f"{louv.get('count', 0)}", f"{lpa.get('count', 0):,}", "LPA trpí fragmentací na periférii"],
        ["Maximální velikost komunity", f"{louv.get('max_size', 0):,} uzlů", f"{lpa.get('max_size', 0):,} uzlů", "Dominantní makro-komunita vládních institucí"],
        ["Minimální velikost komunity", f"{louv.get('min_size', 0)} uzlů", f"{lpa.get('min_size', 0)} uzlů", "LPA tvoří stovky drobných párů uzlů"],
        ["Průměrná velikost komunity", f"{louv.get('avg_size', 0):.1f} uzlů", f"{lpa.get('avg_size', 0):.1f} uzlů", "Louvain generuje přirozené velké celky"],
        ["Medián velikosti komunity", f"{louv.get('median_size', 0):.1f} uzlů", f"{lpa.get('median_size', 0):.1f} uzlů", "U LPA polovina komunit čítá jen 4 a méně uzlů"]
    ]
    t_comm = Table(wrap_table_cells(comm_raw, center_indices=[1, 2]), colWidths=[120, 100, 125, 162])
    t_comm.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2b6cb0')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7fafc')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(t_comm)
    elements.append(Spacer(1, 5))

    chart_comm_path = os.path.join(output_dir, "6_distribuce_komunit.png")
    img_comm = get_proportional_image(chart_comm_path, max_w=505, max_h=175)
    if img_comm:
        elements.append(img_comm)
        elements.append(Paragraph("<b>Obrázek 4:</b> Distribuce velikostí komunit seřazených sestupně podle počtu uzlů pro Louvain a LPA.", caption_style))

    p_comm_interp = (
        "<b>Interpretace komunitní struktury:</b><br/>"
        "• <b>Vysoká modularita Louvainu (Q = 0.8074):</b> Hodnoty nad 0.7 jsou v síťové analýze považovány za <b>mimořádně vysoké</b>. "
        "Hodnota 0.81 dokazuje, že Facebook stránky jsou silně segmentovány do přirozených tematických bloků "
        "(státní správa USA, evropské instituce, zábavní televize, korporátní značky).<br/>"
        "• <b>Srovnání s LPA:</b> LPA neoptimalizuje globální modularitu, nýbrž pouze lokálně přebírá barvu sousedů. "
        "Na řídké periférii se proto rozpadá do 1 411 drobných fragmentů. Algoritmus Louvain naproti tomu poskytuje řádově stabilnější a lépe interpretovatelnou komunitní strukturu."
    )
    elements.append(Paragraph(p_comm_interp, body_style))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 6: VIZUALIZACE JÁDRA SÍTĚ A KOMUNITNÍHO PODGRAFU
    # =========================================================================
    elements.append(Paragraph("7. Vizualizace sítě: Jádro a komunity", h1_style))

    chart_hubs_path = os.path.join(output_dir, "5_vizualizace_center_hubu.png")
    img_hubs = get_proportional_image(chart_hubs_path, max_w=408, max_h=305)
    if img_hubs:
        elements.append(img_hubs)
        elements.append(Paragraph("<b>Obrázek 5:</b> Jádrová struktura sítě (TOP propojené huby). Velikost uzlu odpovídá stupni v síti, barva reprezentuje kategorii stránky (modrá = vláda/instituce, zelená = firmy, červená = politici, oranžová = televize).", caption_style))

    chart_comm_core_path = os.path.join(output_dir, "7_vizualizace_komunit.png")
    img_comm_core = get_proportional_image(chart_comm_core_path, max_w=408, max_h=305)
    if img_comm_core:
        elements.append(img_comm_core)
        elements.append(Paragraph("<b>Obrázek 6:</b> Vizualizace jádra sítě obarvená podle Louvain komunit. Uzly stejné barvy přirozeně klastrují k sobě.", caption_style))

    p_vis_note = (
        "<b>Vizuální interpretace jádra:</b> Vizualizace potvrzuje provázanost modrých institucionálních stránek "
        "(Bílý dům, armáda, NASA), na které navazují politici (Obama, Merkel). Komerční subjekty (Facebook) fungují jako vnější mosty."
    )
    elements.append(Paragraph(p_vis_note, body_style))

    elements.append(PageBreak())

    # =========================================================================
    # STRANA 7: CELÁ SÍŤ (GALAXY MAP), ZÁVĚR A SHRNUTÍ
    # =========================================================================
    elements.append(Paragraph("Makroskopická mapa celé sítě", h1_style))

    chart_whole_path = os.path.join(output_dir, "8_vizualizace_cele_site.png")
    img_whole = get_proportional_image(chart_whole_path, max_w=336, max_h=336)
    if img_whole:
        elements.append(img_whole)
        elements.append(Paragraph("<b>Obrázek 7:</b> Globální makroskopická mapa celé sítě Facebook (všech 22 470 uzlů a 170 823 hran). Zachován poměr stran 1:1. Rozmístění reprezentuje hlavní komunity Louvain.", caption_style))

    elements.append(Paragraph("8. Závěrečné shrnutí výsledků", h1_style))
    summary_text = (
        "Analýza sítě Facebook Large Page-Page Network prokázala pět klíčových zákonitostí:<br/>"
        "1. <b>Bezškálovost (Scale-Free):</b> Distribuce stupňů sleduje mocninný zákon <i>P(k) ~ k^(-2.28)</i>. "
        "Globální konektivitu zprostředkovává úzká skupina silných hubů.<br/>"
        "2. <b>Fenomén malého světa (Small-World):</b> Ačkoliv je hustota pouze 0.068 %, průměrná vzdálenost "
        "mezi dvěma stránkami je necelých 5 kroků (&lt;d&gt; = 4.93) a průměr sítě je 13.<br/>"
        "3. <b>Hierarchická modularita:</b> Průměrné shlukování &lt;CC&gt; = 0.360 je více než 530× vyšší než v náhodné síti. "
        "Závislost C(k) na k dokazuje hierarchii: malé uzly tvoří husté lokální shluky (kliky), zatímco velké huby propojují různorodé skupiny s nízkým lokálním shlukováním.<br/>"
        "4. <b>Dominance mostů v Betweenness:</b> V centralitě mezilehlosti suverénně dominují <i>Facebook</i> a <i>Barack Obama</i>, "
        "kteří fungují jako hlavní informační dálnice.<br/>"
        "5. <b>Silné komunitní členění:</b> Algoritmus Louvain dosáhl vysoké modularity <i>Q = 0.8074</i>, "
        "což potvrzuje rozpad sítě do ucelených zájmových a institucionálních bublin."
    )
    elements.append(Paragraph(summary_text, body_style))
    elements.append(Spacer(1, 4))

    callout_box = (
        "<b>Doplňkový export do Gephi:</b> Kompletní graf se všemi vypočtenými metrikami (stupně, centrality, komunity) "
        "byl exportován do souboru <code>facebook_network_full.gexf</code> v adresáři <code>output/</code> pro možnost "
        "interaktivního zkoumání v softwaru Gephi."
    )
    elements.append(Paragraph(callout_box, callout_style))

    # Sestavení PDF
    doc.build(elements, canvasmaker=NumberedCanvas)

    # Zkopírování do kořenového adresáře
    import shutil
    shutil.copyfile(pdf_path_output, pdf_path_root)

    print(f"\n[✓] FINÁLNÍ PDF REPORT ÚSPĚŠNĚ VYGENEROVÁN:")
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

    # Načtení dat z JSONu, pokud existují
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
                'top_pr': pd.DataFrame(data['top_pr'])
            },
            communities=data['communities'],
            output_dir=args.output_dir,
            login=args.login,
            author_name=args.author
        )
    else:
        print("[!] Pro plné generování nejprve spusťte MAS_projekt.py, který spočítá a uloží metriky.")
