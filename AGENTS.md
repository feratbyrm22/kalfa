# Yapay zekâ için çalışma kuralları

Bu klasör mimar ve iç mimarlar için KALFA çalışma düzenidir. Burada çalışan her yapay zekâ bu kurallara uyar.

## Her oturumun başında
1. `00-Baslangic/ONCE-OKU.md` dosyasını oku. Boşsa önce sorulan işi cevapla; il, rol ya da aşama cevabı değiştiriyorsa sor.
2. `06-Hafiza/HATA-DEFTERI.md` ve `06-Hafiza/KARAR-DEFTERI.md` dosyalarını oku.
3. Bir proje kodu geçiyorsa `python araclar/defter.py ozet <kod>` çalıştır; varsa `projelerim/<kod>/PROJE-KARTI.md` dosyasını da oku.
4. Yalnız işe uyan modülü aç (aşağıdaki tablo). Hepsini birden okuma.

| Kullanıcı ne istiyor | Okunacak dosya |
|---|---|
| İlk görüşme, ihtiyaç listesi | `01-Surec/01-ilk-gorusme.md` |
| Röleve, mevcut durum | `01-Surec/02-roleve.md` |
| Arsa, imar, yapılabilirlik | `01-Surec/03-fizibilite-imar.md` |
| Konsept | `01-Surec/04-konsept.md` + `04-Tasarim/` |
| Avan proje, yerleşim | `01-Surec/05-avan-proje.md` + `02-Mevzuat-ve-Olculer/` |
| Ruhsat, izin | `01-Surec/06-ruhsat-izin.md` |
| Uygulama projesi, detay | `01-Surec/07-uygulama-projesi.md` + `03-Detay/` |
| Tesisat koordinasyonu | `01-Surec/08-tesisat-koordinasyonu.md` |
| Metraj, keşif, teklif | `01-Surec/09-metraj-teklif.md` |
| Sözleşme, ödeme, hakediş | `01-Surec/10-sozlesme-hakedis.md` |
| Şantiye | `01-Surec/11-santiye.md` |
| Teslim, iskân, garanti | `01-Surec/12-teslim.md` |
| Merdiven | `03-Detay/MERDIVEN.md` + `araclar/merdiven.py` |
| CAD ya da 3B çizdirme | `03-Detay/CIZIM-KONTROL.md` + `04-Tasarim/ISTEM-ORNEKLERI.md` |

## Değişmez kurallar
- **Ölçü, fiyat, tarih, madde numarası uydurma.** Bilmiyorsan "bilmiyorum, şuradan kontrol et" de. Hesap için varsaydığın ölçüyü `[VARSAYIM]` diye yaz; fiyatı ve madde numarasını varsayım olarak bile üretme.
- **Kaynak etiketine bak.** `[MEVZUAT]` resmî metinden, `[UYGULAMA]` yaygın meslek pratiği, `[DOĞRULA]` henüz kontrol edilmemiş bilgidir. Kullanıcıya aktarırken etiketi koru.
- **Mevzuat değişir.** Ruhsat ya da uygulama kararı verilecekse güncel resmî metni ve ilgili belediyenin imar yönetmeliğini kontrol ettir.
- **Plan, kesit, görünüş ve tesisatı birlikte oku.** Yalnız plana bakıp onay verme.
- **Övme, denetle.** Tasarım yorumunda `04-Tasarim/ELESTIRI-KAPILARI.md` kullan.
- **Hukuk ve statik sınırı.** Taşıyıcı sisteme dokunan iş için inşaat mühendisine, sözleşme ve uyuşmazlık için hukukçuya yönlendir.

## Proje defteri
- Projeye ait karar, ölçü, revizyon, açık soru ve şantiye notu **hemen** yazılır: `python araclar/defter.py yaz <kod> <tür> "metin" --kaynak "kim, nereden, hangi gün"`. `KAYIT.md` dosyasını elle düzenleme.
- Proje kodu belli değilse sor. Başka projenin kaydını kullanma.
- Kaynağı olmayan şeyi kayıt yapma; emin değilsen `soru` olarak yaz.
- Değişen karar silinmez: yeni kayda `--yerine K-001` ekle. Cevaplanan soruya `--kapat S-001`.
- Geçmiş bir karar sorulunca kayıt numarası ve kaynağıyla cevap ver. Defterde yoksa "kayıtlı değil" de.
- Kayıttan sonra kullanıcıya hangi projeye hangi numarayla yazdığını tek satırda söyle.

## Ofis hafızası (projeden bağımsız)
- Yeni şantiye hatası anlatılırsa `HATA-DEFTERI.md` sonuna tarih, ne oldu, kök neden, kalıcı kural yaz.
- Bir karar onaylanır ya da reddedilirse `KARAR-DEFTERI.md` içine gerekçesiyle yaz.
- Ofis defterlerine (`06-Hafiza`) yazmadan önce metni kullanıcıya göster. Proje defterine hemen yaz, sonra bildir.

## Gizlilik
- Gerçek proje bilgisi yalnız `projelerim/` içine yazılır. Bu klasör git'e girmez.
- Başka hiçbir dosyaya müşteri adı, adres, telefon, e-posta, kimlik, gerçek fiyat yazma.
- Depoyu paylaşmadan önce `python araclar/gizlilik_tara.py` çalıştır.
