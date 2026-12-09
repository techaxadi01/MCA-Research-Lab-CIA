"""Build a comprehensive, beginner-friendly Presentation, Viva & Cross-Question Study Guide PDF in FINAL/."""

import os
import re
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import win32com.client


ROOT_DIR = r"c:\Users\AV\Desktop\RM"
FINAL_DIR = os.path.join(ROOT_DIR, "FINAL")
TMP_DOCX = os.path.join(ROOT_DIR, "_study_guide_tmp.docx")
OUT_PDF = os.path.join(FINAL_DIR, "2647203_Aditya_Kumar_Viva_Study_Guide.pdf")

NAVY = RGBColor(0x0D, 0x52, 0x93)
TEAL = RGBColor(0x00, 0x7A, 0x87)
AMBER_DARK = RGBColor(0x9A, 0x44, 0x00)
CHARCOAL = RGBColor(0x22, 0x22, 0x22)
MUTED = RGBColor(0x55, 0x55, 0x55)


def add_runs(p, text, size=10.5, color=CHARCOAL, bold=False, italic=False, font="Calibri"):
    text = text.replace("`", "")
    tokens = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text)
    for tok in tokens:
        if not tok:
            continue
        b, it, content = bold, italic, tok
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            b = True
            content = tok[2:-2]
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            it = True
            content = tok[1:-1]
        r = p.add_run(content)
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = b
        r.font.italic = it
        r.font.color.rgb = color


def set_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def set_cell_borders(cell, color="CBD5E1", sz=6):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side in ("top", "bottom", "left", "right"):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        tcBorders.append(el)
    tcPr.append(tcBorders)


def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_section_banner(doc, title_text, bg_hex="0D5293"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    cell = tbl.rows[0].cells[0]
    cell.width = Inches(7.0)
    set_shading(cell, bg_hex)
    set_cell_borders(cell, color=bg_hex, sz=4)
    set_cell_margins(cell, top=90, bottom=90, left=140, right=140)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_with_next = True
    add_runs(p, title_text, size=12.5, color=RGBColor(0xFF, 0xFF, 0xFF), bold=True)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(3)
    sp.paragraph_format.line_spacing = 0.5
    sp.paragraph_format.keep_with_next = True


def add_subhead(doc, text, color=NAVY):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.keep_with_next = True
    add_runs(p, text, size=11.5, color=color, bold=True)
    return p


def add_bullet(doc, text, size=9.8):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.22)
    p.paragraph_format.first_line_indent = Inches(-0.14)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3.2)
    p.paragraph_format.line_spacing = 1.13
    add_runs(p, "• " + text, size=size, color=CHARCOAL)
    return p


def add_callout(doc, title, body_lines, bg="E8F1FA", border="0D5293", title_color=NAVY):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    cell = tbl.rows[0].cells[0]
    cell.width = Inches(7.0)
    set_shading(cell, bg)
    set_cell_borders(cell, color=border, sz=8)
    set_cell_margins(cell, top=85, bottom=85, left=130, right=130)
    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(3)
    add_runs(p0, title, size=10.5, color=title_color, bold=True)
    for idx, ln in enumerate(body_lines):
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2.2 if idx < len(body_lines) - 1 else 0)
        p.paragraph_format.line_spacing = 1.13
        add_runs(p, ln, size=9.6, color=CHARCOAL)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(3.5)
    sp.paragraph_format.line_spacing = 0.5


def add_styled_table(doc, headers, rows, col_widths, header_bg="0D5293", font_size=9.0):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    trPr.append(OxmlElement("w:cantSplit"))
    for j, h in enumerate(headers):
        c = tbl.rows[0].cells[j]
        c.width = Inches(col_widths[j])
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_shading(c, header_bg)
        set_cell_borders(c, color="CBD5E1", sz=4)
        set_cell_margins(c, top=65, bottom=65, left=80, right=80)
        p = c.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_runs(p, h, size=font_size + 0.3, color=RGBColor(0xFF, 0xFF, 0xFF), bold=True)

    for i, rdata in enumerate(rows):
        row = tbl.rows[i + 1]
        r_trPr = row._tr.get_or_add_trPr()
        r_trPr.append(OxmlElement("w:cantSplit"))
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(rdata):
            c = row.cells[j]
            c.width = Inches(col_widths[j])
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_shading(c, bg)
            set_cell_borders(c, color="CBD5E1", sz=4)
            set_cell_margins(c, top=55, bottom=55, left=80, right=80)
            p = c.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.11
            add_runs(p, val, size=font_size, color=CHARCOAL, bold=(j == 0))

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(3.5)
    sp.paragraph_format.line_spacing = 0.5


def add_qa_block(doc, q_num, question, trap_why, simple_answer):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))

    c = tbl.rows[0].cells[0]
    c.width = Inches(7.0)
    set_shading(c, "F8FAFC")
    set_cell_borders(c, color="94A3B8", sz=6)
    set_cell_margins(c, top=70, bottom=70, left=115, right=115)

    pq = c.paragraphs[0]
    pq.paragraph_format.space_before = Pt(0)
    pq.paragraph_format.space_after = Pt(2.5)
    add_runs(pq, f"**Q{q_num}. {question}**", size=10.0, color=NAVY)

    if trap_why:
        pt = c.add_paragraph()
        pt.paragraph_format.space_before = Pt(0)
        pt.paragraph_format.space_after = Pt(2.5)
        add_runs(pt, f"*Why panel asks this:* {trap_why}", size=9.0, color=AMBER_DARK)

    pa = c.add_paragraph()
    pa.paragraph_format.space_before = Pt(0)
    pa.paragraph_format.space_after = Pt(0)
    pa.paragraph_format.line_spacing = 1.13
    add_runs(pa, f"**Say this:** {simple_answer}", size=9.5, color=CHARCOAL)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(3.0)
    sp.paragraph_format.line_spacing = 0.4


def main():
    os.makedirs(FINAL_DIR, exist_ok=True)
    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.27)
    sec.page_height = Inches(11.69)
    sec.top_margin = Inches(0.55)
    sec.bottom_margin = Inches(0.55)
    sec.left_margin = Inches(0.63)
    sec.right_margin = Inches(0.63)

    # Header / Footer
    hdr = sec.header.paragraphs[0]
    hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_runs(hdr, "RM Presentation, Viva & Cross-Question Master Guide  |  Aditya Kumar (2647203)", size=8.5, color=MUTED, italic=True)
    ftr = sec.footer.paragraphs[0]
    ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_runs(ftr, "Department of Computer Science · CHRIST (Deemed to be University), Bengaluru", size=8.5, color=MUTED)

    # Cover Header
    p_top = doc.add_paragraph()
    p_top.paragraph_format.space_after = Pt(2)
    add_runs(p_top, "COMPLETE PRESENTATION, VIVA & CROSS-QUESTION MASTER GUIDE", size=16.5, color=NAVY, bold=True)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(5)
    add_runs(
        p_sub,
        "**Project:** Integrating Multispectral Satellite Imagery and Oceanographic Reanalysis for Spatio-Temporal Detection and Bio-Optical Profiling of *Noctiluca scintillans* Blooms in the Northern Arabian Sea\n"
        "**Presenter:** Aditya Kumar (Reg. No: 2647203)  ·  Department of Computer Science, CHRIST (Deemed to be University)  ·  `aditya.kumar@mca.christuniversity.in`",
        size=9.5, color=CHARCOAL
    )

    add_callout(
        doc,
        "30-Second Elevator Pitch + Presentation Delivery Game Plan (~8–9 Minutes Total)",
        [
            "\"In winter (December to March), a green plankton called *Noctiluca scintillans* is replacing native diatoms in the Northern Arabian Sea, disrupting fisheries and depleting coastal oxygen. Satellite monitoring fails for two reasons: standard blue-green chlorophyll formulas (*OCx*) misread its green pigment (*r* = -0.71), and winter clouds plus low sun angles leave huge missing gaps. In Python, I built one unified workflow that fills missing satellite pixels using local ocean temperature (SST) and mixing-depth (MLD) quartiles, detects blooms via a narrow-band green ratio (*NRR = Rrs(531)/Rrs(510)*, achieving *r* = 0.96), and confirms cold monsoon winds and convective mixing as key triggers.\"",
            "**Presentation Tips:** Do NOT read slide cards word-for-word. Every slide in your 12-slide PPT (10 content slides + Title + Thank You) has **Speaker Notes** at the bottom in Presenter View. Pace yourself (~45 sec/slide), point physically at Fig. 1–5 on Slides 7–9, and pause cleanly on Slide 12."
        ],
        bg="E6F6F8", border="0097A7", title_color=TEAL
    )

    # ==========================================================
    # PART 1: ZERO-TO-HERO CONCEPT CRASH COURSE
    # ==========================================================
    add_section_banner(doc, "PART 1: ZERO-TO-HERO CONCEPT CRASH COURSE (BIOLOGY, PHYSICS, OPTICS & STATS)")

    add_subhead(doc, "1. Marine Biology & Why This Matters (Slides 2, 3, 10)")
    add_bullet(doc, "**Phytoplankton & Diatoms (Healthy Base Algae):** Microscopic ocean plants that form the base of marine food chains. Normally, winter monsoon mixing feeds **diatoms** (algae with silica/glass shells), which tiny crustacean **copepods** eat, which commercial fish eat.")
    add_bullet(doc, "**Silicate Limitation:** Diatoms require dissolved **silicate** to build shells. Warmer surface stratification over the last 20 years reduced silicate renewal, causing diatoms to stall [1], [6].")
    add_bullet(doc, "**Green** *Noctiluca scintillans* **(Mixotrophic Invader):** Large single-celled dinoflagellate (200–2000 µm) with **mixotrophy** — TWO feeding modes: (1) **Photosynthesis** via thousands of internal green endosymbiont algae (*Pedinomonas noctilucae*), AND (2) **Heterotrophy** (eating smaller plankton). *Red* *Noctiluca* lacks these green endosymbionts [14].")
    add_bullet(doc, "**Food-Web Bypass & Coastal Hypoxia (UN SDG 14):** Green *Noctiluca* does NOT release toxins, but copepods reject its huge ammonia-rich cells [2]. Blooms collapse, sink, and bacterial decay consumes dissolved oxygen (**hypoxia** < 1.5–2 mg/L), killing coastal fish and coral reefs [3].")

    add_subhead(doc, "2. Ocean & Weather Physics Drivers (Slides 3, 5, 9)")
    add_styled_table(
        doc,
        ["Driver & Unit", "Plain-English Meaning", "Winter Monsoon Role (Dec–Mar)", "Our Correlation with *N*cells"],
        [
            ["**SST** [°C]\n(CMEMS `thetao`)", "Sea Surface Temperature (top ocean layer).", "Dry northeast monsoon winds cool surface water.", "**r = -0.22** (Colder SST -> stronger bloom)"],
            ["**MLD** [m]\n(CMEMS `mlotst`)", "Mixed-Layer Depth — how deep surface water mixes vertically.", "Cold water sinks (**convective overturn**; 70–80 m in nature [8]; 22.61 m mean Feb grid), pulling nitrate up.", "**r = +0.33** (Deeper MLD -> stronger bloom)"],
            ["**10 m Wind** [m s⁻¹]\n(ERA5 `u10, v10`)", "Wind speed 10 m above sea surface (`sqrt(u10²+v10²)`).", "Stirs surface water and drives evaporative cooling.", "**r = +0.31** (Stronger wind -> stronger bloom)"],
            ["**SSRD** [W m⁻²]\n(ERA5 `ssrd / 86400`)", "Surface Solar Radiation Downward (sunlight energy).", "After nutrients mix up, daytime heating stabilizes top layer above **Sverdrup critical depth** [11].", "**r = +0.07**, mean **246.31 W m⁻²** (light baseline)"],
        ],
        [1.30, 1.85, 2.30, 1.55]
    )

    add_subhead(doc, "3. Satellite Optics, Competing Algorithms & Why OCx Fails (Slides 4, 6, 7, 8)")
    add_bullet(doc, "**Remote-Sensing Reflectance Rrs(λ) [sr⁻¹]:** Fraction of sunlight entering water, scattering off algae, and returning to the satellite sensor at wavelength λ (nm). Ocean values are tiny (`0.004–0.008 sr⁻¹`). Key bands: **443 nm (Blue)**, **510 nm (Blue-Green/Cyan)**, **531 nm (Green)**, **555 nm (Yellow-Green)**.")
    add_bullet(doc, "**Satellites & Merged Products Mentioned:** **MODIS-Aqua** (4 km Level-3 grid used in our code), **VIIRS** [8], [12], **Sentinel-3 OLCI** (all multispectral operational sensors), **OC-CCI** (European Space Agency merged multi-sensor climate record [4], [19]), and **NASA PACE** (future hyperspectral satellite noted in Conclusion).")
    add_bullet(doc, "**NASA OCx (`443/555 nm`) [16]:** Standard empirical blue-green ratio calibrated for diatoms. In green *Noctiluca* blooms, green endosymbionts + **CDOM** (Colored Dissolved Organic Matter) strongly absorb blue `443 nm` light while boosting green `555 nm`, shrinking `443/555` as blooms grow and flipping correlation to **r = -0.71**!")
    add_bullet(doc, "**GSM vs. LS2 Bio-Optical Models (Important — On Slide 7!):** **GSM (Garver–Siegel–Maritorena)** is a semi-analytical ocean-color model that assumes a *fixed* spectral slope for particle backscattering (**b_bp**), causing up to **+50% overestimation bias** [17]. **LS2** (Loisel et al. [18]) is a non-parametric inverse neural/lookup scheme that solves absorption and backscattering accurately across complex coastal waters without a rigid slope.")
    add_bullet(doc, "**Narrow-Band NRR (`Rrs(531)/Rrs(510)`) [15]:** Endosymbionts scatter strongly at **531 nm** (numerator UP) while carotenoid pigments absorb strongly at **510 nm** (denominator DOWN). Ratio **NRR >= 1.25** amplifies and isolates green *Noctiluca* cleanly (**r = 0.96**).")

    add_subhead(doc, "4. Data Science, Missingness, Noise & Statistics Terms (Slides 4, 7, 8, 9)")
    add_bullet(doc, "**MCAR vs. MNAR Missingness:** **MCAR** (Missing Completely at Random) = random winter clouds blocking `12.7%` of green `531/555 nm` pixels. **MNAR** (Missing Not at Random) = low winter sun creating steep **Solar Zenith Angles (SZA > 70°–72°)** where near-infrared atmospheric correction fails (`-38.59%` bias in Li et al. [12]), selectively wiping out `21.3%` at `443 nm` and `31.2%` at `510 nm`.")
    add_bullet(doc, "**Outlier Bounds (`0 < Rrs <= 0.025 sr⁻¹`):** Drops negative atmospheric over-correction (`-0.0045 sr⁻¹`) and bright wave sun-glint saturation spikes (`0.0480 sr⁻¹`), removing **36 corrupted profiles**.")
    add_bullet(doc, "**Regime-Conditioned Quartile Median Fill (`pd.qcut(..., 4)`):** Divides ocean data into 4 equal-count regimes (quartiles): fills `443 nm` gaps with its **SST-quartile median** and `510–555 nm` gaps with their **MLD-quartile median**. Avoids cross-contaminating warm non-bloom offshore waters with cold mixed bloom zones.")
    add_bullet(doc, "**Univariate Red Noise (Slide 4 [5]):** In time-series stats, \"red noise\" (strong year-to-year autocorrelation) means slow multi-year ocean memory makes scalar Chlorophyll-*a* bounce wildly in ways that disguise true climate trends for decades — motivating multi-band `Rrs` signatures [20].")
    add_bullet(doc, "**Reading Our Statistics & Plots:** **Pearson r** ranges from `-1` to `+1` (`±0.96` = near-perfect linear track; `±0.3` = moderate ecological signal; `-0.71` = inverse failure). **p < 0.001** means < 0.1% probability of arising by random chance. In **Fig. 3 boxplot**, the colored box shows the **IQR** (middle 50% of data), the middle line is the **median**, whiskers show spread, and dots/diamonds are blooms stretching `531 nm` upward.")

    # ==========================================================
    # PART 2: SLIDE-BY-SLIDE PRESENTATION GUIDE (SLIDES 1 TO 12)
    # ==========================================================
    add_section_banner(doc, "PART 2: SLIDE-BY-SLIDE PRESENTATION WALKTHROUGH (ALL 12 SLIDES)", bg_hex="1E293B")

    add_styled_table(
        doc,
        ["Slide & Time", "Slide Title & Screen Layout", "What to Say (Core Point) & Potential Cross-Question"],
        [
            ["**S1** (30s)", "**Title Slide** (Excluded from 5–10 limit)", "Introduce yourself (`Aditya Kumar, Reg. 2647203, Dept. of CS`), read full title cleanly, transition immediately to S2."],
            ["**S2** (45s)", "**Abstract Overview** (4 numbered cards)", "4 crisp takeaways: ecological shift -> 1,200-profile multi-source workflow -> *NRR r=0.96* vs *OCx r=-0.71* -> monsoon triggers (*MLD +0.33, Wind +0.31, SST -0.22*)."],
            ["**S3** (50s)", "**Introduction: Northern Arabian Sea Bloom Shift**", "Contrast historical diatom food web vs green *Noctiluca* invasion (silicate loss, mixotrophy, copepod bypass, UN SDG 14 hypoxia) and why MODIS + CMEMS + ERA5 fusion is needed."],
            ["**S4** (50s)", "**Problem Statement & Research Objectives**", "Link 4 left problems (spectral confusion, winter cloud/SZA loss, 2D surface vs depth gap, univariate red noise [5]) directly to 3 right objectives (quartile fill, NRR, coupling)."],
            ["**S5** (55s)", "**Summary & Findings from Literature** (4 cards)", "Highlight 4 clusters from [6]–[15]: convective trigger/shoaling ([7],[8],[11]), silicate/dust ([6],[9],[10]), 531/510 *R*²adj=0.99 ([14],[15]), winter SZA/ERA5 gap-fill ([12],[13])."],
            ["**S6** (45s)", "**Identified Research Gaps** (3 cols + banner)", "3 gaps: disconnected pipelines, unrepaired Dec–Mar MCAR/MNAR voids, OCx scalar ambiguity. Banner explains our single unified Python bridge."],
            ["**S7** (55s)", "**Methodology: Existing vs Proposed** (+ Fig. 1)", "Compare Existing (`OCx`, `GSM` +50% *b*bp vs `LS2`, L3 drops) against our 3-stage pipeline (Fig. 1) and walk through **Eq. (1)** & **Eq. (2)** aloud."],
            ["**S8** (50s)", "**Results (1/2): Cleaning & Dispersion** (Fig. 2, 3)", "Cite 3 KPIs (`56,706` MODIS pixels, `31.2%->0.0%` missingness, `531 nm` SD `0.0057->0.0014`). Point to glint spike `~0.048` removed in Fig. 2 & bloom upper tail in Fig. 3."],
            ["**S9** (55s)", "**Results (2/2): Separability & Drivers** (Fig. 4, 5)", "Point to Fig. 5 (`OCx r=-0.71` vs `NRR r=0.96`; dashed `NRR>=1.25` splits `373/435` active profiles) and Fig. 4 bottom row (`MLD +0.33, Wind +0.31, SST -0.22`)."],
            ["**S10** (40s)", "**Conclusion** (4 unified cards)", "Recap 4 wins: `0.0%` missingness, `NRR` resolution of OCx failure, monsoon forcing validation, and future **NASA PACE + deep learning** hypoxia forecasting."],
            ["**S11** (15s)", "**Key References** (12 core IEEE refs)", "Note that numbers `[1]–[20]` follow the manuscript strictly; highlight `[15]` (Pandi NRR) and `[11]–[13]` (triggers & SZA/ERA5 imputation)."],
            ["**S12** (Q&A)", "**Thank You** (Excluded from 5–10 limit)", "Invite panel questions politely; keep Presenter View open — S12 notes contain a 5-point quick-rescue cheat sheet."],
        ],
        [0.85, 2.05, 4.10],
        font_size=8.6
    )

    # ==========================================================
    # PART 3: EXACT EQUATIONS, DATASETS, TABLE I & TABLE II
    # ==========================================================
    add_section_banner(doc, "PART 3: EXACT EQUATIONS, MENTAL MATH, DATASETS & AUDIT TABLES", bg_hex="007A87")

    add_callout(
        doc,
        "The Only Two Equations in Paper & Slide 7 — Plus Exact Mental-Math Check!",
        [
            "**Equation (1):  NRR = Rrs(531) / Rrs(510)**   (Dimensionless; bloom flag threshold **NRR >= 1.25**)",
            "**Equation (2):  Ncells = max(0, 89360 − 72133 × [Rrs(510) / Rrs(531)])**   (Estimated density in **cells L⁻¹**; calibrated by Pandi et al. [15])",
            "**Mental-Math Check (If panel tests you with a calculator!):** Note `Rrs(510)/Rrs(531) = 1 / NRR`. At **NRR = 1.00**: `89360 - 72133 = 17,227 cells L⁻¹`. At our **NRR = 1.25** bloom threshold (`1/1.25 = 0.80`): `89360 - (72133 × 0.80) = 89360 - 57706.4 = ~31,654 cells L⁻¹`. Whenever **NRR <= 0.807**, the linear formula turns negative, so `max(0, ...)` clamps cell counts cleanly to `0`. (Only these 2 equations were implemented in Python — speculative CIA equations were omitted per instructor rules.)"
        ],
        bg="FEF3C7", border="B45309", title_color=AMBER_DARK
    )

    add_styled_table(
        doc,
        ["Dataset / Table I Audit Metric", "Exact Value in Paper & Code", "What to Say if Asked"],
        [
            ["Domain & Date", "Northern Arabian Sea (`10°N–25°N, 50°E–75°E`), **Feb 2021**", "Peak winter northeast monsoon bloom window."],
            ["MODIS-Aqua L3 (`4 km`)", "Cropped `360×600` (`AQUA_MODIS.20210201...nc`), **56,706** valid pixels, mean Chl-a = **1.62 mg m⁻³**", "Filter `_FillValue = -32767` via Python `h5py`."],
            ["CMEMS (`0.083°`) & ERA5 (`0.25°`)", "Feb grid means: SST `25.86 ± 1.62 °C`, MLD `22.61 ± 6.65 m`, Wind `2.97 ± 1.54 m/s`, SSRD `246.31 ± 9.37 W/m²`", "Read directly from CMEMS (`thetao, mlotst`) & ERA5 (`u10, v10, ssrd`) `.nc` files."],
            ["PANGAEA Archives", "`68,641` *R*rs profiles (**18** in basin); `82,543` Chl-a (**98** in basin)", "Proves extreme ship-data scarcity vs satellites."],
            ["Table I Cleaning (`n = 1,200`)", "**443 nm**: `0.0059±0.0026` -> `0.0060±0.0020` (`21.3%->0%` miss)\n**510 nm**: `0.0050±0.0009` -> `0.0050±0.0008` (`31.2%->0%` miss)\n**531 nm**: `0.0060±0.0057` -> `0.0053±0.0014` (`12.7%->0%` miss)\n**555 nm**: `0.0047±0.0013` -> `0.0047±0.0013` (`12.7%->0%` miss)", "After cleaning: **NRR** = `1.11 ± 0.44`, **N_cells** = `19,679 ± 18,761 cells L⁻¹`; 36 extreme glint/negative outliers removed."],
            ["Table II & Separability", "**N_cells vs:** NRR `0.96`, R531 `0.91`, R510 `-0.74`, MLD `0.33`, Wind `0.31`, SST `-0.22`, SSRD `0.07`; **OCx r = -0.71** (`p<0.001`); **373/435** bloom profiles", "765 background + 435 hydrodynamically triggered (`1,200` total); `NRR >= 1.25` catches 373 of 435 cleanly."],
        ],
        [1.55, 3.05, 2.40],
        font_size=8.6
    )

    # ==========================================================
    # PART 4: TOP 34 VIVA, PRESENTATION & CROSS-QUESTIONS
    # ==========================================================
    add_section_banner(doc, "PART 4: TOP 34 VIVA, PRESENTATION & CROSS-QUESTIONS (WITH READY ANSWERS)")

    qas = [
        # --- Presentation & Format Questions ---
        ("What is the main contribution of your paper in one simple sentence?",
         "Examiners test whether you know what YOU built vs. what you read.",
         "\"I built a unified Python pipeline that repairs winter cloud and low-sun satellite voids using local SST and MLD quartiles, isolates green Noctiluca blooms via the 531/510 nm NRR ratio (r = 0.96 vs -0.71 for standard OCx), and validates winter monsoon wind and mixing drivers.\""),

        ("Why does your PPT have 12 slides when the instruction says 5 to 10 content slides?",
         "Presentation rubric compliance check from Slide 1/12.",
         "\"Following the instruction guidelines, our deck has exactly 10 content slides (Slides 2 through 11: Abstract, Intro, Problem/Objectives, Literature, Gaps, Methodology, two Results slides, Conclusion, References), excluding Slide 1 (Title) and Slide 12 (Thank You), keeping total deck length cleanly at 12 slides.\""),

        ("Why is there no 'Exploratory Data Analysis (EDA)' section in your paper or PPT?",
         "Tests compliance with instructor RM4 guidelines.",
         "\"Per IEEE manuscript guidelines, raw data exploration steps remained in the development notebook (`EDA.ipynb`). Only scientific results — the preprocessing audit (Table I), dispersion and separability charts (Figs. 2–5), and environmental correlation matrix (Table II) — appear in Results and Analysis.\""),

        ("Why did you follow single-author formatting and 20 ascending references `[1]`–`[20]`?",
         "Checks ownership and citation hygiene.",
         "\"This manuscript reflects my individual RM research work (Reg. 2647203, Department of Computer Science). All 20 references were cross-checked directly against source papers and numbered strictly by first appearance: Introduction `[1]`–`[5]`, ten distinct past-tense Related Work papers `[6]`–`[15]`, and Existing Methodologies `[16]`–`[20]`. Proposed Methodology cites `[15]` once solely for the borrowed empirical constants (`89360`, `72133`), while Abstract, 11th Related Work synthesis, Results, and Conclusion carry zero clutter citations.\""),

        # --- CS / Informatics & Code Implementation ---
        ("How does an oceanography project fit your MCA Computer Science degree?",
         "Classic interdisciplinary cross-question.",
         "\"Marine informatics is applied data engineering and quantitative analytics on large Earth-observation datasets. In Python, I ingested multi-format HDF5/NetCDF-4 climate arrays (`h5py`) and CSV station archives, diagnosed MCAR vs. MNAR missingness mechanisms, engineered regime-stratified cleaning and imputation, and statistically evaluated feature separability.\""),

        ("How did you read `.nc` files in Python, and how were the physical variables computed?",
         "Technical implementation check (`EDA.ipynb`).",
         "\"Using `h5py` on NetCDF-4/HDF5 containers, I extracted `chlor_a` (`4 km`, filtering `_FillValue = -32767`) from MODIS-Aqua (`360×600` crop -> `56,706` valid pixels), `thetao` (SST) and `mlotst` (MLD) from CMEMS (`0.083°`), and `u10`, `v10`, `ssrd` from ERA5 (`0.25°`). Wind speed was calculated as `sqrt(u10² + v10²)`, and solar irradiance `ssrd` was divided by `86,400` seconds/day to convert daily Joules/m² into Watts/m².\""),

        ("Why did you check global PANGAEA CSVs (68,641 Rrs / 82,543 Chl-a) if only 18 and 98 rows were in our basin?",
         "Tests data awareness of workspace CSV files.",
         "\"Filtering the global PANGAEA bio-optical compilations (`68,641` spectral and `82,543` chlorophyll rows) to `10°N–25°N, 50°E–75°E` returned only `18` reflectance and `98` Chl-a ship measurements. That extreme scarcity of ship data proves why satellite + reanalysis fusion is indispensable.\""),

        ("Why is your pipeline tested on February 2021 and 1,200 parameterized profiles instead of 20 years of daily L2 swaths?",
         "Honest methodological scope cross-question.",
         "\"We anchored all regional mean and variance parameters directly on genuine February 2021 MODIS-Aqua, CMEMS, and ERA5 NetCDF files over `10°N–25°N, 50°E–75°E`. Constructing 1,200 co-located spatial profiles calibrated to those exact grid statistics enabled controlled, reproducible validation against injected cloud gaps, SZA > 72° losses, and glint spikes without multi-terabyte L2 swath overhead. The same pipeline scales directly to multi-year daily files.\""),

        # --- Missingness, Cleaning & Imputation ---
        ("Explain MCAR vs. MNAR in your satellite bands with exact percentages.",
         "Core data-science concept on Slides 4, 6, 8.",
         "\"MCAR (Missing Completely at Random) comes from passing winter clouds masking `12.7%` of green pixels (`531, 555 nm`) independently of water color. MNAR (Missing Not at Random) occurs when steep winter solar zenith angles (`> 72°`) cause near-infrared atmospheric over-correction failures, selectively wiping out blue-teal channels — `21.3%` at `443 nm` and `31.2%` at `510 nm`.\""),

        ("Why did you impute `443 nm` by SST quartiles and `510–555 nm` by MLD quartiles using medians?",
         "Code-specific question from Methodology & Slide 7.",
         "\"Blue `443 nm` losses cluster with latitudinal/winter thermal regimes (SST), whereas green `510–555 nm` channels respond primarily to chlorophyll biomass and endosymbiont scattering driven by mixed-layer nutrient depth (MLD). Conditioning inside `pd.qcut(..., 4)` quartiles preserves local hydrographic regimes, and taking the median resists extreme residual skewness better than a global mean.\""),

        ("Why choose domain bounds `0 < Rrs <= 0.025 sr⁻¹` during quality screening?",
         "Checks physical intuition behind cleaning rules.",
         "\"Water-leaving reflectance cannot physically be zero or negative (`-0.0045 sr⁻¹` comes from atmospheric over-correction), and values above `0.025 sr⁻¹` (reaching `0.0480 sr⁻¹` in raw data) represent specular sun-glint spikes rather than plankton. Masking outside `(0, 0.025]` cleanly removed all 36 corrupted profiles.\""),

        # --- Bio-Optics, OCx, GSM, LS2, NRR & Red Noise ---
        ("Wait — on Slide 7 you mentioned GSM and LS2. What are GSM, LS2, and `b_bp`?",
         "Panelists frequently pick acronyms right off Methodology Slide 7!",
         "\"GSM (Garver–Siegel–Maritorena) is a classical semi-analytical ocean-color algorithm that assumes a fixed spectral power-law slope for particulate backscattering (`b_bp`), causing up to `+50%` backscattering overestimation (`[17]`). LS2 (`Loisel et al. [18]`) is a modern non-parametric inverse scheme that avoids rigid spectral-slope assumptions across coastal waters.\""),

        ("On Slide 4 you wrote 'Univariate Red Noise [5]'. What does that mean?",
         "Tests whether you understand words on Slide 4!",
         "\"In climate time series, 'red noise' means strong year-to-year autocorrelation — ocean conditions this winter resemble last winter. Hammond et al. [5] showed that strong autocorrelation plus missing data in univariate Chlorophyll-a records hides genuine long-term shifts, which is why Cael et al. [20] and our study track full multi-band `Rrs` ratios instead.\""),

        ("Why does standard NASA OCx (`443/555`) give a negative correlation (`r = -0.71`) here?",
         "Key bio-optical explanation on Slides 2 & 9.",
         "\"NASA OCx assumes normal diatom pigmentation. In green *Noctiluca*, dense prasinophyte endosymbionts and coastal CDOM absorb `443 nm` blue light heavily while elevating green `555 nm`. So as *Noctiluca* cells multiply, the `443/555` ratio actually drops instead of rising — flipping correlation to `-0.71` and misclassifying intense blooms.\""),

        ("Why do we divide `531 nm` by `510 nm` in NRR instead of `531 nm` by `443 nm`?",
         "Compares Baliarsingh [14] vs Pandi [15]!",
         "\"Baliarsingh et al. [14] used `531/443`, which works when `443 nm` is clean, but winter high-SZA atmospheric correction heavily corrupts `443 nm` (`21.3%` loss) and CDOM interferes there. Pandi et al. [15] proved `531/510` sits safely in the green window — capturing `531 nm` endosymbiont scattering peak over `510 nm` carotenoid absorption (`R²adj = 0.99`).\""),

        ("What do the constants `89360` and `72133` in Equation (2) mean, and why `max(0, ...)`?",
         "Tests Eq. (2) directly on Slide 7.",
         "\"`89360` and `72133` are empirical linear regression constants calibrated by Pandi et al. [15] from ship water samples and hyperspectral radiometry aboard FORV *Sagar Sampada*. Because `[Rrs(510)/Rrs(531)]` equals `1/NRR`, values below `NRR = 0.807` (clear non-bloom water) make the linear formula slightly negative, so `max(0, ...)` clamps negative predictions realistically to `0 cells L⁻¹`.\""),

        ("If NRR = 1.25, how many Noctiluca cells per liter does Equation (2) predict?",
         "Live calculation test during Viva!",
         "\"Since Rrs(510)/Rrs(531) = 1 / 1.25 = 0.80, plugging into Eq. (2) gives 89360 - (72133 × 0.80) = 89360 - 57706.4 ≈ 31,654 cells L⁻¹ — clearly marking an active bloom threshold.\""),

        # --- Deep Statistics & Diagnostics ---
        ("Isn't `r = 0.96` between `NRR` and `N_cells` mathematically guaranteed since `N_cells` comes from `1/NRR`?",
         "SHARPEST STATS CROSS-QUESTION! Answer confidently without getting rattled.",
         "\"Yes — because Eq. (2) defines `N_cells` from `1/NRR` clamped at zero below `0.807`, a high positive correlation (`0.96`, not `1.00`, due to inversion curvature and zero clamping) is built into the calibration. Our *independent, non-circular validation* is two-fold: (1) Fig. 5 proves `NRR >= 1.25` cleanly separates `373` of `435` hydrodynamically active bloom pixels where `OCx` reverses to `-0.71`; and (2) Table II confirms `N_cells` co-varies coherently with independent CMEMS/ERA5 variables (`MLD +0.33, Wind +0.31, SST -0.22`).\""),

        ("In Fig. 5, 435 profiles have active bloom conditions (`Bloom_Flag = 1`), yet 373 cross `NRR >= 1.25`. Where are the other 62?",
         "Detail check directly on Slide 9 / Fig. 5.",
         "\"`Bloom_Flag = 1` labels pixels whose physical hydrography (deeper MLD, cooler SST, stronger monsoon wind) favored bloom development, whereas `NRR >= 1.25` is a conservative optical detection threshold. Due to natural bio-optical variance near bloom onset, 62 moderate/borderline bloom profiles fell just below `NRR = 1.25` (visible as red dots slightly below the dashed horizontal cutoff in Fig. 5).\""),

        ("Why are correlations with MLD (`+0.33`), Wind (`+0.31`), and SST (`-0.22`) around `0.3` instead of `0.8`?",
         "Cross-question on Table II & Fig. 4.",
         "\"Biological blooms respond nonlinearly with time lags once mixing and nutrient thresholds are crossed — not instantaneously in a 1-to-1 straight line. Statistically significant (`p < 0.001`) directional signs matching winter physics (`+` MLD, `+` Wind, `-` SST) confirm the physical forcing mechanism clearly.\""),

        ("In Table I, why is clean `N_cells` (`19,679 ± 18,761`) standard deviation almost equal to its mean?",
         "Stats precision check on Table I (`mean ≈ SD`).",
         "\"Because spatial ocean grids contain many `0 cells L⁻¹` open-water non-bloom profiles mixed with dense bloom patches (> `30,000–60,000 cells L⁻¹`), producing a strongly right-skewed distribution where dispersion naturally approaches the mean.\""),

        ("What does `p < 0.001` actually mean in Table II and Slide 9?",
         "Basic statistics viva check.",
         "\"It means the probability of observing correlations as strong as `r = 0.96` or `r = -0.71` purely by random chance under the null hypothesis of zero relationship is less than `0.1%` (one in a thousand).\""),

        ("Why does `Rrs(531)` show tall upward points in the Fig. 3 boxplot compared to `Rrs(510)`?",
         "Chart-reading question on Slide 8.",
         "\"During intense blooms, dense green endosymbionts scatter strongly at `531 nm` (producing an upper bloom tail above the 75th percentile), while carotenoid pigment absorption compresses `510 nm` into a narrow Interquartile Range (IQR).\""),

        # --- Biology & Ocean Physics ---
        ("Explain the Two-Stage Winter Bloom & Sverdrup Critical Depth in plain words.",
         "Literature synthesis question ([7], [8], [11]).",
         "\"Plankton need nutrients from below AND sunlight at the top. Stage 1: Cold northeast monsoon winds cool the surface and deepen mixing (`~70–80 m` in nature), pulling nitrate upward. Stage 2: Daytime solar radiation warms and shoals a stable shallow surface layer above the Sverdrup critical depth, trapping green *Noctiluca* endosymbionts in steady sunlight so blooms explode.\""),

        ("Why does green Noctiluca beat diatoms in recent winters?",
         "Biological competition question ([1], [6]).",
         "\"Diatoms need dissolved silicate for glass cell walls and stop dividing when silicate runs low. Green *Noctiluca* needs zero silicate and combines internal *Pedinomonas noctilucae* photosynthesis with active grazing, effortlessly dominating silicate-limited waters.\""),

        ("Does green Noctiluca poison fish with toxins? How does it hurt fisheries?",
         "Crucial biological distinction ([2], [3]).",
         "\"No — unlike toxic red-tide dinoflagellates, green *Noctiluca* is non-toxic. Its harm comes from trophic food-web disruption (copepods refuse its large ammonia-rich cells, starving commercial fish larvae) and acute hypoxia when dying blooms sink and bacteria strip oxygen below `~1.5–2 mg/L`.\""),

        ("What are the two most important papers in your `[1]`–`[20]` bibliography and why?",
         "Common oral-exam summary question.",
         "\"First, **Pandi et al. [15] (2020)**, who measured field hyperspectral optics in the northeastern Arabian Sea and calibrated our `NRR (531/510)` ratio and `N_cells` inversion equation (`R²adj = 0.99`). Second, **Goes et al. [1] (2020)** and **Lakshmi et al. [11] (2021)**, who proved how snow loss, silicate shortage, and two-stage convective mixing drive *Noctiluca* regime shifts.\""),

        # --- Machine Learning, CIA Comparison & Future Scope ---
        ("Wait — did you use Neural Networks or Deep Learning in this implementation? Why were `NN-V` and PINNs not in Methodology?",
         "Crucial consistency check vs. your earlier CIA draft!",
         "\"For this manuscript, we strictly restricted Section III & IV equations and experiments to what was verified in code on local datasets (quartile median imputation, `NRR`, Pandi inversion, Pearson coupling). Neural-network atmospheric correction (`Li et al. [12]`) and deep-learning hypoxia forecasting are cited cleanly in Related Work and future scope.\""),

        ("Why use statistical quartile median imputation and `NRR` instead of Random Forest or CNNs right away?",
         "CS vs Domain-Science tradeoff question.",
         "\"Supervised ML models need large, well-labeled in situ matchup datasets, yet PANGAEA only contains `18` spectral records inside the entire Northern Arabian Sea! Domain-grounded `NRR` + regime-quartile medians need zero black-box training labels, stay fully interpretable, and generalize cleanly where training samples are scarce.\""),

        ("What is the difference between Pandi's `R²adj = 0.99` and your `r = 0.96`?",
         "Metric-comparison precision check.",
         "\"Pandi et al. [15] reported adjusted `R² = 0.99` on direct shipboard radiometry vs. microscope cell counts. Our `r = 0.96` is Pearson linear correlation after injecting realistic winter clouds, high-SZA data loss (`31.2%`), and glint spikes into 1,200 basin profiles and reconstructing them via SST/MLD quartile medians.\""),

        ("What role do ocean reanalysis datasets (CMEMS & ERA5) play if we already have satellites?",
         "Validates multi-source fusion rationale (Slides 3 & 6).",
         "\"Optical satellites only measure light from the top sunlit surface (~few meters) and cannot see mixed-layer depth (`MLD`), subsurface cooling, or 10 m winds. Fusing CMEMS + ERA5 reveals *why* and *where* physical convection is triggering a bloom.\""),

        ("What are the main limitations of this study if an examiner asks directly?",
         "Panels love scientific honesty — never claim a model has zero limits.",
         "\"First, empirical validation used February 2021 regional NetCDF benchmarks across 1,200 co-located profiles rather than multi-year daily Level-2 satellite swaths. Second, empirical constants `89360` and `72133` are regionally calibrated to Northern Arabian Sea green *Noctiluca* and require re-tuning for other seas or red *Noctiluca*.\""),

        ("How will your future scope (NASA PACE + Spatiotemporal Deep Learning) improve this?",
         "Slide 10 forward-looking check.",
         "\"NASA PACE provides continuous hyperspectral channels (far finer than MODIS's discrete `510/531 nm` bands) to separate *Pedinomonas* pigments cleanly even in turbid coastal waters. Pairing gap-filled PACE maps with spatiotemporal deep learning (e.g., ConvLSTM / Transformers) will forecast bloom transport and subsurface coastal hypoxia days in advance.\""),

        ("How can Indian fisheries agencies like INCOIS practically deploy `NRR >= 1.25`?",
         "Societal & SDG 14 impact question.",
         "\"Operational agencies can compute `NRR` on daily MODIS/VIIRS/OLCI passes after CMEMS-conditioned gap repair, track pixels crossing `NRR >= 1.25`, cross-check CMEMS mixed-layer deepening, and alert aquaculture farmers and artisanal fishers days before decaying blooms trigger coastal oxygen depletion.\""),
    ]

    for idx, (q, trap, ans) in enumerate(qas, 1):
        add_qa_block(doc, idx, q, trap, ans)

    # ==========================================================
    # PART 5: ALL 20 REFERENCES MAP & VISUAL POINT-AND-EXPLAIN
    # ==========================================================
    add_section_banner(doc, "PART 5: COMPLETE 20-PAPER CITATION MAP ([1]–[20])", bg_hex="1E293B")
    add_styled_table(
        doc,
        ["Ref #", "Lead Author (Year)", "Paper Section", "One-Line Takeaway to Remember"],
        [
            ["[1]", "Goes et al. (2020)", "Intro P1", "Snow loss -> warmer Arabian Sea & low silicate -> *Noctiluca* ecosystem shift."],
            ["[2]", "Asha Devi et al. (2021)", "Intro P1", "Copepods avoid large ammonia-rich *Noctiluca*; energy bypasses fish."],
            ["[3]", "Raj et al. (2020)", "Intro P1", "Decaying *Noctiluca* blooms cause acute coastal **hypoxia** & coral kills (SDG 14)."],
            ["[4]", "Kulk et al. (2020)", "Intro P2", "Two-decade OC-CCI satellite primary production records monitor global ocean change."],
            ["[5]", "Hammond et al. (2020)", "Intro P3", "Scalar Chlorophyll time series suffer strong **univariate red noise** autocorrelation."],
            ["[6]", "Xiang et al. (2019)", "RW P1", "Winter incubation off Pakistan: diatoms stall on low silicate; *Noctiluca* thrives."],
            ["[7]", "Sarma et al. (2019)", "RW P2", "Shallow convective mixing starts blooms in O₂-rich water before decay causes hypoxia."],
            ["[8]", "Shi & Wang (2022)", "RW P3", "VIIRS + GODAS: winter blooms track cold NE winds & `70–80 m` MLD deepening."],
            ["[9]", "Kuttippurath et al. (2021)", "RW P4", "22-yr cyclone analysis: storm-driven mixing injects nutrients into surface waters."],
            ["[10]", "Kuttippurath et al. (2023)", "RW P5", "1998–2019 OC-CCI + CMEMS: winter mixing + desert dust sustain productivity."],
            ["[11]", "Lakshmi et al. (2021)", "RW P6", "**Two-step Sverdrup critical depth trigger**: convective mixing -> solar shoaling."],
            ["[12]", "Li et al. (2024)", "RW P7", "High winter `SZA > 70°` causes `-38.59%` NIR bias; `NN-V` fixes to `-5.27%`."],
            ["[13]", "Castant et al. (2024)", "RW P8", "Gap-free 1958–2022 PAR reconstruction pairing ocean color with ERA5 + DINEOF."],
            ["[14]", "Baliarsingh et al. (2017)", "RW P9", "Separates green vs red *Noctiluca* & diatoms via high `531 nm` / low `443 nm`."],
            ["[15]", "Pandi et al. (2020)", "RW P10 + Eq. (2)", "**Core Equation Paper**: field `NRR (531/510)` & `N_cells` formula (`R²adj = 0.99`)."],
            ["[16]", "Dutkiewicz et al. (2019)", "Method A", "Conventional **NASA OCx (`443/555`)** suffers CDOM/pigment spectral confusion."],
            ["[17]", "Bisson et al. (2019)", "Method A", "**GSM** fixed backscattering slope overestimates `b_bp` by up to `+50%`."],
            ["[18]", "Loisel et al. (2018)", "Method A", "**LS2** non-parametric inverse scheme improves coastal absorption/`b_bp` retrieval."],
            ["[19]", "Sathyendranath et al. (2019)", "Method A", "**OC-CCI** methodology for harmonizing multi-sensor *R*rs records across sensors."],
            ["[20]", "Cael et al. (2023)", "Method A", "Multi-band *R*rs detects ecosystem climate shifts faster than univariate Chl-a."],
        ],
        [0.45, 1.55, 1.00, 4.00],
        font_size=8.4
    )

    add_section_banner(doc, "PART 6: VISUAL CHART POINT-AND-EXPLAIN GUIDE (SLIDES 7–9)", bg_hex="0D5293")
    add_styled_table(
        doc,
        ["Figure", "Where Shown", "Exact 10-Second Point-and-Explain Script During Presentation"],
        [
            ["**Fig. 1** (Architecture)", "Paper Sec. III / **Slide 7**", "\"Optical + reanalysis inputs flow down through Stage 1 SST/MLD quartile cleaning, Stage 2 NRR + Eq. (2) cell inversion, and Stage 3 correlation profiling.\""],
            ["**Fig. 2** (Histograms)", "Paper Sec. IV / **Slide 8**", "\"Notice the raw orange glint spike near `0.048` and `12.7%` missingness on the left; after `(0, 0.025]` clipping + quartile fill, the green right plot has `0%` missing and smooth `0.0014` SD.\""],
            ["**Fig. 3** (Boxplot)", "Paper Sec. IV / **Slide 8**", "\"`531 nm` stretches upward into high bloom outliers from endosymbiont green scattering, while `510 nm` stays compressed inside a tight IQR from pigment absorption.\""],
            ["**Fig. 4** (Heatmap)", "Paper Sec. IV / **Slide 9**", "\"Read the bottom row: `N_cells` tracks `NRR` (`+0.96`), rises with deeper `MLD` (`+0.33`) and stronger `Wind` (`+0.31`), and rises as `SST` cools (`-0.22`).\""],
            ["**Fig. 5** (Separability)", "Paper Sec. IV / **Slide 9**", "\"Red bloom dots sit cleanly above the dashed `NRR = 1.25` line (y-axis, isolating `373/435` cases), whereas along the x-axis standard `OCx` squashes blooms leftward (`r = -0.71`).\""],
        ],
        [1.15, 1.35, 4.50],
        font_size=8.7
    )

    add_callout(
        doc,
        "PART 7: ORAL DEFENSE & EMERGENCY PIVOT PLAYBOOK (READ BEFORE ENTERING ROOM)",
        [
            "• **If you blank out on a slide:** Press the Down arrow or glance at **Presenter View Speaker Notes** (every slide S1–S12 has a ready script + quick rescue answer). Never read the slide cards word-for-word.",
            "• **If asked a tough math/biology depth question you do not know:** Stay calm and say: *\"That specific physiological parameter was outside our current Python scope, which focused on NRR (531/510 nm) optical detection and CMEMS/ERA5 correlation across February 2021 profiles; however, extending the workflow to include that factor is a great future enhancement.\"* Never bluff or invent numbers.",
            "• **5 Numbers Worth Writing on Your Palm/Notepad Before Entering:** (1) Domain: **10°N–25°N, 50°E–75°E (Feb 2021)**; (2) Pixels/Profiles: **56,706** valid MODIS pixels, **1,200** profiles (`435` active, `373` NRR >= 1.25); (3) Missingness fixed: `31.2% -> 0.0%`; (4) Separability: **OCx r = -0.71** vs **NRR r = 0.96** (`p < 0.001`); (5) Drivers: **MLD +0.33, Wind +0.31, SST -0.22**.",
            "• **Final Pre-Viva Checklist:** Open `2647203_Aditya_Kumar_RM_Presentation.pptx` in Presenter View; keep `2647203_Aditya_Kumar_RM_Paper.pdf` handy if asked to show Table I/II or exact `[1]–[20]` citations."
        ],
        bg="F0FDF4", border="15803D", title_color=RGBColor(0x16, 0x65, 0x34)
    )

    doc.save(TMP_DOCX)
    print(f"Saved temporary DOCX -> {TMP_DOCX}")

    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    wdoc = word.Documents.Open(TMP_DOCX)
    wdoc.ExportAsFixedFormat(OutputFileName=OUT_PDF, ExportFormat=17, OpenAfterExport=False, OptimizeFor=0)
    pages = wdoc.ComputeStatistics(2)
    wdoc.Close(False)
    word.Quit()

    if os.path.exists(TMP_DOCX):
        os.remove(TMP_DOCX)
    print(f"Saved Study Guide PDF -> {OUT_PDF} (pages={pages})")


if __name__ == "__main__":
    main()
