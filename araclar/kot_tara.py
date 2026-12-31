#!/usr/bin/env python3
"""Pafta setleri arasında kot karşılaştırma.

Kullanım: python araclar/kot_tara.py eski-kesit.pdf yeni-kesit.pdf tesisat.pdf
PDF için: pip install pymupdf. Düz metin (.txt) de okur.

+3,20 / -0,45 / ±0,00 biçimindeki yazıları sayar; bir dosyada olup diğerinde olmayanları listeler.
Fark bulmak "hata var" demek değildir: paftaları açıp tarih, revizyon ve mahal üzerinden doğrula.
Binlik ayraçlı kotlar (+1.250,00) okunmaz. Taranmış (resim) PDF'te yazı okunamaz.
"""
import collections
import pathlib
import re
import sys

KOT = re.compile(r"(?<![\w.,+\-])([+\-±−])\s?(\d{1,3}[.,]\d{1,3})(?![\d.,]*\d)(?!\s?m[²³23])")


def sayfalar(yol):
    if yol.lower().endswith(".pdf"):
        import pymupdf
        with pymupdf.open(yol) as d:
            return [p.get_text() for p in d]
    return [pathlib.Path(yol).read_text(encoding="utf-8", errors="ignore")]


def tara(metinler):
    bulunan = collections.defaultdict(set)
    for no, metin in enumerate(metinler, 1):
        for isaret, sayi in KOT.findall(metin):
            v = float(sayi.replace(",", "."))
            bulunan[-v if isaret in "-−" else v].add(no)
    return bulunan


def main(yollar):
    yok = [y for y in yollar if not pathlib.Path(y).is_file()]
    if yok:
        sys.exit('Dosya bulunamadı: ' + ', '.join(yok))
    sonuc = {y: tara(sayfalar(y)) for y in yollar}
    for y, b in sonuc.items():
        print(f"== {pathlib.Path(y).name}: " + (", ".join(f"{k:+.2f} (s.{','.join(map(str, sorted(b[k])))})" for k in sorted(b)) or "kot yazısı bulunamadı"))
    tum = set().union(*sonuc.values())
    fark = [k for k in sorted(tum) if any(k not in b for b in sonuc.values())]
    print("\nHer dosyada olmayan kotlar (tek tek kontrol et):")
    for k in fark:
        print(f"  {k:+.2f}  var: {', '.join(pathlib.Path(y).name for y, b in sonuc.items() if k in b)}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1:])
