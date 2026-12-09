"""Build the final CHRIST University 12-slide presentation from CU Template + speaker notes."""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn


ROOT_DIR = r"c:\Users\AV\Desktop\RM"
TEMPLATE_PPTX = os.path.join(ROOT_DIR, "Copy of CU Presentation Template 2025 Original.pptx")
OUT_PPTX = os.path.join(ROOT_DIR, "FINAL", "2647203_Aditya_Kumar_RM_Presentation.pptx")
OUT_PREVIEW_PDF = os.path.join(ROOT_DIR, "FINAL", "2647203_Aditya_Kumar_RM_Presentation.pdf")

# Official Christ University palette matching Sohom's sample + CU Master
NAVY = RGBColor(0x0D, 0x52, 0x93)       # Primary CU Blue
TEAL = RGBColor(0x00, 0x97, 0xA7)       # Accent Teal
AMBER = RGBColor(0xFF, 0xAB, 0x40)      # Accent Amber
DARK_AMBER = RGBColor(0xB4, 0x53, 0x09)
CARD_BG = RGBColor(0xEE, 0xEE, 0xEE)    # Soft Light Gray Card
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CHARCOAL = RGBColor(0x21, 0x21, 0x21)
MUTED = RGBColor(0x4B, 0x55, 0x63)
SOFT_BLUE = RGBColor(0xE8, 0xF1, 0xFA)
SOFT_TEAL = RGBColor(0xE6, 0xF6, 0xF8)

FONT_HEAD = "Calibri"
FONT_BODY = "Calibri"


def set_notes(slide, text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.clear()
    lines = text.strip().split("\n")
    for idx, ln in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = ln
        for r in p.runs:
            r.font.size = Pt(11)


def remove_body_placeholder(slide):
    """Remove unused default BODY placeholder (idx=1) when building custom cards."""
    for sh in list(slide.shapes):
        if sh.is_placeholder and sh.placeholder_format.idx == 1:
            sh._element.getparent().remove(sh._element)


def set_slide_title(slide, title_text):
    for sh in slide.shapes:
        if sh.is_placeholder and sh.placeholder_format.idx == 0:
            tf = sh.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = title_text
            r.font.name = FONT_HEAD
            r.font.size = Pt(26)
            r.font.bold = True
            r.font.color.rgb = NAVY
            return


def add_round_rect(slide, left, top, width, height, fill_rgb, border_rgb=None):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    sh.adjustments[0] = 0.04
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    if border_rgb is not None:
        sh.line.color.rgb = border_rgb
        sh.line.width = Pt(1.2)
    else:
        sh.line.fill.background()
    return sh


def add_rect(slide, left, top, width, height, fill_rgb, border_rgb=None):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    if border_rgb is not None:
        sh.line.color.rgb = border_rgb
        sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    return sh


def add_textbox(slide, left, top, width, height, word_wrap=True, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = word_wrap
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    return tf


def write_rich_runs(paragraph, text, font_name=FONT_BODY, size_pt=14, color=CHARCOAL, bold=False, italic=False):
    """Support **bold** and *italic* segments in text strings cleanly."""
    import re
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
        r = paragraph.add_run()
        r.text = content
        r.font.name = font_name
        r.font.size = Pt(size_pt)
        r.font.bold = b
        r.font.italic = it
        r.font.color.rgb = color


def add_card(slide, left, top, width, height, badge_num, title, body_lines,
             badge_bg=NAVY, badge_fg=WHITE, bg=CARD_BG, title_color=NAVY,
             title_size=16, body_size=13.5, footer_tag=None):
    add_round_rect(slide, left, top, width, height, bg)
    content_x = left + 0.22
    content_w = width - 0.44
    cur_y = top + 0.16

    if badge_num is not None:
        badge = add_round_rect(slide, content_x, cur_y, 0.44, 0.44, badge_bg)
        badge.adjustments[0] = 0.18
        btf = badge.text_frame
        btf.word_wrap = False
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        br.text = str(badge_num)
        br.font.name = FONT_HEAD
        br.font.size = Pt(15)
        br.font.bold = True
        br.font.color.rgb = badge_fg

        ttf = add_textbox(slide, content_x + 0.56, cur_y - 0.02, content_w - 0.56, 0.50, anchor=MSO_ANCHOR.MIDDLE)
        tp = ttf.paragraphs[0]
        write_rich_runs(tp, title, font_name=FONT_HEAD, size_pt=title_size, color=title_color, bold=True)
        cur_y += 0.56
    else:
        ttf = add_textbox(slide, content_x, cur_y, content_w, 0.44)
        tp = ttf.paragraphs[0]
        write_rich_runs(tp, title, font_name=FONT_HEAD, size_pt=title_size, color=title_color, bold=True)
        cur_y += 0.44

    body_h = height - (cur_y - top) - (0.38 if footer_tag else 0.12)
    btf = add_textbox(slide, content_x, cur_y, content_w, max(body_h, 0.4))
    for i, line in enumerate(body_lines):
        p = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
        p.space_after = Pt(4)
        p.line_spacing = 1.15
        write_rich_runs(p, line, font_name=FONT_BODY, size_pt=body_size, color=CHARCOAL)

    if footer_tag:
        ftf = add_textbox(slide, content_x, top + height - 0.44, content_w, 0.36)
        fp = ftf.paragraphs[0]
        write_rich_runs(fp, footer_tag, font_name=FONT_HEAD, size_pt=11.5, color=NAVY, bold=True)


def set_slide_number(slide, num):
    for sh in slide.shapes:
        if sh.is_placeholder and sh.placeholder_format.idx == 12:
            tf = sh.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT
            r = p.add_run()
            r.text = str(num)
            r.font.name = FONT_BODY
            r.font.size = Pt(12)
            r.font.color.rgb = WHITE
            return


def main():
    prs = Presentation(TEMPLATE_PPTX)
    title_layout = prs.slide_layouts[0]
    body_layout = prs.slide_layouts[1]

    # =========================================================
    # SLIDE 1: TITLE SLIDE (Excluded from 5-10 content count)
    # =========================================================
    s1 = prs.slides[0]
    # Remove extra empty text box if present
    for sh in list(s1.shapes):
        if not sh.is_placeholder:
            sh._element.getparent().remove(sh._element)

    for sh in s1.shapes:
        if sh.is_placeholder and sh.placeholder_format.idx == 0:
            sh.top = Inches(1.90)
            sh.height = Inches(2.20)
            tf = sh.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            write_rich_runs(
                p,
                "Integrating Multispectral Satellite Imagery and Oceanographic Reanalysis for Spatio-Temporal Detection and Bio-Optical Profiling of *Noctiluca scintillans* Blooms in the Northern Arabian Sea",
                font_name=FONT_HEAD,
                size_pt=28,
                color=NAVY,
                bold=True,
            )
        elif sh.is_placeholder and sh.placeholder_format.idx == 1:
            sh.top = Inches(4.25)
            sh.height = Inches(1.85)
            tf = sh.text_frame
            tf.clear()
            p1 = tf.paragraphs[0]
            p1.alignment = PP_ALIGN.CENTER
            p1.space_after = Pt(6)
            write_rich_runs(p1, "**Aditya Kumar**  ·  Reg. No: 2647203", font_name=FONT_BODY, size_pt=19, color=CHARCOAL)

            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            p2.space_after = Pt(4)
            write_rich_runs(p2, "Department of Computer Science  ·  CHRIST (Deemed to be University), Bengaluru, India",
                            font_name=FONT_BODY, size_pt=15, color=MUTED)

            p3 = tf.add_paragraph()
            p3.alignment = PP_ALIGN.CENTER
            write_rich_runs(p3, "aditya.kumar@mca.christuniversity.in", font_name=FONT_BODY, size_pt=14, color=TEAL, italic=True)

    set_notes(s1, """[Time: ~30 sec]
Good morning to the respected panel members. Presented by Aditya Kumar (Register Number 2647203, Department of Computer Science, CHRIST Deemed to be University).
This presentation covers the research work titled: Integrating Multispectral Satellite Imagery and Oceanographic Reanalysis for Spatio-Temporal Detection and Bio-Optical Profiling of Noctiluca scintillans Blooms in the Northern Arabian Sea.

[If stuck / transition]: Advance to Slide 2 for a quick 4-point overview of the abstract before entering the background.""")

    # =========================================================
    # SLIDE 2: ABSTRACT OVERVIEW (Per RM2.m4a: 2-4 crisp bullets, not pasted)
    # =========================================================
    s2 = prs.slides[1]
    set_slide_title(s2, "Abstract Overview")
    remove_body_placeholder(s2)

    add_card(
        s2, 0.55, 1.55, 5.95, 2.35, 1,
        "Ecological Challenge",
        ["• Recurring winter blooms of green *Noctiluca scintillans* replace native diatoms in the Northern Arabian Sea (10°N–25°N, 50°E–75°E), disrupting fisheries and causing coastal oxygen loss."],
        badge_bg=NAVY, title_size=17, body_size=14
    )
    add_card(
        s2, 6.80, 1.55, 5.95, 2.35, 2,
        "Objective & Multi-Source Workflow",
        ["• Combines February 2021 MODIS-Aqua L3, PANGAEA in situ records, CMEMS reanalysis, and ERA5 weather data (1,200 profiles) with SST/MLD quartile imputation and narrow-band green ratios."],
        badge_bg=TEAL, title_size=17, body_size=14
    )
    add_card(
        s2, 0.55, 4.15, 5.95, 2.50, 3,
        "Superior Bio-Optical Detection",
        ["• Standard NASA blue-green *OCx* correlates negatively with cell abundance (**r = -0.71, p < 0.001**).",
         "• Proposed narrow-band *NRR* (*R*rs(531)/*R*rs(510)) tracks *N*cells closely (**r = 0.96, p < 0.001**); cutoff **NRR >= 1.25** separates bloom waters cleanly."],
        badge_bg=AMBER, badge_fg=CHARCOAL, title_size=17, body_size=14
    )
    add_card(
        s2, 6.80, 4.15, 5.95, 2.50, 4,
        "Confirmed Monsoon Triggers",
        ["• *Noctiluca* cell density increases with deeper mixed layers (**r = 0.33**) and stronger 10 m winds (**r = 0.31**), and drops with warmer SST (**r = -0.22**).",
         "• Verifies winter convective nutrient mixing followed by solar stabilization."],
        badge_bg=CHARCOAL, title_size=17, body_size=14
    )

    set_notes(s2, """[Time: ~45 sec]
To summarize the entire study in four points:
First, over the past twenty years, massive winter blooms of green Noctiluca scintillans have been displacing diatoms in the Northern Arabian Sea, harming coastal ecosystems and reducing dissolved oxygen.
Second, the objective was to combine February 2021 satellite imagery from MODIS-Aqua, in situ records from PANGAEA, CMEMS ocean data, and ERA5 weather fields across 1,200 spatial profiles. Missing winter pixels are repaired using oceanographic regime-based median imputation, followed by narrow-band green reflectance ratios to estimate cell counts.
Third, standard blue-green chlorophyll ratios failed with a negative correlation of r = -0.71, whereas the narrow-band Noctiluca Reflectance Ratio (531 over 510 nm) tracked inverted cell abundance at r = 0.96, with threshold 1.25 cleanly isolating bloom patches.
Finally, linking these blooms to physical drivers confirmed that deeper mixed layers, stronger winds, and surface cooling fuel bloom proliferation.

[Quick Answer if asked]: Why NRR instead of standard chlorophyll? Standard OCx drops blue light when CDOM and green endosymbionts are present, causing misidentification.""")

    # Helper to create clean new body slides
    def new_body_slide(title, slide_num):
        sl = prs.slides.add_slide(body_layout)
        set_slide_title(sl, title)
        remove_body_placeholder(sl)
        set_slide_number(sl, slide_num)
        return sl

    # =========================================================
    # SLIDE 3: INTRODUCTION & DOMAIN CONTEXT
    # =========================================================
    s3 = new_body_slide("Introduction: Northern Arabian Sea Bloom Shift", 3)

    add_card(
        s3, 0.55, 1.55, 5.95, 2.40, "A",
        "Winter Monsoon Ecosystem Shift",
        ["• Historically (Dec–Mar), cold northeast monsoon winds drove convective mixing that fed silicified diatom blooms and commercial fish.",
         "• Stronger stratification and low dissolved silicate have enabled green *Noctiluca scintillans* to dominate across the basin [1]."],
        badge_bg=NAVY, title_size=17, body_size=13.8
    )
    add_card(
        s3, 6.80, 1.55, 5.95, 2.40, "B",
        "Mixotrophy & Trophic Disruption",
        ["• Green *Noctiluca* carries photosynthetic endosymbionts (*Pedinomonas noctilucae*), surviving via both sunlight and grazing.",
         "• Copepods avoid large ammonia-rich cells, bypassing fisheries [2] and causing severe coastal hypoxia upon bloom decay (UN SDG 14) [3]."],
        badge_bg=TEAL, title_size=17, body_size=13.8
    )

    banner3 = add_round_rect(s3, 0.55, 4.20, 12.20, 2.45, SOFT_BLUE, NAVY)
    btf3 = add_textbox(s3, 0.85, 4.35, 11.60, 2.15)
    bp0 = btf3.paragraphs[0]
    bp0.space_after = Pt(8)
    write_rich_runs(bp0, "Why Combine Remote Sensing with Physical Reanalysis?", font_name=FONT_HEAD, size_pt=18, color=NAVY, bold=True)
    for txt in [
        "• **Optical Coverage [4]:** Spaceborne sensors (MODIS-Aqua, VIIRS, Sentinel-3 OLCI) capture basin-wide remote-sensing reflectance (*R*rs) where ship surveys are sparse.",
        "• **Physical Context:** Copernicus Marine Service (CMEMS) resolves sea surface temperature (SST) and mixed-layer depth (MLD), while ECMWF ERA5 supplies 10 m wind speed and solar radiation (SSRD).",
        "• **MCA Research Aim:** Fuse multi-source Earth observation and reanalysis in Python to isolate *Noctiluca* accurately and profile its environmental triggers."
    ]:
        p = btf3.add_paragraph()
        p.space_after = Pt(5)
        p.line_spacing = 1.15
        write_rich_runs(p, txt, font_name=FONT_BODY, size_pt=14, color=CHARCOAL)

    set_notes(s3, """[Time: ~50 sec]
During the winter northeast monsoon from December to March, the Northern Arabian Sea historically supported diatom blooms that sustained productive fisheries. However, over the last twenty years, surface stratification and lower dissolved silicate have shifted the ecosystem toward massive blooms of green Noctiluca scintillans.
Unlike ordinary algae, green Noctiluca hosts green endosymbionts inside its cell, letting it survive both by photosynthesis and by feeding on remaining plankton. Because copepods avoid eating these large ammonia-rich cells, energy skips commercial fish, and when the huge blooms die, bacterial decay depletes oxygen in coastal waters—directly threatening UN Sustainable Development Goal 14.
Because ship cruises cannot cover such a huge ocean basin regularly, marine informatics pairs optical satellites like MODIS-Aqua with physical ocean-weather models from CMEMS and ERA5.

[If stuck / Viva Q]: What is the biological harm of green Noctiluca? It does not release toxins like red tides, but its decay consumes dissolved oxygen, causing coastal hypoxia and coral/fish die-offs (Raj et al. [3]).""")

    # =========================================================
    # SLIDE 4: PROBLEM STATEMENT & RESEARCH OBJECTIVES
    # =========================================================
    s4 = new_body_slide("Problem Statement and Research Objectives", 4)

    # Left Column: Problem Statement
    add_rect(s4, 0.55, 1.55, 5.95, 0.50, NAVY)
    ptf_l = add_textbox(s4, 0.72, 1.58, 5.60, 0.44, anchor=MSO_ANCHOR.MIDDLE)
    write_rich_runs(ptf_l.paragraphs[0], "Core Problem Statements", font_name=FONT_HEAD, size_pt=17, color=WHITE, bold=True)

    probs = [
        ("1. Spectral Confusion:", "Standard blue-green Chlorophyll-*a* ratios mistake *Noctiluca* endosymbionts for normal diatoms or coastal sediments."),
        ("2. Winter Data Loss:", "Winter clouds (MCAR) and steep solar zenith angles (*SZA* > 70°, MNAR) knock out blue and green reflectance pixels."),
        ("3. Surface–Depth Gap:", "2D satellite reflectance maps cannot observe vertical convective mixing or MLD shoaling on their own."),
        ("4. Univariate Red Noise [5]:", "Scalar chlorophyll time series hide real ecological shifts beneath strong interannual autocorrelation.")
    ]
    y_p = 2.18
    for hdr, desc in probs:
        add_round_rect(s4, 0.55, y_p, 5.95, 1.05, CARD_BG)
        tf = add_textbox(s4, 0.72, y_p + 0.08, 5.60, 0.90)
        p = tf.paragraphs[0]
        p.line_spacing = 1.15
        write_rich_runs(p, f"**{hdr}** {desc}", size_pt=13.2, color=CHARCOAL)
        y_p += 1.14

    # Right Column: Research Objectives
    add_rect(s4, 6.80, 1.55, 5.95, 0.50, TEAL)
    ptf_r = add_textbox(s4, 6.97, 1.58, 5.60, 0.44, anchor=MSO_ANCHOR.MIDDLE)
    write_rich_runs(ptf_r.paragraphs[0], "Research Objectives", font_name=FONT_HEAD, size_pt=17, color=WHITE, bold=True)

    objs = [
        ("Objective 1 — Regime-Based Imputation",
         "Screen glint and negative radiances (0 < *R*rs <= 0.025 sr⁻¹) and restore cloud/high-SZA gaps using SST and MLD quartile medians."),
        ("Objective 2 — Narrow-Band Optical Profiling",
         "Isolate green *Noctiluca* from diatoms using the Noctiluca Reflectance Ratio (*NRR* = *R*rs(531)/*R*rs(510)) and invert surface cell density (*N*cells)."),
        ("Objective 3 — Physical–Atmospheric Coupling",
         "Measure statistical correlations between inverted bloom intensity and CMEMS (SST, MLD) + ERA5 (10 m Wind, SSRD) drivers.")
    ]
    y_o = 2.18
    for hdr, desc in objs:
        add_round_rect(s4, 6.80, y_o, 5.95, 1.43, SOFT_TEAL, TEAL)
        tf = add_textbox(s4, 6.97, y_o + 0.12, 5.60, 1.22)
        p0 = tf.paragraphs[0]
        p0.space_after = Pt(4)
        write_rich_runs(p0, f"**{hdr}**", font_name=FONT_HEAD, size_pt=14.5, color=NAVY)
        p1 = tf.add_paragraph()
        p1.line_spacing = 1.18
        write_rich_runs(p1, desc, size_pt=13.2, color=CHARCOAL)
        y_o += 1.54

    set_notes(s4, """[Time: ~50 sec]
This work addresses four main problems shown on the left.
First, conventional blue-green chlorophyll ratios confuse Noctiluca with diatoms because endosymbiont pigments absorb strongly in blue and scatter in green. Second, winter satellite images suffer from heavy missing pixels due to cloud cover and steep winter sun angles over 70 degrees. Third, surface optical sensors miss subsurface water-column mixing. Fourth, simple chlorophyll records have strong year-to-year autocorrelation noise.

To solve these, three concrete objectives are outlined on the right:
Objective 1 is to filter extreme outliers and reconstruct missing winter pixels within local temperature and mixed-layer depth quartiles.
Objective 2 is to isolate bloom density using the 531-to-510 nanometer narrow-band green ratio.
Objective 3 is to validate bloom intensity against CMEMS ocean and ERA5 meteorological drivers.

[If stuck]: Read the 4 numbered headings on the left and link them 1-to-1 to the 3 objectives on the right.""")

    # =========================================================
    # SLIDE 5: SUMMARY & FINDINGS FROM LITERATURE
    # =========================================================
    s5 = new_body_slide("Summary and Findings from Literature", 5)

    lit_cards = [
        (1, "Convective Trigger & Shoaling",
         "Winter northeast monsoon winds cool the surface and deepen the mixed layer (70–80 m) to bring up nitrate; daytime solar warming then shoals the layer above Sverdrup's critical depth.",
         "Refs: Sarma et al. [7], Shi & Wang [8], Lakshmi et al. [11]", NAVY),
        (2, "Silicate Stress & Mixotrophic Edge",
         "Laboratory incubations and 20-year north Indian Ocean records confirm diatoms halt growth once silicate depletes, whereas *Noctiluca* thrives via mixotrophy and dust fertilization.",
         "Refs: Xiang et al. [6], Kuttippurath et al. [9], [10]", TEAL),
        (3, "Narrow-Band Green Bio-Optics",
         "MODIS and FORV *Sagar Sampada* field radiometry show depressed blue reflectance at 443 nm and strong 531 nm scattering, giving *R*²adj = 0.99 between 531/510 ratio and cell counts.",
         "Refs: Baliarsingh et al. [14], Pandi et al. [15]", AMBER),
        (4, "Winter Zenith Loss & Imputation",
         "High winter *SZA* (> 70°) causes up to -38.59% NIR atmospheric bias; conditioning gap reconstruction on local ERA5/physical variables preserves fine oceanographic gradients.",
         "Refs: Li et al. [12], Castant et al. [13]", CHARCOAL),
    ]
    positions = [(0.55, 1.55), (6.80, 1.55), (0.55, 4.20), (6.80, 4.20)]
    for (num, title, desc, ftag, col), (lx, ty) in zip(lit_cards, positions):
        fg = CHARCOAL if col == AMBER else WHITE
        add_card(s5, lx, ty, 5.95, 2.45, num, title, [desc], badge_bg=col, badge_fg=fg,
                 title_size=16.5, body_size=13.5, footer_tag=ftag)

    set_notes(s5, """[Time: ~55 sec]
From reviewing twenty core papers in the literature—and closely synthesizing ten recent works in Section II—four main findings guide this design.
First, ocean physics studies by Sarma, Shi and Wang, and Lakshmi show a two-stage trigger: winter cooling deepens mixing to bring nitrate up, and daytime warming stabilizes the layer so endosymbionts get steady light.
Second, Xiang et al. and Kuttippurath et al. explain why diatoms lose out: low silicate limits diatoms, while mineral dust and cyclones still fuel non-diatom winter growth.
Third, field cruises by Pandi et al. and classification rules by Baliarsingh et al. prove that the green 531 over 510 nanometer ratio tracks green Noctiluca abundance with an adjusted R-squared of 0.99.
Fourth, Li et al. and Castant et al. show how steep winter sun angles cause severe radiometric bias and why gap filling should be conditioned on physical ocean-weather variables.

[Quick Answer if asked about literature]: Notice [6]-[15] are the ten dedicated Related Work papers reviewed in past tense in the manuscript.""")

    # =========================================================
    # SLIDE 6: RESEARCH GAP
    # =========================================================
    s6 = new_body_slide("Identified Research Gaps", 6)

    gaps = [
        (1, "Disconnected Pipelines",
         "Prior studies treat atmospheric pixel repair, green-band bio-optical cell inversion, and ocean-weather reanalysis coupling as isolated analytical stages.",
         "Impact: Optical trends lack driver checks.", NAVY),
        (2, "Unrepaired Winter Voids",
         "Standard Level-3 compositing drops clouds (MCAR) and steep-SZA > 70° pixels (MNAR) without imputation, discarding crucial peak-winter scenes.",
         "Impact: Sampling bias in Dec–Mar blooms.", TEAL),
        (3, "Scalar Proxy Ambiguity",
         "Operational monitoring still relies on blue-green *OCx* chlorophyll proxies that saturate or reverse sign under green *Noctiluca* pigment spectra.",
         "Impact: Confuses blooms with diatoms.", AMBER),
    ]
    gx = 0.55
    for num, title, body, foot, bcol in gaps:
        fg = CHARCOAL if bcol == AMBER else WHITE
        add_card(s6, gx, 1.55, 3.88, 3.45, num, title, [body], badge_bg=bcol, badge_fg=fg,
                 title_size=17, body_size=13.8, footer_tag=foot)
        gx += 4.16

    # Bottom synthesis bar
    add_round_rect(s6, 0.55, 5.25, 12.20, 1.45, NAVY)
    stf = add_textbox(s6, 0.82, 5.36, 11.65, 1.25)
    sp0 = stf.paragraphs[0]
    sp0.space_after = Pt(5)
    write_rich_runs(sp0, "How This Research Bridges the Gap", font_name=FONT_HEAD, size_pt=17, color=AMBER, bold=True)
    sp1 = stf.add_paragraph()
    sp1.line_spacing = 1.18
    write_rich_runs(
        sp1,
        "This study establishes a unified, Python-based pipeline that repairs winter radiometric losses using **local SST/MLD quartile regimes**, applies the **narrow-band green NRR index** to invert cell counts, and directly validates bloom intensity against **CMEMS & ERA5 drivers**.",
        font_name=FONT_BODY, size_pt=14, color=WHITE
    )

    set_notes(s6, """[Time: ~45 sec]
Putting the literature together exposes three clear research gaps.
Gap 1 is that earlier papers treat atmospheric correction, bio-optical inversion, and hydrodynamic reanalysis separately rather than as a unified workflow.
Gap 2 is that standard satellite composites simply drop cloud-covered or steep-zenith winter pixels, leaving huge blank gaps right when winter blooms peak.
Gap 3 is that widely used blue-green chlorophyll products get confused by CDOM and green endosymbionts, misidentifying dense Noctiluca patches.

As summarized in the blue banner below, the proposed framework bridges all three gaps in one reproducible Python workflow: it first reconstructs degraded winter bands within SST and MLD regimes, then inverts Noctiluca abundance cleanly with NRR, and validates physical correlations.

[If asked]: Why quartile median imputation instead of deep learning neural imputation? Quartile median imputation is lightweight, distribution-preserving, requires zero pre-trained clear-sky weights, and is transparent to audit.""")

    # =========================================================
    # SLIDE 7: METHODOLOGY — EXISTING VS PROPOSED FRAMEWORK
    # =========================================================
    s7 = new_body_slide("Methodology: Existing vs. Proposed Framework", 7)

    # Left side: Existing + Proposed Formulas
    add_round_rect(s7, 0.55, 1.55, 6.25, 1.55, CARD_BG)
    tf7a = add_textbox(s7, 0.72, 1.62, 5.90, 1.40)
    p = tf7a.paragraphs[0]
    p.space_after = Pt(4)
    write_rich_runs(p, "**A. Existing Methodologies & Limits**", font_name=FONT_HEAD, size_pt=15, color=NAVY)
    for ln in [
        "• **NASA OCx (443/555 nm) [16]:** Suffers pigment confusion in *Noctiluca* waters.",
        "• **GSM Backscatter [17]:** Fixed spectral slope overestimates *b*bp up to 50% vs LS2 [18].",
        "• **Standard L3 Grids [12]:** Drop clouds & SZA > 70° without gap reconstruction."
    ]:
        p = tf7a.add_paragraph()
        p.space_after = Pt(2)
        write_rich_runs(p, ln, size_pt=12.3, color=CHARCOAL)

    add_round_rect(s7, 0.55, 3.22, 6.25, 3.48, SOFT_BLUE, TEAL)
    tf7b = add_textbox(s7, 0.72, 3.30, 5.90, 3.32)
    p = tf7b.paragraphs[0]
    p.space_after = Pt(4)
    write_rich_runs(p, "**B. Proposed Pipeline & Core Equations (Python)**", font_name=FONT_HEAD, size_pt=15, color=NAVY)
    for ln in [
        "• **Datasets (Feb 2021, 10°N–25°N, 50°E–75°E):** MODIS-Aqua L3 (4 km), PANGAEA *in situ* (68,641 *R*rs profiles), CMEMS (thetao, mlotst), ERA5 (wind, ssrd) across 1,200 co-located profiles.",
        "• **Stage 1 (QC & Fill):** Mask *R*rs <= 0 or > 0.025 sr⁻¹; impute cloud/SZA > 72° voids via SST-quartile (443 nm) & MLD-quartile (510–555 nm) medians.",
        "• **Stage 2 (Bio-Optical Equations):**",
        "      **(1)   NRR = Rrs(531) / Rrs(510)**   (Bloom cutoff: NRR >= 1.25)",
        "      **(2)   Ncells = max(0, 89360 − 72133 [Rrs(510) / Rrs(531)])**  [cells L⁻¹; calibrated via [15]]",
        "• **Stage 3 (Coupling):** Pearson correlation with SST, MLD, Wind & SSRD."
    ]:
        p = tf7b.add_paragraph()
        p.space_after = Pt(3)
        p.line_spacing = 1.10
        write_rich_runs(p, ln, size_pt=12.0, color=CHARCOAL)

    # Right side: High-res Architecture Figure 1
    add_round_rect(s7, 7.00, 1.55, 5.75, 5.15, WHITE, NAVY)
    s7.shapes.add_picture(
        os.path.join(ROOT_DIR, "fig0_methodology_pipeline.png"),
        Inches(7.12), Inches(1.68), width=Inches(5.51)
    )
    cap7 = add_textbox(s7, 7.12, 6.22, 5.51, 0.42)
    cap7.paragraphs[0].alignment = PP_ALIGN.CENTER
    write_rich_runs(cap7.paragraphs[0], "**Fig. 1.** Architecture of the integrated workflow.", font_name=FONT_HEAD, size_pt=12, color=NAVY)

    set_notes(s7, """[Time: ~55 sec]
On the top left, existing methods rely on NASA OCx blue-to-green ratios that misclassify Noctiluca, or fixed-slope GSM models that overestimate backscattering, while dropping cloudy winter pixels.
In the proposed Python workflow shown in Fig. 1 on the right, the pipeline ingests February 2021 MODIS-Aqua L3 data, PANGAEA reference profiles, CMEMS ocean temperature and mixed-layer depth, and ERA5 winds and solar radiation across 1,200 profiles in the Northern Arabian Sea.
In Stage 1, physically invalid reflectances outside 0 to 0.025 inverse steradians are removed and missing pixels are filled using median values stratified by SST and MLD quartiles.
In Stage 2, Equation (1), NRR = Rrs(531)/Rrs(510), is computed where a cutoff of 1.25 flags blooms, and Equation (2), Pandi's empirical calibration, converts the ratio into cells per liter.
Finally, Stage 3 correlates bloom density with ocean and weather variables.

[If stuck / Viva Q]: What do 89360 and 72133 mean? They are empirical linear regression constants calibrated from field cruises aboard FORV Sagar Sampada by Pandi et al. [15].""")

    # =========================================================
    # SLIDE 8: RESULTS (1/2) — PREPROCESSING & DISPERSION AUDIT
    # =========================================================
    s8 = new_body_slide("Result Analysis: Radiometric Cleaning & Dispersion Audit", 8)

    kpis8 = [
        ("56,706 Valid Pixels", "Cropped MODIS L3 (360×600)\nMean Chl-a = 1.62 mg m⁻³", NAVY),
        ("31.2% -> 0.0% Missing", "Blue/Green SZA (>72°) & cloud\ngaps restored via quartile fill", TEAL),
        ("0.0057 -> 0.0014 sr⁻¹", "Rrs(531) raw SD tightened after\nremoving 36 glint/neg outliers", DARK_AMBER),
    ]
    kx = 0.55
    for big, sub, col in kpis8:
        add_round_rect(s8, kx, 1.50, 3.92, 1.15, SOFT_BLUE if col == NAVY else (SOFT_TEAL if col == TEAL else CARD_BG), col)
        tfk = add_textbox(s8, kx + 0.14, 1.55, 3.64, 1.05)
        pk0 = tfk.paragraphs[0]
        pk0.alignment = PP_ALIGN.CENTER
        pk0.space_after = Pt(2)
        write_rich_runs(pk0, f"**{big}**", font_name=FONT_HEAD, size_pt=17, color=col)
        pk1 = tfk.add_paragraph()
        pk1.alignment = PP_ALIGN.CENTER
        write_rich_runs(pk1, sub, size_pt=11.8, color=CHARCOAL)
        kx += 4.14

    # Two side-by-side result plots (Fig. 2 & Fig. 3)
    add_round_rect(s8, 0.55, 2.82, 6.20, 3.90, WHITE, CHARCOAL)
    s8.shapes.add_picture(
        os.path.join(ROOT_DIR, "fig1_cleaning_audit.png"),
        Inches(0.65), Inches(3.22), width=Inches(6.00)
    )
    cap8a = add_textbox(s8, 0.65, 6.24, 6.00, 0.40)
    cap8a.paragraphs[0].alignment = PP_ALIGN.CENTER
    write_rich_runs(cap8a.paragraphs[0], "**Fig. 2.** Pre- and post-imputation *R*rs(531) distributions.", font_name=FONT_HEAD, size_pt=12, color=NAVY)

    add_round_rect(s8, 6.95, 2.82, 5.80, 3.90, WHITE, CHARCOAL)
    s8.shapes.add_picture(
        os.path.join(ROOT_DIR, "fig2_dispersion_boxplot.png"),
        Inches(7.05), Inches(2.96), width=Inches(5.60)
    )
    cap8b = add_textbox(s8, 7.05, 6.24, 5.60, 0.40)
    cap8b.paragraphs[0].alignment = PP_ALIGN.CENTER
    write_rich_runs(cap8b.paragraphs[0], "**Fig. 3.** Visible reflectance channel dispersion boxplot.", font_name=FONT_HEAD, size_pt=12, color=NAVY)

    set_notes(s8, """[Time: ~50 sec]
Here are the preprocessing results from the MODIS-Aqua crop and the 1,200 co-located spatial profiles.
In the raw data, clouds caused 12.7% pixel loss in green bands, while steep winter solar angles above 72 degrees caused 21.3% loss at 443 nanometers and 31.2% loss at 510 nanometers, alongside extreme glint spikes in Rrs(531) that pushed its standard deviation up to 0.0057.
As shown in Fig. 2 on the left, masking unphysical radiances above 0.025 and filling gaps via SST and MLD quartile medians dropped missingness to 0.0% across every channel and restored a smooth, realistic distribution with standard deviation tightened to 0.0014.
On the right, Fig. 3 confirms the physical optical behavior: Rrs(531) spreads upward strongly during dense blooms from green endosymbiont scattering, while Rrs(510) stays tightly clustered due to pigment absorption.

[Quick Answer if asked]: Why did 531 nm have raw values near 0.048 in the left histogram? Those were simulated sensor glint saturation spikes, which the QC filter removed cleanly.""")

    # =========================================================
    # SLIDE 9: RESULTS (2/2) — SEPARABILITY & PHYSICAL DRIVERS
    # =========================================================
    s9 = new_body_slide("Result Analysis: Separability & Monsoon Drivers", 9)

    kpis9 = [
        ("OCx: r = -0.71 (p < 0.001)", "Blue-green 443/555 moves opposite\nto true Noctiluca cell counts", CHARCOAL),
        ("NRR: r = 0.96 (p < 0.001)", "Cutoff NRR >= 1.25 isolates 373\nbloom cases of 435 active profiles", NAVY),
        ("MLD +0.33 | Wind +0.31", "Cooling (SST r = -0.22) + mixing\n& solar stabilization (246 W m⁻²)", TEAL),
    ]
    kx = 0.55
    for big, sub, col in kpis9:
        add_round_rect(s9, kx, 1.50, 3.92, 1.15, CARD_BG if col == CHARCOAL else (SOFT_BLUE if col == NAVY else SOFT_TEAL), col)
        tfk = add_textbox(s9, kx + 0.14, 1.55, 3.64, 1.05)
        pk0 = tfk.paragraphs[0]
        pk0.alignment = PP_ALIGN.CENTER
        pk0.space_after = Pt(2)
        write_rich_runs(pk0, f"**{big}**", font_name=FONT_HEAD, size_pt=16.5, color=col)
        pk1 = tfk.add_paragraph()
        pk1.alignment = PP_ALIGN.CENTER
        write_rich_runs(pk1, sub, size_pt=11.8, color=CHARCOAL)
        kx += 4.14

    add_round_rect(s9, 0.55, 2.82, 5.85, 3.90, WHITE, CHARCOAL)
    s9.shapes.add_picture(
        os.path.join(ROOT_DIR, "fig3_correlation_heatmap.png"),
        Inches(1.05), Inches(2.88), height=Inches(3.32)
    )
    cap9a = add_textbox(s9, 0.65, 6.24, 5.65, 0.40)
    cap9a.paragraphs[0].alignment = PP_ALIGN.CENTER
    write_rich_runs(cap9a.paragraphs[0], "**Fig. 4.** Physical forcing and bloom index correlations.", font_name=FONT_HEAD, size_pt=12, color=NAVY)

    add_round_rect(s9, 6.60, 2.82, 6.15, 3.90, WHITE, CHARCOAL)
    s9.shapes.add_picture(
        os.path.join(ROOT_DIR, "fig4_diagnostic_separability.png"),
        Inches(6.72), Inches(2.90), width=Inches(5.90)
    )
    cap9b = add_textbox(s9, 6.72, 6.24, 5.90, 0.40)
    cap9b.paragraphs[0].alignment = PP_ALIGN.CENTER
    write_rich_runs(cap9b.paragraphs[0], "**Fig. 5.** Separability of *NRR* versus *OCx* ratios.", font_name=FONT_HEAD, size_pt=12, color=NAVY)

    set_notes(s9, """[Time: ~55 sec]
This slide presents the core diagnostic and environmental findings.
First, looking at Fig. 5 on the right, conventional NASA OCx (blue-green ratio) moves in the wrong direction with a negative correlation of r = -0.71 against Noctiluca abundance because depressed blue reflectance makes dense blooms appear weak. Meanwhile, narrow-band NRR tracks cell density at r = 0.96 (p < 0.001), and the dashed cutoff line at NRR >= 1.25 separates 373 bloom events cleanly from background diatom waters.
Second, looking at the correlation heatmap in Fig. 4 on the left, inverted cell counts correlate positively with mixed-layer depth (r = 0.33) and wind speed (r = 0.31), and negatively with sea surface temperature (r = -0.22). This confirms that winter northeast monsoon winds cool the surface and mix sub-surface nutrients upward, after which strong solar radiation (~246 W/m^2) stabilizes the water column for rapid bloom growth.

[Quick Answer if asked about r = 0.33]: Why are the physical correlations moderate (~0.3)? Physical forcing triggers a threshold response alongside grazing and biological lag—and these values come directly from the 1,200 February 2021 co-located profiles.""")

    # =========================================================
    # SLIDE 10: CONCLUSION
    # =========================================================
    s10 = new_body_slide("Conclusion", 10)

    concl_cards = [
        (1, "Winter Gap Recovery",
         "Pairing domain screening with SST/MLD quartile median imputation reduced missingness from 31.2% down to 0.0% without distorting local hydrographic structure.",
         NAVY),
        (2, "Reliable Bloom Isolation",
         "The narrow-band *NRR* index (*R*rs(531)/*R*rs(510)) solved blue-green *OCx* confusion (*r* = -0.71) and matched inverted *Noctiluca* cell density strongly (*r* = 0.96).",
         TEAL),
        (3, "Validated Physical Drivers",
         "Observed positive ties to mixed-layer deepening (*r* = 0.33) and 10 m wind speed (*r* = 0.31) alongside surface cooling (*r* = -0.22) match winter convective triggering.",
         AMBER),
        (4, "Operational Future Direction",
         "Integrating hyperspectral NASA PACE reflectance and spatiotemporal deep learning can enable real-time coastal hypoxia forecasting before large blooms decay.",
         CHARCOAL),
    ]
    for (num, title, desc, col), (lx, ty) in zip(concl_cards, positions):
        fg = CHARCOAL if col == AMBER else WHITE
        add_card(s10, lx, ty, 5.95, 2.45, num, title, [desc], badge_bg=col, badge_fg=fg,
                 title_size=17, body_size=14)

    set_notes(s10, """[Time: ~40 sec]
To conclude, this research demonstrates four key outcomes:
First, regime-based median imputation repairs cloud and high-solar-zenith pixel voids across winter Arabian Sea scenes, taking missingness to zero.
Second, the narrow-band green NRR ratio resolves species confusion and tracks cellular abundance closely at r = 0.96, far outperforming conventional blue-green OCx ratios.
Third, environmental correlation analysis verifies convective cooling, wind mixing, and mixed-layer deepening as primary monsoon bloom triggers.
Finally, as a next step, adding hyperspectral NASA PACE imagery and spatiotemporal deep learning can extend this framework into an operational coastal early-warning system for hypoxia risk.

[Notice]: Keep Conclusion unified without splitting into separate Limitations headings, matching the paper structure.""")

    # =========================================================
    # SLIDE 11: KEY REFERENCES (IEEE STYLE)
    # =========================================================
    s11 = new_body_slide("Key References (IEEE Format)", 11)

    refs_left = [
        "[1] J. I. Goes et al., \"Ecosystem state change in the Arabian Sea fuelled by the recent loss of snow over the Himalayan-Tibetan plateau region,\" *Sci. Rep.*, vol. 10, no. 1, p. 7422, May 2020.",
        "[3] K. D. Raj et al., \"Low oxygen levels caused by *Noctiluca scintillans* bloom kills corals in Gulf of Mannar, India,\" *Sci. Rep.*, vol. 10, no. 1, p. 22133, Dec. 2020.",
        "[6] C. Xiang et al., \"The key to dinoflagellate (*Noctiluca scintillans*) blooming and outcompeting diatoms in winter off Pakistan, northern Arabian Sea,\" *Sci. Total Environ.*, vol. 694, p. 133396, Dec. 2019.",
        "[7] V. V. S. S. Sarma et al., \"Shallow convective mixing promotes massive *Noctiluca scintillans* bloom in the northeastern Arabian Sea,\" *Mar. Pollut. Bull.*, vol. 138, pp. 428–436, Jan. 2019.",
        "[8] W. Shi and M. Wang, \"Phytoplankton biomass dynamics in the Arabian Sea from VIIRS observations,\" *J. Mar. Syst.*, vol. 227, p. 103670, Mar. 2022.",
        "[10] J. Kuttippurath et al., \"Recent changes in atmospheric input and primary productivity in the north Indian Ocean,\" *Heliyon*, vol. 9, no. 7, p. e17940, Jul. 2023.",
    ]
    refs_right = [
        "[11] R. S. Lakshmi et al., \"Physicochemical controls on the initiation of phytoplankton bloom during the winter monsoon in the Arabian Sea,\" *Sci. Rep.*, vol. 11, no. 1, p. 13448, Jul. 2021.",
        "[12] H. Li et al., \"Assessing and improving the accuracy of VIIRS ocean color products in environments with high solar zenith angles,\" *Remote Sens.*, vol. 16, no. 2, p. 339, Jan. 2024.",
        "[13] J. Castant et al., \"Comprehensive gridded dataset of photosynthetically active radiation in the upper ocean from 1958 to 2022,\" *Remote Sens. Environ.*, vol. 311, p. 114305, Sep. 2024.",
        "[14] S. K. Baliarsingh et al., \"An optical remote sensing approach for ecological monitoring of red and green *Noctiluca scintillans*,\" *Environ. Monit. Assess.*, vol. 189, no. 7, p. 330, Jul. 2017.",
        "[15] S. R. Pandi et al., \"Empirical relationships for remote sensing reflectance and *Noctiluca scintillans* cell density in the northeastern Arabian Sea,\" *Mar. Pollut. Bull.*, vol. 161, p. 111770, Dec. 2020.",
        "[19] S. Sathyendranath et al., \"An ocean-colour time series for use in climate studies: The experience of OC-CCI,\" *Sensors*, vol. 19, no. 19, p. 4285, Oct. 2019.",
    ]

    add_round_rect(s11, 0.55, 1.55, 5.95, 4.90, CARD_BG)
    tf_rl = add_textbox(s11, 0.72, 1.65, 5.60, 4.70)
    for i, rtxt in enumerate(refs_left):
        p = tf_rl.paragraphs[0] if i == 0 else tf_rl.add_paragraph()
        p.space_after = Pt(8)
        p.line_spacing = 1.12
        write_rich_runs(p, rtxt, size_pt=11.8, color=CHARCOAL)

    add_round_rect(s11, 6.80, 1.55, 5.95, 4.90, CARD_BG)
    tf_rr = add_textbox(s11, 6.97, 1.65, 5.60, 4.70)
    for i, rtxt in enumerate(refs_right):
        p = tf_rr.paragraphs[0] if i == 0 else tf_rr.add_paragraph()
        p.space_after = Pt(8)
        p.line_spacing = 1.12
        write_rich_runs(p, rtxt, size_pt=11.8, color=CHARCOAL)

    foot11 = add_textbox(s11, 0.55, 6.52, 12.20, 0.35)
    foot11.paragraphs[0].alignment = PP_ALIGN.CENTER
    write_rich_runs(foot11.paragraphs[0], "Numbers follow the paper's exact IEEE reference list; all 20 verified references [1]–[20] are included in the final manuscript.", size_pt=11.5, color=MUTED, italic=True)

    set_notes(s11, """[Time: ~15 sec]
These are the core peer-reviewed references behind the bio-optical ratios, atmospheric gap recovery, and physical reanalysis coupling. Reference numbers match the 20-reference final IEEE paper strictly.

[If stuck]: Point to [15] Pandi et al. for the NRR equation and [11]-[13] for physical winter triggers and gap imputation.""")

    # =========================================================
    # SLIDE 12: THANK YOU / Q&A (Excluded from 5-10 content count)
    # =========================================================
    s12 = prs.slides.add_slide(title_layout)
    for sh in s12.shapes:
        if sh.is_placeholder and sh.placeholder_format.idx == 0:
            sh.left = Inches(0.45)
            sh.width = Inches(12.42)
            sh.top = Inches(2.20)
            sh.height = Inches(1.40)
            tf = sh.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            write_rich_runs(p, "Thank You", font_name=FONT_HEAD, size_pt=44, color=NAVY, bold=True)
        elif sh.is_placeholder and sh.placeholder_format.idx == 1:
            sh.left = Inches(0.45)
            sh.width = Inches(12.42)
            sh.top = Inches(3.80)
            sh.height = Inches(1.90)
            tf = sh.text_frame
            tf.clear()
            p1 = tf.paragraphs[0]
            p1.alignment = PP_ALIGN.CENTER
            p1.space_after = Pt(10)
            write_rich_runs(p1, "Questions & Discussion Welcome", font_name=FONT_HEAD, size_pt=22, color=TEAL, bold=True)
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            write_rich_runs(p2, "**Aditya Kumar**  ·  Reg. No: 2647203  ·  Department of Computer Science\nCHRIST (Deemed to be University), Bengaluru  ·  *aditya.kumar@mca.christuniversity.in*",
                            font_name=FONT_BODY, size_pt=15, color=CHARCOAL)

    set_notes(s12, """[Viva Q&A Quick Cheat Sheet — Read if Stuck]
1. Contribution: Integrated Python pipeline pairing SST/MLD quartile imputation with narrow-band green NRR optics and CMEMS/ERA5 driver correlations.
2. Why NRR >= 1.25? Based on Pandi et al. [15] & field bio-optics: endosymbiont backscattering peaks at 531 nm while carotenoids absorb at 510 nm, cleanly flagging blooms (~31,654 cells/L per Eq. 2).
3. Why OCx fails (r = -0.71)? Endosymbionts and CDOM suppress blue 443 nm reflectance, making dense Noctiluca look weak in traditional blue/green ratios.
4. Dataset Scope? Uses February 2021 MODIS-Aqua L3 (56,706 valid pixels), CMEMS GLORYS (SST, MLD), ERA5 (wind, SSRD), and PANGAEA in situ archives across 1,200 co-located spatial profiles; directly scalable to multi-year daily orbital swaths.
5. Future Scope? NASA PACE hyperspectral bands + spatiotemporal deep learning for coastal hypoxia early warning.""")

    prs.save(OUT_PPTX)
    print(f"Saved PPTX -> {OUT_PPTX} (total slides={len(prs.slides)})")


if __name__ == "__main__":
    main()
