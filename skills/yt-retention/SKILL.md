---
name: yt-retention
description: >-
  Bir YouTube Studio izleyici tutma dışa aktarımını okur, izleyicilerin
  gerçekte nerede ayrıldığını bulur ve neyin değişeceğini söyler. "İnsanlar
  neden izlemeyi bırakıyor", "izleyici tutmam kötü", yapıştırılmış bir
  izleyici tutma grafiği ya da CSV, "temposunu düzelt" gibi isteklerde
  kullan. Also for "my retention is bad".
---

# yt-retention

İzleyici tutma grafiği, YouTube'un verdiği tek dürüst geri bildirimdir. Neredeyse kimse onu dışa
aktarmaz.

```bash
python3 retention.py retention.csv --duration 600
python3 retention.py retention.csv --transcript transcript.srt
```

Dosyayı almak için: Studio -> bir video -> Analiz -> Etkileşim -> izleyici tutma grafiği -> indirme
simgesi -> "İzleyiciyi elde tutma". Menü adları Studio'nun diline göre değişebilir. Türkçe arayüzün
virgüllü ondalıkları ("45,3") doğru okunur.

## Üç farklı sorun

- **HOOK LEAK** (açılış kaybı): ilk 30 saniyede kaybedilenler. %25'in altı sağlıklıdır. Her zaman
  önce bu düzeltilir ve sorun her zaman senaryonun ilk on beş saniyesindedir, asla kurguda değil.
- **CLIFFS** (uçurumlar): tek ve dik düşüşler. Bir uçurum bir andır: haber verilmeden yapılan bir
  konu değişikliği, bir sponsor okuması, uzun bir hazırlık. `--transcript` ile araç o anda ne
  söylendiğini yazdırır; raporu ilginç olmaktan çıkarıp uygulanabilir yapan budur.
- **SLIDE** (kayma): ortadaki sürekli kan kaybı. Düz bir kayma tempo sorunudur. Çözüm yeniden yazmak
  değil, kesmektir.

## Ne teslim edilir

En büyük tek kaybı adlandır ve onun için tek bir değişiklik öner. Beş maddelik bir liste değil.
Sonra, yalnızca istenirse, gerisini. Açılış kaybı sağlıklı ve kayma düzse videonun iyi olduğunu ve
sorunun paketlemede olduğunu söyle; kullanıcıyı `/yt-package` skill'ine yönlendir.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
