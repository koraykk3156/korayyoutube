---
name: yt-script
description: >-
  Ham bir fikirden YouTube video senaryosu yazar: 21 kalıptan kanca
  seçenekleri, puanlanmış, ardından izleyici tutma noktaları işaretlenmiş
  tam konuşma metni. Kullanıcı bir video senaryosu, bir kanca, bir açılış
  cümlesi, "ne söyleyeyim", "sıradaki videomu yaz" istediğinde ya da
  çekime girmek üzereyken ilk on beş saniyesi hazır değilken kullan. Also
  for "write my script", "hook".
---

# yt-script

Bir fikri, birinin sonuna kadar izlediği bir senaryoya çevirir.

Bu klasörde iki araç var ve ikisi de gerçekten çalışıyor. Onları kullan. Kancayı gözle değerlendirme.

```bash
python3 hookscore.py hooks.txt              # kanca seçeneklerini sırala
python3 hookscore.py --hook "tek satır"     # tek bir kancayı puanla
```

`hookscore.py` Türkçe kancaları kendiliğinden tanır ve Türkçe listelerle puanlar. Ağırlıklar
İngilizce kancalarla ayarlandı; Türkçe puanları mutlak bir eşik olarak değil, taslakları birbiriyle
kıyaslamak için kullan.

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

## Yapı

**İlk 15 saniye işin tamamıdır.** Üç şey yapar, yoksa video izleyici kaybeder: başlığın vaat ettiği
tıklamayı doğrular, izleyicinin kapatamayacağı bir soru açar ve karşılığın var olduğunu kanıtlar.

1. **Kanca.** [21 kalıba](hooks.json) göre BEŞ tane yaz, `hookscore.py` aracından geçir, en iyi
   ikisini tut ve ikisini de puanlarıyla kullanıcıya göster. Asla tek bir kanca teslim etme. Türkçe
   bir kanca için ideal uzunluk 7 ile 18 kelime arasıdır.
2. **Dönüş** (0:15-0:45). Videonun ne yapacağını tek cümleyle söyle ve yapmaya başla. Kanal intro'su
   yok, "başlamadan önce" yok, abone ol çağrısı yok. Bunlar 0:30 uçurumunun en yaygın tek
   nedenidir.
3. **Gövde.** Her bölümde tek fikir. Her bölümü yalnızca ne söylendiğiyle değil, EKRANDA ne olduğuyla
   işaretle; bakacak bir şey olmayan konuşan kafa bir podcast'tir.
4. **Karşılık.** Kancanın vaat ettiğini açıkça teslim et ve teslim ettiğini söyle: "işte prompt bu,
   açıklamada".
5. **Kapanış.** Tek bir çağrı. Üç değil.

## Ne teslim edilir

- puanlanmış panelleriyle en iyi iki kanca
- bölüm bölüm, her bölümde `[EKRANDA: ...]` notu olan senaryo
- dakikada 150 kelimeye göre süre tahmini (Türkçede kelimeler daha uzun olduğu için gerçek süre
  biraz daha uzun çıkabilir; kullanıcının kendi hızını biliyorsan onu kullan)
- kazanan kancanın hangi kalıbı kullandığını ve bu fikre neden uyduğunu söyleyen tek satır

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
