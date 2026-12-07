# -*- coding: utf-8 -*-
"""Şikâyet ızgaraları: Pinterest için 1000x1500 dikey pinler.

Neden ızgara: Pinterest'te kazanan tür tek fotoğraflı teaser değil, bir pinde
on iki öğe gösteren ızgara ("12 Flowers That Bloom in Winter" kalıbı).
Görselin kendisi içeriktir; tıklamayı o verir.

Neden şikâyete göre: insanlar Pinterest'te "mide için bitki çayı" diye arıyor,
"Lamiaceae familyası" diye değil. Her ızgara sitedeki bir /rehber/<slug>/
sayfasına bağlanıyor ve o sayfanın kendi bitki listesinden kuruluyor; pin ile
açılan sayfa aynı şeyi söylesin diye. Liste temiz bir sayıya yetmiyorsa
katalogdan aynı şikâyete kayıtlı bitkilerle tamamlanıyor — hepsi aynı sitenin
kaynaklı kayıtları.

Güvenlik süzgeci: yüksek riskli (`guv == 'yuksek'`) kayıt şikâyet ızgarasına
girmiyor. Zakkum "yara" anahtarına, güz çiğdemi "eklem ağrısı"na takılıyordu;
"cilt için kullanılan bitkiler" başlıklı bir pinde bunların adı geçemez.
`ritual` etiketiyle eleme yapılmıyor: defne, ısırgan, zerdeçal gibi sıradan
şifa bitkilerinde de ikincil etiket olarak duruyor.

Çıktı deterministik. Yalnız rehber listesi ya da tasarım değişince çalıştır:

    python3 tools/sikayet_izgara.py

SVG'yi Chromium ile JPG'ye çeviriyor (motif_png.py ile aynı yordam) ve
`img/sikayet-pin/<slug>.jpg` altına yazıyor; build.py bunları
`pinterest-sikayet.xml` beslemesine koyuyor.
"""
import os, sys, re, json, hashlib

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, 'tools'))
sys.path.insert(0, HERE)
import pin_uret as uret
from rehber import KONULAR

SVG_DIZIN = os.path.join(HERE, 'tools', '.sikayet-svg')
HEDEF = os.path.join(HERE, 'img', 'sikayet-pin')
uret.W, uret.H = 1000, 1500
uret.OUT = SVG_DIZIN
uret.YOL = False                      # yazı <text> kalsın: Figma'da düzenlenebilir
from pin_uret import Card

W, H, M = 1000, 1500, 48
IBARE = 'Her bitki bilimsel kaynaklara dayanmaktadır'
INK, ACC, SOLUK = '#1c2140', '#a3271b', '#5d5866'
KAGIT, TABAKA, CIZGI = '#f1eadd', '#fbf6ec', '#dccfba'
SRF, SNS, MONO = 'Alegreya', 'Alegreya Sans', 'Courier Prime'
DANIS = 'Şikâyet sürüyorsa hekiminize ya da eczacınıza danışın.'

D = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))
P = {p['id']: p for p in D['P']}

# Görseli kaydıyla uyuşmayan kayıtlar — pine girmez, Veri hattına bildirildi.
GORSEL_HATALI = {'molle'}            # molle-960.jpg bir misyon kemeri fotoğrafı

# Rehber sayfasının listesi temiz bir sayıya yetmediğinde katalogdan
# tamamlamak için: slug -> kullanım metninde aranacak kelimeler.
EK_KELIME = {
    'mide-hazimsizlik': ('mide', 'hazımsızlık', 'sindirim', 'gaz', 'şişkinlik'),
    'oksuruk':          ('öksürük', 'balgam', 'bronş'),
    'bogaz-agrisi':     ('boğaz', 'ses kısıklığı'),
    'soguk-alginligi':  ('grip', 'soğuk algınlığı', 'nezle', 'bağışıklık'),
    'cilt-yara':        ('cilt', 'yara', 'egzama', 'deri'),
    'eklem-agrisi':     ('eklem', 'romatizma', 'kas ağrı', 'bel ağrı'),
    'uyku':             ('uyku', 'uykusuzluk', 'yatıştır', 'sakinleş'),
    'kaygi-stres':      ('stres', 'kaygı', 'endişe'),
    'kabizlik':         ('kabızlık', 'bağırsak'),
    'idrar-yolu':       ('idrar', 'böbrek', 'mesane'),
    'kolesterol-tansiyon': ('kolesterol', 'tansiyon', 'damar'),
    'adet':             ('adet', 'regl', 'menopoz'),
    'bulanti':          ('bulantı', 'kusma'),
    'hafiza':           ('hafıza', 'bellek', 'dikkat'),
}

def temiz(t):
    return re.sub(r'\s*\[\d+\]', '', str(t or '')).strip()

def up(t):
    return t.replace('i', 'İ').replace('ı', 'I').upper()

def gorselli(pid):
    return os.path.exists(os.path.join(HERE, 'img', '%s-960.jpg' % pid))

def uygun(q):
    return (q.get('guv') != 'yuksek' and 'sifa' in (q.get('kat') or [])
            and q['id'] not in GORSEL_HATALI and gorselli(q['id']))

def gecer(q, *kelime):
    m = ' '.join(t for _, t in (q.get('kul') or [])).lower()
    return any(k in m for k in kelime)

def kisim(q):
    """Kullanılan kısım — kısa, tam, kayıttan; cümle kesilmiyor."""
    return temiz(q.get('kisim')) or temiz(q.get('fam')).split(' ')[0]

def temiz_sayi(n):
    """Boş hücre bırakmayan ızgara sayıları. 7 kayıt 3 sütunda bir delik
    bırakıyor; Pinterest'te bozuk görünüyor, o yüzden 6'ya iniyor."""
    for k in (12, 9, 8, 6, 4):
        if n >= k:
            return k
    return 0

def secim(konu):
    """Önce rehberin kendi listesi (editoryal seçim), sonra katalogdan ek."""
    ids = [b[0] for b in konu['bitkiler'] if b[0] in P and uygun(P[b[0]])]
    kel = EK_KELIME.get(konu['slug'])
    if kel:
        ek = [q['id'] for q in P.values()
              if q['id'] not in ids and uygun(q) and gecer(q, *kel)]
        ek.sort(key=lambda i: hashlib.md5((konu['slug'] + i).encode()).hexdigest())
        ids += ek
    return ids[:temiz_sayi(len(ids))]

def izgara(konu, idler):
    c = Card(KAGIT)
    c.text(M, 54, up('Bitki Tabanı'), MONO, 'Regular', 24, ACC, ls=2)
    bas = '%s için kullanılan %d bitki' % (konu['kisa'], len(idler))
    y = c.text(M, 96, bas, SRF, 'Bold', 66, INK, maxw=W - 2 * M, lh=74)
    yi = c.text(M, y + 70, IBARE, SNS, 'Regular', 27, SOLUK, maxw=W - 2 * M, lh=36)
    # Sütun ve satır kayıt sayısına göre: ızgara bandı hep dolu kalır.
    sut = 3 if len(idler) > 6 else 2
    sat = -(-len(idler) // sut)
    Y0, Y1, AR = yi + 46, H - 140, 14
    gw = (W - 2 * M - (sut - 1) * AR) / float(sut)
    gh = (Y1 - Y0 - (sat - 1) * AR) / float(sat)
    gorh = gh - 112
    for i, pid in enumerate(idler):
        q = P[pid]
        cx = M + (i % sut) * (gw + AR); cy = Y0 + (i // sut) * (gh + AR)
        c.rect(cx, cy, gw, gh, fill=TABAKA, rx=10)
        c.image(cx + 10, cy + 10, gw - 20, gorh,
                os.path.join(HERE, 'img', '%s-960.jpg' % pid))
        c.text(cx + gw / 2, cy + gorh + 32, q['tr'], SRF, 'Bold', 31, INK,
               anchor='middle', maxw=gw - 16)
        c.text(cx + gw / 2, cy + gorh + 76, kisim(q), SNS, 'Regular', 21, SOLUK,
               maxw=gw - 24, lh=26, anchor='middle')
    c.rect(M, H - 108, W - 2 * M, 2, fill=CIZGI)
    c.text(M, H - 84, DANIS, SNS, 'Regular', 25, SOLUK, maxw=620)
    c.text(W - M, H - 80, 'bitkitabani.com', MONO, 'Regular', 25, ACC, anchor='end')
    return c.save(konu['slug'] + '.svg')

def jpg_cevir(sluglar):
    """SVG -> JPG. Fontlar SVG'nin içine gömülü, sistemde kurulu olmaları
    gerekmiyor; motif_png.py ile aynı Chromium yordamı."""
    from playwright.sync_api import sync_playwright
    os.makedirs(HEDEF, exist_ok=True)
    with sync_playwright() as pw:
        tar = pw.chromium.launch(args=['--no-sandbox'])
        sf = tar.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        for slug in sluglar:
            sf.goto('file://' + os.path.join(SVG_DIZIN, slug + '.svg'))
            sf.wait_for_timeout(350)
            sf.screenshot(path=os.path.join(HEDEF, slug + '.jpg'),
                          type='jpeg', quality=88)
        tar.close()

if __name__ == '__main__':
    os.makedirs(SVG_DIZIN, exist_ok=True)
    yazilan = []
    for konu in KONULAR:
        idler = secim(konu)
        if len(idler) < 4:
            print('ATLANDI %-22s yalnız %d bitki' % (konu['slug'], len(idler)))
            continue
        izgara(konu, idler)
        yazilan.append(konu['slug'])
        print('%-22s %2d bitki' % (konu['slug'], len(idler)))
    jpg_cevir(yazilan)
    print('%d ızgara -> %s' % (len(yazilan), HEDEF))
