"""IVEX - Cumartesi hikâye planı (5 hikâye, 1080x1920).

Kullanım:
  python3 hikaye_plani.py                                   # hepsi
  python3 hikaye_plani.py 1 --once once.png --sonra sonra.png   # 1. hikâye, gerçek ekran görüntüleriyle
  python3 hikaye_plani.py 2 3                               # yalnızca seçilen hikâyeler
Metinler ayarlar/hikaye-plani-cumartesi.json'da.
  1: önce/sonra istatistik. Gerçek ekran görüntüleri gelene kadar "ÖRNEK" yazılı yerleşim üretir.
  2: 9,4 sn sesli video (Harrison, müzik yok).
  3: yazılı hikâye.  4: hizmet paketleri, DM'den "PAKET".
     3 ve 4, yeşil zeminli JPG'nin yanında şeffaf zeminli PNG ve tanıtım videosunun mavi ışıklı karesi
     üstünde JPG (-mavi.jpg) olarak da kaydedilir.
  5: selfie çekimi için yerleşim rehberi ve okuma kartı (video ekipte çekilir).
Instagram'ın üst 250 ve alt 340 piksellik alanına yazı konmaz.
"""
import argparse
import json
import math
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ses  # noqa: E402
from hikayeler import COLORS, clip_frame, head, text_lines  # noqa: E402
from marka import INK, LIME, SOFT, WHITE, background, font, logo, pill, repo  # noqa: E402

W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOTTOM = 250, H - 340
CONF = repo("ivex-icerik", "ayarlar", "hikaye-plani-cumartesi.json")
CARD = (255, 255, 255, 20)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def wrap(text, fnt, width):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + ([cur] if cur else [])


def panel(c, box, radius=36, fill=CARD, outline=None, width=3):
    layer = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
    c.alpha_composite(layer)


def arrow(d, x0, y, x1, colour, w=6, head_len=18):
    d.line((x0, y, x1 - 4, y), fill=colour, width=w)
    d.polygon([(x1, y), (x1 - head_len, y - head_len * 0.7), (x1 - head_len, y + head_len * 0.7)], fill=colour)


def save(img, name, out):
    path = os.path.join(out, name)
    img.convert("RGB").save(path, quality=93)
    print("kaydedildi:", os.path.relpath(path, repo()))


# ── 1. hikâye: önce / sonra istatistik ───────────────────────────────────────────────────────────────
def fit_top(img, w, h):
    """Screenshot scaled to the card width, cropped from the top (the key numbers are usually up there)."""
    img = ImageOps.exif_transpose(img).convert("RGB")
    s = w / img.width
    img = img.resize((w, max(1, round(img.height * s))), Image.LANCZOS)
    if img.height >= h:
        return img.crop((0, 0, w, h))
    bg = Image.new("RGB", (w, h), (12, 22, 15))
    bg.paste(img, (0, (h - img.height) // 2))
    return bg


def dashed_box(d, box, colour, dash=18, gap=12, w=3):
    x0, y0, x1, y1 = box
    for x in range(int(x0) + 30, int(x1) - 30, dash + gap):
        d.line((x, y0, min(x + dash, x1 - 30), y0), fill=colour, width=w)
        d.line((x, y1, min(x + dash, x1 - 30), y1), fill=colour, width=w)
    for y in range(int(y0) + 30, int(y1) - 30, dash + gap):
        d.line((x0, y, x0, min(y + dash, y1 - 30)), fill=colour, width=w)
        d.line((x1, y, x1, min(y + dash, y1 - 30)), fill=colour, width=w)


def story1(cfg, out, once=None, sonra=None):
    s = cfg["hikaye1"]
    once, sonra = once or s.get("once"), sonra or s.get("sonra")
    sample = not (once and sonra and all(v["once"] and v["sonra"] for v in s["vurgular"]))
    c = background((W, H)).convert("RGBA")
    head(c, s["etiket"])
    cw, ch, top = 430, 770, 500
    xs = (W / 2 - 26 - cw, W / 2 + 26)
    for x, path, label, colour in ((xs[0], once, "ÖNCE", SOFT), (xs[1], sonra, "SONRA", LIME)):
        box = (x, top, x + cw, top + ch)
        if path:
            shot = fit_top(Image.open(path if os.path.isabs(path) else repo(path)), cw, ch)
            m = Image.new("L", (cw, ch), 0)
            ImageDraw.Draw(m).rounded_rectangle((0, 0, cw, ch), radius=34, fill=255)
            sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
            sh.paste((0, 0, 0, 150), (int(x), top + 16), m)
            c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
            c.paste(shot, (int(x), top), m)
            panel(c, box, 34, None, colour + (255,), 5)
        else:
            panel(c, box, 34)
            d = ImageDraw.Draw(c)
            dashed_box(d, box, colour)
            f = font("SemiBold", 30)
            for i, t in enumerate(("ÖNCEKİ" if label == "ÖNCE" else "SONRAKİ", "istatistik", "ekran görüntüsü")):
                d.text((x + cw / 2, top + ch / 2 - 50 + i * 44), t, font=f, fill=SOFT, anchor="mm")
        pill(ImageDraw.Draw(c), x + cw / 2, top - 32, label, font("ExtraBold", 28), colour, INK, pad_x=30, h=64,
             tracking=3, anchor="m")
    d = ImageDraw.Draw(c)
    cy = top + ch / 2
    d.ellipse((W / 2 - 38, cy - 38, W / 2 + 38, cy + 38), fill=LIME)
    arrow(d, W / 2 - 18, cy, W / 2 + 20, INK, 6, 16)
    y = top + ch + 44
    for v in s["vurgular"]:
        parts = [(v["ad"] + ":", font("SemiBold", 38), SOFT), (v["once"] or "____", font("Bold", 40), WHITE),
                 (None, None, None), (v["sonra"] or "____", font("Black", 44), LIME)]
        widths = [d.textlength(t, font=f) if t else 56 for t, f, _ in parts]
        x = (W - sum(widths) - 18 * 3) / 2
        for (t, f, col), wdt in zip(parts, widths):
            if t:
                d.text((x, y), t, font=f, fill=col, anchor="lm")
            else:
                arrow(d, x + 4, y + 2, x + wdt - 4, LIME, 5, 14)
            x += wdt + 18
        y += 62
    text_lines(c, [(s["soru"][0], WHITE), (s["soru"][1], LIME)], y + 8, 44, "Black")
    if sample:
        mark = Image.new("RGBA", (1500, 120), (0, 0, 0, 0))
        ImageDraw.Draw(mark).text((750, 60), "ÖRNEK YERLEŞİM · PAYLAŞMAYIN", font=font("Black", 64),
                                  fill=(255, 80, 80, 150), anchor="mm")
        mark = mark.rotate(58, expand=True, resample=Image.BICUBIC)
        c.alpha_composite(mark, ((W - mark.width) // 2, (H - mark.height) // 2))
    save(c, "1-istatistik-ORNEK.jpg" if sample else "1-istatistik.jpg", out)


# ── 2. hikâye: 9,4 sn sesli video ────────────────────────────────────────────────────────────────────
def story2(cfg, out):
    s = cfg["hikaye2"]
    tm = s["zamanlar"]
    bg = background((W, H)).convert("RGBA")
    lg = logo(46)
    bg.alpha_composite(lg, ((W - lg.width) // 2, 286))
    title = [Image.new("RGBA", (W, 120), (0, 0, 0, 0)) for _ in range(2)]
    for im, t, col in zip(title, s["baslik"], (WHITE, LIME)):
        ImageDraw.Draw(im).text((W / 2, 60), t, font=font("Black", 92), fill=col, anchor="mm")
    rows = []
    for i, t in enumerate(s["adimlar"]):
        im = Image.new("RGBA", (920, 170), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse((34, 39, 126, 131), fill=LIME)
        d.text((80, 86), str(i + 1), font=font("Black", 54), fill=INK, anchor="mm")
        d.text((160, 86), t, font=font("ExtraBold", 50), fill=WHITE, anchor="lm")
        rows.append(im)

    def slide(f, layer, x, y, p, rise=36):
        if p <= 0:
            return
        layer = layer.copy()
        layer.putalpha(layer.getchannel("A").point(lambda v: round(v * min(1.0, p))))
        f.alpha_composite(layer, (round(x), round(y + rise * (1 - p))))

    def frame(t):
        f = bg.copy()
        for k, im in enumerate(title):
            slide(f, im, 0, 440 + k * 112, ease((t - tm["baslik"] - k * 0.5) / 0.35))
        p = ease((t - tm["adimlar_basligi"]) / 0.3)
        if p > 0:
            d = ImageDraw.Draw(f)
            pill(d, W / 2, 720 + 20 * (1 - p), s["adimlar_basligi"].upper(), font("ExtraBold", 32), LIME, INK,
                 pad_x=34, h=72, tracking=3, anchor="m")
        for k, im in enumerate(rows):
            p = ease((t - tm["adimlar"][k]) / 0.3)
            if p <= 0:
                continue
            active = k == len(rows) - 1 or t < tm["adimlar"][k + 1]
            y = 840 + k * 196
            panel(f, (80, y, 1000, y + 170), 40, (255, 255, 255, round((34 if active else 16) * p)),
                  LIME + (round(255 * p),) if active else None, 4)
            slide(f, im, 80, y, p, 24)
        p = ease((t - tm["devam"]) / 0.3)
        if p > 0:
            pulse = 1 + 0.04 * math.sin(max(0.0, t - tm["devam"]) * 7)
            lay = Image.new("RGBA", (W, 140), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            fnt = font("ExtraBold", 32)
            pw = pill(d, W / 2 - 44, 32, s["devam"].upper(), fnt, WHITE, INK, pad_x=34, h=76, tracking=2, anchor="m")
            cx, r = W / 2 - 44 + pw / 2 + 50, 38 * pulse                # lime arrow button next to the pill
            d.ellipse((cx - r, 70 - r, cx + r, 70 + r), fill=LIME)
            arrow(d, cx - 16, 70, cx + 18, INK, 5, 14)
            slide(f, lay, 0, 1450, p, 20)
        if t < 0.2:
            f = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), f, ease(t / 0.2))
        return f.convert("RGB")

    # sound: the voice, a soft hit for the title and a tick for every step; no music
    total = s["sure"]
    mix = np.zeros((int((total + 1) * ses.SR), 2))

    def add(at, sig, gain):
        i = max(0, int(at * ses.SR))
        sig = sig[: len(mix) - i] * gain
        mix[i:i + len(sig)] += sig
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", repo(s["ses"]), "-ac", "2", "-ar", str(ses.SR), "-f",
                          "f32le", "-"], capture_output=True, check=True).stdout
    voice = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    voice = voice / np.abs(voice).max() * 0.9
    add(s["ses_baslangic"], voice, 1.0)
    add(tm["baslik"], ses.sub_hit(60, 34, 0.5), 0.35)
    add(tm["adimlar_basligi"], ses.blip(1320, 0.25), 0.25)
    for at in tm["adimlar"]:
        add(at - 0.12, ses.whoosh(0.14, True), 0.25)
        add(at, ses.tom(196.0), 0.18)
    add(tm["devam"], ses.blip(1760, 0.3), 0.2)
    mix = mix[: int(total * ses.SR)]
    name = os.path.join(out, "2-video")
    sf.write(name + ".wav", (mix / np.abs(mix).max() * 0.9).astype(np.float32), ses.SR)
    ses.master(name + ".wav", name + "-yuksek.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", name + "-yuksek.wav", "-af",
                    "alimiter=limit=0.8:level=false", "-c:a", "aac", "-b:a", "192k", name + ".m4a"], check=True)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                            f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", name + ".m4a", "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-shortest", "-movflags", "+faststart", name + ".mp4"], stdin=subprocess.PIPE)
    for i in range(round(total * FPS)):
        enc.stdin.write(frame(i / FPS).tobytes())
    enc.stdin.close()
    enc.wait()
    for ext in (".wav", "-yuksek.wav", ".m4a"):
        os.remove(name + ext)
    print("kaydedildi:", os.path.relpath(name + ".mp4", repo()), f"{total} sn")


# ── 3. ve 4. hikâye: yeşil zeminli JPG ve şeffaf zeminli PNG ───────────────────────────────────────
GLASS = (6, 26, 14, 185)                       # tinted glass: text stays readable over any photo or video
GLASS_EDGE = (255, 255, 255, 46)


def backdrop(cfg):
    """A frame of IVEX's own footage (blue light) to put behind the glass cards, if the settings name one."""
    b = cfg.get("arka_plan")
    if not b:
        return None
    return clip_frame(b["video"], b["an"]).resize((W, H), Image.LANCZOS).convert("RGBA")


def compose(content, boxes, out, name, behind=None):
    """Save a story on the IVEX green background (.jpg), on a transparent background (-seffaf.png) and, when a
    backdrop is given, the transparent version laid over it (-mavi.jpg).
    boxes: (box, radius, solid fill or None for a card, only on the transparent version)."""
    c = background((W, H)).convert("RGBA")
    for box, r, fill, png_only in boxes:
        if not png_only:
            panel(c, box, r, fill or CARD)
    c.alpha_composite(content)
    save(c, name + ".jpg", out)
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for box, r, fill, _ in boxes:
        panel(t, box, r, fill or GLASS, None if fill else GLASS_EDGE, 2)
    t.alpha_composite(content)
    path = os.path.join(out, name + "-seffaf.png")
    t.save(path, optimize=True)
    print("kaydedildi:", os.path.relpath(path, repo()))
    if behind is not None:
        m = behind.copy()
        m.alpha_composite(t)
        save(m, name + "-mavi.jpg", out)


def story3(cfg, out):
    s = cfg["hikaye3"]
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    head(c, s["etiket"])
    text_lines(c, s["baslik"], 452, 72, "Black")
    boxes = [((80, 256, 1000, 640), 44, None, True)]
    y = 660
    for i, (title, desc) in enumerate(s["maddeler"]):
        boxes.append(((80, y, 1000, y + 244), 40, None, False))
        d = ImageDraw.Draw(c)
        d.text((128, y + 44), f"0{i + 1}", font=font("Black", 64), fill=LIME)
        d.text((270, y + 48), title, font=font("ExtraBold", 44), fill=WHITE)
        for k, line in enumerate(wrap(desc, font("SemiBold", 34), 680)):
            d.text((270, y + 118 + k * 46), line, font=font("SemiBold", 34), fill=SOFT)
        y += 268
    if s.get("alt"):
        pill(ImageDraw.Draw(c), W / 2, y + 20, s["alt"], font("Bold", 30), LIME, INK, pad_x=34, h=68, tracking=0,
             anchor="m")
    compose(c, boxes, out, "3-yazili", backdrop(cfg))


def story4(cfg, out):
    s = cfg["hikaye4"]
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    head(c, s["etiket"])
    text_lines(c, s["baslik"], 446, 64, "Black")
    boxes = [((80, 256, 1000, 606), 44, None, True)]
    y = 620
    for i, (name, items) in enumerate(s["paketler"]):
        boxes.append(((80, y, 1000, y + 176), 36, None, False))
        d = ImageDraw.Draw(c)
        d.text((120, y + 30), f"0{i + 1}", font=font("Black", 44), fill=LIME)
        d.text((212, y + 32), name, font=font("ExtraBold", 40), fill=WHITE)
        for k, line in enumerate(wrap(items, font("SemiBold", 28), 750)[:2]):
            d.text((212, y + 92 + k * 38), line, font=font("SemiBold", 28), fill=SOFT)
        y += 192
    boxes.append(((80, y + 6, 1000, y + 160), 40, LIME + (255,), False))
    d = ImageDraw.Draw(c)
    d.text((W / 2, y + 52), s["cagri"][0], font=font("Bold", 34), fill=INK, anchor="mm")
    d.text((W / 2, y + 112), s["cagri"][1], font=font("Black", 50), fill=INK, anchor="mm")
    compose(c, boxes, out, "4-paketler", backdrop(cfg))


# ── 5. hikâye: selfie yerleşim rehberi ve okuma kartı ───────────────────────────────────────────────
def story5(cfg, out):
    s = cfg["hikaye5"]
    c = Image.new("RGBA", (W, H), (24, 34, 27, 255))
    d = ImageDraw.Draw(c)
    # a simple person silhouette where the front camera frames the face
    sil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sil)
    sd.ellipse((330, 420, 750, 940), fill=(70, 92, 76, 255))
    sd.rounded_rectangle((470, 900, 610, 1060), radius=40, fill=(70, 92, 76, 255))
    sd.ellipse((90, 1010, 990, 2400), fill=(70, 92, 76, 255))
    c.alpha_composite(sil)
    d.line((240, 640, 840, 640), fill=LIME + (255,), width=3)
    lab = font("Bold", 28)
    d.text((W / 2, 610), "göz hizası: üstten 1/3", font=lab, fill=LIME, anchor="mm")
    for y0, y1, t in ((0, SAFE_TOP, "Instagram üst alanı · boş"), (SAFE_BOTTOM, H, "Instagram alt alanı · boş")):
        panel(c, (0, y0, W, y1), 0, (0, 0, 0, 120))
        ImageDraw.Draw(c).text((W / 2, (y0 + y1) / 2), t, font=lab, fill=SOFT, anchor="mm")
    d = ImageDraw.Draw(c)
    # optional title for the first seconds
    pill(d, W / 2, 300, "SOSYAL MEDYADA EN SIK 2 SORUN", font("ExtraBold", 30), LIME, INK, pad_x=30, h=70,
         tracking=2, anchor="m")
    d.text((W / 2, 398), "ilk 3 saniye: başlık (uygulamada yazı olarak)", font=font("SemiBold", 24), fill=SOFT,
           anchor="mm")
    # poll sticker mock-up in the lower third
    px0, py0, px1, py1 = 170, 1180, 910, 1520
    panel(c, (px0, py0, px1, py1), 40, (255, 255, 255, 245))
    d = ImageDraw.Draw(c)
    for k, line in enumerate(wrap(s["soru"], font("ExtraBold", 34), 640)):
        d.text((W / 2, py0 + 52 + k * 44), line, font=font("ExtraBold", 34), fill=INK, anchor="mm")
    for k, opt in enumerate(s["secenekler"]):
        oy = py0 + 150 + k * 86
        d.rounded_rectangle((px0 + 36, oy, px1 - 36, oy + 70), radius=35, outline=(200, 205, 200), width=3,
                            fill=(246, 247, 245))
        d.text((W / 2, oy + 35), opt, font=font("Bold", 32), fill=INK, anchor="mm")
    dashed_box(d, (px0 - 20, py0 - 20, px1 + 20, py1 + 20), LIME, w=4)
    d.text((W / 2, py1 + 46), "ANKET ETİKETİ: alt 1/3, çenenin altı", font=lab, fill=LIME, anchor="mm")
    save(c, "5-selfie-yerlesim-rehberi.jpg", out)

    # reading card for the presenter (big text, one paragraph per beat)
    k = Image.new("RGBA", (W, H), (12, 22, 15, 255))
    lg = logo(40)
    k.alpha_composite(lg, ((W - lg.width) // 2, 90))
    d = ImageDraw.Draw(k)
    d.text((W / 2, 190), "5. HİKÂYE · OKUMA KARTI", font=font("ExtraBold", 34), fill=LIME, anchor="mm")
    y = 270
    f = font("SemiBold", 44)
    for i, para in enumerate(s["metin"]):
        d.text((80, y), f"{i + 1}", font=font("Black", 44), fill=LIME)
        for line in wrap(para, f, 860):
            d.text((140, y), line, font=f, fill=WHITE)
            y += 60
        y += 44
    d.text((W / 2, H - 120), "Yaklaşık 25 sn · ön kamera · göz kamerada", font=font("Bold", 30), fill=SOFT,
           anchor="mm")
    save(k, "5-selfie-okuma-karti.jpg", out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hikayeler", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    ap.add_argument("--once")
    ap.add_argument("--sonra")
    a = ap.parse_args()
    cfg = json.load(open(CONF, encoding="utf-8"))
    out = repo(cfg["klasor"])
    os.makedirs(out, exist_ok=True)
    for n in a.hikayeler or [1, 2, 3, 4, 5]:
        if n == 1:
            story1(cfg, out, a.once, a.sonra)
        else:
            {2: story2, 3: story3, 4: story4, 5: story5}[n](cfg, out)


if __name__ == "__main__":
    main()
