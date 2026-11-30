"""Konuşma metnini IVEX görünümünde A4 PDF'e çevirir.

Kullanım:  python3 metin_pdf.py
Girdi: strateji-videosu-altyazi-metin.txt (satır başına bir cümle) ve satırların videodaki başlangıç zamanları.
Çıktı: strateji-videosu-konusma-metni.pdf
"""
import os
import re

from reportlab.lib.colors import Color
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "ivex-icerik", "uretim", "fonts")
LOGO = os.path.join(HERE, "..", "ivex-icerik", "uretim", "ivex-logo.png")
SRC = os.path.join(HERE, "strateji-videosu-altyazi-metin.txt")
OUT = os.path.join(HERE, "strateji-videosu-konusma-metni.pdf")

for name, file in (("M-Med", "Montserrat_500Medium.ttf"), ("M-Semi", "Montserrat_600SemiBold.ttf"),
                   ("M-Bold", "Montserrat_700Bold.ttf"), ("M-XB", "Montserrat_800ExtraBold.ttf")):
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, file)))

GREEN_DARK = Color(5 / 255, 22 / 255, 11 / 255)
GREEN = Color(12 / 255, 52 / 255, 24 / 255)
LIME = Color(218 / 255, 255 / 255, 46 / 255)
INK = Color(22 / 255, 30 / 255, 24 / 255)
GREY = Color(110 / 255, 122 / 255, 112 / 255)
RULE = Color(222 / 255, 228 / 255, 222 / 255)

# start time of each line in the video (seconds); lines 16 and 17 form one sentence
TIMES = [0.0, 5.54, 8.64, 12.74, 15.16, 19.80, 24.36, 27.52, 33.62, 38.36, 46.69, 50.37, 55.31, 59.31, 64.15, 71.11]
TITLE = "Strateji Videosu"
SUB = "Konuşma metni  ·  1 dk 19 sn"


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def markup(line):
    line = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    line = re.sub(r"^(Adım \d+:)", r'<font name="M-XB" color="#0C3418">\1</font>', line)
    return line.replace("“STRATEJİ”", '<font name="M-XB" color="#0C3418">“STRATEJİ”</font>')


def page(c, doc):
    w, h = A4
    c.saveState()
    c.setFillColor(GREEN_DARK)
    c.rect(0, h - 30 * mm, w, 30 * mm, stroke=0, fill=1)
    c.setFillColor(LIME)
    c.rect(0, h - 30 * mm - 1.6 * mm, w, 1.6 * mm, stroke=0, fill=1)
    lh = 10 * mm
    c.drawImage(LOGO, 18 * mm, h - 15 * mm - lh / 2, width=lh * 655 / 220, height=lh, mask="auto")
    c.setFillColor(Color(1, 1, 1, 0.85))
    c.setFont("M-Semi", 9)
    c.drawRightString(w - 18 * mm, h - 16.5 * mm, "IVEX MEDYA")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.6)
    c.line(18 * mm, 16 * mm, w - 18 * mm, 16 * mm)
    c.setFillColor(GREY)
    c.setFont("M-Med", 8)
    c.drawString(18 * mm, 11 * mm, "IVEX Medya  ·  www.ivex.com.tr")
    c.drawRightString(w - 18 * mm, 11 * mm, f"Sayfa {doc.page}")
    c.restoreState()


def main():
    lines = [l.strip() for l in open(SRC, encoding="utf-8") if l.strip()]
    lines = lines[:15] + [" ".join(lines[15:])]          # the closing call to action is one sentence
    assert len(lines) == len(TIMES), (len(lines), len(TIMES))
    title = ParagraphStyle("t", fontName="M-XB", fontSize=24, leading=28, textColor=INK)
    sub = ParagraphStyle("s", fontName="M-Med", fontSize=10.5, leading=14, textColor=GREY)
    body = ParagraphStyle("b", fontName="M-Med", fontSize=11, leading=16.5, textColor=INK, alignment=TA_LEFT)
    time = ParagraphStyle("tm", fontName="M-Bold", fontSize=9, leading=16.5, textColor=GREY)
    rows = [[Paragraph(mmss(t), time), Paragraph(markup(l), body)] for t, l in zip(TIMES, lines)]
    table = Table(rows, colWidths=[16 * mm, None])
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, RULE),
    ]))
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=42 * mm,
                            bottomMargin=22 * mm, title=f"{TITLE} - Konuşma metni", author="IVEX Medya")
    doc.build([Paragraph(TITLE, title), Spacer(1, 2 * mm), Paragraph(SUB, sub), Spacer(1, 8 * mm), table],
              onFirstPage=page, onLaterPages=page)
    print("kaydedildi:", os.path.relpath(OUT, os.path.join(HERE, "..")))


if __name__ == "__main__":
    main()
