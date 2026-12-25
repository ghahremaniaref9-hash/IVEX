"""Mutfella - teklif kampanyaları: her kampanya için 1 gönderi (1080x1440) ve 1 hikâye (1080x1920).

Kullanım:  python3 kampanya.py [../kampanyalar/ayarlar.json] [metinsiz]
           "metinsiz": gönderilerin aynı kadraj ve renk ayarıyla yazısız hâli; köşede yalnızca küçük yuvarlak
           logo (çıktı: kampanyalar/metinsiz/gonderiler).
Görsel dil feed.py ile aynı (kırmızı etiket, kalın beyaz başlık, altta logo bandı); ek olarak sağ üstte teklifi
taşıyan kırmızı yuvarlak bir rozet ve başlığın altında küçük bir koşul satırı ("not") var.
"""
import json
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from feed import (LOGO, MARGIN, RED, SH, W, H, WHITE, crop_to, font, footer, grade, headline,  # noqa: E402
                  headline_size, pill, repo, shade, with_shadow, wrap_lines, wrapped)

BADGE = 290                                       # rozet çapı (gönderi); hikâyede 1.15 kat


def badge(lines, d, angle=-8):
    """Red round sticker: thin white inner ring, centred lines [(text, weight, size)], slightly tilted."""
    s = 3                                         # draw large, scale down: smooth edges
    big = Image.new("RGBA", (d * s, d * s), (0, 0, 0, 0))
    g = ImageDraw.Draw(big)
    g.ellipse((0, 0, d * s - 1, d * s - 1), fill=RED + (255,))
    inset = 14 * s
    g.ellipse((inset, inset, d * s - 1 - inset, d * s - 1 - inset), outline=(255, 255, 255, 210), width=3 * s)
    fonts = [font(wt, sz * s) for _, wt, sz in lines]
    gap = 6 * s
    heights = [f.getbbox("ÜMg")[3] - f.getbbox("ÜM")[1] for f in fonts]
    total = sum(heights) + gap * (len(lines) - 1)
    y = (d * s - total) / 2
    for (text, _, _), f, h in zip(lines, fonts, heights):
        g.text((d * s / 2 - g.textlength(text, font=f) / 2, y - f.getbbox("ÜM")[1]), text, font=f, fill=WHITE)
        y += h + gap
    out = big.resize((d, d), Image.LANCZOS)
    return out.rotate(angle, expand=True, resample=Image.BICUBIC)


def scaled(lines, k):
    return [(t, wt, round(sz * k)) for t, wt, sz in lines]


def post(item, size):
    img = Image.open(repo(item["kaynak"])).convert("RGB")
    img = grade(crop_to(img, (W, H), tuple(item.get("merkez", (0.5, 0.5)))))
    img = shade(img, top=(0.30, 0.45), bottom=(0.38, min(0.88 * item.get("koyuluk", 1.0), 0.95)))
    ink = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ink)
    pill(draw, MARGIN, 45 + 40, item["seri"])
    rz = badge(item["rozet"], BADGE)
    ink.alpha_composite(rz, (W - MARGIN - rz.width + 22, 40))
    y_line = footer(ink)
    sub_f, note_f = font("Medium", 34), font("Bold", 27)
    note_y = y_line - 40 - 27
    sub_lines = wrap_lines(draw, item["alt"], sub_f, W - 2 * MARGIN)
    sub_y = note_y - 26 - len(sub_lines) * round(34 * 1.3)
    fnt = font("ExtraBold", size)
    step = round(size * 1.04)
    asc = fnt.getbbox("H")[1]
    head_y = sub_y - 30 - (step * (len(item["baslik"]) - 1) + fnt.getbbox("Hg")[3])
    draw.rectangle((MARGIN, head_y + asc - 44, MARGIN + 96, head_y + asc - 34), fill=RED)
    headline(draw, MARGIN, head_y, item["baslik"], size)
    wrapped(draw, MARGIN, sub_y, item["alt"], sub_f, W - 2 * MARGIN)
    draw.text((MARGIN, note_y), item["not"], font=note_f, fill=(255, 255, 255, 215))
    return with_shadow(img, ink)


def story(item, size):
    img = Image.open(repo(item["kaynak"])).convert("RGB")
    img = grade(crop_to(img, (W, SH), tuple(item.get("merkez", (0.5, 0.5)))))
    img = shade(img, top=(0.58, min(0.86 * item.get("koyuluk", 1.0), 0.95)), bottom=(0.58, 0.88), curve=0.9)
    ink = Image.new("RGBA", (W, SH), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ink)
    pill(draw, MARGIN, 250, item["seri"])
    fnt = font("ExtraBold", size)
    head_y = 250 + 56 + 92 - fnt.getbbox("H")[1]
    draw.rectangle((MARGIN, 250 + 56 + 48, MARGIN + 96, 250 + 56 + 58), fill=RED)
    bottom = headline(draw, MARGIN, head_y, item["baslik"], size)
    y = wrapped(draw, MARGIN, bottom + 30, item["alt"], font("Medium", 40), W - 2 * MARGIN)
    draw.text((MARGIN, y + 14), item["not"], font=font("Bold", 30), fill=(255, 255, 255, 215))
    d = round(BADGE * 1.15)
    rz = badge(scaled(item["rozet"], 1.15), d)
    y_line = SH - 340 - 130
    ink.alpha_composite(rz, (W - MARGIN - rz.width + 20, y_line - rz.height - 30))
    footer(ink, y_line)
    return with_shadow(img, ink)


def clean(item, size, logo_d, logo_bottom):
    """Text-free version: the same crop and grade, only a small round logo in the lower right corner."""
    img = grade(crop_to(Image.open(repo(item["kaynak"])).convert("RGB"), size, tuple(item.get("merkez", (0.5, 0.5)))))
    ink = Image.new("RGBA", size, (0, 0, 0, 0))
    logo = Image.open(LOGO).convert("RGBA").resize((logo_d, logo_d), Image.LANCZOS)
    ink.alpha_composite(logo, (size[0] - 48 - logo_d, logo_bottom - logo_d))
    return with_shadow(img, ink)


def main():
    args = [a for a in sys.argv[1:] if a != "metinsiz"]
    path = args[0] if args else repo("mutfella-icerik/kampanyalar/ayarlar.json")
    cfg = json.load(open(path, encoding="utf-8"))
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    items = cfg["kampanyalar"]
    if "metinsiz" in sys.argv[1:]:
        out = repo(os.path.join(cfg["cikti"], "metinsiz", "gonderiler"))
        os.makedirs(out, exist_ok=True)
        for it in items:
            p = os.path.join(out, it["gonderi"]["ad"] + "-metinsiz.jpg")
            clean(it["gonderi"], (W, H), 120, H - 48).save(p, quality=93, subsampling=0)
            print("kaydedildi:", os.path.relpath(p, repo("")))
        return
    for kind, fn, top in (("gonderi", post, 104), ("hikaye", story, 112)):
        out = repo(os.path.join(cfg["cikti"], {"gonderi": "gonderiler", "hikaye": "hikayeler"}[kind]))
        os.makedirs(out, exist_ok=True)
        size = min(headline_size(probe, it[kind]["baslik"], top=top) for it in items)
        for it in items:
            spec = dict(it[kind], seri=it["seri"], rozet=it["rozet"], **{"not": it[kind].get("not", it["not"])})
            p = os.path.join(out, it[kind]["ad"] + ".jpg")
            fn(spec, size).save(p, quality=93, subsampling=0)
            print("kaydedildi:", os.path.relpath(p, repo("")))


if __name__ == "__main__":
    main()
