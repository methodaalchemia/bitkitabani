#!/usr/bin/env python3
"""site/ gönderilmeden önce temel sayfaların yerinde olduğunu doğrular.
Derleme yarıda kalırsa ana sayfa ve katalog eksik kalır; bu betik o hâlin gönderilmesini engeller.
Çalıştırma: python3 tools/site_saglik.py  (çıkış kodu 0 ise gönderilebilir)"""
import os, sys, glob
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(KOK, 'site')
ZORUNLU = ['index.html', 'katalog/index.html', 'en/index.html', 'en/catalog/index.html',
           'sitemap.xml', 'yeni/index.html', 'yeni/rss.xml', '_headers']
hata = []
for y in ZORUNLU:
    p = os.path.join(S, y)
    if not os.path.exists(p): hata.append(f'eksik: site/{y}')
    elif os.path.getsize(p) < (400 if y == '_headers' else 2000): hata.append(f'çok küçük ({os.path.getsize(p)}B): site/{y}')
n = len(glob.glob(os.path.join(S, '**', 'index.html'), recursive=True))
if n < 1200: hata.append(f'sayfa sayısı düşük: {n} (beklenen 1200+) — derleme yarıda kalmış olabilir')
# Görselli sayfa sayısı: images.json toptan kaybolduğunda derleme sorunsuz
# tamamlanıyor ama bütün bitki sayfaları fotoğrafsız çıkıyor (24 Kasım 2026).
gorselli = 0
for f in glob.glob(os.path.join(S, '*', 'index.html')):
    with open(f, encoding='utf-8', errors='ignore') as fh:
        if '-500.webp' in fh.read(): gorselli += 1
if gorselli < 200:
    hata.append(f'görselli bitki sayfası yalnız {gorselli} (200+ beklenir) — images.json kaybolmuş olabilir')

# Kırık iç bağlantı. 15 Aralık 2026: açık işler listemde "kaydı olmayan
# bitkilere atıf veren ~10 rehber" diye bir madde duruyordu; ölçünce sıfır
# çıktı — ya hiç doğru değildi ya da aradan kayıtlar eklendi. Asıl ders,
# kimsenin bunu ölçmüyor olmasıydı: 1679 sayfanın tamamı yarım saniyede
# taranıyor ve bu kapı her push'tan önce zaten koşuyor.
#
# Yalnız SİTE İÇİ bağlantılara bakar (dış adresler ağ ister, bu kapı ağa
# çıkmaz). Çapa (#) ve sorgu (?) kısmı atılır.
import re as _re
kirik = {}
for f in glob.glob(os.path.join(S, '**', '*.html'), recursive=True):
    with open(f, encoding='utf-8', errors='replace') as fh:
        govde = fh.read()
    for u in set(_re.findall(r'href="(/[^"#?]*)"', govde)):
        p = os.path.join(S, u.lstrip('/'))
        if not (os.path.exists(p) or os.path.exists(os.path.join(p, 'index.html'))):
            kirik.setdefault(u, f[len(S) + 1:])
if kirik:
    hata.append('kırık iç bağlantı: %d' % len(kirik))
    for u, nerede in list(kirik.items())[:10]:
        hata.append('  %s  (ör. %s)' % (u, nerede))

print('\n'.join(hata) if hata else
      f'tamam: {n} sayfa, {gorselli} görselli sayfa, kırık iç bağlantı yok, temel sayfalar yerinde')
sys.exit(1 if hata else 0)
