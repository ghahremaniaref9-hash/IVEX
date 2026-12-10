"""Fotoğrafın üstüne gölge: genel karartma, kenarlarda yumuşak kararma (vinyet), üstte ve altta koyulaşan geçiş.

Kullanım:  python3 golge.py girdi.jpg cikti.jpg [güç]
güç 0-1 arası (varsayılan 0.5). Üstüne yazı ya da kart konacak fotoğraflar için: orta kısım okunur kalır.
"""
import sys

import numpy as np
from PIL import Image, ImageOps


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def shade(img, power=0.5):
    img = ImageOps.exif_transpose(img).convert("RGB")
    a = np.asarray(img).astype(np.float32) / 255
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot((xx / w - 0.5) / 0.75, (yy / h - 0.46) / 0.95)
    k = 1 - 0.55 * power                                   # overall
    k = k * (1 - 0.75 * power * smooth(0.35, 0.95, r))     # edges
    y = yy / h
    k = k * (1 - 0.9 * power * smooth(0.62, 1.0, y))       # bottom
    k = k * (1 - 0.6 * power * smooth(0.25, 0.0, y))       # top
    out = a * k[..., None]
    return Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8))


if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    power = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
    shade(Image.open(src), power).save(out, quality=94)
    print("kaydedildi:", out)
