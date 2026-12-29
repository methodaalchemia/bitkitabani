#!/usr/bin/env python3
"""`neden_burada` alanı için taslak üretir — YAZMAZ, taslak çıkarır.

Dahil etme kriteri: *en az bir gelenekte, atıf verilebilir bir kaynakla
belgelenmiş kullanım.* Bu alan o kriterin kayıt kayıt nasıl karşılandığını
yazar. Makalenin kendi yöntem bölümü bu alanı tarif ediyor ve alan boştu.

KURAL — cümlenin üç parçası da kaydın kendisinden doğrulanabilir olmalı:

  1. kullanım bölümleri → kaydın KENDİ `kul` başlıkları, olduğu gibi.
     Önce `bolge` alanından türetilmesi denendi (kontrollü dağarcık, 8 değer).
     Yanlış çıktı: `bolge` yayılış/bölge etiketi, belgelenmiş gelenek değil.
     `kahve` "Kuzey Amerika geleneğinde kayıtlı kullanım" cümlesini alıyordu —
     kayıtta öyle bir bölüm yok (Etiyopya-Yemen, Osmanlı, modern tıp).
     `hus` "Anadolu" alıyordu; kayıtta Sibirya ve Kuzey Avrupa var.
     Kaydın belgelemediği geleneği iddia etmek, kriterin kendisini çürütür.
  2. kaynak   → `build.ref_items` ile sayılan tekil künye sayısı; resmî
     monograf (EMA / TİTCK / NCCIH / DSÖ) varsa ayrıca anılır.
  3. kanıt    → kaydın `kanit` alanı, olduğu gibi.

Cümle etkinlik iddia etmez; "kayıtlı kullanım" der, "işe yarar" demez.

BELİRSİZ bırakma: atıf verilebilir kaynağı olmayan ya da geleneksel kullanım
bölümü boş olan kayda cümle yazılmaz; `veri/disa/neden-belirsiz.csv`ye düşer.
Kriteri karşılamayan kayda "kriteri karşılıyor" cümlesi yazmak, kriteri
anlamsızlaştırır.

Çıktı: veri/disa/neden-taslak.csv · veri/disa/neden-belirsiz.csv
"""
import csv, json, os, re, sys, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)

GELENEK = {'anadolu': ('Anadolu', 'Anatolian'), 'asya': ('Asya', 'Asian'),
           'avrupa': ('Avrupa', 'European'), 'kamerika': ('Kuzey Amerika', 'North American'),
           'and': ('And', 'Andean'), 'amazon': ('Amazon', 'Amazonian'),
           'afrika': ('Afrika', 'African'), 'okyanusya': ('Okyanusya', 'Oceanian')}

KANIT = {'geleneksel': ('geleneksel kayıt', 'traditional record'),
         'sinirli': ('sınırlı bilimsel kanıt', 'limited scientific evidence'),
         'klinik': ('klinik çalışma', 'clinical study')}


def _ve(parcalar, baglac='ve'):
    if len(parcalar) == 1:
        return parcalar[0]
    return ', '.join(parcalar[:-1]) + f' {baglac} ' + parcalar[-1]


def _en_yukle():
    """İngilizce kayıtların kendi başlıkları (en/pN.py `uses`).

    İngilizce cümlede Türkçe başlık taşımak makalede kabul edilemez; başlığı
    çevirmek ise kaydın söylemediğini söyletmek olur. Üçüncü yol: İngilizce
    kaydın kendi başlığını kullanmak — zaten var ve zaten yayında.
    """
    import importlib, sys
    sys.path.insert(0, os.path.join(KOK, 'en'))
    EN = {}
    for n in range(1, 9):
        try:
            EN.update(importlib.import_module(f'p{n}').EN)
        except Exception:
            pass
    # data.json çevirileri en/pN.py içinde (119 kayıt), kuyruk kayıtlarınınki
    # ise kaydın kendi `en` alanında (238 kayıt). Yalnız birine bakmak
    # İngilizce cümleyi kataloğun üçte ikisinde boş bırakıyordu.
    try:
        import kuyruk
        for q in kuyruk.Q:
            if isinstance(q.get('en'), dict) and q['id'] not in EN:
                EN[q['id']] = q['en']
    except Exception:
        pass
    return EN


def _gelenek():
    """id -> onaylanmış gelenek listesi. Yoksa boş sözlük: cümle eski
    biçimde kurulur, yani onay turu koşmamış depoda davranış değişmez."""
    import json
    try:
        with open(os.path.join(KOK, 'veri', 'gelenek.json'), encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


GELENEK = _gelenek()


def _basliklar(kul):
    out, gor = [], set()
    for h, _t in kul or []:
        b = re.split(r'\s+[—–-]\s+', str(h))[0].strip()
        if b and b.lower() not in gor:
            gor.add(b.lower()); out.append(b)
    return out


def cumle(p, kaynak_sayisi, monograf, en_kayit=None):
    """(tr, en) — ya da kriter gösterilemiyorsa ('', '')."""
    kul = p.get('kul') or []
    if not kul or not kaynak_sayisi:
        return '', ''
    # Başlıklar serbest metin ve çoğu "Bölge — endikasyon" biçiminde; tire
    # öncesi kısım alınıyor. Başlık olduğu gibi aktarılıyor, bir dağarcığa
    # çevrilmiyor: çeviri, kaydın söylemediğini söyletme yolu.
    #
    # 29 Aralık 2026 — kusur ve düzeltmesi. Bu liste "Amazon; Bugün; Mutfak"
    # gibi çıkıyordu ve alan dahil etme ölçütü (adı konmuş bir gelenek) diye
    # okunuyordu: "Bugün" ve "Mutfak" gelenek değil. Başlığı olduğu gibi
    # aktarmak doğruydu; yanlış olan onu gelenek listesi gibi sunmaktı.
    # Artık denetlenmiş gelenek listesi ayrı bir cümlede veriliyor
    # (veri/gelenek.json, `tools/gelenek_al.py` ile onay turundan gelir),
    # ham başlıklar ise olduğu gibi duruyor. Gelenek bulunmayan kayıtta
    # cümle bunu açıkça yazar — sessiz kalmak, ölçütün sağlandığı izlenimi
    # verir.
    basliklar = _basliklar(kul)
    if not basliklar:
        return '', ''
    liste = '; '.join(basliklar)
    en_bas = _basliklar((en_kayit or {}).get('uses'))
    liste_en = '; '.join(en_bas) if en_bas else ''
    kanit_tr, kanit_en = KANIT.get(p.get('kanit') or '', ('kanıt düzeyi yazılmamış',
                                                         'evidence level not stated'))
    mon_tr = f', {monograf} monografı dâhil' if monograf else ''
    mon_en = f', including the {monograf} monograph' if monograf else ''
    gel = GELENEK.get(p['id'])
    if gel is None:          # onay turundan geçmemiş kayıt
        gel_tr = gel_en = ''
    elif gel:
        gel_tr = f'Belgelenen gelenek: {"; ".join(gel)}. '
        gel_en = f'Documented tradition: {"; ".join(gel)}. '
    else:
        gel_tr = ('Adı konmuş bir gelenek kaydı yok; kayıt laboratuvar ve '
                  'klinik literatüre dayanıyor. ')
        gel_en = ('No named tradition is recorded; this record rests on '
                  'laboratory and clinical literature. ')
    tr = (f'{gel_tr}Kayıtlı kullanım bölümleri: {liste}. '
          f'{kaynak_sayisi} atıf verilebilir kaynak{mon_tr}. Kanıt: {kanit_tr}.')
    # İngilizce kayıt yoksa İngilizce cümle de yazılmaz — Türkçe başlıkla
    # İngilizce cümle kurmaktansa boş bırakmak doğru.
    en = (f'{gel_en}Documented use sections: {liste_en}. '
          f'{kaynak_sayisi} citable source{"s" if kaynak_sayisi > 1 else ""}{mon_en}. '
          f'Evidence: {kanit_en}.') if liste_en else ''
    return tr, en


def main():
    import build, kuyruk
    EN_KAYIT = _en_yukle()
    try:
        from titck import TITCK
    except Exception:
        TITCK = {}
    import refs

    D = json.load(open(os.path.join(KOK, 'data.json'), encoding='utf-8'))
    bugun = os.environ.get('BT_DAY') or datetime.date.today().isoformat()
    kayitlar = {p['id']: p for p in D['P']}
    for p in kuyruk.Q:
        if p['id'] not in kayitlar and (p.get('yayin') or '9999') <= bugun:
            kayitlar[p['id']] = p

    taslak, belirsiz = [], []
    for pid, p in sorted(kayitlar.items(), key=lambda kv: kv[1].get('no') or 0):
        try:
            ham = build.ref_items(p)
        except Exception:
            ham = []
        kaynaklar = {u for _t, _a, u in ham}
        monograf = ('EMA' if refs.EMA.get(pid) else 'TİTCK' if pid in TITCK
                    else 'NCCIH' if refs.NCCIH.get(pid) else '')
        tr, en = cumle(p, len(kaynaklar), monograf, EN_KAYIT.get(pid))
        satir = dict(id=pid, bolge=', '.join(p.get('bolge') or []),
                     kaynak_sayisi=len(kaynaklar), monograf=monograf,
                     kanit=p.get('kanit', ''),
                     kul_basliklari=' | '.join(str(h) for h, _t in (p.get('kul') or [])),
                     neden_tr=tr, neden_en=en)
        if tr:
            taslak.append(satir)
        else:
            sebep = ('atıf verilebilir kaynak yok' if not kaynaklar else
                     'geleneksel kullanım bölümü boş' if not (p.get('kul') or []) else
                     'başlıklar okunamadı')
            satir['sebep'] = sebep
            belirsiz.append(satir)

    d = os.path.join(KOK, 'veri', 'disa')
    with open(os.path.join(d, 'neden-taslak.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, ['id', 'bolge', 'kaynak_sayisi', 'monograf', 'kanit',
                               'kul_basliklari', 'neden_tr', 'neden_en'])
        w.writeheader(); w.writerows(taslak)
    with open(os.path.join(d, 'neden-belirsiz.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, ['id', 'bolge', 'kaynak_sayisi', 'monograf', 'kanit',
                               'kul_basliklari', 'neden_tr', 'neden_en', 'sebep'])
        w.writeheader(); w.writerows(belirsiz)

    print(f'{len(kayitlar)} yayın kaydı')
    print(f'  cümle üretildi : {len(taslak)}')
    print(f'  BELİRSİZ       : {len(belirsiz)}')
    from collections import Counter
    for s, n in Counter(x['sebep'] for x in belirsiz).most_common():
        print(f'    {s}: {n}')
    print('\nyazıldı: veri/disa/neden-taslak.csv · veri/disa/neden-belirsiz.csv')
    print('⚠ Bu araç kayda YAZMAZ. Onaydan sonra ayrı bir adımda yazılır.')


if __name__ == '__main__':
    main()
