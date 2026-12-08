# IVEX · Cumartesi hikâye planı (5 hikâye)

Kaynak: `Hikaye-1_1-Gun_Cumartesi.xlsx`. Paylaşım saatleri 18:00–20:00. **İlk 3 hikâye, ilk 20 dakika içinde paylaşılır.**

## Özet: hazır olanlar ve bize düşenler

| # | Saat | Hikâye | Durum | Bizden gereken |
|---|---|---|---|---|
| 1 | 18:00 | Önce / sonra istatistik | Şablon hazır | **Toplanacak:** 2 ekran görüntüsü, rakamlar, müşteri izni |
| 2 | 18:08 | 9,4 sn video: "Bu sonuçlar tesadüf değil" | **Hazır** · `2-video.mp4` | – |
| 3 | 18:16 | Yazılı: "İzlenmeyi müşteriye çeviren 3 adım" | **Hazır** · `3-yazili-mavi.jpg` | – |
| 4 | 19:20 | Hizmet paketleri, DM'den "PAKET" | **Hazır** · `4-paketler-mavi.jpg` | **Onay:** paket içerikleri doğru mu? |
| 5 | 20:00 | Selfie video + anket | Metin ve rehber hazır | **Çekilecek:** ön kamera, yaklaşık 25 sn |

---

## ÇEKİLECEK: 5. hikâye, selfie video (20:00)

**Amaç:** Takipçilerin yaşadığı sorunu öğrenmek ve potansiyel müşterileri bulmak.

**Kim:** Ekipten kamera karşısında rahat konuşan biri. Bu kişi IVEX'in yüzü olacak.

**Çekim ayarları:**
- **Yer:** Ajans ofisi. Arkada düzenli bir çalışma alanı ya da IVEX logosu olsun; dağınık arka plan olmasın.
- **Işık:** Yüz pencereye dönük olsun ya da ajanstaki softbox veya halka ışık kullanılsın. Arkada güçlü ışık olmasın.
- **Kamera:** Telefonun ön kamerası, dikey (9:16), 1080p ya da 4K, 30 fps. Telefon göz hizasında; tripod varsa tripodda. Gözler ekrana değil, kameranın merceğine baksın.
- **Ses:** Sessiz bir oda. Ajansta yaka mikrofonu varsa onu kullanın; klimayı ve uğultu yapan cihazları kapatın.
- **Kadraj:** Gözler ekranın üstten üçte birinde olsun. Ekranın alt üçte biri boş kalsın, anket etiketi oraya gelecek. Örnek yerleşim: `5-selfie-yerlesim-rehberi.jpg`.
- **Süre:** Tek parça, yaklaşık 25 sn. 2–3 kez çekin, en iyisini seçeriz. İlk cümleyi enerjik söyleyin; izleyici ilk saniyede karar veriyor.

**Okunacak metin** (telefonda açmak için: `5-selfie-okuma-karti.jpg`). Ezber gibi durmasın, kendi cümlelerinizle söyleyebilirsiniz.

> 1. Sosyal medyada işletmelerin en çok yaşadığı iki sorun var.
> 2. Birincisi: izlenme var ama satış yok. Videolar izleniyor, beğeni geliyor ama kimse mesaj atmıyor. Bu genelde içeriğin izleyiciyi satın almaya yönlendirmemesinden olur.
> 3. İkincisi: ne izlenme var ne satış. Bu da çoğu zaman ilk saniyelerde dikkat çekilememesinden ve düzensiz paylaşımdan olur.
> 4. Peki, senin işletmen hangi durumda? Ankete cevap ver, sana özel öneriyle DM'den dönelim.

**Çekimden sonra:** Videoyu bana gönderin. Sessiz izleyenler için altyazıyı ve ilk saniyelerdeki başlığı ("Sosyal medyada en sık 2 sorun") ekleyip hazır hâle getiririm.

**Instagram'da eklenecek anket etiketi:**
- **Soru:** Peki, senin işletmen hangi durumda?
- **Seçenek 1:** İzlenme var, satış yok
- **Seçenek 2:** Ne izlenme ne satış
- **Not:** Anket seçeneklerinde yer sınırlı. Plandaki uzun cümleler ("İzlenme alıyorum ama satış yapamıyorum." ve "Ne izlenme alıyorum ne de satış yapabiliyorum.") sığmayabilir; bu yüzden kısaltılmış hâlleri yazıldı.

---

## TOPLANACAK: 1. hikâye, önce / sonra istatistik (18:00)

`1-istatistik-ORNEK.jpg` yalnızca yerleşimi gösterir, **paylaşılmaz**. Gerçek görseller gelince 1 dakikada hazırlanır.

**Gerekenler:**
1. **Ekran görüntüleri:** IVEX'in yönettiği bir hesabın Instagram istatistiklerinden iki ekran görüntüsü. Önce, çalışmaya başlamadan önceki 30 gün; sonra, son 30 gün. İkisi de aynı ekrandan (Profesyonel panel → Hesap istatistikleri) ve aynı süre aralığıyla alınsın. Kırpmadan gönderin.
2. **Rakamlar:** Görselde kalın yazılacak iki rakamın önceki ve sonraki değerleri. Örneğin Erişim ve Profil ziyareti; ekranda hangi rakam daha çarpıcıysa onu seçebiliriz.
3. **Müşteri izni:** Başka bir markanın istatistiklerini göstermek için markadan yazılı izin alın. İzin yoksa hesap adını ve profil fotoğrafını kapatırım.

**Dikkat:** Uydurma ya da yuvarlanmış rakam kullanılmaz. Ekranda ne yazıyorsa o.

Hazırlamak için:
```
python3 ivex-icerik/uretim/hikaye_plani.py 1 --once ONCE.png --sonra SONRA.png
```
Rakamlar `ayarlar/hikaye-plani-cumartesi.json` içindeki `vurgular` alanına yazılır.

---

## ONAY: 4. hikâye, paketler (19:20)

Paket adları ve içerikleri, IVEX'in mevcut tekliflerinden ve tanıtım videosundan alındı. Fiyat yazılmadı; plan gereği fiyat DM'den veriliyor.

1. **Sosyal Medya Yönetimi:** İçerik planı ve takvim · Paylaşım, yorum ve DM yönetimi · Aylık rapor
2. **Reklam Yönetimi:** Meta reklam kurulumu · Hedef kitle ve A/B testleri · Haftalık rapor
3. **Çekim ve Kurgu:** Fotoğraf ve video çekimi · Reels kurgusu · Tüm ekipman bizden
4. **Web ve E-ticaret:** Web sitesi tasarımı · Shopify mağaza yönetimi · Ürün yükleme ve SEO

Değişen bir şey varsa söyleyin; görsel `ayarlar/hikaye-plani-cumartesi.json` üzerinden hemen güncellenir.

---

## HAZIR OLANLAR

- **2. hikâye · `2-video.mp4` (9,4 sn):**
  - **Seslendirme:** Harrison okuyor: "Bu sonuçlar tesadüf değil. Üç adım var. Doğru kitle. Güçlü ilk üç saniye. Her hafta ölç ve düzelt."
  - **Ekran:** Adımlar sırayla beliriyor. Sonda "Devamı sonraki hikâyede" yazısı çıkıyor.
  - **Ses:** Müzik yok. -14 LUFS.
  - **Not:** Seslendirme yapay zekâyla üretildi. Instagram'da yapay zekâ etiketi seçeneği çıkarsa açın.
- **3. hikâye · `3-yazili.jpg`:**
  - **Başlık ve adımlar:** "İzlenmeyi müşteriye çeviren 3 adım" başlığı altında üç adım ve kısa açıklamaları.
  - **Bağlantı:** Altta 19:20'deki paket hikâyesine çağrı var.
- **4. hikâye · `4-paketler.jpg`:** 4 paket ve "Fiyatları öğrenmek için DM'den “PAKET” yaz" çağrısı.
- **Paylaşılacak sürümler (mavi zemin):** `3-yazili-mavi.jpg` ve `4-paketler-mavi.jpg`.
  - **Zemin:** IVEX tanıtım videosunun mavi ışıklı karesi, yarı saydam cam kartların arkasında.
  - **Kullanım:** Doğrudan hikâye olarak paylaşılır. Yeşil zeminli JPG'ler yedek olarak duruyor.
- **Şeffaf zeminli sürümler:** `3-yazili-seffaf.png` ve `4-paketler-seffaf.png`.
  - **Görünüm:** Arka plan tamamen şeffaf. Yazılar yarı saydam koyu yeşil cam kartların üstünde, bu yüzden her fotoğraf ya da videonun üstünde okunur.
  - **Kullanım:** PNG'yi CapCut ya da Canva'da istediğiniz fotoğrafın veya videonun üstüne koyup hikâye olarak dışa aktarın. Örneğin ofis, çekim anı ya da ekip görüntüsü kullanılabilir.
  - **Dikkat:** PNG'yi Instagram'a doğrudan yüklerseniz şeffaf kısımlar düz renk görünebilir.

---

## Paylaşım akışı

| Saat | Ne paylaşılır | Uygulamada eklenecek |
|---|---|---|
| 18:00 | `1-istatistik.jpg` | – |
| 18:08 | `2-video.mp4` | – |
| 18:16 | `3-yazili-mavi.jpg` | – |
| 19:20 | `4-paketler-mavi.jpg` | – |
| 20:00 | Selfie video | **Anket** etiketi, alt üçte bire |

- **İlk 20 dakika:** İlk üç hikâye bu süre içinde gider. Hikâyeler arka arkaya izlenir, merak zinciri kopmaz.
- **Öne çıkanlar:** 4. hikâyeyi (paketler) profilde "Paketler" adlı bir öne çıkanlara ekleyin.

## DM hazır yanıtları

**"PAKET" yazanlara:**
```
Merhaba, ilgin için teşekkürler! 🙌 Sana en uygun paketi önerebilmemiz için 3 kısa soru:
1) İşletmenin adı ve sektörü?
2) Şu an en çok neye ihtiyacın var: sayfa yönetimi, reklam, çekim ve kurgu ya da web sitesi?
3) Aylık reklam bütçen var mı, yaklaşık ne kadar?
Cevaplarına göre paket içeriği ve fiyatla hemen dönüyoruz.
```

**Ankette "İzlenme var, satış yok" diyenlere:**
```
Merhaba! Ankette "izlenme var, satış yok" demişsin. 👀 Bu çoğu zaman içeriklerdeki satış çağrısından ve profil düzeninden kaynaklanıyor.
İstersen sayfana kısa bir göz atıp 3 öneri gönderelim. Sayfanın adı ne?
```

**Ankette "Ne izlenme ne satış" diyenlere:**
```
Merhaba! Ankete cevap verdiğin için teşekkürler. 🙌 Bu durum genelde ilk 3 saniyeden ve paylaşım düzeninden kaynaklanıyor.
İstersen sayfana kısa bir göz atıp nereden başlaman gerektiğini söyleyelim. Sayfanın adı ne?
```

**Ertesi gün:** Anketin gerçek sonucunu hikâyede paylaşın. Örneğin "Ankete katılanların çoğu izlenme alıp satış yapamadığını söyledi; bu hafta bunu konuşuyoruz." Bu, yeni bir içerik serisinin başlangıcı olabilir.

---

## Dosyalar ve yeniden üretmek

| Dosya | Ne için |
|---|---|
| `1-istatistik-ORNEK.jpg` | Yerleşim örneği. **Paylaşılmaz.** |
| `2-video.mp4` | 2. hikâye |
| `3-yazili.jpg` | 3. hikâye |
| `4-paketler.jpg` | 4. hikâye |
| `3-yazili-mavi.jpg`, `4-paketler-mavi.jpg` | **Paylaşılacak sürüm:** mavi ışıklı zemin, cam kartlar |
| `3-yazili-seffaf.png`, `4-paketler-seffaf.png` | Aynı hikâyeler, şeffaf zeminli; başka fotoğraf ya da video üstüne koymak için |
| `5-selfie-yerlesim-rehberi.jpg` | Çekim rehberi. Paylaşılmaz. |
| `5-selfie-okuma-karti.jpg` | Okuma kartı. Paylaşılmaz. |

```
python3 ivex-icerik/uretim/hikaye_plani.py          # hepsi
python3 ivex-icerik/uretim/hikaye_plani.py 3 4      # yalnızca seçilenler
```

- **Metinler:** `ivex-icerik/ayarlar/hikaye-plani-cumartesi.json`
- **Seslendirme:** `ivex-icerik/kaynak/seslendirme/harrison-hikaye-plani/2-video.mp3`
