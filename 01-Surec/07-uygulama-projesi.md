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
