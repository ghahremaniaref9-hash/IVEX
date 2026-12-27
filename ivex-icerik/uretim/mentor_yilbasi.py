"""IVEX & CO - Mentör Paketi yılbaşı hikâyesi (1080x1920 JPG).

Kullanım:  python3 mentor_yilbasi.py [../ayarlar/mentor-paketi-yilbasi.json]
Teklif dosyasının dilini izler: lime zemin, IVEX & CO yazısı, turuncudan turkuaza geçişli çizgi ve rakamlar,
Montserrat + Liberation Sans, siyah toplam kutusu. Yılbaşı havasını çizgiden sarkan süs topları, konfeti,
yıldızlar ve toplam kutusunu hediye paketine çeviren kurdele ile fiyonk verir.
"""
import json
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from marka import LIME, font, repo, tracked  # noqa: E402
from teklif import NOTE, STOPS, gradient, gradient_text, logo_from_template, sans  # noqa: E402

W, H = 1080, 1920
X0, X1 = 72, 1008
BLACK = (0, 0, 0)
RULE = (176, 210, 36)
S = 2  # ornaments are drawn at 2x and scaled down
ORANGE, BROWN, TEAL = (c for _, c in STOPS)


def wrap(d, text, fnt, width):
    """Like teklif.wrap but keeps non-breaking spaces (so a separator dot never starts a line)."""
    lines, line = [], ""
    for word in text.split(" "):
        trial = f"{line} {word}".strip(" ")
        if d.textlength(trial, font=fnt) > width and line:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def vgradient(w, h):
    """The template gradient running top (orange) to bottom (teal)."""
    return gradient(h, w).rotate(-90, expand=True)


def sphere(r, c0, c1):
    """A glossy bauble of radius r (px at 2x), coloured c0 -> c1 along the diagonal."""
    n = 2 * r
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    u, v = (xx + 0.5) / n * 2 - 1, (yy + 0.5) / n * 2 - 1
    rr = u * u + v * v
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    light = np.array([-0.45, -0.6, 0.66])
    light /= np.linalg.norm(light)
    diff = np.clip(u * light[0] + v * light[1] + z * light[2], 0, 1)
    half = light + np.array([0, 0, 1.0])
    half /= np.linalg.norm(half)
    spec = np.clip(u * half[0] + v * half[1] + z * half[2], 0, 1) ** 60
    t = np.clip((u + v) * 0.35 + 0.5, 0, 1)[..., None]
    col = (np.array(c0) * (1 - t) + np.array(c1) * t) * (0.38 + 0.72 * diff[..., None])
    col = np.clip(col + 255 * 0.9 * spec[..., None] + 18 * (1 - z[..., None]) ** 3, 0, 255)
    alpha = np.clip((1 - np.sqrt(rr)) * r, 0, 1) * 255
    return Image.fromarray(np.dstack([col, alpha]).astype(np.uint8), "RGBA")


def bauble(layer, cx, cy, r, c0, c1, top):
    """Hang a bauble centred (cx, cy), radius r, on a thread from y=top. All values at 2x."""
    d = ImageDraw.Draw(layer)
    cap_w, cap_h = round(r * 0.5), round(r * 0.28)
    cap_top = cy - r - cap_h + 6
    d.line((cx, top, cx, cap_top - 14), fill=BLACK + (255,), width=4)
    d.ellipse((cx - 11, cap_top - 26, cx + 11, cap_top - 2), outline=BLACK + (255,), width=5)
    d.rounded_rectangle((cx - cap_w / 2, cap_top, cx + cap_w / 2, cy - r + 14), radius=6, fill=(26, 26, 26, 255))
    for k in range(1, 4):
        x = cx - cap_w / 2 + k * cap_w / 4
        d.line((x, cap_top + 4, x, cy - r + 10), fill=(70, 70, 70, 255), width=2)
    layer.alpha_composite(sphere(r, c0, c1), (cx - r, cy - r))


def sparkle(d, cx, cy, r, fill):
    k = r * 0.2
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
               (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill=fill)


def bow(cx, cy, scale):
    """A gift bow filled with the template gradient; returns (RGBA image, its top-left) at 2x."""
    w, h = round(300 * scale), round(190 * scale)
    mask = Image.new("L", (w, h), 0)
    shade = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ox, oy = w / 2, h * 0.52
    for side in (-1, 1):
        loop = Image.new("L", (w, h), 0)
        ImageDraw.Draw(loop).ellipse((ox - 62 * scale, oy - 40 * scale, ox + 62 * scale, oy + 40 * scale), fill=255)
        loop = loop.rotate(-side * 24, center=(ox, oy), resample=Image.BICUBIC)
        loop = loop.transform(loop.size, Image.AFFINE, (1, 0, -side * 58 * scale, 0, 1, 22 * scale),
                              resample=Image.BICUBIC)
        mask.paste(255, (0, 0), loop)
        hole = Image.new("L", (w, h), 0)
        ImageDraw.Draw(hole).ellipse((ox - 30 * scale, oy - 15 * scale, ox + 30 * scale, oy + 15 * scale), fill=255)
        hole = hole.rotate(-side * 24, center=(ox, oy), resample=Image.BICUBIC)
        hole = hole.transform(hole.size, Image.AFFINE, (1, 0, -side * 66 * scale, 0, 1, 18 * scale),
                              resample=Image.BICUBIC)
        shade.paste((60, 22, 0, 200), (0, 0), hole)
        # ribbon tail: a strip from the knot down and out, with a V notch at its end
        kx, ky = ox + side * 8 * scale, oy
        ex, ey = ox + side * 84 * scale, h - 6 * scale
        length = math.hypot(ex - kx, ey - ky)
        ux, uy = (ex - kx) / length, (ey - ky) / length
        nx, ny, half_w = -uy, ux, 17 * scale
        strip = [(kx + nx * half_w, ky + ny * half_w), (ex + nx * half_w, ey + ny * half_w),
                 (ex - ux * 20 * scale, ey - uy * 20 * scale), (ex - nx * half_w, ey - ny * half_w),
                 (kx - nx * half_w, ky - ny * half_w)]
        tail = Image.new("L", (w, h), 0)
        ImageDraw.Draw(tail).polygon(strip, fill=255)
        mask.paste(255, (0, 0), tail)
        shade.paste((0, 0, 0, 70), (0, 0), tail)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(gradient(w, h).convert("RGBA"), (0, 0), mask)
    out.alpha_composite(shade)
    knot = ImageDraw.Draw(out)
    knot.rounded_rectangle((ox - 26 * scale, oy - 28 * scale, ox + 26 * scale, oy + 26 * scale), radius=14 * scale,
                           fill=(166, 74, 4, 255))
    knot.rounded_rectangle((ox - 17 * scale, oy - 20 * scale, ox - 5 * scale, oy + 16 * scale), radius=6 * scale,
                           fill=(222, 128, 22, 255))
    return out, (round(cx * S - ox), round(cy * S - oy))


def sticker(r, big, small, angle=10):
    """A round orange sale sticker (radius r, at 2x) with a white inner ring, tilted by `angle` degrees."""
    n = 2 * r + 8
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = n / 2
    d.ellipse((c - r, c - r, c + r, c + r), fill=ORANGE + (255,), outline=BLACK + (255,), width=max(3, r // 26))
    ring = r * 0.86
    d.ellipse((c - ring, c - ring, c + ring, c + ring), outline=(255, 255, 255, 255), width=max(2, r // 34))
    bf = sans(round(r * 0.62))
    d.text((c, c - r * 0.1), big, font=bf, fill=BLACK + (255,), anchor="mm")
    sf = font("ExtraBold", round(r * 0.21))
    sw = sum(d.textlength(ch, font=sf) for ch in small) + 3 * (len(small) - 1)
    tracked(d, (c - sw / 2, c + r * 0.28), small, sf, BLACK + (255,), 3)
    return im.rotate(-angle, resample=Image.BICUBIC, expand=True)


def ivex_mark(path):
    """The template's IVEX & CO wordmark cut down to IVEX: keeps the first four letters, drops "& CO"."""
    mark = logo_from_template(path)
    ink = np.asarray(mark.getchannel("A")).max(axis=0) > 40
    edges = np.flatnonzero(np.diff(ink.astype(np.int8)) == -1)  # last column of each letter
    return mark.crop((0, 0, int(edges[3]) + 3, mark.height))


def confetti(deco, busy, count, y_range, seed=2027):
    """Scatter paper strips, dots and sparkles on the 2x layer `deco`, clear of the `busy` boxes (1x px)."""
    rnd = random.Random(seed)
    g = ImageDraw.Draw(deco)
    width = deco.width // S
    palette = [ORANGE, TEAL, BROWN, BLACK, (255, 255, 255), (232, 170, 20)]
    dots = []

    def free(x, y, pad):
        clear = all(not (b[0] - pad < x < b[2] + pad and b[1] - pad < y < b[3] + pad) for b in busy)
        return clear and all(math.hypot(x - px, y - py) > 46 for px, py in dots)

    placed = 0
    for _ in range(4000):
        if placed >= count:
            break
        x, y = rnd.uniform(20, width - 20), rnd.uniform(*y_range)
        if not free(x, y, 26):
            continue
        placed += 1
        dots.append((x, y))
        c = rnd.choice(palette) + (255,)
        kind = rnd.random()
        if kind < 0.55:  # paper strip
            w, h, a = rnd.uniform(9, 17) * S, rnd.uniform(4, 7) * S, rnd.uniform(0, math.pi)
            pts = [(x * S + dx * math.cos(a) - dy * math.sin(a), y * S + dx * math.sin(a) + dy * math.cos(a))
                   for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
            g.polygon(pts, fill=c)
        elif kind < 0.8:  # dot
            r = rnd.uniform(3, 6) * S
            g.ellipse((x * S - r, y * S - r, x * S + r, y * S + r), fill=c)
        else:  # sparkle
            sparkle(g, x * S, y * S, rnd.uniform(8, 15) * S, BLACK + (255,) if rnd.random() < 0.6 else c)


def finish(im, deco):
    """Scale the 2x ornament layer down and lay it, with a soft drop shadow, over the flat design."""
    deco = deco.resize(im.size, Image.LANCZOS)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    shadow.putalpha(deco.getchannel("A").filter(ImageFilter.GaussianBlur(8)).point(lambda v: v * 0.28))
    base = im.convert("RGBA")
    base.alpha_composite(shadow, (6, 10))
    base.alpha_composite(deco)
    return base


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else repo("ivex-icerik/ayarlar/mentor-paketi-yilbasi.json")
    with open(path, encoding="utf-8") as fh:
        cfg = json.load(fh)
    im = Image.new("RGB", (W, H), LIME)
    d = ImageDraw.Draw(im)
    busy = []  # boxes the confetti keeps clear of

    def text(xy, s, fnt, fill, **kw):
        d.text(xy, s, font=fnt, fill=fill, **kw)
        busy.append(d.textbbox(xy, s, font=fnt))

    # header: wordmark, New Year tag, gradient rule
    mark = ivex_mark(cfg["sablon"])
    mark = mark.resize((round(mark.width * 46 / mark.height), 46), Image.LANCZOS)
    im.paste(mark, (X0, 96), mark)
    busy.append((X0, 96, X0 + mark.width, 142))
    tag_f = font("Bold", 23)
    tw = sum(d.textlength(c, font=tag_f) for c in cfg["etiket"]) + 3 * (len(cfg["etiket"]) - 1)
    tag = (X1 - tw - 48, 92, X1, 146)
    d.rounded_rectangle(tag, radius=27, fill=BLACK)
    tracked(d, (tag[0] + 24, 105), cfg["etiket"], tag_f, LIME, 3)
    busy.append(tag)
    rule_y = 176
    im.paste(gradient(X1 - X0, 3), (X0, rule_y))

    # title block
    tracked(d, (X0, 214), cfg["ust_baslik"], font("Bold", 28), BLACK, 5)
    busy.append((X0, 214, X0 + 470, 248))
    big = font("ExtraBold", 138)
    y = 250
    for word in cfg["baslik"]:
        text((X0 - 6, y), word, big, BLACK)
        y += 138
    busy.append((X0, 250, 700, y + 20))  # keep confetti dots from reading as a full stop
    y += 34
    slogan_f = font("Bold", 31)
    lines = wrap(d, cfg["slogan"], slogan_f, X1 - X0 - 40)
    d.rectangle((X0, y + 4, X0 + 6, y + 4 + 42 * len(lines) - 8), fill=BLACK)
    for line in lines:
        text((X0 + 26, y), line, slogan_f, BLACK)
        y += 42

    # the three services: number and title only, unless the settings ask for the details too
    y += 40
    item_f, ix = font("Medium", 25), X0 + 132
    for i, part in enumerate(cfg["hizmetler"]):
        d.line((X0, y, X1, y), fill=RULE, width=2)
        block_top = y
        y += 24 if cfg.get("hizmet_detayi", True) else 32
        gradient_text(im, (X0 - 3, y - 4), part["no"], sans(78))
        busy.append((X0, y, X0 + 110, y + 70))
        if cfg.get("hizmet_detayi", True):
            text((ix, y + 2), part["ad"], sans(32), BLACK)
            y += 45
            for line in wrap(d, "\u00a0· ".join(part["maddeler"]), item_f, X1 - ix):
                text((ix, y), line, item_f, BLACK)
                y += 33
            y += 14
        else:
            text((ix, y + 12), part["ad"], sans(40), BLACK)
            y += 102
        busy.append((X0, block_top, ix, y))  # no confetti dot in the number gutter: it would read as a bullet
    d.line((X0, y, X1, y), fill=RULE, width=2)

    # the total as a gift box: black card, gradient ribbon, bow on the lid
    top = y + 100
    fee, extra = cfg["fiyat"], cfg["icerik_eki"]
    old = fee.get("eski_tutar")
    head = 318 if old else 178  # where the content add-on starts inside the card
    card = (X0, top, X1, top + head + 166)
    d.rounded_rectangle(card, radius=36, fill=BLACK)
    busy.append((card[0], card[1] - 60, card[2], card[3]))
    rx = X1 - 132
    im.paste(vgradient(48, card[3] - card[1]), (rx, card[1]))
    inner_r = rx - 30
    cx = (X0 + inner_r) / 2
    lab = sans(30)
    d.text((cx - d.textlength(fee["ust"], font=lab) / 2, top + 30), fee["ust"], font=lab, fill=LIME)
    price, per = sans(118 if old else 98), font("Medium", 36 if old else 34)
    py = top + 58
    if old:  # the earlier price, crossed out above the new one
        of = sans(56)
        ow = d.textlength(old, font=of)
        ox = cx - ow / 2
        d.text((ox, top + 82), old, font=of, fill=(150, 150, 150))
        l, t, r, b = d.textbbox((ox, top + 82), old, font=of)
        mid = (t + b) / 2
        d.line((l - 10, mid + 9, r + 10, mid - 9), fill=ORANGE, width=6)
        py = top + 154
    pw, qw = d.textlength(fee["tutar"], font=price), d.textlength(fee["birim"], font=per)
    px = cx - (pw + 16 + qw) / 2
    d.text((px, py), fee["tutar"], font=price, fill=LIME)
    asc = price.getmetrics()[0]
    d.text((px + pw + 16, py + asc - per.getmetrics()[0]), fee["birim"], font=per, fill=LIME)
    ry = top + head
    d.line((X0 + 36, ry, inner_r, ry), fill=(58, 58, 58), width=2)
    hf = font("Bold", 23)
    d.text((X0 + 36, ry + 14), extra["baslik"], font=hf, fill=LIME)
    d.text((X0 + 36 + d.textlength(extra["baslik"], font=hf) + 14, ry + 17), extra["alt"],
           font=font("Medium", 20), fill=(170, 170, 170))
    row_f, plus_f, sum_f = font("Medium", 23), font("Bold", 23), font("Medium", 21)
    yy = ry + 50
    for what, plus, total in extra["satirlar"]:
        d.text((X0 + 36, yy), what, font=row_f, fill=(236, 236, 236))
        d.text((X0 + 412, yy), plus, font=plus_f, fill=LIME)
        d.text((inner_r - d.textlength(total, font=sum_f), yy + 2), total, font=sum_f, fill=(170, 170, 170))
        yy += 33

    note_f = sans(21, italic=True)
    ny = card[3] + 22
    for line in wrap(d, cfg["not"], note_f, X1 - X0):
        text((X0, ny), line, note_f, NOTE)
        ny += 28
    if ny > 1770:
        print("UYARI: alt kısım Instagram yanıt çubuğuna yaklaşıyor:", ny)

    # New Year layer, drawn at 2x
    deco = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    hang = [(782, 318, 44, (60, 60, 60), (0, 0, 0)), (900, 414, 76, ORANGE, TEAL), (986, 292, 32, TEAL, (8, 120, 90))]
    for bx, by, br, c0, c1 in hang:
        bauble(deco, bx * S, by * S, br * S, c0, c1, (rule_y + 2) * S)
        busy.append((bx - br - 30, rule_y, bx + br + 30, by + br + 20))
    ribbon_bow, at = bow(rx + 24, top - 4, 0.8 * S)
    deco.alpha_composite(ribbon_bow, at)
    if old:  # discount sticker on the lid's left corner
        digits = [int("".join(ch for ch in v if ch.isdigit())) for v in (old, fee["tutar"])]
        pct = round((digits[0] - digits[1]) / digits[0] * 100)
        sx, sy, sr = X0 + 84, top + 6, 78
        tag_img = sticker(sr * S, f"%{pct}", cfg.get("indirim_yazisi", "İNDİRİM"))
        deco.alpha_composite(tag_img, (sx * S - tag_img.width // 2, sy * S - tag_img.height // 2))
        busy.append((sx - sr - 10, sy - sr - 10, sx + sr + 10, sy + sr + 10))

    confetti(deco, busy, 60, (70, 1790))
    g = ImageDraw.Draw(deco)
    for sx, sy, sr in ((712, 262, 18), (1010, 520, 14), (690, 470, 11)):
        sparkle(g, sx * S, sy * S, sr * S, BLACK + (255,))
    base = finish(im, deco)
    out = repo(cfg["cikti"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    base.convert("RGB").save(out, quality=94, subsampling=0)
    print("kaydedildi:", out)


if __name__ == "__main__":
    main()
