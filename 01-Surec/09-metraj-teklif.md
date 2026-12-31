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
