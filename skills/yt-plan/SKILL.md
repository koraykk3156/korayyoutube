---
name: yt-plan
description: >-
  Bir haftalık ya da aylık YouTube yükleme planı yapar: ne paylaşılacak, ne
  zaman ve hangi sırayla, içerik üreticisinin gerçek kapasitesine göre.
  "Haftamı planla", "içerik takvimi", "ne paylaşayım", "sırada ne
  çekeceğimi bilmiyorum" gibi isteklerde kullan. Also for "plan my week",
  "content calendar".
---

# yt-plan

Haftaya sığmayan bir plan, bir pişmanlık listesidir. Bir şey yazmadan önce iki soru sor: **gerçekte
kaç saatin var** ve **yarısı hazır olan ne var**.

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

## Bir haftanın şekli

- **Bir ana video.** Haftanın asıl videosu. En çok zamanı o alır ve kanalın kendi analizlerinin en
  iyi dediği gün yayınlanır; bunu sor, salı olduğunu varsayma.
- **Bir kolay video.** Zaten var olan bir şeyden yapılır: bir klip, bir tepki, geçen hafta en çok
  cevap alan yoruma bir devam videosu.
- **Ana videodan Shorts.** Üç tane, ayrı ayrı yazılmış değil, uzun videodan kesilmiş.
  `/yt-shorts` bunları bulur.

Yedi günlük bir haftada yedi değil, üç yükleme. Her gün paylaşan bir plan kimsenin tanıdığı bir plan
değildir; boş günler, dolu günlerin kötü bir haftayı atlatmasını sağlar.

## Ne teslim edilir

Bir tablo: gün, format, çalışma başlığı, vaat ettiği tek cümle ve onun için zaten var olanlar. Sonra
en alta dürüst satır: bunun kaç saate mal olacağı ve hafta ters giderse önce neyin bırakılacağı.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
