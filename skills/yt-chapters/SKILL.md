---
name: yt-chapters
description: >-
  Bir dökümden YouTube bölümleri yazar ve gerçekten görünmeleri için
  YouTube'un kendi kurallarına göre doğrular. "Bölüm ekle", "zaman damgası",
  "videoyu kısımlara ayır" gibi isteklerde kullan. Also for "add chapters",
  "timestamps".
---

# yt-chapters

```bash
python3 chapters.py transcript.srt --target 8
```

## Kurallar, ve isteğe bağlı değiller

Bunlardan birine uymayan bir bölüm listesi sessizce bölüme dönüşmez; blok açıklamada hiçbir işe
yaramadan durur:

- İlk satır **00:00** olmalı.
- **En az üç** bölüm olmalı.
- Her bölüm **en az 10 saniye** sürmeli.

Araç üçünü de kontrol eder ve geçersiz bir listeyi yapıştırmana izin vermek yerine sana söyler.

## Her satırı yeniden adlandır

`chapters.py` SINIRLARI iyi bulur: gerçekten verdiğin duraksamaları, iki yanındaki kelime
dağarcığının ne kadar değiştiğine göre puanlar. Ürettiği başlıklar konu kelimeleridir ve birer
taslaktır. "Küçük Resim Başlık Paketleme" adlı bir bölüm yer tutucudur. Her birini o kısmın vaadi
olarak, kullanıcının üslubuyla, üç ila beş kelimeyle yeniden yaz.

Bölümler aynı zamanda bir izleyici tutma teşhisidir: bir kısım beş kelimeyle adlandırılamıyorsa ya
iki ayrı kısımdır ya da dolgudur.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
