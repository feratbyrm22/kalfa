#!/usr/bin/env python3
"""Proje defteri: her projenin kaydı kendi klasöründe, kaynağıyla.

  python araclar/defter.py ac PRJ-001 "daire yenileme"
  python araclar/defter.py yaz PRJ-001 karar "Tezgah kuvars" --kaynak "müşteri, 12.01 toplantısı"
  python araclar/defter.py yaz PRJ-001 karar "Tezgah granit" --kaynak "müşteri mesajı" --yerine K-001
  python araclar/defter.py ozet PRJ-001        geçerli kayıtlar ve açık sorular
  python araclar/defter.py ara tezgah          bütün projelerde arar, proje koduyla gösterir
  python araclar/defter.py kontrol             bozuk, kaynaksız, karışmış, unutulmuş kayıt
  python araclar/defter.py yedek D:/yedekler   projelerim klasörünü depo DIŞINA zipler

Türler: karar, olcu, revizyon, soru, santiye. Kayıt silinmez; yenisi --yerine ile eskisinin yerine geçer.
Cevaplanan soru: yeni kayda --kapat S-001 ekle.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys
import zipfile

KOK = pathlib.Path(__file__).resolve().parent.parent
PROJELER = KOK / "projelerim"
DURUM = PROJELER / ".durum"
TURLER = {"karar": "K", "olcu": "O", "revizyon": "R", "soru": "S", "santiye": "T"}
KOD = re.compile(r"(?<![\w-])([A-Za-z]{2,5}-\d{2,4})(?![\w-])")
SATIR = re.compile(r"^- (?P<no>[KORST]-\d+) \| (?P<tarih>\d{4}-\d{2}-\d{2}) \| (?P<tur>\w+) \| (?P<metin>[^|]+?)"
                   r" \| kaynak: (?P<kaynak>[^|]+?)(?: \| yerine: (?P<yerine>[KORST]-\d+))?(?: \| kapatir: (?P<kapatir>S-\d+))?$")


def projeler():
    return sorted(p.name for p in PROJELER.iterdir() if p.is_dir() and KOD.fullmatch(p.name)) if PROJELER.exists() else []


def oku(kod):
    """Döner: (kayıtlar, okunamayan satırlar)."""
    yol = PROJELER / kod / "KAYIT.md"
    kayit, bozuk = [], []
    if yol.exists():
        for no, s in enumerate(yol.read_text(encoding="utf-8-sig").splitlines(), 1):
            s = s.strip()
            if not s or s.startswith("#"):
                continue
            m = SATIR.match(s)
            if m:
                kayit.append(m.groupdict())
            else:
                bozuk.append((no, s))
    return kayit, bozuk


def proje_var(kod):
    kod = kod.upper()
    if kod not in projeler():
        sys.exit(f"{kod} diye bir proje yok. Olanlar: {', '.join(projeler()) or 'hiç'}. Açmak için: defter.py ac {kod} \"tip\"")
    return kod


def ac(kod, tip):
    kod = kod.upper()
    if not KOD.fullmatch(kod):
        sys.exit("Proje kodu PRJ-001 biçiminde olmalı (müşteri adı yazma).")
    yol = PROJELER / kod
    if yol.exists():
        sys.exit(f"{kod} zaten var.")
    yol.mkdir(parents=True)
    (yol / "KAYIT.md").write_text(f"# {kod} kayıtları ({tip})\n\n", encoding="utf-8")
    print(f"{kod} açıldı.")


def yaz(kod, tur, metin, kaynak, yerine=None, kapat=None):
    kod = proje_var(kod)
    temiz = lambda v: " ".join(v.replace("|", "/").split())
    metin, kaynak = temiz(metin), temiz(kaynak)
    if not metin or not kaynak:
        sys.exit("Metin ve kaynak boş olamaz. Kaynak: kim söyledi ya da nereden okundu, hangi gün.")
    diger = [k for k in KOD.findall(metin.upper()) if k != kod and k in projeler()]
    if diger:
        sys.exit(f"Yazılmadı: metinde başka proje kodu var ({', '.join(diger)}). Doğru projeye yaz.")
    kayit, _ = oku(kod)
    numaralar = {k["no"] for k in kayit}
    for ref in (yerine, kapat):
        if ref and ref not in numaralar:
            sys.exit(f"Yazılmadı: {kod} içinde {ref} yok.")
    on = TURLER[tur]
    no = f"{on}-{1 + max((int(k['no'][2:]) for k in kayit if k['no'][0] == on), default=0):03d}"
    satir = f"- {no} | {datetime.date.today()} | {tur} | {metin} | kaynak: {kaynak}"
    satir += (f" | yerine: {yerine}" if yerine else "") + (f" | kapatir: {kapat}" if kapat else "")
    yol = PROJELER / kod / "KAYIT.md"
    eski = yol.read_text(encoding="utf-8-sig")
    yol.write_text(eski + ("" if eski.endswith("\n") else "\n") + satir + "\n", encoding="utf-8")
    print(f"{kod} {no} yazıldı.")


def ozet(kod):
    kayit, bozuk = oku(kod)
    eski = {k["yerine"] for k in kayit} | {k["kapatir"] for k in kayit}
    gecerli = [k for k in kayit if k["no"] not in eski]
    cikti = [f"## {kod}: geçerli kayıtlar ({len(gecerli)})"]
    for tur in ("soru", "karar", "olcu", "revizyon", "santiye"):
        for k in gecerli:
            if k["tur"] == tur:
                ek = f"; {k['yerine']} yerine geçti" if k["yerine"] else ""
                cikti.append(f"- {k['no']} [{'AÇIK SORU' if tur == 'soru' else tur}] {k['metin']} (kaynak: {k['kaynak']}; {k['tarih']}{ek})")
    if bozuk:
        cikti.append(f"UYARI: {len(bozuk)} satır okunamadı, `defter.py kontrol` çalıştır.")
    return "\n".join(cikti)


def ara(kelime):
    bulunan = [f"{p} {k['no']} {k['metin']} (kaynak: {k['kaynak']}; {k['tarih']})"
               for p in projeler() for k in oku(p)[0] if kelime.casefold() in (k["metin"] + k["kaynak"]).casefold()]
    print("\n".join(bulunan) or "Bulunamadı.")


def kontrol():
    bulgu = []
    for p in projeler():
        kayit, bozuk = oku(p)
        bulgu += [f"{p}: satır {no} okunamadı (biçim bozuk ya da kaynak yok): {s[:60]}" for no, s in bozuk]
        numara = [k["no"] for k in kayit]
        bulgu += [f"{p}: {n} iki kez yazılmış" for n in sorted({n for n in numara if numara.count(n) > 1})]
        for k in kayit:
            for alan in ("yerine", "kapatir"):
                if k[alan] and k[alan] not in numara:
                    bulgu.append(f"{p}: {k['no']} olmayan {k[alan]} kaydını gösteriyor")
            for d in KOD.findall((k["metin"] + " " + k["kaynak"]).upper()):
                if d != p and d in projeler():
                    bulgu.append(f"{p}: {k['no']} içinde {d} geçiyor, yanlış projeye yazılmış olabilir")
        if not kayit and not bozuk:
            bulgu.append(f"{p}: hiç kayıt yok")
    for f in DURUM.glob("*.json") if DURUM.exists() else []:
        for kod, sayi in json.loads(f.read_text(encoding="utf-8")).get("unutulan", {}).items():
            if len(oku(kod)[0]) > sayi:      # sonradan yazılmış
                continue
            bulgu.append(f"{kod}: bir oturumda karar ya da ölçü söylendi ama kayıt yazılmadı ({datetime.date.fromtimestamp(f.stat().st_mtime)})")
    print("\n".join(bulgu) or "Sorun bulunmadı.")
    return 1 if bulgu else 0


def yedek(hedef):
    hedef = pathlib.Path(hedef).expanduser().resolve()
    if hedef == KOK or KOK in hedef.parents:
        sys.exit("Yedek klasörü depo dışında olmalı (başka disk ya da bulut klasörü).")
    hedef.mkdir(parents=True, exist_ok=True)
    zipyol = hedef / f"projelerim-{datetime.datetime.now():%Y%m%d-%H%M%S}.zip"
    with zipfile.ZipFile(zipyol, "w", zipfile.ZIP_DEFLATED) as z:
        for f in PROJELER.rglob("*"):
            if f.is_file() and DURUM not in f.parents:
                z.write(f, f.relative_to(KOK))
    print("Yedek yazıldı:", zipyol)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = a.add_subparsers(dest="is_", required=True)
    s = alt.add_parser("ac"); s.add_argument("kod"); s.add_argument("tip", nargs="?", default="proje")
    s = alt.add_parser("yaz"); s.add_argument("kod"); s.add_argument("tur", choices=TURLER); s.add_argument("metin")
    s.add_argument("--kaynak", required=True); s.add_argument("--yerine"); s.add_argument("--kapat")
    s = alt.add_parser("ozet"); s.add_argument("kod")
    s = alt.add_parser("ara"); s.add_argument("kelime")
    alt.add_parser("kontrol")
    s = alt.add_parser("yedek"); s.add_argument("hedef")
    v = a.parse_args()
    if v.is_ == "ac":
        ac(v.kod, v.tip)
    elif v.is_ == "yaz":
        yaz(v.kod, v.tur, v.metin, v.kaynak, v.yerine, v.kapat)
    elif v.is_ == "ozet":
        print(ozet(proje_var(v.kod)))
    elif v.is_ == "ara":
        ara(v.kelime)
    elif v.is_ == "kontrol":
        return kontrol()
    else:
        yedek(v.hedef)


if __name__ == "__main__":
    for akis in (sys.stdout, sys.stderr):
        akis.reconfigure(encoding="utf-8")
    sys.exit(main())
