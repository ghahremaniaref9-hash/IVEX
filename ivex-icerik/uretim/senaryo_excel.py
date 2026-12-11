"""Hikâye senaryosunu Excel'e yazar (IVEX hikâye planı Excel'iyle aynı görünüm).

Kullanım:  python3 senaryo_excel.py ../ayarlar/hikaye-senaryosu-2.json
JSON: baslik, alt, cikti ve satirlar. Her satır sırasıyla: Hikâye, Başlık, Görüntü / Video, Ekrandaki metin,
Seslendirme / Konuşma, Etkileşim etiketi, Not. Boş bırakılan hücreler boş kalır.
"""
import json
import math
import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marka import repo  # noqa: E402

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


def main():
    cfg = json.load(open(sys.argv[1], encoding="utf-8"))
    out = repo(cfg["cikti"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    build(cfg).save(out)
    print("kaydedildi:", os.path.relpath(out, repo()))


if __name__ == "__main__":
    main()
