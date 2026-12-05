"""IVEX - Türkçe kinetik yazı Reels'i (1080x1920, 30 fps, ~17 sn).

Kullanım:  python3 kinetik.py
Mantık (referans Reels'ten): koyu yeşil ve lime zeminde, ritimle kesilen kelimeler bir cümle kurar
("biz sadece post atmıyoruz. biz üretiyoruz: strateji, çekim ... büyüme. tekrar."), ardından IVEX çizgi logosu
(kapak, logo_cizim.py) çizilir, en sonda Instagram takip kartı gelir. Ses: kesmelere oturan vuruşlar, hava sesleri,
klavye tıkları ve logonun kendi sesleri; müzik yok.
"""
import math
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
BOLD = os.path.join(HERE, "fonts", "Montserrat_700Bold.ttf")
XBOLD = os.path.join(HERE, "fonts", "Montserrat_800ExtraBold.ttf")
SEMI = os.path.join(HERE, "fonts", "Montserrat_600SemiBold.ttf")
HANDLE = "@ivex.tr"

D, Lm = "koyu", "lime"
# (duration, background, kind, words, size, entry)
#   tek   : one word, centred
#   ust   : only the small top word of the next stack, already in its stack position
#   yigin : small word above a big word (the big one enters)
SHOTS = [
    (0.73, D, "tek", ("biz",), 168, "bulanik"),
    (0.67, Lm, "yigin", ("biz", "sadece"), 0, "bulanik"),
    (0.60, D, "ust", ("post", "atmıyoruz"), 0, "bulanik"),
    (0.53, Lm, "yigin", ("post", "atmıyoruz"), 0, "bulanik"),
    (0.50, D, "tek", ("biz",), 330, "bulanik"),
    (0.47, Lm, "tek", ("üretiyoruz",), 168, "burgu"),
    (0.47, D, "tek", ("strateji",), 168, "bulanik"),
    (0.40, Lm, "tek", ("çekim",), 168, "bulanik"),
    (0.50, Lm, "tek", ("kurgu",), 168, "bulanik"),
    (0.45, D, "tek", ("enerji",), 168, "bulanik"),
    (0.42, Lm, "tek", ("tasarım",), 168, "bulanik"),
    (0.46, Lm, "tek", ("reklam",), 168, "bulanik"),
    (0.48, D, "tek", ("fikir",), 168, "bulanik"),
    (0.47, D, "tek", ("duygu",), 168, "bulanik"),
    (0.80, Lm, "tek", ("büyüme",), 168, "bulanik"),
    (0.30, Lm, "tek", ("tekr.",), 168, "yaz"),
    (0.30, D, "tek", ("tekra",), 168, "yaz"),
    (0.30, Lm, "tek", ("tekrar.",), 168, "yaz"),
    (0.30, D, "tek", ("tekrar.",), 168, "yaz"),
]
STARTS = [round(sum(s[0] for s in SHOTS[:k]), 4) for k in range(len(SHOTS) + 1)]
WORDS_END = float(STARTS[-1])
LOGO_DUR, LOGO_SPEED, LOGO_FROM = 4.3, 1.4, 0.45   # logo_cizim timeline, 1.4x faster, from the first stroke
END_DUR = 3.6
TOTAL = WORDS_END + LOGO_DUR + END_DUR
IG_STOPS = [(0.0, (254, 218, 117)), (0.3, (250, 126, 30)), (0.6, (214, 41, 118)), (0.8, (150, 47, 191)),
            (1.0, (79, 91, 213))]


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def back(x):
    """Ease out with a small overshoot."""
    x = min(max(x, 0.0), 1.0)
    c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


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


def text(word, size, colour, path=BOLD, track=-0.025):
    """Tight RGBA layer of a word (kerning kept, slightly tightened tracking), padded for blur."""
    key = (word, size, colour, path)
    if key in _cache:
        return _cache[key]
    f = ImageFont.truetype(path, size)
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


def fit(word, path, width, top):
    s = top
    while s > 60:
        im, pad = text(word, s, (0, 0, 0), path)
        if im.width - 2 * pad <= width:
            return s
        s -= 6
    return s


def stack_layout(small, big, colour):
    """Positions of a small word sitting on the top-left of a big word (centres of the ink boxes)."""
    bs = fit(big, XBOLD, 900, 300)
    bim, bp = text(big, bs, colour, XBOLD)
    sim, sp = text(small, int(bs * 0.48), colour, BOLD)
    bw, bh = bim.width - 2 * bp, bim.height - 2 * bp
    sw, sh = sim.width - 2 * sp, sim.height - 2 * sp
    bcx, bcy = W / 2, H * 0.5
    sx0 = bcx - bw / 2 + bw * 0.03
    scy = bcy - bh / 2 - 8 - sh / 2
    return (sim, sp, sx0 + sw / 2, scy), (bim, bp, bcx, bcy)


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


# ── Instagram glyph ──────────────────────────────────────────────────────────────────────────────────
def ig_mask(size):
    ss = 4
    s = size * ss
    m = Image.new("L", (s, s), 0)
    d = ImageDraw.Draw(m)
    sw = round(s * 0.085)
    d.rounded_rectangle((sw / 2, sw / 2, s - sw / 2, s - sw / 2), radius=s * 0.28, outline=255, width=sw)
    r = s * 0.22
    d.ellipse((s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r), outline=255, width=sw)
    q = s * 0.055
    d.ellipse((s * 0.76 - q, s * 0.24 - q, s * 0.76 + q, s * 0.24 + q), fill=255)
    return m.resize((size, size), Image.LANCZOS)


def ig_gradient(size):
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32) / max(1, size - 1)
    t = np.clip((xx + (1 - yy)) / 2, 0, 1)
    out = np.zeros((size, size, 3), np.float32)
    for (t0, c0), (t1, c1) in zip(IG_STOPS, IG_STOPS[1:]):
        sel = (t >= t0) & (t <= t1)
        u = ((t - t0) / (t1 - t0))[..., None]
        out = np.where(sel[..., None], np.array(c0) * (1 - u) + np.array(c1) * u, out)
    return out


def ig_glyph(size, solid, mix, alpha=1.0):
    m = np.asarray(ig_mask(size)).astype(np.float32) / 255
    col = np.array(solid, np.float32)[None, None] * (1 - mix) + ig_gradient(size) * mix
    rgba = np.dstack([col, m * 255 * alpha])
    return Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA")


def watermark(f, t, dark_bg):
    solid = (245, 247, 240) if dark_bg else DARK
    mix = ease((t - 1.2) / 1.4)
    g = ig_glyph(46, solid, mix, 0.9)
    f.alpha_composite(g, (W - 108 - 23, 452))
    h, hp = text(HANDLE, 17, solid + (255,) if len(solid) == 3 else solid, SEMI, 0.04)
    put(f, h, hp, W - 108, 452 + 46 + 18, alpha=0.8)


# ── frames ───────────────────────────────────────────────────────────────────────────────────────────
def word_frame(t, res):
    i = int(np.searchsorted(STARTS, t, side="right")) - 1
    i = min(i, len(SHOTS) - 1)
    dur, bgk, kind, words, size, entry = SHOTS[i]
    u = float(t - STARTS[i])
    dark_bg = bgk == D
    f = (res["dark"] if dark_bg else res["lime"]).copy()
    f.alpha_composite(res["specks_d" if dark_bg else "specks_l"][int(t * FPS / 2) % 4])
    colour = LIME + (255,) if dark_bg else DARK + (255,)
    e = ease(u / 0.13)
    blur = 15 * (1 - e) ** 1.4 if entry == "bulanik" else 0.0
    grow = 1 + 0.10 * (1 - e) if entry == "bulanik" else 1.0
    drift = 1 + 0.03 * u / dur
    if kind == "tek":
        layer, pad = text(words[0], size, colour, XBOLD if size > 200 else BOLD)
        if entry == "burgu":
            layer = twist(layer, ease(u / 0.26))
        put(f, layer, pad, W / 2, H * 0.47, grow * drift, blur)
    else:
        (sim, sp, sx, sy), (bim, bp, bx, by) = stack_layout(words[0], words[1], colour)
        if kind == "ust":
            put(f, sim, sp, sx, sy, grow * drift, blur)
        else:
            put(f, sim, sp, sx, sy, drift)
            put(f, bim, bp, bx, by, grow * drift, blur)
    watermark(f, t, dark_bg)
    return f.convert("RGB")


def logo_frame(v, res):
    return L.frame(LOGO_FROM + v * LOGO_SPEED, res["logo_bg"], res["co"], res["site"])


def end_frame(w, res):
    base = res["logo_last"]
    f = Image.blend(base, res["black"], 0.9 * ease(w / 0.25))
    cx, cy = W / 2, 900
    a = ease((w - 0.08) / 0.12)
    if a > 0:
        sc = 0.55 + 0.45 * back((w - 0.08) / 0.38)
        size = max(8, round(176 * sc))
        g = ig_glyph(size, (250, 250, 248), ease((w - 0.6) / 0.6), a)
        f.paste(g, (round(cx - size / 2), round(cy - size / 2)), g)
    ha = ease((w - 0.3) / 0.35)
    if ha > 0:
        h, hp = text(HANDLE, 44, (250, 250, 248, 255), BOLD, 0.0)
        hb = h.copy()
        hb.putalpha(hb.getchannel("A").point(lambda q: round(q * ha)))
        f.paste(hb, (round(cx - hb.width / 2), round(cy + 88 + 46 - hb.height / 2 + 18 * (1 - ha))), hb)
    ta = ease((w - 0.95) / 0.4)
    if ta > 0:
        tt, tp = text("takip et", 30, LIME + (255,), SEMI, 0.14)
        tb = tt.copy()
        tb.putalpha(tb.getchannel("A").point(lambda q: round(q * ta)))
        f.paste(tb, (round(cx - tb.width / 2), round(cy + 88 + 108 - tb.height / 2)), tb)
    return f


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
    for k, (dur, bgk, kind, words, size, entry) in enumerate(SHOTS):
        t0 = STARTS[k]
        if entry == "yaz":
            for j in range(len(words[0]) if k == len(SHOTS) - 4 else 1):
                add(t0 + j * 0.05, click(), 0.55)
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
    add(en + 0.1, ses.blip(1320, 0.25), 0.25)
    add(en + 0.6, ses.shimmer(1.4), 1.2)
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
