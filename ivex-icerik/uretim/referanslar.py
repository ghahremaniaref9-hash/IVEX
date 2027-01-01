"""IVEX referans görseli: koyu zemin, kırmızı perde ışığı, ortada IVEX ve başlık, çevresinde müşteri logoları.

Kullanım:  python3 referanslar.py
Ayarlar: ayarlar/referanslar.json. Yeni müşteri eklemek için "logolar" listesine beyaz şeffaf PNG yolunu ekleyip
yeniden çalıştırın; yerleşim logo sayısına göre kendini ayarlar (yarısı başlığın üstüne, yarısı altına).
Çıktı: <klasor>/<ad>-gonderi.jpg (1080x1350) ve <ad>-hikaye.jpg (1080x1920).
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marka import HERE, font, logo, repo  # noqa: E402

FONTS = os.path.join(HERE, "fonts")


def curtain(w, h, colour, seed=7):
    """Near-black ground with a red velvet curtain lit from below the centre."""
    rng = np.random.default_rng(seed)
    x = np.linspace(0, 1, w)[None, :]
    y = np.linspace(0, 1, h)[:, None]
    # folds: a few sine waves of different widths, slightly wavy along the height
    sway = 0.004 * np.sin(y * 7.0)
    folds = (0.55 + 0.25 * np.sin((x + sway) * 2 * math.pi * 17)
             + 0.12 * np.sin((x + sway) * 2 * math.pi * 43 + 1.3)
             + 0.08 * np.sin((x - sway) * 2 * math.pi * 7 + 0.4))
    folds = np.clip(folds, 0, 1) ** 1.6
    # light: an oval pool in the middle, brighter towards the lower middle, fading to black at the edges and top
    d = np.hypot((x - 0.5) / 0.46, (y - 0.56) / 0.56)
    light = np.clip(1 - d, 0, 1) ** 1.5
    floor = np.clip((y - 0.72) / 0.28, 0, 1) ** 2 * 0.55 * np.clip(1 - np.abs(x - 0.5) / 0.75, 0, 1)
    lum = folds * light * 1.15 + floor * (0.6 + 0.4 * folds)
    c = np.array(colour, np.float32)[None, None, :] / 255
    img = lum[..., None] * c * 1.25 + 0.025
    img += rng.normal(0, 0.012, (h, w, 1))  # film grain
    return Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))


def tracked_width(d, text, fnt, tr):
    return sum(d.textlength(ch, font=fnt) for ch in text) + tr * (len(text) - 1)


def draw_tracked(d, cx, y, text, fnt, fill, tr):
    x = cx - tracked_width(d, text, fnt, tr) / 2
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + tr


def worn(mask, seed=11):
    """Give bold lettering a worn print look: small holes inside the strokes and a spray of specks on the right."""
    rng = np.random.default_rng(seed)
    a = np.asarray(mask).astype(np.float32) / 255
    h, w = a.shape
    noise = rng.random((h // 3 + 1, w // 3 + 1)).astype(np.float32)
    noise = np.asarray(Image.fromarray((noise * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255
    fine = rng.random((h, w)).astype(np.float32)
    holes = (noise > 0.83) & (fine > 0.40)
    a = a * np.where(holes, 0.25, 1.0)
    # specks: drifting off the right end of the word
    ys, xs = np.nonzero(a > 0.5)
    if len(xs):
        x1, y0, y1 = xs.max(), ys.min(), ys.max()
        for _ in range(200):
            px = x1 - 24 + min(rng.exponential(18), 80)
            py = rng.uniform(y0, y1)
            r = rng.uniform(0.6, 2.0)
            yy, xx = int(py), int(px)
            if 0 <= xx < w and 0 <= yy < h:
                s = max(1, int(r))
                a[max(0, yy - s):yy + s, max(0, xx - s):xx + s] = np.maximum(
                    a[max(0, yy - s):yy + s, max(0, xx - s):xx + s], rng.uniform(0.4, 0.9))
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def centre_block(cfg, w, scale=1.0):
    """IVEX mark, italic line and the two-line title as one RGBA block."""
    s = scale
    mark = logo(int(92 * s))
    italic = ImageFont.truetype(os.path.join(FONTS, "PlayfairDisplay_Italic_Variable.ttf"), int(40 * s))
    light, heavy = font("Light", int(74 * s)), font("Black", int(96 * s))
    block_h = int(440 * s)
    block = Image.new("RGBA", (w, block_h), (0, 0, 0, 0))
    block.alpha_composite(mark, ((w - mark.width) // 2, 0))
    d = ImageDraw.Draw(block)
    y = mark.height + int(34 * s)
    d.text((w / 2, y), cfg["ust"], font=italic, fill=(225, 215, 215), anchor="mt")
    y += int(70 * s)
    draw_tracked(d, w / 2, y, cfg["baslik"][0], light, (240, 236, 236), int(6 * s))
    y += int(92 * s)
    m = Image.new("L", (w, block_h), 0)
    draw_tracked(ImageDraw.Draw(m), w / 2, y, cfg["baslik"][1], heavy, 255, int(2 * s))
    m = worn(m)
    block.alpha_composite(Image.merge("RGBA", (*[Image.new("L", m.size, 246)] * 3, m)))
    box = block.getbbox()
    return block.crop((0, box[1], w, box[3]))


def fit_logo(img, max_w, max_h, area):
    """Scale so every logo carries about the same visual weight, within the cell.

    Weight is the geometric mean of the bounding-box area and the ink area: a heavy wordmark comes out a little
    smaller, a thin one a little larger, instead of all boxes being equal."""
    img = img.crop(img.getbbox())
    ink = float(np.asarray(img.getchannel("A")).sum()) / 255
    weight = math.sqrt(img.width * img.height * ink * 4)
    s = math.sqrt(area / weight)
    s = min(s, max_w / img.width, max_h / img.height)
    return img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))), Image.LANCZOS)


def grid(logos, top, bottom, x0, x1, cols, cell_h, gap):
    """Place logos in rows of `cols` between x0..x1: the first half above the centre block, the rest below."""
    n = len(logos)
    half = math.ceil(n / 2)
    spots = []
    for part, (y_edge, direction) in ((logos[:half], (top, -1)), (logos[half:], (bottom, 1))):
        rows = [part[i:i + cols] for i in range(0, len(part), cols)]
        if direction < 0:
            rows = rows[::-1]  # fill outward from the centre
        for r, row in enumerate(rows):
            cy = y_edge + direction * (gap + cell_h / 2 + r * cell_h)
            cw = (x1 - x0) / cols
            start = x0 + (x1 - x0 - cw * len(row)) / 2
            for c, img in enumerate(row):
                spots.append((img, start + cw * (c + 0.5), cy))
    return spots


def render(cfg, size, kind):
    w, h = size
    canvas = curtain(w, h, tuple(cfg["perde_rengi"])).convert("RGBA")
    n = len(cfg["logolar"])
    cols = 2 if n <= 8 else 4
    story = kind == "hikaye"
    half_rows = math.ceil(math.ceil(n / 2) / cols)  # logo rows above the centre block (below has at most as many)
    block = centre_block(cfg, w, (1.12 if story else 1.0) * (1.0 if half_rows == 1 else 0.86))
    gap = (90 if story else 70) if half_rows == 1 else (60 if story else 44)
    # content band: the story stays clear of the top bar and the reply bar, the post leaves room for the handle
    band = (250, 1560) if story else (50, h - 120)
    by = int((band[0] + band[1]) / 2 - block.height / 2)  # centre the whole composition in the band
    room = min(by - gap - band[0], band[1] - (by + block.height) - gap)
    cell_w = (w - 2 * 90) / cols
    cell_h = min(330 if story else 230, room / half_rows)
    area = (cell_w * 0.62) * (cell_h * 0.30) if cols == 2 else (cell_w * 0.7) * (cell_h * 0.3)
    logos = [fit_logo(Image.open(repo(p)).convert("RGBA"), cell_w * 0.78, cell_h * 0.86, area) for p in cfg["logolar"]]
    spots = grid(logos, by, by + block.height, 90, w - 90, cols, cell_h, gap)

    # soft dark halo behind the centre block so the title stays readable over the brightest part of the curtain
    halo = Image.new("L", (w, h), 0)
    ImageDraw.Draw(halo).ellipse((w * 0.12, by - 60, w * 0.88, by + block.height + 60), fill=120)
    halo = halo.filter(ImageFilter.GaussianBlur(90))
    canvas = Image.composite(Image.new("RGBA", (w, h), (8, 2, 3, 255)), canvas, halo)

    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    glow.alpha_composite(block, (0, by))
    for img, x, y in spots:
        glow.alpha_composite(img, (round(x - img.width / 2), round(y - img.height / 2)))
    soft = glow.filter(ImageFilter.GaussianBlur(14))
    soft.putalpha(soft.getchannel("A").point(lambda v: int(v * 0.35)))
    canvas.alpha_composite(soft)
    canvas.alpha_composite(glow)

    if cfg.get("alt"):
        d = ImageDraw.Draw(canvas)
        d.text((w / 2, h - (300 if story else 46)), cfg["alt"], font=font("Medium", 30), fill=(200, 190, 190), anchor="mb")

    top = min(y - img.height / 2 for img, _, y in spots)
    bottom = max(y + img.height / 2 for img, _, y in spots)
    limits = (250, 1700) if story else (60, h - 110)
    if top < limits[0] or bottom > limits[1]:
        print(f"UYARI: {kind} içerik sınır dışına taşıyor: {top:.0f}-{bottom:.0f}")
    return canvas.convert("RGB")


def main():
    cfg = json.load(open(repo("ivex-icerik", "ayarlar", "referanslar.json"), encoding="utf-8"))
    out_dir = repo(cfg["klasor"])
    os.makedirs(out_dir, exist_ok=True)
    for kind, size in cfg["boyutlar"].items():
        p = os.path.join(out_dir, f"{cfg['ad']}-{kind}.jpg")
        render(cfg, tuple(size), kind).save(p, quality=95)
        print("kaydedildi:", os.path.relpath(p, repo()))


if __name__ == "__main__":
    main()
