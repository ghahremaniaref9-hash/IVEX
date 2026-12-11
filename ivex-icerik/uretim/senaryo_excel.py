"""Hikâye senaryosunu Excel'e ve PDF'e yazar (IVEX hikâye planı Excel'iyle aynı görünüm).

Kullanım:  python3 senaryo_excel.py ../ayarlar/hikaye-senaryosu-2.json
Çıktı: JSON'daki .xlsx ve yanında aynı adla .pdf (A4 yatay, aynı tablo; emojiler renkli çizilir).
JSON: baslik, alt, cikti ve satirlar. Her satır sırasıyla: Hikâye, Başlık, Görüntü / Video, Ekrandaki metin,
Seslendirme / Konuşma, Etkileşim etiketi, Not. Boş bırakılan hücreler boş kalır.
"""
import html
import json
import math
import os
import re
import sys
import tempfile

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.colors import Color
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marka import HERE, repo  # noqa: E402

HEAD = ["Hikâye", "Başlık", "Görüntü / Video", "Ekrandaki metin", "Seslendirme / Konuşma", "Etkileşim etiketi", "Not"]
WIDTHS = [12, 24, 36, 52, 52, 30, 30]


def lines(text, width):
    if not text:
        return 1
    per = max(1, int(width * 1.15))
    return sum(max(1, math.ceil(len(p) / per)) for p in text.split("\n"))


def build(cfg):
    wb = Workbook()
    ws = wb.active
    ws.title = cfg.get("sayfa", "Hikaye Senaryosu")[:31]
    thin = Side(style="thin", color="BFBFBF")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    for i, w in enumerate(WIDTHS):
        ws.column_dimensions[chr(65 + i)].width = w
    ws.merge_cells("A1:G1")
    ws["A1"] = cfg["baslik"]
    ws["A1"].font = Font(name="Arial", size=16, bold=True, color="000000")
    ws["A1"].fill = PatternFill("solid", fgColor="DAFF2E")
    ws["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 34
    ws.merge_cells("A2:G2")
    ws["A2"] = cfg["alt"]
    ws["A2"].font = Font(name="Arial", size=10, color="404040")
    ws["A2"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 20
    hr = 4
    for j, h in enumerate(HEAD, 1):
        c = ws.cell(row=hr, column=j, value=h)
        c.font = Font(name="Arial", size=11, bold=True, color="DAFF2E")
        c.fill = PatternFill("solid", fgColor="000000")
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = border
    ws.row_dimensions[hr].height = 26
    for i, row in enumerate(cfg["satirlar"]):
        r = hr + 1 + i
        for j, v in enumerate(row, 1):
            c = ws.cell(row=r, column=j, value=v or None)
            c.font = Font(name="Arial", size=11, bold=j in (1, 2))
            c.alignment = Alignment(horizontal="center" if j == 1 else "left", vertical="center", wrap_text=True)
            c.border = border
        ws.row_dimensions[r].height = max(34, 15 * max(lines(v, WIDTHS[j]) for j, v in enumerate(row)) + 12)
    ws.freeze_panes = f"A{hr + 1}"
    ws.sheet_view.zoomScale = 90
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return wb


# ── PDF ──────────────────────────────────────────────────────────────────────────────────────────────
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
LIME_C = Color(218 / 255, 255 / 255, 46 / 255)
GRID = Color(191 / 255, 191 / 255, 191 / 255)
PDF_WIDTHS = [23, 28, 44, 60, 60, 32, 26]          # mm, A4 landscape minus 12 mm margins
_emoji_dir = tempfile.mkdtemp(prefix="emoji-")
_emoji_png = {}


def emoji_png(ch):
    """Colour emoji as a PNG (Noto Color Emoji is a bitmap font drawn at 109 px)."""
    if ch not in _emoji_png:
        f = ImageFont.truetype(EMOJI_FONT, 109)
        im = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox())
        path = os.path.join(_emoji_dir, f"{ord(ch):x}.png")
        im.save(path)
        _emoji_png[ch] = path
    return _emoji_png[ch]


def markup(text, size):
    out = []
    for part in re.split(f"({EMOJI.pattern})", text or ""):
        if EMOJI.fullmatch(part):
            out.append(f'<img src="{emoji_png(part)}" width="{size * 1.15:.1f}" height="{size * 1.15:.1f}" '
                       f'valign="-2"/>')
        else:
            out.append(html.escape(part, quote=False).replace("\n", "<br/>"))
    return "".join(out)


def fonts():
    folder = os.path.join(HERE, "fonts")
    for name, file in (("M-Med", "Montserrat_500Medium.ttf"), ("M-Semi", "Montserrat_600SemiBold.ttf"),
                       ("M-Bold", "Montserrat_700Bold.ttf"), ("M-XB", "Montserrat_800ExtraBold.ttf")):
        if name not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(TTFont(name, os.path.join(folder, file)))


def build_pdf(cfg, path):
    fonts()
    body = ParagraphStyle("b", fontName="M-Med", fontSize=8.4, leading=10.8)
    bold = ParagraphStyle("bb", parent=body, fontName="M-Bold")
    first = ParagraphStyle("f", parent=bold, alignment=1)
    head = ParagraphStyle("h", fontName="M-Bold", fontSize=9, leading=11, textColor=LIME_C, alignment=1)
    rows = [[Paragraph(markup(h, 9), head) for h in HEAD]]
    for r in cfg["satirlar"]:
        rows.append([Paragraph(markup(v, 8.4), first if j == 0 else bold if j == 1 else body)
                     for j, v in enumerate(r)])
    table = Table(rows, colWidths=[w * mm for w in PDF_WIDTHS], repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), Color(0, 0, 0)),
        ("GRID", (0, 0), (-1, -1), 0.5, GRID),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    title = ParagraphStyle("t", fontName="M-XB", fontSize=15, leading=19)
    sub = ParagraphStyle("s", fontName="M-Med", fontSize=8.5, leading=11, textColor=Color(0.25, 0.25, 0.25))
    band = Table([[Paragraph(html.escape(cfg["baslik"]), title)]], colWidths=[sum(PDF_WIDTHS) * mm])
    band.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIME_C), ("LEFTPADDING", (0, 0), (-1, -1), 8),
                              ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))

    def footer(c, doc):
        c.saveState()
        c.setFont("M-Med", 7.5)
        c.setFillColor(Color(0.45, 0.45, 0.45))
        c.drawString(12 * mm, 7 * mm, "IVEX Medya  ·  www.ivex.com.tr")
        c.drawRightString(landscape(A4)[0] - 12 * mm, 7 * mm, f"Sayfa {doc.page}")
        c.restoreState()

    doc = SimpleDocTemplate(path, pagesize=landscape(A4), leftMargin=12 * mm, rightMargin=12 * mm,
                            topMargin=12 * mm, bottomMargin=14 * mm, title=cfg["baslik"], author="IVEX Medya")
    doc.build([band, Spacer(1, 2.5 * mm), Paragraph(html.escape(cfg["alt"]), sub), Spacer(1, 4 * mm), table],
              onFirstPage=footer, onLaterPages=footer)


def main():
    cfg = json.load(open(sys.argv[1], encoding="utf-8"))
    out = repo(cfg["cikti"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    build(cfg).save(out)
    print("kaydedildi:", os.path.relpath(out, repo()))
    pdf = out.rsplit(".", 1)[0] + ".pdf"
    build_pdf(cfg, pdf)
    print("kaydedildi:", os.path.relpath(pdf, repo()))


if __name__ == "__main__":
    main()
