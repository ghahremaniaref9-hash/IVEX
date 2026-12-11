# IVEX hikâyeleri için Higgsfield promptları

Hikâye senaryosu 1 ve 2 için. Promptlar İngilizce, çünkü modeller İngilizceyi daha iyi anlıyor; açıklamalar Türkçe.

## Önce bunu okuyun: neyi yapay zekâyla üretmeyiz

| Hikâye | Neden gerçek olmalı |
|---|---|
| Senaryo 1 · Hikâye 4–5, Senaryo 2 · Hikâye 6 (önce/sonra istatistik) | Rakamlar gerçek bir müşteriden gelmeli. Yapay zekâ ile istatistik ekranı üretilmez. |
| Senaryo 1 · Hikâye 6, 9, 12 ve Senaryo 2 · Soru kutusu (kameraya konuşma) | Ekipten gerçek biri konuşmalı. Yapay zekâ avatarı "biz" diye konuşursa güveni zedeler. |
| Senaryo 1 · Hikâye 2, 3, 11 ve Senaryo 2 · Hikâye 11 (ofisimiz, adresimiz) | "Burası bizim ofisimiz" denen yer gerçek ofis olmalı. İsterseniz gerçek ofis fotoğrafını hareketlendirebiliriz (aşağıda P3). |
| Senaryo 2 · Hikâye 3–5 (takipçi yanıtı ve soruları) | Gerçek yanıtların ekran görüntüsü kullanılır. |

Yapay zekâyla üretilenler şunlar olacak: ara görüntüler (b-roll), detay çekimleri ve yazılı hikâyelerin arka planları. Paylaşırken Instagram'daki **yapay zekâ etiketini** açın.

## Ayarlar

- **Video:** Kling 3.0 (ya da Seedance 2.5), 5 sn, **9:16**, ses kapalı. Ses ve müzik kurguda eklenir.
- **Görsel:** GPT Image 2.6, **9:16** (1080×1920).
- **Referans görsel:** Görüntülerin gerçek ofisimize benzemesi için Higgsfield'de referans olarak stüdyo fotoğrafımızı (`kaynak/studyo/IMG_1504.jpg`) ekleyin. Bordo duvar, siyah çıtalı panel, beyaz bukle koltuk ve Godox ışıklar.
- **Maliyet:** Kling 3.0 Pro, 5 sn, sessiz video yaklaşık 8,75 kredi.

**Ortak stil eki.** Her promptun sonuna ekleyin; hikâyeler aynı dünyada görünsün:

```
Vertical 9:16. Photorealistic, cinematic, 35mm lens, shallow depth of field, soft contrast. Modern creative studio with a deep burgundy wall, black wooden slat panel, white boucle armchair, warm practical lamps and a soft lime-green accent light. No text, no logos, no watermark, no readable screen content.
```

---

## Senaryo 1

### P1 · Hikâye 1, Lifestyle açılış: kapıdan giriş (video)
```
First-person POV walking into a modern creative studio in the early morning. A hand pushes open a black door, revealing a deep burgundy wall, a black wooden slat panel and a white boucle armchair, soft morning light. Smooth, steady gimbal movement forward, calm and inviting mood.
```

### P2 · Hikâye 1, Lifestyle açılış: masanın hazırlanması (video)
```
Top-down close-up of hands setting up a clean desk in the morning: opening a silver laptop, placing a notebook with hand-drawn content plan sketches and a ceramic coffee cup with gentle steam. Soft window light, slow subtle camera push-in.
```

### P3 · Hikâye 2, Ofis tanıtım: gerçek ofis fotoğrafını hareketlendirme (görselden video)
**Başlangıç görseli:** `kaynak/studyo/IMG_1504.jpg`. Önce televizyon ve mutfak tezgâhı kadraj dışında kalacak şekilde kırpın.
```
Slow cinematic push-in across the studio. The octagonal softbox light switches on and gently brightens the room, with a faint haze in the light beam. Everything else stays exactly as it is: same furniture, same walls, same objects. Smooth gimbal motion, realistic.
```

### P4 · Hikâye 3, Düzen için detay kareleri (4 görsel)
Gerçek ofis fotoğraflarıyla karıştırılabilir.
```
1) Close-up of a cinema camera on a tripod, glowing octagonal softbox behind it, studio at night.
2) Hands on a keyboard in front of a monitor with a blurred video editing timeline, warm desk lamp.
3) Flat lay of a desk: open notebook with a hand-drawn content calendar, pen, coffee cup, smartphone face down.
4) A smartphone on a small tripod with a ring light, ready to record a selfie video, white boucle armchair behind.
```

### P5 · Hikâye 6, Arka plan: "Stratejisiz içerik, sayfanı sadece kalabalıklaştırır" (görsel)
Konuşma videosuna eklenecek bir ara görüntü ya da başlığın arka planı olarak kullanılır.
```
A smartphone lying on a dark desk, its screen showing a chaotic, messy grid of random colourful abstract thumbnails with no logos and no text. Moody burgundy and dark tones, shallow depth of field, empty space in the upper third for a headline.
```

### P6 · Hikâye 7, Ekip toplantısı ve içerik takvimi (video)
Yüzler görünmüyor; böylece "ekibimiz" diye sunulan sahte biri olmuyor.
```
Over-the-shoulder shot of a small creative team, seen from behind and only hands visible, reviewing a wall content calendar covered in colourful sticky notes and printed photo thumbnails. One hand moves a sticky note to another day. Slow push-in, warm practical light.
```

### P7 · Hikâye 8, Sektörler: arka plan (görsel)
Üstüne sektör listesi yazılır.
```
Minimal flat lay on a deep burgundy surface with nine small objects in a neat 3x3 grid: a shopping bag, a lipstick, a stethoscope, a stack of books, a folded shirt, a small plant with a mini lamp, a coffee cup with a croissant, a small toolbox, and a ring light. Soft top light, gentle shadows, lots of breathing room between objects.
```

### P8 · Hikâye 10, Analiz raporu ve dizüstü bilgisayar (video)
```
Close-up of a printed social media analysis report on a desk, a hand highlighting lines with a lime-green highlighter and writing short illegible notes in the margin. A laptop beside it shows soft abstract charts with no numbers. Slow sideways camera slide.
```

---

## Senaryo 2

### P9 · Hikâye 1, "Haftada dört içerik…": arka plan (video)
```
Close-up of a smartphone on a dark desk at night. A finger taps to publish a post, then the phone lies still and silent; its screen slowly dims. No readable interface text. Moody low light, subtle slow push-in, feeling of effort without results.
```

### P10 · Hikâye 2, İçerik takvimi (video)
```
Top-down shot of a paper monthly content calendar on a desk. A hand with a black pen circles a few dates and draws arrows between them; a laptop at the edge of the frame casts a soft glow of abstract charts. Warm desk lamp, calm focused mood.
```

### P11 · Hikâye 5, "İlgi + Güven + Satış": arka plan (görsel)
Üstüne "İlgi + Güven + Satış" yazılır.
```
Minimal 3D render of a glass funnel with three stacked sections, each glowing a slightly stronger lime green from top to bottom, on a deep dark green background. Soft reflections, studio lighting, large empty space above for text.
```

### P12 · Hikâye 7, İş birliği süreci: üç kısa sahne (3 video)
```
a) Meeting: Hands around a table with a laptop, a notebook and coffee cups; one person sketches a simple plan on paper while another points at it. Faces out of frame.
b) Recording: A presenter seen from behind, facing a camera on a tripod, a large octagonal softbox lighting the scene, burgundy wall in the background.
c) Editing: Late at night, hands on a keyboard and mouse in front of a monitor with a blurred editing timeline, the screen glow reflecting on the desk.
```

### P13 · Numarasız bölüm, Eğitim notları (video)
```
Close-up of a printed training booklet on a desk, pages slowly flipping; some lines are marked with a lime-green highlighter and sticky tabs stick out of the edges. No readable text. Soft window light.
```

### P14 · Hikâye 10, Ofis ve lifestyle (3 video)
```
a) Coffee: Slow-motion pour of coffee into a ceramic cup on a studio desk, steam rising, warm light.
b) Short meeting: Three people standing around a high table, seen from the side and slightly out of focus, nodding and pointing at a laptop; quick, energetic mood.
c) Equipment: Hands attaching an octagonal softbox to a light stand and switching it on; the light blooms across the room.
```

---

## Kurgu için not

- **Hikâye uzunluğu:** Her video 5 sn üretilir. Hikâyede 3–5 sn kullanmak yeterli.
- **Kesme:** İki üretimi art arda koymak, tek uzun üretimden daha canlı durur.
- **Metin:** Yazılar yapay zekâya yazdırılmaz; Türkçe harfleri bozuyor. Metni sonradan Instagram'da ya da kurguda ekleyin. Gerekirse ben IVEX yazı stiliyle eklerim.
