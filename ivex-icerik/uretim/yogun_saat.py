"""'Yoğun saat' hikâyesi: Farsça örnek görselin Türkçesi, IVEX renkleriyle, aynı arka plan fotoğrafı üstünde.

Kullanım:  python3 yogun_saat.py            # orijinal koyu ofis fotoğrafıyla
           python3 yogun_saat.py mor        # arka plan: IVEX tanıtım videosunun mavi-mor ışıklı karesi
           python3 yogun_saat.py studyo     # arka plan: IVEX stüdyo fotoğrafı (gölgeli, koyu)
           python3 yogun_saat.py yesil      # arka plan: IVEX'in koyu yeşil marka zemini
Taban: kaynak/takvim/yogun-saat-farsca.jpg (1290x2293 ekran görüntüsü). Eski yazı şeritleri yeni şeritlerin
altında kalır: her yeni şerit, eskisinin kapladığı alandan büyük çizilir. Alttaki düz ekran şeridi atılır,
sonuç 1080x1920 hikâye boyutuna getirilir.
Renkler: lime bant (üst etiket), koyu yeşil şeritler beyaz kenarlı ve lime vurgulu, beyaz açıklama şeridi,
lime çağrı şeridi.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hikayeler import clip_frame  # noqa: E402
from marka import GREEN, GREEN_DARK, LIME, WHITE, background, font, repo  # noqa: E402

SRC = repo("ivex-icerik", "kaynak", "takvim", "yogun-saat-farsca.jpg")
OUT = repo("ivex-icerik", "hikayeler", "ivex-hikaye-yogun-saat.jpg")
PURPLE = ("ivex-icerik/kaynak/ivex-tanitim-ham.mp4", 12)   # same frame as the -mavi stories
STORY_H = 2219                                   # below this the screenshot has a flat UI band

TAPE = "ÇOOOOK ÖNEMLİ"
OLD_TAPE = (350, 309, 939, 483)
# (old box to cover, text parts [(text, highlighted)])
LINES = [
    ((171, 608, 1112, 699), [("Unutma: ", False), ("14:00–19:00", True), (" arası hikâye", False)]),
    ((141, 749, 1144, 841), [("için ", False), ("yoğun saat değil.", True), (" Bu saatlerde", False)]),
    ((144, 890, 1140, 983), [("1–2 hikâye", True), (" yeter, çok gerekirse 3.", False)]),
    ((222, 1033, 1052, 1127), [("Hikâyelerini ", False), ("yoğun saatte", True), (" paylaş.", False)]),
]
NOTE_BOX = (240, 1206, 1045, 1277)
NOTE = [("Yoğun saat: ", True), ("insanların Instagram'da en çok olduğu saatler", False)]
CTA_BOX = (358, 1379, 931, 1439)
CTA = "Bunu gönder, başkaları da öğrensin"


def shadow(c, mask_img, offset=(0, 8), blur=14, alpha=150):
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    sh.putalpha(mask_img.point(lambda v: v * alpha // 255))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)), offset)


def pill(c, cover, parts, fnt, fill, text_col, hi_col, edge=None, pad=46, margin=14):
    """Rounded strip centred on the old one, at least as large as it plus a margin."""
    d = ImageDraw.Draw(c)
    tw = sum(d.textlength(t, font=fnt) for t, _ in parts)
    x0, y0, x1, y1 = cover
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w = max(x1 - x0 + 2 * margin, tw + 2 * pad)
    h = y1 - y0 + 2 * margin
    box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    m = Image.new("L", c.size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius=h / 2, fill=255)
    shadow(c, m)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle(box, radius=h / 2, fill=fill, outline=edge, width=7 if edge else 0)
    x = cx - tw / 2
    for t, hi in parts:
        d.text((x, cy + 2), t, font=fnt, fill=hi_col if hi else text_col, anchor="lm")
        x += d.textlength(t, font=fnt)


def tape(c):
    """Torn lime tape, larger than the old red one, slightly tilted, with soft creases."""
    x0, y0, x1, y1 = OLD_TAPE
    x0, y0, x1, y1 = x0 - 34, y0 - 26, x1 + 34, y1 + 26
    w, h = int(x1 - x0), int(y1 - y0)
    rng = np.random.default_rng(7)
    pts = []
    for k in range(0, w + 1, 18):                       # top edge, lightly torn
        pts.append((k, rng.uniform(0, 7)))
    for k in range(0, h + 1, 12):                       # right edge, zigzag
        pts.append((w - rng.uniform(0, 14), k))
    for k in range(w, -1, -18):
        pts.append((k, h - rng.uniform(0, 7)))
    for k in range(h, -1, -12):
        pts.append((rng.uniform(0, 14), k))
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    a = np.zeros((h, w, 3), np.float32) + np.array(LIME, np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for off, k in ((0.33, -18), (0.62, 14), (0.81, -10)):   # creases across the tape
        a += k * np.exp(-((xx / w - off) * 14) ** 2)[..., None]
    a += rng.normal(0, 3, (h, w, 1))
    lay = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    lay.putalpha(m)
    d = ImageDraw.Draw(lay)
    size = 78
    while d.textlength(TAPE, font=font("Black", size)) > w - 90:
        size -= 2
    d.text((w / 2, h / 2 + 4), TAPE, font=font("Black", size), fill=GREEN_DARK, anchor="mm")
    lay = lay.rotate(-1.6, expand=True, resample=Image.BICUBIC)
    px, py = int((x0 + x1) / 2 - lay.width / 2), int((y0 + y1) / 2 - lay.height / 2)
    sh = Image.new("L", c.size, 0)
    sh.paste(lay.getchannel("A"), (px, py))
    shadow(c, sh, (0, 10), 16, 170)
    c.alpha_composite(lay, (px, py))


def fill_crop(img, w, h):
    s0 = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s0), round(img.height * s0)), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def main():
    kind = sys.argv[1] if len(sys.argv) > 1 else ""
    mor = kind == "mor"
    if kind == "studyo":
        src = fill_crop(Image.open(repo("ivex-icerik", "fotograf", "studyo-golgeli-koyu.jpg")).convert("RGB"), 1290,
                        STORY_H)
        src = src.filter(ImageFilter.GaussianBlur(2))
    elif kind == "yesil":
        src = background((1290, STORY_H), seed=11)
    elif mor:
        frame = clip_frame(*PURPLE)                            # 1080x1920
        s0 = 1290 / frame.width
        frame = frame.resize((1290, round(frame.height * s0)), Image.LANCZOS)
        top = (frame.height - STORY_H) // 2
        src = frame.crop((0, top, 1290, top + STORY_H))
        # push the photo back a little so the strips read first: soft blur, slightly darker
        src = Image.eval(src.filter(ImageFilter.GaussianBlur(3)), lambda v: round(v * 0.85))
    else:
        src = ImageOps.exif_transpose(Image.open(SRC)).convert("RGB").crop((0, 0, 1290, STORY_H))
    c = src.convert("RGBA")
    tape(c)
    f = font("Bold", 46)
    for cover, parts in LINES:
        pill(c, cover, parts, f, GREEN, WHITE, LIME, edge=WHITE)
    pill(c, NOTE_BOX, NOTE, font("Bold", 33), WHITE, GREEN_DARK, GREEN, pad=40, margin=10)
    pill(c, CTA_BOX, [(CTA, False)], font("ExtraBold", 40), LIME, GREEN_DARK, GREEN_DARK, pad=48, margin=16)
    # story size 1080x1920: scale to 1920 high, trim the sides evenly
    s = 1920 / STORY_H
    img = c.convert("RGB").resize((round(1290 * s), 1920), Image.LANCZOS)
    left = (img.width - 1080) // 2
    out = OUT.replace(".jpg", f"-{kind}.jpg") if kind else OUT
    img.crop((left, 0, left + 1080, 1920)).save(out, quality=94)
    print("kaydedildi:", os.path.relpath(out, repo()))


if __name__ == "__main__":
    main()
