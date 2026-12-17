"""Mutfella · "Bu menü X TL!" Reels'i (1080x1920, 30 fps).

Kullanım:  python3 bu_menu.py [ayar.json]
Varsayılan ayar: mutfella-icerik/bu-menu/ayarlar.json
Akış (referans: fiyat odaklı menü Reels'i): kırmızı zemin, Mutfella logosu; fiyat başlığı "pat" diye gelir, kartta
tepsi fotoğrafları ("fotolar", her biri "bas" saniyesinde) yavaşça yakınlaşarak sırayla geçer, menü listesi
daktilo gibi yazılır, altta "Min. 50 kişi · WhatsApp".
Ses: hafif efektler (geçiş, pat, daktilo tıkları); müzik yok, Instagram'dan popüler ses eklenebilir.
Çıktı: <ad>-reels.mp4 ve <ad>-kapak.jpg (ayar dosyasının klasörüne).
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(ROOT, "ivex-icerik", "uretim"))
import ses  # noqa: E402
from feed import font  # noqa: E402

W, H, FPS = 1080, 1920, 30
LOGO = os.path.join(ROOT, "mutfella-icerik", "marka", "mutfella-logo.png")
OSWALD = os.path.join(ROOT, "ivex-icerik", "uretim", "fonts", "Oswald_700Bold.ttf")
MONO = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"
CARD = (90, 500, 990, 1200)                      # photo card
LIST_Y, LIST_STEP = 1290, 64
BOTTOM_Y = 1565
T_CARD, T_TITLE, T_LIST, T_BOTTOM = 0.05, 0.45, 1.25, 3.7
CHAR = 0.035                                     # typewriter speed per character
LINE_GAP = 0.18
FADE = 0.22                                      # photo cross-fade


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def back(x):
    x = min(max(x, 0.0), 1.0)
    c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - W / 2) / W, (yy - H * 0.45) / H)
    k = np.clip(r / 0.85, 0, 1) ** 1.6
    centre, edge = np.array((214, 30, 52), np.float32), np.array((92, 4, 16), np.float32)
    a = centre * (1 - k[..., None]) + edge * k[..., None]
    a += np.random.default_rng(5).normal(0, 1.8, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def photo_card(path, centre, dur):
    """Returns f(t) -> RGBA card of one photo, slowly zooming in over dur seconds."""
    x0, y0, x1, y1 = CARD
    w, h = x1 - x0, y1 - y0
    src = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, path))).convert("RGB")
    s = max(w / src.width, h / src.height) * 1.12   # room for the zoom
    big = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
    fx, fy = centre
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=38, fill=255)

    def card(t):
        z = 1.0 + 0.10 * min(max(t / dur, 0.0), 1.0)   # 1.12 headroom covers a 1.10 zoom
        cw, ch = w * 1.12 / z, h * 1.12 / z
        cx = min(max(big.width * fx, cw / 2), big.width - cw / 2)
        cy = min(max(big.height * fy, ch / 2), big.height - ch / 2)
        crop = big.crop((round(cx - cw / 2), round(cy - ch / 2), round(cx + cw / 2), round(cy + ch / 2)))
        im = crop.resize((w, h), Image.BICUBIC).convert("RGBA")
        im.putalpha(mask)
        return im
    return card


def photo_frames(cfg):
    """Card photos in order. cfg["fotolar"]: [{"dosya", "merkez", "bas", "etiket"?}], or one cfg["foto"].
    Returns (card(t) -> RGBA, label(t) -> str, cut times)."""
    items = cfg.get("fotolar") or [{"dosya": cfg["foto"], "merkez": cfg.get("merkez", [0.5, 0.5]), "bas": 0}]
    segs = []
    for k, it in enumerate(items):
        start = it["bas"]
        end = items[k + 1]["bas"] if k + 1 < len(items) else cfg["sure"]
        segs.append((start, photo_card(it["dosya"], it.get("merkez", [0.5, 0.5]), end - start + FADE),
                     it.get("etiket", cfg["etiket"])))

    def index(t):
        return max(k for k, (st, _, _) in enumerate(segs) if st <= t or k == 0)

    def card(t):
        k = index(t)
        st, fn, _ = segs[k]
        im = fn(t - st)
        if k > 0 and t - st < FADE:                  # quick cross-fade from the previous photo
            pst, pfn, _ = segs[k - 1]
            im = Image.blend(pfn(t - pst), im, ease((t - st) / FADE))
        return im

    def label(t):
        return segs[index(t)][2]
    return card, label, [st for st, _, _ in segs[1:]]


def text_layer(text, fnt, fill):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), text, font=fnt)
    im = Image.new("RGBA", (r - l + 40, b - t + 40), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20 - l, 20 - t), text, font=fnt, fill=fill)
    return im


def put(c, layer, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0:
        return
    if scale != 1.0:
        layer = layer.resize((max(1, round(layer.width * scale)), max(1, round(layer.height * scale))),
                             Image.BICUBIC)
    if alpha < 1:
        layer = layer.copy()
        layer.putalpha(layer.getchannel("A").point(lambda v: round(v * alpha)))
    c.alpha_composite(layer, (round(cx - layer.width / 2), round(cy - layer.height / 2)))


def list_times(cfg):
    out, t = [], T_LIST
    for line in cfg["liste"]:
        out.append(t)
        t += len(line) * CHAR + LINE_GAP
    return out


def render(cfg):
    bg = background()
    card, label, cuts = photo_frames(cfg)
    logo = Image.open(LOGO).convert("RGBA").resize((170, 170), Image.LANCZOS)
    title = text_layer(cfg["baslik"], ImageFont.truetype(OSWALD, 112), (255, 255, 255, 255))
    mono = ImageFont.truetype(MONO, 44)
    tag_f = font("Bold", 26)
    bot_f = font("Bold", 30)
    starts = list_times(cfg)
    x0, y0, x1, y1 = CARD
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((x0, y0 + 18, x1, y1 + 18), radius=38, fill=(40, 0, 8, 150))
    shadow = shadow.filter(ImageFilter.GaussianBlur(26))

    def frame(t):
        f = bg.copy()
        put(f, logo, W / 2, 195, alpha=ease(t / 0.4))
        # photo card
        p = ease((t - T_CARD) / 0.5)
        if p > 0:
            sh = shadow.copy()
            sh.putalpha(sh.getchannel("A").point(lambda v: round(v * p)))
            f.alpha_composite(sh)
            bump = sum(0.025 * math.exp(-((t - c - 0.08) / 0.1) ** 2) for c in cuts)   # small punch on each cut
            put(f, card(t), (x0 + x1) / 2, (y0 + y1) / 2, (0.94 + 0.06 * p) * (1 + bump), p)
            d = ImageDraw.Draw(f)
            tag = label(t)
            tw = d.textlength(tag, font=tag_f)
            ta = ease((t - T_CARD - 0.35) / 0.3)
            if ta > 0:
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ld = ImageDraw.Draw(lay)
                ld.rounded_rectangle((x0 + 28, y0 + 28, x0 + 28 + tw + 48, y0 + 28 + 54), radius=27,
                                     fill=(18, 18, 20, round(235 * ta)))
                ld.text((x0 + 52, y0 + 55), tag, font=tag_f, fill=(255, 255, 255, round(255 * ta)),
                        anchor="lm")
                f.alpha_composite(lay)
        # price title: pops in, then a small pulse
        tp = (t - T_TITLE) / 0.32
        if tp > 0:
            sc = 1.28 - 0.28 * back(tp)
            pulse = 1 + 0.05 * math.exp(-((t - 3.3) / 0.12) ** 2)
            put(f, title, W / 2, 400, sc * pulse, ease(tp * 1.6))
        # menu list, typed line by line
        d = ImageDraw.Draw(f)
        for k, (line, st) in enumerate(zip(cfg["liste"], starts)):
            n = int(max(0.0, t - st) / CHAR)
            if n <= 0:
                continue
            shown = line[:n]
            full = d.textlength(line, font=mono)
            x = W / 2 - full / 2
            y = LIST_Y + k * LIST_STEP
            d.text((x, y), shown, font=mono, fill=(255, 255, 255), anchor="lm")
            typing = n < len(line)
            last = k == len(starts) - 1 or t < starts[k + 1]
            if (typing or (last and t < T_BOTTOM)) and int(t * 3) % 2 == 0:
                cx = x + d.textlength(shown, font=mono) + 4
                d.rectangle((cx, y - 22, cx + 22, y + 22), fill=(255, 255, 255))
        # bottom line
        ba = ease((t - T_BOTTOM) / 0.4)
        if ba > 0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            bw = ld.textlength(cfg["alt"], font=bot_f) + 64
            yb = BOTTOM_Y + 16 * (1 - ba)
            ld.rounded_rectangle((W / 2 - bw / 2, yb - 36, W / 2 + bw / 2, yb + 36), radius=36,
                                 fill=(255, 255, 255, round(240 * ba)))
            ld.text((W / 2, yb + 1), cfg["alt"], font=bot_f, fill=(170, 12, 38, round(255 * ba)), anchor="mm")
            f.alpha_composite(lay)
        return f.convert("RGB")
    return frame, starts, cuts


def sound(cfg, starts, cuts=()):
    total = cfg["sure"]
    mix = np.zeros((int((total + 1) * ses.SR), 2))

    def add(at, sig, gain):
        i = max(0, int(at * ses.SR))
        sig = sig[: len(mix) - i] * gain
        mix[i:i + len(sig)] += sig
    add(T_CARD, ses.whoosh(0.35, False), 0.35)
    for c in cuts:
        add(c - 0.12, ses.whoosh(0.3, True), 0.25)
    add(T_TITLE + 0.05, ses.kick(), 0.35)
    add(T_TITLE + 0.05, ses.blip(990, 0.25), 0.3)
    rng = np.random.default_rng(3)
    for line, st in zip(cfg["liste"], starts):
        for j, ch in enumerate(line):
            if ch == " ":
                continue
            sec = 0.03
            click = ses.fft_filter(ses.noise(sec), lo=2500, hi=8000) * ses.decay(sec, 0.005)[:, None]
            add(st + j * CHAR, click, 0.10 + 0.04 * rng.random())
    add(3.3, ses.blip(1320, 0.3), 0.18)
    add(T_BOTTOM, ses.blip(1760, 0.3) + ses.blip(2637, 0.3) * 0.5, 0.22)
    mix = ses.reverb(mix, 0.8) * 0.12 + mix
    mix = mix[: int(total * ses.SR)]
    return mix / max(1e-6, np.abs(mix).max()) * 0.5                     # about -6 dBFS peak: room for a song


def main():
    conf = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "mutfella-icerik", "bu-menu", "ayarlar.json")
    cfg = json.load(open(conf, encoding="utf-8"))
    out_dir = os.path.dirname(os.path.abspath(conf))
    out = os.path.join(out_dir, f"{cfg['ad']}-reels.mp4")
    frame, starts, cuts = render(cfg)
    tmp = out.replace(".mp4", "")
    sf.write(tmp + ".wav", sound(cfg, starts, cuts).astype(np.float32), ses.SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp + ".wav", "-c:a", "aac", "-b:a", "192k",
                    tmp + ".m4a"], check=True)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                            f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", tmp + ".m4a", "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(round(cfg["sure"] * FPS)):
        enc.stdin.write(frame(i / FPS).tobytes())
    enc.stdin.close()
    enc.wait()
    for ext in (".wav", ".m4a"):
        os.remove(tmp + ext)
    frame(cfg["sure"] - 0.1).save(os.path.join(out_dir, f"{cfg['ad']}-kapak.jpg"), quality=94)
    print("kaydedildi:", os.path.relpath(out, ROOT), f"{cfg['sure']} sn")


if __name__ == "__main__":
    main()
