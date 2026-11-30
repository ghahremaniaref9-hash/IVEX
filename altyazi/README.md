# Altyazılar

## strateji-videosu (79 sn)

- `strateji-videosu-altyazi.srt`: CapCut, Premiere, YouTube ve Instagram için altyazı dosyası.
- `strateji-videosu-altyazi.vtt`: web oynatıcıları için aynı altyazı.
- `strateji-videosu-altyazi-metin.txt`: konuşmanın düz metni.

Konuşma Whisper large-v3 ile yazıya döküldü, sonra anlamı bozuk yerler düzeltildi. Kontrol edilmesi gereken yerler:

| Zaman | Altyazıdaki metin | Not |
|---|---|---|
| 0:00 | Para harcamadan önce… | Ses ortadan başlıyor olabilir ("Reklama para harcamadan önce…"). |
| 0:19 ve 0:24 | Doğru kişilere ulaşır, reklamları hedef / doğru kitleye gösterirsin. | Seste iki kez, küçük farkla söyleniyor. |
| 0:46 ve 0:50 | Sonuç olarak (güven oluşturup) takipçilerini gerçek bir müşteriye çevirirsin. | Seste iki kez söyleniyor. |
| 0:59 | Doğru kitleyi tanımak… | İlk kelime net değil. |
| 1:04 | Türkiye'deki ekibimizle, içerik stratejisinden hedef odaklı reklamların uygulanmasına kadar her adımda sizlere eşlik ediyoruz. | En belirsiz cümle; asıl metinle karşılaştırın. |

Düzeltmek için `altyazi_olustur.py` içindeki `SEG` listesinde metni değiştirip çalıştırın:
`python3 altyazi_olustur.py strateji-videosu-altyazi`
Konuşmayı yeniden yazıya dökmek: `HF_HUB_DISABLE_XET=1 python3 konusma_tani.py <ses-dosyasi> transkript.json`
