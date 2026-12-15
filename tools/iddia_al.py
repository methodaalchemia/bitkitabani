#!/usr/bin/env python3
"""Onaylanan taslak satırlarını veri/iddia.json'a alır.

    python3 tools/iddia_al.py            # yaz
    python3 tools/iddia_al.py --kuru     # yalnız ne alınacağını göster

ONAY sütunu "e" olan satır alınır. Kaynak: "kaynak" sütunu doluysa o, boşsa
ONERI_kaynak. Kaynaksız onaylı satır alınmaz, listelenir. Kaynak kimlikleri
kaydın kaynakçasında yoksa satır alınmaz, listelenir. veri/iddia.json'daki
başka bağlar korunur; aynı kayıt + alan + cümle varsa güncellenir.
"""
import argparse
import csv
import json
import os
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)
TASLAK = os.path.join(KOK, 'veri', 'disa', 'iddia-taslak.csv')
KAYNAKCA = os.path.join(KOK, 'veri', 'disa', 'iddia-kaynakca.csv')


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--kuru', action='store_true')
    ns = a.parse_args()
    import iddia
    gecerli = {}
    with open(KAYNAKCA, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            gecerli.setdefault(r['id'], set()).add(r['kimlik'])
    D = iddia.yukle()
    alinan, red = 0, []
    with open(TASLAK, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if r['ONAY'].strip().lower() not in ('e', 'evet'):
                continue
            kaynak = (r['kaynak'] or r['ONERI_kaynak']).split()
            kanit = r['kanit'].strip().lower()
            if not kaynak:
                red.append((r['id'], 'kaynaksız', r['cumle'][:70])); continue
            bil = [k for k in kaynak if k not in gecerli.get(r['id'], set())]
            if bil:
                red.append((r['id'], 'kaynakçada yok: ' + ' '.join(bil), r['cumle'][:70])); continue
            if kanit and kanit not in iddia.KANITLAR:
                red.append((r['id'], 'bilinmeyen kanıt: ' + kanit, r['cumle'][:70])); continue
            yeni = {'alan': r['alan'], 'cumle': r['cumle'], 'kaynak': kaynak}
            if kanit:
                yeni['kanit'] = kanit
            liste = D.setdefault(r['id'], [])
            for i, d in enumerate(liste):
                if d['alan'] == r['alan'] and d['cumle'] == r['cumle']:
                    liste[i] = yeni; break
            else:
                liste.append(yeni)
            alinan += 1
    print(f'Alınan: {alinan}  Alınmayan: {len(red)}')
    for pid, neden, c in red:
        print(f'  {pid:18s} {neden} — {c}')
    if not ns.kuru and alinan:
        with open(iddia.YOL, 'w', encoding='utf-8') as f:
            json.dump(dict(sorted(D.items())), f, ensure_ascii=False, indent=1)
            f.write('\n')
        print('veri/iddia.json yazıldı.')
    return 1 if red else 0


if __name__ == '__main__':
    sys.exit(main())
