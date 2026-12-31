#!/usr/bin/env python3
"""Modülleri sohbete yapıştırılacak tek dosyada birleştirir."""
import pathlib

KOK = pathlib.Path(__file__).resolve().parent.parent
GIRIS = """# KALFA (tek dosya)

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
"""
KLASORLER = ["01-Surec", "02-Mevzuat-ve-Olculer", "03-Detay", "04-Tasarim", "05-Sablonlar", "06-Hafiza"]

parcalar = [GIRIS]
for k in KLASORLER:
    for p in sorted((KOK / k).glob("*.md")):
        parcalar.append(f"\n---\n<!-- {p.relative_to(KOK).as_posix()} -->\n" + p.read_text(encoding="utf-8"))
hedef = KOK / "TEK-DOSYA" / "kalfa.md"
hedef.write_text("".join(parcalar), encoding="utf-8", newline="\n")
print(hedef.stat().st_size, "bayt")
