# YouTube agent skill (Türkçe)

> Jake Schincariol'un [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill)
> paketinin Türkçe uyarlamasıdır (MIT). Skill'ler ve `voice.md` Türkçeye çevrildi; altı araç Türkçe
> metni tanıyor. Ayrıntılar aşağıdaki "Türkçe desteği" bölümünde.

Bir YouTube kanalını yürüten on bir Claude skill'i. Ücretsiz, MIT lisanslı; kayıt yok, API anahtarı
yok, bağlanacak hiçbir şey yok.

Biri senaryonuzu 21 kanca kalıbından yazar ve bir çekimi boşa harcamadan önce kancayı puanlar. Biri
başlığı ve küçük resmi tek bir ikili olarak denetler, çünkü ayrı ayrı yazılmaları tıklanma
yüzeyinizin yarısının aynı şeyi iki kez söylemesinin nedenidir. Biri izleyici tutma dışa aktarımınızı
okur ve insanların tam olarak hangi saniyede ayrıldığını, o sırada ne söylediğinizi söyler. Biri bir
dökümü kesim listesine çevirir. Biri uzun bir videonun içinde zaten saklı olan Shorts'ları bulur.
Biri de nişinizde neyin işe yaradığını bulur ve onu kanalın büyüklüğüne göre değil, her videonun
kendi kanalını ne kadar geçtiğine göre sıralar.

**Siz yayınlamadan hiçbir şey yayınlanmaz.** Bu skill'ler yazar. Yükleyen sizsiniz.

## Kurulum

Bunu Claude'a yapıştırın:

```
https://github.com/koraykk3156/korayyoutube

Bu skill'i kur, sonra /yt-script'in çalıştığını doğrula.
```

Ya da kendiniz yapın, Claude Code'da:

```bash
git clone https://github.com/koraykk3156/korayyoutube.git
cp -r korayyoutube/skills/yt-* ~/.claude/skills/
```

Ya da eklenti olarak:

```
/plugin marketplace add koraykk3156/korayyoutube
/plugin install youtube-agent
```

Genel değil de projeye özel kurmak için aynı klasörleri deponuzun `.claude/skills/` klasörüne
kopyalayın.

### Claude.ai'de (web, masaüstü ve mobil uygulama)

Claude.ai skill'leri tek tek ZIP olarak yükler. Her skill için, ihtiyaç duyduğu ortak dosyaları kendi
içinde taşıyan hazır bir ZIP [`dist/claude-ai/`](dist/claude-ai/) klasöründe:

1. Claude.ai ayarlarında kod çalıştırmanın (code execution) açık olduğundan emin olun. Python
   araçları onunla çalışır.
2. Ayarlardaki Skills bölümünden her ZIP'i ayrı ayrı yükleyin. On birinin hepsini yüklemeniz
   gerekmez; yalnızca kullanacaklarınızı seçebilirsiniz.
3. `voice.md` dosyanızı doldurup bir Claude.ai projesine ekleyin ve YouTube sohbetlerinizi o projede
   açın. Skill'ler onu orada arar.

Depoda bir skill'i değiştirirseniz ZIP'leri yeniden üretin:

```bash
python3 scripts/build_claude_ai.py
```

Betik ortak dosyaları (`lang.py`, `hooks.json`, `deadair.py`, `hookscore.py`, `title.py`) gereken her
ZIP'e kopyalar ve SKILL.md içindeki `../yt-*/` yollarını yerel kopyaya çevirir. Kaynak tek kopya
olarak `skills/` altında kalır.

Skill yükleyemiyor musunuz? Herhangi bir `SKILL.md` dosyasını bir sohbetin en başına yapıştırın, bir
mod olarak çalışır. Altı Python aracını kaybedersiniz; bu, `/yt-script`, `/yt-retention` ve
`/yt-edit` için işin büyük kısmı demek, ama geri kalanı çalışır.

Sonra on dakikanızı [`templates/voice.md`](templates/voice.md) dosyasına ayırın. Onu
`~/.claude/youtube/voice.md` konumuna kopyalayıp doldurun ya da Claude'a kendi videolarınızdan üçünü
gönderip "voice.md dosyamı bunlardan yaz" deyin. Her skill o dosyayı okur. Burada her yerden daha
önemlidir, çünkü kelimeleri yüksek sesle söylemek zorundasınız.

## On bir skill

| komut | ne yapar |
| --- | --- |
| `/yt-script` | Bir fikri senaryoya çevirir. [21 kalıptan](skills/yt-script/hooks.json) beş kanca, puanlanmış; ardından izleyici tutma noktaları işaretlenmiş konuşma metni. |
| `/yt-package` | Başlık ve küçük resim tek bir ikili olarak; kesilme, tekrar ve belirsizlik açısından denetlenir. |
| `/yt-edit` | Bir dökümü kesim listesine çevirir: ölü boşluklar, dolgu sözler, tekrar çekimler, zaman koduyla. |
| `/yt-comment` | Yorum bölümünü dört gruba ayırır, sonra sizin üslubunuzla cevap yazar. Hangisinin sabitleneceğini söyler. |
| `/yt-plan` | Gerçekten ayırabildiğiniz saatlere sığan bir hafta. Bir ana video, bir kolay video, üç Short. |
| `/yt-viral` | Nişinizde neyin işe yaradığı, her kanalın kendi ortancasının katına göre sıralı. |
| `/yt-retention` | İzleyici tutma dışa aktarımınızı doğru okur: açılış kaybı, uçurumlar, kayma ve neyin değişeceği. |
| `/yt-shorts` | Uzun bir videonun içinde zaten var olan Shorts'lar, her biri için yeni yazılmış bir ilk cümleyle. |
| `/yt-seo` | Açıklama, gerçekten işe yarayan etiketler ve videonun kazanması gereken üç arama sorgusu. |
| `/yt-chapters` | Bir dökümden bölümler, görünmeleri için YouTube'un kendi kurallarına göre doğrulanmış. |
| `/yt-audit` | Kanalın tamamı; yirmi düzeltme yerine TEK bir düzeltmeyle biter. |

## Altı araç

Hepsi ek kütüphane gerektirmeden temiz bir Python 3 üzerinde çalışır. Skill'leri sadece prompt
olmaktan çıkaran onlardır.

```bash
python3 skills/yt-script/hookscore.py --hook "tek satır"       # 5 özellikli kanca paneli
python3 skills/yt-package/title.py --title "..." --thumb "..." # başlık + küçük resim denetimi
python3 skills/yt-edit/deadair.py transcript.srt               # kesim listesi
python3 skills/yt-chapters/chapters.py transcript.srt          # doğrulanmış bölümler
python3 skills/yt-retention/retention.py retention.csv         # nerede ayrıldılar ve neden
python3 skills/yt-viral/swipe.py collected.json --min 2.0      # kendi kanalının katına göre öne çıkanlar
```

## Türkçe desteği

Altı araç Türkçe metni kendiliğinden tanır ve Türkçe kelime listelerine geçer: dolgu sözler ("ııı",
"yani", "şey"), abartılı kelimeler, izleyiciye hitap ("-sınız", "-yorsun", "-meyin" gibi ekler
dahil), risk ve merak kelimeleri, dolgu kelimeler ve `hooks.json` içindeki 21 kalıbın her biri için
bir `match_tr` kalıp seti. Eşleştirme Türkçe harfler sadeleştirilerek yapılır; bu yüzden Türkçe
karakterlerle ya da karaktersiz yazılmış metin aynı sonucu verir. İngilizce çıktı değişmedi. Ortak
yardımcı kod `skills/yt-script/lang.py` dosyasındadır; diğer klasörlerden herhangi birini kurduğunuzda
o klasörü de kurun.

Kanca puanlama ağırlıkları İngilizce kancalarla ayarlandı ve Türkçe kancalarla yeniden ayarlanmadı.
Türkçe bir puanı mutlak bir eşik olarak değil, kendi taslaklarınız arasında bir karşılaştırma olarak
okuyun.

## İnce ayrıntılar

Çoğu paketin atladığı kısım.

**Yayınlamaz.** YouTube Data API, kendi OAuth yetkinizle buna izin verirdi; bu da bu paketi, paylaşımın
hiç mümkün olmadığı LinkedIn ve Instagram paketlerinden ayırır. Yine de burada yapılmadı: her skill
kopyalayacağınız bir blokla ve bir soruyla biter: yayınlayalım mı, değiştirelim mi? Kanalınızı
gözetimsiz yönettiğini iddia eden her şeyi bu ayrımı akılda tutarak okuyun.

**`hookscore.py` bir tahmin aracı değil, bir sezgisel kuraldır.** Panel, 74 gerçek kısa video kancasına
göre kuruldu ve ayarlandı (otomatik altyazıların ilk 15 saniyesi; beş kanalda izlenmeye göre en iyi 8
ve en kötü 8). Bilerek kötü yazılmış kancaları gerçeklerinden iyi ayırır. Bir içerik üreticisinin
tutan videolarını tutmayanlarından neredeyse hiç ayıramaz. Düşük bir puan tekrar bakmak için bir
nedendir; yüksek bir puan bir vaat değildir.

**Kalıp sınıflandırıcısı sonuçla değil, kelimelerle ilgilidir.** `/yt-viral` bir başlığın The
Statistic kalıbını kullandığını söylediğinde bu, gördüğünüz başlık hakkında bir yargıdır; videonun
izlenmelerini neden aldığı hakkında bir iddia değildir.

**`/yt-viral` okur, kazımaz.** Yalnızca herkese açık listeler. Asla sizin adınıza oturum açmaz ve asla
hesap bilgilerinize dokunmaz.

**Etiketler pek önemli değildir** ve bu paket size bir etiket üreticisi satmak yerine bunu açıkça
söyler.

**Hiçbir şey sayı uydurmaz.** Bir skill'in elinde olmayan bir rakama ihtiyacı varsa onu sizden ister ya
da cümleyi rakamsız yazar.

## Lisans

MIT. Kullanın, değiştirin, yayınlayın. Orijinal telif notu [`LICENSE`](LICENSE) dosyasında korunmuştur.
