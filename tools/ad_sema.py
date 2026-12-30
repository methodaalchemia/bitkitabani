"""Yoresel ad serisi — cizim dili.

Seri tek bir seyi anlatir: bir bitkinin kac adi var. Gorsel dil bu yuzden
tipografik; sahne sayisi kadar yeni cizim gerektirmiyor, ayni sema butun
bitkilerde calisiyor. Etiketler degisir, cizim degismez.

Kadraj 1080x1920; butun icerik ortadaki 1080x1350'lik guvenli alanda (Instagram
izgarasinda gorunen 4:5). Renkler ve yazi tipleri marka kimligi.
"""
import os, math, random, subprocess, shutil
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
GUVENLI = 1350
UST = (H - GUVENLI) // 2
LACI = (0x1c / 255, 0x21 / 255, 0x40 / 255)
KREM = (0xf0 / 255, 0xe2 / 255, 0xc4 / 255)
KIREMIT = (0xa3 / 255, 0x27 / 255, 0x1b / 255)
ZEYTIN = (0x6b / 255, 0x74 / 255, 0x3c / 255)
BAL = (0xd9 / 255, 0xa1 / 255, 0x4e / 255)
SERIT = 25


def yazi_tiplerini_kur():
    """cairo yazi tiplerini fontconfig'ten bulur; CI'da kurulu olmazlar.
    tools/fonts altindaki dosyalari kullanici font dizinine kopyalar."""
    try:
        r = subprocess.run(['fc-list'], capture_output=True, text=True, timeout=30)
        if 'Alegreya' in r.stdout: return True
    except Exception: pass
    print('ad sema: yazi tipleri kuruluyor', flush=True)
    hedef = os.path.expanduser('~/.local/share/fonts')
    os.makedirs(hedef, exist_ok=True)
    kaynak = os.path.join(HERE, 'fonts')
    n = 0
    for f in os.listdir(kaynak):
        if f.lower().endswith(('.ttf', '.otf')):
            shutil.copy(os.path.join(kaynak, f), hedef); n += 1
    try: subprocess.run(['fc-cache', '-f'], capture_output=True, timeout=120)
    except Exception: pass
    try:
        r = subprocess.run(['fc-list'], capture_output=True, text=True, timeout=30)
        print('ad sema: %d yazi tipi gorundu, Alegreya %s' %
              (len(r.stdout.splitlines()), 'var' if 'Alegreya' in r.stdout else 'YOK'), flush=True)
        return 'Alegreya' in r.stdout
    except Exception as ex:
        print('ad sema: fc-list calismadi:', ex, flush=True); return False


def yum(x): return 0.0 if x <= 0 else (1.0 if x >= 1 else x * x * (3 - 2 * x))
def rnd(i): return random.Random(i)
def tr_buyuk(t): return (t or '').replace('i', 'İ').replace('ı', 'I').upper()
def tr_kucuk(t): return (t or '').replace('I', 'ı').replace('İ', 'i').lower()


def serif(c, boy, italik=False, kalin=False):
    c.select_font_face('Alegreya',
                       cairo.FONT_SLANT_ITALIC if italik else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if kalin else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(boy)


def sans(c, boy, kalin=True):
    c.select_font_face('Alegreya Sans', cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if kalin else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(boy)


def ortala(c, metin, y):
    c.move_to((W - c.text_extents(metin)[4]) / 2, y); c.show_text(metin)


def sar(c, metin, gen):
    kel, satir, s = metin.split(), [], ''
    for k in kel:
        d = (s + ' ' + k).strip()
        if c.text_extents(d)[4] > gen and s: satir.append(s); s = k
        else: s = d
    if s: satir.append(s)
    return satir


def zemin(c):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *[v * 0.62 for v in LACI])
    g.add_color_stop_rgb(1, *[v * 0.34 for v in LACI])
    c.set_source(g); c.paint()
    for i in range(34):
        r = rnd(i * 17)
        c.set_source_rgba(*KREM, 0.05)
        c.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 2.6), 0, 2 * math.pi); c.fill()


def ciz(c, fn, y0, f, renk=KREM, vurgu=BAL):
    """fn'i bir gruba cizer, f oraninda yukardan asagi acar."""
    if f <= 0.001: return
    c.push_group(); fn(c, y0, renk, vurgu); p = c.pop_group()
    c.save(); c.set_source(p)
    if f >= 0.999:
        c.paint(); c.restore(); return
    yuk = getattr(fn, 'YUK', 300)
    g = cairo.LinearGradient(0, y0 - yuk * 0.6, 0, y0 + yuk * 0.6)
    e = max(0.02, min(0.98, f))
    g.add_color_stop_rgba(max(0.0, e - 0.10), 1, 1, 1, 1)
    g.add_color_stop_rgba(e, 1, 1, 1, 0)
    c.mask(g); c.restore()


def sema_bitki(c, y0, renk, vurgu):
    """Herbaryum levhasi: tek govde, karsilikli yapraklar, tepede cicek."""
    c.save(); c.translate(W / 2, y0)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(9)
    c.set_source_rgba(*renk, 0.80)
    c.move_to(0, 250); c.curve_to(-8, 120, 8, -10, 0, -120); c.stroke()
    for yy in (190, 120, 50, -20):
        for yon in (1, -1):
            c.move_to(0, yy)
            c.curve_to(yon * 46, yy - 32, yon * 102, yy - 20, yon * 118, yy + 22)
            c.curve_to(yon * 84, yy + 38, yon * 36, yy + 20, 0, yy)
            c.stroke()
    c.set_source_rgba(*vurgu, 0.92); c.set_line_width(8)
    c.arc(0, -150, 30, 0, 2 * math.pi); c.stroke()
    for k in range(6):
        a = k * math.pi / 3
        c.save(); c.rotate(a)
        c.move_to(0, -180); c.curve_to(16, -206, 16, -232, 0, -246)
        c.curve_to(-16, -232, -16, -206, 0, -180); c.stroke()
        c.restore()
    c.set_source_rgba(*renk, 0.34); c.set_line_width(3)   # kok cizgisi
    c.move_to(-150, 262); c.line_to(150, 262); c.stroke()
    c.restore()
sema_bitki.YUK = 540


def ad_listesi(c, adlar, f, vurgulu=None, solgun=0.0, y=None):
    """Yoresel adlar alt alta; f oraninda sirayla belirir."""
    n = len(adlar)
    y0 = y if y is not None else UST + GUVENLI * 0.30
    sans(c, 56)
    for i, ad in enumerate(adlar):
        a = yum((f * n - i) / 0.7)
        if a <= 0.01: continue
        a *= (1 - solgun)
        vur = (vurgulu is not None and i == vurgulu)
        c.set_source_rgba(*(BAL if vur else KREM), (0.95 if vur else 0.80) * a)
        ortala(c, ad, y0 + i * 78)


def ad_karti(c, ad, latin, f, y=None):
    a = yum(f)
    if a <= 0.01: return
    y = y if y is not None else UST + GUVENLI * 0.42
    serif(c, 100, kalin=True); c.set_source_rgba(*KREM, 0.96 * a)
    ortala(c, ad, y)
    if latin:
        serif(c, 42, italik=True); c.set_source_rgba(*BAL, 0.84 * a)
        ortala(c, latin, y + 64)
    c.set_source_rgba(*KREM, 0.26 * a); c.set_line_width(2)
    c.move_to(W / 2 - 160 * a, y + 102); c.line_to(W / 2 + 160 * a, y + 102); c.stroke()


def serit(c, satirlar, y, a, renk):
    if a <= 0.01: return
    sans(c, 46)
    yuk = 34 + len(satirlar) * 62
    c.set_source_rgba(*renk, 0.16 * a)
    c.rectangle(80, y - 54, W - 160, yuk); c.fill()
    c.set_source_rgba(*renk, 0.72 * a); c.set_line_width(4)
    c.move_to(80, y - 54); c.line_to(80, y - 54 + yuk); c.stroke()
    for i, s in enumerate(satirlar):
        c.set_source_rgba(*KREM, 0.94 * a)
        c.move_to(118, y + i * 62); c.show_text(tr_buyuk(s))


def altyazi(c, u, metin, kelimeler=None, t=None):
    if not metin: return
    a = min(yum(u / 0.12), 1 - yum((u - 0.90) / 0.10))
    if a <= 0.01: return
    sans(c, 62)
    satir = sar(c, metin, W - 230)
    y0 = UST + GUVENLI - 250 - (len(satir) - 1) * 74
    etkin = None
    if kelimeler and t is not None:
        for n, kk in enumerate(kelimeler):
            if kk[0] <= t <= kk[1] + 0.05: etkin = n; break
            if t > kk[1]: etkin = n
    sayac = 0
    for i, s in enumerate(satir):
        x = (W - c.text_extents(s)[4]) / 2; y = y0 + i * 74
        for kel in s.split():
            vur = (etkin is not None and sayac == etkin)
            c.set_source_rgba(*(BAL if vur else KREM), (0.98 if vur else 0.88) * a)
            c.move_to(x, y); c.show_text(kel)
            x += c.text_extents(kel)[4] + c.text_extents(' ')[4]
            sayac += 1


def kunye(c, t, ad, latin, basla=4.5):
    a = yum((t - basla) / 0.7)
    if a <= 0.01: return
    sans(c, 34); c.set_source_rgba(*KREM, 0.80 * a)
    c.move_to(74, UST + 70); c.show_text(tr_buyuk(ad))
    if latin:
        serif(c, 28, italik=True); c.set_source_rgba(*KREM, 0.56 * a)
        c.move_to(74, UST + 112); c.show_text(latin)


def alt_serit(c, sol, sag):
    y = UST + GUVENLI - 54
    c.set_source_rgba(*KREM, 0.22); c.set_line_width(1.5)
    c.move_to(90, y - 40); c.line_to(W - 90, y - 40); c.stroke()
    sans(c, SERIT)
    def aralikli(metin, x, sagdan=False):
        b = 2.6
        gen = sum(c.text_extents(ch)[4] + b for ch in metin)
        if sagdan: x -= gen
        for ch in metin:
            c.set_source_rgba(*KREM, 0.60); c.move_to(x, y); c.show_text(ch)
            x += c.text_extents(ch)[4] + b
    aralikli(tr_buyuk(sol), 90)
    aralikli(tr_buyuk(sag), W - 90, sagdan=True)


def kapanis(c, u):
    a = yum(u / 0.35)
    serif(c, 74, kalin=True); c.set_source_rgba(*KREM, 0.95 * a)
    ortala(c, 'bitkitabani.com', UST + GUVENLI * 0.46)
    sans(c, 34, kalin=False); c.set_source_rgba(*KREM, 0.62 * a)
    ortala(c, 'kaynaklı şifalı ve ritüel bitkiler', UST + GUVENLI * 0.46 + 56)
