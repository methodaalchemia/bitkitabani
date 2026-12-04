# -*- coding: utf-8 -*-
import os, html
from PIL import ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
OUT = '/home/claude/svg/out'
W, H = 1080, 1350

_cache = {}
def f(fam, style, size):
    key = (fam, style, size)
    if key in _cache: return _cache[key]
    if fam == 'Alegreya':
        p, ax = ('Alegreya-Italic[wght].ttf' if style == 'Italic' else 'Alegreya[wght].ttf'), None
        wght = {'Bold': 700, 'ExtraBold': 800, 'Italic': 400, 'Regular': 400}[style]
        ft = ImageFont.truetype(os.path.join(FD, p), size)
        try: ft.set_variation_by_axes([wght])
        except Exception: pass
    elif fam == 'Alegreya Sans':
        ft = ImageFont.truetype(os.path.join(FD, 'AlegreyaSans-%s.ttf' % ('Bold' if style == 'Bold' else 'Regular')), size)
    else:
        ft = ImageFont.truetype(os.path.join(FD, 'CourierPrime-Regular.ttf'), size)
    _cache[key] = ft
    return ft

# ---- Fontu dosyaya gömme ---------------------------------------------------
# YOL=False iken SVG fontu yalnız ADIYLA çağırıyor; o font kurulu değilse
# başka fonta düşüyor. Path'e çevirmek bunu çözüyor ama Figma'da yazı
# düzenlenemez hâle geliyor. İkisini birden veren yol: kullanılan harflere
# indirgenmiş fontu @font-face ile dosyaya gömmek.
import base64, io as _io
from fontTools import subset as _subset
from fontTools.varLib import instancer as _instancer

_YUZ = {
    ('Alegreya', 'Regular'):      ('Alegreya[wght].ttf', 400, 'normal', 400),
    ('Alegreya', 'Bold'):         ('Alegreya[wght].ttf', 700, 'normal', 700),
    ('Alegreya', 'ExtraBold'):    ('Alegreya[wght].ttf', 800, 'normal', 800),
    ('Alegreya', 'Italic'):       ('Alegreya-Italic[wght].ttf', 400, 'italic', 400),
    ('Alegreya Sans', 'Regular'): ('AlegreyaSans-Regular.ttf', None, 'normal', 400),
    ('Alegreya Sans', 'Bold'):    ('AlegreyaSans-Bold.ttf', None, 'normal', 700),
    ('Courier Prime', 'Regular'): ('CourierPrime-Regular.ttf', None, 'normal', 400),
}

def _yuz_b64(dosya, wght, harf):
    tt = TTFont(os.path.join(FD, dosya), fontNumber=0)
    if wght is not None and 'fvar' in tt:
        tt = _instancer.instantiateVariableFont(tt, {'wght': wght}, inplace=False)
    o = _subset.Options(layout_features=['*'], notdef_outline=True, drop_tables=[])
    sb = _subset.Subsetter(options=o)
    sb.populate(text=''.join(sorted(harf)))
    sb.subset(tt)
    b = _io.BytesIO(); tt.save(b); tt.close()
    return base64.b64encode(b.getvalue()).decode('ascii')

def font_blogu(kullanim):
    """kullanim: {(aile, stil): kullanılan harfler} -> <style> bloğu."""
    satir = []
    for (fam, st), harf in sorted(kullanim.items()):
        if (fam, st) not in _YUZ or not harf: continue
        dosya, wght, stil, agirlik = _YUZ[(fam, st)]
        try: b64 = _yuz_b64(dosya, wght, harf | set(' .,;:!?-–—0123456789'))
        except Exception: continue
        satir.append("@font-face{font-family:'%s';font-style:%s;font-weight:%d;"
                     "src:url(data:font/ttf;base64,%s) format('truetype');}"
                     % (fam, stil, agirlik, b64))
    return '<style>\n' + '\n'.join(satir) + '\n</style>' if satir else ''

# ---- Yazıyı path'e çevirme -------------------------------------------------
# Fontu adıyla çağıran SVG, o font kurulu değilse başka fonta düşüyor ve
# satırlar kayıyor. Figma'nın export'u da yazıyı path'e çeviriyor; aynısı.
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

YOL = True          # False -> düzenlenebilir <text>, True -> path
_tt = {}

def _glifler(fam, style):
    """(glyphSet, cmap, upem) — değişken eksen doğru ağırlıkta örneklenir."""
    key = (fam, style)
    if key in _tt: return _tt[key]
    if fam == 'Alegreya':
        dosya = 'Alegreya-Italic[wght].ttf' if style == 'Italic' else 'Alegreya[wght].ttf'
        yer = {'wght': {'Bold': 700, 'ExtraBold': 800}.get(style, 400)}
    elif fam == 'Alegreya Sans':
        dosya, yer = 'AlegreyaSans-%s.ttf' % ('Bold' if style == 'Bold' else
                     'Italic' if style == 'Italic' else 'Regular'), None
    else:
        dosya, yer = 'CourierPrime-Regular.ttf', None
    tt = TTFont(os.path.join(FD, dosya), fontNumber=0, lazy=True)
    gs = tt.getGlyphSet(location=yer) if yer else tt.getGlyphSet()
    _tt[key] = (gs, tt.getBestCmap(), tt['head'].unitsPerEm)
    return _tt[key]

def satir_yolu(ln, x, taban, fam, style, size, ls):
    """Bir satırı tek <path d> olarak döndürür. Harf yerleri PIL'den — kerning dahil."""
    gs, cmap, upem = _glifler(fam, style)
    ft = f(fam, style, size)
    kalem = SVGPathPen(gs)
    o = size / float(upem)
    for i, ch in enumerate(ln):
        ad = cmap.get(ord(ch))
        if ad and ad in gs and ch != ' ':
            gx = x + ft.getlength(ln[:i]) + i * (ls or 0)
            gs[ad].draw(TransformPen(kalem, (o, 0, 0, -o, gx, taban)))
    return kalem.getCommands()

def wrap(txt, fam, style, size, maxw):
    ft = f(fam, style, size); out = []
    for para in txt.split('\n'):
        cur = ''
        for word in para.split(' '):
            t = (cur + ' ' + word).strip()
            if cur and ft.getlength(t) > maxw: out.append(cur); cur = word
            else: cur = t
        out.append(cur)
    return out

def sv_wght(style): return {'Bold': 700, 'ExtraBold': 800, 'Italic': 400, 'Regular': 400}[style]

class Card:
    def __init__(self, bg):
        self.p = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H),
                  '<rect width="%d" height="%d" fill="%s"/>' % (W, H, bg)]
    def rect(self, x, y, w, h, fill=None, stroke=None, sw=2, rx=0):
        a = 'x="%g" y="%g" width="%g" height="%g"' % (x, y, w, h)
        if rx: a += ' rx="%g"' % rx
        a += ' fill="%s"' % (fill or 'none')
        if stroke: a += ' stroke="%s" stroke-width="%g"' % (stroke, sw)
        self.p.append('<rect %s/>' % a)
    def diamond(self, cx, cy, s, fill=None, stroke=None, sw=2):
        a = 'x="%g" y="%g" width="%g" height="%g" transform="rotate(45 %g %g)"' % (cx-s/2, cy-s/2, s, s, cx, cy)
        a += ' fill="%s"' % (fill or 'none')
        if stroke: a += ' stroke="%s" stroke-width="%g"' % (stroke, sw)
        self.p.append('<rect %s/>' % a)
    def text(self, x, y, txt, fam, style, size, fill, maxw=None, lh=None, ls=None, anchor='start'):
        """y = ilk satirin tepesi; SVG tabani icin yukseklik eklenir"""
        lines = wrap(txt, fam, style, size, maxw) if maxw else txt.split('\n')
        if not hasattr(self, 'kullanim'): self.kullanim = {}
        self.kullanim.setdefault((fam, style), set()).update(txt)
        lh = lh or round(size * 1.25)
        ft = f(fam, style, size)
        asc = ft.getmetrics()[0]
        a = 'font-family="%s" font-size="%g" fill="%s" font-weight="%d"' % (fam, size, fill, sv_wght(style))
        if style == 'Italic': a += ' font-style="italic"'
        if ls: a += ' letter-spacing="%g"' % ls
        if anchor != 'start': a += ' text-anchor="%s"' % anchor
        for i, ln in enumerate(lines):
            taban = y + asc + i * lh
            if YOL:
                gx = x
                if anchor != 'start':
                    gen = ft.getlength(ln) + (ls or 0) * max(0, len(ln) - 1)
                    gx = x - gen / (2.0 if anchor == 'middle' else 1.0)
                d = satir_yolu(ln, gx, taban, fam, style, size, ls)
                if d: self.p.append('<path d="%s" fill="%s"/>' % (d, fill))
            else:
                self.p.append('<text x="%g" y="%g" %s>%s</text>' % (x, taban, a, html.escape(ln)))
        return y + asc + (len(lines) - 1) * lh

    def image(self, x, y, w, h, path, q=82):
        """Fotoğrafı base64 gömer; 'slice' = CSS cover gibi kırpar."""
        import base64, io as _io
        from PIL import Image
        im = Image.open(path).convert('RGB')
        hedef = (int(w), int(h))
        oran = max(hedef[0] / im.width, hedef[1] / im.height)
        im = im.resize((max(1, int(im.width * oran)), max(1, int(im.height * oran))), Image.LANCZOS)
        sol, ust = (im.width - hedef[0]) // 2, (im.height - hedef[1]) // 2
        im = im.crop((sol, ust, sol + hedef[0], ust + hedef[1]))
        b = _io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True)
        d = base64.b64encode(b.getvalue()).decode('ascii')
        self.p.append('<image x="%g" y="%g" width="%g" height="%g" preserveAspectRatio="xMidYMid slice" '
                      'xlink:href="data:image/jpeg;base64,%s" xmlns:xlink="http://www.w3.org/1999/xlink"/>'
                      % (x, y, w, h, d))

    def perde(self, x, y, w, h, a0, a1, renk='#0b100d', kimlik=None):
        """Dikey degrade perde: yazının okunduğu yer burası."""
        kid = kimlik or ('p%d' % len(self.p))
        self.p.append('<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1">'
                      '<stop offset="0" stop-color="%s" stop-opacity="%g"/>'
                      '<stop offset="1" stop-color="%s" stop-opacity="%g"/></linearGradient></defs>'
                      % (kid, renk, a0, renk, a1))
        self.p.append('<rect x="%g" y="%g" width="%g" height="%g" fill="url(#%s)"/>' % (x, y, w, h, kid))

    def save(self, name):
        if not YOL and getattr(self, 'kullanim', None):
            blok = font_blogu(self.kullanim)
            if blok:
                for i, satir in enumerate(self.p):
                    if satir.startswith('<svg'):
                        self.p.insert(i + 1, blok); break
        self.p.append('</svg>')
        open(os.path.join(OUT, name), 'w', encoding='utf-8').write('\n'.join(self.p))
        return name

def taban(bg, ink, muted, rule, acc, kun, sol, sag, note):
    c = Card(bg)
    for i in range(27): c.diamond(24 + i*40 + 5.5, 41.5, 11, fill=acc)
    c.text(80, 96, kun, 'Courier Prime', 'Regular', 28, muted, ls=1.7)
    c.rect(80, H-120, W-160, 2, fill=rule)
    c.text(80, H-96, sol, 'Alegreya', 'Bold', 34, ink)
    c.text(W-80, H-90, sag, 'Courier Prime', 'Regular', 28, acc, anchor='end')
    c.text(80, H-200, note, 'Alegreya', 'Italic', 30, muted, maxw=W-160, lh=40)
    return c
