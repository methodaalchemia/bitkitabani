#!/usr/bin/env python3
"""`ad-taslak.csv`de EŞLEŞME YOK kalan adları Kew verisinden çözer. YAZMAZ.

`ad_taslak.py` kaynağı `powo_kimlik.json` (366 ad); yayındaki kayıtların 78'i
o dosyada yok. Bu araç onları Kew WCVP'nin tam kopyasından çözer
(`tools/ad_bul.coz`), ama **yalnız tek ve kesin eşleşmeyi öneri yapar.**

Makale hattının uyarısı buranın kuralı: *"355 adı toplu sorgulayıp alanları
sessizce doldurmak, makalede 355 doğrulanmamış iddia demektir."* Bu yüzden:

  KESİN          — tek eşleşme, WCVP'de kabul edilen ad. Öneri yazılır.
  KESİN (sinonim)— kayıttaki ad sinonim, tek bir kabul edilen ada yönleniyor.
                   Öneri kabul edilen ad; kayıttaki ad sinonim alanına.
  BELİRSİZ       — birden çok eşleşme, eş ad, damarlı bitki değil ya da hiç
                   eşleşme yok. **Alan boş bırakılır**, aday adlar ve sebep
                   `veri/disa/ad-belirsiz.csv`ye yazılır. Tahmin yazılmaz.

Faz 0 kural 3 burada da geçerli: `otorite` ve `otorite_kontrol_tarihi`
DOLDURULMAZ, kolonları bile yok. Bir aracın kendi çıktısını otorite diye
yazması tam olarak kaçınılmak istenen şey.

Çıktı: veri/disa/ad-powo-tamamlama.csv · veri/disa/ad-belirsiz.csv
"""
import csv, os, re, sys, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, 'tools'))
sys.path.insert(0, KOK)

RANK = {'var.', 'subsp.', 'ssp.', 'f.', 'subvar.', '×', 'x'}


def otor(la):
    """Künyedeki otör dizgisi — eş adları ayıran tek bilgi.

    17 Aralık: ilk sürüm otörü atıyordu ve `Prunus dulcis` için WCVP'nin
    'Rouchy' kültivar kaydına düşüp kabul edilen adı **Prunus avium** (kiraz)
    diye öneriyordu. Kayıttaki otör '(Mill.) D.A.Webb' ile bakıldığında doğru
    kayıt görülüyor: o ad WCVP'de GAYRİMEŞRU ve kabul edilen ad
    Prunus amygdalus. Otörü atmak, eş adı ayıran bilgiyi atmaktır.
    """
    s = str(la or '').split('(syn.')[0]
    cip = sade_ad(s)
    kalan = s[len(cip):].split('(')[0] if s.lower().startswith(cip.lower()) else ''
    tam = s[len(cip):].strip() if s.lower().startswith(cip.lower()) else ''
    return ' '.join(tam.split())


def _sadeotor(a):
    return re.sub(r'[^a-z]', '', (a or '').lower())


def _yazim_adaylari(ad):
    """Yazım değişkesi arama. Tahmin DEĞİL: indekste gerçekten var mı diye
    bakılır ve bulunan ad yalnız ADAY olarak bildirilir, kayda yazılmaz.
    (Atropa belladonna → WCVP 'Atropa bella-donna'; Curcuma xanthorrhiza →
    'Curcuma zanthorrhiza'.)"""
    t = ad.split()
    if len(t) < 2:
        return []
    cins, ep = t[0], t[1]
    ek = t[2:]
    cikti = []
    for yeni in {ep.replace('x', 'z', 1) if ep.startswith('x') else '',
                 ep.replace('z', 'x', 1) if ep.startswith('z') else '',
                 re.sub(r'^(bella)(donna)$', r'\1-\2', ep),
                 ep.replace('-', '')}:
        if yeni and yeni != ep:
            cikti.append(' '.join([cins, yeni] + ek))
    return cikti


def sade_ad(la):
    """Künyedeki otör ve parantezli sinonimi atar, çıplak adı bırakır.

    'Prunus dulcis (Mill.) D.A.Webb'                 -> 'Prunus dulcis'
    'Commiphora molmol Engler (C. myrrha …)'         -> 'Commiphora molmol'
    'Cynara cardunculus var. scolymus'               -> aynen (tür altı korunur)
    """
    s = str(la or '').split('(')[0].strip()
    t = s.split()
    if not t:
        return ''
    out, i = [t[0]], 1
    while i < len(t):
        p = t[i]
        if p.lower() in RANK:
            out.append(p)
            if i + 1 < len(t):
                out.append(t[i + 1])
            i += 2
            continue
        if p[:1].islower():        # tür epiteti
            out.append(p); i += 1; continue
        break                      # büyük harfle başlayan: otör
    return ' '.join(out)


def wcvp_surumu():
    """Sağlama için: hangi WCVP kopyasıyla çözüldüğü yazılmalı."""
    yol = os.path.join(KOK, 'veri', 'onbellek', 'wcvp', 'wcvp_taxon.csv')
    if not os.path.exists(yol):
        return 'bilinmiyor'
    import time
    return time.strftime('%Y-%m-%d', time.gmtime(os.path.getmtime(yol)))


def main():
    import ad_bul
    kaynak = os.path.join(KOK, 'veri', 'disa', 'ad-taslak.csv')
    satirlar = list(csv.DictReader(open(kaynak, encoding='utf-8')))
    hedef = [x for x in satirlar if x['durum'] == 'EŞLEŞME YOK']
    print(f'{len(satirlar)} kayıt · EŞLEŞME YOK: {len(hedef)}')
    print(f'WCVP kopyası: {wcvp_surumu()}')

    kesin, belirsiz = [], []
    for x in hedef:
        ad = sade_ad(x['kayittaki_ad'])
        kay_otor = _sadeotor(otor(x['kayittaki_ad']))
        ortak = dict(id=x['id'], bitki=x['bitki'], kayittaki_ad=x['kayittaki_ad'],
                     sorgulanan_ad=ad)
        D = ad_bul.yukle()
        idler = D['ad'].get(ad.lower()) or []

        if not idler:
            adaylar = []
            for v in _yazim_adaylari(ad.lower()):
                if D['ad'].get(v):
                    adaylar.append(v)
            belirsiz.append(dict(ortak, adaylar='; '.join(adaylar),
                                 sebep=('WCVP\'de bu yazımla yok; başka yazımla var'
                                        if adaylar else 'WCVP\'de hiç eşleşme yok')))
            continue

        # Otörü olan kayıtta eş adlar otörle ayrılır.
        if kay_otor:
            esli = [i for i in idler if _sadeotor(D['kimlik'][i][1]) == kay_otor]
            if esli:
                idler = esli
        if len(idler) > 1:
            dok = '; '.join(f'{D["kimlik"][i][0]} {D["kimlik"][i][1]} [{D["kimlik"][i][3]}]'
                            for i in idler)
            belirsiz.append(dict(ortak, adaylar=dok,
                                 sebep=f'{len(idler)} eşleşme, otör ayırmadı'))
            continue

        i = idler[0]
        wad, wyz, wfm, wdr, wkb, _rk = D['kimlik'][i]
        if wdr.lower() == 'accepted':
            kesin.append(dict(ortak, durum='KESİN', ONERI_kabul_ad=wad,
                              ONERI_yazar=wyz, ONERI_sinonim='',
                              wcvp_taxonid=i, familya=wfm, ONAY=''))
        elif wkb and wkb in D['kimlik']:
            kad, kyz, kfm, kdr, _, _ = D['kimlik'][wkb]
            if kdr.lower() != 'accepted':
                belirsiz.append(dict(ortak, adaylar=f'{wad} {wyz} [{wdr}] → {kad} [{kdr}]',
                                     sebep='yönlendirilen ad da kabul edilmiş değil'))
                continue
            kesin.append(dict(ortak, durum=f'KESİN ({wdr.lower()})',
                              ONERI_kabul_ad=kad, ONERI_yazar=kyz,
                              ONERI_sinonim=f'{wad} {wyz}'.strip(),
                              wcvp_taxonid=i, familya=kfm or wfm, ONAY=''))
        else:
            belirsiz.append(dict(ortak, adaylar=f'{wad} {wyz} [{wdr}]',
                                 sebep=f"durum '{wdr}' ve kabul edilen ad yok"))

    # İki kayıt aynı kabul edilen ada düşüyorsa bu otomatiğe bırakılamaz:
    # POWO narenciye kültigenlerini Citrus × aurantium altında topluyor, yani
    # portakal ile greyfurt aynı adı alıyor. Doğru olabilir ama makalenin
    # bilerek vereceği bir karar. Otörü boş gelen öneri de insana gider.
    from collections import Counter as _C
    _tekrar = {a for a, n in _C(x['ONERI_kabul_ad'] for x in kesin).items() if n > 1}
    _kalan = []
    for x in kesin:
        if x['ONERI_kabul_ad'] in _tekrar:
            belirsiz.append(dict(id=x['id'], bitki=x['bitki'],
                                 kayittaki_ad=x['kayittaki_ad'],
                                 sorgulanan_ad=x['sorgulanan_ad'],
                                 adaylar=f"{x['ONERI_kabul_ad']} {x['ONERI_yazar']}".strip(),
                                 sebep='birden çok kayıt aynı kabul edilen ada düşüyor'))
        elif not (x['ONERI_yazar'] or '').strip():
            belirsiz.append(dict(id=x['id'], bitki=x['bitki'],
                                 kayittaki_ad=x['kayittaki_ad'],
                                 sorgulanan_ad=x['sorgulanan_ad'],
                                 adaylar=x['ONERI_kabul_ad'],
                                 sebep='otör kısaltması boş geldi'))
        else:
            _kalan.append(x)
    kesin = _kalan

    d_ = os.path.join(KOK, 'veri', 'disa')
    with open(os.path.join(d_, 'ad-powo-tamamlama.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, ['id', 'bitki', 'kayittaki_ad', 'sorgulanan_ad', 'durum',
                               'ONERI_kabul_ad', 'ONERI_yazar', 'ONERI_sinonim',
                               'wcvp_taxonid', 'familya', 'ONAY'])
        w.writeheader(); w.writerows(kesin)
    with open(os.path.join(d_, 'ad-belirsiz.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, ['id', 'bitki', 'kayittaki_ad', 'sorgulanan_ad',
                               'adaylar', 'sebep'])
        w.writeheader(); w.writerows(belirsiz)

    from collections import Counter
    print(f'\n  KESİN    : {len(kesin)}')
    for k, v in Counter(x['durum'] for x in kesin).most_common():
        print(f'    {k}: {v}')
    print(f'  BELİRSİZ : {len(belirsiz)}')
    for k, v in Counter(x['sebep'] for x in belirsiz).most_common():
        print(f'    {k}: {v}')
    print('\nyazıldı: veri/disa/ad-powo-tamamlama.csv · veri/disa/ad-belirsiz.csv')
    print('⚠ Kayda YAZILMADI. ONAY sütunu dolmadan hiçbir alan kayda girmez.')
    print('⚠ otorite / otorite_kontrol_tarihi doldurulmadı — Faz 0 kural 3.')


if __name__ == '__main__':
    main()
