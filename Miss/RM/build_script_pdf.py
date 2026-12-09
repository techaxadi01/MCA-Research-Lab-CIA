"""Build a clean, slide-wise Presentation Speaker Script PDF directly from the PPT notes."""

import os
import re
import docx
import pptx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import win32com.client


ROOT_DIR = r"c:\Users\AV\Desktop\RM"
FINAL_DIR = os.path.join(ROOT_DIR, "FINAL")
PPTX_PATH = os.path.join(FINAL_DIR, "2647203_Aditya_Kumar_RM_Presentation.pptx")
TMP_DOCX = os.path.join(ROOT_DIR, "_script_tmp.docx")
OUT_PDF = os.path.join(FINAL_DIR, "2647203_Aditya_Kumar_Presentation_Script.pdf")

NAVY = RGBColor(0x0D, 0x52, 0x93)
TEAL = RGBColor(0x00, 0x7A, 0x87)
AMBER_DARK = RGBColor(0x9A, 0x44, 0x00)
CHARCOAL = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x55, 0x55, 0x55)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


SLIDE_BRIEFS = {
    1: ("Title Slide", "Displays the full project title, author details (Aditya Kumar, Reg. No: 2647203), CHRIST University header logo, and Mission/Vision footer."),
    2: ("Abstract Overview", "Four numbered summary cards highlighting: (1) Ecological Challenge, (2) Multi-Source Workflow, (3) OCx vs. NRR Detection, and (4) Monsoon Triggers."),
    3: ("Introduction: Northern Arabian Sea Bloom Shift", "Two top cards contrasting Winter Diatoms vs. Mixotrophic Green Noctiluca, plus a bottom blue banner explaining why MODIS, CMEMS, and ERA5 are fused."),
    4: ("Problem Statement and Research Objectives", "Two-column layout: 4 core problem cards on the left paired with 3 matching research objectives on the right."),
    5: ("Summary and Findings from Literature", "Four numbered literature cards organizing findings from [6]–[15] across Convective Trigger, Silicate/Dust, 531/510 Optics, and Winter Zenith Imputation."),
    6: ("Identified Research Gaps", "Three vertical gap cards (Disconnected Pipelines, Unrepaired Winter Voids, Scalar Proxy Ambiguity) above a dark-blue synthesis banner."),
    7: ("Methodology: Existing vs. Proposed Framework", "Left side compares Existing Methods (OCx, GSM vs. LS2, L3 drops) and the Proposed Pipeline (Datasets, Stage 1–3, Eqs. 1–2); right side shows Fig. 1 flowchart."),
    8: ("Result Analysis: Radiometric Cleaning & Dispersion Audit", "Three top KPI summary boxes (56,706 pixels; 31.2% -> 0.0% missing; 0.0057 -> 0.0014 SD) above side-by-side Fig. 2 (Histograms) and Fig. 3 (Boxplot)."),
    9: ("Result Analysis: Separability & Monsoon Drivers", "Three top KPI boxes (OCx r = -0.71; NRR r = 0.96; MLD +0.33 / Wind +0.31) above side-by-side Fig. 4 (Heatmap) and Fig. 5 (Separability Scatter)."),
    10: ("Conclusion", "Four numbered outcome cards covering Winter Gap Recovery, Reliable Bloom Isolation, Validated Physical Drivers, and Future Operational Direction (PACE + Deep Learning)."),
    11: ("Key References (IEEE Format)", "Two-column card listing 12 core peer-reviewed IEEE references selected from the 20-item manuscript bibliography."),
    12: ("Thank You / Q&A", "Closing thank-you slide inviting panel questions with presenter name, registration number, department, and CHRIST contact email."),
}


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


def set_cell_margins(cell, top=65, bottom=65, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_run(p, text, size=10.0, color=CHARCOAL, bold=False, italic=False):
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return r


def parse_notes(raw_notes):
    lines = [ln.strip() for ln in raw_notes.strip().splitlines()]
    time_tag = "Q&A"
    body_lines = []
    cue_lines = []
    in_cue = False

    for ln in lines:
        if not ln:
            continue
        m_time = re.match(r"^\[Time:\s*([^\]]+)\]$", ln, re.I)
        if m_time:
            time_tag = m_time.group(1).strip()
            continue
        if ln.startswith("[If stuck") or ln.startswith("[Quick Answer") or ln.startswith("[Notice]") or ln.startswith("[Viva Q&A"):
            in_cue = True
            cue_lines.append(ln)
            continue
        if in_cue:
            cue_lines.append(ln)
        else:
            body_lines.append(ln)

    return time_tag, body_lines, cue_lines


def add_slide_card(doc, slide_num, slide_title, slide_brief, time_tag, body_lines, cue_lines):
    tbl = doc.add_table(rows=3 if cue_lines else 2, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Row 0: Navy Slide Header Bar
    r0 = tbl.rows[0]
    r0._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    c0 = r0.cells[0]
    c0.width = Inches(7.05)
    set_shading(c0, "0D5293")
    set_cell_borders(c0, color="0D5293", sz=6)
    set_cell_margins(c0, top=70, bottom=70, left=120, right=120)
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(0)
    p0.paragraph_format.keep_with_next = True
    add_run(p0, f"SLIDE {slide_num}  ·  {slide_title}", size=11.0, color=WHITE, bold=True)
    add_run(p0, f"    [{time_tag}]", size=9.8, color=RGBColor(0xBF, 0xDB, 0xFE), bold=True)

    # Row 1: Brief Content + Spoken Script
    r1 = tbl.rows[1]
    r1._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    c1 = r1.cells[0]
    c1.width = Inches(7.05)
    set_shading(c1, "FFFFFF")
    set_cell_borders(c1, color="CBD5E1", sz=6)
    set_cell_margins(c1, top=80, bottom=80, left=125, right=125)

    pb = c1.paragraphs[0]
    pb.paragraph_format.space_before = Pt(0)
    pb.paragraph_format.space_after = Pt(6)
    pb.paragraph_format.line_spacing = 1.13
    pb.paragraph_format.keep_with_next = True
    add_run(pb, "What This Slide Contains (Brief): ", size=9.4, color=TEAL, bold=True)
    add_run(pb, slide_brief, size=9.3, color=MUTED, italic=True)

    if body_lines:
        ps_lbl = c1.add_paragraph()
        ps_lbl.paragraph_format.space_before = Pt(0)
        ps_lbl.paragraph_format.space_after = Pt(3)
        ps_lbl.paragraph_format.keep_with_next = True
        add_run(ps_lbl, "Speaker Script:", size=9.8, color=NAVY, bold=True)

        for idx, bl in enumerate(body_lines):
            ps = c1.add_paragraph()
            ps.paragraph_format.space_before = Pt(0)
            ps.paragraph_format.space_after = Pt(3.5 if idx < len(body_lines) - 1 else 0)
            ps.paragraph_format.line_spacing = 1.16
            if cue_lines or idx < len(body_lines) - 1:
                ps.paragraph_format.keep_with_next = True
            add_run(ps, bl, size=10.1, color=CHARCOAL)

    # Row 2: Cue / Quick Q&A Strip (if present)
    if cue_lines:
        r2 = tbl.rows[2]
        r2._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        c2 = r2.cells[0]
        c2.width = Inches(7.05)
        set_shading(c2, "FEF9E7")
        set_cell_borders(c2, color="E5C07B", sz=6)
        set_cell_margins(c2, top=60, bottom=60, left=125, right=125)
        for idx, cl in enumerate(cue_lines):
            pc = c2.paragraphs[0] if idx == 0 else c2.add_paragraph()
            pc.paragraph_format.space_before = Pt(0)
            pc.paragraph_format.space_after = Pt(2.0 if idx < len(cue_lines) - 1 else 0)
            pc.paragraph_format.line_spacing = 1.13
            if ":" in cl and cl.startswith("["):
                head, rest = cl.split(":", 1)
                add_run(pc, head + ":", size=9.2, color=AMBER_DARK, bold=True)
                add_run(pc, rest, size=9.2, color=CHARCOAL)
            elif cl.startswith("["):
                add_run(pc, cl, size=9.3, color=AMBER_DARK, bold=True)
            else:
                add_run(pc, cl, size=9.2, color=CHARCOAL)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(6)
    sp.paragraph_format.line_spacing = 0.5


def main():
    os.makedirs(FINAL_DIR, exist_ok=True)
    prs = pptx.Presentation(PPTX_PATH)

    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.27)
    sec.page_height = Inches(11.69)
    sec.top_margin = Inches(0.55)
    sec.bottom_margin = Inches(0.55)
    sec.left_margin = Inches(0.60)
    sec.right_margin = Inches(0.60)

    hdr = sec.header.paragraphs[0]
    hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_run(hdr, "Slide-Wise Presentation Script (from PPT Notes)  |  Aditya Kumar (2647203)", size=8.5, color=MUTED, italic=True)
    ftr = sec.footer.paragraphs[0]
    ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(ftr, "Department of Computer Science · CHRIST (Deemed to be University), Bengaluru", size=8.5, color=MUTED)

    p_top = doc.add_paragraph()
    p_top.paragraph_format.space_after = Pt(2)
    add_run(p_top, "SLIDE-WISE PRESENTATION SPEAKER SCRIPT", size=16.5, color=NAVY, bold=True)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(8)
    p_sub.paragraph_format.line_spacing = 1.15
    add_run(p_sub, "Source: ", size=9.6, color=NAVY, bold=True)
    add_run(p_sub, "Built directly from the speaker notes of the 12-slide presentation (total speaking time ~8 min 10 sec + Q&A), paired with a brief note of what each slide displays.\n", size=9.6, color=CHARCOAL)
    add_run(p_sub, "Presenter: ", size=9.6, color=NAVY, bold=True)
    add_run(p_sub, "Aditya Kumar (Reg. No: 2647203)  ·  Department of Computer Science, CHRIST (Deemed to be University)", size=9.6, color=CHARCOAL)

    for idx, slide in enumerate(prs.slides, 1):
        notes_raw = slide.notes_slide.notes_text_frame.text.strip() if slide.has_notes_slide else ""
        slide_title, slide_brief = SLIDE_BRIEFS[idx]
        time_tag, body_lines, cue_lines = parse_notes(notes_raw)
        add_slide_card(doc, idx, slide_title, slide_brief, time_tag, body_lines, cue_lines)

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
    print(f"Saved Presentation Script PDF -> {OUT_PDF} (pages={pages})")


if __name__ == "__main__":
    main()
