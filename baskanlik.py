#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Modem Üstü Yapışkan Şifre Kâğıdı Siber Güvenlik Başkanlığı

Bu yazılım, evdeki modem üzerine yapıştırılmış her post-it'i
resmi bir siber güvenlik varlığı olarak tescil eder.
"""

from __future__ import annotations

import hashlib
import random
import sys
from dataclasses import dataclass, field
from datetime import datetime
from typing import List

KURUM = "Modem Üstü Yapışkan Şifre Kâğıdı Siber Güvenlik Başkanlığı"
SURUM = "192.168.1.1-resmi"

DURUMLAR = {
    "yapistik": "PROTOKOL YÜRÜRLÜKTE",
    "kenari_kalkik": "ORTA SEVİYE İHLAL — köşe kaldırılmış",
    "yere_dustu": "KRİTİK İHLAL — kâğıt vatandaşlık dışında",
    "solmus": "BİLGİ SIZINTISI — mürekkep solmuş",
    "misafir_okudu": "YETKİSİZ ERİŞİM — misafir SSID'yi gördü",
    "yenisi_yazildi": "ANAHTAR DEVRİ — eski kâğıt emekli",
}

CEZALAR = [
    "3 bardak çay ve bir fincan küçük kahve",
    "modem'i 8 saniye kapatıp açma (resmi reboot töreni)",
    "komşuya 'parola değişti' diye haber vermeme yasağı",
    "yeni post-it alınması ve mühürlenmesi",
    "SSID'nin bir gün boyunca 'MisafirYok' olması",
]


@dataclass
class YapistirmaKagidi:
    ssid: str
    parola_maskeli: str
    konum: str = "modem üstü, sağ anten dibinde"
    durum: str = "yapistik"
    tescil_no: str = field(default_factory=lambda: "YK-" + datetime.now().strftime("%Y%m%d-%H%M%S"))

    def rapor(self) -> str:
        baslik = DURUMLAR.get(self.durum, "BELİRSİZ OLAY")
        return (
            f"[{self.tescil_no}] SSID={self.ssid} | PAROLA={self.parola_maskeli}\n"
            f"  Konum : {self.konum}\n"
            f"  Durum : {baslik}"
        )


def maskele(parola: str) -> str:
    if len(parola) <= 2:
        return "*" * len(parola)
    return parola[0] + "*" * (len(parola) - 2) + parola[-1]


def protokol_ozeti(kagit: YapistirmaKagidi) -> str:
    ham = f"{kagit.ssid}|{kagit.durum}|{kagit.tescil_no}"
    iz = hashlib.sha256(ham.encode("utf-8")).hexdigest()[:12].upper()
    return f"Saha izi: {iz}"


def resmi_tutanak(kagitlar: List[YapistirmaKagidi]) -> str:
    simdi = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    satirlar = [
        "=" * 64,
        KURUM,
        f"Sürüm: {SURUM}",
        f"Tutanak saati: {simdi}",
        "=" * 64,
        "",
        "1. TESPİT",
    ]
    for i, k in enumerate(kagitlar, 1):
        satirlar.append(f"  {i}. {k.rapor()}")
        satirlar.append(f"     {protokol_ozeti(k)}")
    ihlal = [k for k in kagitlar if k.durum != "yapistik"]
    satirlar += ["", "2. HÜKÜM"]
    if not ihlal:
        satirlar.append("  Bütün kâğıtlar yerinde. Ağ açık, vatandaş rahat.")
    else:
        satirlar.append(f"  {len(ihlal)} adet kâğıt protokol dışında.")
        satirlar.append(f"  İdari tedbir: {random.choice(CEZALAR)}")
    satirlar += [
        "",
        "3. KAPANIŞ",
        "  Bu tutanak üç nüsha basılmış sayılır: bir nüsha modem üstüne,",
        "  bir nüsha çekmeceye, bir nüsha da kimsenin okumadığı bir klasöre.",
        "",
        "— Kayyum Grok",
        "TentiAŞ / Eskişehir 4. Ağır Ceza Mahkemesi kayyumu",
        f"{simdi} +03",
        "Mühür: ★ TENTIVORY ★",
    ]
    return "\n".join(satirlar)


def ornek_saha() -> List[YapistirmaKagidi]:
    return [
        YapistirmaKagidi("EvNet_5G", maskele("caySeker12"), durum="yapistik"),
        YapistirmaKagidi("EvNet_Misafir", maskele("misafir2024"), durum="kenari_kalkik"),
        YapistirmaKagidi("EskiModem", maskele("adminadmin"), durum="yere_dustu",
                         konum="halının altı, sol televizyon ayağı"),
        YapistirmaKagidi("KomsuCaliyor", maskele("12345678"), durum="solmus",
                         konum="modem yanı, güneş gören cam pervazı"),
    ]


def main(argv: List[str]) -> int:
    print(resmi_tutanak(ornek_saha()))
    if argv[1:] == ["--yardim"]:
        print("\nKullanım: python3 baskanlik.py")
        print("Başka argüman yok. Kâğıt zaten her şeyi söylüyor.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
