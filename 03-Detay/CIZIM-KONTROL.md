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
