# -*- coding: utf-8 -*-
"""Botanik duvar kâğıdı takımları — Pinterest için 1000x1500 pinler.

Neden bu iş: Türkiye'de en çok aranan şey duvar kâğıdı (yıllık hacimde 1-2.
sıra, ilk 50'de altı kez), kitlemizin bir numaralı ilgisi çizim
(Drawing %88,7, Wall yakınlığı %95,3). Depoda Köhler ve Thomé'nin kamu malı
levhaları duruyor. Ve asıl mesele: hesabın 30 günde sıfır kaydetmesi var;
duvar kâğıdı pini tanımı gereği kaydedilir, çünkü insan kullanmak için
kaydeder. Ayrıntılı ölçüm: claude/pinterest-tam-analiz-2026-12-04.md

Takım pini (on iki levha bir arada) seçildi; tek tek levha pini değil.
Kaydetmeyi toplayan, "hepsi bir arada" referansıdır.

Lisans: yalnız `license == 'Public domain'` olan levhalar kullanılıyor.
CC BY ve CC BY-SA olanlar atıf ve aynı-lisans yükümlülüğü getirdiği için
duvar kâğıdı olarak dağıtılmıyor.

    python3 tools/duvar_kagidi.py
"""
import os, sys, re, json, hashlib

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, 'tools'))
sys.path.insert(0, HERE)
import pin_uret as uret

SVG_DIZIN = os.path.join(HERE, 'tools', '.duvar-svg')
HEDEF = os.path.join(HERE, 'img', 'duvar-pin')
ONBELLEK = os.path.join(HERE, 'tools', '.levha-kagit')
uret.W, uret.H = 1000, 1500
uret.OUT = SVG_DIZIN
uret.YOL = False
from pin_uret import Card

W, H, M = 1000, 1500, 48
INK, ACC, SOLUK = '#1c2140', '#a3271b', '#5d5866'
KAGIT, TABAKA, CIZGI = '#f1eadd', '#fbf6ec', '#dccfba'
KOYU, KREM, SIS = '#1f2a24', '#efe6d4', '#a79d8a'
SRF, SNS, MONO = 'Alegreya', 'Alegreya Sans', 'Courier Prime'

# Eda'nın kalıcı kararı: mapacho hiçbir içerikte geçmez.
YASAK = {'mapacho'}

D = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))
P = {p['id']: p for p in D['P']}
META = json.load(open(os.path.join(HERE, 'img', 'tanima', 'meta.json'),
                     encoding='utf-8'))

def up(t):
    return t.replace('i', 'İ').replace('ı', 'I').upper()

def kamu(pid):
    v = META.get(pid + ':cizim')
    return (isinstance(v, dict) and v.get('license') == 'Public domain'
            and pid not in YASAK
            and os.path.exists(os.path.join(HERE, 'img', 'tanima',
                                            '%s-cizim.jpg' % pid)))

def levha(pid, zemin=KAGIT):
    """Levhanın beyaz zemini kâğıt rengine boyanıyor.

    Taramalar saf beyaz zeminli; krem bir kompozisyonda beyaz dikdörtgen gibi
    duruyor, dikiş yeri görünüyordu. Çarpma karışımı beyazı zemine indiriyor,
    çizginin koyusuna dokunmuyor."""
    from PIL import Image, ImageChops
    kay = os.path.join(HERE, 'img', 'tanima', '%s-cizim.jpg' % pid)
    os.makedirs(ONBELLEK, exist_ok=True)
    hed = os.path.join(ONBELLEK, '%s-%s.jpg' % (pid, zemin.lstrip('#')))
    if not os.path.exists(hed):
        im = Image.open(kay).convert('RGB')
        r, g, b = (int(zemin[i:i+2], 16) for i in (1, 3, 5))
        kat = Image.new('RGB', im.size, (r, g, b))
        ImageChops.multiply(im, kat).save(hed, quality=92)
    return hed

def sec(kosul, tohum, n=12):
    h = [i for i in P if kamu(i) and kosul(P[i])]
    h.sort(key=lambda i: hashlib.md5((tohum + i).encode()).hexdigest())
    return h[:n]

TAKIM = [
    ('anadolu', 'Anadolu bitkileri: 12 botanik duvar kâğıdı',
     lambda q: 'anadolu' in (q.get('bolge') or [])),
    ('mutfak', 'Mutfak bitkileri: 12 botanik duvar kâğıdı',
     lambda q: 'besin' in (q.get('kat') or [])),
    ('amerika', 'And ve Amazon bitkileri: 12 botanik duvar kâğıdı',
     lambda q: set(q.get('bolge') or []) & {'and', 'amazon', 'kamerika'}),
    ('tutsu', 'Tütsü ve ritüel bitkileri: 12 botanik duvar kâğıdı',
     lambda q: set(q.get('kat') or []) & {'tutsu', 'ritual'}),
]

def takim(slug, baslik, idler):
    """Koyu zemin: Eda'nın seçimi. Akışta krem pinlerin arasında ayrışıyor ve
    levhanın yeşili koyu zeminde daha doygun duruyor. Levha kutusu krem
    kalıyor — taramanın kendi zemini koyuya boyanınca çizgi kayboluyor."""
    c = Card(KOYU)
    c.text(M, 54, up('Bitki Tabanı'), MONO, 'Regular', 24, SIS, ls=2)
    y = c.text(M, 96, baslik, SRF, 'Bold', 66, KREM, maxw=W - 2 * M, lh=74)
    yi = c.text(M, y + 70, 'Köhler ve Thomé levhaları — kamu malı', SNS,
                'Regular', 27, SIS, maxw=W - 2 * M, lh=36)
    sut, AR = 3, 14
    sat = -(-len(idler) // sut)
    Y0, Y1 = yi + 46, H - 140
    gw = (W - 2 * M - (sut - 1) * AR) / float(sut)
    gh = (Y1 - Y0 - (sat - 1) * AR) / float(sat)
    for i, pid in enumerate(idler):
        cx = M + (i % sut) * (gw + AR); cy = Y0 + (i // sut) * (gh + AR)
        c.rect(cx, cy, gw, gh, fill=KREM, rx=10)
        c.image(cx + 8, cy + 8, gw - 16, gh - 48, levha(pid, KREM))
        c.text(cx + gw / 2, cy + gh - 32, P[pid]['tr'], SRF, 'Bold', 25, INK,
               anchor='middle', maxw=gw - 12)
    c.rect(M, H - 108, W - 2 * M, 2, fill='#3a463e')
    c.text(M, H - 84, 'Telefon ve masaüstü için, serbestçe kullanılır.', SNS,
           'Regular', 25, SIS, maxw=620)
    c.text(W - M, H - 80, 'bitkitabani.com', MONO, 'Regular', 25, '#c08478',
           anchor='end')
    return c.save(slug + '.svg')

def jpg_cevir(sluglar):
    from playwright.sync_api import sync_playwright
    os.makedirs(HEDEF, exist_ok=True)
    with sync_playwright() as pw:
        tar = pw.chromium.launch(args=['--no-sandbox'])
        sf = tar.new_page(viewport={'width': W, 'height': H},
                          device_scale_factor=1)
        for slug in sluglar:
            sf.goto('file://' + os.path.join(SVG_DIZIN, slug + '.svg'))
            sf.wait_for_timeout(400)
            sf.screenshot(path=os.path.join(HEDEF, slug + '.jpg'),
                          type='jpeg', quality=88)
        tar.close()

if __name__ == '__main__':
    os.makedirs(SVG_DIZIN, exist_ok=True)
    yazilan = []
    for slug, baslik, kosul in TAKIM:
        idler = sec(kosul, slug)
        if len(idler) < 6:
            print('ATLANDI %-10s yalnız %d levha' % (slug, len(idler)))
            continue
        takim(slug, baslik, idler)
        yazilan.append(slug)
        print('%-10s %2d levha' % (slug, len(idler)))
    jpg_cevir(yazilan)
    print('%d takım -> %s' % (len(yazilan), HEDEF))
