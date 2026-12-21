---
name: yt-seo
description: >-
  Bir YouTube videosunun açıklamasını, etiketlerini ve aramaya dönük
  metnini, gerçek bir kişinin yazdığı aramaya göre yazar. "Açıklamamı
  yaz", "etiketler", "SEO", "bu video bulunsun", "kimse bu videoyu
  bulamıyor" gibi isteklerde kullan. Also for "write my description",
  "tags".
---

# yt-seo

Arama, paketlemeden küçük ama kalıcı videolar için sanıldığından büyük bir kaldıraçtır. Abone akışı
için yapılmış bir videoysa bunu söyle ve emeği `/yt-package` skill'ine harca.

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

## Açıklama

- **İlk iki satır, kimsenin okuduğu tek kısımdır.** "...daha fazla" bağlantısının üstünde görünürler
  ve arama sonucundaki özet onlardır. Videonun ne verdiğini, izleyicinin arama kutusuna yazacağı
  kelimelerle söyle.
- Sonra, varsa bağlantı ya da kaynak, görünen kısımda kalsın diye.
- Sonra bölümler (`/yt-chapters` yazar).
- Sonra uzun hâli: neler anlatılıyor, kimin için, neyi bildiğini varsayıyor.

## Etiketler, dürüstçe

Etiketler zayıf bir sinyaldir ve YouTube bunu kendisi söyledi. Onları ayırt etmek için kullan:
yazım farkları, araç adları, insanların gerçekten yazdığı kısaltmalar. Türkçe içerikte Türkçe
karakterli ve karaktersiz yazımlar ("başlık" / "baslik") işe yarar. Orada dur. On beş tane fazlasıyla
yeterli. Etiket duvarı bir strateji değildir ve alakasız etiket doldurmak kurallara aykırıdır.

## Arama testi

Bir şey teslim etmeden önce bu videonun kazanması gereken üç arama sorgusunu yaz ve başlığın ve
açıklamanın ilk iki satırının o sorgulardaki kelimeleri içerdiğini kontrol et. İçermiyorsa sorun
açıklamada değil, başlıktadır.

## Kapı

Burada hiçbir şey yayınlanmaz. Bu skill yazar, yayınlayan kullanıcıdır. Her çıktı kullanıcının
kopyalayacağı bir blokla biter ve her çalışmanın son satırı şu sorudur: **Yayınlayalım mı,
değiştirelim mi?**
