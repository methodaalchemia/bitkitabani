# -*- coding: utf-8 -*-
"""İçerik kapağı formatı — içerik türü başına bir kapak (Eda onayı, 2 Aralık 2026).

NOT: hikâye kapaklarını üreten tools/kapak.py ile karıştırılmasın; o ayrı iş.

Sekiz kapağın ölçüleri burada tek yerde duruyor. Eda'nın Figma'da yaptığı son
düzenlemeler ölçülerek alındı; sayılar varsayım değil, onun dosyasından.

Ortak kurallar (hepsinde aynı):
  · Üst şerit: 27 beyaz elmas, y=41.5, aralık 40
  · Künye yalnız fotoğrafın tepesi koyuysa; parlaksa konmuyor (okunmuyor)
  · Kart içi satırlar 50'şer px eşit ritim
  · Kart adlarında harf aralığı 0; fotoğraf üstü etiketlerde 4
  · Dipte solda tür adı (serif bold 32), sağda alan adı (mono 28)
"""
import os, re
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1080, 1350

# Palet — Figma dosyasıyla birebir
INK   = (28, 33, 64)
ACC   = (163, 39, 27)
YUK   = (176, 42, 42)
YESIL = (46, 92, 64)
KREM  = (236, 230, 218)
BEJ   = (240, 226, 196)
KAGIT = (241, 234, 221)
TABAKA= (251, 246, 236)
SOLUK = (93, 88, 102)
CIZGI = (220, 207, 186)
AK    = (255, 255, 255)

FD = os.path.join(ROOT, 'tools', 'fonts')
def _f(cands, size, wght=None):
    for c in cands:
        p = c if os.path.isabs(c) else os.path.join(FD, c)
        if os.path.exists(p):
            ft = ImageFont.truetype(p, size)
            if wght:
                try: ft.set_variation_by_axes([wght])
                except Exception: pass
            return ft
    return ImageFont.load_default(size)
_SRF   = ['Alegreya[wght].ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf']
_SRF_I = ['Alegreya-Italic[wght].ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf']
_SNS   = ['AlegreyaSans-Regular.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
_SNS_B = ['AlegreyaSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
_MONO  = ['CourierPrime-Regular.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf']
srf   = lambda s, w=700: _f(_SRF, s, w)
srf_i = lambda s, w=400: _f(_SRF_I, s, w)
sns   = lambda s: _f(_SNS, s)
sns_b = lambda s: _f(_SNS_B, s)
mono  = lambda s: _f(_MONO, s)

def up(t):
    """Türkçe büyük harf. Python'un .upper()'ı i→I yapıyor, İ olmalı."""
    return t.replace('i', 'İ').replace('ı', 'I').upper()


# ---------- çizim yardımcıları ----------
def yaz(d, xy, t, font, fill, ls=0, anchor=None):
    """Harf aralıklı yazı. Pillow'da letter-spacing yok, harf harf yazılıyor."""
    x, y = xy
    if not ls:
        d.text((x, y), t, font=font, fill=fill, anchor=anchor)
        return d.textlength(t, font=font)
    gen = d.textlength(t, font=font) + ls * max(0, len(t) - 1)
    if anchor == 'rt': x -= gen
    elif anchor == 'mt': x -= gen / 2
    for i, ch in enumerate(t):
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + ls
    return gen

def sar(d, t, font, maxw):
    satir = []
    for para in t.split('\n'):
        cur = ''
        for kel in para.split(' '):
            dene = (cur + ' ' + kel).strip()
            if d.textlength(dene, font=font) <= maxw: cur = dene
            else:
                if cur: satir.append(cur)
                cur = kel
        satir.append(cur)
    return satir

BLOK_TABAN = 22   # gövde yazısında inilecek en küçük punto


def tek_satir(d, t, yapici, boy, maxw, ls=0, en_az=None):
    """Tek satırı genişliğe sığdırır: punto iner, tabanda da sığmazsa kısalır.

    (yazı tipi, metin) döndürür. Kart içindeki ad ve künye satırları buradan
    geçmiyordu; uzun Latince adlar kartın dışına taşıyordu
    (Grindelia robusta Nutt.; G. squarrosa … 475 px dışarı)."""
    t = (t or '').strip()
    en_az = en_az or max(18, int(boy * 0.6))
    gen = lambda f, s: d.textlength(s, font=f) + ls * max(0, len(s) - 1)
    boy = int(boy)
    while boy > en_az:
        f = yapici(boy)
        if gen(f, t) <= maxw:
            return f, t
        boy -= 2
    f = yapici(en_az)
    if gen(f, t) > maxw:
        while t and gen(f, t + '…') > maxw:
            t = t[:-1].rstrip()
        t = (t + '…') if t else ''
        _kesildi('tek_satir', t)
    return f, t


def blok(d, xy, t, font, fill, maxw, lh=None, ls=0, maxh=None):
    """Çok satırlı yazı; son satırın üst y'sini döndürür.

    maxh verilirse metin o yüksekliğe SIĞDIRILIR: önce punto tabana kadar
    küçülür, tabanda da sığmazsa son satır üç noktayla kesilir. maxh hiçbir
    koşulda aşılmaz.

    sigan() başlıklar için yazılmıştı ve sığmayınca hata veriyor — başlık
    kısalmalı çünkü. Gövde metni kayıttan aynen geliyor ve her gün otomatik
    çiziliyor; orada hata vermek yayını durdurur. Bu yüzden gövde küçülüp
    gerekirse kesiliyor, taşmıyor.

    maxh verilmezse eski davranış sürer; o çağrılar kutusu belli olmayan
    yerlerdir."""
    if maxh is None:
        lh = lh or int(font.size * 1.25)
        x, y = xy
        for ln in sar(d, t, font, maxw):
            yaz(d, (x, y), ln, font, fill, ls); y += lh
        return y - lh

    f, lh0 = font, lh
    while True:
        lh_ = lh0 or int(f.size * 1.25)
        satir = sar(d, t, f, maxw)
        if (len(satir) - 1) * lh_ + int(f.size * 1.25) <= maxh or f.size <= BLOK_TABAN:
            break
        f = f.font_variant(size=f.size - 2)
        if lh0:
            lh0 = max(int(f.size * 1.1), lh0 - 2)
    lh_ = lh0 or int(f.size * 1.25)
    if (len(satir) - 1) * lh_ + int(f.size * 1.25) > maxh:
        n = max(1, (maxh - int(f.size * 1.25)) // lh_ + 1)
        satir = satir[:n]
        satir[-1] = satir[-1].rstrip() + '…'
        _kesildi('blok', t)
    x, y = xy
    for ln in satir:
        yaz(d, (x, y), ln, f, fill, ls); y += lh_
    return y - lh_

# Kesme sayacı. Metin kısaltmak sessiz bir kayıptır: kart sığıyor görünür ama
# cümlenin kuyruğu gitmiştir. Güvenlik uyarısı ya da gebelik monografı metni
# kesilirse bunu kimsenin fark etmemesi en kötüsü. Araçlar bunu sayar,
# tools/tasma_testi.py toplamı basar. 15 Aralık 2026, yayın kapısı şartı.
KESILENLER = []


def _kesildi(nerede, metin):
    KESILENLER.append((nerede, metin[:70]))


DIP_UST = H - 150        # dip yazısının bandı; hiçbir blok buraya giremez

def sigan(d, xy, t, yapici, boy, fill, maxw, maxh, lh_k=1.25, en_az=None, ls=0):
    """Metni kutuya sığdırana kadar puntoyu küçülterek yazar; altını döndürür.

    Sabit koordinata yazıp sığdığını varsaymak uzun başlıkta alttaki yazının
    üstüne biniyordu: 4 Aralık'ta guayusa/mate kapağında alt başlık, dip yazısı
    ve alan adı üst üste bindi. Artık satır sayısı ölçülüyor ve sığmıyorsa
    punto iniyor.
    """
    boy = int(boy)
    en_az = en_az or max(20, int(boy * 0.55))
    while boy > en_az:
        f = yapici(boy)
        n = len(sar(d, t, f, maxw))
        if (n - 1) * int(boy * lh_k) + int(boy * 1.25) <= maxh:
            break
        boy -= 2
    f = yapici(boy); lh = int(boy * lh_k)
    satirlar = sar(d, t, f, maxw)
    gerek = (len(satirlar) - 1) * lh + int(boy * 1.25)
    if gerek > maxh:
        # En küçük puntoda bile sığmıyor. Eskiden sessizce taşıyordu ve
        # başlık alt başlığın üstüne biniyordu (4 Aralık guayusa/mate).
        # Küçültmek okunurluğu kurtarmıyor: 145 karakterlik başlık 46
        # puntoda dört satır. Metin kısalmalı, punto değil.
        raise ValueError(
            "kapak metni %d puntoda bile kutuya sığmıyor (%d satır, %dpx > %dpx): %r"
            % (boy, len(satirlar), gerek, maxh, t[:60] + ("…" if len(t) > 60 else "")))
    x, y = xy
    for ln in satirlar:
        yaz(d, (x, y), ln, f, fill, ls); y += lh
    return y - lh + int(boy * 1.25)

def elmas(d, cx, cy, s, fill=None, stroke=None, sw=2):
    r = s * 0.7071
    pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    d.polygon(pts, fill=fill, outline=stroke, width=sw)

def kutu(d, x, y, w, h, fill=None, stroke=None, sw=2, rx=10):
    d.rounded_rectangle([x, y, x + w, y + h], radius=rx, fill=fill, outline=stroke, width=sw)

def foto(im, pid, x=0, y=0, w=W, h=H):
    """Fotoğrafı cover gibi kırpıp yapıştırır."""
    import ig2
    p = os.path.join(ROOT, 'img', '%s-960.jpg' % pid)
    ph = ig2.photo(p, w, h)
    if ph: im.paste(ph, (int(x), int(y)))
    return ph is not None

def perde(im, y, h, a0, a1, renk=(11, 16, 13), ussu=1.0):
    """Dikey degrade perde — yazının okunduğu yer burası."""
    m = Image.new('L', (1, h))
    for i in range(h):
        t = (i / max(1, h - 1)) ** ussu
        m.putpixel((0, i), int(255 * (a0 + (a1 - a0) * t)))
    im.paste(Image.new('RGB', (W, h), renk), (0, int(y)), m.resize((W, h)))


# ---------- ortak mobilya ----------
def serit(im, d, kunye=None, renk=BEJ):
    """Üst şerit: elmas sırası + künye.

    Künye yalnız arkası yeterince koyuysa yazılıyor. Fotoğraf her gönderide
    değiştiği için bu elle karara bırakılamaz: künyenin oturacağı bant
    ölçülüyor, açıksa künye konmuyor (Eda'nın K1'de yaptığı karar).
    """
    for i in range(27):
        elmas(d, 24 + i * 40 + 5.5, 41.5, 11, fill=AK)
    if not kunye:
        return False
    bant = sorted(im.crop((80, 86, 620, 122)).convert('L').getdata())
    zemin = bant[int(len(bant) * 0.95)]   # ortalama değil: bir yeri parlaksa yazı orada kayboluyor
    parlak = 0.299 * renk[0] + 0.587 * renk[1] + 0.114 * renk[2]
    if parlak - zemin < 78:                # kontrast yetmiyor → künye yok
        return False
    yaz(d, (80, 88), up(kunye), mono(28), renk, ls=1.7)
    return True

def dip(d, sol, sag='bitkitabani.com', renk=KREM, acc=BEJ):
    """Sağdaki alan adı önce ölçülüyor, sol yazı kalan genişliğe sığdırılıyor.
    İkisi sabit koordinattaydı ve uzun sol yazıda yan yana biniyorlardı."""
    sf = mono(28)
    sagw = d.textlength(sag, font=sf) + 1.7 * max(0, len(sag) - 1)
    yaz(d, (W - 80, H - 90), sag, sf, acc, anchor='rt')
    kalan = W - 160 - sagw - 36
    boy = 32
    while boy > 20 and d.textlength(sol, font=srf(boy, 700)) > kalan:
        boy -= 2
    d.text((80, H - 96), sol, font=srf(boy, 700), fill=renk)

def yeni_tuval(zemin=INK):
    im = Image.new('RGB', (W, H), zemin)
    return im, ImageDraw.Draw(im)


# ---------- K1 · Karşılaştırma — diptik ----------
def karsilastirma(pa, pb, ad_a, ad_b, soru, aciklama, alan='bitkitabani.com'):
    """İki fotoğraf yan yana; altta düz kiremit bant, bütün yazı onun üstünde.
    Eda: degradeyle okunabilirlik kovalamak yerine bandı düz renk yaptı."""
    BANT = 878
    im, d = yeni_tuval()
    foto(im, pa, 0, 0, W // 2, BANT)
    foto(im, pb, W // 2, 0, W // 2, BANT)
    perde(im, 0, BANT, 0.10, 0.74)
    d = ImageDraw.Draw(im)
    d.rectangle([W // 2 - 1, 0, W // 2 + 1, BANT], fill=KREM)
    d.rectangle([0, BANT, W, H], fill=YUK)
    serit(im, d)                                   # fotoğraf tepesi parlak olabilir
    # İki ad sabit x'teydi: uzun ad ortadaki sınırı geçip ötekinin üstüne
    # biniyordu (camalonga ↔ baykal takke otu) ya da sağdan taşıyordu.
    _f, _s = tek_satir(d, up(ad_a), sns_b, 38, 620 - 80 - 24, ls=4)
    yaz(d, (80, 790), _s, _f, AK, ls=4)
    _f, _s = tek_satir(d, up(ad_b), sns_b, 38, W - 80 - 620, ls=4)
    yaz(d, (620, 790), _s, _f, AK, ls=4)
    # Başlık kutusu alt başlığın yerini yemeyecek. 252'ydi: başlık 1180'e
    # kadar inebiliyordu, alt başlığa -2px kalıyordu ve alt başlık dip
    # yazısının üstüne biniyordu — 124 kapağın 15'i böyleydi (anason-baldıran
    # dahil). Tavan, alt başlığın bir satırı ve arasındaki boşluk düşülerek
    # hesaplanıyor; sabit sayı yazılmıyor ki punto değişince kaymasın.
    ALT_BOY, ARA = 38, 26
    y = sigan(d, (80, 928), soru, lambda v: srf(v, 700), 84, AK, 920,
              maxh=DIP_UST - 928 - ARA - int(ALT_BOY * 1.25), lh_k=1.10)
    sigan(d, (80, y + ARA), aciklama, sns, ALT_BOY, (255, 232, 226), 920,
          maxh=DIP_UST - (y + ARA), lh_k=1.32)
    dip(d, 'Hangisi, ne zaman?', alan, AK, (255, 214, 204))
    return im


# ---------- K2 · Bunu karıştırmayın ----------
def karistirmayin(pid, guvenli, zehirli, baslik, altbaslik, dipnot, alan='bitkitabani.com'):
    """İki kart: üstte monograflı bitki, altta kiremit uyarı kartı.
    guvenli/zehirli = (ad, 'Latin · familya', not) üçlüsü."""
    im, d = yeni_tuval()
    foto(im, pid)
    perde(im, 0, H, 0.10, 0.88)
    d = ImageDraw.Draw(im)
    serit(im, d, 'Bitki Tabanı · Karıştırmayın')
    y = sigan(d, (80, 150), baslik, lambda v: srf(v, 700), 92, AK, 920,
              maxh=150, lh_k=1.09)
    sigan(d, (80, y + 16), altbaslik, sns, 38, KREM, 920,
          maxh=max(60, 560 - y), lh_k=1.32)
    # üst kart — satırlar 50'şer px (Eda'nın ölçüsü)
    kutu_a(im, 80, 700, 920, 176, (255, 255, 255, 31), KREM, 2, 12)
    KART_IC = 1000 - 112 - 32          # kart sağ kenarı 1000; içeride kalınacak
    _f, _s = tek_satir(d, up(guvenli[0]), sns_b, 40, KART_IC)
    yaz(d, (112, 720), _s, _f, AK)                             # harf aralığı 0
    _f, _s = tek_satir(d, guvenli[1], lambda v: srf_i(v, 400), 34, KART_IC)
    d.text((112, 766), _s, font=_f, fill=BEJ)
    _f, _s = tek_satir(d, guvenli[2], sns, 32, KART_IC)
    d.text((112, 822), _s, font=_f, fill=KREM)
    # alt kart — kiremit
    kutu(d, 80, 902, 920, 176, fill=YUK, rx=12)
    elmas(d, 138, 944, 35, stroke=AK, sw=3)                    # Eda: 46 → 35
    yaz(d, (138, 926), '!', srf(32, 700), AK, anchor='mt')
    _f, _s = tek_satir(d, up(zehirli[0]), sns_b, 40, 1000 - 180 - 32)
    yaz(d, (180, 922), _s, _f, AK)
    _f, _s = tek_satir(d, zehirli[1], lambda v: srf_i(v, 400), 34, KART_IC)
    d.text((112, 969), _s, font=_f, fill=(255, 226, 218))
    _f, _s = tek_satir(d, zehirli[2], sns_b, 32, KART_IC)
    d.text((112, 1025), _s, font=_f, fill=AK)
    blok(d, (80, 1120), dipnot, srf_i(30, 400), KREM, 920, 40, maxh=DIP_UST - 1120)
    dip(d, 'Ad karışması', alan)
    return im


# ---------- K3 · İlaç etkileşimi ----------
def ilac_etkilesimi(pid, baslik, siniflar, alan='bitkitabani.com'):
    """Fotoğrafın üstünde ağır kiremit perde (0.74 → 0.94) — bitki hayal meyal
    görünür, zemin tek renk ailesinde kalır. Eda'nın onayladığı hâl bu; düşük
    kontrastlı fotoğrafta bitkinin kaybolması formatın gereği, kusur değil."""
    im, d = yeni_tuval(INK)
    foto(im, pid)
    perde(im, 0, H, 0.74, 0.94, (143, 26, 20))
    d = ImageDraw.Draw(im)
    serit(im, d, 'Bitki Tabanı · İlaç etkileşimi', (255, 214, 204))
    elmas(d, 122, 210, 84, stroke=AK, sw=3)
    yaz(d, (122, 186), '!', srf(46, 700), AK, anchor='mt')
    yaz(d, (196, 192), up('Sürekli ilaç kullanıyorsanız'), sns_b(32), (255, 226, 218), ls=4)
    sigan(d, (80, 300), baslik, lambda v: srf(v, 700), 92, AK, 920,
          maxh=260, lh_k=1.09)
    yaz(d, (80, 840), up('Dikkat gereken ilaçlar'), sns_b(30), (255, 214, 204), ls=5)
    for i, ad in enumerate((siniflar or ['hekime danışılması gereken durumlar var'])[:5]):
        d.rectangle([80, 928 + i * 64, 116, 931 + i * 64], fill=AK)
        d.text((136, 908 + i * 64), ad, font=sns(36), fill=(255, 248, 244))
    dip(d, 'Hekiminize ya da eczacınıza söyleyin', alan, (255, 226, 218), (255, 214, 204))
    return im

# ---------- K7 · Doğru mu, efsane mi ----------
def efsane(pid, soru, soylem, kanit, dipnot, alan='bitkitabani.com'):
    """Üstte soru, altta iki kutu: yaygın söylem (boş) ve kanıt (yeşil).
    Eda: iddia kutusu araştırma hacmini değil, halkın söylediğini yazar."""
    im, d = yeni_tuval()
    foto(im, pid)
    perde(im, 0, H, 0.20, 0.88)
    d = ImageDraw.Draw(im)
    serit(im, d, 'Bitki Tabanı · Doğru mu, efsane mi')
    sigan(d, (80, 170), soru, lambda v: srf(v, 700), 82, AK, 920,
          maxh=620, lh_k=1.12)
    kutu_a(im, 80, 850, 920, 118, (255, 255, 255, 34), KREM, 2, 10)
    yaz(d, (112, 872), up('Yaygın söylem'), sns_b(26), AK, ls=6)
    blok(d, (112, 906), soylem, srf(36, 700), AK, 860, maxh=62)
    kutu(d, 80, 990, 920, 118, fill=YESIL, rx=10)
    yaz(d, (112, 1012), up('Kanıt'), sns_b(26), BEJ, ls=6)
    blok(d, (112, 1046), kanit, srf(36, 700), AK, 860, maxh=62)
    blok(d, (80, 1134), dipnot, sns(32), KREM, 920, 42, maxh=DIP_UST - 1134)
    dip(d, 'Kanıt düzeyi', alan)
    return im


# ---------- K8 · Yöresel adlar ----------
def yoresel_adlar(pid, baslik, adlar, dipnot, alan='bitkitabani.com'):
    """Krem ad kartları; adlar = (ad, nerede/ne) ikilileri, en çok dört tane.
    Kart 116 yüksek, aralık 140, ad y+5, etiket y+71 — Eda'nın ölçüsü."""
    im, d = yeni_tuval()
    foto(im, pid)
    perde(im, 0, H, 0.12, 0.86)
    d = ImageDraw.Draw(im)
    serit(im, d, 'Bitki Tabanı · Yöresel adlar')
    sigan(d, (80, 150), baslik, lambda v: srf(v, 700), 92, AK, 920,
          maxh=300, lh_k=1.09)
    for i, (a, b) in enumerate(adlar[:4]):
        y = 620 + i * 140
        kutu(d, 80, y, 920, 116, fill=TABAKA, rx=10)
        d.rectangle([80, y, 88, y + 116], fill=ACC)
        d.text((124, y + 5), a, font=srf(46, 700), fill=INK)
        d.text((124, y + 71), b, font=sns(26), fill=SOLUK)
    blok(d, (80, 1196), dipnot, sns(30), KREM, 920, 40, maxh=H - 60 - 1196)
    dip(d, 'Yöresel adlar', alan)
    return im


def kutu_a(im, x, y, w, h, rgba, stroke=None, sw=2, rx=10):
    """Saydam dolgulu kutu — Pillow'da alfa ayrı katman ister."""
    kat = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(kat).rounded_rectangle([x, y, x + w, y + h], radius=rx,
                                          fill=rgba, outline=stroke, width=sw)
    im.paste(Image.alpha_composite(im.convert('RGBA'), kat).convert('RGB'), (0, 0))


# ---------- K4 · Gebelik ve emzirme — kâğıt panel ----------
def gebelik(pid, ad, baslik, monograf, alan='bitkitabani.com'):
    """Üstte fotoğraf, altta kâğıt panel; monograf metni kâğıdın üstünde.
    Metin kayıttan aynen alınır — kısaltılıp anlamı değiştirilmez."""
    im, d = yeni_tuval(KAGIT)
    foto(im, pid, 0, 0, W, 760)
    perde(im, 0, 760, 0.10, 0.62)
    d = ImageDraw.Draw(im)
    serit(im, d, 'Bitki Tabanı · Gebelik ve emzirme')
    yaz(d, (80, 600), up(ad), sns_b(38), BEJ, ls=4)
    sigan(d, (80, 656), baslik, lambda v: srf(v, 700), 72, AK, 920,
          maxh=160, lh_k=1.14)
    yaz(d, (80, 830), up('Monograf ne diyor?'), sns_b(30), ACC, ls=5)
    blok(d, (80, 890), monograf, srf(46, 400), INK, 920, 64, maxh=1190 - 890 - 16)
    d.rectangle([80, 1190, W - 80, 1192], fill=CIZGI)
    blok(d, (80, 1206), 'Site tedavi önerisi vermez; kayıtları ve uyarıları birlikte yayımlar.',
         srf_i(30, 400), SOLUK, 920, 40, maxh=H - 50 - 1206)
    yaz(d, (W - 80, 1272), alan, mono(28), ACC, anchor='rt')
    return im


# ---------- K5 · Yöre — saha kaydı fişi ----------
def yore(pid, soru, satirlar, dipnot, alan='bitkitabani.com/yore'):
    """Fotoğrafın üstünde çerçeveli fiş; satirlar = (etiket, değer) ikilileri.
    Kaynak kişi ve köy adı yazılmaz — yalnız yöre ve yayımlanmış künye."""
    im, d = yeni_tuval()
    foto(im, pid)
    perde(im, 0, H, 0.42, 0.80)
    d = ImageDraw.Draw(im)
    serit(im, d, 'Bitki Tabanı · Saha kaydı')
    sigan(d, (80, 150), soru, lambda v: srf(v, 700), 76, AK, 920,
          maxh=260, lh_k=1.13)
    kutu(d, 80, 430, 920, 640, fill=TABAKA, stroke=INK, sw=3, rx=0)
    for i, (et, dg) in enumerate(satirlar[:5]):
        y = 470 + i * 122
        yaz(d, (120, y), up(et), sns_b(26), ACC, ls=6)
        blok(d, (120, y + 36), dg, srf(44, 700), INK, 840, maxh=78)
        if i < len(satirlar[:5]) - 1:
            d.rectangle([120, y + 104, 960, y + 105], fill=CIZGI)
    blok(d, (80, 1120), dipnot, srf_i(30, 400), KREM, 920, 40, maxh=DIP_UST - 1120)
    dip(d, 'Yöreden kayıtlar', alan)
    return im


# ---------- K6 · Toplama takvimi — 12 ay ızgarası ----------
AYLAR = ['OCA', 'ŞUB', 'MAR', 'NİS', 'MAY', 'HAZ', 'TEM', 'AĞU', 'EYL', 'EKİ', 'KAS', 'ARA']
def takvim(pid, ay_no, soru, baslik, bitkiler, alan='bitkitabani.com/toplama-takvimi'):
    """Üstte fotoğraf, altta 12 ay ızgarası; bu ay kiremit. ay_no: 1-12."""
    im, d = yeni_tuval(KAGIT)
    foto(im, pid, 0, 0, W, 540)
    perde(im, 0, 540, 0.12, 0.70)
    d = ImageDraw.Draw(im)
    serit(im, d, 'Bitki Tabanı · Bu ay doğada')
    sigan(d, (80, 350), soru, lambda v: srf(v, 700), 76, AK, 920,
          maxh=260, lh_k=1.13)
    for i, a in enumerate(AYLAR):
        cx, cy = 80 + (i % 6) * 157, 600 + (i // 6) * 104
        bu = (i == ay_no - 1)
        kutu(d, cx, cy, 140, 86, fill=(ACC if bu else TABAKA),
             stroke=(ACC if bu else CIZGI), sw=2, rx=8)
        yaz(d, (cx + 70, cy + 26), a, sns_b(30), (AK if bu else SOLUK), ls=3, anchor='mt')
    yaz(d, (80, 830), up(baslik), sns_b(28), ACC, ls=5)
    blok(d, (80, 880), ' · '.join(bitkiler), srf(46, 700), INK, 920, 62, maxh=1120 - 880)
    d.rectangle([80, H - 120, W - 80, H - 118], fill=CIZGI)
    d.text((80, H - 96), 'Toplama takvimi', font=srf(32, 700), fill=INK)
    yaz(d, (W - 80, H - 90), alan, mono(28), ACC, anchor='rt')
    return im



# ---------- K9 · Nedir — Türkiye'de tanınmayan bitki için ----------
def nedir(pid, ad, latince, familya, nerede, kullanim, alan='bitkitabani.com',
          guv=None, yasal=None):
    """Tanınmayan bitkiyi tanıtan sayfa; K4 (gebelik) ile aynı bej form.

    Neden: guayusa, mate, graviola gibi kayıtlar Türkiye'de bilinmiyor.
    Karşılaştırma gönderisi "hangisi ne zaman" diye başlarsa okuyan ikisini de
    tanımıyor demektir. Önce ne olduğu söyleniyor.

    Metin kayıttan aynen alınır; kısaltılıp anlamı değiştirilmez.
    """
    im, d = yeni_tuval(KAGIT)
    # Fotoğraf 760'tan 640'a çekildi, ad ve başlık onunla birlikte yukarı
    # alındı. Eskiden üç bloğa 340px kalıyordu; etiketler 120px'i yiyince
    # metne 220px kalıyor ve üçüncü bloğa sıra geldiğinde 24px'e düşüyordu.
    # 16 kaydın 4'ü oradan taşıyordu. Şimdi 460px var.
    foto(im, pid, 0, 0, W, 640)
    perde(im, 0, 640, 0.10, 0.62)
    d = ImageDraw.Draw(im)
    serit(im, d, 'Bitki Tabanı · Nedir?')
    yaz(d, (80, 480), up(ad), sns_b(38), BEJ, ls=4)
    sigan(d, (80, 536), '%s nedir?' % ad, lambda v: srf(v, 700), 72, AK, 920,
          maxh=160, lh_k=1.14)
    DIP = 1170                       # bu çizginin altına hiçbir blok giremez
    y = 710
    # Latince ad ile familya tek satırda: dördü ayrı satır olunca son blok
    # dip çizgisini aşıp uyarı yazısının üstüne biniyordu.
    kimlik = ' · '.join(x for x in (latince, familya) if x)
    bloklar = [(e, v) for e, v in (('Latince adı ve familya', kimlik),
                                   ('Nerede yetişir', nerede),
                                   ('Ne için kullanılıyor', kullanim)) if v]
    # Kalan alan bloklara EŞİT paylaştırılıyor. Açgözlü dağıtımda ilk blok
    # yerin çoğunu alıyor ve en değerli blok ("ne için kullanılıyor") sona
    # kalıp sığmıyordu. Kendi payından az yer kaplayan blok artanı
    # sonrakilere bırakıyor.
    for sira, (etiket, deger) in enumerate(bloklar):
        kalan_blok = len(bloklar) - sira
        pay = (DIP - y) // kalan_blok
        if pay < 70:                 # etiket + tek satır bile sığmıyor
            continue
        yaz(d, (80, y), up(etiket), sns_b(26), ACC, ls=4); y += 40
        y = sigan(d, (80, y), deger, lambda v: srf(v, 400), 40, INK, 920,
                  maxh=pay - 40, lh_k=1.22) + 24
    d.rectangle([80, 1190, W - 80, 1192], fill=CIZGI)
    # Dipnot bitkiye göre değişir. Bu sayfa tanımayan birine bitkiyi İLK KEZ
    # gösteriyor; San Pedro, kâhin adaçayı ve fitolakka gibi altı kayıt
    # guv=yuksek ve San Pedro'nun yasal kısıtlaması var. Hepsini aynı genel
    # cümleyle tanıtmak, riski tam da en çok gerekli olan kişiden saklamak
    # olurdu.
    if yasal:
        dip, renk = 'Türkiye’de yasal kısıtlaması var. Sayfadaki uyarıyı okuyun.', ACC
    elif guv == 'yuksek':
        dip, renk = 'Yüksek riskli bitki. Kaynaklı kayıttır; tedavi önerisi değildir.', ACC
    else:
        dip, renk = 'Kaynaklı kayıttır; tedavi önerisi değildir.', SOLUK
    blok(d, (80, 1206), dip, srf_i(30, 400), renk, 920, 40, maxh=H - 50 - 1206)
    yaz(d, (W - 80, 1272), alan, mono(28), ACC, anchor='rt')
    return im
