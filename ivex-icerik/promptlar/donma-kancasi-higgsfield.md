# "Sence neden bunu izliyorsun?" donma kancası

**Akış:** Video akarken bir anda durur ve kare donar. Ortada "Sence neden bunu izliyorsun?" yazısı belirir. Yazı kaybolunca video kaldığı yerden devam eder.

İki yol var. Birincisi tek promptla her şeyi Higgsfield'e yaptırmak. İkincisi, daha garantili olanı, temiz videoyu Higgsfield'de üretip donmayı ve yazıyı kurguda eklemek.

## Kısa prompt

```
Vertical 9:16, 8 s, cinematic. Coffee pours in slow motion into a white cup in a studio with a burgundy wall. At 2 s the video freezes, coffee stream frozen in mid-air. Bold white text pops up in the centre: "Sence neden bunu izliyorsun?" ("neden" in lime green). At 4.5 s the text disappears and the video continues. No other text, no logos.
```

## Yol 1 · Tek prompt (her şeyi Higgsfield yapar)

**Ayar:** Kling 3.0 ya da Seedance 2.5, 9:16. Süre modelde varsa 8–10 sn, yoksa en uzun seçenek. Ses kapalı.

```
Vertical 9:16 Instagram Story video, about 8 seconds, photorealistic and cinematic.
Scene: in a modern creative studio with a deep burgundy wall and a black wooden slat panel, coffee is poured in slow motion from a glass pitcher into a white ceramic cup on a desk, warm practical light with a subtle lime-green accent.

Timeline:
0–2 s: the coffee pours smoothly, the camera slowly pushes in.
At 2 s: the video suddenly FREEZES on a single frame, as if the pause button was pressed; the coffee stream hangs frozen in mid-air. The frozen frame darkens slightly and zooms in a little.
2–4.5 s: while everything is frozen, clean bold white text pops into the centre of the frame with a quick scale-up:
"Sence neden bunu izliyorsun?"
Modern geometric sans-serif font, the word "neden" in lime green (#DAFF2E), the rest white, perfectly spelled exactly as written.
At 4.5 s: the text disappears instantly and the video unfreezes, continuing the exact same motion from where it stopped.
4.5–8 s: the coffee keeps pouring and the cup fills, the camera continues its slow push-in.

No other text, no logos, no watermark.
```

**Not:** Yazıda Türkçeye özel harf (ı, ü, ş, İ) olmadığı için modelin doğru yazma ihtimali yüksek. Yine de kontrol edin. Yazı bozuk çıkarsa ya da donma olmazsa Yol 2'yi kullanın.

**Başka bir sahneyle kullanmak için:** "Scene" satırını ve 0–2 s ile 4.5–8 s satırlarını değiştirin. Örneğin:
- **İçerik takvimi:** "a hand moves a sticky note on a wall content calendar". Not, havada taşınırken donar.
- **Işık:** "a softbox light is switched on". Işık yanmaya başladığı anda donar.
- **Masa hazırlığı:** "a hand opens a laptop on a desk". Kapak yarı açıkken donar.

## Yol 2 · Temiz video + kurguda donma (en garantili)

### 1) Higgsfield promptu (donmasız, yazısız)

**Ayar:** Kling 3.0, 5 sn, 9:16, ses kapalı.

```
Vertical 9:16, photorealistic and cinematic. In a modern creative studio with a deep burgundy wall and a black wooden slat panel, coffee is poured in slow motion from a glass pitcher into a white ceramic cup on a desk. Warm practical light with a subtle lime-green accent, slow camera push-in, continuous smooth motion for the whole clip. No text, no logos, no watermark.
```

### 2) Kurguda (CapCut)

1. **Bölme:** Videoyu 1,5. saniyeden bölün.
2. **Dondurma:** Bölme noktasındaki kareyi **Dondur** ile 2 saniyelik sabit kareye çevirin.
3. **Görünüm:** Donmuş kareyi biraz karartın (parlaklık −20) ve %105 yakınlaştırın.
4. **Yazı:** Ortaya "Sence neden bunu izliyorsun?" yazın. Montserrat Bold, beyaz; "neden" kelimesi lime (#DAFF2E). Giriş animasyonu olarak "Pop" ya da "Büyüyerek" seçin.
5. **Ses:** Donma anına "plak cızırtısı" (record scratch) ya da kısa bir "whoosh" efekti koyun. Video devam ederken hafif bir "pop" sesi ekleyin.
6. **Devam:** Yazı kaybolsun, video kaldığı yerden devam etsin.

**Alternatif:** Higgsfield'den çıkan videoyu gönderirseniz donmayı, yazıyı ve sesi IVEX yazı stiliyle ben eklerim.
