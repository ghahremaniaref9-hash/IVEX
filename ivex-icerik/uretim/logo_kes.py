"""Instagram profil fotoğrafından marka logosu kesme: şeffaf PNG, siyah / beyaz (ve varsa marka rengi) sürümler.

Kullanım:  python3 logo_kes.py
Kaynak: kaynak/logolar/<marka>-profil.png (ekran görüntüsünden kesilmiş profil yuvarlağı, yaklaşık 160 px).
Logo yazısı zeminden ayrılır (açık zeminde koyu yazı ya da koyu zeminde açık yazı), 8 kat büyütülür ve kenarlar
keskinleştirilir. Kaynak küçük olduğu için sonuç baskı kalitesinde değildir; resmî logo dosyası her zaman daha iyidir.
Markanın kendi logo dosyası varsa (kaynak/logolar/<marka>-kaynak.*) o kullanılır: FILES listesindeki her marka
için logoyu zeminden ayıran küçük bir fonksiyon var; sonuç aynı tek renk beyaz / siyah şeffaf PNG'dir.
Çıktı: logolar/markalar/<marka>-<renk>.png ve önizleme sayfası logolar/markalar/onizleme.png.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marka import font, repo  # noqa: E402

SCALE = 8
# name, ink on "light" or "dark" ground, share of the circle radius that holds the logo, extra colours,
# optional crop of the profile picture (fractions) - SAYKI's tagline is too small to survive, so only the word
BRANDS = [
    ("hatemoglu", "light", 0.84, {}, None),
    ("sayki", "light", 0.84, {}, (0, 0, 1, 0.548)),
    ("mathilda", "dark", 0.84, {}, None),
    ("godiva", "dark", 0.93, {"altin": (232, 214, 168)}, None),
]
# brands whose emblem does not survive the small source: also set as a typeset wordmark
TYPESET = {"godiva": ("GODIVA", "BELGIUM 1926")}


def ink_alpha(img, ground, keep, crop=None):
    """0..1 ink coverage inside the circle: how far each pixel is from the ground towards the ink."""
    a = np.asarray(img.convert("L")).astype(np.float32)
    h, w = a.shape
    yy, xx = np.mgrid[0:h, 0:w]
    r = min(w, h) / 2
    inside = np.hypot(xx - w / 2 + 0.5, yy - h / 2 + 0.5) < r * keep
    if crop:
        x0, y0, x1, y1 = crop
        inside &= (xx >= x0 * w) & (xx < x1 * w) & (yy >= y0 * h) & (yy < y1 * h)
    vals = a[inside]
    if ground == "light":
        bg, ink = np.percentile(vals, 90), np.percentile(vals, 0.5)
        cov = (bg - a) / max(bg - ink, 1)
    else:
        bg, ink = np.percentile(vals, 35), np.percentile(vals, 99.7)
        cov = (a - bg) / max(ink - bg, 1)
    cov = np.clip(cov, 0, 1) * inside
    cov[cov < 0.12] = 0  # ground noise and JPEG specks
    return cov


def crisp(cov):
    """Upscale the coverage map and tighten its edges so the letters read as clean shapes."""
    h, w = cov.shape
    big = Image.fromarray((cov * 255).astype(np.uint8)).resize((w * SCALE, h * SCALE), Image.BICUBIC)
    big = big.filter(ImageFilter.GaussianBlur(SCALE * 0.35))
    a = np.asarray(big).astype(np.float32) / 255
    t = np.clip((a - 0.30) / 0.32, 0, 1)
    a = t * t * (3 - 2 * t)  # smoothstep
    img = Image.fromarray((a * 255).astype(np.uint8))
    box = img.getbbox()
    pad = SCALE * 6
    img = img.crop((box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad))
    return img


def smooth(a, lo, hi):
    t = np.clip((a - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def upscale(cov, k, blur=0.35):
    h, w = cov.shape
    big = Image.fromarray((np.clip(cov, 0, 1) * 255).astype(np.uint8)).resize((w * k, h * k), Image.BICUBIC)
    if blur:
        big = big.filter(ImageFilter.GaussianBlur(k * blur))
    return np.asarray(big).astype(np.float32) / 255


def trim(a, pad):
    img = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    box = img.getbbox()
    return img.crop((box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad))


def mekan_sizin(img):
    """White letters, a thin white frame and the red anarchy A on a black plate, inside an outer red line.

    Everything lighter than the plate inside the white frame is ink (the red A too); the outer red line is left
    out, so the one-colour logo is the framed plate with its lettering."""
    a = np.asarray(img).astype(np.float32)
    mn, mx = a.min(2), a.max(2)
    ys, xs = np.nonzero(mn > 200)  # the white frame is the outermost white
    inside = np.zeros(mn.shape, bool)
    inside[ys.min() - 1:ys.max() + 2, xs.min() - 1:xs.max() + 2] = True
    cov = np.clip((mx - 20) / (230 - 20), 0, 1) * inside
    return trim(smooth(upscale(cov, 5), 0.32, 0.62), 30)


def mutfella(img):
    """Line art and lettering on a black disc: everything lighter than the disc is ink; the red ring is left out."""
    a = np.asarray(img).astype(np.float32)
    mx, mn = a.max(2), a.min(2)
    ys, xs = np.nonzero(mx < 60)
    cx, cy, r = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, (xs.max() - xs.min()) / 2
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    d = np.hypot(xx - cx, yy - cy) / r
    ground = np.median(mx[d < 0.3][mx[d < 0.3] < 60])
    cov = np.clip((mx - ground - 8) / (np.percentile(mx[d < 0.85], 99.7) - ground - 8), 0, 1)
    cov *= d < 0.935  # the disc's own bevelled rim is not part of the logo
    ring = (d > 0.86) & ((mx - mn) > 35)  # the red ring near the edge
    cov[ring] = 0
    band = d > 0.86  # in the ring band keep only the white arm line, which enters from the upper left
    cov[band] *= (mn[band] > 120) & (xx[band] < cx - 0.5 * r) & (yy[band] < cy)
    cov[cov < 0.1] = 0
    return trim(smooth(upscale(cov, 2, 0.3), 0.2, 0.7), 40)


def versa_aurelia(img):
    """Gold script over a light grey VA monogram on cream: script solid, monogram kept as a faint layer."""
    a = np.asarray(img).astype(np.float32)
    chroma, lum = a.max(2) - a.min(2), a.mean(2)
    bg_c, bg_l = np.median(chroma), np.median(lum)
    script = np.clip((chroma - bg_c - 4) / (np.percentile(chroma, 99.5) - bg_c - 4), 0, 1)
    dark = np.clip((bg_l - lum - 3) / (bg_l - np.percentile(lum[chroma < 6], 2) - 3), 0, 1)
    mono = dark * (1 - script) * (chroma < bg_c + 2)
    script = smooth(upscale(script, 3, 0.25), 0.18, 0.62)
    mono = smooth(upscale(mono, 3, 0.4), 0.3, 0.8)
    return trim(np.maximum(script, mono * 0.24), 30)


# brands that sent their own logo file: kaynak/logolar/<name>-kaynak.<ext>
FILES = [
    ("mekan-sizin", "png", mekan_sizin),
    ("mutfella", "jpg", mutfella),
    ("versa-aurelia", "png", versa_aurelia),
]


def main():
    src_dir, out_dir = repo("ivex-icerik", "kaynak", "logolar"), repo("ivex-icerik", "logolar", "markalar")
    os.makedirs(out_dir, exist_ok=True)
    previews = []
    for name, ground, keep, extra, crop in BRANDS:
        img = Image.open(os.path.join(src_dir, f"{name}-profil.png")).convert("RGB")
        alpha = crisp(ink_alpha(img, ground, keep, crop))
        if name in TYPESET:  # the emblem is too broken at this size: ship the typeset wordmark only
            mark = typeset(*TYPESET[name])
            save_all(out_dir, name, mark, extra)
            previews.append((name + " (yazı)", mark, extra))
            continue
        save_all(out_dir, name, alpha, extra)
        previews.append((name, alpha, extra))
    for name, ext, cut in FILES:
        alpha = cut(Image.open(os.path.join(src_dir, f"{name}-kaynak.{ext}")).convert("RGB"))
        save_all(out_dir, name, alpha, {})
        previews.append((name, alpha, {}))
    sheet_out(out_dir, previews)


def save_all(out_dir, name, alpha, extra):
    colours = {"siyah": (17, 17, 17), "beyaz": (255, 255, 255), **extra}
    for cname, rgb in colours.items():
        out = Image.new("RGBA", alpha.size, rgb + (0,))
        out.putalpha(alpha)
        p = os.path.join(out_dir, f"{name}-{cname}.png")
        out.save(p)
        print("kaydedildi:", os.path.relpath(p, repo()), out.size)


def typeset(word, line):
    """Brand name set in a classic high-contrast serif with wide tracking, a small tracked line under it."""
    from marka import HERE
    path = os.path.join(HERE, "fonts", "PlayfairDisplay_Variable.ttf")
    big, small = ImageFont.truetype(path, 220), ImageFont.truetype(path, 62)
    for f, wght in ((big, 500), (small, 600)):
        try:
            f.set_variation_by_axes([wght])
        except Exception:
            pass
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    track_big, track_small = 34, 22
    wb = sum(d.textlength(c, font=big) for c in word) + track_big * (len(word) - 1)
    ws = sum(d.textlength(c, font=small) for c in line) + track_small * (len(line) - 1)
    w, h = int(max(wb, ws)) + 80, 380
    img = Image.new("L", (w, h), 0)
    g = ImageDraw.Draw(img)
    for text, f, tr, y in ((word, big, track_big, 20), (line, small, track_small, 270)):
        x = (w - (sum(g.textlength(c, font=f) for c in text) + tr * (len(text) - 1))) / 2
        for c in text:
            g.text((x, y), c, font=f, fill=255)
            x += g.textlength(c, font=f) + tr
    box = img.getbbox()
    return img.crop((box[0] - 40, box[1] - 40, box[2] + 40, box[3] + 40))


def sheet_out(out_dir, previews):
    """Preview sheet: each logo in black on white and in white (or brand colour) on black."""
    cell_w, cell_h = 700, 300
    sheet = Image.new("RGB", (cell_w * 2, cell_h * len(previews) + 20), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, (name, alpha, extra) in enumerate(previews):
        y = i * cell_h + 10
        d.rectangle((cell_w, y, 2 * cell_w, y + cell_h - 10), fill=(12, 12, 12))
        s = min((cell_w - 120) / alpha.width, (cell_h - 90) / alpha.height)
        a = alpha.resize((round(alpha.width * s), round(alpha.height * s)), Image.LANCZOS)
        for x0, rgb in ((0, (17, 17, 17)), (cell_w, next(iter(extra.values()), (255, 255, 255)))):
            tile = Image.new("RGB", a.size, rgb)
            sheet.paste(tile, (x0 + (cell_w - a.width) // 2, y + (cell_h - 10 - a.height) // 2), a)
        d.text((14, y + 8), name, font=font("Medium", 20), fill=(150, 150, 150))
    p = os.path.join(out_dir, "onizleme.png")
    sheet.save(p)
    print("kaydedildi:", os.path.relpath(p, repo()))


if __name__ == "__main__":
    main()
