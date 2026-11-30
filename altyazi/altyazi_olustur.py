import json, sys

SEG = [
 (0.00, 4.94, "Para harcamadan önce önemli olan 3 noktayı mutlaka dinle. Ama önce sana bir şey göstereyim."),
 (5.54, 8.46, "Önce bu noktadaydı, şimdi ise bu noktaya geldi."),
 (8.64, 12.56, "Bu sayfa da bu noktadaydı, şimdi ise bambaşka bir noktaya geldi."),
 (12.74, 14.00, "Hatta bir de şuna bakın."),
 (15.16, 18.46, "Adım 1: Hedef kitleni doğru ve detaylı bir şekilde tanımalısın."),
 (19.80, 23.46, "Doğru kişilere ulaşır, reklamları hedef kitleye gösterirsin."),
 (24.36, 27.52, "Doğru kişilere ulaşır, reklamları doğru kitleye gösterirsin."),
 (27.52, 32.74, "Adım 2: Potansiyel müşterilerinin ihtiyaçlarını ve beklentilerini keşfetmelisin."),
 (33.62, 38.28, "Sonuç olarak insanların dikkatini gerçek bir ihtiyaca dönüştürür, talebi artırırsın."),
 (38.36, 46.17, "Seni rakiplerinden ayıran özellikleri ve avantajları ortaya çıkarmalı, müşterilerinin seni seçmesi için bir neden sunmalısın."),
 (46.69, 49.37, "Sonuç olarak takipçilerini gerçek bir müşteriye çevirirsin."),
 (50.37, 53.89, "Sonuç olarak güven oluşturup takipçilerini gerçek bir müşteriye çevirirsin."),
 (55.31, 57.83, "Bir Instagram sayfasının büyümesi tesadüf değil."),
 (59.31, 63.45, "Doğru kitleyi tanımak, onların sorunlarına güçlü bir çözüm bulmanın sonucudur."),
 (64.15, 70.43, "Türkiye'deki ekibimizle, içerik stratejisinden hedef odaklı reklamların uygulanmasına kadar her adımda sizlere eşlik ediyoruz."),
 (71.11, 74.45, "Sen de sayfanı büyütmek ve satışlarını artırmak istiyorsan,"),
 (74.45, 76.79, "yorumlara “STRATEJİ” yaz, doğru adımları birlikte atalım."),
]
MAXC = 42   # characters per cue (one or two short lines on screen)


def chunks(text):
    """Clauses first (split after . , : ?), then long clauses into balanced word groups of at most MAXC."""
    import math, re
    out = []
    for clause in re.split(r"(?<=[.,?])\s+", text):
        words = clause.split()
        n = math.ceil(len(clause) / MAXC)
        if n <= 1:
            out.append(clause)
            continue
        target = len(clause) / n
        cur = []
        for w in words:
            if cur and len(" ".join(cur + [w])) > target + 6 and len(out) < 10 ** 6:
                out.append(" ".join(cur))
                cur = [w]
            else:
                cur.append(w)
        out.append(" ".join(cur))
    return out


def two_lines(c):
    if len(c) <= 26:
        return c
    words = c.split()
    best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
    return " ".join(words[:best]) + "\n" + " ".join(words[best:])


def ts(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


cues = []
for a, b, text in SEG:
    parts = chunks(text)
    total = sum(len(p) for p in parts)
    t = a
    for p in parts:
        d = (b - a) * len(p) / total
        cues.append((t, t + d, p))
        t += d
srt = []
for i, (a, b, p) in enumerate(cues, 1):
    srt.append(f"{i}\n{ts(a)} --> {ts(min(b + 0.15, cues[i][0] if i < len(cues) else b + 0.15))}\n{two_lines(p)}\n")
open(sys.argv[1] + ".srt", "w", encoding="utf-8").write("\n".join(srt))
vtt = ["WEBVTT\n"] + [s.split("\n", 1)[1].replace(",", ".", 2) for s in srt]
open(sys.argv[1] + ".vtt", "w", encoding="utf-8").write("\n".join(vtt))
open(sys.argv[1] + "-metin.txt", "w", encoding="utf-8").write("\n".join(t for _, _, t in SEG) + "\n")
print(len(cues), "altyazı satırı")
