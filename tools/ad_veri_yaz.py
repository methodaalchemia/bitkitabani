#!/usr/bin/env python3
"""Onaylanan taslaklardan `ad_veri.py` üretir — veri makalesinin iki alanı.

Neden ayrı dosya: alanlar 357 kaydın 60+ kaynak dosyasına dağılmış durumda
(`data.json`, `kuyruk/*.py`, `en/p*.py`). Her birine anahtar enjekte etmek
gözden geçirilemez bir yama olurdu. Proje türetilmiş veriyi zaten böyle
taşıyor: `refs.OTHER`, `titck.TITCK`, `ema_monograf.json`. Bu dosya da öyle —
tek dosya, tek diff, geri alması bir satır.

NEDEN — dahil etme kriterinin kayıt kayıt nasıl karşılandığı (TR, EN).
        Kaynak: veri/disa/neden-taslak.csv · makale hattı 18 Aralık'ta onayladı.
ADLAR  — kabul edilen ad, otör kısaltması, sinonim, otorite, kontrol tarihi.
        Kaynak: veri/disa/ad-powo-tamamlama.csv (73 KESİN) + elle karara
        bağlanan 5 kayıt.

`otorite` ve `otorite_tarih`: Faz 0 kuralı ELLE doldurmayı yasaklıyordu;
18 Aralık'ta Eda otomatik yazmaya karar verdi. Tarih, adın çözüldüğü gün.
"""
import csv, os, sys, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISA = os.path.join(KOK, 'veri', 'disa')
COZUM_GUNU = '2026-12-17'      # 73 adın WCVP'den çözüldüğü gün
POWO_GUNU = '2026-12-18'       # POWO sayfasından tek tek doğrulananlar
POWO_GUNU2 = '2026-12-20'      # 19-20 Aralık'ta gelen iki yeni kayıt
POWO_GUNU3 = '2026-12-26'      # 21-26 Aralık'ta gelen altı yeni kayıt
POWO_GUNU4 = '2026-12-29'      # Parti 010 · 27-29 Aralık'ta gelen üç kayıt
KIMLIK_GUNU = '2026-12-08'     # powo_kimlik.json'un son güncellendiği gün

# Tek tek karara bağlanan kayıtlar. Beşlinin son öğesi OTORİTE: boşsa POWO.
#
# 18 Aralık 2026 — üç kayıt POWO'nun kapsamı dışında. POWO damarlı bitkilerin
# otoritesi; mantar, liken ve alg orada yok. Bu üçüne "POWO (Kew)" yazmak
# yanlış beyan olurdu. Her biri kendi alanının siciline soruldu ve adı,
# otörü ve güncel ad olduğu orada doğrulandı:
#   Amanita muscaria (L.) Lam.   — Index Fungorum kayıt 161267, güncel ad
#   Cetraria islandica (L.) Ach. — Index Fungorum kayıt 382416, güncel ad
#   Fucus vesiculosus L.         — WoRMS AphiaID 145548, durum "accepted"
# (AlgaeBase alg için alışılmış sicil ama sorgulanabilir bir uç nokta
#  vermiyor; WoRMS atıf verilebilir bir sicil ve alg taksonomisini taşıyor.
#  Künyede hangisinin yazılacağı makale hattının kararı.)
ELLE = {
    # WCVP/POWO bu yazımı taşıyor; kayıt 'Atropa belladonna' yazıyordu.
    'guzelavratotu': ('Atropa bella-donna', 'L.', 'Atropa belladonna L.', COZUM_GUNU),
    # x/z: kabul edilen yazım 'zanthorrhiza'.
    'javazerdecali': ('Curcuma zanthorrhiza', 'Roxb.', 'Curcuma xanthorrhiza Roxb.', COZUM_GUNU),
    # POWO narenciye kültigenlerini bu ad altında topluyor. İki kaydın aynı
    # kabul edilen adı alması gizlenmiyor; makalede yazılacak.
    'portakal': ('Citrus × aurantium', 'L.', 'Citrus × sinensis (L.) Osbeck', COZUM_GUNU),
    'greyfurt': ('Citrus × aurantium', 'L.', 'Citrus × paradisi Macfad.', COZUM_GUNU),
    # Doğrudan POWO sayfasından (urn:lsid:ipni.org:names:125755-3):
    # 'Cynara cardunculus var. scolymus (L.) Benth.' sinonim, kabul edilen ad
    # 'Cynara cardunculus subsp. cardunculus'. Otör BOŞ ve bu doğru: otonim
    # alt tür adı otör kısaltması taşımaz.
    'enginar': ('Cynara cardunculus subsp. cardunculus', '',
                'Cynara cardunculus var. scolymus (L.) Benth.', POWO_GUNU),
    # Turunç kaydın kendi adı zaten bu; portakal ve greyfurt için onaylanan
    # adla aynı, yani yeni bir taksonomik iddia değil. Üç kayıt aynı kabul
    # edilen adı paylaşıyor ve bu makalede yazılacak.
    'turunc': ('Citrus × aurantium', 'L.', '', POWO_GUNU),
    # POWO sayfasından (77394892-1): 'Rosa × damascena' Herrm. ana takson
    # sayfası, altında 42 sinonim; yapay melez (R. gallica × R. moschata).
    # Kayıt melez işaretsiz yazıyordu.
    'gul': ('Rosa × damascena', 'Herrm.', 'Rosa damascena', POWO_GUNU),
    # POWO dışı üçlü (gerekçe yukarıda).
    'sinekmantari': ('Amanita muscaria', '(L.) Lam.', '', POWO_GUNU, 'Index Fungorum'),
    'izlandalikeni': ('Cetraria islandica', '(L.) Ach.', '', POWO_GUNU, 'Index Fungorum'),
    'esmersuyosunu': ('Fucus vesiculosus', 'L.', '', POWO_GUNU, 'WoRMS'),
    # 19-20 Aralık'ta kataloğa giren iki kayıt; POWO'ya tek tek soruldu,
    # ikisi de kabul edilen ad ve sinonimi yok.
    # Morus alba L.          — urn:lsid:ipni.org:names:30051955-2, accepted
    # Phoenix dactylifera L. — urn:lsid:ipni.org:names:668912-1,  accepted
    'hurma': ('Phoenix dactylifera', 'L.', '', POWO_GUNU2),
    'beyazdut': ('Morus alba', 'L.', '', POWO_GUNU2),
    # 21-26 Aralık'ta günde bir kayıt girdi; altısı da POWO'ya tek tek
    # soruldu, altısı da kabul edilen ad ve sinonimi yok.
    #   Populus nigra L.            urn:lsid:ipni.org:names:776790-1
    #   Pelargonium graveolens      urn:lsid:ipni.org:names:376259-1
    #   Sesamum indicum L.          urn:lsid:ipni.org:names:675971-1
    #   Ferula assa-foetida L.      urn:lsid:ipni.org:names:842190-1
    #   Pinus pinaster Aiton        urn:lsid:ipni.org:names:263216-1
    #   Angelica archangelica L.    urn:lsid:ipni.org:names:837560-1
    # ⚠️ kavak: POWO'da iki Populus nigra var. 'Populus nigra Mill.'
    # (776791-1) Populus alba sinonimi; kaydın otörü L., yani 776790-1.
    'kavak': ('Populus nigra', 'L.', '', POWO_GUNU3),
    'itir': ('Pelargonium graveolens', "L'Hér.", '', POWO_GUNU3),
    'susam': ('Sesamum indicum', 'L.', '', POWO_GUNU3),
    'hiltit': ('Ferula assa-foetida', 'L.', '', POWO_GUNU3),
    'sahilcami': ('Pinus pinaster', 'Aiton', '', POWO_GUNU3),
    'angelika': ('Angelica archangelica', 'L.', '', POWO_GUNU3),
    # 27-29 Aralık'ta günde bir kayıt girdi — akış açığının üçüncü tekrarı.
    # Üçü de POWO'ya tek tek soruldu, üçü de kabul edilen ad, sinonimi yok.
    #   Panax quinquefolius L. urn:lsid:ipni.org:names:300467-2
    #   Morus nigra L.         urn:lsid:ipni.org:names:854688-1
    #   Thuja occidentalis L.  urn:lsid:ipni.org:names:263956-1
    'amerikanginsengi': ('Panax quinquefolius', 'L.', '', POWO_GUNU4),
    'karadut': ('Morus nigra', 'L.', '', POWO_GUNU4),
    'mazi': ('Thuja occidentalis', 'L.', '', POWO_GUNU4),
    # Parti 010 · hinttatulasi — ad-belirsiz.csv'de iki aday vardı ve otör
    # ayırmıyordu (ikisi de 'Datura metel L.'): biri [Illegitimate], biri
    # [Accepted]. Belirsizlik WCVP'nin yerel kopyasındaydı; POWO'nun canlı
    # sorgusu tek bir kayıt döndürüyor ve o kabul edilen:
    #   Datura metel L. urn:lsid:ipni.org:names:314739-2  accepted
    'hinttatulasi': ('Datura metel', 'L.', '', POWO_GUNU4),

}


def _oku(ad):
    return list(csv.DictReader(open(os.path.join(DISA, ad), encoding='utf-8')))


def main():
    neden = {}
    for x in _oku('neden-taslak.csv'):
        if x['neden_tr']:
            neden[x['id']] = (x['neden_tr'], x['neden_en'])

    adlar = {}
    # 238 EŞLEŞTİ kaydı: kaynak `powo_kimlik.json` (POWO kimlikli).
    # 18 Aralık'ta 238'inin TAMAMI IPNI'de kimliğiyle doğrulandı: ad ve otör
    # birebir uydu, cevapsız kalan yok. Hiçbirinde ad değişmiyor — bu parti
    # yalnız mevcut doğru ada kabul edilen ad, otör ve sinonim ekliyor.
    for x in _oku('ad-taslak.csv'):
        if x['durum'] != 'EŞLEŞTİ' or not x['ONERI_kabul_ad']:
            continue
        adlar[x['id']] = (x['ONERI_kabul_ad'], x['ONERI_yazar'],
                          x.get('ONERI_sinonim') or '', KIMLIK_GUNU, '')
    for x in _oku('ad-powo-tamamlama.csv'):
        if not x['ONERI_kabul_ad']:
            continue
        adlar[x['id']] = (x['ONERI_kabul_ad'], x['ONERI_yazar'],
                          x['ONERI_sinonim'] or x['kayittaki_ad'], COZUM_GUNU, '')
    cakisma = sorted(set(adlar) & set(ELLE))
    # ELLE girdileri dörtlü de olabilir beşli de; beşliye tamamlanıyor.
    adlar.update({k: (v + ('',))[:5] if len(v) == 4 else v for k, v in ELLE.items()})

    satir = ['# -*- coding: utf-8 -*-',
             '"""Veri makalesi alanları — tools/ad_veri_yaz.py üretir, ELLE DÜZENLENMEZ.',
             '',
             'NEDEN: id -> (tr, en)  · dahil etme kriterinin kayıtta nasıl karşılandığı',
             'ADLAR: id -> (kabul edilen ad, otör, sinonim, kontrol tarihi, otorite)',
             '       otorite boşsa POWO (Kew). Mantar ve liken Index Fungorum,',
             '       alg WoRMS: POWO damarlı bitki sicili, bunlar orada yok.',
             '',
             'Otorite her kayıtta POWO (Kew). Adlar POWO\'nun taksonomik omurgası olan',
             'WCVP\'nin 2026-06-04 kopyasından çözüldü; zor vakalar doğrudan POWO',
             'sayfasından doğrulandı (badem, enginar).',
             '"""',
             'OTORITE = "POWO (Kew)"', '', 'NEDEN = {']
    for pid in sorted(neden):
        tr, en = neden[pid]
        satir.append(f'    {pid!r}: ({tr!r},\n     {en!r}),')
    satir += ['}', '', 'ADLAR = {']
    for pid in sorted(adlar):
        satir.append(f'    {pid!r}: {adlar[pid]!r},')
    satir += ['}', '']

    yol = os.path.join(KOK, 'ad_veri.py')
    open(yol, 'w', encoding='utf-8').write('\n'.join(satir))
    print(f'yazıldı: ad_veri.py · NEDEN {len(neden)} · ADLAR {len(adlar)}')
    if cakisma:
        print(f'  elle karar CSV önerisini ezdi: {", ".join(cakisma)}')
    ozel = {k: v[4] for k, v in adlar.items() if len(v) > 4 and v[4]}
    if ozel:
        print('  POWO dışı otorite: ' + ', '.join(f'{k} → {v}' for k, v in sorted(ozel.items())))
    bos_yazar = [k for k, v in adlar.items() if not v[1]]
    if bos_yazar:
        print(f'  otörsüz (otonim olabilir): {", ".join(bos_yazar)}')


if __name__ == '__main__':
    main()
