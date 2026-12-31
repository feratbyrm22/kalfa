#!/usr/bin/env python3
"""Claude Code kancaları (.claude/settings.json). Elle çalıştırılmaz.

basla : oturum açılınca proje listesini verir.
soru  : mesajda proje kodu geçince o projenin özetini getirir.
bitir : karar ya da ölçü söylendi ama kayıt yazılmadıysa bir kez durdurup hatırlatır.
"""
import json
import re
import sys

import defter

IZ = re.compile(r"karar|onayla|onaylad|seçti|seçildi|olsun|olacak|istiyor|istemiyor|vazgeç|değişti|değiştir|revize|ölçtüm|ölçtük|"
                r"\d\s?(cm|mm|m2|m²|metre)\b", re.I)


def sayilar(kodlar):
    return {k: len(defter.oku(k)[0]) for k in kodlar}


def durum_yolu(veri):
    defter.DURUM.mkdir(parents=True, exist_ok=True)
    return defter.DURUM / (re.sub(r"\W", "", str(veri.get("session_id", "oturum"))) + ".json")


def durum_oku(yol):
    return json.loads(yol.read_text(encoding="utf-8")) if yol.exists() else {}


def basla(veri):
    p = defter.projeler()
    if p:
        print("Kayıtlı projeler: " + ", ".join(p) + ". Kayıt yalnız `python araclar/defter.py yaz` ile yazılır; "
              "proje kodu belli değilse sor, tahmin etme.")


def soru(veri):
    metin = veri.get("prompt", "")
    gecen = list(dict.fromkeys(k.upper() for k in defter.KOD.findall(metin)))
    kodlar = [k for k in gecen if k in defter.projeler()]
    yol = durum_yolu(veri)
    d = durum_oku(yol)
    if kodlar:
        d["aktif"] = kodlar
        print("\n\n".join(defter.ozet(k) for k in kodlar))
        if len(kodlar) > 1:
            print("DİKKAT: iki proje birden geçiyor; her kaydı ayrı ayrı doğru projeye yaz.")
    yeni = [k for k in gecen if k not in defter.projeler()]
    if yeni:
        print(f"Not: {', '.join(yeni)} için proje klasörü yok. Başka projenin kaydını kullanma.")
    aktif = d.get("aktif", [])
    d["bekleyen"] = bool(aktif and IZ.search(metin) and not metin.rstrip().endswith("?"))
    d["once"] = sayilar(aktif)
    yol.write_text(json.dumps(d), encoding="utf-8")


def bitir(veri):
    yol = durum_yolu(veri)
    d = durum_oku(yol)
    if not d.get("bekleyen"):
        return
    aktif = d.get("aktif", [])
    if sayilar(aktif) != d.get("once"):
        d["bekleyen"] = False
        d["unutulan"] = {k: n for k, n in d.get("unutulan", {}).items() if k not in aktif}
    elif not veri.get("stop_hook_active"):
        yol.write_text(json.dumps(d), encoding="utf-8")
        print(json.dumps({"decision": "block", "reason":
              f"Bu mesajda karar ya da ölçü var gibi ama {', '.join(aktif)} defterine kayıt yazılmadı. "
              "`python araclar/defter.py yaz` ile kaynağıyla yaz. Proje belli değilse ya da kayda değer bir şey yoksa "
              "bunu kullanıcıya açıkça söyle."}))
        return
    else:
        d["bekleyen"] = False
        d["unutulan"] = {**d.get("unutulan", {}), **sayilar(aktif)}
    yol.write_text(json.dumps(d), encoding="utf-8")


if __name__ == "__main__":
    for akis in (sys.stdin, sys.stdout):
        akis.reconfigure(encoding="utf-8")
    {"basla": basla, "soru": soru, "bitir": bitir}[sys.argv[1]](json.load(sys.stdin))
