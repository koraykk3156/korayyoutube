---
name: yt-package
description: >-
  Bir YouTube videosunun başlığını ve küçük resmini tek bir ikili olarak
  yazar ve yayından önce kesilme, tekrar ve belirsizlik açısından denetler.
  "Başlık fikirleri", "buna ne ad vereyim", "küçük resim yazısı",
  "tıklanma oranım düşük", paketleme ya da mevcut bir videoyu yeniden
  adlandırma isteklerinde kullan. Also for "title ideas", "my CTR is bad".
---

# yt-package

Başlık ve küçük resim TEK bir bütündür. Ayrı ayrı yazılmaları, paketlemenin çoğunlukla başarısız
olmasının nedenidir: küçük resim başlığı tekrarlar ve tıklanma yüzeyinin yarısı aynı şeyi iki kez
söyler.

```bash
python3 title.py --title "..." --thumb "YAPAY ZEKA YÖNETTİ"
python3 title.py titles.txt            # her satıra bir başlık, sıralı
```

## Yazmadan önce

1. Kullanıcının `voice.md` dosyasını bul ve oku: Claude Code'da `~/.claude/youtube/voice.md`,
   Claude.ai'de sohbete ya da projeye eklenmiş `voice.md`. Bu, kullanıcının ses profili: kamerada
   nasıl konuştuğu, asla kullanmadığı kelimeler, kime konuştuğu, neyi iddia etmeyeceği, izleyiciye
   "sen" mi "siz" mi dediği. Dosya yoksa kullanıcıdan **kendi videolarından üçünü** iste, onları
   oku ya da yazıya dök, üslubu çıkar ve dosyayı yaz. Claude Code'da onu o konuma kaydet;
   Claude.ai'de kullanıcıya ver ve projesine eklemesini söyle, böylece sonraki sohbetler de okur. Yanlış üslupta yazılmış bir senaryo hiç senaryo
   olmamasından kötüdür, çünkü kullanıcı onu yüksek sesle okumak zorunda.
2. Asla bir sayı, sonuç ya da kaynak uydurma. Bir rakam metni güçlendirecekse ve elinde yoksa,
   kullanıcıdan iste ya da cümleyi rakamsız yaz.
3. Kullanıcının içeriği Türkçeyse her şeyi Türkçe yaz. Paketteki araçlar Türkçe metni kendiliğinden
   tanır ve Türkçe kelime listeleriyle çalışır.

## Aracın uyguladığı kurallar ve nedenleri

- Masaüstü aramada başlık **60 karakterde**, mobil ana sayfada **40 karakterde** kesilir. İkisi de
  raporlanır çünkü farklı şekilde bozulurlar: masaüstü kesimi sonu kaybettirir, mobil kesim konuyu
  kaybettirebilir.
- **Küçük resim başlığı tekrarlamamalı.** Farklı kelimeler, aynı vaat. Türkçede ek almış hâller de
  aynı kelime sayılır: başlıktaki "Kanalını" ile küçük resimdeki "KANAL" tekrardır.
- **Küçük resimde en fazla üç kelime.** Akış boyutunda dördüncü kelime gri bir lekedir.
- **Bir sayı, bir isim ya da bir tarih**, elindeki her sıfattan iyidir. "İnanılmaz", "efsane",
  "sırrı" gibi kelimeler araç tarafından işaretlenir.
- **İki tamamen büyük harfli kelime** sınırdır; fazlası başlığı spam gibi gösterir.

## On yaz, ikisini tut

On başlık üret, hepsini `title.py` aracından geçir, en iyi üçünü puanları ve her birinin somut
sorunuyla kullanıcıya göster. Kazanan için küçük resim tarifini yaz: yüz ifadesi, kadraj, üç kelime
ve akış boyutunda kontrastı korumak için arka planın ne yapması gerektiği.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
