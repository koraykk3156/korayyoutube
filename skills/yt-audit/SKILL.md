---
name: yt-audit
description: >-
  Bir YouTube kanalını uçtan uca denetler: paketleme, düzen, ilk on beş
  saniye ve önce neyin düzeltileceği. "Kanalımı denetle", "kanalım neden
  büyümüyor", "videolarımı incele" gibi isteklerde ya da bir kanal
  bağlantısı yapıştırıldığında kullan. Also for "audit my channel".
---

# yt-audit

Yirmi sorun sıralayan bir denetim, asıl önemli olandan kaçmanın bir yoludur. Bu denetim TEK bir
düzeltmeyle biter.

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

## Neye, hangi sırayla bakılır

1. **Son on başlık, bir bütün olarak.** Kanal sayfasının gösterdiği gibi alt alta oku. Farklı şeyler
   mi vaat ediyorlar? Hepsini `../yt-package/title.py` aracından geçir. Her başlığın aynı kalıpta
   olduğu bir kanalın sorunu başlık değil, formattır.
2. **Küçük resimler, akış boyutunda.** Küçült. Ne okunabilir kalıyor? Üçü o boyutta okunmuyorsa
   düzeltilecek şey odur ve şimdilik başka hiçbir şey önemli değildir.
3. **Son üç videonun ilk on beş saniyesi.** Yazıya dök ve `../yt-script/hookscore.py` ile puanla.
   Kanalların çoğu izleyiciyi burada kaybeder.
4. **Yükleme ritmi.** Sıklık değil, DÜZEN. Bir haftada altı video atıp sonra bir ay hiçbir şey
   atmamak, sonsuza dek iki haftada bir video atmaktan kötüdür.
5. **İzleyici tutma eğrisi**, kullanıcı dışa aktarabiliyorsa. `/yt-retention`.

## Ne teslim edilir

- En büyük tek düzeltme, adıyla, bu hafta ne yapılacağıyla birlikte.
- Zaten işe yarayan üç şey, bozulmasınlar diye. Somut ol; "enerjin çok iyi" bir gözlem değildir.
- Henüz YAPILMAMASI gereken şey ve nedeni.

Bir denetime asla inanmadığın bir övgüyle başlama ve asla yirmi maddelik bir listeyle bitirme.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
