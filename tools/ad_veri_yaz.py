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
KIMLIK_GUNU = '2026-12-08'     # powo_kimlik.json'un son güncellendiği gün

# Makale hattının 18 Aralık onayında tek tek karara bağlanan beş kayıt.
# Dördü yazım/çöküş kararı, biri doğrudan POWO sayfasından doğrulandı.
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
                          x.get('ONERI_sinonim') or '', KIMLIK_GUNU)
    for x in _oku('ad-powo-tamamlama.csv'):
        if not x['ONERI_kabul_ad']:
            continue
        adlar[x['id']] = (x['ONERI_kabul_ad'], x['ONERI_yazar'],
                          x['ONERI_sinonim'] or x['kayittaki_ad'], COZUM_GUNU)
    cakisma = sorted(set(adlar) & set(ELLE))
    adlar.update(ELLE)

    satir = ['# -*- coding: utf-8 -*-',
             '"""Veri makalesi alanları — tools/ad_veri_yaz.py üretir, ELLE DÜZENLENMEZ.',
             '',
             'NEDEN: id -> (tr, en)  · dahil etme kriterinin kayıtta nasıl karşılandığı',
             'ADLAR: id -> (kabul edilen ad, otör, sinonim, kontrol tarihi)',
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
    bos_yazar = [k for k, v in adlar.items() if not v[1]]
    if bos_yazar:
        print(f'  otörsüz (otonim olabilir): {", ".join(bos_yazar)}')


if __name__ == '__main__':
    main()
