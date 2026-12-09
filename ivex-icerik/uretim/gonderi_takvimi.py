"""Gönderi takvimi görseli (Farsça örnekten Türkçeye, miladi takvimle).

Kullanım:  python3 gonderi_takvimi.py [ayar.json]
Varsayılan ayar: ivex-icerik/ayarlar/gonderi-takvimi-aralik-2026.json
Gönderilen Farsça görsel taban olarak kullanılır: mor arka plan, yapraklar ve 3D çizimler (takvim, klaket, fotoğraf)
olduğu gibi kalır. Yazılı kısımlar Türkçe yeniden çizilir: tablo soldan sağa (Tarih · Gün · Paylaşım saati ·
İçerik türü), başlık, tarih aralığı ve özet kutusu. Klaket, kırmızı nokta ve fotoğraf simgeleri tabanın kendisinden
kesilir. Özet sayıları tablodan hesaplanır. Tabloyu aynı adla Markdown olarak da yazar (.md).
İçerik türleri: reels, karusel, kapali (o gün gönderi yok).
"""
import datetime as dt
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hikaye_programi import AYLAR, GUNLER, IRAN_AYLARI  # noqa: E402
from marka import font, repo  # noqa: E402

S = 2                                          # drawn at 2x on the enlarged base, then reduced
INK = (38, 20, 56)
WHITE = (255, 255, 255)
ROW_FILL = {"reels": (234, 228, 248), "kapali": (248, 214, 232), "karusel": (226, 240, 228)}
COLS = [50, 182, 342, 532, 764]                # table columns, left to right
ROW_TOP, ROW_STEP = 89, 39.15
LABEL = {"reels": "Reels", "karusel": "Karusel", "kapali": "Kapalı"}
# icons cut from the original table: (box, a background pixel next to it)
ICON_SRC = {"reels": ((118, 89, 160, 128), (104, 108)), "kapali": ((124, 254, 158, 285), (104, 268)),
            "karusel": ((103, 291, 149, 325), (160, 308))}


def s(v):
    return round(v * S)


def b(x0, y0, x1, y1):
    return (s(x0), s(y0), s(x1), s(y1))


def f(weight, size):
    return font(weight, s(size))


def gradient(size, c0, c1, horizontal=True):
    w, h = size
    t = np.linspace(0, 1, w if horizontal else h)
    row = np.array(c0, float)[None] * (1 - t[:, None]) + np.array(c1, float)[None] * t[:, None]
    a = np.broadcast_to(row[None], (h, w, 3)) if horizontal else np.broadcast_to(row[:, None], (h, w, 3))
    return Image.fromarray(a.astype(np.uint8)).convert("RGBA")


def filled(c, box, radius, fill, outline=None, width=0, shadow=0):
    """Rounded box; fill is a colour or a pair of colours (left to right gradient)."""
    x0, y0, x1, y1 = b(*box)
    if shadow:
        sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + s(3), x1, y1 + s(3)), radius=s(radius),
                                             fill=(50, 10, 80, shadow))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(s(6))))
    m = Image.new("L", (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), radius=s(radius), fill=255)
    layer = (gradient((x1 - x0, y1 - y0), *fill) if isinstance(fill[0], tuple)
             else Image.new("RGBA", (x1 - x0, y1 - y0), fill + (255,) if len(fill) == 3 else fill))
    c.paste(layer, (x0, y0), m)
    if outline:
        ImageDraw.Draw(c).rounded_rectangle((x0, y0, x1, y1), radius=s(radius), outline=outline, width=s(width))


def fit(d, text, weight, size, width):
    while size > 12 and d.textlength(text, font=f(weight, size)) > s(width):
        size -= 1
    return f(weight, size)


def cut_icon(src, kind):
    box, bg_xy = ICON_SRC[kind]
    crop = np.asarray(src.crop(box).convert("RGB")).astype(float)
    bg = np.array(src.getpixel(bg_xy), float)
    dist = np.sqrt(((crop - bg) ** 2).sum(2))
    alpha = np.clip((dist - 16) / 34, 0, 1) * 255
    icon = Image.fromarray(np.dstack([crop, alpha]).astype(np.uint8), "RGBA")
    return icon.resize((icon.width * S, icon.height * S), Image.LANCZOS)


def inpaint_vertical(c, box):
    """Remove text from a smooth gradient: every column is refilled between the pixels above and below it."""
    x0, y0, x1, y1 = b(*box)
    a = np.asarray(c).astype(float)
    top, bot = a[y0 - 1, x0:x1], a[y1, x0:x1]
    t = np.linspace(0, 1, y1 - y0)[:, None, None]
    a[y0:y1, x0:x1] = top[None] * (1 - t) + bot[None] * t
    patch = Image.fromarray(a[y0:y1, x0:x1].astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(s(1.5)))
    c.paste(patch, (x0, y0))


def render(cfg):
    src = Image.open(repo(cfg["taban"])).convert("RGB")
    W, H = src.size
    c = src.resize((W * S, H * S), Image.LANCZOS).convert("RGBA")
    icons = {k: cut_icon(src, k) for k in ICON_SRC}
    rows = cfg["gunler"]

    # ── table ──
    filled(c, (44, 34, 770, 808), 22, (246, 242, 252), (255, 255, 255, 235), 3, shadow=70)
    filled(c, (50, 40, 764, 92), 18, ((90, 40, 146), (126, 74, 192)))
    d = ImageDraw.Draw(c)
    d.rectangle(b(50, 70, 764, 89), fill=None)
    hf = f("Bold", 21)
    for (x0, x1), t in zip(zip(COLS, COLS[1:]), ("Tarih", "Gün", "Paylaşım saati", "İçerik türü")):
        d.text((s((x0 + x1) / 2), s(65)), t, font=hf, fill=WHITE, anchor="mm")
    for x in COLS[1:-1]:
        d.line(b(x, 48, x, 84), fill=(255, 255, 255, 110), width=s(1.5))
    tf, timef = f("Bold", 21), f("ExtraBold", 23)
    for i, e in enumerate(rows):
        day = dt.date.fromisoformat(e[0])
        kind = e[1]
        y0 = ROW_TOP + i * ROW_STEP
        y1 = y0 + ROW_STEP
        last = i == len(rows) - 1
        if last:
            filled(c, (50, y0, 764, y1 + 4), 16, ROW_FILL[kind])
            filled(c, (50, y0, 764, y1 - 10), 0, ROW_FILL[kind])
        else:
            filled(c, (50, y0, 764, y1), 0, ROW_FILL[kind])
        d = ImageDraw.Draw(c)
        if i:
            d.line(b(50, y0, 764, y0), fill=WHITE, width=s(2))
        for x in COLS[1:-1]:
            d.line(b(x, y0, x, y1 + (4 if last else 0)), fill=WHITE, width=s(2))
        cy = (y0 + y1) / 2 + 1
        d.text((s((COLS[0] + COLS[1]) / 2), s(cy)), f"{day.day} {AYLAR[day.month - 1]}", font=tf, fill=INK,
               anchor="mm")
        d.text((s((COLS[1] + COLS[2]) / 2), s(cy)), GUNLER[day.weekday()], font=tf, fill=INK, anchor="mm")
        d.text((s((COLS[2] + COLS[3]) / 2), s(cy)), e[2] if kind != "kapali" else "—", font=timef, fill=INK,
               anchor="mm")
        label, icon = LABEL[kind], icons[kind]
        tw = d.textlength(label, font=tf) / S
        gw = tw + 12 + icon.width / S
        x = (COLS[3] + COLS[4]) / 2 - gw / 2
        d.text((s(x), s(cy)), label, font=tf, fill=INK, anchor="lm")
        c.alpha_composite(icon, (s(x + tw + 12), s(cy) - icon.height // 2))

    # ── title panel: keep the panel and the calendar, rewrite the title and the date pill ──
    inpaint_vertical(c, (803, 52, 1116, 116))
    d = ImageDraw.Draw(c)
    title_f = fit(d, cfg["baslik"], "ExtraBold", 40, 272)
    d.text((s(822), s(84)), cfg["baslik"], font=title_f, fill=WHITE, anchor="lm")
    filled(c, (826, 117, 1090, 181), 30, ((242, 236, 253), (212, 198, 242)), (255, 255, 255, 220), 2, shadow=60)
    d = ImageDraw.Draw(c)
    d.text((s(958), s(150)), cfg["aralik"], font=fit(d, cfg["aralik"], "ExtraBold", 28, 230), fill=(62, 26, 100),
           anchor="mm")

    # ── summary panel ──
    counts = {k: sum(1 for e in rows if e[1] == k) for k in ROW_FILL}
    summary = [(None, "Toplam gönderi:", counts["reels"] + counts["karusel"]), ("reels", "Reels:", counts["reels"]),
               ("karusel", "Karusel gönderi:", counts["karusel"]), ("kapali", "Kapalı günler:", counts["kapali"])]
    filled(c, (784, 216, 1244, 590), 28, (241, 235, 252), (255, 255, 255, 240), 3, shadow=70)
    filled(c, (826, 236, 1204, 290), 26, ((76, 30, 122), (116, 64, 178)), shadow=60)
    d = ImageDraw.Draw(c)
    d.text((s(1015), s(263)), cfg["ozet_baslik"], font=fit(d, cfg["ozet_baslik"], "Bold", 25, 340), fill=WHITE,
           anchor="mm")
    nf = f("ExtraBold", 32)
    for k, (kind, label, n) in enumerate(summary):
        cy = 330 + k * 70.5
        filled(c, (806, cy - 30, 1224, cy + 30), 30, (251, 248, 254), (226, 214, 242), 2, shadow=40)
        filled(c, (1106, cy - 24, 1210, cy + 24), 14, ((96, 44, 150), (70, 26, 112)))
        d = ImageDraw.Draw(c)
        x = 828
        if kind:
            ic = icons[kind]
            c.alpha_composite(ic, (s(x), s(cy) - ic.height // 2))
            x += ic.width / S + 12
        d.text((s(x), s(cy + 1)), label, font=fit(d, label, "Bold", 25, 1092 - x), fill=INK, anchor="lm")
        d.text((s(1158), s(cy + 1)), str(n), font=nf, fill=WHITE, anchor="mm")
    return c.resize((W, H), Image.LANCZOS).convert("RGB")


def table_md(cfg, out_md):
    iran_day, m = cfg["ilk_iran_gunu"]
    rows = cfg["gunler"]
    lines = [f"# {cfg['baslik']} · {cfg['aralik']}", "", f"Kaynak: {cfg['kaynak']}.", "",
             "| Tarih | Gün | Paylaşım saati | İçerik türü | İran takvimi |", "|---|---|---|---|---|"]
    for e in rows:
        day = dt.date.fromisoformat(e[0])
        lines.append(f"| {day.day} {AYLAR[day.month - 1]} {day.year} | {GUNLER[day.weekday()]} | "
                     f"{e[2] if e[1] != 'kapali' else '—'} | {LABEL[e[1]]} | {iran_day} {m} |")
        iran_day += 1
        if iran_day > 30:
            iran_day, m = 1, IRAN_AYLARI[IRAN_AYLARI.index(m) + 1]
    n = {k: sum(1 for e in rows if e[1] == k) for k in ROW_FILL}
    lines += ["", f"**{cfg['ozet_baslik']}:** toplam gönderi {n['reels'] + n['karusel']} · Reels {n['reels']} · "
              f"Karusel {n['karusel']} · kapalı gün {n['kapali']}", ""]
    open(out_md, "w", encoding="utf-8").write("\n".join(lines))
    print("kaydedildi:", os.path.relpath(out_md, repo()))


def main():
    conf = sys.argv[1] if len(sys.argv) > 1 else repo("ivex-icerik", "ayarlar", "gonderi-takvimi-aralik-2026.json")
    cfg = json.load(open(conf, encoding="utf-8"))
    out = repo(cfg["cikti"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    render(cfg).save(out, quality=95)
    print("kaydedildi:", os.path.relpath(out, repo()))
    table_md(cfg, out.rsplit(".", 1)[0] + ".md")


if __name__ == "__main__":
    main()
