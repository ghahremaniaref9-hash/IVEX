# IVEX – "Bu video neden durdurdu?" formatı (prompt seti)

Referans: instagram.com/reel/DZKwuNNviYu (yalnızca kapak karesi görülebildi; video oturumdan açılamadı).

## 1. Tarz kılavuzu (referanstan çıkarılan)

| Öğe | Referanstaki hâli | IVEX uyarlaması |
|---|---|---|
| Zemin | Açık gri-bej, ince kareli (defter kâğıdı) | Aynı; kare çizgileri çok hafif (#E9E8E4 zemin, #D9D8D3 çizgi, ~40 px kare) |
| Ana kart | Ortada köşeleri yuvarlak 3:4 kart, içinde yakın çekim ürün videosu | Aynı; kartın gölgesi yumuşak, köşe yarıçapı ~24 px |
| Kart rozeti | Sol altta göz simgesi + izlenme sayısı ("204M") | **Uydurma izlenme sayısı yok.** Yerine "İLK 3 SN", "KANCA", "SES", "YAKIN PLAN" gibi etiketler; ya da izinli müşteri işinin gerçek rakamı |
| Yazı | Kartın üstünde kalın, küçük harf, tek tek beliren kelimeler | Montserrat Black, koyu yeşil (#05160B); vurgulanan kelime lime (#DAFF2E) zemin üstünde |
| Çizimler | Video üstünde ince kesik eğri çizgiler | Lime kesik çizgi; detaya (doku, buhar, el) işaret eden ok |
| Ses | Anlatıcı sesi + hafif müzik | Harrison seslendirmesi (IVEX'in sesi), müzik yok ya da çok düşük |
| Tempo | Kelime başına ~0,3–0,5 sn, sık kesme | 20–30 sn; her 1,5–2,5 sn'de yeni çekim ya da yeni etiket |

## 2. Kurgu promptu (montaj için tarif)

```
9:16 dikey video, 1080x1920. Zemin: açık bej (#E9E8E4) üzerine çok ince gri kareli defter deseni.
Ortada köşeleri yuvarlak (24 px), hafif gölgeli 3:4 bir kart; içinde yakın çekim ürün videosu oynar.
Kartın üstünde, anlatıcının söylediği anahtar kelime tek tek belirir: Montserrat Black, küçük harf,
koyu yeşil; vurgulu kelime lime (#DAFF2E) bir şeridin üstünde. Kartın sol altında küçük beyaz etiket
(ör. "İLK 3 SN"). Önemli detaylara lime kesik çizgiyle çizilen eğri oklar. Geçişler: kart hafifçe
büyüyüp yeni klibe kesilir (0,2 sn). Son 3 saniye: kart küçülür, IVEX logosu ve "Yorumlara KANCA yaz"
butonu gelir.
```

## 3. Konsept A – "Bu video neden durdurdu?" (restoran ve kafe markaları için, ~26 sn)

**Seslendirme (Harrison):**
```
Bu video neden herkesi durdurdu? Üç sebebi var.
Bir: ses. İlk saniyede o çıtırtıyı duyuyorsun.
İki: yakın plan. Ekranda sadece doku var, başka hiçbir şey yok.
Üç: yavaş çekim. Gözün bir sonraki anı bekliyor.
Senin ürünün de böyle durdurabilir. Yorumlara "KANCA" yaz, ilk üç saniyeni birlikte kuralım.
```

**Ekran kelimeleri:** `durdurdu?` → `1 · ses` → `2 · yakın plan` → `3 · yavaş çekim` → `KANCA`

**Higgsfield klip promptları** (Kling 3.0 Pro, 5 sn, 3:4 ya da 9:16, sessiz):

A1 – Açılış (doku):
```
Extreme macro close-up of a golden crispy fried chicken drumstick, crunchy batter texture glistening
with tiny oil highlights, very slow push-in, shallow depth of field, warm soft key light from the left,
thin steam rising, dark warm background, food commercial look, photorealistic, no text, no logo.
```

A2 – "Ses" (kırılma anı):
```
Hands in black food-safe gloves slowly tearing a crispy fried chicken piece in half, golden crumbs
falling in slow motion, juicy steaming interior revealed, macro lens, dark background, warm rim light,
120 fps slow motion feel, photorealistic food commercial, no text.
```

A3 – "Yakın plan":
```
Ultra close macro shot gliding across the crunchy flakes of fried chicken batter, every ridge in sharp
focus, shallow depth of field, warm golden light, tiny crumbs, cinematic food texture shot, no text.
```

A4 – "Yavaş çekim":
```
Super slow motion of three pieces of golden fried chicken dropping into a paper-lined basket,
crumbs bouncing in the air, crisp texture, top-down soft light, clean warm background, photorealistic.
```

Kurgu notu: A1 ilk 0–2 sn (kanca), sonra her madde için bir klip; kartın rozeti sırasıyla
"SES", "YAKIN PLAN", "YAVAŞ ÇEKİM".

## 4. Konsept B – "Bu ürün neden satıyor?" (giyim ve e-ticaret, ~24 sn)

**Seslendirme:**
```
Bu kazak neden satıyor? Çünkü kazağı değil, hissi gösteriyor.
Önce doku: ilmekleri neredeyse eline alıyorsun.
Sonra an: soğuk bir vapur sabahı.
En son çağrı: tek cümle, tek adım.
Ürününün hissini birlikte bulalım. Yorumlara "HİS" yaz.
```

**Klipler:**

B1 – Doku:
```
Extreme macro of a chunky red knit sweater, slow sideways glide over the stitches, soft natural window
light, fibers in sharp focus, shallow depth of field, cozy winter mood, photorealistic, no text.
```

B2 – El ve kumaş:
```
A woman's hand slowly pulling a chunky red knit sweater sleeve over her fingers, close-up, soft morning
light, warm cozy feeling, shallow depth of field, photorealistic, no text.
```

B3 – An: Elimizdeki `kaynak/higgsfield/kazak-vapur.mp4` klibi kullanılır, yeni üretim gerekmez.

## 5. Konsept C – "Bu kahve neden kaydırılmadı?" (kafe markaları, ~22 sn)

**Seslendirme:**
```
Bu kahve neden kaydırılmadı? İki saniyede iki şey oluyor.
Süt dökülüyor, desen doğuyor. Gözün sonucu görmek istiyor.
Merak, en ucuz reklamdır. Kafen için merakı birlikte kuralım. Yorumlara "KAHVE" yaz.
```

**Klipler:**

C1:
```
Top-down macro of latte art being poured into a ceramic cup, milk forming a rosetta pattern in real
time, slow motion, soft daylight from a window, warm tones, shallow depth of field, photorealistic.
```

C2:
```
Close-up of steam curling from a fresh cup of coffee on a wooden café table by the window, morning
light, slow motion, cozy atmosphere, shallow depth of field, photorealistic, no text.
```

## 6. Üretim ve maliyet

- **Klipler:** Higgsfield Kling 3.0 Pro, 5 sn, sessiz: klip başına yaklaşık 8,75 kredi. Konsept A için 4 klip ≈ 35 kredi; B için 2 klip ≈ 17,5 kredi; C için 2 klip ≈ 17,5 kredi.
- **Seslendirme:** Harrison, cümle başına yaklaşık 0,75 kredi.
- **Kurgu:** Kareli zemin, kart, tek tek beliren kelimeler ve çizgiler burada, kredisiz kurgulanır (önceki IVEX Reels'leri gibi).
- **Dikkat:** Referanstaki gibi büyük izlenme sayıları uydurulmaz. Başka markaların videoları kullanılmaz; örnek klipler Higgsfield'da üretilir.
