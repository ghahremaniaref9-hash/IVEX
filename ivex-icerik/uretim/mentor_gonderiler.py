"""IVEX & CO - Mentör Paketi yılbaşı gönderileri (1080x1350 JPG, iki ayrı paylaşım için dört slayt).

Kullanım:  python3 mentor_gonderiler.py [../ayarlar/mentor-yilbasi-gonderiler.json]
Hikâyeyle aynı dil (mentor_yilbasi.py): lime zemin, IVEX & CO yazısı, turuncudan turkuaza geçiş, süs topları,
konfeti, hediye kurdelesi. Slayt tipleri: kapak (kampanya, fiyatsız), sektorler (6 sektör, çizgi ikonlarla),
surec (başlık + ilk adımlar), surec_son (kalan adımlar + aylık döngü).
"""
import json
import os
import sys
import zlib

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from marka import LIME, font, repo, tracked  # noqa: E402
from mentor_yilbasi import (BLACK, ORANGE, RULE, S, TEAL, bauble, bow, confetti, finish, sparkle,  # noqa: E402
                            vgradient, wrap)
from teklif import gradient, gradient_text, logo_from_template, sans  # noqa: E402

W, H = 1080, 1350
X0, X1 = 72, 1008
GREY = (170, 170, 170)


class Slide:
    def __init__(self, cfg):
        self.cfg = cfg
        self.im = Image.new("RGB", (W, H), LIME)
        self.d = ImageDraw.Draw(self.im)
        self.deco = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        self.busy = []  # boxes the confetti keeps clear of

    def text(self, xy, s, fnt, fill):
        self.d.text(xy, s, font=fnt, fill=fill)
        self.busy.append(self.d.textbbox(xy, s, font=fnt))

    def tracked(self, xy, s, fnt, fill, spacing, anchor="l"):
        w = tracked(self.d, xy, s, fnt, fill, spacing, anchor)
        x = xy[0] - (w if anchor == "r" else w / 2 if anchor == "m" else 0)
        self.busy.append((x, xy[1], x + w, xy[1] + fnt.size * 1.2))
        return w

    def header(self):
        mark = logo_from_template(self.cfg["sablon"])
        mark = mark.resize((round(mark.width * 42 / mark.height), 42), Image.LANCZOS)
        self.im.paste(mark, (X0, 74), mark)
        self.busy.append((X0, 74, X0 + mark.width, 116))
        f = font("Bold", 21)
        label = self.cfg["etiket"]
        tw = sum(self.d.textlength(c, font=f) for c in label) + 3 * (len(label) - 1)
        tag = (X1 - tw - 44, 70, X1, 120)
        self.d.rounded_rectangle(tag, radius=25, fill=BLACK)
        tracked(self.d, (tag[0] + 22, 82), label, f, LIME, 3)
        self.busy.append(tag)
        self.rule_y = 148
        self.im.paste(gradient(X1 - X0, 3), (X0, self.rule_y))

    def baubles(self, hang):
        for bx, by, br, c0, c1 in hang:
            bauble(self.deco, bx * S, by * S, br * S, c0, c1, (self.rule_y + 2) * S)
            self.busy.append((bx - br - 30, self.rule_y, bx + br + 30, by + br + 20))

    def headline(self, lines, size, y, max_w):
        f = font("ExtraBold", size)
        while max(self.d.textlength(t, font=f) for t in lines) > max_w:
            size -= 2
            f = font("ExtraBold", size)
        for t in lines:
            self.text((X0 - 5, y), t, f, BLACK)
            y += round(size * 0.99)
        return y

    def arrow(self, x0, y, x1, fill, width=4, head=12):
        self.d.line((x0, y, x1 - 2, y), fill=fill, width=width)
        self.d.polygon([(x1, y), (x1 - head, y - head * 0.75), (x1 - head, y + head * 0.75)], fill=fill)

    def swipe(self, label, y):
        f = font("Bold", 24)
        w = self.tracked((X1 - 62, y), label, f, BLACK, 4, anchor="r")
        self.arrow(X1 - 48, y + 15, X1, BLACK, width=4, head=14)
        self.busy.append((X1 - 62 - w, y, X1, y + 32))

    def gift_card(self, top, bottom, ribbon=True):
        card = (X0, top, X1, bottom)
        self.d.rounded_rectangle(card, radius=36, fill=BLACK)
        self.busy.append((X0, top - 60, X1, bottom))
        rx = X1 - 132
        if ribbon:
            self.im.paste(vgradient(48, bottom - top), (rx, top))
            img, at = bow(rx + 24, top - 4, 0.8 * S)
            self.deco.alpha_composite(img, at)
        return rx - 30  # right edge for text inside the card

    def round_tag(self, cx, cy, r, lines, angle=10):
        """Orange round sticker with stacked lines [(text, size factor)] - same look as the story's %43 tag."""
        n = 2 * r * S + 8
        tag = Image.new("RGBA", (n, n), (0, 0, 0, 0))
        g = ImageDraw.Draw(tag)
        c, R = n / 2, r * S
        g.ellipse((c - R, c - R, c + R, c + R), fill=ORANGE + (255,), outline=BLACK + (255,), width=6)
        ring = R * 0.86
        g.ellipse((c - ring, c - ring, c + ring, c + ring), outline=(255, 255, 255, 255), width=4)
        fonts = [font("ExtraBold", round(R * k)) for _, k in lines]
        heights = [f.size * 1.05 for f in fonts]
        y = c - sum(heights) / 2
        for (t, _), f, h in zip(lines, fonts, heights):
            g.text((c, y + h / 2), t, font=f, fill=BLACK + (255,), anchor="mm")
            y += h
        tag = tag.rotate(-angle, resample=Image.BICUBIC, expand=True)
        self.deco.alpha_composite(tag, (cx * S - tag.width // 2, cy * S - tag.height // 2))
        self.busy.append((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10))

    def steps(self, items, y):
        title_f, body_f, ix = sans(36), font("Medium", 26), X0 + 132
        for no, title, body in items:
            self.d.line((X0, y, X1, y), fill=RULE, width=2)
            top = y
            y += 24
            gradient_text(self.im, (X0 - 3, y - 4), no, sans(78))
            self.text((ix, y + 2), title, title_f, BLACK)
            y += 52
            for line in wrap(self.d, body, body_f, X1 - ix):
                self.text((ix, y), line, body_f, BLACK)
                y += 36
            y += 22
            self.busy.append((X0, top, ix, y))
        self.d.line((X0, y, X1, y), fill=RULE, width=2)
        return y

    def save(self, name, sparkles=(), confetti_count=44):
        confetti(self.deco, self.busy, confetti_count, (56, H - 40), seed=zlib.crc32(name.encode()))
        g = ImageDraw.Draw(self.deco)
        for sx, sy, sr in sparkles:
            sparkle(g, sx * S, sy * S, sr * S, BLACK + (255,))
        out = repo(self.cfg["klasor"], name + ".jpg")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        finish(self.im, self.deco).convert("RGB").save(out, quality=94, subsampling=0)
        print("kaydedildi:", os.path.relpath(out, repo("")))


def icon(kind, size, color):
    """Simple line icon on transparency, drawn in a 100x100 grid at 4x and scaled to `size` px."""
    k = size * 4 / 100
    im = Image.new("RGBA", (size * 4, size * 4), (0, 0, 0, 0))
    g = ImageDraw.Draw(im)
    w = round(6.5 * k)
    ink = color + (255,)

    def P(*pts):
        return [(x * k, y * k) for x, y in pts]

    def ring(x, y, r):
        g.ellipse((k * (x - r), k * (y - r), k * (x + r), k * (y + r)), outline=ink, width=w)

    if kind == "sepet":
        g.line(P((6, 16), (20, 16), (31, 64), (82, 64)), fill=ink, width=w, joint="curve")
        g.line(P((24, 30), (92, 30), (84, 52), (29, 52)), fill=ink, width=w, joint="curve")
        ring(38, 80, 7)
        ring(74, 80, 7)
    elif kind == "aski":
        g.arc((k * 40, k * 8, k * 60, k * 28), 180, 90, fill=ink, width=w)
        g.line(P((50, 28), (50, 38)), fill=ink, width=w)
        g.line(P((50, 38), (92, 74), (8, 74), (50, 38)), fill=ink, width=w, joint="curve")
    elif kind == "fincan":
        g.line(P((16, 38), (72, 38), (66, 80), (22, 80), (16, 38)), fill=ink, width=w, joint="curve")
        g.arc((k * 60, k * 44, k * 88, k * 70), 270, 90, fill=ink, width=w)
        g.line(P((8, 92), (82, 92)), fill=ink, width=w)
        for x in (32, 50):
            g.arc((k * (x - 6), k * 8, k * (x + 6), k * 20), 90, 270, fill=ink, width=round(w * 0.8))
            g.arc((k * (x - 6), k * 19, k * (x + 6), k * 31), 270, 90, fill=ink, width=round(w * 0.8))
    elif kind == "araba":
        g.line(P((6, 68), (6, 52), (20, 46), (34, 28), (68, 28), (82, 46), (94, 52), (94, 68), (86, 68)),
               fill=ink, width=w, joint="curve")
        g.line(P((38, 68), (62, 68)), fill=ink, width=w)
        g.line(P((14, 68), (6, 68)), fill=ink, width=w)
        g.line(P((26, 46), (78, 46)), fill=ink, width=round(w * 0.8))
        g.line(P((50, 30), (50, 46)), fill=ink, width=round(w * 0.8))
        ring(26, 70, 11)
        ring(74, 70, 11)
    elif kind == "pirlanta":
        g.line(P((22, 26), (78, 26), (94, 44), (50, 92), (6, 44), (22, 26)), fill=ink, width=w, joint="curve")
        g.line(P((6, 44), (94, 44)), fill=ink, width=w)
        thin = round(w * 0.75)
        g.line(P((22, 26), (36, 44), (50, 26), (64, 44), (78, 26)), fill=ink, width=thin, joint="curve")
        g.line(P((36, 44), (50, 92), (64, 44)), fill=ink, width=thin, joint="curve")
    elif kind == "yatak":
        g.line(P((8, 24), (8, 86)), fill=ink, width=w)
        g.line(P((8, 56), (92, 56), (92, 86)), fill=ink, width=w, joint="curve")
        g.line(P((8, 72), (92, 72)), fill=ink, width=w)
        g.rounded_rectangle((k * 18, k * 40, k * 44, k * 56), radius=k * 6, outline=ink, width=w)
        g.line(P((50, 44), (92, 44), (92, 56)), fill=ink, width=w, joint="curve")
    return im.resize((size, size), Image.LANCZOS)


def kapak(cfg, sl):
    s = Slide(cfg)
    s.header()
    s.baubles([(812, 292, 42, (60, 60, 60), (0, 0, 0)), (930, 392, 68, ORANGE, TEAL),
               (1010, 262, 28, TEAL, (8, 120, 90))])
    s.tracked((X0, 186), sl["ust"], font("Bold", 26), BLACK, 5)
    y = s.headline(sl["baslik"], 112, 222, 690)
    y += 42
    f = font("Bold", 30)
    lines = sl["alt"] if isinstance(sl["alt"], list) else wrap(s.d, sl["alt"], f, 820)
    s.d.rectangle((X0, y + 4, X0 + 6, y + 42 * len(lines) - 4), fill=BLACK)
    for line in lines:
        s.text((X0 + 24, y), line, f, BLACK)
        y += 42
    top = y + 124
    bottom = top + 372
    right = s.gift_card(top, bottom)
    s.round_tag(X0 + 76, top + 4, 80, [(sl["rozet"][0], 0.2), (sl["rozet"][1], 0.38), (sl["rozet"][2], 0.24)])
    tracked(s.d, (X0 + 184, top + 32), sl["kart_ust"], font("Bold", 26), LIME, 5)
    yy = top + 106
    for no, name in sl["hizmetler"]:
        gradient_text(s.im, (X0 + 40, yy - 8), no, sans(52))
        s.d.text((X0 + 128, yy), name, font=sans(34), fill=(255, 255, 255))
        yy += 64
    s.d.line((X0 + 40, yy + 8, right, yy + 8), fill=(58, 58, 58), width=2)
    cf = font("Bold", 27)
    s.d.text((X0 + 40, yy + 28), sl["cagri"], font=cf, fill=LIME)
    cw = s.d.textlength(sl["cagri"], font=cf)
    s.arrow(X0 + 40 + cw + 16, yy + 46, X0 + 40 + cw + 60, LIME, width=4, head=13)
    s.swipe(sl["kaydir"], bottom + 34)
    s.save(sl["ad"], sparkles=((744, 246, 16), (706, 470, 11)))


def sektorler(cfg, sl):
    s = Slide(cfg)
    s.header()
    s.baubles([(880, 268, 40, ORANGE, TEAL), (978, 330, 54, (60, 60, 60), (0, 0, 0))])
    s.tracked((X0, 186), sl["ust"], font("Bold", 26), BLACK, 5)
    y = s.headline(sl["baslik"], 100, 222, 760)
    y += 34
    s.text((X0, y), sl["alt"], font("Medium", 28), BLACK)
    y += 64
    gap, th = 22, 166
    tw = (X1 - X0 - gap) / 2
    name_f, note_f = sans(30), font("Medium", 21)
    for i, it in enumerate(sl["liste"]):
        x = round(X0 + (i % 2) * (tw + gap))
        ty = y + (i // 2) * (th + gap)
        s.d.rounded_rectangle((x, ty, x + tw, ty + th), radius=28, fill=BLACK)
        ic = icon(it["ikon"], 74, LIME)
        s.im.paste(ic, (x + 26, ty + (th - 74) // 2), ic)
        tx = x + 124
        nf = name_f
        while s.d.textlength(it["ad"], font=nf) > x + tw - 18 - tx:
            nf = sans(nf.size - 1)
        note = wrap(s.d, it["not"], note_f, x + tw - 22 - tx)
        block = 40 + 28 * len(note)
        by = ty + (th - block) / 2
        s.d.text((tx, by), it["ad"], font=nf, fill=(255, 255, 255))
        for j, line in enumerate(note):
            s.d.text((tx, by + 44 + j * 28), line, font=note_f, fill=GREY)
    s.busy.append((X0, y - 10, X1, y + 3 * th + 2 * gap + 10))
    y += 3 * th + 2 * gap + 44
    pill = (X0, y, X1, y + 92)
    s.d.rounded_rectangle(pill, radius=46, outline=BLACK, width=4)
    cf = font("Bold", 30)
    cw = s.d.textlength(sl["cagri"], font=cf)
    cx = (X0 + X1) / 2 - (cw + 60) / 2
    s.d.text((cx, y + 26), sl["cagri"], font=cf, fill=BLACK)
    s.arrow(cx + cw + 16, y + 46, cx + cw + 60, BLACK, width=4, head=14)
    s.busy.append(pill)
    s.save(sl["ad"], sparkles=((770, 238, 15),))


def surec(cfg, sl):
    s = Slide(cfg)
    s.header()
    s.baubles([(842, 290, 44, TEAL, (8, 120, 90)), (950, 380, 64, ORANGE, TEAL)])
    s.tracked((X0, 186), sl["ust"], font("Bold", 26), BLACK, 5)
    y = s.headline(sl["baslik"], 106, 222, 700)
    y += 30
    s.text((X0, y), sl["alt"], font("Bold", 30), BLACK)
    y = s.steps([cfg["adimlar"][i] for i in sl["adimlar"]], y + 70)
    s.swipe(sl["kaydir"], y + 40)
    s.save(sl["ad"], sparkles=((760, 250, 15),))


def surec_son(cfg, sl):
    s = Slide(cfg)
    s.header()
    s.baubles([(900, 262, 36, (60, 60, 60), (0, 0, 0)), (990, 316, 46, ORANGE, TEAL)])
    s.tracked((X0, 186), sl["ust"], font("Bold", 26), BLACK, 5)
    y = s.steps([cfg["adimlar"][i] for i in sl["adimlar"]], 274)
    loop = sl["dongu"]
    top = y + 136
    bottom = top + 350
    right = s.gift_card(top, bottom)
    tracked(s.d, (X0 + 40, top + 34), loop["baslik"], font("Bold", 26), LIME, 5)
    chip_f, gap = font("Bold", 25), 52
    widths = [s.d.textlength(t, font=chip_f) + 44 for t in loop["akis"]]
    x = X0 + 40 + ((right - X0 - 40) - (sum(widths) + gap * (len(widths) - 1))) / 2
    cy = top + 136
    centers = []
    for i, (t, w) in enumerate(zip(loop["akis"], widths)):
        s.d.rounded_rectangle((x, cy - 30, x + w, cy + 30), radius=30, outline=LIME, width=3)
        s.d.text((x + 22, cy - 16), t, font=chip_f, fill=(255, 255, 255))
        centers.append(x + w / 2)
        if i < len(widths) - 1:
            s.arrow(x + w + 10, cy, x + w + gap - 10, LIME, width=3, head=11)
        x += w + gap
    # the way back: from the last chip, under the row, up into the first one
    low = cy + 62
    s.d.line((centers[-1], cy + 32, centers[-1], low), fill=TEAL, width=3)
    s.d.line((centers[-1], low, centers[0], low), fill=TEAL, width=3)
    s.d.line((centers[0], low, centers[0], cy + 46), fill=TEAL, width=3)
    s.d.polygon([(centers[0], cy + 34), (centers[0] - 9, cy + 47), (centers[0] + 9, cy + 47)], fill=TEAL)
    nf = font("Medium", 23)
    ny = low + 34
    for line in wrap(s.d, loop["not"], nf, right - X0 - 80):
        s.d.text((X0 + 40, ny), line, font=nf, fill=GREY)
        ny += 32
    cf = font("Bold", 30)
    cy2 = bottom + 60
    cw = s.d.textlength(sl["cagri"], font=cf)
    s.text((X0, cy2), sl["cagri"], cf, BLACK)
    s.arrow(X0 + cw + 16, cy2 + 20, X0 + cw + 60, BLACK, width=4, head=14)
    s.busy.append((X0, cy2, X0 + cw + 60, cy2 + 40))
    s.save(sl["ad"], sparkles=((820, 214, 14),))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else repo("ivex-icerik/ayarlar/mentor-yilbasi-gonderiler.json")
    with open(path, encoding="utf-8") as fh:
        cfg = json.load(fh)
    makers = {"kapak": kapak, "sektorler": sektorler, "surec": surec, "surec_son": surec_son}
    for sl in cfg["slaytlar"]:
        makers[sl["tip"]](cfg, sl)


if __name__ == "__main__":
    main()
