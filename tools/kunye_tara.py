#!/usr/bin/env python3
"""Yayındaki BÜTÜN PubMed künyelerini tek seferde tarar.

Neden: `yayin_denetim.py` yalnız o turda dokunulan kaydı denetliyor. Aynı
desen (künyede ilk yazar ya da yıl eksik) 17 Aralık'a kadar SEKİZ ayrı turda
kapıyı kilitledi — her turda iki üç kayıt, hep yenisi. Tek tek çıktığı için
her seferinde bir PR bloke oluyor. Bu araç deseni bir kerede görünür kılar.

Ayrıca `yayin_denetim.py` yalnız kaydın kendi `kaynak` alanına bakıyor;
`data.json` kayıtlarında o alan yok, künyeleri `refs.OTHER`'dan geliyor.
Bu araç ikisini de okur, yani 119 data.json kaydı da taranır.

Yazmaz, düzeltmez: yalnız listeler. Künye düzeltmek kayıt hattının işi.
Çıktı: veri/disa/kunye-eksik.csv
"""
import csv, json, os, re, subprocess, sys, time, unicodedata, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)
UA = 'BitkiTabani/1.0 (https://bitkitabani.com)'
_KESME = str.maketrans('', '', "'\u2019\u02bc`")

def sade(t):
    t = unicodedata.normalize('NFKD', t or '').encode('ascii', 'ignore').decode().lower()
    return t.translate(_KESME)

# NCBI ad biçimi "Soyad BH" (son parça baş harfler). Soyadı tek parça sanmak
# "da Silva JB" gibi adlarda yanlış pozitif üretir; yanlış HATA kapıyı boşuna
# kilitlediği için kendisi bir arıza biçimidir.
_PARCACIK = {'van', 'de', 'del', 'da', 'dos', 'von', 'der', 'den', 'el', 'al',
             'le', 'la', 'di', 'do', 'bin', 'ibn', 'st'}


def _soyad(ad):
    """Künyede aranacak ayırt edici soyad parçası."""
    parcalar = sade(ad).split()
    if len(parcalar) > 1:
        parcalar = parcalar[:-1]          # son parça baş harfler
    anlamli = [p for p in parcalar if p not in _PARCACIK and len(p) > 2]
    return max(anlamli, key=len) if anlamli else (parcalar[0] if parcalar else '')


# Kurumsal yazar (EFSA panelleri, komiteler): NCBI'nin verdiği ad bir soyad
# değil, kurumun tam İngilizce adı. Künye o kurumu Türkçe adıyla anıyorsa
# soyad eşleşmesi tutmaz ve araç olmayan bir eksik bildirir. Kayıt hattı,
# 20 Aralık 2026: barutagaci/ravent ve domates/patates künyeleri doğruydu.
KURUMSAL = re.compile(r'\b(panel|committee|group|consortium|collaboration|'
                      r'task force|network|society|agency)\b', re.I)

# Sürekli güncellenen veritabanları: künyede yıl vermemek doğru.
SUREKLI = re.compile(r'LiverTox|Lactation Database|LactMed|StatPearls|GeneReviews', re.I)


def yayindakiler():
    """data.json P + yayın tarihi geçmiş kuyruk kayıtları."""
    D = json.load(open(os.path.join(KOK, 'data.json'), encoding='utf-8'))
    kayitlar = {p['id']: p for p in D['P']}
    bugun = os.environ.get('BT_DAY') or datetime.date.today().isoformat()
    import kuyruk
    for p in kuyruk.Q:
        if p['id'] in kayitlar:
            continue
        if (p.get('yayin') or '9999') <= bugun:
            kayitlar[p['id']] = p
    return kayitlar


def kunyeler(kayitlar):
    """(id, baslik, url) üçlüleri: refs.OTHER + kaydın kendi kaynak alanı."""
    import refs
    out = []
    for pid, p in kayitlar.items():
        for ad, url in list(refs.OTHER.get(pid) or []) + list(p.get('kaynak') or []):
            out.append((pid, ad, url))
    return out


def pmidler(uclu):
    """PMID -> [(id, baslik)] — aynı PMID birden çok kayıtta geçebilir."""
    d = {}
    for pid, ad, url in uclu:
        m = re.search(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)', url or '')
        if m:
            d.setdefault(m.group(1), []).append((pid, ad))
    return d


def ncbi(pmid_listesi, parti=150):
    """Toplu esummary. Tek tek sormak 600+ istek demek; NCBI hız sınırı veriyor."""
    bilgi = {}
    for i in range(0, len(pmid_listesi), parti):
        dilim = pmid_listesi[i:i + parti]
        for deneme in range(4):
            r = subprocess.run(
                ['curl', '-sL', '-m', '90', '-A', UA,
                 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi'
                 f'?db=pubmed&retmode=json&id={",".join(dilim)}'],
                capture_output=True, text=True)
            try:
                sonuc = json.loads(r.stdout)['result']
                alindi = {k: v for k, v in sonuc.items()
                          if k != 'uids' and (v.get('title') or v.get('authors'))}
                if alindi:
                    bilgi.update(alindi)
                    break
            except Exception:
                pass
            time.sleep(3 * (deneme + 1))
        else:
            print(f'  ⚠ {len(dilim)} PMID alınamadı (dört deneme): {dilim[0]}…')
        print(f'  {min(i + parti, len(pmid_listesi))}/{len(pmid_listesi)}', flush=True)
        time.sleep(1)
    return bilgi


def main():
    kayitlar = yayindakiler()
    uclu = kunyeler(kayitlar)
    pm = pmidler(uclu)
    print(f'{len(kayitlar)} yayın kaydı · {len(uclu)} künye · {len(pm)} ayrı PMID')
    bilgi = ncbi(sorted(pm))

    satirlar, dogrulanamadi = [], []
    for pmid, yerler in sorted(pm.items()):
        k = bilgi.get(pmid)
        if not k:
            dogrulanamadi.append(pmid)
            for pid, ad in yerler:
                satirlar.append(dict(id=pid, pmid=pmid, sorun='NCBI_DOGRULANAMADI',
                                     beklenen='', kunye=ad, baslik=''))
            continue
        yazarlar = k.get('authors') or []
        ilk = yazarlar[0].get('name', '') if yazarlar else ''
        yazar = '' if KURUMSAL.search(ilk) else _soyad(ilk)
        yil = (k.get('pubdate') or '')[:4]
        baslik = (k.get('title') or '').rstrip('.')
        for pid, ad in yerler:
            a = sade(ad)
            if yazar and yazar not in a:
                satirlar.append(dict(id=pid, pmid=pmid, sorun='ILK_YAZAR_YOK',
                                     beklenen=yazar, kunye=ad, baslik=baslik))
            if yil and yil not in ad and not SUREKLI.search(ad):
                satirlar.append(dict(id=pid, pmid=pmid, sorun='YIL_YOK',
                                     beklenen=yil, kunye=ad, baslik=baslik))

    yol = os.path.join(KOK, 'veri', 'disa', 'kunye-eksik.csv')
    with open(yol, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, ['id', 'pmid', 'sorun', 'beklenen', 'kunye', 'baslik'])
        w.writeheader()
        w.writerows(satirlar)

    from collections import Counter
    c = Counter(s['sorun'] for s in satirlar)
    kayit_sayisi = len({s['id'] for s in satirlar})
    print(f'\nyazıldı: {yol} · {len(satirlar)} satır')
    for k_, v in c.most_common():
        print(f'  {k_}: {v}')
    print(f'  etkilenen kayıt: {kayit_sayisi}')
    if dogrulanamadi:
        print(f'  ⚠ NCBI\'de doğrulanamayan {len(dogrulanamadi)} PMID — ağ olabilir, '
              f'"künye yanlış" demek DEĞİL')


if __name__ == '__main__':
    main()
