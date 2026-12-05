"""IVEX & CO - ince çizgiyle çizilen logo açılışı (9 sn, 1080x1920).

Kullanım:  python3 logo_cizim.py
Tarz (referans Reels kapağından): koyu yeşil düz zemin, ince açık çizgilerle çizilen logo, harflerin içinden
yukarı çıkan ok. IVEX'in harfleri düz çizgilerden oluşur; her çizgi sırayla çizilir, X'in ortasından büyüme oku çıkar,
ardından "& CO" ve "CREATE · TRANSFORM · GROW". Ses: kalem sürtünmesi, ok için hava sesi ve vuruş; müzik yok.
"""
import math
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ses  # noqa: E402
from marka import HERE, LIME, repo  # noqa: E402

W, H, FPS, TOTAL = 1080, 1920, 30, 9.0
SS = 2                                   # supersampling for clean thin strokes
BG = (30, 46, 32)
CREAM = (238, 240, 224)
STROKE = 7
TOP, BOT = 800, 1000
MID = (TOP + BOT) / 2
OUT = repo("ivex-icerik", "ivex-logo-cizim-reels.mp4")
LIGHT = os.path.join(HERE, "fonts", "Montserrat_300Light.ttf")

# (start, duration, from, to, colour) — drawn in this order, each from its first point
STROKES = [
    (0.45, 0.35, (242, TOP), (242, BOT), CREAM),                      # I
    (0.75, 0.30, (302, TOP), (377, BOT), CREAM),                      # V
    (0.95, 0.30, (452, TOP), (377, BOT), CREAM),
    (1.20, 0.25, (512, TOP), (512, BOT), CREAM),                      # E
    (1.40, 0.20, (512, TOP), (627, TOP), CREAM),
    (1.50, 0.18, (512, MID), (612, MID), CREAM),
    (1.60, 0.20, (512, BOT), (627, BOT), CREAM),
    (1.85, 0.30, (687, TOP), (837, BOT), LIME),                       # X
    (2.05, 0.30, (837, TOP), (687, BOT), LIME),
]
ARROW_AT, ARROW_DUR = 2.55, 0.35
ARROW_X, ARROW_FROM, ARROW_TO = 762, 1015, 690
CO_AT, TAG_AT, SITE_AT, FADE_AT = 3.3, 3.9, 5.4, 8.4
TAG = "CREATE · TRANSFORM · GROW"


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - W / 2) / W, (yy - H * 0.47) / H)
    k = 1 - 0.35 * np.clip(r / 0.75, 0, 1) ** 1.8
    a = np.array(BG, np.float32)[None, None] * k[..., None]
    a += np.random.default_rng(4).normal(0, 1.6, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def line(d, p0, p1, colour, w):
    d.line([(p0[0] * SS, p0[1] * SS), (p1[0] * SS, p1[1] * SS)], fill=colour, width=w * SS)
    r = w * SS / 2
    for x, y in (p0, p1):
        d.ellipse((x * SS - r, y * SS - r, x * SS + r, y * SS + r), fill=colour)


def strokes_layer(t):
    """The drawn lines up to time t (region 0..W x 600..1250, supersampled)."""
    y0, h = 600, 650
    im = Image.new("RGBA", (W * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def sh(p):
        return (p[0], p[1] - y0)
    for s, dur, a, b, col in STROKES:
        p = ease((t - s) / dur)
        if p <= 0:
            continue
        e = (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
        line(d, sh(a), sh(e), col, STROKE)
    p = ease((t - ARROW_AT) / ARROW_DUR)
    if p > 0:
        tip = ARROW_FROM + (ARROW_TO - ARROW_FROM) * p
        line(d, sh((ARROW_X, ARROW_FROM)), sh((ARROW_X, tip)), LIME, STROKE)
        hp = ease((t - ARROW_AT - ARROW_DUR + 0.05) / 0.15)
        if hp > 0:
            for side in (-1, 1):
                end = (ARROW_X + side * 34 * hp, tip + 34 * hp)
                line(d, sh((ARROW_X, tip)), sh(end), LIME, STROKE)
    im = im.resize((W, h), Image.LANCZOS)
    return im, y0


def text_layer(text, size, colour, tracking, alpha_per_char=None):
    f = ImageFont.truetype(LIGHT, size * SS)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    widths = [d0.textlength(c, font=f) for c in text]
    tw = sum(widths) + tracking * SS * (len(text) - 1)
    im = Image.new("RGBA", (int(tw) + 8, int(size * SS * 1.4)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 4
    for i, c in enumerate(text):
        a = 255 if alpha_per_char is None else int(255 * alpha_per_char[i])
        if a > 0:
            d.text((x, 0), c, font=f, fill=colour + (a,))
        x += widths[i] + tracking * SS
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS)


def put(canvas, layer, cx, y, alpha=1.0, dy=0):
    if alpha <= 0:
        return
    if alpha < 1:
        layer = layer.copy()
        layer.putalpha(layer.getchannel("A").point(lambda v: round(v * alpha)))
    canvas.alpha_composite(layer, (round(cx - layer.width / 2), round(y + dy)))


def frame(t, bg, co, site):
    f = bg.copy()
    lay, y0 = strokes_layer(t)
    # soft glow, brighter for a moment when the arrow lands
    pulse = math.exp(-max(0.0, t - (ARROW_AT + ARROW_DUR)) / 0.25) if t >= ARROW_AT + ARROW_DUR else 0.0
    glow = lay.filter(ImageFilter.GaussianBlur(10))
    glow.putalpha(glow.getchannel("A").point(lambda v: round(v * (0.35 + 0.6 * pulse))))
    f.alpha_composite(glow, (0, y0))
    f.alpha_composite(lay, (0, y0))
    a = ease((t - CO_AT) / 0.5)
    put(f, co, W / 2, 1050, a, 14 * (1 - a))
    n = len(TAG)
    per = [ease((t - TAG_AT - i * 1.1 / n) / 0.25) for i in range(n)]
    if per[0] > 0:
        put(f, text_layer(TAG, 30, LIME, 9, per), W / 2, 1140)
    put(f, site, W / 2, 1480, ease((t - SITE_AT) / 0.5))
    if t < 0.3:
        f = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), f, ease(t / 0.3))
    if t > FADE_AT:
        f = Image.blend(f, bg, ease((t - FADE_AT) / 0.6))
    return f.convert("RGB")


def sound():
    mix = np.zeros((int((TOTAL + 1) * ses.SR), 2))

    def add(at, sig, gain):
        i = int(at * ses.SR)
        sig = sig[: len(mix) - i] * gain
        mix[i:i + len(sig)] += sig
    for s, dur, *_ in STROKES:                         # pen scratch per line
        n = ses.noise(dur)
        scratch = ses.fft_filter(n, lo=2500, hi=9000) * ses.decay(dur, dur * 0.7, 0.01)[:, None]
        add(s, scratch, 0.22)
    add(ARROW_AT - 0.05, ses.whoosh(ARROW_DUR + 0.1, True), 0.9)
    add(ARROW_AT + ARROW_DUR, ses.impact(0.55), 0.55)
    add(ARROW_AT + ARROW_DUR + 0.02, ses.shimmer(1.6), 1.6)
    add(TAG_AT, ses.shimmer(1.4), 1.0)
    wet = ses.reverb(mix, 1.8) * 0.25
    return np.tanh((mix + wet)[: int(TOTAL * ses.SR)] * 1.2)


def main():
    bg = background()
    co = text_layer("& CO", 46, CREAM, 14)
    site = text_layer("www.ivex.com.tr", 26, (200, 210, 196), 4)
    tmp = OUT.replace(".mp4", "")
    audio = sound()
    sf.write(tmp + ".wav", (audio / max(1e-6, np.abs(audio).max()) * 0.9).astype(np.float32), ses.SR)
    ses.master(tmp + ".wav", tmp + "-yuksek.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp + "-yuksek.wav", "-af",
                    "alimiter=limit=0.8:level=false", "-c:a", "aac", "-b:a", "192k", tmp + ".m4a"], check=True)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                            f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", tmp + ".m4a", "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for i in range(round(TOTAL * FPS)):
        enc.stdin.write(frame(i / FPS, bg, co, site).tobytes())
    enc.stdin.close()
    enc.wait()
    for s in (".wav", "-yuksek.wav", ".m4a"):
        os.remove(tmp + s)
    frame(6.0, bg, co, site).save(repo("ivex-icerik", "ivex-logo-cizim-kapak.jpg"), quality=93)
    print("kaydedildi:", os.path.relpath(OUT, repo()))


if __name__ == "__main__":
    main()
