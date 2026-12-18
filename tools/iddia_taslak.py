#!/usr/bin/env python3
"""İddia–kaynak bağı için öneri taslağı (kayıt hattı için).

    python3 tools/iddia_taslak.py

Üretir:
  veri/disa/iddia-taslak.csv    yayındaki her kaydın bilim, guvNot, haz, kul ve
                                ilginc alanlarındaki her cümle bir satır
  veri/disa/iddia-kaynakca.csv  her kaydın kaynakçası, kaynak kimlikleriyle

Taslak yalnız ÖNERİ verir ve yalnız açık işarete dayanır: cümle "EMA",
"TİTCK", "NCCIH", "DSÖ", "EFSA", "FDA", "UNODC", "Baytop" gibi bir kaynağı
adıyla anıyorsa ve o kaynak kaydın kaynakçasında varsa önerir. Anılan kaynak
kaynakçada yoksa ONERI boş kalır, ONERI_neden bunu söyler. Başka hiçbir
cümle için tahmin yürütülmez: hangi cümlenin neye dayandığı kayıt hattının
kararıdır.

Kayıt hattı ONAY sütununa "e" yazar; öneri doğru değilse ya da boşsa
"kaynak" sütununa kimlikleri (boşlukla ayrılmış) yazar, isterse "kanit"
sütununa klinik / sinirli / geleneksel / yok yazar. Sonra:
  python3 tools/iddia_al.py
Taslak yeniden üretilince ONAY, kaynak ve kanit sütunları korunur
(kayıt id + alan + cümle eşleşirse).
"""
import csv
import os
import re
import sys

# 18 Aralık 2026, Kayıt hattının bulgusu (Kalıp 1'in bu araçtaki karşılığı):
# "ne EMA monografı ne NCCIH sayfası vardır" cümlesi "EMA anılıyor, kaynakçada
# yok" diye işaretleniyordu. Cümle tam tersini söylüyor — kurum, kaynağın
# OLMADIĞINI beyan etmek için anılıyor. Desen kaynak_anma_denetle'den alınıyor
# ki iki araç aynı cümleyi aynı biçimde okusun; orada düzelen burada da düzelir.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kaynak_anma_denetle import YOKLUK

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)
CIKTI = os.path.join(KOK, 'veri', 'disa', 'iddia-taslak.csv')
KAYNAKCA = os.path.join(KOK, 'veri', 'disa', 'iddia-kaynakca.csv')
BASLIK = ['id', 'bitki', 'alan', 'bolum', 'sira', 'cumle',
          'ONERI_kaynak', 'ONERI_neden', 'ONAY', 'kaynak', 'kanit']

# Cümlede adıyla anılan kaynak -> kaynakçada onu tanıyan kimlik/adres işareti
# 18 Aralık 2026: tanıyıcılar kaynak_anma_denetle ile AYNI imzaları kullanıyor.
# Ayrı listeler ayrışıyordu: sassafras'ın FDA künyesi ecfr.gov adresiyle,
# patates'in EFSA'sı 10.2903/ DOI önekiyle kaynakçada durduğu hâlde bu araç
# "kaynakçada yok" diyordu — kaynak_anma_denetle ise görüyordu. Kurum belgesi
# imzası tek yerde tanımlanmalı; orada düzelen burada da düzelsin.
def _imzali(*parcalar):
    return lambda kid, u: any(x in (u or '').lower() for x in parcalar)

ANILAN = [
    (r'\bEMA\b|HMPC|Avrupa İlaç Ajansı', lambda kid, u: kid.startswith('ema:'), 'EMA'),
    (r'TİTCK', lambda kid, u: kid == 'titck', 'TİTCK'),
    (r'NCCIH', lambda kid, u: kid == 'nccih', 'NCCIH'),
    (r'\bDSÖ\b|\bWHO\b|Dünya Sağlık Örgütü',
     _imzali('who.int', 'inchem.org', 'who/cds', 'who/mhp', 'whopes'), 'DSÖ'),
    (r'\bEFSA\b', _imzali('efsa', '10.2903/'), 'EFSA'),
    (r'\bFDA\b', _imzali('fda.gov', 'ecfr.gov', 'accessdata'), 'FDA'),
    (r'UNODC', _imzali('unodc.org'), 'UNODC'),
    (r'Baytop', lambda kid, u: kid == 'baytop', 'Baytop'),
    (r'IARC', _imzali('iarc'), 'IARC'),
]


def _onceki():
    if not os.path.exists(CIKTI):
        return {}
    with open(CIKTI, encoding='utf-8', newline='') as f:
        return {(r['id'], r['alan'], r['cumle']): r for r in csv.DictReader(f)}


def main():
    import iddia
    import build          # P ve ref_items için; site/ yan etki olarak yeniden derlenir
    eski = _onceki()
    satir, kc = [], []
    for p in sorted(build.P, key=lambda x: x.get('no') or 0):
        items = build.ref_items(p)
        kim = iddia.kaynak_kimlikleri(items)
        adres = {kid: (items[n - 1][2] or '') for kid, n, _k, _t in kim}
        for kid, n, k, t in kim:
            kc.append([p['id'], n, kid, k, t, adres[kid]])
        for alan in iddia.ALANLAR:
            parcalar = [(w, t) for w, t in p.get('kul', [])] if alan == 'kul' else [('', p.get(alan, ''))]
            sira = 0
            for bolum, metin in parcalar:
                for c in iddia.cumleler(str(metin)):
                    sira += 1
                    oneri, neden = [], []
                    for rx, tanir, ad in ANILAN:
                        if re.search(rx, c):
                            bul = sorted({kid for kid in adres if tanir(kid, adres[kid])})
                            if bul:
                                oneri += [x for x in bul if x not in oneri]
                                neden.append(f'{ad} anılıyor')
                            elif YOKLUK.search(c):
                                neden.append(f'{ad} anılıyor (yokluk beyanı)')
                            else:
                                neden.append(f'{ad} anılıyor, kaynakçada yok')
                    r = eski.get((p['id'], alan, c), {})
                    satir.append([p['id'], p['tr'], alan, bolum, sira, c,
                                  ' '.join(oneri), '; '.join(neden),
                                  r.get('ONAY', ''), r.get('kaynak', ''), r.get('kanit', '')])
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    with open(CIKTI, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f); w.writerow(BASLIK); w.writerows(satir)
    with open(KAYNAKCA, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'no', 'kimlik', 'tur', 'kunye', 'adres']); w.writerows(kc)
    oner = sum(1 for r in satir if r[6])
    yok = sum(1 for r in satir if 'kaynakçada yok' in r[7])
    beyan = sum(1 for r in satir if 'yokluk beyanı' in r[7])
    print(f'{len(satir)} cümle, {len(kc)} kaynakça satırı yazıldı.')
    print(f'  adıyla anılan kaynak kaynakçada olduğu için önerisi olan: {oner}')
    print(f'  adıyla anılan kaynak kaynakçada YOK: {yok}')
    print(f'  yokluk beyanı (eksik değil, kayıt kaynağın olmadığını söylüyor): {beyan}')
    print(f'  {os.path.relpath(CIKTI, KOK)}\n  {os.path.relpath(KAYNAKCA, KOK)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
