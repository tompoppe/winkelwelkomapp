"""UX-602. Print only the detached, successfully checked schedule."""
from datetime import date, datetime
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

import reportlab
from PIL import Image
from django.conf import settings
from django.utils.formats import date_format
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Table, TableStyle

NAVY = colors.HexColor("#103b8b")
INK = colors.HexColor("#17233b")
WIDTH, HEIGHT = A4
FONTS = Path(reportlab.__file__).parent / "fonts"
pdfmetrics.registerFont(TTFont("Vera", str(FONTS / "Vera.ttf")))
pdfmetrics.registerFont(TTFont("VeraBold", str(FONTS / "VeraBd.ttf")))


# US-601, US-602 — ReportLab interprets paragraph markup. Escape names and task labels before
# layout.
def text(value, size=10, bold=False):
    style = ParagraphStyle("cell", fontName="VeraBold" if bold else "Vera",
                           fontSize=size, leading=size + 4, textColor=NAVY if bold else INK)
    return Paragraph(escape(value), style)


# US-601, US-602 — Group by local start day and repeat the occurrence and column headings if a
# long table must split.
def activity_table(activity, new_day, width):
    start, end = (datetime.fromisoformat(activity[key]) for key in ("start", "end"))
    finish = end.strftime("%H:%M" if end.date() == start.date() else "%d/%m/%Y %H:%M")
    rows = []
    if new_day:
        rows.append([text(date_format(start, "l j F Y").capitalize(), 13, True), "", ""])
    rows.append([text(f'{activity["name"]} · {start:%H:%M} – {finish}', 11, True), "", ""])
    header = len(rows)
    rows.append([text(title, 10, True) for title in ("Taak", "Vrijwilligers", "Open plaatsen")])
    for task in activity["tasks"].values():
        rows.append([text(task["name"]), text(", ".join(task["people"].values()) or "—"), task["open"]])
    style = TableStyle([
        *(("SPAN", (0, i), (-1, i)) for i in range(header)),
        ("BACKGROUND", (0, header), (-1, header), colors.HexColor("#eaf1fc")),
        ("LINEBELOW", (0, header), (-1, -1), .45, colors.HexColor("#bbc6d6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTNAME", (0, 0), (-1, -1), "Vera"),
        ("ALIGN", (2, header + 1), (2, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ])
    return Table(rows, colWidths=[width * .29, width * .49, width * .22], style=style,
                 repeatRows=header + 1, splitInRow=1, spaceAfter=12)


# US-601, US-602 — Render the final checked values once. Preview and download share these bytes
# even after later schedule edits.
def render_pdf(snapshot, generated):
    output = BytesIO()
    doc = SimpleDocTemplate(output, pagesize=A4, leftMargin=34, rightMargin=34,
                            topMargin=106, bottomMargin=66, title="Winkel Welkom — Planning",
                            author="Winkel Welkom")
    period = " – ".join(date.fromisoformat(d).strftime("%d/%m/%Y") for d in snapshot["period"])
    with Image.open(settings.BASE_DIR / "static" / "winkel-welkom.webp") as image:
        image.thumbnail((180, 180))
        logo = ImageReader(image.copy())

    # US-601, US-602 — Repeat the period and generation time so individual printed pages identify
    # their snapshot.
    def page(canvas, document):
        canvas.saveState()
        canvas.drawImage(logo, WIDTH - 100, HEIGHT - 90, 60, 60, mask="auto", preserveAspectRatio=True)
        canvas.setFillColor(NAVY)
        canvas.setFont("VeraBold", 17)
        canvas.drawString(40, HEIGHT - 48, "Winkel Welkom — Planning")
        canvas.setFillColor(INK)
        canvas.setFont("Vera", 10)
        canvas.drawString(40, HEIGHT - 69, "Periode  " + period)
        canvas.drawString(40, HEIGHT - 85, f"Aangemaakt op  {generated:%d/%m/%Y om %H:%M}")
        canvas.setStrokeColor(NAVY)
        canvas.line(40, 58, WIDTH - 40, 58)
        canvas.setFont("Vera", 9)
        canvas.drawString(40, 41, "Dit rapport is een momentopname. Raadpleeg de applicatie voor de meest")
        canvas.drawString(40, 28, "recente planning.")
        canvas.setFont("VeraBold", 9)
        canvas.drawRightString(WIDTH - 40, 35, f"Pagina {document.page}")
        canvas.restoreState()

    story = []
    previous = None
    for activity in snapshot["schedule"].values():
        day = activity["start"][:10]
        story.append(KeepTogether([activity_table(activity, day != previous, doc.width - 12)]))
        previous = day
    doc.build(story, onFirstPage=page, onLaterPages=page)
    return output.getvalue()
