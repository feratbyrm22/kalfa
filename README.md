# KALFA: mimarın çalışma ve kayıt düzeni

Yapay zekâ her yeni sohbette işini baştan sorar. Bu depo ona bir mimarın çalışma düzenini öğretir: **ilk görüşmeden teslime 12 aşama**, kontrol listeleri, kaynak etiketli imar ölçüleri, detay kontrolleri, boş şablonlar, hazır komutlar ve senin hatalarınla büyüyen bir hafıza.

Hepsi düz yazı dosyasıdır. İndir, yapay zekâna okut, kullan.

## Hemen dene
`TEK-DOSYA/kalfa.md` dosyasını sohbete ekle ve yaz: *"Banyo yenileme işi aldım, nereden başlayalım?"*

Klasörle kullanım ve komutlar için `00-Baslangic/KURULUM.md`.

## Proje defteri
Her projenin karar, ölçü, revizyon, açık soru ve şantiye kaydı kendi klasöründe, numarası ve kaynağıyla durur. Claude Code'da proje kodunu yazınca özeti kendiliğinden gelir, unutulan kayıt bir kez hatırlatılır. Sınırları ve **yedek** için `projelerim/OKU.md`: kayıtlar git'e girmez, yedeğini sen alırsın.

## İçinde ne var
| Klasör | İçerik |
|---|---|
| `00-Baslangic` | Kurulum, profilin, komutlar, kaynak etiketleri |
| `01-Surec` | Görüşme → röleve → imar → konsept → avan → ruhsat → uygulama → tesisat → metraj/teklif → sözleşme/hakediş → şantiye → teslim |
| `02-Mevzuat-ve-Olculer` | İmar ölçüleri, yangın, kullanım ölçüleri, erişilebilirlik |
| `03-Detay` | Islak hacim, tavan, duvar ve zemin, kapı ve mobilya, ışık ve akustik, merdiven, yapay zekâ ile çizim sırası |
| `04-Tasarim` | Tasarım dili ve 6 kapılı eleştiri |
| `05-Sablonlar` | Proje kartından teslim tutanağına boş formlar |
| `06-Hafiza` | Hata ve karar defteri, ofis standartları, haftalık bakım |
| `07-Ornek-Proje` | Hayalî bir işin baştan sona akışı |
| `araclar` | Proje defteri (kayıt, kontrol, yedek), Merdiven hesabı ve kesiti, pafta setleri arası kot karşılaştırma, DXF duvar metrajı, oda metrajı, gizlilik taraması |
| `projelerim` | Senin gerçek işlerin. Git'e girmez |

## Sınırlar
Ruhsat onayı, statik hesap ve hukuki görüş yerine geçmez. Ağırlıklı olarak Türkiye için yazıldı. Mevzuat 31.12.2026 itibarıyla derlendi; `[DOĞRULA]` etiketli maddeler teyit ister. Yanlış gördüğün bir ölçü varsa kaynağıyla birlikte bildir.

## Gizlilik
Gerçek müşteri bilgisi yazma. Yapay zekâya okuttuğun her şey o hizmete gönderilir. Kendi kopyanı paylaşmadan önce `python araclar/gizlilik_tara.py` çalıştır.

## Lisans
MIT
