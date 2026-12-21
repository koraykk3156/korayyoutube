---
name: yt-edit
description: >-
  Ham bir çekimin dökümünü kesim listesine çevirir: ölü boşluklar, dolgu
  sözler ve tekrar çekimler, zaman koduyla. "Bunu kurgula", "boşlukları
  kes", "videoyu sıkılaştır", "çok uzattım" gibi isteklerde ya da bir
  dökümden görüntü kısaltma isteklerinde kullan. Also for "edit this",
  "cut the dead space".
---

# yt-edit

Zaman damgalı bir dökümden kesim listesi. Kesimleri yazdırır. Uygulayan kullanıcıdır.

```bash
python3 deadair.py transcript.srt              # srt, vtt ya da whisper json
python3 deadair.py transcript.srt --floor 0.35 --json
```

Henüz döküm yok mu? İste ya da önce bir tane üret: `whisper`, `faster-whisper` ya da liste dışı
bir yüklemede YouTube'un oluşturduğu altyazı kanalı işe yarar. Zamanlamaları tahmin etme.

## Ne bulur

- **DEAD**: eşikten uzun boşluklar, iki taraf da bir nefes payı tutsun diye ORTADAN kırpılır.
  Konuşmaya yapışık kesmek, sıkılaştırılmış bir çekimin nefes nefese duyulmasının nedenidir.
- **FILLER**: yalnızca dolgu sözden oluşan satırlar. İngilizcede "um", "so yeah", "basically";
  Türkçede "ııı", "eee", "yani", "şey", "işte", "hani" gibi.
- **REPEAT**: yeniden başlanmış bir cümle. Bir önceki satırla değil, gerçekten konuşma olan son
  satırla karşılaştırılır, çünkü tekrar çekimlerin çoğunda iki deneme arasında bir "ııı" vardır.

## Ne yapmaz

Medyaya dokunmaz. B-roll hakkında bir fikri yoktur. Rapordaki %40'lık kesim, KONUŞMANIN %40'ıdır;
videoda uzun ve sessiz bir demo varsa bu sayı yanlıştır. En alttaki süreye güvenmeden önce raporu
görüntüyle karşılaştır.

Tek başına "evet", "tamam" ya da "şimdi" içeren satırlar dolgu sayılır. Bunlar bazen gerçek bir
cevaptır; kesim listesini kullanıcıya verirken bunlara ayrıca dikkat çek.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
