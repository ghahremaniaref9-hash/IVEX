"""Mutfella · Mevlit ve hayır yemeği menü ve teklif görselleri (gönderi 1080x1350, hikâye 1080x1920).

Kullanım:  python3 mevlit.py
Ayarlar ve metinler: mutfella-icerik/mevlit/ayarlar.json. Fotoğraflar Mutfella'nın kendi çekimlerinden (Drive stoku).
Tasarım, gönderilen örnek görsellerin düzenini izler: üstte fotoğraf, solda kırmızı etiket, altta koyu zeminde
büyük başlık (kırmızı nokta), maddeler, not, kırmızı çağrı şeridi, WhatsApp satırı ve alt bilgi.
Görseller: iki menü (Beyaz Et, Kırmızı Et), teklif, menü seçenekleri ve "3 adımda" sipariş.
Çıktı: mutfella-icerik/mevlit/{gonderi,hikaye}/*.jpg
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from feed import RED, WHITE, font  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONF = os.path.join(ROOT, "mutfella-icerik", "mevlit", "ayarlar.json")
OUT = os.path.join(ROOT, "mutfella-icerik", "mevlit")
BG = (14, 14, 16)
GREY = (178, 178, 182)
SIZES = {"gonderi": (1080, 1350), "hikaye": (1080, 1920)}


def cover(img, w, h, focus):
    img = ImageOps.exif_transpose(img).convert("RGB")
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = min(max(0, round(img.width * focus[0] - w / 2)), img.width - w)
    y = min(max(0, round(img.height * focus[1] - h / 2)), img.height - h)
    return img.crop((x, y, x + w, y + h))


def base(W, H, photo, focus, ph):
    """Photo on top, fading into the dark text area; a soft shade behind the top-left label."""
    c = Image.new("RGB", (W, H), BG)
    c.paste(cover(Image.open(os.path.join(ROOT, photo)), W, ph, focus), (0, 0))
    a = np.asarray(c).astype(np.float32)
    y = np.arange(H, dtype=np.float32)[:, None, None]
    fade = np.clip((y - ph * 0.52) / (ph * 0.48), 0, 1) ** 1.2          # into the background
    a = a * (1 - fade) + np.array(BG, np.float32) * fade
    top = np.clip(1 - y / 260, 0, 1) * 0.35                              # light shade at the top
    a = a * (1 - top)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def pill(d, x, y, text, fnt, fill=RED, color=WHITE, padx=26, h=None, anchor="l"):
    h = h or round(fnt.size * 1.9)
    w = d.textlength(text, font=fnt) + 2 * padx
    if anchor == "m":
        x -= w / 2
    d.rounded_rectangle((x, y, x + w, y + h), radius=h / 2, fill=fill)
    d.text((x + w / 2, y + h / 2 + 1), text, font=fnt, fill=color, anchor="mm")
    return w, h


def whatsapp_icon(d, x, cy, r, color=WHITE, width=3):
    """Outline chat bubble with a handset, like the WhatsApp mark in the example."""
    d.ellipse((x, cy - r, x + 2 * r, cy + r), outline=color, width=width)
    d.polygon([(x + r * 0.28, cy + r * 0.62), (x + r * 0.05, cy + r * 1.05), (x + r * 0.62, cy + r * 0.9)], fill=color)
    hx, hy, s = x + r, cy, r * 0.5
    d.line([(hx - s * 0.75, hy - s * 0.55), (hx - s * 0.55, hy - s * 0.85)], fill=color, width=width + 2)
    d.arc((hx - s, hy - s, hx + s, hy + s), start=110, end=200, fill=color, width=width + 1)
    d.line([(hx + s * 0.55, hy + s * 0.85), (hx + s * 0.85, hy + s * 0.6)], fill=color, width=width + 2)


def title(d, x, y, text, fnt):
    d.text((x, y), text, font=fnt, fill=WHITE, anchor="ls")
    w = d.textlength(text, font=fnt)
    r = fnt.size * 0.11
    d.ellipse((x + w + r * 0.6, y - 2 * r, x + w + 2.6 * r, y), fill=RED)


def footer(c, cfg, W, y, sc):
    d = ImageDraw.Draw(c)
    m = 64
    d.line((m, y, W - m, y), fill=(60, 60, 64), width=2)
    d.text((m, y + round(40 * sc)), cfg["alt_sol"][0], font=font("Bold", round(22 * sc)), fill=WHITE, anchor="ls")
    d.text((m, y + round(68 * sc)), cfg["alt_sol"][1], font=font("Medium", round(18 * sc)), fill=GREY, anchor="ls")
    d.text((W - m, y + round(58 * sc)), cfg["alt_sag"], font=font("Medium", round(22 * sc)), fill=WHITE,
           anchor="rs")


def wa_line(d, cfg, y, sc):
    f = font("Bold", round(31 * sc))
    r = round(17 * sc)
    whatsapp_icon(d, 64, y - f.size * 0.36, r)
    d.text((64 + 2 * r + 16, y), f"WhatsApp Teklif: {cfg['whatsapp']}", font=f, fill=WHITE, anchor="ls")


def menu(cfg, item, kind):
    W, H = SIZES[kind]
    story = kind == "hikaye"
    sc = 1.12 if story else 1.0
    c = base(W, H, item["foto"], item["merkez"], round(H * (0.66 if story else 0.74)))
    d = ImageDraw.Draw(c)
    pill(d, 64, 270 if story else 58, cfg["etiket"], font("Bold", round(23 * sc)))
    # build the text block from the bottom up
    bottom = H - (300 if story else 54)
    foot_y = bottom - round(72 * sc)
    footer(c, cfg, W, foot_y, sc)
    d = ImageDraw.Draw(c)
    wa_y = foot_y - round(38 * sc)
    wa_line(d, cfg, wa_y, sc)
    cf = font("Bold", round(26 * sc))
    ch = round(cf.size * 2.1)
    cta_y = wa_y - round(52 * sc) - ch
    pill(d, 58, cta_y, item["cagri"], cf, padx=28, h=ch)
    nf = font("Medium", round(21 * sc))
    note_y = cta_y - round(30 * sc)
    d.text((64, note_y), cfg["not"], font=nf, fill=GREY, anchor="ls")
    bf = font("Medium", round(29 * sc))
    step = round(bf.size * 1.48)
    y = note_y - nf.size - round(24 * sc) - step * (len(item["maddeler"]) - 1)
    first = y
    for line in item["maddeler"]:
        d.text((64, y), "• " + line, font=bf, fill=WHITE, anchor="ls")
        y += step
    tf = font("ExtraBold", round(78 * sc))
    title(d, 60, first - bf.size - round(34 * sc), item["baslik"], tf)
    return c.convert("RGB")


def card(c, box, item, sc):
    x0, y0, x1, y1 = box
    lay = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle(box, radius=round(22 * sc), fill=(255, 255, 255, 18), outline=(255, 255, 255, 40), width=2)
    c.alpha_composite(lay)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((x0 + 24, y0, x0 + 24 + round(56 * sc), y0 + 6), radius=3, fill=RED)
    pad = round(24 * sc)
    nf = font("ExtraBold", round(31 * sc))
    d.text((x0 + pad, y0 + pad + nf.size), item["baslik"], font=nf, fill=WHITE, anchor="ls")
    f = font("Medium", round(21 * sc))
    y = y0 + pad + nf.size + round(40 * sc)
    for t in item["kart"]:
        d.text((x0 + pad, y), "• " + t, font=f, fill=(222, 222, 226), anchor="ls")
        y += round(f.size * 1.55)
    pf = font("Bold", round(23 * sc))
    d.text((x0 + pad, y1 - pad), item["fiyat"], font=pf, fill=(255, 92, 110) if "TL" in item["fiyat"] else WHITE,
           anchor="ls")


def offer(cfg, kind):
    W, H = SIZES[kind]
    story = kind == "hikaye"
    sc = 1.08 if story else 1.0
    t = cfg["teklif"]
    c = base(W, H, t["foto"], t["merkez"], round(H * (0.56 if story else 0.58)))
    d = ImageDraw.Draw(c)
    pill(d, 64, 270 if story else 58, cfg["etiket"], font("Bold", round(23 * sc)))
    bottom = H - (300 if story else 54)
    foot_y = bottom - round(72 * sc)
    footer(c, cfg, W, foot_y, sc)
    d = ImageDraw.Draw(c)
    wa_y = foot_y - round(38 * sc)
    wa_line(d, cfg, wa_y, sc)
    cf = font("Bold", round(26 * sc))
    ch = round(cf.size * 2.1)
    cta_y = wa_y - round(52 * sc) - ch
    pill(d, 58, cta_y, t["cagri"], cf, padx=28, h=ch)
    # features row
    ff = font("Bold", round(19 * sc))
    fy = cta_y - round(30 * sc)
    x = 64
    for k, txt in enumerate(t["ozellikler"]):
        if k:
            d.ellipse((x + 8, fy - 12, x + 16, fy - 4), fill=RED)
            x += 26
        d.text((x, fy), txt, font=ff, fill=GREY, anchor="ls")
        x += d.textlength(txt, font=ff) + 10
    # two menu cards
    card_h = round(250 * sc)
    cy1 = fy - round(30 * sc)
    cy0 = cy1 - card_h
    gap = 20
    cw = (W - 128 - gap) / 2
    for k, item in enumerate(cfg["menuler"]):
        x0 = 64 + k * (cw + gap)
        card(c, (x0, cy0, x0 + cw, cy1), item, sc)
    d = ImageDraw.Draw(c)
    sf = font("Medium", round(25 * sc))
    sub_y = cy0 - round(30 * sc)
    d.text((64, sub_y), t["alt_baslik"], font=sf, fill=(225, 225, 228), anchor="ls")
    tf = font("ExtraBold", round(70 * sc))
    title(d, 60, sub_y - sf.size - round(30 * sc), t["baslik"], tf)
    return c.convert("RGB")


def lower_block(c, cfg, W, H, story, sc, cta, features):
    """Footer, WhatsApp line, CTA pill and the features row; returns the baseline of the features row."""
    bottom = H - (300 if story else 54)
    foot_y = bottom - round(72 * sc)
    footer(c, cfg, W, foot_y, sc)
    d = ImageDraw.Draw(c)
    wa_y = foot_y - round(38 * sc)
    wa_line(d, cfg, wa_y, sc)
    cf = font("Bold", round(26 * sc))
    ch = round(cf.size * 2.1)
    cta_y = wa_y - round(52 * sc) - ch
    pill(d, 58, cta_y, cta, cf, padx=28, h=ch)
    ff = font("Bold", round(19 * sc))
    fy = cta_y - round(30 * sc)
    x = 64
    for k, txt in enumerate(features):
        if k:
            d.ellipse((x + 8, fy - 12, x + 16, fy - 4), fill=RED)
            x += 26
        d.text((x, fy), txt, font=ff, fill=GREY, anchor="ls")
        x += d.textlength(txt, font=ff) + 10
    return fy


def heading(c, t, top_of_block, sc, size=70):
    d = ImageDraw.Draw(c)
    sf = font("Medium", round(25 * sc))
    sub_y = top_of_block - round(30 * sc)
    d.text((64, sub_y), t["alt_baslik"], font=sf, fill=(225, 225, 228), anchor="ls")
    size = round(size * sc)
    while d.textlength(t["baslik"], font=font("ExtraBold", size)) + size * 0.4 > c.width - 130:
        size -= 2                                       # keep the title and its red dot inside the margins
    title(d, 60, sub_y - sf.size - round(30 * sc), t["baslik"], font("ExtraBold", size))


def glass(c, box, sc):
    lay = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle(box, radius=round(22 * sc), fill=(255, 255, 255, 18),
                                          outline=(255, 255, 255, 40), width=2)
    c.alpha_composite(lay)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def choices(cfg, kind):
    """Menu options in four cards: main dish, side, dessert and what comes with every menu."""
    W, H = SIZES[kind]
    story = kind == "hikaye"
    sc = 1.08 if story else 1.0
    t = cfg["secenekler"]
    c = base(W, H, t["foto"], t["merkez"], round(H * (0.56 if story else 0.56)))
    d = ImageDraw.Draw(c)
    pill(d, 64, 270 if story else 58, cfg["etiket"], font("Bold", round(23 * sc)))
    fy = lower_block(c, cfg, W, H, story, sc, t["cagri"], t["ozellikler"])
    gap, card_h = 18, round(150 * sc)
    cw = (W - 128 - gap) / 2
    y1 = fy - round(30 * sc)
    y0 = y1 - 2 * card_h - gap
    lf, of = font("Bold", round(18 * sc)), font("Medium", round(23 * sc))
    for k, (label, opts) in enumerate(t["gruplar"]):
        x0 = 64 + (k % 2) * (cw + gap)
        cy0 = y0 + (k // 2) * (card_h + gap)
        glass(c, (x0, cy0, x0 + cw, cy0 + card_h), sc)
        d = ImageDraw.Draw(c)
        pad = round(22 * sc)
        d.text((x0 + pad, cy0 + pad + lf.size), " ".join(label), font=lf, fill=(255, 92, 110), anchor="ls")
        yy = cy0 + pad + lf.size + round(36 * sc)
        for o in opts:
            d.text((x0 + pad, yy), o, font=of, fill=WHITE, anchor="ls")
            yy += round(of.size * 1.35)
    heading(c, t, y0, sc)
    return c.convert("RGB")


def steps(cfg, kind):
    """How to order in three numbered steps."""
    W, H = SIZES[kind]
    story = kind == "hikaye"
    sc = 1.08 if story else 1.0
    t = cfg["adimlar"]
    c = base(W, H, t["foto"], t["merkez"], round(H * (0.56 if story else 0.56)))
    d = ImageDraw.Draw(c)
    pill(d, 64, 270 if story else 58, cfg["etiket"], font("Bold", round(23 * sc)))
    fy = lower_block(c, cfg, W, H, story, sc, t["cagri"], t["ozellikler"])
    tf, df, nf = font("ExtraBold", round(28 * sc)), font("Medium", round(21 * sc)), font("ExtraBold", round(30 * sc))
    gap, r, pad = 12, round(28 * sc), round(20 * sc)
    x = 64 + round(24 * sc) + 2 * r + round(24 * sc)
    rows = []
    for head, desc in t["liste"]:
        lines = wrap(d, desc, df, W - 64 - round(24 * sc) - x)
        block = tf.size + round(10 * sc) + len(lines) * round(df.size * 1.3)
        rows.append((head, lines, block, max(round(104 * sc), block + 2 * pad)))
    y1 = fy - round(30 * sc)
    y0 = y1 - sum(row[3] for row in rows) - gap * (len(rows) - 1)
    ry = y0
    for k, (head, lines, block, row_h) in enumerate(rows):
        glass(c, (64, ry, W - 64, ry + row_h), sc)
        d = ImageDraw.Draw(c)
        cx, cy = 64 + round(24 * sc) + r, ry + row_h / 2
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED)
        d.text((cx, cy + 1), str(k + 1), font=nf, fill=WHITE, anchor="mm")
        ty = cy - block / 2 + tf.size
        d.text((x, ty), head, font=tf, fill=WHITE, anchor="ls")
        yy = ty + round(10 * sc) + round(df.size * 1.3)
        for line in lines:
            d.text((x, yy), line, font=df, fill=(210, 210, 214), anchor="ls")
            yy += round(df.size * 1.3)
        ry += row_h + gap
    heading(c, t, y0, sc)
    return c.convert("RGB")


def main():
    cfg = json.load(open(CONF, encoding="utf-8"))
    for kind in SIZES:
        os.makedirs(os.path.join(OUT, kind), exist_ok=True)
        for item in cfg["menuler"]:
            path = os.path.join(OUT, kind, f"{item['ad']}-{kind}.jpg")
            menu(cfg, item, kind).save(path, quality=94)
            print("kaydedildi:", os.path.relpath(path, ROOT))
        for key, fn in (("teklif", offer), ("secenekler", choices), ("adimlar", steps)):
            path = os.path.join(OUT, kind, f"{cfg[key]['ad']}-{kind}.jpg")
            fn(cfg, kind).save(path, quality=94)
            print("kaydedildi:", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main()
