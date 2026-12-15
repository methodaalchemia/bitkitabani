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

def temiz(t):
    return re.sub(r'\s*\[\d+\]', '', str(t or '')).strip()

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

def duvar(pid):
    """Tek levha, tam kadraj. Duvar kâğıdı pininde değer görselin kendisinde:
    insan ekranına koymak için kaydeder. On iki levhayı bir ızgaraya koymak
    bunu öldürüyordu — her levha 300 piksele düşüyor, kimse kullanamıyor.

    Izgara şikâyet pinlerinde doğru, çünkü orada değer listenin kendisinde.
    """
    q = P[pid]
    c = Card(KOYU)
    c.text(W / 2, 86, up('Bitki Tabanı'), MONO, 'Regular', 22, SIS, ls=4,
           anchor='middle')
    PM = 54
    kh = H - 400
    c.rect(PM, 140, W - 2 * PM, kh, fill=KREM, rx=6)
    c.image(PM + 28, 168, W - 2 * PM - 56, kh - 56, levha(pid, KREM))
    c.text(W / 2, H - 232, q['tr'], SRF, 'Bold', 54, KREM, anchor='middle',
           maxw=W - 2 * PM)
    c.text(W / 2, H - 168, q['la'], SRF, 'Italic', 30, SIS, anchor='middle',
           maxw=W - 2 * PM)
    c.rect(W / 2 - 60, H - 120, 120, 1, fill='#55503f')
    c.text(W / 2, H - 92, temiz(q.get('fam')), SNS, 'Regular', 24, SIS,
           anchor='middle', maxw=W - 2 * PM)
    c.text(W / 2, H - 42, up('bitkitabani.com'), MONO, 'Regular', 19, '#c08478',
           ls=3, anchor='middle')
    return c.save(pid + '.svg')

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
    havuz = sorted(i for i in P if kamu(i))
    for pid in havuz:
        duvar(pid)
    jpg_cevir(havuz)
    print('%d duvar kâğıdı -> %s' % (len(havuz), HEDEF))
