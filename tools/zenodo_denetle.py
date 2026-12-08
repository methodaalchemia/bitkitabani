#!/usr/bin/env python3
"""Sitenin ilan ettiği Zenodo sürümünü Zenodo'ya karşı doğrular.

Neden var: /yontem/ sayfasındaki Dataset şeması bir DOI ve bir sürüm ilan
ediyor. Bu iki satır build.py'de elle yazılı (VERI_SURUM, VERI_SURUM_DOI) ve
Zenodo'ya yeni sürüm yüklendiğinde güncellenmeleri unutulabilir. 3 Aralık'ta
tam bu olmuştu: şema 343 bitkilik bir veri seti ilan ediyordu, Zenodo'daki
kayıt 135 kayıtta donmuştu. Kaynak zinciri kopuktu ve kimse fark etmemişti.

Ağa çıkar, o yüzden site_saglik.py'nin içine konmadı: yayın denetimi
ağsız koşabilmeli. Veri hattı haftalık turunda elle çalıştırır.

    python3 tools/zenodo_denetle.py
"""
import json
import os
import re
import sys
import urllib.request

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAPMA_SINIRI = 25          # arşiv anlık görüntü; bu kadar sapma olağan


def _oku(ad):
    k = open(os.path.join(KOK, 'build.py'), encoding='utf-8').read()
    g = re.search(r"^%s = '([^']+)'" % ad, k, re.M)
    if not g:
        sys.exit('build.py içinde %s bulunamadı' % ad)
    return g.group(1)


def _al(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def main():
    surum, sdoi, kdoi = _oku('VERI_SURUM'), _oku('VERI_SURUM_DOI'), _oku('VERI_KONSEPT_DOI')
    print('build.py diyor ki: sürüm %s · %s (konsept %s)' % (surum, sdoi, kdoi))

    kimlik = sdoi.rsplit('.', 1)[-1]
    try:
        d = json.loads(_al('https://zenodo.org/api/records/' + kimlik))
    except Exception as e:
        sys.exit('Zenodo okunamadı: %s' % e)

    hata = []
    z_surum = (d.get('metadata') or {}).get('version')
    if z_surum != surum:
        hata.append('sürüm uyuşmuyor: build.py "%s", Zenodo "%s"' % (surum, z_surum))
    if (d.get('doi') or '') != sdoi:
        hata.append('sürüm DOI uyuşmuyor: Zenodo "%s"' % d.get('doi'))
    if (d.get('conceptdoi') or '') != kdoi:
        hata.append('konsept DOI uyuşmuyor: Zenodo "%s"' % d.get('conceptdoi'))

    # Kayıt sayısı: arşivdeki ile sitedeki.
    try:
        ham = _al('https://zenodo.org/records/%s/files/bitkiler.csv?download=1' % kimlik)
        z_say = ham.decode('utf-8-sig').rstrip('\n').count('\n')
    except Exception as e:
        z_say = None
        print('uyarı: Zenodo CSV okunamadı (%s)' % e)

    yol = os.path.join(KOK, 'site', 'veri', 'bitkiler.csv')
    s_say = (open(yol, encoding='utf-8-sig').read().rstrip('\n').count('\n')
             if os.path.exists(yol) else None)

    if z_say is not None and s_say is not None:
        fark = s_say - z_say
        print('kayıt: Zenodo %d · site %d · sapma %+d' % (z_say, s_say, fark))
        if abs(fark) > SAPMA_SINIRI:
            hata.append('sapma %+d kayıt — arşiv eskimiş, yeni sürüm yüklenmeli' % fark)
    else:
        print('kayıt sayısı karşılaştırılamadı')

    print()
    if hata:
        for h in hata:
            print('HATA  ' + h)
        sys.exit(1)
    print('tamam: ilan edilen sürüm Zenodo ile tutuyor.')


if __name__ == '__main__':
    main()
