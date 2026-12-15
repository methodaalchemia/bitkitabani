#!/usr/bin/env python3
"""Otör künyesi şüpheli mi? İşaretler. Künye KURMAZ, kayda YAZMAZ.

    python3 tools/otor_tam.py --dene            # 5 ad, ağ denemesi
    python3 tools/otor_tam.py                   # ad-taslak.csv'yi tamamlar

15 Aralık 2026. chuchuhuasi onayı işlenirken çıktı: `powo_kimlik.json`
*Maytenus macrocarpa* için otörü **Briq.** diyor, POWO sayfası ise
**(Ruiz & Pav.) Briq.** Kayıt hattı doğrusunu yazmış, benim taslağım eksik
öneriyordu.

Sebep bozuk veri değil, alan karışıklığı: IPNI'nin `publishingAuthor` alanı
YALNIZ yayın otörünü taşır. Ad bir yeni kombinasyonsa tam künye, bazionimin
otörünü parantez içinde ister. Ölçüldü: kaydın kendi `la` alanında otör yazılı
olan 109 addan 27'si taslakla uyuşmuyordu; büyük kısmı tam bu parantez.

Otör künyesi, botanikçi bir hakemin ilk bakacağı şeylerden biri.

NASIL: IPNI kaydının `nomenclaturalSynonym` alanı homotipik bazionimi verir.
Tam künye ancak TEK bir homotipik bazionim varsa ve cins ya da rütbe
değiştiyse kurulur. Başka her durumda alan BOŞ bırakılır ve satır `ELLE BAK`
diye işaretlenir — uydurulmuş künye, eksik künyeden kötüdür.
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys
import time

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://www.ipni.org/api/1/n/%s'


def ipni(kimlik, bekle=0.7):
    """IPNI kaydını getirir. Ağ hatasında None döner; kurgu üretmez."""
    time.sleep(bekle)
    try:
        c = subprocess.run(['curl', '-sS', '--max-time', '20', API % kimlik],
                           capture_output=True, text=True, timeout=30)
        if c.returncode != 0 or not c.stdout.strip():
            return None
        return json.loads(c.stdout)
    except Exception:
        return None


def kontrol(d, mevcut):
    """(durum, gerekçe). Künye KURMAZ; yalnız hangi satırın şüpheli olduğunu söyler.

    İki deneme de yanlıştı ve ikisi de kayda girmeden yakalandı:

    1. `nomenclaturalSynonym`'den parantez kurmak — "(Kuntze) L." gibi imkânsız
       künyeler çıktı; Linnaeus Kuntze'den önce. O alan bazionim değil,
       homotipik adların listesi; içinde sonraki kombinasyonlar da var.
    2. IPNI'nin `publishingAuthor` alanına bakıp künye yazmak — bu sefer
       elimizdeki DOĞRU parantez silindi: çay (L.) Kuntze iken Kuntze oldu,
       aloe (L.) Burm.f. iken Burm.f. oldu. Araç veriyi bozuyordu.

    Beşinci kez aynı ders. Artık çıkarım yok: tam künyeyi güvenilir biçimde
    yalnız POWO'nun kendi sayfası veriyor ve orası 237 kez program eliyle
    okunamıyor. Araç bu yüzden yalnız üç şey söylüyor — mevcut künye zaten
    parantezliyse tamam, homotipik adı hiç yoksa tamam, geri kalanı insan
    gözüne gider. chuchuhuasi tam da bu üçüncü kümedeydi ve elle çözüldü.
    """
    mevcut = (mevcut or '').strip()
    if '(' in mevcut:
        return 'PARANTEZLİ', 'mevcut künye bazionim otörünü taşıyor'
    hom = d.get('nomenclaturalSynonym') or []
    if not hom:
        return 'TEK OTÖR', 'homotipik adı yok, yeni kombinasyon değil'
    return 'DOĞRULA', ('POWO sayfasında parantez olabilir — %d homotipik ad var'
                       % len(hom))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv', default=os.path.join(KOK, 'veri', 'disa', 'ad-taslak.csv'))
    ap.add_argument('--dene', action='store_true', help='ilk 5 adı dener, dosyaya yazmaz')
    ap.add_argument('--bekle', type=float, default=0.7)
    ns = ap.parse_args()

    r = list(csv.reader(open(ns.csv, encoding='utf-8')))
    bas = r[0]
    i_id, i_k = bas.index('id'), bas.index('ONERI_powo_kimlik')
    i_y = bas.index('ONERI_yazar')
    if 'otor_kontrol' not in bas:
        bas.append('otor_kontrol')
        bas.append('otor_gerekce')
        for s in r[1:]:
            s.extend(['', ''])
    i_t, i_kay = bas.index('otor_kontrol'), bas.index('otor_gerekce')

    hedef = [s for s in r[1:] if s[i_k].strip()]
    if ns.dene:
        hedef = hedef[:5]
    print('işlenecek ad: %d' % len(hedef))

    dolu = elle = agsiz = degisti = 0
    for n, s in enumerate(hedef, 1):
        d = ipni(s[i_k].strip(), ns.bekle)
        if d is None:
            s[i_kay] = 'AĞ HATASI'
            agsiz += 1
        else:
            durum, sebep = kontrol(d, s[i_y])
            s[i_t], s[i_kay] = durum, sebep
            if durum == 'DOĞRULA':
                elle += 1
            else:
                dolu += 1
        if n % 25 == 0 or n == len(hedef):
            print('  %d/%d' % (n, len(hedef)), flush=True)

    print('künye tamam: %d · POWO sayfasından doğrulanacak: %d · ağ hatası: %d'
          % (dolu, elle, agsiz))
    if ns.dene:
        for s in hedef:
            print('   %-14s %-26s %-12s %s'
                  % (s[i_id], s[i_y][:25], s[i_t], s[i_kay][:44]))
        return 0
    with open(ns.csv, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f).writerows(r)
    print('yazıldı: %s' % ns.csv)
    return 0


if __name__ == '__main__':
    sys.exit(main())
