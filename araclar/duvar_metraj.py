#!/usr/bin/env python3
"""DXF duvar katmanından aks uzunluğu: duvarın iki yüzünü tek sayar.

Kullanım: python araclar/duvar_metraj.py plan.dxf --katman DUVAR [--kalinlik 30] [--birim cm]
--birim verilmezse çizim dosyasındaki birim okunur; dosyada yoksa sorar.
Boyu duvar kalınlığından kısa çizgiler (söve ucu) sayılmaz. ARC, eski tip POLYLINE ve yaylı parçalar doğru ölçülmez.
Gerekli: pip install ezdxf. DWG ise önce DXF olarak kaydet. Dosyaya yazmaz, yalnız okur.

Sınırlar: yalnız LINE ve düz LWPOLYLINE; blok ve dış referans içindekileri SAYMAZ (kaç tane olduğunu söyler).
Aralarında --kalinlik'ten az boşluk olan paralel, üst üste gelen çizgiler tek duvar sayılır.
Köşelerde uzun (dış) yüzü aldığı için aks boyu biraz fazla çıkabilir.
Sonucu bir kattaki birkaç duvarı elle ölçerek sına.
"""
import argparse
import math


def aks_uzunlugu(parcalar, kalinlik):
    """parcalar: [(x1, y1, x2, y2)]. Döner: (ham uzunluk, aks uzunluğu)."""
    ham, gruplar = 0.0, []
    for x1, y1, x2, y2 in parcalar:
        boy = math.hypot(x2 - x1, y2 - y1)
        if boy < 1e-9:
            continue
        ham += boy
        a = math.atan2(y2 - y1, x2 - x1) % math.pi
        if math.pi - a < math.radians(1):
            a = 0.0
        gruplar.append((a, x1, y1, x2, y2))
    gruplar.sort()
    acilar = []                                   # aynı doğrultudaki çizgiler
    for g in gruplar:
        if acilar and g[0] - acilar[-1][-1][0] <= math.radians(1):
            acilar[-1].append(g)
        else:
            acilar.append([g])
    toplam = 0.0
    for grup in acilar:
        a = grup[0][0]
        ux, uy = math.cos(a), math.sin(a)
        ogeler = []
        for _, x1, y1, x2, y2 in grup:
            s, e = sorted((x1 * ux + y1 * uy, x2 * ux + y2 * uy))
            ogeler.append((((x1 + x2) * -uy + (y1 + y2) * ux) / 2, s, e))
        ogeler.sort()
        bantlar = []                              # [ilk yüzün konumu, aralıklar]
        for konum, s, e in ogeler:
            for b in bantlar:
                if konum - b[0] <= kalinlik and any(min(e, be) - max(s, bs) > 0 for bs, be in b[1]):
                    b[1].append((s, e))
                    break
            else:
                bantlar.append([konum, [(s, e)]])
        for _, araliklar in bantlar:
            araliklar.sort()
            bas, son = araliklar[0]
            for s, e in araliklar[1:]:
                if s <= son + 1e-6:
                    son = max(son, e)
                else:
                    toplam += son - bas
                    bas, son = s, e
            toplam += son - bas
    return ham, toplam


def oku(doc, katman):
    parcalar, blok, yayli = [], 0, 0
    for e in doc.modelspace():
        if e.dxftype() == "INSERT":
            blok += 1
        elif e.dxf.layer.casefold() != katman.casefold():
            continue
        elif e.dxftype() == "LINE":
            parcalar.append((e.dxf.start.x, e.dxf.start.y, e.dxf.end.x, e.dxf.end.y))
        elif e.dxftype() == "LWPOLYLINE":
            yayli += any(b for _, _, b in e.get_points("xyb"))
            p = [(x, y) for x, y in e.get_points("xy")]
            if e.closed:
                p.append(p[0])
            parcalar += [(*p[i], *p[i + 1]) for i in range(len(p) - 1)]
        else:
            yayli += 1
    return parcalar, blok, yayli


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("dxf")
    a.add_argument("--katman", required=True)
    a.add_argument("--birim", choices=["mm", "cm", "m"])
    a.add_argument("--kalinlik", type=float, default=30, help="en kalın duvar, cm")
    v = a.parse_args()
    import ezdxf
    doc = ezdxf.readfile(v.dxf)
    birim = v.birim or {4: "mm", 5: "cm", 6: "m"}.get(doc.header.get("$INSUNITS", 0))
    if not birim:
        a.exit(1, "Çizim birimi dosyada yok: --birim mm, cm ya da m yaz.\n")
    k = {"mm": 0.1, "cm": 1, "m": 100}[birim]
    parcalar, blok, yayli = oku(doc, v.katman)
    parcalar = [tuple(c * k for c in p) for p in parcalar]
    duvar = [p for p in parcalar if math.hypot(p[2] - p[0], p[3] - p[1]) > v.kalinlik]
    if not duvar:
        a.exit(1, f"'{v.katman}' katmanında duvar çizgisi bulunamadı.\n")
    ham, aks = aks_uzunlugu(duvar, v.kalinlik)
    print(f"Birim: {birim}, en kalın duvar: {v.kalinlik:g} cm (daha kalın duvar varsa --kalinlik büyüt, yoksa iki kez sayılır)")
    print(f"Ham çizgi: {ham / 100:.2f} m")
    print(f"Duvar aksı (iki yüz tek): {aks / 100:.2f} m")
    if len(parcalar) > len(duvar):
        print(f"{len(parcalar) - len(duvar)} kısa çizgi (söve ucu vb.) sayılmadı.")
    if yayli:
        print(f"UYARI: {yayli} yay ya da desteklenmeyen nesne var; sonuca güvenmeden elle kontrol et.")
    if blok:
        print(f"UYARI: modelde {blok} blok/dış referans var; içlerindeki duvarlar sayılmadı.")


if __name__ == "__main__":
    main()
