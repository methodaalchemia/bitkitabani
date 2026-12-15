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

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)
CIKTI = os.path.join(KOK, 'veri', 'disa', 'iddia-taslak.csv')
KAYNAKCA = os.path.join(KOK, 'veri', 'disa', 'iddia-kaynakca.csv')
BASLIK = ['id', 'bitki', 'alan', 'bolum', 'sira', 'cumle',
          'ONERI_kaynak', 'ONERI_neden', 'ONAY', 'kaynak', 'kanit']

# Cümlede adıyla anılan kaynak -> kaynakçada onu tanıyan kimlik/adres işareti
ANILAN = [
    (r'\bEMA\b|HMPC|Avrupa İlaç Ajansı', lambda kid, u: kid.startswith('ema:'), 'EMA'),
    (r'TİTCK', lambda kid, u: kid == 'titck', 'TİTCK'),
    (r'NCCIH', lambda kid, u: kid == 'nccih', 'NCCIH'),
    (r'\bDSÖ\b|\bWHO\b|Dünya Sağlık Örgütü', lambda kid, u: 'who.int' in u, 'DSÖ'),
    (r'\bEFSA\b', lambda kid, u: 'efsa' in u, 'EFSA'),
    (r'\bFDA\b', lambda kid, u: 'fda.gov' in u, 'FDA'),
    (r'UNODC', lambda kid, u: 'unodc.org' in u, 'UNODC'),
    (r'Baytop', lambda kid, u: kid == 'baytop', 'Baytop'),
    (r'IARC', lambda kid, u: 'iarc' in u, 'IARC'),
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
    print(f'{len(satir)} cümle, {len(kc)} kaynakça satırı yazıldı.')
    print(f'  adıyla anılan kaynak kaynakçada olduğu için önerisi olan: {oner}')
    print(f'  adıyla anılan kaynak kaynakçada YOK: {yok}')
    print(f'  {os.path.relpath(CIKTI, KOK)}\n  {os.path.relpath(KAYNAKCA, KOK)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
