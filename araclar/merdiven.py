#!/usr/bin/env python3
"""Düz kollu, iki kollu (U) betonarme merdiven: ölçü ver, hesaplasın, kesit çizsin.

Kullanım: python araclar/merdiven.py --kat 300 --kol 120 --asansor [--zemin 8 --basamak 5] [--svg kesit.svg]
Ölçüler cm. Zemin ve basamak: kaplama dahil bitiş katmanı kalınlığı.
Kapsam dışı: döner/balansmanlı, çelik, ahşap, üç kollu; kaçış merdiveni (yangın yönetmeliği ayrıca).
"""
import argparse
import math


def hesapla(kat, kol, asansor, zemin=8.0, basamak=5.0, ortak=True, kol_min=None):
    rmax = 18.0 if asansor else 16.0                # PAİY md.31
    kol_min = kol_min or (120 if ortak else 100)    # ticari yapıda 150 ver
    n = math.ceil(kat / min(17.5, rmax) - 1e-9)
    n += n % 2                                      # iki eşit kol
    h = kat / n
    b = max(27, round(62 - 2 * h))
    fark = zemin - basamak                          # ilk ve son BETON rıht bu kadar ayarlanır
    u = []
    if kol < kol_min:
        u.append(f"kol {kol:g} cm < en az {kol_min:g} cm")
    if not 60 <= 2 * h + b <= 64:
        u.append("2a+b 60-64 dışında")
    if h > rmax + 1e-9:
        u.append("rıht sınırı aşıldı")
    if n // 2 > 17:
        u.append("bir kolda 17 rıhttan fazla: ara sahanlık düşün")
    ilk, son = h + fark, h - fark
    if min(ilk, son) <= 0:
        u.append("kaplama farkı rıhttan büyük")
    assert abs(ilk + (n - 2) * h + son - kat) < 1e-6   # beton rıhtların toplamı = kat yüksekliği
    return dict(n=n, n1=n // 2, h=h, b=b, formul=2 * h + b, ilk=ilk, son=son, uyari=u)


def svg(r, yol, korkuluk=110):
    n1, h, b = r["n1"], r["h"], r["b"]
    x0, z1 = (n1 - 1) * b, n1 * h
    w, yuk = x0 + 200, z1 + korkuluk + 80
    P = lambda x, y: f"{x + 60:.1f},{yuk - 30 - y:.1f}"
    pts = [(0, 0)]
    for k in range(1, n1 + 1):
        pts.append((b * (k - 1), k * h))
        pts.append((b * k if k < n1 else x0 + 100, k * h))
    top = lambda x: h + (h / b) * x + korkuluk
    yazi = f"{r['n']} rıht x {h:.2f} cm, basamak {b} cm, 2a+b = {r['formul']:.1f} | bu kol {n1} rıht"
    with open(yol, "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {yuk:.0f}" font-family="sans-serif">'
                f'<rect width="100%" height="100%" fill="white"/>'
                f'<polyline fill="none" stroke="black" stroke-width="2" points="{" ".join(P(*p) for p in pts)}"/>'
                f'<polyline fill="none" stroke="#b33" stroke-width="2" points="{P(0, top(0))} {P(x0, top(x0))}"/>'
                f'<path fill="none" stroke="#b33" d="M{P(0, h)} L{P(0, top(0))} M{P(x0, z1)} L{P(x0, top(x0))}"/>'
                f'<text x="10" y="18" font-size="10">{yazi}</text>'
                f'<text x="10" y="32" font-size="10">korkuluk {korkuluk} cm | örnek kesit, uygulama projesi değildir</text></svg>')


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--kat", type=float, required=True, help="bitmiş kattan bitmiş kata, cm")
    a.add_argument("--kol", type=float, required=True, help="kol genişliği, cm")
    a.add_argument("--asansor", action="store_true")
    a.add_argument("--daire-ici", action="store_true")
    a.add_argument("--kol-min", type=float)
    a.add_argument("--zemin", type=float, default=8)
    a.add_argument("--basamak", type=float, default=5)
    a.add_argument("--svg")
    v = a.parse_args()
    if not 150 <= v.kat <= 700 or v.kol <= 0:
        a.error("kat yüksekliği 150-700 cm, kol genişliği pozitif olmalı")
    r = hesapla(v.kat, v.kol, v.asansor, v.zemin, v.basamak, not v.daire_ici, v.kol_min)
    print(f"Rıht sayısı {r['n']} ({r['n1']} + {r['n1']}), rıht {r['h']:.2f} cm, basamak {r['b']} cm, 2a+b = {r['formul']:.1f}")
    print(f"İlk beton rıht {r['ilk']:.2f} cm, son beton rıht {r['son']:.2f} cm (bitmiş rıhtlar eşit kalır)")
    print("\n".join("UYARI: " + u for u in r["uyari"]) or "Kontrol edilen sınırlarda uyarı yok.")
    print("Kontrol edilmeyen: sahanlık derinliği, baş yüksekliği. Konut dışı yapıda --kol-min 150, daire içinde --daire-ici ver.")
    if v.svg:
        svg(r, v.svg)
        print("Kesit yazıldı:", v.svg)


if __name__ == "__main__":
    main()
