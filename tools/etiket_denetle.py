#!/usr/bin/env python3
"""Güvenlik etiketi ile güvenlik notu çelişiyor mu? Liste çıkarır, düzeltmez.

    python3 tools/etiket_denetle.py            # veri/disa/etiket-celiski.csv
    python3 tools/etiket_denetle.py --ozet     # yalnız sayılar

14 Aralık 2026, Köse değerlendirmesi: maca sayfası "Genelde güvenli" etiketi
taşırken kendi metninde hipertansiyon, hormona bağlı kanser, hamilelik,
emzirme ve 12 yaş altı kontrendikasyonları yazıyor.

NEDEN ÜÇ KADEME: ilk ölçüm 132 "dusuk" kaydın 107'sini işaretledi. O sayı
kullanılamaz — papatya, ıhlamur ve lavanta da hamilelikte temkin notu taşır
ve bu onları "genelde güvenli" olmaktan çıkarmaz. "Veri yok, kaçınılması
önerilir" ile "hipertansiyonda kullanılmaz" aynı cümle değil. Bu yüzden
bulgular ağırlığa göre ayrılır; karar kademeye göre verilir.

Düzeltme YAPILMAZ: hangi etiketin doğru olduğu kayıt hattının kararıdır.
Bu araç yalnız nereye bakılacağını söyler.
"""
import argparse
import csv
import json
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)

# Kademe 1 — ölüm ya da zehirlenme anılıyor. "Genelde güvenli" ile bir arada
# duramaz; kaydın ya etiketi ya cümlesi yanlıştır.
# 'bölüm' sözcüğü 'ölüm' içeriyor: ayrıkotu kaydı "etkileşim bölümleri boş"
# dediği için AĞIR'a düşmüştü. Önündeki harf sesliyse/harfse eşleşme sayılmaz.
# 15 Aralık 2026, kayıt hattının bulgusu: AĞIR kademesi olumsuzlamayı
# çözmüyordu. `sunanesi`nin cümlesi 8 g/kg'a kadar ölüm GÖRÜLMEDİĞİNİ söylüyor,
# `gelincik`inki "insanlar için yeterli veri yoktur" diyor — ikisi de çelişki
# değil, biri güvenlik kanıtı öteki yokluk beyanı. Olumsuzlanan ölüm, ölüm
# değildir.
OLUMSUZ = re.compile(
    r'(görülme|rastlan|bildirilme|saptanma|gözlenme)\w*\s*(di|dı|miş|mış|yor)?'
    r'\w*\b|yeterli veri (yok|bulunm)|veri yoktur|kanıt (yok|bulunm)', re.I)

AGIR = re.compile(r'(?<![0-9A-Za-zÇĞİÖŞÜçğıöşü])(ölümcül|ölüm\w*|öldür\w*)'
                  r'|zehirlen|fatal\b|letal\b', re.I)

# Kademe 2 — koşula bağlı açık yasak. Temkin değil, kontrendikasyon.
ACIK = re.compile(
    r'(kullanılmaz|kullanılmamalı|kullanılması yasak|kontrendike)'
    r'|(hipertansiyon|tansiyon|kanser|miyom|endometriyoz|tiroit|tiroid|epilepsi|'
    r'karaciğer|böbrek|safra|ülser|kalp yetmezliği)[^.]{0,80}'
    r'(kullanılmaz|kullanılmamalı|kontrendike)', re.I)

# Kademe 3 — yaygın temkin. Tek başına çelişki değil; bağlam için sayılır.
YUMUSAK = {
    'hamilelik': re.compile(r'hamile|gebe', re.I),
    'emzirme': re.compile(r'emzir|laktasyon', re.I),
    'yaş sınırı': re.compile(r'\b\d{1,2}\s*yaş[^.]{0,20}(küçük|altınd)|çocuklarda kullanılmaz', re.I),
    'ilaç etkileşimi': re.compile(r'etkileş|birlikte kullanıl', re.I),
}

# Notun KENDİ ilk cümlesi de güvence verebilir: maca'nın güvenlik notu
# "Gıda olarak güvenlidir." ile başlıyor, tiroit uyarısı ondan sonra geliyor.
# Rozet askıya alındı ama bu cümle kaydın kendi metni; ayrı sütunda işaretlenir
# ki kayıt hattı aynı satırda görsün. 15 Aralık 2026, makale hattının bulgusu.
ILK_GUVENCE = re.compile(
    r'^(genelde güvenli|güvenli(dir)?|gıda olarak güvenli|besin olarak güvenli|'
    r'yaygın(ca)? kullanıl)', re.I)

# Etiketin güvence verdiği kademe. data.json'daki GUV eşlemesi değişirse
# burası da değişmeli; etiketin metni değil anahtarı ölçülür.
GUVENCE = ('dusuk',)


def kayitlar():
    """(yayındakiler, kuyrukta bekleyenler).

    build.P ile aynı süzgeç, ama build çalıştırılmadan: kuyruk kaydı yayın
    tarihi bugünü geçmemişse ve data.json'da aynı id yoksa yayındadır
    (bkz. build.py, 'yayın kuyruğu' bölümü). Bekleyenler ayrı sayılır —
    bugün canlı değiller ama sıraları gelince aynı etiketle çıkacaklar.
    """
    import datetime
    import kuyruk
    D = json.load(open(os.path.join(KOK, 'data.json'), encoding='utf-8'))
    bugun = datetime.date.today()
    if os.environ.get('BT_DAY'):
        bugun = datetime.date.fromisoformat(os.environ['BT_DAY'])
    var = {q['id'] for q in D['P']}
    yayinda, bekleyen = list(D['P']), []
    for q in kuyruk.Q:
        if q['id'] in var:
            continue
        (bekleyen if datetime.date.fromisoformat(q['yayin']) > bugun
         else yayinda).append(q)
    return yayinda, bekleyen


def _duz(s):
    return re.sub(r'\s+', ' ', re.sub(r'\*\*|—', ' ', str(s or ''))).strip()


def _cumleler(t):
    return [c.strip() for c in re.split(r'(?<=[.!?])\s+', t) if c.strip()]


def bak(q):
    """(kademe, sebep, kanit_cumlesi) ya da None."""
    if q.get('guv') not in GUVENCE:
        return None
    not_ = _duz(q.get('guvNot'))
    if not not_:
        return ('BOŞ NOT', 'güvenlik notu yok, etiket yine de güvence veriyor', '')
    for c in _cumleler(not_):
        if AGIR.search(c) and not OLUMSUZ.search(c):
            return ('AĞIR', 'ölüm/zehirlenme anılıyor', c)
    for c in _cumleler(not_):
        if ACIK.search(c):
            return ('AÇIK', 'koşula bağlı açık yasak', c)
    bulgu = [ad for ad, r in YUMUSAK.items() if r.search(not_)]
    if bulgu:
        c = next((c for c in _cumleler(not_)
                  if any(r.search(c) for r in YUMUSAK.values())), '')
        return ('YUMUŞAK', ', '.join(bulgu), c)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cikti', default=os.path.join(KOK, 'veri', 'disa', 'etiket-celiski.csv'))
    ap.add_argument('--ozet', action='store_true')
    ns = ap.parse_args()

    yayinda, bekleyen = kayitlar()
    satir = []
    for durum, K in (('yayında', yayinda), ('kuyrukta', bekleyen)):
        for q in sorted(K, key=lambda x: x.get('no') or 0):
            s = bak(q)
            if s:
                satir.append([q['id'], q.get('tr', ''), q.get('la', ''), durum,
                              q.get('guv', ''), q.get('kanit', ''), s[0], s[1], s[2],
                              'e' if ILK_GUVENCE.match(_duz(q.get('guvNot'))) else ''])

    def dok(ad, K):
        say = {}
        for r in satir:
            if r[3] == ad:
                say[r[6]] = say.get(r[6], 0) + 1
        g = sum(1 for q in K if q.get('guv') in GUVENCE)
        print('%s: %d kayıt · güvence veren etiket: %d' % (ad, len(K), g))
        for k in ('BOŞ NOT', 'AĞIR', 'AÇIK', 'YUMUŞAK'):
            if say.get(k):
                print('  %-8s %3d' % (k, say[k]))
        print('  karar gerektiren (BOŞ NOT + AĞIR + AÇIK): %d'
              % sum(say.get(k, 0) for k in ('BOŞ NOT', 'AĞIR', 'AÇIK')))

    dok('yayında', yayinda)
    dok('kuyrukta', bekleyen)

    if ns.ozet:
        return 0

    os.makedirs(os.path.dirname(ns.cikti), exist_ok=True)
    with open(ns.cikti, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'bitki', 'bilimsel_ad', 'durum', 'etiket_anahtari',
                    'kanit', 'kademe', 'sebep', 'kanit_cumlesi',
                    'not_ilk_cumlesi_guvence'])
        w.writerows(satir)
    print('yazıldı: %s · %d satır' % (ns.cikti, len(satir)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
