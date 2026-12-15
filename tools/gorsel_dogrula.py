#!/usr/bin/env python3
"""Sayfadaki fotoğraf, künyesinde yazan dosya mı? Ağa çıkar, yavaştır.

    python3 tools/gorsel_dogrula.py --ornek 20     # rastgele 20 kayıt
    python3 tools/gorsel_dogrula.py molle ayahuasca
    python3 tools/gorsel_dogrula.py --hepsi        # 399 kayıt, uzun sürer

15 Aralık 2026: `molle` kaydının sayfasında bir İspanyol misyonunun tuğla
kemeri duruyordu. `images.json` ise "Arequipa - Canyon de Colca 123 Schinus
molle 1.JPG" diyor ve o dosya gerçekten biber ağacının kendisi — yani
künye doğru, gösterilen fotoğraf başkaydı.

Bu yalnız estetik bir hata değil: sayfa, Charles Gadbois'nın CC BY 3.0
fotoğrafını künyelendirirken başka bir kareyi gösteriyordu. Yanlış esere
atıf, lisansın gereğini yerine getirmemek demek.

Göz bunu yakalamıyor çünkü iki dosya da makul görünüyor. Karşılaştırma
bayt düzeyinde: Commons'tan aynı genişlikte indirilen dosya ile yereldeki
dosyanın SHA-256'sı aynı olmalı.

Ağ gerektirdiği için `site_saglik.py`'ye konmadı — hızlı kapı ağa çıkmaz
(aynı gerekçe `zenodo_denetle.py` için de geçerli). Görsel değiştiren bir
işten sonra elle koşulur.
"""
import argparse
import hashlib
import json
import os
import random
import subprocess
import sys
import tempfile
import time

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = 'BitkiTabani/1.0 (iletisim@bitkitabani.com)'
URL = 'https://commons.wikimedia.org/wiki/Special:FilePath/%s?width=960'


def indir(ad, hedef, deneme=4, bekle=4):
    """Commons hız sınırı veriyor; tek denemede 'uyuşmuyor' demek yanlış
    bulgu üretir ve yanlış bulgu bu aracı işe yaramaz kılar."""
    from PIL import Image
    for _ in range(deneme):
        time.sleep(bekle)
        subprocess.run(['curl', '-sSL', '-A', UA, '--max-time', '60',
                        URL % ad.replace(' ', '_'), '-o', hedef],
                       capture_output=True)
        try:
            Image.open(hedef).verify()
            return True
        except Exception:
            continue
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('idler', nargs='*')
    ap.add_argument('--ornek', type=int, default=0)
    ap.add_argument('--hepsi', action='store_true')
    ap.add_argument('--bekle', type=float, default=4)
    ns = ap.parse_args()

    m = json.load(open(os.path.join(KOK, 'images.json'), encoding='utf-8'))
    var = [k for k, v in m.items()
           if v.get('file') and os.path.exists(os.path.join(KOK, 'img', k + '-960.jpg'))]
    if ns.idler:
        hedefler = [i for i in ns.idler if i in var]
        yok = [i for i in ns.idler if i not in var]
        for i in yok:
            print('atlandı (künye ya da dosya yok): %s' % i)
    elif ns.hepsi:
        hedefler = sorted(var)
    else:
        n = ns.ornek or 15
        random.shuffle(var)
        hedefler = var[:n]
    print('denetlenecek: %d / %d' % (len(hedefler), len(var)))

    ayni = fark = atla = 0
    farklilar = []
    with tempfile.TemporaryDirectory() as td:
        gecici = os.path.join(td, 'x.jpg')
        for i in hedefler:
            if not indir(m[i]['file'], gecici, bekle=ns.bekle):
                atla += 1
                print('  ATLANDI  %-18s (Commons yanıt vermedi)' % i)
                continue
            a = hashlib.sha256(open(os.path.join(KOK, 'img', i + '-960.jpg'), 'rb').read()).hexdigest()
            b = hashlib.sha256(open(gecici, 'rb').read()).hexdigest()
            if a == b:
                ayni += 1
            else:
                fark += 1
                farklilar.append(i)
                print('  UYUŞMUYOR %-18s künye: %s' % (i, m[i]['file'][:60]))

    print('\naynı: %d · uyuşmayan: %d · atlanan: %d' % (ayni, fark, atla))
    if farklilar:
        print('Künyesiyle uyuşmayan kayıtlar yanlış esere atıf veriyor.')
        print('Çözüm: künyedeki dosyayı indirip img/<id>-{500,960,1280}.jpg')
        print('olarak yaz, sonra python3 tools/webp.py.')
        return 1
    if atla:
        print('Atlananlar denenmedi sayılır; "temiz" demeden tekrar koş.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
