#!/usr/bin/env python3
"""Dışa aktarım, bugünkü kaynak hesabıyla mı üretilmiş?

    python3 tools/disa_taze.py      # 0 taze, 1 bayat

14 Aralık 2026'da `ref_items`'a TİTCK monografı eklendi ama `katalog.csv`
yeniden üretilmeden commit'lendi. Sayfa doğruydu, veri eskiydi: makale hattı
CSV'ye bakıp maca'nın kaynağının hâlâ eksik olduğunu bildirdi ve haklıydı.
Yayındaki sayfayla elimizdeki veri ayrı şeyler söylüyordu.

Ağa çıkmaz, derleme yapmaz, milisaniyede biter. `build.py`, `refs.py` ya da
`data.json` değiştiyse koş; bayat derse `python3 tools/veri_disa.py` koş ve
çıktıyı AYNI commit'e koy.
"""
import hashlib
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OZET = os.path.join(KOK, 'veri', 'disa', 'katalog-ozet.txt')


def imza():
    h = hashlib.sha256()
    # titck.py de kaynakçayı üretiyor: 15 Aralık'ta 29 monograf eklendi ve
    # imza değişmedi, yani bu gözcü kendi gözetlediği şeyi kaçırmıştı.
    for ad in ('build.py', 'refs.py', 'data.json', 'titck.py'):
        yol = os.path.join(KOK, ad)
        if os.path.exists(yol):
            h.update(open(yol, 'rb').read())
    return h.hexdigest()[:16]


def main():
    if not os.path.exists(OZET):
        print('özet dosyası yok: %s' % OZET)
        return 1
    m = re.search(r'kaynak hesabı imzası\s*:\s*(\w+)', open(OZET, encoding='utf-8').read())
    if not m:
        print('BAYAT: özet dosyasında imza yok — imzadan önce üretilmiş.')
        print('  çözüm: python3 tools/veri_disa.py')
        return 1
    simdi = imza()
    if m.group(1) != simdi:
        print('BAYAT: dışa aktarım %s imzasıyla üretilmiş, bugünkü hesap %s.'
              % (m.group(1), simdi))
        print('  çözüm: python3 tools/veri_disa.py — çıktıyı aynı commit\'e koy.')
        return 1
    print('taze: dışa aktarım bugünkü kaynak hesabıyla üretilmiş (%s).' % simdi)
    return 0


if __name__ == '__main__':
    sys.exit(main())
