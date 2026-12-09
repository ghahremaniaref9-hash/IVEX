"""Hikâye programı görseli (Farsça örnekten Türkçeye, miladi takvimle).

Kullanım:  python3 hikaye_programi.py [ayar.json]
Varsayılan ayar: ivex-icerik/ayarlar/hikaye-programi-aralik-2026.json
Tasarım, gönderilen Farsça görselin aynısıdır (pembe zemin, yuvarlak kutular, simgeler); yalnızca yön soldan sağa
çevrildi: tarih solda, gün ortada, paylaşım sağda, simge kutunun sağ ucunda.
Ayrıca tabloyu aynı adla Markdown olarak yazar (.md).
Paylaşım türleri: toplu (o günün hikâyeleri belirtilen saatte birlikte), aralik (saat aralığına yayarak),
tek (gün içinde tek hikâye), kapali (paylaşım yok).
"""
import datetime as dt
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marka import HERE, font, repo  # noqa: E402

W, H, S = 1080, 1440, 2                       # drawn at 2x, then reduced for smooth lines
BG = (250, 228, 230)
FRAME = (170, 135, 141)
MAROON = (129, 19, 58)
INK = (25, 10, 14)
DATE_FILL, DATE_EDGE = (240, 176, 176), (226, 150, 152)
DAY_FILL, DAY_EDGE = (253, 214, 217), (238, 182, 186)
ENTRY_FILL, ENTRY_EDGE = (250, 245, 242), (60, 40, 46)
OFF_FILL = (217, 215, 216)
TEK_FILL, TEK_EDGE, TEK_TEXT = (237, 213, 249), (88, 40, 100), (104, 34, 118)
CLOCK, POWER, T_COL = (120, 20, 55), (78, 76, 78), (102, 23, 112)
GUNLER = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım",
         "Aralık"]
IRAN_AYLARI = ["Ferverdin", "Ordibehişt", "Hordad", "Tir", "Mordad", "Şehriver", "Mehr", "Aban", "Azer", "Dey",
               "Behmen", "Esfend"]
SERIF = os.path.join(HERE, "fonts", "PlayfairDisplay_Variable.ttf")


def s(v):
    return round(v * S)


def box(x0, y0, x1, y1):
    return (s(x0), s(y0), s(x1), s(y1))


def f(weight, size):
    return font(weight, s(size))


def shadowed_pill(c, b, fill, edge, width=1.6, radius=None, blur=4, alpha=45):
    x0, y0, x1, y1 = b
    r = radius if radius is not None else (y1 - y0) / 2
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle(box(x0, y0 + 2, x1, y1 + 2), radius=s(r), fill=(120, 40, 60, alpha))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(s(blur))))
    ImageDraw.Draw(c).rounded_rectangle(box(x0, y0, x1, y1), radius=s(r), fill=fill, outline=edge, width=s(width))


def text_c(d, xy, t, fnt, fill):
    d.text((s(xy[0]), s(xy[1])), t, font=fnt, fill=fill, anchor="mm")


# ── icons ────────────────────────────────────────────────────────────────────────────────────────────
def icon_power(d, cx, cy, r=13, col=POWER):
    d.arc(box(cx - r, cy - r, cx + r, cy + r), start=-50, end=230, fill=col, width=s(3.4))
    d.line(box(cx, cy - r - 2, cx, cy - 2), fill=col, width=s(3.4))


def icon_clock(d, cx, cy, r=14, col=CLOCK):
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), outline=col, width=s(3.4))
    d.line(box(cx, cy, cx, cy - r * 0.6), fill=col, width=s(3.2))
    d.line(box(cx, cy, cx + r * 0.45, cy + r * 0.12), fill=col, width=s(3.2))


def icon_layers(d, cx, cy, w=30):
    """Three stacked diamonds, light pink on top to maroon at the bottom."""
    h = w * 0.42
    for k, col in enumerate(((130, 30, 80), (196, 70, 120), (240, 150, 185))):
        y = cy + 7 - k * 7
        pts = [(cx - w / 2, y), (cx, y - h / 2), (cx + w / 2, y), (cx, y + h / 2)]
        d.polygon([(s(x), s(yy)) for x, yy in pts], fill=col, outline=(110, 20, 60), width=s(1.4))


def icon_t(d, cx, cy, size=34, col=T_COL):
    fnt = ImageFont.truetype(SERIF, s(size))
    try:
        fnt.set_variation_by_axes([800])
    except Exception:
        pass
    d.text((s(cx), s(cy)), "T", font=fnt, fill=col, anchor="mm")


ICONS = {"kapali": icon_power, "aralik": icon_clock, "toplu": icon_layers, "tek": icon_t}


# ── decorations ──────────────────────────────────────────────────────────────────────────────────────
def heart(c, cx, cy, size, angle, col=(150, 40, 80), width=2.6):
    lay = Image.new("RGBA", (s(size * 2.4), s(size * 2.4)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = []
    for i in range(120):
        t = 2 * math.pi * i / 120
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((lay.width / 2 + s(x * size / 34), lay.height / 2 + s(y * size / 34)))
    d.line(pts + [pts[0]], fill=col, width=s(width), joint="curve")
    lay = lay.rotate(angle, resample=Image.BICUBIC)
    c.alpha_composite(lay, (s(cx) - lay.width // 2, s(cy) - lay.height // 2))


def sparkle(d, cx, cy, r, col=(140, 40, 75), width=2.4):
    pts = []
    for i in range(81):
        t = 2 * math.pi * i / 80
        pts.append((s(cx + r * math.cos(t) ** 3), s(cy + r * math.sin(t) ** 3)))
    d.line(pts, fill=col, width=s(width), joint="curve")


def calendar(c, cx, cy, size=84, angle=-12, col=(110, 30, 60)):
    lay = Image.new("RGBA", (s(size * 1.5), s(size * 1.5)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    o = s(size * 0.25)
    sz = s(size)
    d.rounded_rectangle((o, o + s(8), o + sz, o + sz), radius=s(12), fill=(253, 238, 240), outline=col, width=s(3))
    d.rectangle((o, o + s(8), o + sz, o + s(28)), fill=col)
    for k in range(4):
        x = o + s(16 + k * 17.5)
        d.rounded_rectangle((x - s(3), o - s(2), x + s(3), o + s(16)), radius=s(3), fill=(253, 238, 240), outline=col,
                            width=s(2.2))
    for r in range(3):
        for k in range(4):
            x, y = o + s(12 + k * 17.5), o + s(38 + r * 14)
            d.rectangle((x, y, x + s(9), y + s(8)), fill=col)
    lay = lay.rotate(angle, resample=Image.BICUBIC)
    c.alpha_composite(lay, (s(cx) - lay.width // 2, s(cy) - lay.height // 2))


# ── content ──────────────────────────────────────────────────────────────────────────────────────────
def label(entry):
    kind = entry[1]
    if kind == "kapali":
        return "Kapalı"
    if kind == "tek":
        return "Tek hikâye"
    if kind == "toplu":
        return f"{entry[2]} (toplu)"
    return f"{entry[2]} – {entry[3]}"


def render(cfg):
    c = Image.new("RGBA", (W * S, H * S), BG + (255,))
    d = ImageDraw.Draw(c)
    # soft vignette like the original
    glow = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).rounded_rectangle(box(-60, -60, W + 60, H + 60), radius=s(120), outline=(240, 196, 204, 160),
                                           width=s(70))
    c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(s(40))))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle(box(34, 60, 1046, 1396), radius=s(70), outline=FRAME, width=s(2.4))

    # title
    tf = f("ExtraBold", 40)
    tw = d.textlength(cfg["baslik"], font=tf) / S
    shadowed_pill(c, (540 - tw / 2 - 44, 26, 540 + tw / 2 + 44, 102), MAROON, (95, 12, 42), 2, blur=6, alpha=90)
    d = ImageDraw.Draw(c)
    text_c(d, (540, 63), cfg["baslik"], tf, (255, 250, 252))
    heart(c, 540 - tw / 2 - 92, 76, 30, 12)
    heart(c, 540 + tw / 2 + 92, 76, 30, -12)
    d = ImageDraw.Draw(c)
    sparkle(d, 138, 96, 20)
    sparkle(d, 176, 66, 16)
    calendar(c, 922, 62)

    # rows
    rows = cfg["gunler"]
    top, step, ph = 156, 52.1, 44                # same spacing as the original (22 rows)
    df, ef = f("Bold", 26), f("ExtraBold", 27)
    for i, e in enumerate(rows):
        day = dt.date.fromisoformat(e[0])
        cy = top + i * step
        y0, y1 = cy - ph / 2, cy + ph / 2
        shadowed_pill(c, (104, y0, 296, y1), DATE_FILL, DATE_EDGE)
        shadowed_pill(c, (306, y0, 486, y1), DAY_FILL, DAY_EDGE)
        kind = e[1]
        fill, edge, col = ENTRY_FILL, ENTRY_EDGE, INK
        if kind == "kapali":
            fill, edge = OFF_FILL, (90, 88, 90)
        elif kind == "tek":
            fill, edge, col = TEK_FILL, TEK_EDGE, TEK_TEXT
        shadowed_pill(c, (496, y0, 976, y1), fill, edge, 1.8)
        d = ImageDraw.Draw(c)
        text_c(d, (200, cy + 1), f"{day.day} {AYLAR[day.month - 1]}", df, INK)
        text_c(d, (396, cy + 1), GUNLER[day.weekday()], df, INK)
        text_c(d, (722, cy + 1), label(e), ef, col)
        ICONS[kind](d, 938, cy)

    # legend
    lf = f("Bold", 19)
    items = [("toplu", "Toplu paylaşım"), ("aralik", "Saat aralığında"), ("tek", "Tek hikâye"),
             ("kapali", "Paylaşım yok")]
    widths = [d.textlength(t, font=lf) / S + 74 for _, t in items]
    gap = 10
    x = 540 - (sum(widths) + gap * (len(items) - 1)) / 2
    ly0, ly1 = 1320, 1366
    for (kind, t), wdt in zip(items, widths):
        fill, edge, col = (253, 238, 240), (150, 110, 120), INK
        if kind == "tek":
            fill, edge, col = TEK_FILL, (180, 140, 210), TEK_TEXT
        elif kind == "kapali":
            fill, edge = (226, 224, 225), (150, 148, 150)
        shadowed_pill(c, (x, ly0, x + wdt, ly1), fill, edge, 1.4)
        d = ImageDraw.Draw(c)
        if kind == "kapali":
            d.ellipse(box(x + 12, ly0 + 6, x + 48, ly1 - 6), fill=(255, 255, 255))
        ICONS[kind](d, x + 30, (ly0 + ly1) / 2) if kind != "toplu" else icon_layers(d, x + 30, (ly0 + ly1) / 2, 26)
        d.text((s(x + 52), s((ly0 + ly1) / 2 + 1)), t, font=lf, fill=col, anchor="lm")
        x += wdt + gap
    heart(c, 62, 1346, 18, -18, (150, 40, 80), 2.4)
    d = ImageDraw.Draw(c)
    for k, (a, b) in enumerate((((1006, 1336), (1013, 1325)), ((1018, 1343), (1029, 1336)), ((1001, 1355), (1006, 1345)))):
        d.line(box(*a, *b), fill=(130, 25, 60), width=s(3.4))
    return c.resize((W, H), Image.LANCZOS).convert("RGB")


def table_md(cfg, out_md):
    iran_day, iran_month = cfg["ilk_iran_gunu"]
    lines = [f"# {cfg['baslik']} · Aralık 2026", "", f"Kaynak: {cfg['kaynak']}.", "",
             "| Tarih | Gün | Paylaşım | İran takvimi |", "|---|---|---|---|"]
    month_len = {"Azer": 30}
    m = iran_month
    for e in cfg["gunler"]:
        day = dt.date.fromisoformat(e[0])
        lines.append(f"| {day.day} {AYLAR[day.month - 1]} {day.year} | {GUNLER[day.weekday()]} | {label(e)} | "
                     f"{iran_day} {m} |")
        iran_day += 1
        if iran_day > month_len.get(m, 30):
            iran_day, m = 1, IRAN_AYLARI[IRAN_AYLARI.index(m) + 1]
    lines += ["", "**Paylaşım türleri:**",
              "- **Toplu:** O günün hikâyeleri belirtilen saatte hepsi birlikte paylaşılır.",
              "- **Saat aralığında:** Hikâyeler verilen saat aralığına yayılarak paylaşılır.",
              "- **Tek hikâye:** O gün yalnızca bir hikâye paylaşılır.",
              "- **Kapalı (paylaşım yok):** O gün hikâye paylaşılmaz.", ""]
    open(out_md, "w", encoding="utf-8").write("\n".join(lines))
    print("kaydedildi:", os.path.relpath(out_md, repo()))


def main():
    conf = sys.argv[1] if len(sys.argv) > 1 else repo("ivex-icerik", "ayarlar", "hikaye-programi-aralik-2026.json")
    cfg = json.load(open(conf, encoding="utf-8"))
    out = repo(cfg["cikti"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    render(cfg).save(out, quality=95)
    print("kaydedildi:", os.path.relpath(out, repo()))
    table_md(cfg, out.rsplit(".", 1)[0] + ".md")


if __name__ == "__main__":
    main()
