# -*- coding: utf-8 -*-
"""Türkçe–İngilizce ve Türkçe–İspanyolca güvenlik eşitliği kontrolü.

Neden var: Türkçe kayıtlara sonradan eklenen bir kısıtlama (yaş sınırı,
kontrendikasyon, günlük üst sınır) İngilizce kayda yansımazsa İngilizce
sayfa Türkçeden daha az güvenli hâle gelir ve bu hiçbir yerde hata
vermez. 24 Kasım 2026'da 45 kaydın 33'ünde bu olmuştu.

15 Aralık 2026: üç dile çıkarıldı (/es önkoşulu). İspanyolca katman
henüz yok; kurulduğunda aynı denetim kendiliğinden ona da uygulanır.
İspanyolca metnin beklenen yeri, İngilizcedekinin aynası:
  es/p*.py           her biri ES = {kayıt_id: {'safety':…, 'prep':…, 'part':…}}
  kuyruk kaydında    q['es'] = {...}   (q['en'] gibi)
  es/birebir.py      ES_FIX (isteğe bağlı, build'deki üzerine yazma katmanı)
  es/misc_es.py      YASAL_ES (extra.YASAL'ın İspanyolcası)
/es bütün kataloğu değil 15–20 kaydı kapsayacak; denetim yalnız İspanyolcası
olan kayıtlara bakar. es/ klasörü varsa ama okunamıyorsa bu bir bulgudur.

Kullanım:  python3 kontrol_tr_en.py
Çıkış kodu 1 ise Türkçede olup çeviride karşılığı olmayan kısıtlama var.
Bulgular uyarıdır, kesin hüküm değil: kalıp eşleşmesiyle çalışır, elle
okunması gerekir.
"""
import json, re, sys, os, glob, importlib, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'en'))

# Türkçede aranan kısıtlama kalıpları -> İngilizcede beklenen karşılık
KURAL = [
    (r'kontrendike',              r'contraindicat|must not|never',        'kontrendikasyon'),
    (r'(\d+)\s*aydan küçük',      r'\d+\s*months',                        'ay sınırı'),
    (r'(\d+)\s*yaşından küçük',   r'under[ -]\d+|aged \d+|children',      'yaş sınırı'),
    (r'erkeklerde',               r'\bmen\b|\bmale',                      'erkek kısıtlaması'),
    (r'gebeli|hamileli',          r'pregnan|miscarriage',                 'gebelik'),
    (r'emzir',                    r'breastfeed|nursing|lactat',           'emzirme'),
    (r'günlük (?:üst sınır|toplam)', r'\ba day\b|daily|per day',          'günlük sınır'),
]

# Aynı Türkçe kalıplar -> İspanyolcada beklenen karşılık (sıra ve etiketler KURAL ile aynı)
KURAL_ES = [
    (r'kontrendike',              r'contraindicad|no debe|no se debe|nunca|no usar',  'kontrendikasyon'),
    (r'(\d+)\s*aydan küçük',      r'\d+\s*meses',                                   'ay sınırı'),
    (r'(\d+)\s*yaşından küçük',   r'menores de \d+|\d+\s*años|niños|niñas',         'yaş sınırı'),
    (r'erkeklerde',               r'\bhombres\b|\bvarones\b|masculin',              'erkek kısıtlaması'),
    (r'gebeli|hamileli',          r'embaraz|gestaci|aborto',                        'gebelik'),
    (r'emzir',                    r'lactancia|amamant',                             'emzirme'),
    (r'günlük (?:üst sınır|toplam)', r'al día|diari[ao]|por día',                   'günlük sınır'),
]

# Çeviride sayının yazıyla geçmesi: "three times", "dos veces"
YAZI_EN = {'one': '1', 'once': '1', 'two': '2', 'twice': '2', 'three': '3', 'thrice': '3',
           'four': '4', 'five': '5', 'six': '6', 'seven': '7', 'eight': '8', 'nine': '9',
           'ten': '10', 'eleven': '11', 'twelve': '12'}
YAZI_ES = {'un': '1', 'una': '1', 'uno': '1', 'dos': '2', 'tres': '3', 'cuatro': '4',
           'cinco': '5', 'seis': '6', 'siete': '7', 'ocho': '8', 'nueve': '9', 'diez': '10',
           'once': '11', 'doce': '12'}


def kayitlar():
    """Yayında olan bütün kayıtları (çekirdek + tarihi gelmiş kuyruk) döndürür."""
    D = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))
    out = {p['id']: p for p in D['P']}
    bugun = datetime.date.today()
    # 27 Kasım 2026: kalıp 'k*.py' idi, yani toplu eklenen a001–a008 partileri
    # (64 kayıt) TR–EN güvenlik eşitliği denetiminden hiç geçmiyordu. Parti
    # 006'da iki eşitsizlik bu yüzden makineye görünmedi: yer fıstığında çalışma
    # dönemi TR'de yanlış EN'de doğru, chaliponga'da İngilizce sayfada yasal
    # bölüm hiç yok. Kuyruktaki bütün kayıt dosyaları taranıyor.
    for f in sorted(glob.glob(os.path.join(HERE, 'kuyruk', '[ak]*.py'))):
        mod = importlib.import_module('kuyruk.' + os.path.basename(f)[:-3])
        for q in getattr(mod, 'Q', []):
            if q['id'] in out:
                continue
            if datetime.date.fromisoformat(q['yayin']) <= bugun:
                out[q['id']] = q
    return out


def ingilizce():
    EN = {}
    for n in range(1, 9):
        EN.update(importlib.import_module(f'p{n}').EN)
    for p in kayitlar().values():          # kuyruk kayıtları İngilizcesini kendi taşıyor
        if 'en' in p:
            EN.setdefault(p['id'], p['en'])
    # build_en.py'deki birebir çeviri katmanı: asıl metnin üzerine yazar, burada da yazmalı
    from birebir import EN_FIX
    for i, f in EN_FIX.items():
        if i in EN:
            EN[i] = {**EN[i], **f}
    return EN


ES_DIR = os.path.join(HERE, 'es')


def _yukle(yol):
    """es/ dosyasını kendine özgü adla yükler. es/p1.py ile en/p1.py, es/birebir.py
    ile en/birebir.py aynı modül adını taşır; import_module önbellekteki İngilizce
    modülü döndürür ve İspanyolca hiç okunmamış olur."""
    import importlib.util
    ad = 'es_' + os.path.basename(yol)[:-3]
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ispanyolca(K):
    """İspanyolca metinleri döndürür. es/ yoksa None (katman henüz kurulmadı).
    es/ varsa ama okunamıyorsa hata yükseltir: sessiz atlama yok."""
    ES = {}
    var = os.path.isdir(ES_DIR)
    if var:
        for f in sorted(glob.glob(os.path.join(ES_DIR, 'p*.py'))):
            mod = _yukle(f)
            if not hasattr(mod, 'ES'):
                raise RuntimeError(f'es/{os.path.basename(f)} içinde ES sözlüğü yok')
            ES.update(mod.ES)
    for p in K.values():                    # kuyruk kayıtları İspanyolcasını kendi taşıyabilir
        if 'es' in p:
            ES.setdefault(p['id'], p['es'])
    if not var and not ES:
        return None
    if os.path.exists(os.path.join(ES_DIR, 'birebir.py')):
        ES_FIX = _yukle(os.path.join(ES_DIR, 'birebir.py')).ES_FIX
        for i, f in ES_FIX.items():
            if i in ES:
                ES[i] = {**ES[i], **f}
    return ES


def sayi(t, yazi=None):
    """Metindeki miktarlar. Ayraçlar yok sayılır: Türkçe 1,5 yazar, İngilizce 1.5 yazar."""
    t = t or ''
    out = {x.replace(',', '').replace('.', '') for x in re.findall(r'\d[\d.,]*\d|\d', t)}
    if yazi:   # çeviri sayıyı yazıyla da yazabilir
        out |= {yazi[w] for w in re.findall(r'[^\W\d_]+', t.lower()) if w in yazi}
    return out


def karsilastir(K, CEV, kural, yazi, dil):
    """Türkçe kayıtla çevirisini karşılaştırır; (id, bulgu, ayrıntı) listesi döndürür.
    dil bulunma hâliyle gelir: "İngilizcede", "İspanyolcada"."""
    bulgu = []
    for pid, p in sorted(K.items()):
        if pid not in CEV:
            continue
        c = CEV[pid]
        tr = ' '.join(str(p.get(k, '')) for k in ('haz', 'guvNot')).lower()
        cv = ' '.join(str(c.get(k, '')) for k in ('safety', 'prep', 'part')).lower()
        for tr_rx, cv_rx, ad in kural:
            m = re.search(tr_rx, tr)
            if m and not re.search(cv_rx, cv):
                detay = m.group(1) if m.groups() and m.group(1) else ''
                bulgu.append((pid, ad, detay))
        # Sayı eşitliği: Türkçe hazırlama/güvenlik metnindeki her miktar çeviride de geçmeli.
        for alan_tr, alan_cv in (('haz', 'prep'), ('guvNot', 'safety')):
            eksik = sayi(str(p.get(alan_tr, ''))) - sayi(str(c.get(alan_cv, '')), yazi)
            if eksik:
                bulgu.append((pid, f'{alan_tr}: {dil} geçmeyen miktar', ', '.join(sorted(eksik)[:6])))
        # Uyarı işareti: Türkçedeki ⚠️ sayısı çeviride de olmalı.
        for alan_tr, alan_cv in (('haz', 'prep'), ('guvNot', 'safety')):
            if str(p.get(alan_tr, '')).count('⚠️') > str(c.get(alan_cv, '')).count('⚠️'):
                bulgu.append((pid, f'{alan_tr}: {dil} eksik ⚠️ uyarısı', ''))
    return bulgu


def main():
    K = kayitlar()
    EN = ingilizce()
    bulgu = karsilastir(K, EN, KURAL, YAZI_EN, 'İngilizcede')
    # 27 Kasım 2026: yasal durum eşitliği. extra.YASAL'da olup en/misc_en.py
    # YASAL_EN'de olmayan kayıtta İngilizce sayfada "Legal status" bölümü hiç
    # basılmıyor, rozet görünmüyor ve İngilizce katalog kartı data-durum
    # taşıdığı hâlde tabloda "No specific restriction" yazıyor. Parti 006'da
    # DMT içeren chaliponga böyle geçti: Türkçe sayfada "kısıtlı", İngilizce
    # sayfada hiçbir yasal uyarı yok. Metni insan yazar; eksikliği makine söyler.
    try:
        from extra import YASAL as _Y_TR
        _p = os.path.join(HERE, 'en')
        if _p not in sys.path: sys.path.insert(0, _p)
        from misc_en import YASAL_EN as _Y_EN
        for _pid in sorted(set(_Y_TR) - set(_Y_EN)):
            bulgu.append((_pid, 'yasal durum: extra.YASAL\'da var, en/misc_en.py YASAL_EN\'de yok '
                                '— İngilizce sayfada yasal bölüm hiç basılmaz', ''))
    except Exception as _e:
        # 27 Kasım 2026 (akşam turu): burada yalnız print vardı ve bulgu
        # eklenmiyordu — extra.py ya da en/misc_en.py'de bir ad değişikliği,
        # sözdizimi hatası veya döngüsel import denetimi sessizce atlatıyor,
        # betik çıkış kodu 0 veriyor ve kapı yeşil geçiyordu. Denetimin
        # koşamaması da bir bulgudur: fail-loud.
        _Y_TR = None
        bulgu.append(('(denetim)', 'yasal durum eşitliği KOŞULAMADI — '
                                   f'extra.YASAL / YASAL_EN karşılaştırması yapılmadı: {_e}', ''))

    # 15 Aralık 2026: İspanyolca. Katman yoksa atlanır ve bu açıkça yazılır;
    # varsa İngilizceyle aynı denetimden geçer. Okunamaması bulgudur.
    bulgu_es, es_not = [], ''
    try:
        ES = ispanyolca(K)
    except Exception as _e:
        ES = None
        bulgu_es.append(('(denetim)', f'İspanyolca katman OKUNAMADI — es/ var ama yüklenemedi: {_e}', ''))
    if ES is None and not bulgu_es:
        es_not = 'İspanyolca katman henüz yok (es/ klasörü ve q["es"] alanı yok); denetlenmedi.'
    elif ES is not None:
        bulgu_es += karsilastir(K, ES, KURAL_ES, YAZI_ES, 'İspanyolcada')
        bilinmeyen = sorted(set(ES) - set(K))
        for _pid in bilinmeyen:
            bulgu_es.append((_pid, 'İspanyolca metin var ama yayında böyle bir Türkçe kayıt yok', ''))
        # Yasal durum: yalnız İspanyolcası olan kayıtlar için (/es bir alt küme)
        if _Y_TR is not None:
            gerek = sorted(set(_Y_TR) & set(ES))
            if gerek:
                try:
                    _Y_ES = _yukle(os.path.join(ES_DIR, 'misc_es.py')).YASAL_ES
                except Exception as _e:
                    _Y_ES = None
                    bulgu_es.append(('(denetim)', 'İspanyolca yasal durum eşitliği KOŞULAMADI — '
                                                  f'es/misc_es.py YASAL_ES okunamadı: {_e}', ''))
                if _Y_ES is not None:
                    for _pid in sorted(set(gerek) - set(_Y_ES)):
                        bulgu_es.append((_pid, 'yasal durum: extra.YASAL\'da var, es/misc_es.py YASAL_ES\'te yok '
                                               '— İspanyolca sayfada yasal bölüm basılmaz', ''))
        es_not = f'İspanyolca: {len(ES)} kayıt denetlendi.'

    if not bulgu and not bulgu_es:
        print('Türkçe–İngilizce güvenlik eşitliği: eksik kısıtlama yok.')
        print('Türkçe–İspanyolca güvenlik eşitliği: ' +
              (es_not if ES is None else f'eksik kısıtlama yok ({len(ES)} kayıt).'))
        return 0
    # İlk satır build.py'de tek başına basılır: iki dilin sayısını birlikte versin.
    print(f'Türkçede olup çeviride karşılığı bulunamayan kısıtlama: {len(bulgu) + len(bulgu_es)} '
          f'(İngilizce {len(bulgu)}, İspanyolca {len(bulgu_es)})\n')
    for baslik, liste in (('İngilizce', bulgu), ('İspanyolca', bulgu_es)):
        if not liste:
            continue
        print(f'{baslik}:')
        for pid, ad, detay in liste:
            print(f'  {pid:18s} {ad}{" " + detay if detay else ""}')
        print()
    if es_not:
        print(es_not)
    print('Her biri elle okunmalı; kalıp eşleşmesi yanlış pozitif verebilir.')
    return 1


if __name__ == '__main__':
    sys.exit(main())
