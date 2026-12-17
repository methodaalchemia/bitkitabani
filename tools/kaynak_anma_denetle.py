#!/usr/bin/env python3
"""Metinde adı geçen kaynak, kaynakçada da var mı? Liste çıkarır, düzeltmez.

    python3 tools/kaynak_anma_denetle.py        # veri/disa/kaynak-anma.csv
    python3 tools/kaynak_anma_denetle.py --ozet

14 Aralık 2026, Köse değerlendirmesi: maca sayfası kontrendikasyonları bir
TİTCK monografına dayandırıyor ama monograf kaynakçada görünmüyordu.

Ölçüm o bulguyu KISMEN doğruladı ve kısmını düzeltti: monograf sayfada
vardı — güvenlik bölümünde, gerçek adresiyle bağlantılı. Kaynakçada ve
dışa aktarımda yoktu. 54 kayıt bu durumdaydı; makale hattı CSV'ye baktığı
için kaynağı hiç yok sandı. Bağlantı sayfada vardı, veride yoktu; ikisi
aynı şey değil ve ikincisi de bir hata. `ref_items` düzeltildi.

Bu araç aynı hatanın başka kurumlarda tekrarlanıp tekrarlanmadığına bakar.

ÜÇ DURUM:
  VAR            — kurum kaynakçada, adresiyle
  YOKLUK BEYANI  — kayıt "o kurumun monografı yok" diyor; eksik değil, dürüst
  YOK            — metin anıyor, kaynakçada karşılığı yok   ← iş burada
  DOĞRULANAMAZ   — dergi/derleme adı anılmış; adres eşlemesi yok, göz ister
"""
import argparse
import csv
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)

# Anılınca kaynakçada adresi beklenen kurumlar.
KURUM = [
    ('TİTCK', r'TİTCK|Türkiye İlaç ve Tıbbi Cihaz Kurumu',
     ('titck.gov.tr', 'titck')),
    ('EMA', r'\bEMA\b|Avrupa İlaç Ajansı', ('ema.europa.eu', 'avrupa ilaç ajansı')),
    # 15 Aralık 2026: adres eşlemesi DOI biçimli künyeyi kaçırıyordu. Lima
    # fasulyesinin EFSA görüşü kaynakçada doi.org/10.2903/... olarak duruyor;
    # araç 'EFSA yok' diyordu. Makale hattının bulgusu, haklı.
    ('DSÖ', r'\bDSÖ\b|Dünya Sağlık Örgütü|\bWHO\b',
     ('who.int', 'inchem.org', 'dünya sağlık örgütü', 'fao/who', 'jecfa',
      'who/cds', 'who/mhp', 'whopes', 'cxs ', 'codex')),
    ('NCCIH', r'\bNCCIH\b', ('nccih.nih.gov',)),
    # 17 Aralık 2026, kayıt hattının 4. kalıbı: künye düzenlemeyi ADIYLA anıyor,
    # onu çıkaran kurumu değil. sassafras'ın kaynakçasında 'ABD 21 CFR 189.180:
    # Safrole' zaten duruyordu; araç 'FDA' dizgesini aradığı için göremedi.
    ('FDA', r'\bFDA\b', ('fda.gov', '21 cfr', '21 c.f.r', 'ecfr.gov', 'federal register',
                        'federal düzenlemeler', 'accessdata')),
    ('UNODC', r'\bUNODC\b', ('unodc.org',)),
    ('IARC', r'\bIARC\b|Uluslararası Kanser Araştırmaları',
     ('iarc.who.int', 'publications.iarc', 'iarc monographs')),
    ('Resmî Gazete', r'Resmî Gazete|Resmi Gazete', ('resmigazete.gov.tr',)),
    ('EFSA', r'\bEFSA\b', ('efsa.europa.eu', '10.2903/', 'efsa gıda', 'efsa panel',
                            'efsa journal')),
    ('ESCOP', r'\bESCOP\b', ('escop.com',)),
    ('Baytop', r'Baytop', ('',)),   # kitap: adressiz künye olarak geçer
]

# Adres eşlemesi olmayan anmalar: dergi adı, derleme, yıl. Göz ister.
DERGI = re.compile(
    r'\b(Planta Medica|Phytotherapy Research|Journal of Ethnopharmacology|'
    r'Fitoterapia|Phytomedicine|Frontiers in Pharmacology|Ege Tıp|'
    r'Türkiye Herboloji|Black Sea Journal)\b')

# Kaynaksız anmanın en ağır hâli: miktar ya da süre, anılan kuruma dayandırılmış.
# "DSÖ monografı günde iki-üç kez 300-500 mg veriyor" diyen kayıtta DSÖ kaynağı
# yoksa, okuyan dozu doğrulayamaz. İş listesi buradan başlamalı.
MIKTAR = re.compile(r'\d+[.,]?\d*\s*(mg|g|ml|gram|damla|kapsül|bardak|kaşık)'
                    r'|günde\s+\w+\s*(kez|defa)|\d+\s*(gün|hafta|ay)\b', re.I)

# Metinde doğrudan anılan künye kimliği.
KIMLIK = re.compile(r'\b(PMID[: ]?\d{6,9}|PMC\d{6,9}|10\.\d{4,9}/\S+)\b', re.I)

# Yokluğu söyleyen cümle, eksik kaynak değildir. "EMA monografı yoktur" ya da
# "EMA bu tür için monograf kabul etmemiş" diyen kayıt dürüst davranıyor; ilk
# ölçümde 134 eksikten büyük kısmı buydu. Aynı yanlış pozitif şeftali kaydında
# da görülmüştü: olmayan bir kısıtlamayı anmak, kısıtlama koymak değil.
YOKLUK = re.compile(
    r'monograf[ıi]?\s*(yok\w*|bulunmuyor\w*|mevcut değil)|monograf\w*\s*kabul etme|'
    # 15 Aralık 2026: 26 TİTCK 'eksiği'nin neredeyse hepsi aslında yokluk
    # beyanıymış — 'monograf bulunmadığından', 'bulunamadı', 'yer almıyor'.
    # Desen bu kalıpları tanımıyordu, dürüst kayıtlar eksik sayılıyordu.
    r'bulunma(dığ|yan|mas)\w*|bulunamad\w*|yer almıyor|rastlanmad\w*|'
    r'arasında (yok|bulunmuyor)|listele\w*\s*(de|da|nde|nda)[^.]{0,40}bulunma|'
    # 17 Aralık 2026, kayıt hattının 1. kalıbı: "ne X'in monografı ne de Y
    # sayfası vardır" cümlesinde X ve Y anılmış kaynak sayılıyordu. Cümle tam
    # tersini söylüyor — üstelik yönergenin 2. yazım kuralının istediği biçim,
    # yani doğru yazılmış kayıt cezalandırılıyordu. Dar desen yalnız
    # "ne … ne … monografı var" kalıbını tanıyordu; genel biçim gerekiyor.
    r'\bne\b[^.]{0,160}?\bne de\b|'
    r'ne\s+\w+\s+ne\s+\w+\s+monograf\w*\s+var|'
    r'(yok|bulunmuyor|kabul etmemiş|yayımlamamış|tanımıyor|değerlendirmemiş)\w*', re.I)

ALANLAR = ('guvNot', 'bilim', 'haz', 'ilginc')

# 17 Aralık 2026, kayıt hattının 2. kalıbı: kayıt monografın BAŞKA TÜRE ait
# olduğunu açıkça yazıyor (çarkıfelek meyvesi → Passiflora incarnata, misk
# adaçayı → Salvia officinalis, zahter → kekiğin EMA verisi). Projenin istediği
# davranış tam bu; beyaz pelin dersinin kurumsallaşmış hâli. Eksik sayılamaz.
IKILI = re.compile(r'\b([A-Z][a-z]{2,})\s+([a-z]{3,})\b')


def _capraz(cumle, kendi_la):
    """Cümlede kaydın kendi türünden FARKLI bir ikili ad geçiyor mu."""
    kendi = ' '.join(str(kendi_la or '').split()[:2]).lower()
    for cins, ep in IKILI.findall(cumle or ''):
        ad = f'{cins} {ep}'.lower()
        if kendi and ad != kendi and not kendi.startswith(cins.lower() + ' '):
            return ad
        if kendi and ad != kendi and kendi.startswith(cins.lower() + ' '):
            return ad          # aynı cins, başka tür: asıl tuzak bu
    return ''


def _duz(s):
    return re.sub(r'\s+', ' ', re.sub(r'\*\*|—', ' ', str(s or ''))).strip()


def metin(q):
    par = [_duz(q.get(a)) for a in ALANLAR]
    for b in (q.get('kul') or []):
        par += [_duz(x) for x in (b if isinstance(b, (list, tuple)) else [b])]
    return ' '.join(x for x in par if x)


def _cumle(t, desen):
    """Kurumun geçtiği cümle — bağlam EŞLEŞMENİN ÇEVRESİNDEN kesilir.

    17 Aralık 2026: eski sürüm cümlenin ilk 160 karakterini veriyordu. Uzun
    bileşik cümlede kurum adı 160'tan sonra kalınca çıktı "EMA cümlesi IARC
    diye sayılmış" gibi görünüyordu; kayıt hattı bunu 3. kalıp diye bildirdi.
    Oysa dağ nanesi kaydı gerçekten IARC'ı anıyor ("Uluslararası Kanser
    Araştırmaları Ajansı pulegonu 2B grubunda sınıflandırır"); yanıltan şey
    denetçinin kendi çıktısıydı. Bağlam artık eşleşmeyi ortalıyor.
    """
    for c in re.split(r'(?<=[.!?])\s+', t):
        m = re.search(desen, c)
        if m:
            c = c.strip()
            if len(c) <= 200:
                return c
            bas = max(0, m.start() - 70)
            son = min(len(c), m.end() + 130)
            return ('…' if bas else '') + c[bas:son].strip() + ('…' if son < len(c) else '')
    return ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cikti', default=os.path.join(KOK, 'veri', 'disa', 'kaynak-anma.csv'))
    ap.add_argument('--ozet', action='store_true')
    ns = ap.parse_args()

    import build   # build.P ve ref_items: kaynakçanın tek doğru kaynağı
    satir = []
    for p in build.P:
        t = metin(p)
        if not t:
            continue
        try:
            adres = ' '.join((u or '') for _k, _t, u in build.ref_items(p)).lower()
            kunye = ' '.join((x or '') for _k, x, _u in build.ref_items(p))
        except Exception:
            adres, kunye = '', ''
        for ad, desen, alanlar in KURUM:
            if not re.search(desen, t):
                continue
            if ad == 'Baytop':
                var = 'Baytop' in kunye
            else:
                # 15 Aralık 2026, kayıt hattının bulgusu: kurum kaynakçada
                # TÜRKÇE künyeyle duruyor olabilir — "EFSA Gıda Zinciri
                # Bulaşanları Paneli", "FAO/WHO Gıda Katkı Maddeleri Ortak
                # Uzman Komitesi". Yalnız adrese bakınca bunlar "yok"
                # sayılıyordu; chia'yı ben de böyle eksik ölçmüştüm.
                hepsi = (adres + ' ' + kunye.lower())
                var = any(a and a in hepsi for a in alanlar)
            c = _cumle(t, desen)
            if var:
                durum = 'VAR'
            elif YOKLUK.search(c):
                durum = 'YOKLUK BEYANI'   # kayıt kaynağın olmadığını söylüyor
            elif _capraz(c, p.get('la')):
                durum = 'ÇAPRAZ ATIF'     # kaynak açıkça başka türe atfedilmiş
            else:
                durum = 'YOK'
            satir.append([p['id'], p.get('tr', ''), ad, durum, c])
        for m in set(DERGI.findall(t)):
            satir.append([p['id'], p.get('tr', ''), m, 'DOĞRULANAMAZ', _cumle(t, re.escape(m))])
        for m in set(x[0] if isinstance(x, tuple) else x for x in KIMLIK.findall(t)):
            k = re.sub(r'^PMID[: ]?', '', m, flags=re.I)
            satir.append([p['id'], p.get('tr', ''), m,
                          'VAR' if k.lower() in adres else 'YOK', _cumle(t, re.escape(m))])

    say = {}
    for r in satir:
        say[r[3]] = say.get(r[3], 0) + 1
    print('kayıt: %d · anma: %d' % (len(build.P), len(satir)))
    for k in ('VAR', 'YOKLUK BEYANI', 'ÇAPRAZ ATIF', 'YOK', 'DOĞRULANAMAZ'):
        print('  %-14s %4d' % (k, say.get(k, 0)))
    eksik = {}
    for r in satir:
        if r[3] == 'YOK':
            eksik[r[2]] = eksik.get(r[2], 0) + 1
    dozlu = [r for r in satir if r[3] == 'YOK' and MIKTAR.search(r[4])]
    print('  bunlardan MİKTAR/SÜRE taşıyan (önce bunlar): %d' % len(dozlu))
    if eksik:
        print('eksik olanlar: ' + ', '.join('%s %d' % x for x in sorted(
            eksik.items(), key=lambda x: -x[1])))

    if ns.ozet:
        return 0
    os.makedirs(os.path.dirname(ns.cikti), exist_ok=True)
    with open(ns.cikti, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'bitki', 'anilan_kaynak', 'durum', 'kanit_cumlesi'])
        w.writerows(satir)
    print('yazıldı: %s · %d satır' % (ns.cikti, len(satir)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
