"""Generate the synthetic, project-owned Sprint 1 corpus samples.

All documents created by this script are synthetic EngiRAG samples.
They were created for Sprint 1 extraction experiments and may be
stored in this repository. Equipment values are test values, not
operating instructions for real equipment.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[3]
ORIGINALS = ROOT / "data" / "corpus" / "originals"
Amiri = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Regular.ttf"
Amiri_BOLD = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf"


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.drawString(15 * mm, 10 * mm, "EngiRAG synthetic Sprint 1 sample - not for operational use")
    canvas.restoreState()


def printed_footer(label):
    def draw(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7)
        canvas.drawString(15 * mm, 10 * mm, "EngiRAG synthetic Sprint 1 sample - not for operational use")
        canvas.drawRightString(195 * mm, 10 * mm, f"Printed page {label}")
        canvas.restoreState()
    return draw


def build_doc001():
    path = ORIGINALS / "DOC-001_P-101_centrifugal_pump_specification.pdf"
    styles = getSampleStyleSheet()
    h1 = styles["Heading1"]
    h2 = styles["Heading2"]
    body = styles["BodyText"]
    body.fontSize = 9.5
    body.leading = 13
    story = [
        Paragraph("Centrifugal Pump P-101 Specification", h1),
        Paragraph("Synthetic sample created for EngiRAG Sprint 1. Document ID: DOC-001. Version: Rev. A.", body),
        Spacer(1, 6 * mm),
        Paragraph("This cover page has no printed page number. Printed page numbers start on the next PDF page.", body),
        PageBreak(),
        Paragraph("1 Scope", h1),
        Paragraph(
            "This specification defines the test operating limits for centrifugal pump P-101 in the "
            "cooling-water test loop. P-101 shall operate at a rated flow of 45.0 m3/h and a rated "
            "head of 32.5 m. The maximum casing pressure is 10.0 bar at 80.0 degC.", body),
        Paragraph("2 Operating Requirements", h1),
        Paragraph("2.1 Duty Point", h2),
        Paragraph(
            "At the duty point, P-101 delivers 45.0 m3/h at 32.5 m head. The motor M-101 rated power "
            "is 7.5 kW and the rated speed is 2900 rpm. The minimum continuous stable flow is 18.0 m3/h.", body),
        Paragraph("2.2 Temperature Limits", h2),
        Paragraph(
            "The normal operating temperature range for P-101 is 20.0 to 60.0 degC. "
            "The alarm limit is 75.5 degC and the trip limit is 80.0 degC.", body),
        PageBreak(),
        Paragraph("3 Technical Data", h1),
        Paragraph("Table 1 - P-101 operating data", body),
    ]
    # Multi-level header: row 0 groups, row 1 columns. Equipment cell merged vertically.
    data = [
        ["Equipment", "Operating Data", "", "", "Electrical Data", ""],
        ["Equipment", "Parameter", "Value", "Unit", "Value", "Unit"],
        ["P-101", "Rated flow", "45.0", "m3/h", "-", "-"],
        ["P-101", "Rated head", "32.5", "m", "-", "-"],
        ["P-101 / M-101", "Rated speed", "2900", "rpm", "2900", "rpm"],
        ["P-101 / M-101", "Motor rated power", "-", "-", "7.5", "kW"],
        ["P-101", "Maximum casing pressure", "10.0", "bar", "-", "-"],
        ["P-101", "Trip temperature", "80.0", "degC", "-", "-"],
    ]
    table = Table(data, colWidths=[30 * mm, 48 * mm, 24 * mm, 20 * mm, 24 * mm, 20 * mm], repeatRows=2)
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.black),
        ("BACKGROUND", (0, 0), (-1, 1), colors.lightgrey),
        ("SPAN", (1, 0), (3, 0)),
        ("SPAN", (4, 0), (5, 0)),
        ("SPAN", (0, 2), (0, 3)),
        ("SPAN", (0, 6), (0, 7)),
        ("FONTNAME", (0, 0), (-1, 1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story += [
        table,
        Spacer(1, 5 * mm),
        Paragraph(
            "Note: In Table 1, the equipment cell P-101 is merged across the rated-flow and "
            "rated-head rows. The value 45.0 belongs to P-101, parameter Rated flow, unit m3/h.", body),
        Paragraph("4 Inspection", h1),
        Paragraph(
            "Before the test, check seal S-101 and bearing B-101. Record vibration for P-101 in mm/s. "
            "The alert value used in this synthetic sample is 4.5 mm/s.", body),
    ]
    doc = SimpleDocTemplate(str(path), pagesize=A4, topMargin=16 * mm, bottomMargin=16 * mm)

    def later_pages(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7)
        canvas.drawString(15 * mm, 10 * mm, "EngiRAG synthetic Sprint 1 sample - not for operational use")
        # PDF page 1 is the unnumbered cover, so printed page = PDF page - 1.
        canvas.drawRightString(195 * mm, 10 * mm, f"Printed page {canvas.getPageNumber() - 1}")
        canvas.restoreState()

    doc.build(story, onFirstPage=footer, onLaterPages=later_pages)
    return path


def build_doc005():
    path = ORIGINALS / "DOC-005_M-204_motor_datasheet.pdf"
    styles = getSampleStyleSheet()
    h1, h2, body = styles["Heading1"], styles["Heading2"], styles["BodyText"]
    body.fontSize = 9.5
    body.leading = 13
    story = [
        Paragraph("Induction Motor M-204 Datasheet", h1),
        Paragraph("Synthetic sample created for EngiRAG Sprint 1. Document ID: DOC-005. Version: Rev. B.", body),
        Paragraph("1 Rating", h1),
        Paragraph(
            "Motor M-204 is a three-phase induction motor. Rated output is 15.0 kW, rated voltage is "
            "400 V, rated current is 28.5 A, and rated speed is 1470 rpm. Efficiency at rated load is 91.2 %.", body),
        Paragraph("2 Nameplate Data", h1),
        Paragraph("Table 1 - M-204 nameplate data", body),
    ]
    data = [
        ["Equipment", "Parameter", "Value", "Unit"],
        ["M-204", "Rated output", "15.0", "kW"],
        ["M-204", "Rated voltage", "400", "V"],
        ["M-204", "Rated current", "28.5", "A"],
        ["M-204", "Rated speed", "1470", "rpm"],
        ["M-204", "Power factor", "0.85", "-"],
        ["M-204", "Efficiency", "91.2", "%"],
    ]
    table = Table(data, colWidths=[30 * mm, 55 * mm, 30 * mm, 25 * mm], repeatRows=1)
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("SPAN", (0, 1), (0, 3)),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
    ]))
    story += [table, PageBreak(), Paragraph("3 Cooling Arrangement", h1)]
    # Simple figure drawn as a table-based diagram placeholder with a caption.
    fig = Table([["M-204", "Fan COV-204", "Terminal box TB-204"]],
                colWidths=[35 * mm, 40 * mm, 45 * mm])
    fig.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.8, colors.black),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.black),
        ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    story += [
        fig,
        Paragraph("Figure 1 - M-204 cooling arrangement (synthetic diagram labels).", body),
        Paragraph(
            "The cooling fan COV-204 is fitted at the non-drive end. The temperature sensor TE-204 "
            "alarm limit is 130.0 degC for the winding in this synthetic sample.", body),
    ]
    doc = SimpleDocTemplate(str(path), pagesize=A4, topMargin=16 * mm, bottomMargin=16 * mm)
    doc.build(story, onFirstPage=printed_footer("1"), onLaterPages=printed_footer("2"))
    return path


def set_cell(cell, text, bold=False):
    cell.text = ""
    p = cell.paragraphs[0]
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(9)


def build_doc002():
    path = ORIGINALS / "DOC-002_CH-201_chiller_startup_procedure.docx"
    doc = Document()
    doc.add_heading("Chiller CH-201 Startup Procedure", level=0)
    doc.add_paragraph("Synthetic sample created for EngiRAG Sprint 1. Document ID: DOC-002. Version: Rev. 1.")
    doc.add_heading("1 Purpose", level=1)
    doc.add_paragraph(
        "This procedure describes the startup checks for chiller CH-201 in the synthetic test plant. "
        "CH-201 has a rated cooling capacity of 120.0 kW."
    )
    doc.add_heading("2 Pre-Start Checks", level=1)
    doc.add_heading("2.1 Cooling Water", level=2)
    doc.add_paragraph(
        "Confirm that pump P-201 is available. The chilled-water supply temperature setpoint is "
        "7.0 degC and the return temperature limit is 12.5 degC."
    )
    doc.add_heading("2.2 Electrical Supply", level=2)
    doc.add_paragraph("Confirm that motor M-201 supply voltage is 400 V. Record the starting current in A.")
    doc.add_heading("3 Operating Limits", level=1)
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, text in enumerate(["Equipment", "Parameter", "Value", "Unit"]):
        set_cell(hdr[i], text, bold=True)
    rows = [
        ("CH-201", "Rated cooling capacity", "120.0", "kW"),
        ("CH-201", "Chilled-water supply setpoint", "7.0", "degC"),
        ("CH-201", "Chilled-water return limit", "12.5", "degC"),
        ("P-201", "Rated flow", "21.5", "m3/h"),
    ]
    for equipment, parameter, value, unit in rows:
        cells = table.add_row().cells
        for i, text in enumerate([equipment, parameter, value, unit]):
            set_cell(cells[i], text)
    # Merge the CH-201 equipment cells (rows 1-3 in the table, 0-based).
    table.cell(1, 0).merge(table.cell(3, 0))
    doc.add_paragraph("Table 1 - CH-201 operating limits. The CH-201 equipment cell is merged across three rows.")
    doc.add_heading("4 Startup Steps", level=1)
    doc.add_paragraph("Step 1: Open valve XV-201. Step 2: Start pump P-201. Step 3: Start CH-201 and record the supply temperature after 10 min.")
    doc.save(path)
    return path


def build_doc006():
    path = ORIGINALS / "DOC-006_AR_pump_maintenance_checklist.docx"
    doc = Document()
    title = doc.add_heading("قائمة فحص صيانة المضخة P-101", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p = doc.add_paragraph("عينة مصطنعة أُنشئت لمشروع EngiRAG في Sprint 1. معرّف الوثيقة: DOC-006. الإصدار: Rev. A.")
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    h = doc.add_heading("1 الغرض", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p = doc.add_paragraph("تحدد هذه القائمة فحص المضخة P-101 قبل التشغيل التجريبي. ضغط التشغيل الاسمي هو 10.0 bar ودرجة حرارة التنبيه هي 75.5 degC.")
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    h = doc.add_heading("2 بنود الفحص", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, text in enumerate(["المعدة", "البند", "القيمة", "الوحدة"]):
        set_cell(hdr[i], text, bold=True)
    rows = [
        ("P-101", "ضغط التشغيل الاسمي", "10.0", "bar"),
        ("P-101", "درجة حرارة التنبيه", "75.5", "degC"),
        ("P-101", "حد الاهتزاز التنبيهي", "4.5", "mm/s"),
        ("S-101", "فحص التسرب", "لا يوجد", "-"),
    ]
    for row in rows:
        cells = table.add_row().cells
        for i, text in enumerate(row):
            set_cell(cells[i], text)
    table.cell(1, 0).merge(table.cell(3, 0))
    doc.save(path)
    return path


def scanned_page(path, lines, font_size=30, title_size=38):
    img = Image.new("RGB", (1240, 1754), (245, 242, 232))
    draw = ImageDraw.Draw(img)
    try:
        title_font = ImageFont.truetype(Amiri_BOLD, title_size)
        font = ImageFont.truetype(Amiri, font_size)
        small = ImageFont.truetype(Amiri, 22)
    except OSError:
        title_font = ImageFont.load_default()
        font = ImageFont.load_default()
        small = font
    y = 90
    for i, (text, kind) in enumerate(lines):
        use = title_font if kind == "title" else small if kind == "small" else font
        # Arabic and mixed text: right aligned; English: left aligned.
        is_arabic = any("\u0600" <= ch <= "\u06ff" for ch in text)
        if is_arabic:
            draw.text((1160, y), text, fill=(20, 20, 20), font=use, anchor="ra")
        else:
            draw.text((80, y), text, fill=(20, 20, 20), font=use)
        y += 78 if kind == "title" else 58
    # Scan effect: slight rotation, blur and border.
    img = img.rotate(0.6, expand=False, fillcolor=(238, 235, 226))
    img = img.filter(ImageFilter.GaussianBlur(radius=0.6))
    draw = ImageDraw.Draw(img)
    draw.rectangle([18, 18, 1222, 1736], outline=(120, 120, 120), width=3)
    img.save(path, dpi=(300, 300))
    return path


def build_scanned():
    doc003 = scanned_page(
        ORIGINALS / "DOC-003_AR_scanned_pump_page.png",
        [
            ("سجل فحص المضخة P-101", "title"),
            ("معرّف الوثيقة: DOC-003", "normal"),
            ("ضغط التشغيل المقاس: 9.8 bar", "normal"),
            ("درجة الحرارة المقاسة: 61.5 degC", "normal"),
            ("معدل التدفق المقاس: 44.6 m3/h", "normal"),
            ("حالة الختم S-101: لا يوجد تسرب ظاهر", "normal"),
            ("ملاحظة: هذه صفحة ممسوحة ضوئيًا مصطنعة للتجربة", "small"),
        ],
    )
    doc004 = scanned_page(
        ORIGINALS / "DOC-004_C-301_scanned_inspection_sheet.png",
        [
            ("Compressor C-301 Inspection Sheet", "title"),
            ("Document ID: DOC-004", "normal"),
            ("Measured discharge pressure: 12.4 bar", "normal"),
            ("Measured discharge temperature: 88.0 degC", "normal"),
            ("Oil pressure: 3.2 bar", "normal"),
            ("Vibration reading: 5.1 mm/s", "normal"),
            ("Inspector note: synthetic scanned page for Sprint 1 OCR test", "small"),
        ],
        font_size=27,
        title_size=34,
    )
    return doc003, doc004


def build_doc007(doc004):
    path = ORIGINALS / "DOC-007_P-401_mixed_pump_note.pdf"
    styles = getSampleStyleSheet()
    h1, body = styles["Heading1"], styles["BodyText"]
    body.fontSize = 9.5
    body.leading = 13
    from reportlab.platypus import Image as RLImage
    story = [
        Paragraph("Transfer Pump P-401 Mixed Document Note", h1),
        Paragraph("Synthetic sample created for EngiRAG Sprint 1. Document ID: DOC-007. Version: Rev. A.", body),
        Paragraph("1 Digital Page", h1),
        Paragraph(
            "Pump P-401 rated flow is 12.0 m3/h and rated head is 18.0 m. "
            "The next PDF page is a scanned image page and has no embedded text.", body),
        PageBreak(),
        Paragraph("Scanned page image follows. OCR is required for this page.", body),
        RLImage(str(doc004), width=170 * mm, height=240 * mm),
    ]
    doc = SimpleDocTemplate(str(path), pagesize=A4, topMargin=16 * mm, bottomMargin=16 * mm)
    doc.build(story, onFirstPage=printed_footer("1"), onLaterPages=printed_footer("2"))
    return path


def main():
    ORIGINALS.mkdir(parents=True, exist_ok=True)
    if Path(Amiri).exists():
        pdfmetrics.registerFont(TTFont("Amiri", Amiri))
    built = [build_doc001(), build_doc002(), build_doc005(), build_doc006()]
    doc003, doc004 = build_scanned()
    built += [doc003, doc004, build_doc007(doc004)]
    for path in built:
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
