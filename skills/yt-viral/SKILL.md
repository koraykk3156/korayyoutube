---
name: yt-viral
description: >-
  Kullanıcının nişinde YouTube'da gerçekte neyin işe yaradığını bulur,
  her videonun kendi kanalını ne kadar geçtiğine göre sıralar ve kalıbı
  adlandırır. "Şu an ne tutuyor", "nişimdeki viral videoları bul", "bu
  neden patladı", rakip araştırması ya da ilham dosyası isteklerinde kullan.
  Also for "what's working right now", "competitor research".
---

# yt-viral

Ham izlenme sayıları fikirleri değil, kanal büyüklüğünü sıralar. Bu skill videoları **her kanalın
kendi ortanca izlenmesinin katı** olarak sıralar; sorunun videoyla ilgili olan tek hâli budur.

```bash
python3 swipe.py collected.json --min 2.0
```

## Girdiyi toplamak

Kanal başına **en az dört video** gerekir, yoksa ortancanın bir anlamı yoktur; araç o kanalı atlar
ve atladığını söyler. Videoları kullanıcının tercih ettiği şekilde topla: bir kanal bağlantısına
karşı `yt-dlp --flat-playlist -J` en hızlısıdır, herkese açık sayfa da olur, elle yazılmış bir liste
de.

```json
[{"channel":"...","title":"...","views":412000,"url":"...","duration":613}]
```

**Oku, kazıma.** Yalnızca herkese açık listeler; asla oturum açılmış bir oturum, asla kullanıcının
kendi hesap bilgileri.

## Çıktıyı okumak

Kat, asıl sinyaldir. Kalıp satırı, [21 kalıba](../yt-script/hooks.json) göre BAŞLIK hakkında
verilmiş bir yargıdır; Türkçe başlıklar da kalıpların Türkçe eşleşmeleriyle sınıflandırılır. Bu,
videonun neden işe yaradığı hakkında bir iddia değildir ve bunu sunarken söylemelisin. Kalıp adları
araç çıktısında İngilizce görünür (örneğin The Statistic); kullanıcıya Türkçe karşılığıyla aktar.

Ne teslim edilir: katlarıyla en iyi beş video, her birinin kullandığı kalıp ve ortak olan TEK yapısal
özellik. Sonra daha zor satır: kullanıcı bunlardan hangisini bu hafta, kendi üslubuyla, elindekilerle
gerçekten yapabilir.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
