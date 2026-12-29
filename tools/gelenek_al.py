#!/usr/bin/env python3
"""Onaylanan gelenek satırlarını veri/gelenek.json'a alır.

    python3 tools/gelenek_al.py          # yaz
    python3 tools/gelenek_al.py --kuru   # yalnız ne alınacağını göster

ONAY sütunu "e" olan satır alınır. Gelenek listesi: `duzeltme` doluysa o,
boşsa ONERI_gelenek. İkisi de boşsa kayıt "gelenek yok" diye yazılır —
bu bir eksiklik değil, gözden geçirilmiş bir sonuçtur ve `neden_uret`
cümleyi ona göre kurar.

29 Aralık 2026. Kusur şuydu: `neden_burada` alanı kullanım bölümlerinin
başlıklarını olduğu gibi sayıyordu ("Amazon; Bugün; Mutfak") ve alan
dahil etme ölçütü — adı konmuş bir gelenek — diye okunuyordu. Başlığı
olduğu gibi aktarmak doğruydu (çeviri, kaydın söylemediğini söyletir);
yanlış olan, o listeyi gelenek listesi gibi sunmaktı. Artık iki ayrı
cümle var: denetlenmiş gelenek listesi ve ham başlıklar.
"""
import argparse
import csv
import json
import os

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TASLAK = os.path.join(KOK, 'veri', 'disa', 'gelenek-taslak.csv')
CIKTI = os.path.join(KOK, 'veri', 'gelenek.json')


def yukle():
    try:
        with open(CIKTI, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--kuru', action='store_true')
    ns = a.parse_args()

    D = yukle()
    alinan, bos, atlanan = 0, 0, 0
    with open(TASLAK, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if r['ONAY'].strip().lower() not in ('e', 'evet'):
                atlanan += 1
                continue
            ham = (r['duzeltme'].strip() or r['ONERI_gelenek'].strip())
            gel = [g.strip() for g in ham.split('|') if g.strip()]
            D[r['id']] = gel
            alinan += 1
            if not gel:
                bos += 1

    print(f'alınan {alinan} · gelenek yok {bos} · onaysız atlanan {atlanan}')
    if ns.kuru:
        return
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    with open(CIKTI, 'w', encoding='utf-8') as f:
        json.dump(D, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    print(f'yazıldı: {CIKTI} · {len(D)} kayıt')


if __name__ == '__main__':
    main()
