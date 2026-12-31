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
