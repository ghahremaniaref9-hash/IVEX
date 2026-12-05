"""IVEX Medya - "Bu tarz videolar neden herkesi durdurur?" Reels'i (viral analiz formatı).

Kullanım:  python3 kanca.py
Tarz: kareli açık zemin, ortada köşeleri yuvarlak kart içinde yakın çekim klip, kartın üstünde anlatıcının
söylediği kelime tek tek belirir (anahtar kelimeler lime şerit üstünde), kartta bölüm etiketi, kesik çizgili işaret,
sonda "Yorumlara KANCA yaz" butonu. Ses: Harrison seslendirmesi + klipteki çıtırtı; müzik yok.
Klipler: kaynak/higgsfield/tavuk-*.mp4 (Higgsfield, Kling 3.0 Pro). Kelime zamanları:
kaynak/seslendirme/harrison-kanca/kelimeler.json (Whisper ile çıkarıldı).
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ses  # noqa: E402
from marka import GREEN_DARK, LIME, font, logo, repo  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
BG, GRID, INK = (233, 232, 228), (214, 213, 208), (16, 26, 18)
CW, CH = 600, 900                        # card (2:3)
CX, CTOP = W // 2, 520
WORD_Y = 420
VO_AT = [0.25, 4.85, 8.9, 14.4, 18.55]
SEG = [0.0, 4.75, 8.8, 14.3, 18.45]
TOTAL = 25.3
LABELS = ["İLK 3 SANİYE", "1 · SES", "2 · YAKIN PLAN", "3 · YAVAŞ ÇEKİM", "IVEX MEDYA"]
KEYS = {"durdurur", "ses", "yakın", "plan", "yavaş", "çekim", "kanca"}
CTA = "YORUMLARA “KANCA” YAZ"
CLIPS = {k: repo("ivex-icerik", "kaynak", "higgsfield", f"tavuk-{k}.mp4") for k in ("doku", "kirilma", "sepet")}
VOICE = repo("ivex-icerik", "kaynak", "seslendirme", "harrison-kanca")
OUT = repo("ivex-icerik", "ivex-kanca-reels.mp4")


def tr_lower(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def frames(path):
    """All frames of a 9:16 clip, cropped to 2:3 around the centre, at card size."""
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-vf",
                          f"crop=1080:1620:0:150,scale={CW}:{CH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, CH, CW, 3), 24.0


def background():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 54):
        d.line((x, 0, x, H), fill=GRID, width=1)
    for y in range(0, H, 54):
        d.line((0, y, W, y), fill=GRID, width=1)
    return im.convert("RGBA")


def rounded_mask(w, h, r):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=255)
    return m


MASK = rounded_mask(CW, CH, 28)
SHADOW = Image.new("RGBA", (CW + 120, CH + 120), (0, 0, 0, 0))
ImageDraw.Draw(SHADOW).rounded_rectangle((60, 75, 60 + CW, 75 + CH), radius=28, fill=(40, 40, 30, 70))
SHADOW = SHADOW.filter(ImageFilter.GaussianBlur(22))


def word_layer(text):
    clean = tr_lower(text.strip(".,:?!"))
    key = clean in KEYS
    if clean == "kanca":
        clean = "KANCA"
    f = font("Black", 104)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = d0.textlength(clean, font=f)
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (int(tw) + 80, asc + desc + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if key:
        d.rounded_rectangle((10, 18, im.width - 10, im.height - 8), radius=18, fill=LIME + (255,))
    d.text((40, 14), clean, font=f, fill=INK)
    return im


def label_layer(text):
    f = font("ExtraBold", 28)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = d0.textlength(text, font=f)
    im = Image.new("RGBA", (int(tw) + 76, 58), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, 57), radius=29, fill=(8, 18, 10, 200))
    d.ellipse((20, 21, 36, 37), fill=LIME)
    d.text((48, 12), text, font=f, fill=(255, 255, 255))
    return im


def badge_layer():
    lg = logo(34)
    im = Image.new("RGBA", (lg.width + 56, 70), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, 69), radius=35, fill=GREEN_DARK + (255,))
    im.alpha_composite(lg, (28, (70 - lg.height) // 2))
    return im


def cta_layer():
    f = font("ExtraBold", 34)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = d0.textlength(CTA, font=f)
    im = Image.new("RGBA", (int(tw) + 96, 92), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, 91), radius=46, fill=GREEN_DARK + (255,))
    d.text((48, 24), CTA, font=f, fill=LIME)
    return im


def dashed_arc(card, p, cx, cy, r, a0, a1, width=5, dash=14, gap=11):
    """Lime dashed arc drawn up to fraction p, with an arrow head when complete."""
    if p <= 0:
        return
    d = ImageDraw.Draw(card)
    length = math.radians(abs(a1 - a0)) * r
    n = int(length * p)
    s = 0
    while s < n:
        e = min(s + dash, n)
        t0, t1 = a0 + (a1 - a0) * s / length, a0 + (a1 - a0) * e / length
        pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
               for a in np.linspace(t0, t1, 4)]
        d.line(pts, fill=LIME + (255,), width=width)
        s += dash + gap
    if p >= 1:
        a = math.radians(a1)
        tip = (cx + r * math.cos(a), cy + r * math.sin(a))
        tang = a + (math.pi / 2 if a1 > a0 else -math.pi / 2)
        for side in (-0.5, 0.5):
            ang = tang + math.pi + side
            d.line([tip, (tip[0] + 26 * math.cos(ang), tip[1] + 26 * math.sin(ang))], fill=LIME + (255,), width=width)


def main():
    words_json = json.load(open(os.path.join(VOICE, "kelimeler.json"), encoding="utf-8"))
    timeline = []                     # (start, end, layer)
    for k, line in enumerate(words_json):
        ws = line["kelimeler"]
        for i, (a, b, t) in enumerate(ws):
            start = VO_AT[k] + a
            end = VO_AT[k] + (ws[i + 1][0] if i + 1 < len(ws) else line["sure"] + 0.2)
            timeline.append((start, end, word_layer(t)))
    cta_at = VO_AT[4] + next(a for a, b, t in words_json[4]["kelimeler"] if t.startswith("Yorumlara"))
    clips = {k: frames(p) for k, p in CLIPS.items()}

    # crunch: align the loudest moment of the tearing clip just after "ses."
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", CLIPS["kirilma"], "-ac", "2", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    crunch = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    env = np.abs(crunch).max(axis=1)
    peak = float(np.argmax(np.convolve(env, np.ones(2400) / 2400, mode="same")) / SR)
    ses_word = VO_AT[1] + next(b for a, b, t in words_json[1]["kelimeler"] if t.startswith("ses"))
    want = ses_word + 0.25
    offset = min(max(peak - (want - SEG[1]), 0.0), 5.0 - (SEG[2] - SEG[1]))

    # per segment: clip, start offset in the clip, speed, zoom
    plan = [("doku", 0.0, 1.0, 1.0), ("kirilma", offset, 1.0, 1.0), ("doku", 0.3, 0.85, 1.3),
            ("sepet", 0.0, 1.0, 1.0), ("doku", 1.0, 0.8, 1.12)]
    labels = [label_layer(t) for t in LABELS]
    bg, badge, cta = background(), badge_layer(), cta_layer()

    def card_at(t):
        k = max(i for i, s in enumerate(SEG) if s <= t)
        name, off, speed, zoom = plan[k]
        arr, fps = clips[name]
        idx = min(int((off + (t - SEG[k]) * speed) * fps), len(arr) - 1)
        im = Image.fromarray(arr[idx])
        if zoom != 1.0:
            w2, h2 = CW / zoom, CH / zoom
            im = im.resize((CW, CH), Image.BILINEAR, box=((CW - w2) / 2, (CH - h2) * 0.4, (CW + w2) / 2,
                                                          (CH - h2) * 0.4 + h2))
        card = im.convert("RGBA")
        if k == 2:   # "yakın plan": dashed arc around the crust
            dashed_arc(card, ease((t - (SEG[2] + 0.9)) / 0.8), 300, 400, 210, 200, 330)
        lab = labels[k]
        card.alpha_composite(lab, (26, CH - 26 - lab.height))
        card.putalpha(MASK)
        return card, k

    def frame(t):
        f = bg.copy()
        f.alpha_composite(badge, ((W - badge.width) // 2, 262))
        card, k = card_at(t)
        pop = 1.0 + 0.035 * (1 - ease((t - SEG[k]) / 0.18)) if k > 0 else 0.9 + 0.1 * ease(t / 0.35)
        a = 1.0 if t > 0.35 else ease(t / 0.35)
        cw, ch = round(CW * pop), round(CH * pop)
        c2 = card.resize((cw, ch), Image.BILINEAR) if pop != 1.0 else card
        if a < 1:
            c2.putalpha(c2.getchannel("A").point(lambda v: round(v * a)))
        f.alpha_composite(SHADOW, (CX - (CW + 120) // 2, CTOP - 60))
        f.alpha_composite(c2, (CX - cw // 2, CTOP + (CH - ch) // 2))
        for s, e, lay in timeline:
            if s <= t < e:
                sc = 0.9 + 0.1 * ease((t - s) / 0.09)
                lw, lh = round(lay.width * sc), round(lay.height * sc)
                l2 = lay.resize((lw, lh), Image.BILINEAR)
                f.alpha_composite(l2, (W // 2 - lw // 2, WORD_Y - lh // 2))
                break
        if t >= cta_at:
            p = ease((t - cta_at) / 0.25)
            sc = 0.8 + 0.2 * p + 0.05 * math.sin(min(1, (t - cta_at) / 0.45) * math.pi)
            lw, lh = round(cta.width * sc), round(cta.height * sc)
            c3 = cta.resize((lw, lh), Image.BILINEAR)
            c3.putalpha(c3.getchannel("A").point(lambda v: round(v * p)))
            f.alpha_composite(c3, (W // 2 - lw // 2, CTOP + CH + 40 + (92 - lh) // 2))
        return f.convert("RGB")

    # ---------------- audio: narration + the crunch (no music)
    n = int(TOTAL * SR)
    mixbuf = np.zeros((n, 2))
    for k in range(5):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(VOICE, f"0{k}.mp3"), "-ac", "2",
                              "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        v = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
        v *= 0.12 / (np.sqrt(np.mean(v[np.abs(v).max(axis=1) > 0.01] ** 2)) + 1e-9)
        i = int(VO_AT[k] * SR)
        mixbuf[i:i + len(v)] += v[: n - i]
    c0, c1 = int(offset * SR), int((offset + SEG[2] - SEG[1]) * SR)
    seg = crunch[c0:c1] * 0.9
    fade = np.minimum(1, np.minimum(np.arange(len(seg)), np.arange(len(seg))[::-1]) / (0.08 * SR))
    i = int(SEG[1] * SR)
    mixbuf[i:i + len(seg)] += seg * fade[:, None]
    tmp = OUT.replace(".mp4", "")
    sf.write(tmp + ".wav", (mixbuf / max(1e-6, np.abs(mixbuf).max()) * 0.9).astype(np.float32), SR)
    ses.master(tmp + ".wav", tmp + "-yuksek.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp + "-yuksek.wav", "-af",
                    "alimiter=limit=0.8:level=false,afade=t=in:d=0.03", "-c:a", "aac", "-b:a", "192k", tmp + ".m4a"],
                   check=True)

    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                            f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", tmp + ".m4a", "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for i in range(round(TOTAL * FPS)):
        enc.stdin.write(frame(i / FPS).tobytes())
    enc.stdin.close()
    enc.wait()
    for s in (".wav", "-yuksek.wav", ".m4a"):
        os.remove(tmp + s)
    frame(VO_AT[0] + 1.5).save(repo("ivex-icerik", "ivex-kanca-kapak.jpg"), quality=93)
    print("kaydedildi:", os.path.relpath(OUT, repo()), f"({TOTAL} sn), çıtırtı ofseti {offset:.2f} sn")


if __name__ == "__main__":
    main()
