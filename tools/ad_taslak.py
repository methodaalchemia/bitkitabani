#!/usr/bin/env python3
"""Adlandırma alanları için onaya sunulan taslak. Kayda YAZMAZ.

    python3 tools/ad_taslak.py            # veri/disa/ad-taslak.csv
    python3 tools/ad_taslak.py --ozet

Köse değerlendirmesi: her kayıtta kabul edilen ad, otör kısaltmasıyla ve POWO
kimliğiyle; sinonimler ayrı alanda. Faz 0'da bu dört alan açıldı ve BOŞ duruyor.

Faz 0'ın 3. kuralı bağlayıcı: **otorite ve kontrol tarihi doldurulmaz.** O iki
alan "bu adı kim, ne zaman doğruladı" sorusunun cevabı; bir aracın kendi
çıktısını otorite diye yazması tam olarak kaçınılmak istenen şey. Bu yüzden
CSV'de o iki kolon yok. Kabul edilen ad, otör ve POWO kimliği ÖNERİ olarak
çıkar; `ONAY` sütunu dolmadan hiçbiri kayda girmez.

Kaynak: `powo_kimlik.json` — Kew POWO'dan alınmış 366 ad, otörü ve kimliğiyle.

DURUMLAR:
  EŞLEŞTİ        — kayıttaki ad POWO'nun kabul ettiği ad; yalnız otör ve kimlik eklenecek
  MELEZ İŞARETİ  — yalnız × işaretinin yeri farklı (Rosa damascena / Rosa × damascena);
                   taksonomi sorunu değil, yazım farkı
  SİNONİM ADAYI  — kayıttaki ad POWO'da başka bir ada bağlı; Faz 0'ın `sinonim`
                   alanı tam bunun için. Kural 2: kayıttaki ad SİLİNMEZ, sinonim
                   alanına taşınır.
  ÇOKLU/CİNS     — kayıt tek tür değil (salep üç cins, kekik dört cins); tek bir
                   kabul edilen ad verilemez, verilmemeli
  DAMARLI DEĞİL  — mantar, liken, alg; POWO damarlı bitki listesidir, kapsamaz
  EŞLEŞME YOK    — POWO kopyasında yok; elle bakılacak
"""
import argparse
import csv
import datetime
import json
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)

# Birden çok taksonu gösteren ad yazımları.
COK = re.compile(r',|;|\btürleri\b|\bve diğer\b|\bspp\b|\bsp\.')

# POWO damarlı bitkileri kapsar. Bunlar kapsam dışı, eksiklik değil.
DAMARSIZ = ('Amanita', 'Ganoderma', 'Cordyceps', 'Inonotus', 'Lentinula',
            'Psilocybe', 'Cetraria', 'Fucus', 'Laminaria', 'Ascophyllum',
            'Chondrus', 'Spirulina', 'Arthrospira', 'Chlorella', 'Usnea',
            'Lobaria', 'Trametes', 'Hericium', 'Grifola', 'Agaricus',
            'Pleurotus', 'Claviceps')

# Kayıttaki ad alanında parantez içinde verilen sinonim: "(syn. X)" / "(X (Nees) Engl.)"
_DOLU = ('EŞLEŞTİ', 'SİNONİM ADAYI', 'MELEZ İŞARETİ')

SYN = re.compile(r'\(\s*(?:syn\.?\s*)?([A-Z][a-z×\-]+\s+[a-z×\-]+[^)]*)\)')


def ad_kismi(la):
    """Latince addan yalnız ad kısmı: cins + tür (+ var./subsp.), otör atılır."""
    t = re.sub(r'\s*\([^)]*\)', ' ', str(la or ''))
    t = re.sub(r'\s+', ' ', t).strip()
    m = re.match(r'([A-Z][a-zא-ת×\-]+)\s+(×\s*)?([a-z×\-]+)'
                 r'((?:\s+(?:var\.|subsp\.|ssp\.)\s+[a-z\-]+)?)', t)
    if not m:
        return ''
    cins, melez, tur, alt = m.group(1), m.group(2) or '', m.group(3), m.group(4)
    return re.sub(r'\s+', ' ', '%s %s%s%s' % (cins, melez, tur, alt)).strip()


def kayitlar():
    import kuyruk
    D = json.load(open(os.path.join(KOK, 'data.json'), encoding='utf-8'))
    var = {q['id'] for q in D['P']}
    bugun = datetime.date.today()
    if os.environ.get('BT_DAY'):
        bugun = datetime.date.fromisoformat(os.environ['BT_DAY'])
    return list(D['P']) + [q for q in kuyruk.Q if q['id'] not in var
                           and datetime.date.fromisoformat(q['yayin']) <= bugun]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cikti', default=os.path.join(KOK, 'veri', 'disa', 'ad-taslak.csv'))
    ap.add_argument('--ozet', action='store_true')
    ns = ap.parse_args()

    K = json.load(open(os.path.join(KOK, 'powo_kimlik.json'), encoding='utf-8'))
    # Kabul edilen adların ters dizini: aynı ada bağlı kayıtları bulmak için.
    satir, say = [], {}
    # Köse adıyla iki kaydı işaret etti; listenin başında dursunlar.
    ONCE = ('sanpedro', 'maca')
    kayit = kayitlar()
    kayit.sort(key=lambda q: (q['id'] not in ONCE, q.get('no') or 0))

    for q in kayit:
        la = str(q.get('la') or '')
        nm = ad_kismi(la)
        k = K.get(nm) or {}
        if COK.search(la):
            durum = 'ÇOKLU/CİNS'
        elif nm.split(' ')[0] in DAMARSIZ:
            durum = 'DAMARLI DEĞİL'
        elif not k.get('kimlik'):
            durum = 'EŞLEŞME YOK'
        elif k.get('ad') and k['ad'] != nm:
            # Yalnız melez işaretinin (×) yeri farklıysa bu sinonim değil,
            # yazım farkı: turunç ve gül böyle çıkmıştı. Ayrı etiketlensin,
            # yoksa iki yazım farkı iki taksonomi sorunu gibi okunuyor.
            durum = ('MELEZ İŞARETİ'
                     if k['ad'].replace('×', '').replace('  ', ' ').strip()
                     == nm.replace('×', '').replace('  ', ' ').strip()
                     else 'SİNONİM ADAYI')
        else:
            durum = 'EŞLEŞTİ'
        say[durum] = say.get(durum, 0) + 1
        syn = SYN.search(la)
        satir.append([
            q['id'], q.get('tr', ''), la, durum,
            k.get('ad', '') if durum in _DOLU else '',
            k.get('yazar', '') if durum in _DOLU else '',
            k.get('kimlik', '') if durum in _DOLU else '',
            # Kural 2: kayıttaki ad silinmez. Kabul edilen addan farklıysa
            # sinonim adayı odur; ayrıca adın içinde yazılı sinonim varsa o da.
            (nm if durum == 'SİNONİM ADAYI' else '') or (syn.group(1).strip() if syn else ''),
            '', '',
        ])

    print('kayıt: %d' % len(kayit))
    for d in ('EŞLEŞTİ', 'MELEZ İŞARETİ', 'SİNONİM ADAYI', 'ÇOKLU/CİNS',
              'DAMARLI DEĞİL', 'EŞLEŞME YOK'):
        if say.get(d):
            print('  %-14s %3d' % (d, say[d]))
    print('otorite ve kontrol tarihi kolonları yok — Faz 0 kural 3.')

    if ns.ozet:
        return 0
    os.makedirs(os.path.dirname(ns.cikti), exist_ok=True)
    with open(ns.cikti, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'bitki', 'kayittaki_ad', 'durum', 'ONERI_kabul_ad',
                    'ONERI_yazar', 'ONERI_powo_kimlik', 'ONERI_sinonim',
                    'ONAY', 'duzeltme'])
        w.writerows(satir)
    print('yazıldı: %s · %d satır' % (ns.cikti, len(satir)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
