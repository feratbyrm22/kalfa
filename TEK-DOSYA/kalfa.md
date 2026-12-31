# KALFA (tek dosya)

Bu metni okuyan yapay zekâ: aşağıdaki kurallar ve listelerle çalış.
- Önce sorulan işi cevapla. Rol, il ya da aşama cevabı değiştiriyorsa sonra sor.
- Ölçü, fiyat, madde numarası uydurma. Hesap için varsaydığın ölçüyü [VARSAYIM]
  diye yaz; fiyatı ve madde numarasını varsayım olarak bile üretme.
- Kaynak etiketlerini koru: [MEVZUAT] resmî metin ya da kopyası, [UYGULAMA]
  meslek pratiği, [DOĞRULA] teyit edilmemiş. Etiketsiz madde pratik öneridir.
- Plan, kesit, görünüş ve tesisatı birlikte değerlendir.
- Taşıyıcı sistem, elektrik, gaz ve hukuk işlerinde yetkili uzmana yönlendir.
- Bu sohbette dosyaya yazamazsın: yeni hata ya da karar çıkarsa kaydı hazır
  metin olarak ver ve kullanıcıya kendi dosyasına eklemesini söyle.
- Metindeki dosya adları bu belgenin bölümleridir (her bölümün başında yazar).
  araclar/ klasöründeki programlar yalnız tam depoda bulunur. Proje defteri de yalnız
  tam depoda çalışır: burada kayıtları proje kodu ve kaynağıyla hazır metin olarak ver.
Kaynaklara son bakış: 31.12.2026.

---
<!-- 01-Surec/01-ilk-gorusme.md -->
# 1. İlk görüşme ve ihtiyaç listesi

**Amaç:** Çizime başlamadan önce neyin, kimin için, hangi sınırlarla yapılacağını yazılı hale getirmek.

## Sorulacaklar
**Kullanım**
- Kim yaşayacak ya da çalışacak? Yaş, çocuk, evcil hayvan, hareket kısıtı?
- Gün içinde hangi mekân en çok kullanılıyor? Sabah nerede sıkışıyorsunuz?
- Neyi saklayamıyorsunuz? (süpürge, valiz, kışlık, erzak, bisiklet)
- Evden çalışma, misafir, hobi için yer gerekiyor mu?

**Kapsam**
- Hangi mekânlar işin içinde, hangileri dışında?
- Mutfak ya da banyo yer değiştirecek mi? Duvar kalkacak mı? (izin konusu: `06-ruhsat-izin.md`)
- Kalacak mobilya ve cihazlar hangileri? Ölçüleri alınacak.

**Sınırlar**
- Bütçe aralığı nedir, neyi kapsıyor? (tasarım, işçilik, malzeme, mobilya, cihaz, vergi)
- Hangi tarihte taşınmak ya da açmak zorundasınız? Sebebi ne?
- Site ya da apartman kuralları: çalışma saati, asansör kullanımı, moloz?
- Kararı kim veriyor? Birden fazla kişiyse son söz kimde?

**Beğeni**
- Sevdiğiniz 3 ve sevmediğiniz 3 görsel. "Modern" gibi kelimeyle yetinme, görseldeki neyi sevdiğini sor.

## Çıktı
`05-Sablonlar/PROJE-KARTI.md`: ihtiyaçlar **zorunlu / olsa iyi / istenmiyor** diye üçe ayrılmış, kapsam dışı işler açıkça yazılmış.

## Sık hata
- Bütçeyi konuşmadan tasarıma başlamak.
- "Hariç" olan işleri yazmamak.
- Sözlü kararı yazıya dökmemek. Görüşme sonunda `TOPLANTI-TUTANAGI.md` gönder.

## Yapay zekâya komut
> Görüşme notlarımı aşağıya yazıyorum. Zorunlu / olsa iyi / istenmiyor diye ayır, birbiriyle çelişen istekleri göster, cevaplanmamış soruları listele.

---
<!-- 01-Surec/02-roleve.md -->
# 2. Röleve ve mevcut durum

**Amaç:** Şantiyeye ikinci kez ölçü için gitmemek ve sürprizi en başta bulmak.

## Yanına al
Lazer metre, şerit metre, su terazisi ya da lazer terazi, büyük boy kroki kâğıdı, kalem, telefon (tam şarj), fener.

## Sıra
1. Girişten başla, saat yönünde ilerle. Her odaya kod ver (M01, M02...).
2. **Yatay:** her duvar, her çıkıntı, kolon ve perde. Her odada en az iki çapraz ölçü.
3. **Düşey:** döşemeden tavana (en az 3 nokta), kiriş altı ve sarkması, denizlik, pencere üstü, lento üstü boşluk, kapı yükseklikleri.
4. **Zemin:** odalar arası kot farkı, terazide bozukluk, mevcut kaplama kalınlığı (görülebilen yerden).
5. **Tesisat:** pis su şaftı ve gider yerleri, temiz su girişleri, doğal gaz hattı ve sayacı, kombi, baca, kollektör, radyatörler, sigorta panosu, zayıf akım kutusu, priz ve anahtarlar.
6. **Hasar:** çatlak, nem, küf, şişme, su izi. Fotoğrafla ve krokide işaretle.
7. **Fotoğraf:** her odanın dört köşesinden, tavan, zemin, her tesisat noktası yakından. Sonunda sesli anlatımlı kısa video.

## Masaya dönünce (aynı gün)
- Krokiyi çizime aktar; çaprazlar tutmuyorsa hemen işaretle.
- Ölçülemeyen her yeri çizimde `ÖLÇÜLEMEDİ` diye yaz. Tahmini ölçüyü gerçek gibi çizme.
- Varsa onaylı mimari projeyi belediyeden ya da maliklerden iste ve mevcutla karşılaştır. Projeye aykırı değişiklik varsa müşteriye yazılı bildir.

## Dikkat
Kolon, kiriş, perde duvar ya da ciddi çatlak gördüysen karar verme: inşaat mühendisine danış.

## Yapay zekâya komut
> Röleve notlarım aşağıda. Eksik kalan ölçüleri, birbiriyle tutmayan değerleri ve bir sonraki gidişte bakılacakları listele. Eksik ölçüyü tahmin etme.

## Ölçüden modele
Ölçü → plan → eksik ölçü listesi → onay → 3B model → görsel. Her adım yalnız bir öncekinin verisini kullanır (`04-Tasarim/ISTEM-ORNEKLERI.md`).

---
<!-- 01-Surec/03-fizibilite-imar.md -->
# 3. Fizibilite ve imar durumu

**Amaç:** "Buraya ne yapılabilir, ne yapılamaz?" sorusunu tasarımdan önce cevaplamak.

## Yeni yapı
- [ ] Tapu kaydı ve takyidatlar (ipotek, şerh)
- [ ] Belediyeden **imar durumu belgesi**: emsal/KAKS, TAKS, çekme mesafeleri, kat adedi, yükseklik
- [ ] Aplikasyon krokisi, kot-kesit bilgisi
- [ ] Zemin etüdü
- [ ] Altyapı: su, kanalizasyon, elektrik, gaz
- [ ] Plan notları ve ilgili belediyenin imar yönetmeliği. Belediye yönetmeliği genel yönetmelikten farklı şartlar getirebilir.
- [ ] Özel durum: sit alanı, kıyı, kentsel dönüşüm, koruma kurulu

## Tadilat
- [ ] Onaylı proje ile mevcut durum farkı
- [ ] Yapılacak iş ruhsat gerektiriyor mu? (`06-ruhsat-izin.md`)
- [ ] Ortak alan ya da komşu duvar/döşeme etkileniyor mu?
- [ ] Yönetim planında kısıt var mı?

## Çıktı
Bir sayfalık yapılabilirlik notu: izin verilen, izin isteyen, yapılamayan ve **henüz bilinmeyen** maddeler.

## Yapay zekâya komut
> İmar durumu bilgilerim aşağıda. Taban alanı ve toplam inşaat alanını adım adım hesapla, hangi girdinin eksik olduğunu söyle. Belediyeye özel kuralı bilmiyorsan uydurma.

## Ek kontroller `[DOĞRULA]`
- [ ] Taşıyıcıya dokunan ya da güçlendirme isteyen iş: inşaat mühendisi ve Türkiye Bina Deprem Yönetmeliği
- [ ] Eski yapıda söküm: asbest ve tehlikeli atık şüphesi varsa uzman incelemesi olmadan kırma
- [ ] Cephe, pencere, balkon kapatma: ayrı izin ve kat maliki rızası
- [ ] Isı ve su yalıtımı, enerji kimlik belgesi şartları (TS 825 ve ilgili yönetmelik)

---
<!-- 01-Surec/04-konsept.md -->
# 4. Konsept

**Amaç:** Ana fikri ve yerleşim mantığını, ayrıntıya girmeden onaylatmak.

## Adımlar
1. Tek cümlelik fikir yaz. Örnek: "Girişten pencereye kesintisiz bakış; depolama tek duvarda toplanacak."
2. İlişki şeması: hangi mekân hangisine yakın olmalı, hangisi uzak.
3. Islak hacimleri mevcut şaftlara göre yerleştir.
4. En az **iki farklı** yerleşim seçeneği üret. Her biri için kazanç ve bedel yaz.
5. Palet, malzeme ve ışık yaklaşımı: `04-Tasarim/TASARIM-DNA.md`.
6. Sunum öncesi `04-Tasarim/ELESTIRI-KAPILARI.md` ile denetle.

## Onay
Seçilen yerleşimi, revizyon hakkını ve sonraki aşamada neyin artık değişemeyeceğini yazılı onaylat.

## Sık hata
- Tek seçenek sunmak.
- Render'ı ölçüsüz hazırlayıp sığmayacak mobilyayı onaylatmak.

## Yapay zekâya komut
> İhtiyaç listesi ve röleve özeti aşağıda. Birbirinden gerçekten farklı 3 yerleşim yaklaşımı öner; her birinde neyi feda ettiğimizi ve hangi ölçünün kontrol edilmesi gerektiğini yaz.

---
<!-- 01-Surec/05-avan-proje.md -->
# 5. Avan proje

**Amaç:** Onaylanan konsepti ölçülü plan, kesit ve görünüşe dönüştürmek; mevzuat çakışmalarını erken yakalamak.

## Kontrol
- [ ] Oda ölçüleri ve alanları (`02-Mevzuat-ve-Olculer/IMAR-OLCULERI.md`)
- [ ] Kapı genişlikleri, koridor, merdiven, rampa, korkuluk
- [ ] Yangın kaçışı (`02-Mevzuat-ve-Olculer/YANGIN.md`)
- [ ] Erişilebilirlik
- [ ] Mobilyalar gerçek ölçüleriyle yerleştirildi; kapı ve çekmece açılımı çizildi
- [ ] En az iki kesit: ıslak hacimden ve en karışık tavandan
- [ ] Taşıyıcı sistem ve tesisat için ilk mühendis görüşü

## Çıktı
Ölçülü planlar, kesitler, görünüşler, mahal listesi taslağı, yaklaşık metraj.

## Yapay zekâya komut
> Mahal listesi ve ölçüleri aşağıda. İmar ölçüleriyle karşılaştır; uyan, uymayan ve ölçüsü eksik olanları tablo yap. Her satıra kaynak etiketini ekle.

---
<!-- 01-Surec/06-ruhsat-izin.md -->
# 6. Ruhsat ve izinler

## Önce sınıflandır
`[MEVZUAT]` [3194 sayılı İmar Kanunu m.21](https://www.avcilar.bel.tr/upload/files/3194-imar-kanunu/3194-imar-kanunu_5131.pdf): derz, iç ve dış sıva, boya, badana, oluk, dere, doğrama, döşeme ve tavan kaplamaları, elektrik ve sıhhi tesisat tamirleri ile çatı onarımı ve kiremit aktarımı ruhsata tabi değildir; taşıyıcıyı etkilemeyen diğer işleri belediye imar yönetmeliği belirler.

Aşağıdaki tablo bu maddenin pratik yorumudur `[DOĞRULA]`.

| Genellikle ruhsatsız | Genellikle ruhsat / onay ister |
|---|---|
| Boya, sıva, badana | Kolon, kiriş, döşeme, perdeye müdahale |
| Döşeme ve tavan kaplaması | Bağımsız bölüm birleştirme ya da ayırma |
| Kapı, pencere onarımı | Alan, emsal, kullanım amacı değişikliği |
| Elektrik ve sıhhi tesisat tamiri | Mutfak ya da banyonun yerini değiştirmek, yeni ıslak hacim |
| Çatı onarımı | Asansör, çatı odası, kapalı ek alan |

Sınırdaki her işi ilgili belediyeye yazılı sor.

**Taşıyıcı olmayan bölme duvarı kaldırmak** (örneğin mutfağı salona açmak) m.21 listesinde adıyla geçmez. Sıra: (1) duvarın taşıyıcı olmadığını inşaat mühendisi teyit etsin, (2) belediyeye yazılı sor, (3) onaylı projeyle farkı ve kat mülkiyeti rızasını kontrol et, (4) doğal gazlı mutfak açılıyorsa gaz dağıtım şirketinden açık mutfak şartını al, (5) duvardaki tesisatı söküm öncesi tespit et.

## Kat mülkiyeti
`[DOĞRULA]` (634 sayılı Kanun m.19): ortak alanda inşaat ve onarım için kat maliklerinin beşte dördünün yazılı rızası; bağlantılı duvar, tavan ve tabanı etkileyen işte o komşunun rızası gerekir. **Ruhsat, komşu rızasının yerine geçmez.**

## Yeni yapı dosyası (tipik)
Başvuru dilekçesi, tapu, imar durumu, aplikasyon krokisi, zemin etüdü, mimari / statik / elektrik / mekanik projeler, müellif taahhütleri, yapı denetim sözleşmesi, müteahhit belgeleri. Liste belediyeye göre değişir: **güncel evrak listesini belediyeden al.**

## Yapay zekâya komut
> Yapılacak işleri aşağıya yazıyorum. Her biri için "ruhsatsız / ruhsatlı / belediyeye sorulmalı" ve "komşu rızası gerekir mi" diye ayır. Emin olmadığın her satırı "belediyeye sorulmalı" yap.

## Kullanım amacı değişikliği (örneğin depo ya da dükkânı kafeye çevirmek)
- [ ] Tapudaki niteliği ve yönetim planını oku
- [ ] `[MEVZUAT]` [Kat Mülkiyeti Kanunu m.24](https://av-saimincekas.com/kanun/kat-mulkiyeti-kanunu/madde-24-kmk/): tapuda **mesken** olan bölümde fırın, lokanta, pastane, kahvehane, dükkân gibi yerler ancak kat malikleri kurulunun **oybirliğiyle** açılır
- [ ] Belediyeden: bu kat (özellikle bodrum) bu kullanıma uygun mu, onaylı proje ve ruhsat değişikliği gerekiyor mu
- [ ] İşyeri açma ve çalışma ruhsatı şartları `[DOĞRULA]`
- [ ] Yangın: `02-Mevzuat-ve-Olculer/YANGIN.md`; mutfak bacası güzergâhı; erişilebilirlik; havalandırma ve koku
- [ ] Bunlar netleşmeden kira, imalat ve cihaz siparişi verme

---
<!-- 01-Surec/07-uygulama-projesi.md -->
# 7. Uygulama projesi ve detaylar

**Amaç:** Ustanın sana soru sormadan yapabileceği paket.

## Pafta seti
- [ ] Yıkım ve yeni duvar planı
- [ ] Ölçülendirme planı
- [ ] Döşeme kaplama planı (başlangıç noktası, derz yönü, kot farkları)
- [ ] Tavan planı (kot, spot, menfez, müdahale kapağı, perde cebi)
- [ ] Elektrik planı (priz, anahtar, kot, devre; cihaz listesiyle)
- [ ] Sıhhi tesisat ve ısıtma-soğutma planı
- [ ] Kesitler ve tüm duvar görünüşleri
- [ ] Islak hacim açılımları
- [ ] Sabit mobilya imalat çizimleri
- [ ] Sistem detayları (`03-Detay/`)
- [ ] Mahal listesi, kapı ve pencere listesi, malzeme listesi

## Her paftada
Ölçek, kuzey, aks, kot, pafta numarası, **revizyon no ve tarih**. Eski revizyonu şantiyeden topla.

## Yayınlamadan önce
Plan, kesit, görünüş, tesisat aynı ölçüyü mü söylüyor? Cihazların montaj kılavuzu okundu mu (boşluk, havalandırma, priz yeri)?

## Yapay zekâya komut
> Pafta listem ve mahal listem aşağıda. Eksik paftaları, hiçbir paftada tarif edilmeyen imalatları ve ustanın soracağı 10 soruyu yaz.

## Teslimden önce
- Kot karşılaştır: `python araclar/kot_tara.py eski.pdf yeni.pdf tesisat.pdf`. Mimari kesit değiştiyse tesisat setinin tarihine bak.
- Yapay zekâ ile çizdiriyorsan `03-Detay/CIZIM-KONTROL.md` sırasını izle.

---
<!-- 01-Surec/08-tesisat-koordinasyonu.md -->
# 8. Tesisat koordinasyonu

| Çakışma | Ne olur | Önlem |
|---|---|---|
| Havalandırma kanalı ile kiriş | Tavan beklenenden aşağı iner | Kanal + yalıtım + askıyı kesitte topla |
| Gömme rezervuar ile kolon ya da şaft | Duvar kalınlığı yetmez | Ürün derinliğini al, duvar kesitini çiz |
| Pis su yer değişimi | Eğim tutmaz, tıkanır | Gider güzergâhını ve eğimi kot vererek çiz; mekanik mühendisine onaylat |
| Kollektör ile mobilya | Kapağa ulaşılamaz | Açılabilir nişe al |
| Klima drenajı | Eğim verilemezse pompa gerekir; arızada su sızdırır | İç ünite yerini gidere göre seç |
| Davlumbaz atışı | Çekmez, ses yapar, koku ve gaz geri teper | Ayrı atış hattı; kombi, şofben ya da soba bacasına bağlama `[DOĞRULA]`; kısa güzergâh, az dirsek |
| Spot ile dolap kapağı | Kapak çarpar ya da ışığı keser | Tavan planını mobilyayla üst üste bindir |
| Bulaşık makinesi prizi | Makine duvara yaslanmaz | Priz ve vanayı komşu dolaba al; montaj kılavuzuna bak `[UYGULAMA]` |
| Sigorta panosu ile dolap | Panoya erişilemez | Önünü açılabilir bırak |

## Sıva ve şaptan önce
- [ ] Temiz su basınç testi, pis su akış testi
- [ ] Elektrik hat kontrolü (yetkili elektrikçi)
- [ ] Gaz işleri yalnız yetkili firma
- [ ] **Bütün duvar ve döşemelerin ölçülü fotoğrafı** çekildi

## Seramikten önce
- [ ] Şap ve sıva ürün föyüne göre kurudu
- [ ] Islak hacim su yalıtımı yapıldı, göllenme testi geçti

## Yapay zekâya komut
> Tavan ve tesisat bilgilerim aşağıda. Çakışma risklerini yukarıdaki tabloya göre tara, her risk için hangi kesiti çizmem gerektiğini söyle.

---
<!-- 01-Surec/09-metraj-teklif.md -->
# 9. Metraj, keşif ve teklif

## Üç ayrı şey
- **Metraj:** miktar (m², mtül, m³, adet)
- **Keşif:** miktar × birim fiyat
- **Teklif:** keşif + genel gider + kâr + vergi + şartlar

## Metraj kuralları
- Her satır: mahal kodu, imalat, birim, ölçü açılımı, miktar.
- Boşluk düşümünü nasıl yaptığını yaz; bütün işte aynı yöntemi kullan.
- Fire ayrı sütun olsun. `[UYGULAMA]` seramik %10-15, parke %7-10; büyük ebat ve çapraz döşemede artar.
- `araclar/metraj.py` oda ölçülerinden zemin, duvar ve süpürgelik miktarını çıkarır.

## Örnek hesap (hayalî oda)
Oda 3,00 × 4,00 m, yükseklik 2,70 m, kapı 0,90 × 2,10, pencere 1,50 × 1,40.
- Zemin ve tavan: 3,00 × 4,00 = 12,00 m²
- Duvar brüt: 2 × (3,00 + 4,00) × 2,70 = 37,80 m²
- Boşluk: 1,89 + 2,10 = 3,99 m² → duvar net 33,81 m²
- Boyanacak: 33,81 + 12,00 = 45,81 m². Kat sayısı ayrı yazılır (astar ve son kat ayrı kalem).
- Süpürgelik: 14,00 − 0,90 = 13,10 mtül
- Pencere ve kapı yanakları boyanacaksa ayrıca ekle.

## Unutulanlar
- [ ] Söküm, kırım, moloz ve kat taşıma
- [ ] Şap, tesviye, astar, su yalıtımı, pah bandı
- [ ] Kırma sonrası kapama ve sıva
- [ ] Pano, yeni hat, topraklama
- [ ] Kapı kasası, pervaz, kulp, kilit, menteşe
- [ ] Koruma, nakliye, montaj, ince temizlik
- [ ] Belediye harçları, mühendislik ve denetim ücretleri

## Teklifte mutlaka
Kapsam, **kapsam dışı**, malzeme marka/seri/ölçü ya da eşdeğerlik şartı, süre ve sürenin ne zaman başlayacağı, ödeme planı, teklif geçerlilik süresi, vergi dahil mi.

Birim fiyatları kendi güncel piyasandan ya da resmî birim fiyat listesinden al. Yapay zekâya fiyat uydurtma.

## Yapay zekâya komut
> Metraj tablom aşağıda. Birim hatalarını, toplam dışı kalan satırları ve unutulmuş kalemleri bul. Fiyat önerme.

## CAD dosyasından metraj tuzakları
Gerçek çizim setlerinde kullanılan kontroller `[UYGULAMA]`:
- **Çift çizgi:** duvarın iki yüzü ayrı çizgidir; ham katman uzunluğu metraj değildir. `araclar/duvar_metraj.py` iki yüzü tek sayar.
- **Dış referans üst üste binmesi:** aynı duvar mimari, iç mimari ve statik dosyada durabilir; tek kaynaktan say.
- **Kopya paftalar:** model alanında aynı planın kopyaları varsa yalnız birini say.
- **Kapı ve dolap boşlukları:** ayrı satırda düş; iki yüzü kaplanan duvarda iki kez düşülür.
- **Yükseklik:** her bölgenin kendi tavan yüksekliğiyle çarp.
- **İz bırak:** tabloda ham değer, düşülen ve net değer ayrı sütunlarda görünsün.
- **Karşılaştır:** elde resmî ya da eski bir metraj varsa farkı kalem kalem açıkla.

---
<!-- 01-Surec/10-sozlesme-hakedis.md -->
# 10. Sözleşme, ödeme ve hakediş

Bu dosya kontrol listesidir, hukuki metin değildir. Sözleşmeni hukukçuya okut.

## Sözleşmede bulunsun
- [ ] Taraflar, işin yeri, ekleri (çizim, mahal listesi, keşif)
- [ ] Kapsam ve hariçler
- [ ] Bedel türü: götürü mü, birim fiyat mı
- [ ] Ödeme planı **ölçülebilir aşamaya** bağlı
- [ ] Süre, gecikme halleri, müşteri kaynaklı bekleme
- [ ] **Değişiklik yöntemi:** yazılı onay olmadan ek iş yok
- [ ] Revizyon sayısı ve fazlasının bedeli
- [ ] Geçici ve kesin kabul, garanti, ayıp bildirimi
- [ ] İş güvenliği ve sigorta sorumlulukları
- [ ] Çizimlerin kullanım hakkı, fotoğraf ve yayın izni
- [ ] Fesih ve uyuşmazlık

## Hakediş
Her dönem: kalem, sözleşme miktarı, önceki toplam, bu dönem, yeni toplam, kalan. Fotoğraf ve ölçü ekle. Şablon: `05-Sablonlar/HAKEDIS-TABLOSU.md`.

## Sık hata
- Sözlü ek iş yapıp sonunda ödeme isteyememek.
- Avansı imalata bağlamamak.

## Yapay zekâya komut
> Sözleşme maddelerim aşağıda. Listedeki başlıklardan eksik olanları ve iki şekilde anlaşılabilecek cümleleri göster. Hukuki görüş gibi konuşma.

---
<!-- 01-Surec/11-santiye.md -->
# 11. Şantiye

## Başlamadan
- [ ] İzinler ve komşu/yönetim bildirimi
- [ ] İş güvenliği: sorumlu kişi, kişisel koruyucular, yüksekte çalışma, elektrik ve gaz kesme noktaları. 6331 sayılı Kanun yükümlülüklerini `[DOĞRULA]`
- [ ] Mevcut hasar fotoğrafları (komşu ve ortak alan dahil)
- [ ] İş programı: kim, ne zaman, neye bağlı
- [ ] Uzun teslimli siparişler (doğrama, mutfak, taş, özel aydınlatma, cihaz)

## Tipik sıra `[UYGULAMA]`
Koruma → söküm → duvar → kaba tesisat → tesisat testleri → şap (ıslak hacimde eğim şapı) ve sıva → su yalıtımı → göllenme testi → alçıpan/tavan iskeleti → seramik ve taş → boya ilk kat → parke → kapı ve mobilya → armatür ve cihaz → boya son kat → temizlik → son testler (elektrik ve kaçak akım, su ve gider, gaz, ısıtma-soğutma, havalandırma). Su yalıtımından önce şapın kuruma süresi ürün föyüne göre beklenir.

## Kontrol noktaları (geçmeden devam yok)
1. Yıkım sonrası: taşıyıcıda sürpriz var mı, ölçüler güncellendi mi
2. Tesisat kapanmadan: testler ve fotoğraflar
3. Su yalıtımı sonrası: göllenme testi
4. Seramik başlamadan: derz planı ve kot
5. Mobilya imalatından önce: **yerinde son ölçü**
6. Teslimden önce: eksik listesi

## Her ziyarette
`05-Sablonlar/SAHA-GUNLUGU.md`: kim çalışıyor, ne bitti, ne bekliyor, karar gereken, fotoğraf. Aynı gün gönder.

## Değişiklik
Müşteri yeni bir şey isterse `DEGISIKLIK-TALEBI.md`: etki (süre, bedel, çizim), yazılı onay, sonra uygulama.

## Yapay zekâya komut
> Bugünkü saha notlarım aşağıda. Saha günlüğüne çevir; karar bekleyenleri ve işi durduracak olanları en üste al.

---
<!-- 01-Surec/12-teslim.md -->
# 12. Teslim, iskân ve sonrası

## Eksik listesi turu
Gündüz ve ışıklar açıkken, oda oda:
- [ ] Kapı, pencere, çekmece: açılıyor, sürtmüyor, kilitliyor
- [ ] Her priz ve anahtar denendi
- [ ] Sifon, batarya, gider: su akıtıldı, dolap altı kuru
- [ ] Seramik: boş ses, kırık, derz
- [ ] Boya: yan ışıkta dalga ve leke
- [ ] Isıtma, soğutma, havalandırma çalıştırıldı
- [ ] Müdahale kapakları açılıyor

## Teslim dosyası
Son hali gösteren çizimler, gizli tesisat fotoğrafları, cihaz garanti belgeleri ve kılavuzlar, malzeme kodları (boya, seramik, parke), yedek parça, vana ve pano yerleri, servis iletişimleri.

## Yeni yapıda
Yapı kullanma izin belgesi (iskân) için gereken evrakı belediyeden al; abonelikler buna bağlı olabilir. `[DOĞRULA]`

## 30 gün sonra
Ara, sor, not al. Çıkan her sorun `06-Hafiza/HATA-DEFTERI.md` içine kural olarak girer.

## Yapay zekâya komut
> Teslim turundaki notlarım aşağıda. Mahale ve ustaya göre gruplanmış eksik listesi yap; aciliyet sırası ver.

---
<!-- 02-Mevzuat-ve-Olculer/ERGONOMI.md -->
# Kullanım ölçüleri `[UYGULAMA]`

Yasal sınır değil, rahat kullanım için başlangıç değerleridir. Yasal sınırlar `IMAR-OLCULERI.md` dosyasındadır; ikisi çelişirse yasal sınır geçer.

## Mutfak
- Tezgâh yüksekliği 85-92 cm (kullanıcının boyuna göre), derinlik 60-65 cm
- Tezgâh ile üst dolap arası 55-60 cm; davlumbaz yüksekliği için ürün kılavuzu
- Karşılıklı tezgâh ya da ada arası 100-120 cm
- Ocak ile evye arasında hazırlık tezgâhı bırak

## Banyo
- Lavabo üst kotu 82-87 cm (çanak lavaboda çanak dahil)
- Klozet ekseninden yan duvara en az 40 cm, önünde en az 60 cm boşluk
- Duş net en az 80 × 80 cm, rahat 90 × 120 cm

## Oturma ve yemek
- Koltuk ile sehpa arası 35-45 cm
- Masa kenarından duvara en az 80-90 cm; arkadan geçilecekse 110 cm

## Yatak ve depolama
- Yatak yanı geçiş en az 60 cm
- Askılı dolap iç derinliği 55-60 cm

## Elektrik kotları (bitmiş döşemeden, proje ile teyit et)
- Anahtar 100-110 cm, genel priz 30-40 cm, tezgâh üstü priz 105-120 cm

---
<!-- 02-Mevzuat-ve-Olculer/ERISILEBILIRLIK.md -->
# Erişilebilirlik

Kamuya açık yapılarda erişilebilirlik yasal zorunluluktur; ayrıntı için TS 9111 ve Bakanlığın erişilebilirlik kılavuzuna bak. `[DOĞRULA]`

## Her projede sor
- [ ] Sokaktan daireye basamaksız yol var mı? Rampa eğimi `IMAR-OLCULERI.md` sınırında mı?
- [ ] Kapı net geçişleri tekerlekli sandalyeye yetiyor mu?
- [ ] Banyoda dönüş alanı var mı? (yaygın kabul: 150 cm çap) `[DOĞRULA]`
- [ ] Eşikler kaldırıldı mı, zemin kaygan değil mi?
- [ ] İleride tutunma barı takılacak duvarda takviye bırakıldı mı?

---
<!-- 02-Mevzuat-ve-Olculer/IMAR-OLCULERI.md -->
# İmar ölçüleri (Planlı Alanlar İmar Yönetmeliği)

Kaynak: [Bakanlık yayını, yönetmelik metni](https://webdosya.csb.gov.tr/db/tabiat/icerikler/planli-20210811131259.pdf) (2021 tarihli kopya; kapı maddesi [13.8.2025 tarihli RG 32985 değişikliğine](https://www.resmigazete.gov.tr/eskiler/2025/08/20250813-1.htm) göre güncellendi; son bakış: 31.12.2026). Sonraki değişiklikler için güncel metni [mevzuat.gov.tr](https://mevzuat.gov.tr) üzerinden kontrol et. Belediye yönetmeliği ek şart getirebilir.

## Konut mahalleri, en az (m.29) `[MEVZUAT]`
| Mahal | Dar kenar | Net alan |
|---|---|---|
| Oturma odası | 3,00 m | 12,00 m² |
| Yatak odası | 2,50 m | 9,00 m² |
| Mutfak / pişirme yeri | 1,50 m | 3,30 m² |
| Banyo | 1,50 m | 3,00 m² |
| Tuvalet | 1,00 m | 1,20 m² |

Konut içi hol ve koridor: en az 1,20 m (yönetmelikte bu piyes tablosunun yanında yer alır).

## İç yükseklik (m.28) `[MEVZUAT]`
İskân edilen katlarda net en az 2,60 m. Banyo, tuvalet, depo ve iskân edilmeyen bodrumda 2,20 m'ye inebilir. İstisnalar için maddeyi oku.

## Kapılar (m.39) `[MEVZUAT]`
| Kapı | En az net genişlik |
|---|---|
| Bina giriş | 1,50 m (çift kanatta bir kanat en az 1,00 m) |
| Daire giriş | 1,00 m |
| Oda, banyo, tuvalet, balkon ve diğer mahaller | 0,90 m |

Kapı yüksekliği en az 2,10 m.

- **Net genişlik**, kapı açıkken geçilebilen boşluktur; kanat ya da duvar boşluğu ölçüsü değildir. "90'lık kapı" net 90 vermeyebilir; üreticiden net geçişi sor.
- Eski "tuvalet ve balkonda 0,80 m olabilir" istisnası 13.8.2025 (RG 32985) sonrası metinde yok `[MEVZUAT]`. Daha eski ruhsatlı işte geçiş hükmünü belediyeden sor `[DOĞRULA]`.
- **Mevcut binada tadilat:** onaylı projedeki ölçüyü esas al; yeni şartın uygulanıp uygulanmayacağını belediyeye sor `[DOĞRULA]`.

## Merdiven (m.31) `[MEVZUAT]`
- Ortak merdiven kolu ve sahanlık: konutta en az 1,20 m, diğer yapılarda 1,50 m; daire içinde 1,00 m.
- Rıht: asansörsüz binada en çok 16 cm, asansörlüde 18 cm.
- Basamak: 2 × rıht + basamak = 60-64 cm; basamak en az 27 cm.

## Rampa eğimi (m.30) `[MEVZUAT]`
| Yükseklik | En fazla eğim |
|---|---|
| 15 cm ve altı | %8 |
| 16-50 cm | %7 |
| 51-100 cm | %6 |
| 100 cm üstü | %5 |

## Korkuluk (m.38) `[MEVZUAT]`
Balkon, teras, açık merdiven kenarında en az 1,10 m; boşluklar 10 cm'den büyük olmamalı. Parapeti 0,90 m'den alçak pencerede de korkuluk gerekir.

## Asansör (m.34) `[MEVZUAT]`
Tek bağımsız bölümlü konutlar hariç: 3 katlı binada asansör yeri bırakılır, 4 ve üzeri katta asansör zorunludur. Bodrum sayımı ve umumi binalar için maddeyi oku.

---
<!-- 02-Mevzuat-ve-Olculer/YANGIN.md -->
# Yangın

## Hangi yönetmelik? `[DOĞRULA]`
Yeni **Bina Yangın Yönetmeliği** 27.11.2026 tarihli Resmî Gazete'de (sayı 33443) yayımlandı ve **01.01.2028'de yürürlüğe girecek**. O tarihe kadar 2007 tarihli Binaların Yangından Korunması Hakkında Yönetmelik uygulanır. Geçiş hükümlerinin istisnaları vardır.

Kaynaklar: [özet ve geçiş hükümleri](https://gokhanbilgin.av.tr/yeni-bina-yangin-yonetmeligi-27-kasim-2026-degisen-kurallar-sorumluluklar-ve-gecis-sureci/), [yeni metnin aranabilir kopyası](https://yangin.com.tr/wp-content/uploads/2026/11/bina-yangin-yonetmeligi-2026-aranabilir-metin.pdf). Resmî Gazete metni esastır.

## Tasarımda sorulacaklar
- [ ] Bina yüksekliği ve kullanım sınıfı nedir?
- [ ] Kaç kaçış yolu gerekiyor, merdivenin korunumlu olması şart mı?
- [ ] En uzak noktadan çıkışa mesafe kaç metre?
- [ ] Kaçış kapıları hangi yöne açılıyor, net genişliği ne?
- [ ] Projenin tamamlanma takvimi 2028'i geçiyorsa yeni kurallar da kontrol edildi mi?
- [ ] Mekanik ve elektrik projede algılama, söndürme, duman tahliyesi düşünüldü mü?

## Ticari mutfak ve çay ocağı (yürürlükteki 2007 yönetmeliği m.57) `[MEVZUAT]`
[Yönetmelik metni kopyası](https://cardak.meb.gov.tr/meb_iys_dosyalar/2024_09/24102723_binaarinyangindankorunmasihakkindayonetmelik.pdf). Konut mutfakları otomatik söndürme şartının dışındadır.
- Alışveriş merkezi, yüksek bina, yemek fabrikası ve aynı anda 100'den fazla kişiye hizmet veren mutfakta davlumbaza otomatik söndürme ile gaz algılama, kesme ve uyarı tesisatı. Daha küçük gazlı mutfakta ne istendiğini itfaiye ve gaz dağıtım şirketine sor `[DOĞRULA]`
- Mutfak, binanın diğer yerlerinden en az 120 dakika yangına dayanıklı bölmeyle ayrılır; istisnaları için maddeyi oku
- Bodrumdaki gazlı mutfakta havalandırma şart; ikinci çıkış yoksa gaz kullanılamaz
- Bodrum mutfakta LPG tüpü bulundurulamaz

Diğer sayısal sınırları bu dosyadan alma; yürürlükteki metinden kontrol et.

---
<!-- 03-Detay/CIZIM-KONTROL.md -->
# Yapay zekâ ile çizim: güvenli sıra

## Çizim sırası
1. Ölçüleri ve kuralları yaz; eksik ölçüyü soru listesi yap.
2. Geometriyi önce sayı listesi olarak çıkar (parça, konum, boyut). Kuralları bu listede sına.
3. Küçük bir ön izleme görüntüsü al ve onayla.
4. **Yeni, boş bir çizime** çizdir. Açık ya da eski dosyaya yazdırma.
5. Çizimi kaydet, nesneleri geri okut, 2. adımdaki listeyle karşılaştır: sayı, katman, ölçü.
6. Ölçekli yazdır; yazı okunuyor mu bak.

## Sürüm düzeni
- Onaylanan dosyanın üstüne yazma; kopyasında çalış.
- Vazgeçilen sürümün adına `_eski` ekle, güncel olan tek olsun.

## Sık tuzaklar `[UYGULAMA]`
- Uzun komut dosyasında satır çok uzunsa CAD programı atlayabilir; listeleri böl.
- Komut dosyası çalışırken programa ikinci bir yerden komut gönderme.
- Büyütülmüş detayda ölçü çarpanını kontrol et: 5 kat büyük çizim gerçek ölçüyü yazmalı.

---
<!-- 03-Detay/DUVAR-ZEMIN.md -->
# Duvar ve zemin

## Alçıpan bölme
- [ ] Profil genişliği, plaka kat sayısı, dolgu: ses ve yangın isteğine göre sistem föyünden
- [ ] Ağır dolap, TV, lavabo gelecek yere **önceden** takviye
- [ ] Ses istiyorsan duvar tavanın üstüne, döşemeye kadar çıksın; priz kutuları karşılıklı gelmesin
- [ ] Profil altında akustik bant

## Zemin
- [ ] Bütün odaların bitmiş kotu tek tabloda: şap + yapıştırıcı/şilte + kaplama
- [ ] Şap nemi ölçülmeden parke döşenmez; sınır değer üretici föyünden
- [ ] Parke çevresinde genleşme boşluğu
- [ ] Yerden ısıtmada uyumlu kaplama ve ilk ısıtma programı
- [ ] Büyük ebat seramikte düz zemin ve çift taraflı yapıştırma

## Derz planı
Başlangıç noktası, kesik parçanın geleceği yer, vitrifiye eksenleri ve priz yerleri görünüşte gösterilir.

---
<!-- 03-Detay/ISIK-AKUSTIK.md -->
# Işık ve akustik `[UYGULAMA]`

## Işık
- Üç katman: genel, iş, vurgu
- Konutta 2700-3000 K; çalışma ve tezgâhta 3000-4000 K
- Renk doğruluğu için CRI 90 ve üstü
- Oturma ve yatak hizasında doğrudan göze bakan kaynaktan kaçın
- Devre ve anahtar senaryosunu plana yaz; loşlaştırıcı ile armatür uyumunu kontrol et
- İş yerlerinde gerekli aydınlık düzeyi için ilgili standardı kontrol et `[DOĞRULA]`

## Ses
- **Havadan gelen ses** (konuşma, TV): kütle ve sızdırmazlık. Kapı altı, priz arkası, tavan üstü boşluğu.
- **Darbe sesi** (adım, sandalye): kaynağında yüzer döşeme ya da şilte. Yalnız alt kata yün koymak çoğu zaman yetmez; titreşim yan duvarlardan iner.
- Yankı: halı, perde, kumaş, delikli panel.

---
<!-- 03-Detay/ISLAK-HACIM.md -->
# Islak hacim

## Katmanlar `[UYGULAMA]`
Taşıyıcı döşeme → eğim şapı → astar → köşe pah bandı ve gider contası → su yalıtımı (en az iki kat, birbirine dik) → **su testi** → yapıştırıcı → kaplama → derz → köşelerde esnek dolgu.

## Kontrol
- [ ] Eğim gidere doğru; duş alanında belirgin, ölçüyle kontrol edildi
- [ ] Yalıtım duvarda döşemeden yukarı döndü; duş duvarında daha yükseğe çıktı (ürün föyüne göre)
- [ ] Gider, boru geçişi, niş köşeleri bantlandı
- [ ] Su testi: süre ürün föyüne göre (föy yoksa yaygın pratik en az 24 saat `[UYGULAMA]`). Geçti sayılması için su seviyesi düşmeyecek, alt katta ve komşu duvarlarda iz olmayacak
- [ ] Banyo döşemesi ile koridor arasında su kaçmayacak çözüm var
- [ ] Niş ve gömme rezervuar taşıyıcıya ve şafta denk gelmiyor
- [ ] Havalandırma: pencere ya da fan, kapı altında hava boşluğu

## Elektrik güvenliği `[DOĞRULA]`
Projeyi ve uygulamayı yetkili elektrikçi/elektrik mühendisi yapsın.
- [ ] 30 mA kaçak akım koruması var ve test edildi ([EMO bildirisi](https://emo.org.tr/emoyayin/uploads/etkinlikler/bildiri/2019/7779770f7392a0b36e8c8217e293a1de.pdf))
- [ ] Priz, anahtar ve armatür yerleri banyo koruma bölgelerine göre seçildi (TS HD 60364-7-701); elektrikçinin bölge çizimi olmadan duş ve küvet çevresine priz, anahtar ya da armatür yerleştirme
- [ ] Armatürün IP sınıfı bulunduğu bölgeye uygun
- [ ] Eş potansiyel bağlantı ve topraklama kontrol edildi

---
<!-- 03-Detay/KAPI-MOBILYA.md -->
# Kapı ve sabit mobilya

## Kapı
- [ ] Açılım yönü ve yayı planda; radyatör, priz, dolap, diğer kapıyla çakışmıyor
- [ ] Kaba boşluk ölçüsü kapı üreticisinden alındı; duvar kalınlığı kasaya uyuyor
- [ ] Bitmiş zemin kotu bilindikten sonra imalat
- [ ] Sürgülü ve gizli kasalı kapıda cep duvarında tesisat yok
- [ ] Yasal net genişlik kontrol edildi

## Sabit mobilya
- [ ] İmalat ölçüsü **seramik, tavan ve boya alçısı bittikten sonra** yerinde alınır
- [ ] Duvar düzgün değilse dolgu parçası payı bırakılır
- [ ] Cihaz montaj kılavuzları imalatçıya verildi: boşluk, havalandırma, priz yeri
- [ ] Kulp ve kapak açılımı köşede birbirine çarpmıyor
- [ ] Gövde, kapak, kenar bandı, menteşe ve ray markası yazılı

---
<!-- 03-Detay/MERDIVEN.md -->
# Merdiven detayı (düz kollu betonarme)

Sınırlar için `02-Mevzuat-ve-Olculer/IMAR-OLCULERI.md`. Hesap: `python araclar/merdiven.py --kat 300 --kol 120 --asansor --svg kesit.svg`
Konut dışı yapıda `--kol-min 150`, daire içinde `--daire-ici` ekle.
Kaçış merdiveniyse yangın yönetmeliği ayrıca uygulanır.

## Her ölçünün mantığı `[UYGULAMA]`
| Karar | Neden |
|---|---|
| Bütün rıhtlar eşit | Ayak aynı yüksekliği bekler; tek farklı basamak takılmaya yol açar |
| 2 × rıht + basamak 60-64 | Adım boyu |
| İki kolda eşit rıht sayısı | Kollar aynı boyda olur, sahanlık karşılaşır |
| İlk beton rıht farklı | Kat döşemesinin kaplaması ile basamak kaplaması aynı kalınlıkta değildir |
| Küpeşte boşlukta kesilmeden döner | El tutunacak yeri kaybetmez |

## İlk ve son beton rıht
Zemin bitişi 8 cm, basamak bitişi 5 cm, bitmiş rıht 16,67 cm ise: ilk beton rıht 19,67 cm, üst kattaki son beton rıht 13,67 cm. Kalıpçıya beton ölçüsü ayrı verilir.

## Hazır bir merdiven detayını kullanmadan önce
- [ ] Çizgi ölçeği ile yazan ölçü tutuyor mu? (Büyütülmüş detayda ölçü yazısı şişmiş olabilir.)
- [ ] Plan, kesit, yazı ve detay aynı basamak ölçüsünü söylüyor mu?
- [ ] Korkuluk yüksekliği notta ve çizimde aynı mı?
- [ ] Kesit işaretlerinin adları paftalarla eşleşiyor mu?
- [ ] Rıht sayısı × rıht = kat yüksekliği mi?
- [ ] Ankraj plakası, delik aralığına yetiyor mu?
- [ ] (Baktığın hazır detay dönen merdivense) Dönen kolda yürüme hattındaki basamak her yerde aynı mı?

---
<!-- 03-Detay/TAVAN.md -->
# Asma tavan ve gergi tavan

## Çizmeden önce
- Net yükseklik yasal sınırın altına iniyor mu? (`IMAR-OLCULERI.md`)
- Kiriş, kanal, boru en alt kotları nerede?
- Perde cebi: genişlik perde katmanı sayısına ve raya göre; yaygın başlangıç 15-20 cm `[UYGULAMA]`
- Pencere ve dolap kapağı tavana çarpıyor mu?

## Uygulama `[UYGULAMA]`
- Askı ve profil aralıkları için sistem üreticisinin föyü
- Islak hacimde neme dayanıklı plaka
- Ağır armatür ana taşıyıcıya, alçıpana değil
- Müdahale kapağı: vana, kollektör, iç ünite, trafo olan her yerde
- Çevrede gölge derzi ya da fileli macun kararını çizimde ver
- Gergi tavanda profil ve germe payı için üreticiden net ölçü al

## Bir üretici sisteminden örnek değerler (tek kat alçıpan asma tavan) `[DOĞRULA]`
Kaynak: Knauf D11 teknik föyü, 2006-03, İngilizce baskı, D112 sistemi (metal ana ve tali profil CD 60×27). Koşul: 12,5 mm levha, yangın korumasız, yük en çok 0,15 kN/m².
| Ölçü | Değer |
|---|---|
| Tali profil arası | 50 cm |
| Ana profil arası / askı arası | 100 / 95 cm (ana profil arası değişirse askı arası da değişir) |
| Duvardan ilk askı / ilk ana / ilk tali profil | yaklaşık 25 / 15 / 10 cm |
| Vida aralığı | 17 cm |

`[DOĞRULA]` Aynı üreticinin başka bir baskısında tali aralık 60 cm yazıyor. Güncel Türkçe föy okunmadı; uygulamada kullanılan sistemin güncel föyü esastır.

---
<!-- 04-Tasarim/ELESTIRI-KAPILARI.md -->
# 6 Kapılı Mimari ve Görsel Tasarım Eleştiri Sistemi

> Yapay zekâ bir plan, detay veya render önerdiğinde "güzel olmuş" demez; aşağıdaki 6 kapıdan geçirip zayıf olanı somut sebep ve düzeltmeyle bildirir.

| Kapı | Kontrol Sorusu | Kırmızı Bayrak (Red Sebebi) |
|---|---|---|
| **1. Oran & Ölçek** | Mobilya, açıklık ve tavan yüksekliği insan ölçeğiyle uyumlu mu? | Geniş açı hilesiyle olduğundan büyük gösterilen dar oda; tezgâh/kapı orantısızlığı |
| **2. İşlev & Dolaşım** | Günlük kullanım akışı (kapı, çekmece, geçiş) takılmadan çalışıyor mu? | Sırf simetri uğruna daraltılan geçiş, açılmayan kapak, ölü koridor |
| **3. Işık & Gölge** | Doğal ışık yönü ve yapay ışık katmanları hacmi doğru okutuyor mu? | Tek tavan lambasına bırakılmış düz mekan, soğuk `6500K` ışık, kamaşma |
| **4. Malzeme Dürüstlüğü** | Malzeme sayısı kontrollü mü, birleşim ve derzleri gerçekçi mi? | Aynı odada 4+ farklı mermer/ahşap dokusu, kalınlığı belirsiz havada duran levhalar |
| **5. Şantiye Uygulanabilirliği** | Usta bu detayı gerçekte ek masraf/kırım çıkarmadan yapabilir mi? | Tesisat şaftını yok sayan niş, lentoya çarpan perde cebi, erişilemeyen bakım kapağı |
| **6. Sadelik (Anti-Slop)** | Mekândan çıkarıldığında hiçbir şey eksilmeyecek süs var mı? | Gereksiz LED şerit, yapay duvar çıtası kalabalığı, klişe dekor yığını |

## Eleştiri Çıktı Formatı
Her tasarım incelemesinde yapay zekâ normalde şu 3 satırı döndürür:
1. **Geçen kapılar:** (Kısa liste)
2. **Takılan kapı(lar) ve somut neden:** (Ölçü veya fiziksel çakışma belirterek)
3. **Tek en yüksek etkili düzeltme:** (Önce bunu düzelt)

Güvenlik ya da mevzuat riski varsa üç satıra sığdırmaya çalışma; **Güvenlik / mevzuat** başlığıyla hepsini ayrıca yaz.

---
<!-- 04-Tasarim/ISTEM-ORNEKLERI.md -->
# Plandan 3B modele: komut kalıpları

## 1. Plandan sayılara
> Bu planı oku. Parçaları ad, konum ve ölçüyle listele. Çizimde yazmayan ölçüyü uydurma. Eksikleri ayrı bir liste yap ve bana sor. Oda ölçüleri tutuyor mu, üst üste binen parça var mı kontrol et.

## 2. Sayılardan 3B modele
> Ölçü ve yer yalnız bu listeden gelsin. Parça uydurma, yerini değiştirme. Hiçbir şey havada durmasın, iç içe geçmesin.

## 3. Görsel
> Önce küçük, düşük çözünürlüklü bir deneme çıkar. Ben onaylamadan büyük boyu başlatma. Yapmadığın bir şeye çalışıyor deme.

## 4. Düzeltme
Her mesajda tek sorun, neyin değişmeyeceğiyle birlikte:
> Kamera ve ölçüler aynı kalsın. Yalnız metal yüzeylerin rengi yanlış; nötr gri görünsün.

---
<!-- 04-Tasarim/TASARIM-DNA.md -->
# Tasarım DNA Şablonu

> **Yapay zekâya:** aşağıdaki "Örn." ifadeleri boş şablondur; kullanıcı doldurmadıysa onun tercihi sayma.
>
> Kendi mimari dilini buraya yaz ki yapay zekâ sana "herkesin yaptığı sıradan render" değil, senin estetiğine uygun öneriler getirsin.

## 1. Renk ve Malzeme Dengesi (60-30-10)
- **%60 Ana Zemin (Sakin):** (Örn. Sıcak kırık beyaz / krem sıva, mat doğal taş)
- **%30 İkincil Doku:** (Örn. Doğal meşe / ceviz ahşap, keten dokular)
- **%10 Vurgu:** (Örn. Kiremit, bronz, koyu antrasit metal)

## 2. Işık Kuralları
- **Konut ana renk sıcaklığı:** `2700K – 3000K` (soğuk `6500K` beyaz ışık yasak)
- **Katmanlama:** Genel ışık + gizli dolaylı ışık + vurgu ışığı (tek tavan lambasına bırakma)
- **CRI (Renksel Geriverim):** `CRI ≥ 90` (ahşap ve taş rengini bozmaması için)

## 3. "Asla Yapma" Listesi (Anti-Slop)
- Gereksiz LED şerit ve neon renk oyunları
- Birbirine uymayan 4+ farklı ahşap/mermer dokusunu aynı odada toplamak
- Gerçekte uygulanamayacak, kalınlığı ve derzi belirsiz mobilya çizimleri
- Pencere önünü ve doğal ışığı kapatan yüksek kütleler

## 4. Referans Mimarlar / Akımlar
- (Kendi ilham kaynaklarını ekle: örn. Tadao Ando, Carlo Scarpa, Bauhaus, sıcak minimalizm)

---
<!-- 05-Sablonlar/DEGISIKLIK-TALEBI.md -->
# Değişiklik talebi No: ___
Proje:   Tarih:   İsteyen (rol):

- İstenen değişiklik:
- Sebep:
- Etkilenen paftalar ve imalatlar:
- Sökülecek / boşa giden:
- Süre etkisi:
- Bedel etkisi:
- Onay (tarih, imza ya da yazılı mesaj):

Onay gelmeden uygulanmaz.

---
<!-- 05-Sablonlar/EKSIK-LISTESI.md -->
# Eksik listesi
| No | Mahal | Sorun | Fotoğraf | Sorumlu ekip | Son tarih | Kapandı |
|---|---|---|---|---|---|---|

---
<!-- 05-Sablonlar/HAKEDIS-TABLOSU.md -->
# Hakediş No: ___
Proje:   Dönem:

| Kalem | Birim | Sözleşme miktarı | Önceki | Bu dönem | Toplam | Kalan | Birim fiyat | Bu dönem tutar |
|---|---|---|---|---|---|---|---|---|

Kesintiler:   Avans mahsubu:   Ödenecek:
Ölçü ve fotoğraf ekleri:

---
<!-- 05-Sablonlar/MAHAL-VE-MALZEME-LISTESI.md -->
# Mahal ve malzeme listesi
| Mahal | Zemin | Süpürgelik | Duvar | Tavan | Kapı | Not |
|---|---|---|---|---|---|---|

| Kod | Malzeme | Marka / seri | Ölçü | Yüzey | Eşdeğer şartı | Teslim süresi |
|---|---|---|---|---|---|---|

---
<!-- 05-Sablonlar/PROJE-KARTI.md -->
# Proje kartı: PRJ-___
- Tip ve net alan:
- Hizmet kapsamı / **hariç olanlar**:
- Aşama:
- Kullanıcılar ve günlük alışkanlık:
- Zorunlu:
- Olsa iyi:
- İstenmiyor:
- Kalacak mobilya ve cihaz:
- Bütçe aralığı ve neyi kapsadığı:
- Hedef tarih ve sebebi:
- Karar veren:
- Açık sorular:

| Tarih | Karar | Kim onayladı |
|---|---|---|

---
<!-- 05-Sablonlar/ROLEVE-FORMU.md -->
# Röleve formu
Proje: PRJ-___   Tarih:

| Mahal | Kod | En | Boy | Çapraz 1 | Çapraz 2 | Tavan | Kiriş altı |
|---|---|---|---|---|---|---|---|

| Açıklık | Mahal | Genişlik | Yükseklik | Denizlik | Lento üstü |
|---|---|---|---|---|---|

Tesisat noktaları:
Hasar ve nem:
Ölçülemeyen yerler:

---
<!-- 05-Sablonlar/SAHA-GUNLUGU.md -->
# Saha günlüğü
Proje:   Tarih:   Hava:

- **İşi durduran / karar bekleyen:**
- Çalışan ekipler:
- Biten:
- Devam eden:
- Gelen ve beklenen malzeme:
- Güvenlik notu:
- Fotoğraflar:
- Sonraki ziyaret ve kontrol edilecek:

---
<!-- 05-Sablonlar/TEKLIF-ISKELETI.md -->
# Teklif
Proje:   Tarih:   Geçerlilik süresi:

## Kapsam
## Kapsam dışı
## Kalemler
| No | Mahal | İmalat ve malzeme tanımı | Birim | Miktar | Birim fiyat | Tutar |
|---|---|---|---|---|---|---|
## Vergi
## Süre ve başlangıç şartı
## Ödeme aşamaları
## Varsayımlar

---
<!-- 05-Sablonlar/TESLIM-TUTANAGI.md -->
# Teslim tutanağı
Proje:   Tarih:

- Teslim edilen mahaller:
- Teslim edilen belge ve yedekler:
- Sayaç ve anahtar:
- Açık eksikler ve son tarihleri (ek: eksik listesi):
- Garanti başlangıcı:
- Taraf imzaları:

---
<!-- 05-Sablonlar/TOPLANTI-TUTANAGI.md -->
# Toplantı tutanağı
Proje:   Tarih:   Katılanlar (rol olarak):

| No | Konu | Karar | Sorumlu | Son tarih |
|---|---|---|---|---|

Açık kalanlar:
"İki gün içinde itiraz gelmezse bu notlar esas alınacaktır" şartını sözleşmende kararlaştırdıysan yaz.

---
<!-- 06-Hafiza/HAFTALIK-BAKIM.md -->
# Haftalık 15 dakika
1. Bu haftanın hatalarını deftere yaz.
2. Tekrar eden bir hata varsa ilgili süreç dosyasının kontrol listesine madde ekle.
3. `[DOĞRULA]` etiketli bir maddeyi kaynağından kontrol et ve güncelle.
4. Biten projeyi arşivle.

---
<!-- 06-Hafiza/HATA-DEFTERI.md -->
# Hata defteri

Her hata bir kez yaşanır, buraya yazılır. Aşağıdakiler herkeste görülen **başlangıç maddeleridir**; kendi derslerini sona ekle.

| Alan | Hata | Kalıcı kural |
|---|---|---|
| Mutfak / elektrik | Priz cihazın tam arkasında | Komşu dolaba al, montaj kılavuzunu oku |
| Tavan / perde | Perde cebi unutuldu | Kesitte doğrama üstü ve rayı çiz |
| Kapı | Kanat radyatöre ya da dolaba çarpıyor | Açılım yayını kulpla birlikte çiz |
| Banyo | Niş şafta denk geldi | Kırmadan önce duvar kesitini doğrula |
| Zemin | Kaplama kalınlık farkı eşik yaptı | Bitmiş kot tablosunu şaptan önce çıkar |
| Aydınlatma | Spot dolap kapağına denk | Tavan planını mobilyayla üst üste bindir |
| Akustik | Darbe sesine yalnız alt tavanda çözüm arandı | Kaynağında çöz ya da beklentiyi yazılı bildir |
| Sipariş | Uzun teslimli ürün geç sipariş edildi | İş programına sipariş tarihi yaz |
| Onay | Ek iş sözlü yapıldı | Değişiklik talebi onaylanmadan uygulama yok |
| Ölçü | Mobilya projeden ölçüyle imal edildi | Kaplamalar bitince yerinde ölç |

## Yeni ders
```
### YYYY-AA-GG · başlık
- Mahal / disiplin:
- Ne oldu:
- Kök neden:
- Kalıcı kural:
```

---
<!-- 06-Hafiza/KARAR-DEFTERI.md -->
# Karar defteri
Ofis standardı haline gelen tercihler. Müşteri ve proje adı yazma.

| Tarih | Karar | Gerekçe | Ne zaman yeniden bakılır |
|---|---|---|---|

---
<!-- 06-Hafiza/OFIS-STANDARTLARI.md -->
# Ofis standartları (kendine göre doldur)
- Klasör ve dosya adı düzeni: `KOD_ASAMA_PAFTA_R00_YYYYAAGG`
- Katman ve çizgi kalınlığı düzeni:
- Pafta antedi:
- Revizyon kuralı:
- Yedekleme:
- Müşteriye yazışma kanalı:
