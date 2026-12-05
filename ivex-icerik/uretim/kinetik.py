"""IVEX - Türkçe kinetik yazı Reels'i (1080x1920, 30 fps, ~17 sn).

Kullanım:  python3 kinetik.py
Mantık (referans Reels'ten): koyu yeşil ve lime zeminde, ritimle kesilen tek tek kelimeler bir cümle kurar
("biz sadece post atmıyoruz. BİZ üretiyoruz: strateji, çekim ... büyüme. tekrar."), ardından IVEX çizgi logosu
(kapak, logo_cizim.py) çizilir, en sonda site adresi ve "takip et" gelir.
Yazı biçimi: Montserrat SemiBold, hafif harf aralığı (sağ üstteki @ivex.tr gibi). Instagram logosu yok.
Ses: kesmelere oturan vuruşlar, hava sesleri, klavye tıkları ve logonun kendi sesleri; müzik yok.
"""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import logo_cizim as L  # noqa: E402
import ses  # noqa: E402
from marka import HERE, LIME, repo  # noqa: E402

W, H, FPS = 1080, 1920, 30
DARK = L.BG                                   # same dark green as the logo, so the cut into the logo is seamless
OUT = repo("ivex-icerik", "ivex-kinetik-yazi-reels.mp4")
COVER = repo("ivex-icerik", "ivex-kinetik-yazi-kapak.jpg")
SEMI = os.path.join(HERE, "fonts", "Montserrat_600SemiBold.ttf")
TRACK = 0.03                                  # letter spacing of every word, like the @ivex.tr handle
HANDLE = "@ivex.tr"
SITE = "www.ivex.com.tr"                      # same address as under the logo

D, Lm = "koyu", "lime"
# (duration, background, word, size, entry)   size is a maximum: long words are fitted to the width
SHOTS = [
    (0.73, D, "biz", 150, "bulanik"),
    (0.67, Lm, "sadece", 230, "bulanik"),
    (0.60, D, "post", 150, "bulanik"),
    (0.53, Lm, "atmıyoruz", 230, "bulanik"),
    (0.50, D, "BİZ", 300, "bulanik"),
    (0.47, Lm, "üretiyoruz", 168, "burgu"),
    (0.47, D, "strateji", 168, "bulanik"),
    (0.40, Lm, "çekim", 168, "bulanik"),
    (0.50, Lm, "kurgu", 168, "bulanik"),
    (0.45, D, "enerji", 168, "bulanik"),
    (0.42, Lm, "tasarım", 168, "bulanik"),
    (0.46, Lm, "reklam", 168, "bulanik"),
    (0.48, D, "fikir", 168, "bulanik"),
    (0.47, D, "duygu", 168, "bulanik"),
    (0.80, Lm, "büyüme", 168, "bulanik"),
    (0.30, Lm, "tekrar.", 168, "yaz"),
    (0.30, D, "tekrar", 168, "yaz"),
    (0.30, Lm, "tekrar.", 168, "yaz"),
    (0.30, D, "tekrar.", 168, "yaz"),
]
STARTS = [round(sum(s[0] for s in SHOTS[:k]), 4) for k in range(len(SHOTS) + 1)]
WORDS_END = float(STARTS[-1])
LOGO_DUR, LOGO_SPEED, LOGO_FROM = 4.3, 1.4, 0.45   # logo_cizim timeline, 1.4x faster, from the first stroke
END_DUR = 3.6
TOTAL = WORDS_END + LOGO_DUR + END_DUR


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


# ── backgrounds and grain ────────────────────────────────────────────────────────────────────────────
def flat(colour, seed):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - W / 2) / W, (yy - H * 0.47) / H)
    k = 1 - 0.16 * np.clip(r / 0.75, 0, 1) ** 1.8
    a = np.array(colour, np.float32)[None, None] * k[..., None]
    a += np.random.default_rng(seed).normal(0, 1.4, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def specks(seed, colour):
    rng = np.random.default_rng(seed)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for _ in range(26):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.choice([1.0, 1.5, 2.0, 2.5])
        d.ellipse((x - r, y - r, x + r, y + r), fill=colour + (int(rng.uniform(50, 120)),))
    return im


# ── text ─────────────────────────────────────────────────────────────────────────────────────────────
_cache = {}


def text(word, size, colour, track=TRACK):
    """Tight RGBA layer of a word (kerning kept, extra letter spacing), padded for blur."""
    key = (word, size, colour, track)
    if key in _cache:
        return _cache[key]
    f = ImageFont.truetype(SEMI, size)
    xs = [f.getlength(word[:i]) + i * track * size for i in range(len(word))]
    x0, y0, x1, y1 = f.getbbox(word)
    width = int(xs[-1] + f.getlength(word[-1]) + 4)
    pad = 60
    im = Image.new("RGBA", (width + 2 * pad, y1 - y0 + 2 * pad), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for i, c in enumerate(word):
        dr.text((pad + xs[i], pad - y0), c, font=f, fill=colour)
    box = im.getchannel("A").getbbox()
    im = im.crop((box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad))
    _cache[key] = (im, pad)
    return _cache[key]


def fit(word, width, top):
    s = top
    while s > 60:
        im, pad = text(word, s, (0, 0, 0, 255))
        if im.width - 2 * pad <= width:
            return s
        s -= 6
    return s


def put(f, layer, pad, cx, cy, scale=1.0, blur=0.0, alpha=1.0):
    if scale != 1.0:
        layer = layer.resize((max(1, round(layer.width * scale)), max(1, round(layer.height * scale))),
                             Image.BICUBIC)
    if blur > 0.3:
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
    if alpha < 1:
        layer = layer.copy()
        layer.putalpha(layer.getchannel("A").point(lambda v: round(v * alpha)))
    f.alpha_composite(layer, (round(cx - layer.width / 2), round(cy - layer.height / 2)))


def twist(layer, p):
    """Ribbon un-twist entry: every column starts as a thin curved line and opens up, right side first."""
    a = np.asarray(layer).astype(np.float32)
    h, w = a.shape[:2]
    fx = np.arange(w) / max(1, w - 1)
    k = np.clip(p * 1.6 - (1 - fx) * 0.6, 0, 1)
    s = np.maximum(0.03, np.sin(k * np.pi / 2))
    off = (1 - k) * 70 * np.sin(fx * np.pi * 2.2 + p * 4)
    yy = np.arange(h)[:, None]
    cy = h / 2
    src = cy + (yy - cy - off[None, :]) / s[None, :]
    valid = (src >= 0) & (src <= h - 1)
    si = np.clip(np.round(src).astype(int), 0, h - 1)
    out = a[si, np.arange(w)[None, :]]
    out[~valid] = 0
    return Image.fromarray(out.astype(np.uint8), "RGBA")


# ── frames ───────────────────────────────────────────────────────────────────────────────────────────
def watermark(f, dark_bg):
    solid = (245, 247, 240) if dark_bg else DARK
    h, hp = text(HANDLE, 20, solid + (255,), 0.04)
    put(f, h, hp, W - 110, 476, alpha=0.85)


def word_frame(t, res):
    i = min(int(np.searchsorted(STARTS, t, side="right")) - 1, len(SHOTS) - 1)
    dur, bgk, word, size, entry = SHOTS[i]
    u = float(t - STARTS[i])
    dark_bg = bgk == D
    f = (res["dark"] if dark_bg else res["lime"]).copy()
    f.alpha_composite(res["specks_d" if dark_bg else "specks_l"][int(t * FPS / 2) % 4])
    colour = LIME + (255,) if dark_bg else DARK + (255,)
    e = ease(u / 0.13)
    blur = 15 * (1 - e) ** 1.4 if entry == "bulanik" else 0.0
    grow = 1 + 0.10 * (1 - e) if entry == "bulanik" else 1.0
    drift = 1 + 0.03 * u / dur
    layer, pad = text(word, fit(word, 920, size), colour)
    if entry == "burgu":
        layer = twist(layer, ease(u / 0.26))
    put(f, layer, pad, W / 2, H * 0.47, grow * drift, blur)
    watermark(f, dark_bg)
    return f.convert("RGB")


def logo_frame(v, res):
    return L.frame(LOGO_FROM + v * LOGO_SPEED, res["logo_bg"], res["co"], res["site"])


def end_frame(w, res):
    """Logo fades back, the web address and "takip et" come in (no Instagram logo)."""
    f = Image.blend(res["logo_last"], res["black"], 0.95 * ease(w / 0.25)).convert("RGBA")
    cy = 900
    sa = ease((w - 0.15) / 0.4)
    if sa > 0:
        st, sp = text(SITE, 52, (250, 250, 248, 255), 0.04)
        put(f, st, sp, W / 2, cy + 22 * (1 - sa), alpha=sa)
    ta = ease((w - 0.7) / 0.4)
    if ta > 0:
        tt, tp = text("takip et", 36, LIME + (255,), 0.12)
        put(f, tt, tp, W / 2, cy + 86 + 14 * (1 - ta), alpha=ta)
    return f.convert("RGB")


def frame(t, res):
    if t < WORDS_END:
        return word_frame(t, res)
    if t < WORDS_END + LOGO_DUR:
        return logo_frame(t - WORDS_END, res)
    return end_frame(t - WORDS_END - LOGO_DUR, res)


# ── sound ────────────────────────────────────────────────────────────────────────────────────────────
def click():
    sec = 0.05
    return ses.fft_filter(ses.noise(sec), lo=1800, hi=9000) * ses.decay(sec, 0.008)[:, None] * 0.6


def sound():
    mix = np.zeros((int((TOTAL + 2) * ses.SR), 2))

    def add(at, sig, gain):
        i = max(0, int(at * ses.SR))
        sig = sig[: len(mix) - i] * gain
        mix[i:i + len(sig)] += sig
    for k, (dur, bgk, word, size, entry) in enumerate(SHOTS):
        t0 = STARTS[k]
        if entry == "yaz":
            add(t0, click(), 0.6)
            add(t0, ses.hat(), 0.9)
            continue
        add(t0, ses.kick(), 0.55 if k else 0.7)
        add(t0, ses.hat(), 0.7)
        if entry == "burgu":
            add(t0 - 0.05, ses.whoosh(0.35, False), 0.9)
        elif k:
            add(t0 - 0.12, ses.whoosh(0.14, True), 0.45)
    add(STARTS[2] + 0.30, ses.hat(), 0.4)                 # small off-beats in the slow opening
    add(STARTS[0] + 0.36, ses.hat(), 0.35)
    add(WORDS_END - 0.5, ses.riser(0.5), 0.35)
    lo = WORDS_END                                        # the logo's own sounds, on the faster timeline
    for s, dur, *_ in L.STROKES:
        at = lo + (s - LOGO_FROM) / LOGO_SPEED
        d = dur / LOGO_SPEED
        n = ses.noise(d)
        add(at, ses.fft_filter(n, lo=2500, hi=9000) * ses.decay(d, d * 0.7, 0.01)[:, None], 0.22)
    arrow = lo + (L.ARROW_AT - LOGO_FROM) / LOGO_SPEED
    land = arrow + L.ARROW_DUR / LOGO_SPEED
    add(arrow - 0.05, ses.whoosh(L.ARROW_DUR / LOGO_SPEED + 0.1, True), 0.9)
    add(land, ses.impact(0.55), 0.55)
    add(land + 0.02, ses.shimmer(1.6), 1.5)
    add(lo + (L.TAG_AT - LOGO_FROM) / LOGO_SPEED, ses.shimmer(1.2), 0.9)
    en = WORDS_END + LOGO_DUR
    add(en, ses.whoosh(0.25, False), 0.6)
    add(en + 0.08, ses.kick(), 0.45)
    add(en + 0.15, ses.shimmer(1.4), 1.1)
    wet = ses.reverb(mix, 1.6) * 0.22
    return np.tanh((mix + wet)[: int(TOTAL * ses.SR)] * 1.15)


# ── main ─────────────────────────────────────────────────────────────────────────────────────────────
def resources():
    res = {"dark": flat(DARK, 1), "lime": flat(LIME, 2), "logo_bg": L.background(),
           "co": L.text_layer("& CO", 46, L.CREAM, 14),
           "site": L.text_layer("www.ivex.com.tr", 26, (200, 210, 196), 4),
           "specks_d": [specks(10 + i, (230, 240, 210)) for i in range(4)],
           "specks_l": [specks(20 + i, DARK) for i in range(4)]}
    res["black"] = Image.new("RGB", (W, H), (11, 13, 11))
    res["logo_last"] = logo_frame(LOGO_DUR, res)
    return res


def main():
    res = resources()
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
        enc.stdin.write(frame(i / FPS, res).tobytes())
    enc.stdin.close()
    enc.wait()
    for s in (".wav", "-yuksek.wav", ".m4a"):
        os.remove(tmp + s)
    L.frame(6.0, res["logo_bg"], res["co"], res["site"]).save(COVER, quality=93)   # same cover as the logo reel
    print("kaydedildi:", os.path.relpath(OUT, repo()), f"{TOTAL:.2f} sn")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--kareler":
        r = resources()
        for t in map(float, sys.argv[2:]):
            frame(t, r).save(os.path.join(os.environ.get("KARE_DIR", "."), f"kare_{t:05.2f}.jpg"), quality=85)
    else:
        main()
