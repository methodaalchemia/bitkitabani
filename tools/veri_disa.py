#!/usr/bin/env python3
"""Katalogun makine okunabilir dışa aktarımı (CSV, UTF-8).

Veri makalesi için: her kayıt bir satır, her alan bir kolon, BOŞ HÜCRELER
KORUNUR — eksiksizlik oranı ancak boşlar görünürse ölçülebilir.

    python3 tools/veri_disa.py                 # veri/disa/katalog.csv
    python3 tools/veri_disa.py --cikti /yol/x.csv

Kolon adları ne olduklarını söyler, istendiklerini değil. İki yerde ayrıldı:

- `yayin_tarihi` — "oluşturma tarihi" diye istendi; kayıtta oluşturma
  tarihi tutulmuyor. Yayın tarihi en yakın karşılığı ve 233 kayıtta var.
- `son_degisiklik_dosya` — kayıt düzeyinde değil DOSYA düzeyinde. Bir
  kuyruk dosyası birçok kayıt taşıyor; git o dosyanın son değişikliğini
  biliyor, tek tek kayıtlarınkini değil. Makalede böyle anılmalı.

14 Aralık 2026 — `guvenlik_notu` eklendi. Güvenlik ETİKETİ zaten `guvenlik`
kolonunda duruyordu (ham anahtar: dusuk/orta/yuksek); eksik olan notun kendisiydi.
İkisi bir arada olmadan "etiket metniyle çelişiyor mu" sorusu CSV'den
denetlenemiyordu; `tools/etiket_denetle.py` bu denetimi yapıyor.

`kayit_dili` kolonu istenmişti ama konmadı: kayıtlar dile göre ayrı
değil, her kaydın TR ve EN sürümü aynı kayıttan üretiliyor. Yerine
`en_var` konuldu.
"""
import argparse
import csv
import hashlib
import os
import re
import subprocess
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)

# ad_duzeyi kabul edilen addan türetilir, görünen addan değil (Kayıt, 20 Aralık
# 2026). Eski regex `la` metnine bakıyordu: " × " yüzünden melezleri (turunc,
# limon, portakal, greyfurt) çok taksonlu sayıyor, ";" ve "ve diğer türler"
# kalıplarını hiç tanımadığı için on çok taksonlu kaydı tür sayıyordu.
# Ölçüt artık tek ve kendi kendini kanıtlıyor: kabul edilen ad ancak tek
# taksonlu kayda verilebilir.
TUR_ALTI = re.compile(r'\s(var|subsp|ssp|f)\.\s')


def _ad_duzeyi(kabul_ad):
    kad = str(kabul_ad or '').strip()
    if not kad:
        return 'çoklu/cins'
    return 'tür altı' if TUR_ALTI.search(kad) else 'tür' 

BASLIK = ['kayit_no', 'id', 'bilimsel_ad', 'kabul_edilen_ad', 'yazar_kisaltmasi',
          'sinonim', 'otorite', 'otorite_kontrol_tarihi', 'ad_duzeyi', 'aile',
          'turkce_ad', 'diger_adlar', 'bolge', 'kullanilan_kisim', 'kullanim_metni',
          'gelenek_basliklari', 'neden_burada', 'kaynak_sayisi', 'kaynak_listesi',
          'kanit_etiketi', 'guvenlik', 'guvenlik_notu', 'yasal_kisit', 'yayin_tarihi',
          'son_degisiklik_dosya', 'kaynak_dosya', 'en_var', 'durum', 'url_tr', 'url_en']


def _imza():
    """Kaynakçayı üreten dosyaların içerik imzası.

    15 Aralık 2026: 14 Aralık'ta `ref_items`'a TİTCK monografı eklendi ama CSV
    yeniden üretilmeden commit'lendi. Sayfa doğruydu, veri eskiydi; makale hattı
    CSV'ye bakıp maca'nın kaynağının hâlâ eksik olduğunu bildirdi — haklıydı.
    İmza, dışa aktarımın hangi kaynak hesabıyla üretildiğini yazar;
    `tools/disa_taze.py` bunu bugünkü hesapla karşılaştırır.

    26 Aralık 2026: aynı gözcü üçüncü kez kendi gözetlediği şeyi kaçırdı ve
    bu sefer en pahalısıydı. `kuyruk/k46.py` elle yazılmış listede yoktu, yani
    oraya eklenen altı kayıt (angelika, hiltit, itir, kavak, sahilcami, susam)
    imzayı hiç değiştirmedi: 360 kayıtlık dışa aktarım, 366 kayıtlık siteyle
    **aynı imzayı** taşıdı ve `disa_taze.py` altı gün boyunca "taze" dedi.
    Kayıtlar canlıdaydı, CSV'de yoktu, gözcü sessizdi.

    Ders: elle tutulan dosya listesi her yeni kaynakta yeniden unutulur.
    İmza artık `_kaynaklar()`dan geliyor — kayıtların gerçekten tanımlı
    olduğu dosyaların kendisinden — yani yeni bir `kuyruk/*.py` eklenince
    liste güncellenmese de imza değişir. Dosya adları da imzaya giriyor ki
    bir kaynak dosyasının SİLİNMESİ de yakalansın.

    26 Aralık, aynı gün, DÖRDÜNCÜ kez: yukarıdaki düzeltme de elle tutulan bir
    kuyruk bırakmıştı (`build.py, refs.py, titck.py`). PR #112 `ad_veri.py`'yi
    değiştirdi — altı kaydın `kabul_edilen_ad` alanı oradan geliyor — ve imza
    yine değişmedi: CSV'de alanlar boş kaldı, gözcü "taze" dedi.

    Artık liste yok. İmza = `data.json` + `kuyruk/*.py` + **kök dizindeki
    bütün `*.py`**. Kökteki modüller (ad_veri, refs, titck, build, yore…)
    dışa aktarımı besleyen modüllerin kendisi; `tools/` betikleri içe
    aktarılmadığı için dışarıda. Gereksiz BAYAT ucuz (dışa aktarımı yeniden
    koşarsın); kaçırılan bayatlık pahalı — gözcü yüksek sesle yanılsın.

    29 Aralık 2026, BEŞİNCİ kez — ve ilk kez sebep dosya değil. `karadut`
    (yayın 28 Aralık) ile `mazi` (29 Aralık) canlıya çıktı, katalog 367'de
    kaldı, imza değişmedi, `disa_taze` "taze" dedi. Hiçbir dosya değişmemişti:
    kuyruk TARİH KAPILI, `build` yalnız `yayin <= bugün` olanları yayımlıyor.
    Yani yayımlanan kayıt kümesi takvimle büyüyor ve bir içerik özeti
    takvimi göremez.

    Ders: girdinin baytlarını özetlemek yetmiyor, ÇIKTININ kendisi de imzaya
    girmeli. İmzaya artık `build.P`'nin kayıt kümesi de katılıyor — sayı ve
    kimliklerin özeti. Kapı tarihle açıldığında imza kendiliğinden değişir.
    Tarih kapısı burada yeniden yazılmıyor; `build`in kendisine soruluyor —
    koşulu ikinci bir yerde taklit etmek bu hata sınıfının kaynağı.
    """
    h = hashlib.sha256()
    yollar = set(_kaynaklar())
    yollar |= {f for f in os.listdir(KOK) if f.endswith('.py')}
    for ad in sorted(yollar):
        yol = os.path.join(KOK, ad)
        if os.path.exists(yol):
            h.update(ad.encode('utf-8'))
            h.update(open(yol, 'rb').read())
    # Yayımlanan kayıt kümesi: tarih kapısı açıldığında dosyalar değişmeden
    # de imza değişsin diye.
    try:
        import build
        kimlikler = sorted(q['id'] for q in build.P)
        h.update(b'\x00kayit-kumesi\x00')
        h.update(str(len(kimlikler)).encode('utf-8'))
        h.update('\n'.join(kimlikler).encode('utf-8'))
    except Exception as e:
        # Küme alınamazsa imza eksik kalmasın: hata da imzaya girer, böylece
        # sessizce eski hesaba düşmek yerine BAYAT görünür.
        h.update(b'\x00kayit-kumesi-alinamadi\x00')
        h.update(repr(e).encode('utf-8'))
    return h.hexdigest()[:16]


def _duz(s):
    """Vurgu yıldızlarını ve satır sonlarını temizler; CSV tek satır tutar."""
    return re.sub(r'\s+', ' ', re.sub(r'\*\*|—', ' ', str(s or ''))).strip()


def _sig_klon_mu():
    """Sığ klonda `git log -1 -- <dosya>` eski commit'leri göremez."""
    try:
        c = subprocess.run(['git', 'rev-parse', '--is-shallow-repository'],
                           cwd=KOK, capture_output=True, text=True, timeout=30)
        return c.stdout.strip() == 'true'
    except Exception:
        return False


def _dosya_tarihleri(yollar):
    """Her kaynak dosyanın son commit tarihi (ISO).

    ⚠️ 27 Aralık 2026 — sığ klon koruması. Bu alan `git log -1 -- <dosya>` ile
    üretiliyor ve **sığ klonda eski commit'ler görünmüyor**: her dosya klonun
    taban tarihine çöküyor. 26 Aralık'ta tam bu oldu, 137 kayıt tek bir tarihe
    (2026-12-08) düştü; gerçek değerler 16 Kasım – 4 Aralık arasına yayılıyordu.
    Kusuru kimse fark etmedi çünkü çıktı geçerli bir tarih taşıyordu — yalnızca
    yanlıştı. Bozuk tarih, boş tarihten kötüdür: doğru görünür.

    Araç artık sessizce yanlış üretmek yerine duruyor. `--sig-klon-tamam` ile
    bilerek geçilebilir (tarihler yanlış olacak, ama CSV'nin öteki alanları
    doğru üretilir).
    """
    if _sig_klon_mu() and '--sig-klon-tamam' not in sys.argv:
        sys.exit(
            'DUR: bu bir sığ klon (shallow). `son_degisiklik_dosya` alanı sığ\n'
            'klonda sessizce bozulur — her dosya klonun taban tarihine çöker ve\n'
            'çıktı geçerli ama yanlış tarihler taşır (26 Aralık 2026: 137 kayıt).\n'
            '  çözüm : git fetch --depth=3000 origin main\n'
            '  ya da : python3 tools/veri_disa.py --sig-klon-tamam  (tarihler yanlış kalır)')
    d = {}
    for yol in yollar:
        try:
            t = subprocess.run(['git', 'log', '-1', '--format=%ad', '--date=short', '--', yol],
                               cwd=KOK, capture_output=True, text=True, timeout=30).stdout.strip()
        except Exception:
            t = ''
        d[yol] = t
    return d


def _kaynaklar():
    """Kayıtların tanımlı olduğu dosyalar: data.json ve kuyruk/*.py."""
    y = ['data.json']
    kd = os.path.join(KOK, 'kuyruk')
    if os.path.isdir(kd):
        y += [os.path.join('kuyruk', f) for f in sorted(os.listdir(kd)) if f.endswith('.py')]
    return [p for p in y if os.path.exists(os.path.join(KOK, p))]


def _kayit_dosyasi():
    """id -> kaydın tanımlı olduğu dosya.

    Kayıtlar iki yerden geliyor: data.json'un P listesi (ana gövde) ve
    kuyruk/*.py (günlük yayın kuyruğu). Metin araması yerine iki kaynağın
    kendisi okunuyor — regex kayıt biçimi değişince sessizce boş dönüyordu.
    """
    import json
    d = {}
    try:
        for p in json.load(open(os.path.join(KOK, 'data.json'), encoding='utf-8'))['P']:
            d[p['id']] = 'data.json'
    except Exception:
        pass
    kd = os.path.join(KOK, 'kuyruk')
    if os.path.isdir(kd):
        for f in sorted(os.listdir(kd)):
            if not f.endswith('.py') or f == '__init__.py':
                continue
            try:
                mod = __import__('kuyruk.%s' % f[:-3], fromlist=['Q'])
            except Exception:
                continue
            for q in getattr(mod, 'Q', []) or []:
                d.setdefault(q['id'], os.path.join('kuyruk', f))
    return d


def _en_kayitlari():
    """İngilizce karşılığı olan id'ler.

    İki yerden geliyor: data.json kayıtlarının çevirileri en/p1..p8.py
    içinde ayrı sözlüklerde, kuyruk kayıtlarınınki ise kaydın kendi `en`
    alanında. Yalnız birine bakmak kataloğun üçte birini "İngilizcesi yok"
    gösteriyordu.
    """
    s = set()
    sys.path.insert(0, os.path.join(KOK, 'en'))
    for n in range(1, 9):
        try:
            s |= set(__import__('p%d' % n).EN)
        except Exception:
            pass
    try:
        import kuyruk
        s |= {q['id'] for q in kuyruk.Q if q.get('en')}
    except Exception:
        pass
    return s


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--cikti', default=os.path.join(KOK, 'veri', 'disa', 'katalog.csv'))
    a.add_argument('--sig-klon-tamam', action='store_true',
                   help='Sığ klonda yine de koş. son_degisiklik_dosya alanı '
                        'yanlış olacak; öteki alanlar doğru üretilir.')
    ns = a.parse_args()

    import build
    import kuyruk
    P = build.P
    kq = {q['id']: q for q in kuyruk.Q}
    yollar = _kaynaklar()
    tarih = _dosya_tarihleri(yollar)
    dosya = _kayit_dosyasi()
    eni = _en_kayitlari()

    os.makedirs(os.path.dirname(ns.cikti), exist_ok=True)
    with open(ns.cikti, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(BASLIK)
        for q in sorted(P, key=lambda x: x.get('no') or 0):
            en = q['id'] in eni
            kul = q.get('kul') or []
            # Künyeler: ref_items aynı adresi iki kez verebiliyor, teklenir.
            try:
                ham = build.ref_items(q)
            except Exception:
                ham = []
            gor, kaynak = set(), []
            for _t, _a, u in ham:
                if u not in gor:
                    gor.add(u)
                    kaynak.append(u)
            src = dosya.get(q['id'], '')
            w.writerow([
                q.get('no', ''), q['id'], q.get('la', ''),
                q.get('kabul_ad', ''), q.get('yazar', ''), q.get('sinonim', ''),
                q.get('otorite', ''), q.get('otorite_tarih', ''),
                _ad_duzeyi(q.get('kabul_ad', '')),
                q.get('fam', ''), q.get('tr', ''), q.get('diger', ''),
                ', '.join(q.get('bolge') or []), q.get('kisim', ''),
                ' | '.join(str(u[1]) for u in kul),
                ' | '.join(str(u[0]) for u in kul),
                q.get('neden', ''),
                len(kaynak), ' '.join(kaynak),
                q.get('kanit', ''), q.get('guv', ''),
                _duz(q.get('guvNot')),
                'evet' if q.get('yasal') else '',
                (kq.get(q['id']) or {}).get('yayin', ''),
                tarih.get(src, ''), src,
                'evet' if en else 'hayır',
                'yayında',
                'https://bitkitabani.com/%s/' % q['id'],
                'https://bitkitabani.com/en/%s/' % q['id'] if en else '',
            ])
    # Satır sayısı ayrıca yazılır: dosyanın satırıyla kataloğun kaydı
    # bağımsız olarak karşılaştırılabilsin diye (talep 4.1).
    import datetime
    ozet = os.path.join(os.path.dirname(ns.cikti), 'katalog-ozet.txt')
    dolu = {}
    with open(ns.cikti, encoding='utf-8') as f:
        r = list(csv.DictReader(f))
    for k in BASLIK:
        dolu[k] = sum(1 for x in r if (x.get(k) or '').strip())
    with open(ozet, 'w', encoding='utf-8') as f:
        f.write('Bitki Tabanı — katalog dışa aktarımı\n')
        f.write('üretim tarihi: %s\n' % datetime.date.today().isoformat())
        f.write('toplam kayıt (katalog): %d\n' % len(P))
        f.write('toplam satır (dosya)  : %d\n' % len(r))
        f.write('kolon                 : %d\n\n' % len(BASLIK))
        f.write('kaynak hesabı imzası  : %s\n\n' % _imza())
        f.write('alan doluluk:\n')
        for k in BASLIK:
            f.write('  %-26s %4d/%d  %%%.1f\n' % (k, dolu[k], len(r), 100.0 * dolu[k] / len(r)))
    print('yazıldı: %s · %d satır · %d kolon' % (ns.cikti, len(r), len(BASLIK)))
    print('özet   : %s' % ozet)


if __name__ == '__main__':
    main()
