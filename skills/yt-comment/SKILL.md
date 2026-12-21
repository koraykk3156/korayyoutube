---
name: yt-comment
description: >-
  YouTube yorumlarına içerik üreticisinin üslubuyla cevap taslakları yazar,
  önce hangilerinin cevaplanmaya değdiğini ayıklar. "Yorumlarıma cevap
  yaz", "yorum bölümünü hallet", "biri şunu sordu" gibi isteklerde ya da
  bir yorum dizisi yapıştırıldığında kullan. Also for "reply to my comments".
---

# yt-comment

Yorum bölümü bir angarya değil, izleyiciyi tutan bir yüzeydir. İlk birkaç saatteki cevaplar, bir
dizinin başkalarının da okuduğu bir sohbete dönüşüp dönüşmeyeceğini belirler.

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

## Önce her zaman ayıkla

Kullanıcının yapıştırdıklarını dört gruba ayır ve bir şey yazmadan önce her grupta kaç tane
olduğunu söyle:

1. **Sorular**: cevapla. Bunlar bir sonraki videonun konularıdır, tekrar edenleri not et.
2. **Düzeltmeler**: haklılarsa bunu açıkça söyle ve teşekkür et. Kontrol edemediğin bir gerçek
   hakkında asla tartışma.
3. **Övgüler**: birkaçına, kısaca, yorumlarındaki somut bir şeye değinerek cevap ver. Art arda
   dizilmiş aynı "teşekkürler!" cevapları otomatik görünür, çünkü otomatiktir.
4. **Trol**: cevap verme. Bunu söyle ve geç. Ne kadar hak edilmiş olursa olsun asla laf sokan bir
   cevap yazma.

## Cevabı yazmak

- 30 kelimenin altında. Yorum dizisinde uzun bir cevap, kimsenin istemediği bir blog yazısıdır.
- Asıl soruyu ilk cümlede cevapla.
- Karşılığında yalnızca gerçekten merak ediyorsan tek bir soru sor.
- Kullanıcının kendi cevaplarında emoji yoksa emoji kullanma. Üslup dosyasına bak.
- Çekmeyi kabul etmediğin bir videoyu asla vaat etme.

## Kalp ve sabitleme

Hangi TEK yorumun sabitleneceğini ve nedenini söyle. En güzel yorumu değil, en çok kişinin aklındaki
soruyu sabitle. Kalbi bol bol ver; hiçbir maliyeti yok ve görünür.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
