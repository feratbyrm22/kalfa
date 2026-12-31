#!/usr/bin/env python3
"""Depoyu paylaşmadan önce kişisel bilgi taraması.

Kendi yasaklı kelimelerini (müşteri, proje, firma adları) her satıra bir tane
olacak şekilde projelerim/yasakli.txt dosyasına yaz. Bu dosya git'e girmez.
Tarama bir yardımcıdır; yine de gözle kontrol et.
"""
import pathlib
import re
import subprocess
import sys

KURALLAR = {
    "e-posta": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "telefon": r"(?<!\d)(?:\+90|0)[\s-]?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\d)",
    "kimlik benzeri sayı": r"(?<!\d)[1-9]\d{10}(?!\d)",
    "IBAN": r"\bTR\d{2}(?:\s?\d{4}){5}\s?\d{2}\b",
    "bilgisayar yolu": r"[A-Za-z]:\\Users\\|/home/\w+/|/Users/\w+/",
    "anahtar": r"\b(?:sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{30,}|AIza[\w-]{30,})",
    "fiyat": r"\d[\d.,]*\s?(?:TL\b|₺|USD\b|EUR\b)",
}
IZINLI = {"noreply@anthropic.com"}


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def main():
    kok = pathlib.Path(git("rev-parse", "--show-toplevel").strip())
    ozel = kok / "projelerim" / "yasakli.txt"
    yasakli = [s.strip().casefold() for s in ozel.read_text(encoding="utf-8").splitlines() if s.strip()] if ozel.exists() else []
    bulgu = []
    dosyalar = git("-C", str(kok), "ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0")
    for ad in filter(None, dosyalar):
        metin = (kok / ad).read_text(encoding="utf-8", errors="ignore")
        for no, satir in enumerate(metin.splitlines(), 1):
            for tur, desen in KURALLAR.items():
                for m in re.finditer(desen, satir):
                    if m.group() not in IZINLI:
                        bulgu.append(f"{ad}:{no}: {tur}: {m.group()[:6]}...")
            bulgu += [f"{ad}:{no}: yasaklı kelime" for y in yasakli if y in satir.casefold()]
    yazarlar = git("-C", str(kok), "log", "--all", "--format=%ae%n%ce").split()
    for e in sorted(set(yazarlar)):
        if not e.endswith("@users.noreply.github.com"):
            bulgu.append("git geçmişi: kişisel görünen e-posta var (GitHub noreply adresi kullan)")
            break
    print("\n".join(bulgu) if bulgu else "Temiz: bilinen kalıplarda bir şey bulunmadı.")
    return 1 if bulgu else 0


if __name__ == "__main__":
    sys.exit(main())
