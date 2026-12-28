"""Haftalık hikâye programı: Farsça örneğin Türkçesi, IVEX stüdyo fotoğrafı üstünde (1080x1920 JPG).

Kullanım:  python3 haftalik_hikaye.py [../ayarlar/haftalik-hikaye-programi.json]
Örnekteki yırtık kenarlı renkli bantlar (model_333.torn_tape) aynı renklerle, soldan sağa okunacak şekilde
zikzak dizilir: gün bandı, altında saat bandı. Günler Türkiye haftasına göre (Farsça örnekte hafta cumartesi
başlar; 3-3-3 hikâyesindeki gibi iş haftası sırası korunur). Arka plan koyulaştırılır ve hafif bulanıklaştırılır;
fotoğraftaki marka yazısı (logo_bulanik kutusu) ayrıca bulanıklaştırılır. Üstte IVEX logosu.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marka import font, logo, repo  # noqa: E402
from model_333 import torn_tape  # noqa: E402

W, H = 1080, 1920
X0, X1 = 58, 1022


def backdrop(cfg):
    img = ImageOps.exif_transpose(Image.open(repo(cfg["arka_plan"]))).convert("RGB")
    s = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = min(max(round(img.width * cfg.get("odak_x", 0.5) - W / 2), 0), img.width - W)
    y = (img.height - H) // 2
    img = img.crop((x, y, x + W, y + H))
    if cfg.get("logo_bulanik"):  # third-party brand text in the photo: blur it out before anything else
        x0, y0, x1, y1 = cfg["logo_bulanik"]
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).rounded_rectangle((x0, y0, x1, y1), radius=30, fill=255)
        img.paste(img.filter(ImageFilter.GaussianBlur(14)), (0, 0), mask.filter(ImageFilter.GaussianBlur(12)))
    img = img.filter(ImageFilter.GaussianBlur(2.5))
    img = ImageEnhance.Brightness(img).enhance(0.42)
    return ImageEnhance.Color(img).enhance(0.85)


def tape(c, y, h, text, fill, ink, fnt, align, angle=0.0, seed=1):
    """A torn tape of height h whose top is at y, hugging the left or right margin (or centred)."""
    tw = ImageDraw.Draw(c).textlength(text, font=fnt)
    w = tw + 96  # torn_tape makes it max(cover + 2*margin, text + 96)
    cx = {"l": X0 + w / 2, "r": X1 - w / 2, "m": W / 2}[align]
    torn_tape(c, (cx - w / 2 + 40, y, cx + w / 2 - 40, y + h), text, tuple(fill), tuple(ink), fnt,
              margin=(0, 0), angle=angle, seed=seed)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else repo("ivex-icerik/ayarlar/haftalik-hikaye-programi.json")
    with open(path, encoding="utf-8") as fh:
        cfg = json.load(fh)
    c = backdrop(cfg).convert("RGBA")

    mark = logo(54)
    at = ((W - mark.width) // 2, 232)
    shadow = Image.new("RGBA", c.size, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 255), (at[0], at[1] + 4), mark.getchannel("A"))
    shadow.putalpha(shadow.getchannel("A").filter(ImageFilter.GaussianBlur(8)).point(lambda v: v * 0.6))
    c.alpha_composite(shadow)
    c.alpha_composite(mark, at)

    tape(c, 330, 94, cfg["baslik"], (232, 52, 52), (255, 255, 255), font("ExtraBold", 54), "m", seed=3)
    day_f, time_f = font("SemiBold", 44), font("SemiBold", 48)
    y, side = 478, "l"
    for i, g in enumerate(cfg["gunler"]):
        if "tek" in g:
            al = "m" if g.get("orta") else side
            y += 10
            tape(c, y, 80, g["tek"], g["renk"], g["yazi"], time_f, al, angle=g.get("aci", 0), seed=30 + i)
            y += 80 + 46
        else:
            tape(c, y, 66, g["gun"], g["renk"], g["yazi"], day_f, side, seed=10 + i)
            tape(c, y + 72, 78, g["saat"], g["renk"], g["yazi"], time_f, side, seed=20 + i)
            y += 72 + 78 + 30
        side = "r" if side == "l" else "l"
    if y > 1680:
        print("UYARI: alt kısım Instagram yanıt çubuğuna yaklaşıyor:", y)
    out = repo(cfg["cikti"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    c.convert("RGB").save(out, quality=95, subsampling=0)
    print("kaydedildi:", os.path.relpath(out, repo()))


if __name__ == "__main__":
    main()
