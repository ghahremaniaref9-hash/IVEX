"""'3-3-3 modeli' hikâyesi: Farsça örnek görselin Türkçesi, aynı tasarım ve aynı arka plan üstünde.

Kullanım:  python3 model_333.py            # orijinal arka planla (kırmızı bant, sarı bantlar, beyaz kutular)
           python3 model_333.py studyo     # arka plan: IVEX stüdyo fotoğrafı (gölgeli, koyu)
           python3 model_333.py yesil      # arka plan: IVEX'in koyu yeşil marka zemini
Taban: kaynak/takvim/333-modeli-farsca.jpg (1290x2293 ekran görüntüsü). Eski yazılar yeni bant ve kutuların
altında kalır: her yenisi, eskisinin kapladığı alandan büyük çizilir. Üstteki ekran çerçevesi (koyu şerit, yuvarlak
köşeler) silinir, sonuç 1080x1920 hikâye boyutuna getirilir.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marka import background, font, repo  # noqa: E402

SRC = repo("ivex-icerik", "kaynak", "takvim", "333-modeli-farsca.jpg")
OUT = repo("ivex-icerik", "hikayeler", "ivex-hikaye-333-modeli.jpg")
SW, SH = 1290, 2293
FRAME_ROWS = 26                                   # screenshot frame at the top

RED, YELLOW, WHITE, INK = (232, 50, 36), (245, 202, 90), (255, 255, 255), (18, 18, 18)

TAPE_RED = ((348, 384, 941, 515), "5K Altı Hesaplar:")
TAPES_YELLOW = [
    ((259, 692, 1031, 782), "Gönderi saatlerin için en iyi model:"),
    ((309, 802, 981, 906), "3-3-3 modeli"),
]
BOX_TIMES = ((313, 1072, 976, 1324), [
    "Yani 3 gönderi sabah 11:30'da,",
    "3 gönderi 13:30'da,",
    "3 gönderi de 23:00'te.",
])
BOX_NOTE = ((68, 1409, 1221, 1630),
            "Arkadaşlar, bir günde 3 gönderi demek değil!",
            ["“11:30'da 3 gönderi” derken şunu kastediyorum:",
             "Pazartesi, çarşamba ve cuma paylaşacaksan bu üçünü",
             "11:30'da paylaş. İşte 11:30'daki 3 gönderi bu.",
             "Sonraki günlerde paylaşacağın 3 gönderiyi de",
             "13:30'da paylaş."])


def torn_tape(c, cover, text, fill, ink, fnt, margin=(22, 14), angle=0.0, seed=1):
    """Tape strip with lightly torn edges, larger than the old one, text centred."""
    d = ImageDraw.Draw(c)
    tw = d.textlength(text, font=fnt)
    x0, y0, x1, y1 = cover
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w = int(max(x1 - x0 + 2 * margin[0], tw + 2 * 48))
    h = int(y1 - y0 + 2 * margin[1])
    rng = np.random.default_rng(seed)
    pts = []
    for k in range(0, w + 1, 16):
        pts.append((k, rng.uniform(0, 6)))
    for k in range(0, h + 1, 10):
        pts.append((w - rng.uniform(0, 12), k))
    for k in range(w, -1, -16):
        pts.append((k, h - rng.uniform(0, 6)))
    for k in range(h, -1, -10):
        pts.append((rng.uniform(0, 12), k))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    a = np.zeros((h, w, 3), np.float32) + np.array(fill, np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for off, k in ((0.3, -10), (0.66, 8)):                     # soft creases
        a += k * np.exp(-((xx / w - off) * 12) ** 2)[..., None]
    a += rng.normal(0, 2.5, (h, w, 1))
    lay = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    lay.putalpha(m)
    ImageDraw.Draw(lay).text((w / 2, h / 2 + 2), text, font=fnt, fill=ink, anchor="mm")
    if angle:
        lay = lay.rotate(angle, expand=True, resample=Image.BICUBIC)
    c.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))


def text_box(c, cover, lines, line_h, pad=(44, 26), margin=10, radius=16):
    """White rounded box centred on the old one (never smaller), lines = [(text, font)] centred."""
    d = ImageDraw.Draw(c)
    tw = max(d.textlength(t, font=f) for t, f in lines)
    x0, y0, x1, y1 = cover
    cx = (x0 + x1) / 2
    w = max(x1 - x0 + 2 * margin, tw + 2 * pad[0])
    h = max(y1 - y0 + 2 * margin, len(lines) * line_h + 2 * pad[1])
    top = y0 - margin
    d.rounded_rectangle((cx - w / 2, top, cx + w / 2, top + h), radius=radius, fill=WHITE)
    y = top + (h - len(lines) * line_h) / 2 + line_h / 2
    for t, f in lines:
        d.text((cx, y), t, font=f, fill=INK, anchor="mm")
        y += line_h


def base(kind):
    if kind == "studyo":
        img = Image.open(repo("ivex-icerik", "fotograf", "studyo-golgeli-koyu.jpg")).convert("RGB")
        s = max(SW / img.width, SH / img.height)
        img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
        x, y = (img.width - SW) // 2, (img.height - SH) // 2
        return img.crop((x, y, x + SW, y + SH)).filter(ImageFilter.GaussianBlur(2))
    if kind == "yesil":
        return background((SW, SH), seed=11)
    img = ImageOps.exif_transpose(Image.open(SRC)).convert("RGB")
    a = np.asarray(img).copy()
    a[:FRAME_ROWS] = a[2 * FRAME_ROWS - 1:FRAME_ROWS - 1:-1]       # mirror clean rows over the frame
    return Image.fromarray(a)


def main():
    kind = sys.argv[1] if len(sys.argv) > 1 else ""
    c = base(kind).convert("RGBA")
    cover, text = TAPE_RED
    torn_tape(c, cover, text, RED, WHITE, font("ExtraBold", 74), margin=(20, 8), seed=3)
    for k, (cover, text) in enumerate(TAPES_YELLOW):
        torn_tape(c, cover, text, YELLOW, INK, font("SemiBold", 54), margin=(18, 6), seed=10 + k)
    cover, lines = BOX_TIMES
    f = font("SemiBold", 56)
    text_box(c, cover, [(t, f) for t in lines], 80, pad=(46, 22))
    cover, head, body = BOX_NOTE
    d = ImageDraw.Draw(c)
    fb, fm = font("Bold", 34), font("Medium", 33)
    assert all(d.textlength(t, font=fm) <= 1100 for t in body)
    text_box(c, cover, [(head, fb)] + [(t, fm) for t in body], 50, pad=(40, 24))
    img = c.convert("RGB").resize((1080, 1920), Image.LANCZOS)     # 1290x2293 is 9:16 within a pixel
    out = OUT.replace(".jpg", f"-{kind}.jpg") if kind else OUT
    img.save(out, quality=95, subsampling=0)
    print("kaydedildi:", os.path.relpath(out, repo()))


if __name__ == "__main__":
    main()
