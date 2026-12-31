#!/usr/bin/env python3
"""Oda ölçülerinden zemin, duvar ve süpürgelik metrajı. Fiyat hesaplamaz.

Kullanım: python araclar/metraj.py araclar/ornek-odalar.csv
Sütunlar: mahal,en,boy,yukseklik,kapi_m2,pencere_m2,kapi_genislik  (metre)
"""
import csv
import sys


def sayi(v):
    return float((v or "0").strip().replace(",", "."))


def hesapla(satir):
    en, boy, h = (sayi(satir[k]) for k in ("en", "boy", "yukseklik"))
    kapi, pencere, kapi_g = (sayi(satir.get(k)) for k in ("kapi_m2", "pencere_m2", "kapi_genislik"))
    if min(en, boy, h) <= 0 or min(kapi, pencere, kapi_g) < 0:
        raise ValueError(f"{satir['mahal']}: ölçüler eksik ya da hatalı")
    cevre = 2 * (en + boy)
    duvar = cevre * h - kapi - pencere
    if duvar < 0 or kapi_g > cevre:
        raise ValueError(f"{satir['mahal']}: boşluklar duvardan büyük")
    return en * boy, duvar, cevre - kapi_g


def main(yol):
    toplam = [0.0, 0.0, 0.0]
    print(f"{'Mahal':<14}{'Zemin m2':>10}{'Duvar m2':>10}{'Süpürgelik m':>14}")
    with open(yol, encoding="utf-8-sig", newline="") as f:
        for satir in csv.DictReader(f):
            d = hesapla(satir)
            toplam = [t + x for t, x in zip(toplam, d)]
            print(f"{satir['mahal']:<14}{d[0]:>10.2f}{d[1]:>10.2f}{d[2]:>14.2f}")
    print(f"{'TOPLAM':<14}{toplam[0]:>10.2f}{toplam[1]:>10.2f}{toplam[2]:>14.2f}")
    print("Dikdörtgen oda varsayılır. Fire dahil değildir.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
