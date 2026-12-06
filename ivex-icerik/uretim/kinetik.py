"""IVEX - Türkçe kinetik yazı Reels'i (1080x1920, 30 fps, ~17 sn).

Kullanım:  python3 kinetik.py
Mantık (referans Reels'ten): koyu yeşil ve lime zeminde, ritimle kesilen tek tek kelimeler bir cümle kurar
("biz sadece post atmıyoruz. BİZ üretiyoruz: strateji, çekim ... büyüme. tekrar."), ardından IVEX çizgi logosu
(kapak, logo_cizim.py) çizilir, en sonda site adresi ve "takip et" gelir.
Yazı biçimi: Montserrat SemiBold, hafif harf aralığı. Instagram logosu ve hesap etiketi yok.
Müzik: burada üretilen özgün, 140 BPM vuruşlu parça. Her kelime bir vuruşa oturur; "BİZ" ve logodan önce kısa
sessizlik, ardından sert vuruş gelir.
Seslendirme: Harrison her kelimeyi ekranda belirdiği anda okur (kaynak/seslendirme/harrison-kinetik/00-04.mp3);
müzik sesin altında kısılır.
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
SITE = "www.ivex.com.tr"                      # same address as under the logo
VOICE_DIR = repo("ivex-icerik", "kaynak", "seslendirme", "harrison-kinetik")
VOICE_LEAD = 0.03                             # each word starts a hair before its cut, so the consonant lands on it
# voice clip -> the shots its words belong to (in order); "son" is the end card's "takip et"
VOICE = [("00", [0, 1, 2, 3]), ("01", [4, 5]), ("02", list(range(6, 15))), ("03", [15, 16, 17, 18]), ("04", ["son"])]

D, Lm = "koyu", "lime"
BPM = 140
E = 60 / BPM / 2                              # one eighth note; every cut sits on this grid
# (eighths, background, word, size, entry)   size is a maximum: long words are fitted to the width
SHOTS = [
    (3, D, "biz", 150, "bulanik"),
    (3, Lm, "sadece", 230, "bulanik"),
    (2, D, "post", 150, "bulanik"),
    (4, Lm, "atmıyoruz", 230, "bulanik"),       # bar 2
    (4, D, "BİZ", 300, "bulanik"),              # after a breath, the big hit
    (4, Lm, "üretiyoruz", 168, "burgu"),        # bar 3: the beat drops
    (2, D, "strateji", 168, "bulanik"),
    (2, Lm, "çekim", 168, "bulanik"),
    (2, Lm, "kurgu", 168, "bulanik"),
    (2, D, "enerji", 168, "bulanik"),
    (2, Lm, "tasarım", 168, "bulanik"),
    (2, Lm, "reklam", 168, "bulanik"),
    (2, D, "fikir", 168, "bulanik"),
    (2, D, "duygu", 168, "bulanik"),
    (4, Lm, "büyüme", 168, "bulanik"),
    (2, Lm, "tekrar.", 168, "yaz"),             # bar 6
    (2, D, "tekrar", 168, "yaz"),
    (2, Lm, "tekrar.", 168, "yaz"),
    (2, D, "tekrar.", 168, "yaz"),
]
STEPS = [sum(s[0] for s in SHOTS[:k]) for k in range(len(SHOTS) + 1)]
STARTS = [k * E for k in STEPS]
WORDS_END = float(STARTS[-1])                 # 48 eighths
LOGO_DUR, LOGO_SPEED, LOGO_FROM = 20 * E, 1.4, 0.5   # arrow lands exactly on the next bar (8 eighths in)
END_DUR = 16 * E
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


# ── music ────────────────────────────────────────────────────────────────────────────────────────────
A1, C2, E1, F1, G1 = 55.0, 65.41, 41.2, 43.65, 49.0
CHORDS = {"Am": (220.0, 261.63, 329.63), "F": (174.61, 220.0, 261.63), "C": (196.0, 261.63, 329.63),
          "G": (196.0, 246.94, 293.66), "E": (207.65, 246.94, 329.63)}


def T(k):
    return k * E


def braam(freqs, sec=1.8):
    """Wide low brass-like hit: detuned saws whose filter closes as they fade."""
    t = ses.t_axis(sec)
    x = sum(ses.osc(f * d, sec, "saw") for f in freqs for d in (0.994, 1.0, 1.006))
    x = ses.sweep(x, 3200, 380) * np.minimum(t / 0.008, 1) * np.exp(-t / 0.75) * 0.06
    return ses.stereo(np.tanh(2.0 * x), 0, 0.012)


def click():
    sec = 0.05
    return ses.fft_filter(ses.noise(sec), lo=1800, hi=9000) * ses.decay(sec, 0.008)[:, None] * 0.6


# ── voice ────────────────────────────────────────────────────────────────────────────────────────────
def decode(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "2", "-ar", str(ses.SR), "-f", "f32le",
                          "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def split_words(sig):
    """Cut a clip read with full stops ("Biz. Sadece. ...") into its words at the pauses."""
    h = ses.SR // 100                                          # 10 ms frames
    mono = sig.mean(1)
    db = np.array([20 * np.log10(np.sqrt(np.mean(mono[i:i + h] ** 2)) + 1e-9) for i in range(0, len(mono) - h, h)])
    act = db > db.max() - 32
    segs, start = [], None
    for i, v in enumerate(act):
        if v and start is None:
            start = i
        if not v and start is not None:
            segs.append([start, i])
            start = None
    if start is not None:
        segs.append([start, len(act)])
    merged = []
    for seg in segs:
        if merged and seg[0] - merged[-1][1] < 4:
            merged[-1][1] = seg[1]
        else:
            merged.append(seg)
    merged = [m for m in merged if m[1] - m[0] >= 6]
    words = []
    for k, (a, b) in enumerate(merged):
        lo = max(a - 2, merged[k - 1][1] if k else 0)
        hi = min(b + 4, merged[k + 1][0] if k + 1 < len(merged) else len(act))
        w = sig[lo * h:hi * h].copy()
        w[: int(0.005 * ses.SR)] *= np.linspace(0, 1, int(0.005 * ses.SR))[:, None]
        w[-int(0.025 * ses.SR):] *= np.linspace(1, 0, int(0.025 * ses.SR))[:, None]
        words.append(w)
    return words


def stretch(sig, factor):
    """Speed a word up without changing its pitch."""
    if factor <= 1.001:
        return sig
    p = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(ses.SR), "-ac", "2", "-i", "-",
                        "-af", f"atempo={factor:.4f}", "-f", "f32le", "-"],
                       input=sig.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).reshape(-1, 2).astype(np.float64)


def voice_track(n):
    """Every word on its own cut; long words are sped up (at most 1.45x) to finish before the next one."""
    out = np.zeros((n, 2))
    for clip, shots in VOICE:
        words = split_words(decode(os.path.join(VOICE_DIR, clip + ".mp3")))
        assert len(words) == len(shots), (clip, len(words), len(shots))
        for w, k in zip(words, shots):
            w = ses.fft_filter(w, lo=90)
            w = w / np.sqrt(np.mean(w ** 2)) * 0.12                    # same loudness for every word
            if k == "son":
                at, room = WORDS_END + LOGO_DUR + 0.7, 2.0
            else:
                at, room = max(0.0, STARTS[k] - VOICE_LEAD), SHOTS[k][0] * E
            w = stretch(w, min(1.45, len(w) / ses.SR / (room * 0.97)))
            keep = int((room + 0.05) * ses.SR)
            if len(w) > keep:                                          # a long tail overlaps the next word a little
                w = w[:keep]
                w[-int(0.03 * ses.SR):] *= np.linspace(1, 0, int(0.03 * ses.SR))[:, None]
            i = int(at * ses.SR)
            w = w[: n - i]
            out[i:i + len(w)] += w
    return np.tanh(out * 2.2) / 2.2                                    # light, even compression


def envelope(x, attack=0.01, release=0.18):
    a = np.abs(x).max(1)
    h = ses.SR // 200
    blocks = np.array([a[i:i + h].max() for i in range(0, len(a), h)])
    env = np.zeros_like(blocks)
    ka, kr = np.exp(-1 / (attack * 200)), np.exp(-1 / (release * 200))
    v = 0.0
    for i, b in enumerate(blocks):
        v = ka * v + (1 - ka) * b if b > v else kr * v + (1 - kr) * b
        env[i] = v
    env = np.repeat(env, h)[: len(a)]
    return np.clip(env / (0.3 * env.max()), 0, 1)


def sound():
    SR = ses.SR
    n = int((TOTAL + 3) * SR)
    bus = {k: np.zeros((n, 2)) for k in ("music", "drums", "fx", "send")}
    hits = []                                                  # the music bus ducks under these

    def add(name, at, sig, gain=1.0, send=0.0):
        i = int(round(at * SR))
        if i < 0:
            sig, i = sig[-i:], 0
        sig = sig[: n - i] * gain
        bus[name][i:i + len(sig)] += sig
        if send:
            bus["send"][i:i + len(sig)] += sig * send

    def kick(k, g=0.9):
        add("drums", T(k), ses.kick(), g)
        hits.append(T(k))

    def boom(k, g=0.9, f0=64, f1=32, tau=0.6):
        add("drums", T(k), ses.sub_hit(f0, f1, tau), g)
        hits.append(T(k))

    # bar 1-2: dark drone, an 808 hit on every word, ticking hats, then a roll and riser into "BİZ"
    add("music", 0, ses.pad((55.0, 82.41, 110.0), T(11.7), hi=480), 2.4, 0.3)
    for k in (0, 3, 6, 8):
        kick(k, 1.0)
        boom(k, 0.75)
    add("drums", T(8), ses.clap(), 0.6, 0.3)
    for k in range(12):
        add("drums", T(k), ses.hat(), 0.22 if k % 2 else 0.13)
    add("fx", T(8.5), ses.snare_roll(T(3.1)), 0.55, 0.25)
    add("fx", T(12) - 0.95, ses.riser(0.95), 0.9, 0.25)
    # "BİZ": out of silence, the biggest hit
    add("fx", T(12), ses.impact(1.0), 1.15, 0.45)
    kick(12, 1.0)
    boom(12, 1.0, 74, 29, 1.1)
    add("drums", T(12), ses.clap(), 0.75, 0.4)
    add("music", T(12), braam((55.0, 110.0, 130.81, 164.81)), 1.0, 0.35)
    add("fx", T(16) - 0.45, ses.whoosh(0.45, True), 0.8)

    # bar 3-5: the drop. Four on the floor, claps on 2 and 4, pumping off-beat bass, chords, 16th hats
    prog = {16: ("Am", A1), 24: ("F", F1), 32: ("C", C2), 36: ("G", G1), 40: ("Am", A1), 44: ("E", E1)}
    for k in range(16, 48):
        root = prog[max(b for b in prog if b <= k)][1]
        pos = k % 8
        if k < 40:
            if pos % 2 == 0:
                kick(k, 1.1)
            if pos in (2, 6):
                add("drums", T(k), ses.clap(), 0.72, 0.25)
            add("drums", T(k), ses.hat(open_=pos % 2 == 1), 0.2 if pos % 2 else 0.14)
            add("drums", T(k + 0.5), ses.hat(), 0.09)
            if pos % 2 == 1:
                add("music", T(k), ses.bass(root * 2, E * 0.85), 0.95)
        if k in prog:
            name, _ = prog[k]
            length = T(8 if k in (16, 24) else 4)
            add("music", T(k), ses.pad(CHORDS[name], length + 0.2, 1500), 3.0, 0.35)
            add("music", T(k), ses.bass(prog[k][1], length), 0.55)
    add("fx", T(36), ses.impact(0.6), 0.75, 0.35)              # "büyüme"
    add("music", T(36), ses.stab([f / 2 for f in CHORDS["G"]] + list(CHORDS["G"]), 0.6), 1.6, 0.3)

    # bar 6: "tekrar" x4 - every one a hard hit with a glitch, then a roll and a riser into the logo
    for j, k in enumerate((40, 42, 44, 46)):
        kick(k, 1.0)
        boom(k, 0.7)
        add("drums", T(k), ses.clap(), 0.7, 0.3)
        add("fx", T(k), ses.digital(), 0.45)
        add("fx", T(k), click(), 0.8)
        add("music", T(k), ses.stab(CHORDS["Am" if j < 2 else "E"], 0.35), 1.8, 0.25)
        for h in range(4):
            add("drums", T(k + h * 0.5), ses.hat(), 0.08 + 0.03 * h)
    add("fx", T(44.5), ses.snare_roll(T(3.2)), 0.55, 0.25)
    add("fx", T(48) - 1.0, ses.riser(1.0), 1.0, 0.3)

    # logo: breath, deep hit, drone and pen strokes; the arrow lands on the next bar with a braam
    lo = WORDS_END
    boom(48, 1.0, 62, 27, 1.5)
    add("fx", T(48), ses.impact(0.75), 0.85, 0.4)
    add("music", T(48), ses.pad((55.0, 82.41, 110.0, 164.81), T(20) + 0.3, 650), 2.2, 0.4)
    for s0, dur, *_ in L.STROKES:
        at = lo + max(0.0, (s0 - LOGO_FROM) / LOGO_SPEED)
        d = dur / LOGO_SPEED
        add("fx", at, ses.fft_filter(ses.noise(d), lo=2500, hi=9000) * ses.decay(d, d * 0.7, 0.01)[:, None], 0.3)
    add("fx", T(56) - 0.4, ses.whoosh(0.4, True), 1.0)
    add("fx", T(56), ses.impact(1.0), 1.1, 0.45)
    kick(56, 1.0)
    boom(56, 1.0, 70, 30, 1.2)
    add("music", T(56), braam((55.0, 110.0, 164.81, 220.0, 261.63)), 1.1, 0.4)
    add("fx", T(56), ses.shimmer(1.8), 1.7, 0.5)
    add("fx", lo + (L.TAG_AT - LOGO_FROM) / LOGO_SPEED, ses.shimmer(1.2), 1.0, 0.4)
    for k in range(58, 68):                                    # half-time pulse keeps it moving
        if k % 4 == 0:
            kick(k, 0.55)
        if k % 8 == 4:
            add("drums", T(k), ses.clap(), 0.35, 0.35)
        add("drums", T(k), ses.hat(), 0.1)
    add("fx", T(68) - 0.5, ses.riser(0.5), 0.5, 0.2)

    # end card: last hit, then the chord rings out
    kick(68, 1.0)
    boom(68, 0.9, 66, 30, 1.3)
    add("drums", T(68), ses.clap(), 0.6, 0.4)
    add("music", T(68), braam(tuple(CHORDS["Am"]) + (110.0,), 2.2), 0.9, 0.45)
    add("music", T(68), ses.pad((110.0, 164.81, 220.0, 246.94, 329.63), T(16) + 0.5, 1300), 1.8, 0.5)
    add("fx", T(68) + 0.15, ses.shimmer(1.6), 1.3, 0.5)
    for k in range(70, 80, 2):
        add("drums", T(k), ses.hat(), 0.07)

    # sidechain pump, a breath of silence before "BİZ" and before the logo, fade at the very end
    t = np.arange(n) / SR
    duck = np.ones(n)
    for ht in hits:
        i = int(ht * SR)
        seg = t[i:i + int(0.4 * SR)] - ht
        duck[i:i + len(seg)] = np.minimum(duck[i:i + len(seg)], 1 - 0.55 * np.exp(-seg / 0.11))
    voice = voice_track(n)
    venv = envelope(voice)
    # under the voice: chords and bass dip about 8 dB, drums and effects about 3 dB, so every word reads clearly
    out = (bus["music"] * (duck * (1 - 0.6 * venv))[:, None] + (bus["drums"] + bus["fx"]) * (1 - 0.3 * venv)[:, None]
           + ses.reverb(bus["send"], 1.8) * 0.5)
    for k in (12, 48):
        g = (t >= T(k) - 0.11) & (t < T(k))
        out[g] *= 0.04
    fade = np.clip((TOTAL - t) / (4 * E), 0, 1)
    out *= fade[:, None]
    out = out[: int(TOTAL * SR)]
    bed = np.tanh(out * 0.95 / np.percentile(np.abs(out), 99.9))     # gentle saturation on the peaks only
    voice = voice[: len(bed)]
    voice = voice + ses.reverb(voice, 0.9) * 0.12
    speech = venv[: len(bed)] > 0.5
    gain = 2.0 * np.sqrt(np.mean(bed[speech] ** 2)) / np.sqrt(np.mean(voice[speech] ** 2))   # voice ~6 dB over the bed
    mix = bed + voice * gain
    return mix / max(1.0, np.abs(mix).max() / 0.98)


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
