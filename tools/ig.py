"""Instagram kaydırmalı postları: her gün bir bitki, 6 slayt (1080×1350 JPEG) ve açıklama metni.

build.py'den sonra çalışır: .cache/ig_input.json dosyasını okur, sıradaki 14 postu (paylaşılmış post sayısından başlayarak)
site/ig/p/<n>/ altına yazar (1.jpg … 6.jpg, post.json) ve site/ig/index.html önizleme sayfasını üretir.
Paylaşımı worker.js yapar: açılış günü 12 post yarım saat arayla, sonra her akşam 19:00'da bir post (IG_TOKEN gerekir).

Sıra: Türkiye’de en çok arandığını tahmin ettiğimiz bitkilerden başlar (IG_ORDER), sonra kataloğun geri kalanı.
Yüksek riskli ve Türkiye’de yasak/kısıtlı bitkiler Instagram’a konmaz. Kuyruktaki bitkiler yayın gününden önce paylaşılmaz.
"""
# Kesme sayacı icerik_kapagi ile ortak: sessiz metin kaybı ölçülsün.
try:
    from icerik_kapagi import _kesildi
except Exception:                      # tek başına çalıştırılırsa
    def _kesildi(nerede, metin):
        pass

import json, os, re, sys, datetime, textwrap, html, math, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://bitkitabani.com'
IG_ORDER = ['zencefil', 'zerdecal', 'adacayi', 'ihlamur', 'papatya', 'isirgan', 'dagcayi', 'nane', 'kekik', 'biberiye', 'lavanta', 'corekotu',
            'atkestanesi', 'tarcin', 'ekinezya', 'ashwagandha', 'melisa', 'kantaron', 'ceviz', 'rezene', 'karanfil', 'aloe', 'incir', 'kusburnu',
            'feslegen', 'ginkgo', 'anason', 'sarimsak', 'keten', 'turunc', 'meyan', 'defne', 'kakule', 'enginar', 'devedikeni', 'hodan', 'kediotu',
            'goji', 'okaliptus', 'reishi', 'cemen', 'muskat', 'kimyon', 'gelincik', 'sumak', 'sogut', 'nar', 'pasiflora', 'zeytin', 'karabas', 'cay',
            'neem', 'hibiskus', 'graviola', 'keciboynuzu', 'mahlep', 'maca', 'yildizanason', 'mersin', 'gotukola', 'ebegumeci', 'tulsi', 'hatmi',
            'lotus', 'civanpercemi', 'hamamelis', 'murver', 'turnayemisi', 'alic', 'hayit', 'sakiz', 'kina', 'safran', 'sinameki', 'kizilcik', 'kapari',
            'karahindiba']
W, H = 1080, 1350
C = dict(paper=(241, 234, 221), sheet=(251, 246, 236), ink=(28, 33, 64), muted=(93, 88, 102), rule=(220, 207, 186), accent=(163, 39, 27),
         ochre=(185, 128, 26), indigo=(42, 58, 110), dusuk=(58, 116, 73), orta=(160, 102, 14), yuksek=(176, 42, 42))
REGC = dict(anadolu=(163, 39, 27), asya=(42, 58, 110), **{'and': (185, 128, 26)}, amazon=(46, 106, 69), kamerika=(122, 74, 110))

# ---------- yazı tipleri ----------
FD = os.path.join(ROOT, 'tools', 'fonts')
def _font(cands, size, wght=None):
    for c in cands:
        p = c if os.path.isabs(c) else os.path.join(FD, c)
        if os.path.exists(p):
            f = ImageFont.truetype(p, size)
            if wght:
                try: f.set_variation_by_axes([wght])
                except Exception: pass
            return f
    return ImageFont.load_default(size)
SERIF = ['Alegreya[wght].ttf', '/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf']
SERIF_I = ['Alegreya-Italic[wght].ttf', '/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf']
SANS = ['AlegreyaSans-Regular.ttf', '/usr/share/fonts/opentype/inter/Inter-Regular.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
SANS_B = ['AlegreyaSans-Bold.ttf', '/usr/share/fonts/opentype/inter/Inter-Bold.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
MONO = ['CourierPrime-Regular.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf']
serif = lambda s, w=700: _font(SERIF, s, w)
serif_i = lambda s, w=400: _font(SERIF_I, s, w)
sans = lambda s: _font(SANS, s)
sans_b = lambda s: _font(SANS_B, s)
mono = lambda s: _font(MONO, s)

def up(t): return t.replace('i', 'İ').replace('ı', 'I').upper()

def wrap(d, text, font, width):
    lines = []
    for para in text.split('\n'):
        words, cur = para.split(), ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=font) <= width: cur = t
            else:
                if cur: lines.append(cur)
                cur = w
        lines.append(cur)
    return lines

TABAN_BOY = 32   # bunun altına inilmez. 18'di: sığıyordu ama telefonda okunmuyordu.
                 # Buraya kadar sığmayan metin uzun demektir — ozet() ile kısaltılır.

# Slayt gövdesine girecek en çok karakter. 44 puntoda 6 satır ≈ 320 karakter;
# okunur ve taranabilir bir blok bu. Kaynak metinler bundan uzunsa tamamı sitede.
GOVDE_BUTCE = 320

# Tek satırlık alanlar (latince ad, künye) için ayrı taban: bir adı kesmektense
# küçültmek doğru. Gövde yazısının tabanıyla aynı olunca adlar kırpılıyordu.
TEK_TABAN = 20

# Gövde bütçesi bu puntoya göre hesaplanır: sığan değil, rahat okunan boy.
HEDEF_BOY = 44
# Bir kartta en çok bu kadar satır. Sığsa da fazlası okunmuyor.
EN_COK_SATIR = 8


# Kısıtlama ekseni: bir güvenlik notunda asıl iş yapan cümleler bunlar.
# Düzenleyici tarihçe ("SCF'nin 2 Temmuz 2002 tarihli görüşü…") slayta girmez.
_ONCE = re.compile(r'gebe|hamile|emzir|çocu|bebe|ameliyat|kan sulandır|etkileş|kontrendike|'
                   r'zehirli|ölümcül|kullanılmamalı|alınmamalı|önerilmiyor|önermiyor|danış|'
                   r'aşırı duyarl|alerj|yüksek doz', re.I)


def _cumlelere(t):
    t = re.sub(r'\s+', ' ', str(t or '')).strip()
    if not t:
        return []
    # ; ve : cümle içi: onlardan bölünürse küçük harfle başlayan parça çıkıyor.
    return [c.strip() for c in re.split(r'(?<=[.!?])\s+', t) if c.strip()]


def ozet(metin, butce, kuyruk=None):
    """Metni cümle sınırında bütçeye indirir.

    Kelime ortasında '…' ile kesmek yerine bütün cümleler seçilir. Kısıtlama
    cümleleri (gebelik, etkileşim, zehirlilik) seçimde önceliklidir ama sıra
    bozulmaz: yalnız eleme yapılır, yeniden sıralama yapılmaz — bir güvenlik
    notunda cümle sırası anlam taşıyabilir."""
    t = re.sub(r'[ \t]+', ' ', str(metin or '')).strip()
    if len(t) <= butce:
        return t
    cumleler = _cumlelere(t)
    if not cumleler:
        return t[:butce]
    onemli = [i for i, c in enumerate(cumleler) if _ONCE.search(c)]
    sira = onemli + [i for i in range(len(cumleler)) if i not in onemli]
    secili, uzunluk = set(), 0
    for i in sira:
        ek = len(cumleler[i]) + (1 if secili else 0)
        if uzunluk + ek > butce:
            continue
        secili.add(i); uzunluk += ek
    if not secili:                      # tek cümle bile sığmıyor: kelime sınırında kes
        return t[:butce].rsplit(' ', 1)[0].rstrip(' ,;:') + '…'
    out = ' '.join(cumleler[i] for i in sorted(secili))
    if out[:1].islower():
        out = out[0].upper() + out[1:]
    if kuyruk and len(secili) < len(cumleler):
        out += '\n\n' + kuyruk
    return out


def alan_butcesi(d, font, width, max_h, gap=1.34):
    """Bu kutuya rahat okunacak biçimde kaç karakter sığar.

    İki kural:
      · Bütçe taban puntodan değil HEDEF_BOY'dan hesaplanır. Tabandan
        hesaplanınca 820 piksellik gövdeye 1.000 karakter sığıyor ve
        düzeltmeye çalıştığımız duvar geri geliyor.
      · Satır sayısı EN_COK_SATIR ile sınırlanır. Telefonda kimse tek
        kartta on dört satır okumuyor; sığması yetmez, taranabilmeli.
    """
    f = font.font_variant(size=HEDEF_BOY)
    satir = max(1, int(max_h // max(1, int(f.size * gap))))
    satir = min(satir, EN_COK_SATIR)
    ornek = ('Gebelikte ve emzirirken kullanılmamalı, hekiminize danışın. '
             'Yüksek doz kan sulandırıcı ilaçların etkisini artırabilir. ') * 6
    satirlar = wrap(d, ornek, f, width)
    karakter = len(ornek) / max(1, len(satirlar))
    return max(60, int(satir * karakter * 0.94))


def block(d, xy, text, fonts, width, max_h, fill, gap=1.38):
    """Metni sığdığı en büyük yazı boyutuyla yazar; kullanılan yüksekliği döndürür.

    Aday boyların hiçbiri sığmazsa taban boya kadar küçültmeye devam eder;
    taban boyda da sığmazsa son satırı üç noktayla keser. max_h hiçbir
    koşulda aşılmaz — eski sürüm aday listesi tükenince yine de çiziyordu
    ve taşmaların kaynağı buydu."""
    # Boşluksuz uzun bir sözcük (ör. bağlantı adresi) satıra bölünemez;
    # bu yüzden yalnız yükseklik değil, her satırın genişliği de denetlenir.
    def sigmaz(): return len(lines) * lh > max_h or any(d.textlength(l, font=f) > width for l in lines)
    f = fonts[0]; lines = wrap(d, text, f, width); lh = int(f.size * gap)
    for f in fonts:
        lines = wrap(d, text, f, width); lh = int(f.size * gap)
        if not sigmaz(): break
    while sigmaz() and f.size > TABAN_BOY:
        f = f.font_variant(size=max(TABAN_BOY, f.size - 2))
        lines = wrap(d, text, f, width); lh = int(f.size * gap)
    if len(lines) * lh > max_h:
        lines = lines[:max(1, max_h // lh)]
        lines[-1] = lines[-1].rstrip() + '…'
        # 27 Aralık 2026: burada `t` yazıyordu, oysa parametrenin adı `text`.
        # Bu satır yalnız metin taban boyda bile sığmayınca koşuyor; `ozet()`
        # onu önlediği için bugüne kadar hiç koşmamıştı. Koşsaydı derleme
        # kesmek ve bildirmek yerine NameError ile çökerdi. Kusuru, paper_slide
        # testlere alınınca ortaya çıkan ilk çağrı gösterdi.
        _kesildi('ig.sar', text)
    x, y = xy
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill); y += lh
    return y - xy[1]


def tek(d, t, font, maxw, en_az=TEK_TABAN):
    """Tek satırı genişliğe sığdırır: önce küçültür, yetmezse kısaltır.

    (yazı tipi, metin) döndürür. Çizmeden önce buradan geçirilen her satır
    tuvalin dışına çıkamaz."""
    t = (t or '').strip()
    f = font
    while f.size > en_az and d.textlength(t, font=f) > maxw:
        f = f.font_variant(size=f.size - 2)
    if d.textlength(t, font=f) > maxw:
        while t and d.textlength(t + '…', font=f) > maxw:
            t = t[:-1].rstrip()
        t = (t + '…') if t else ''
        _kesildi('ig.tek', t)
    return f, t

def motif(d, y, color, h=22):
    x = 0
    while x < W + 40:
        cx = x + 20; cy = y + h // 2
        d.polygon([(cx, cy - h // 2), (cx + h // 2, cy), (cx, cy + h // 2), (cx - h // 2, cy)], outline=color, width=3)
        d.polygon([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)], fill=color)
        x += 48

def frame(p, n, total, kod=None, alt=None):
    im = Image.new('RGB', (W, H), C['paper']); d = ImageDraw.Draw(im)
    motif(d, 34, C['accent'])
    d.text((80, 96), f'BİTKİ TABANI · {kod or "BT-%03d" % p["no"]}', font=mono(28), fill=C['muted'])
    t = f'{n}/{total}'; d.text((W - 80 - d.textlength(t, font=mono(28)), 96), t, font=mono(28), fill=C['muted'])
    d.line([(80, H - 120), (W - 80, H - 120)], fill=C['rule'], width=2)
    _kalan = W - 160 - d.textlength('bitkitabani.com', font=mono(28)) - 24
    _f, _s = tek(d, alt or p['tr'], serif(34), _kalan)
    d.text((80, H - 96), _s, font=_f, fill=C['ink'])
    u = 'bitkitabani.com'; d.text((W - 80 - d.textlength(u, font=mono(28)), H - 90), u, font=mono(28), fill=C['accent'])
    return im, d

def heading(d, y, eyebrow, title, color=None):
    d.text((80, y), up(eyebrow), font=sans_b(30), fill=color or C['accent'])
    y += 52
    h = block(d, (80, y), title, [serif(76), serif(64), serif(56)], W - 160, 220, C['ink'], gap=1.12)
    return y + h + 28

def cover(p, photo, total, label):
    im = Image.new('RGB', (W, H), C['paper']); d = ImageDraw.Draw(im)
    ph_h = 900
    if photo and os.path.exists(photo):
        src = Image.open(photo).convert('RGB')
        s = max(W / src.width, ph_h / src.height); src = src.resize((int(src.width * s + 1), int(src.height * s + 1)), Image.LANCZOS)
        l = (src.width - W) // 2; t = max(0, (src.height - ph_h) // 3)
        im.paste(src.crop((l, t, l + W, t + ph_h)), (0, 0))
    else:
        d.rectangle([0, 0, W, ph_h], fill=C['sheet'])
        _f, _s = tek(d, p['la'], serif_i(60), W - 160)
        d.text((80, ph_h // 2 - 40), _s, font=_f, fill=C['muted'])
    d.rectangle([0, ph_h, W, ph_h + 10], fill=REGC.get(p['bolge'][0], C['accent']))
    lab = up(label); f = sans_b(28); tw = d.textlength(lab, font=f)
    d.rounded_rectangle([60, 56, 60 + tw + 44, 56 + 58], radius=29, fill=C['paper'])
    d.text((82, 68), lab, font=f, fill=C['accent'])
    y = ph_h + 44
    h = block(d, (80, y), p['tr'], [serif(112, 800), serif(96, 800), serif(80, 800)], W - 160, 150, C['ink'], gap=1.05)
    y += h + 18
    _f, _s = tek(d, p['la'], serif_i(46), W - 160)
    d.text((80, y), _s, font=_f, fill=C['muted']); y += 80
    x = 80
    for r in p['bolge']:
        name = R[r]; f = sans_b(28); tw = d.textlength(name, font=f)
        if x + 32 + tw > W - 80:   # satıra sığmayan rozet çizilmez
            break
        d.ellipse([x, y + 8, x + 22, y + 30], fill=REGC.get(r, C['accent'])); d.text((x + 32, y + 2), name, font=f, fill=C['ink']); x += tw + 70
    d.text((80, H - 74), 'Kaydır', font=mono(30), fill=C['accent'])
    ax = 80 + d.textlength('Kaydır', font=mono(30)) + 14; ay = H - 56
    d.line([(ax, ay), (ax + 34, ay)], fill=C['accent'], width=3); d.polygon([(ax + 34, ay - 8), (ax + 46, ay), (ax + 34, ay + 8)], fill=C['accent'])
    u = 'bitkitabani.com'; d.text((W - 80 - d.textlength(u, font=mono(28)), H - 72), u, font=mono(28), fill=C['muted'])
    return im

def slides(p, photo, label):
    T = 6; out = [cover(p, photo, T, label)]
    im, d = frame(p, 2, T)
    d.text((80, 200), up('Biliyor muydun?'), font=sans_b(30), fill=C['accent'])
    d.text((70, 230), '“', font=serif(200, 700), fill=C['rule'])
    block(d, (80, 430), p['ilginc'], [serif(74, 600), serif(66, 600), serif(58, 600), serif(50, 600), serif(44, 600)], W - 160, H - 430 - 170, C['ink'], gap=1.25)
    out.append(im)
    im, d = frame(p, 3, T); y = heading(d, 190, 'Geleneksel kullanım', 'Kim, nasıl kullanmış?')
    for where, txt in p['kul'][:2]:
        d.text((80, y), where, font=sans_b(40), fill=C['indigo']); y += 60
        y += block(d, (80, y), txt, [sans(46), sans(42), sans(38), sans(34), sans(30)], W - 160, 400, C['ink'], gap=1.4) + 40
    out.append(im)
    im, d = frame(p, 4, T); y = heading(d, 190, 'Araştırmalar ne gösteriyor', f'Kanıt: {K[p["kanit"]]}')
    n = {'klinik': 3, 'sinirli': 2, 'geleneksel': 1}.get(p['kanit'], 1)
    for i in range(3):
        d.ellipse([80 + i * 46, y, 80 + i * 46 + 30, y + 30], fill=C['ink'] if i < n else None, outline=C['ink'], width=3)
    y += 64
    block(d, (80, y), p['bilim'], [sans(50), sans(46), sans(42), sans(38), sans(35), sans(32), sans(29)], W - 160, H - 150 - y - 40, C['ink'], gap=1.42)
    out.append(im)
    im, d = frame(p, 5, T); col = C.get(p['guv'], C['orta']); y = heading(d, 190, 'Güvenlik', G[p['guv']], col)
    hh = block(d, (122, y), p['guvNot'], [sans(50), sans(46), sans(42), sans(38), sans(35), sans(32), sans(29)], W - 202, H - 190 - y, C['ink'], gap=1.42)
    d.rectangle([80, y + 6, 92, y + hh - 14], fill=col)
    out.append(im)
    im, d = frame(p, 6, T)
    y = heading(d, 230, 'Devamı sitede', 'Kaynaklarıyla birlikte tamamı')
    d.text((80, y + 10), f'bitkitabani.com/{p["id"]}', font=serif(64, 700), fill=C['accent']); y += 120
    d.text((80, y), 'Bağlantı profilde.', font=sans(40), fill=C['muted']); y += 110
    for t in ['Kaydet: sonra okumak için', 'Paylaş: bu bitkiyi seven birine', 'Takip et: her gün yeni bir bitki']:
        d.text((80, y), '◆', font=sans(34), fill=C['ochre']); d.text((130, y - 4), t, font=sans(40), fill=C['ink']); y += 72
    y += 40
    block(d, (80, y), 'Bitki Tabanı geleneksel kullanımları kültürel bir kayıt olarak anlatır ve bilimsel bilgiyi özetler. Tıbbi tavsiye değildir; bir bitkiyi tedavi amacıyla kullanmadan önce hekimine ya da eczacına danış.', [sans(30), sans(27)], W - 160, 220, C['muted'], gap=1.4)
    if p.get('foto'): d.text((80, H - 160), 'Fotoğraf: ' + p['foto'][:70], font=sans(22), fill=C['muted'])
    out.append(im)
    # Güvenlik ağı: görselsiz gönderi çıkmasın. Önce o günün başka bir slotundaki
    # görsel, o da yoksa havuzdan fotoğraflı bir bitki, en sonda site kapağı.
    _yedek = [f"https://bitkitabani.com/img/{q['id']}-960.jpg" for q in pool][:60]
    _gorselsiz = []
    for _d, _slots in out.items():
        _var = [v.get('image') for v in _slots.values() if v.get('image')]
        for _ad2, _v in _slots.items():
            if not _v.get('image'):
                _v['image'] = (_var[0] if _var else (_yedek[hash(_d + _ad2) % len(_yedek)] if _yedek
                               else 'https://bitkitabani.com/assets/logo-512.png'))
                _gorselsiz.append(f'{_d}:{_ad2}')
    if _gorselsiz: print('threads: görselsiz slot yedekle dolduruldu →', ', '.join(_gorselsiz))
    return out

TAG = {'anadolu': '#anadolu', 'asya': '#asya', 'and': '#andlar', 'amazon': '#amazon', 'kamerika': '#kuzeyamerika', 'avrupa': '#avrupa', 'afrika': '#afrika', 'okyanusya': '#okyanusya'}
def hashtag(s):
    s = s.replace('İ', 'i').replace('I', 'ı').lower()
    return '#' + re.sub(r'[^a-zçğıöşü0-9]', '', s)
def first_sentence(t):
    m = re.match(r'(.+?[.!?])(\s|$)', t.strip()); return m.group(1) if m else t
def caption(p, label):
    k = p['kul'][0]
    lines = [f'{p["tr"]} ({p["la"]})', '', p['ilginc'], '',
             f'🌿 Gelenek: {k[1]}', '', f'🔬 Bilim: {first_sentence(p["bilim"])} (Kanıt düzeyi: {K[p["kanit"]].lower()})', '',
             f'⚠️ Güvenlik: {first_sentence(p["guvNot"])}', '',
             f'Kaynaklarıyla birlikte tamamı: bitkitabani.com/{p["id"]} (bağlantı profilde)', '',
             'Tıbbi tavsiye değildir. Bir bitkiyi tedavi için kullanmadan önce hekimine ya da eczacına danış.', '',
             ' '.join([hashtag(p['tr']), '#şifalıbitkiler', '#bitkiler', '#etnobotanik', '#doğa', '#bitkiçayı', '#halkhekimliği', '#botanik'] + [TAG[r] for r in p['bolge'] if r in TAG])]
    if label.startswith('Yeni'): lines.insert(0, '🆕 Bugün Bitki Tabanı’na eklendi.\n')
    return '\n'.join(lines)[:2150]

LAUNCH = 12                               # açılışta aynı gün paylaşılan post sayısı (4 sıra)
EARLIEST = datetime.date(2026, 10, 21)    # açılışın en erken günü; kuyruktaki bitkiler buna göre yerleştirilir

def sequence(data):
    """Post sırası: n. post hangi bitki? Sabit ve tekrar üretilebilir.
    Kuyruktaki bir bitki, açılış en erken gün yapılsa bile yayın gününden önce sıraya gelmeyecek kadar geride durur."""
    P = {p['id']: p for p in data['p']}
    rel = {q[0]: datetime.date.fromisoformat(q[1]) for q in data['kuyruk']}
    allowed = lambda pid: pid in P and P[pid]['guv'] != 'yuksek' and P[pid]['yasal'] not in ('yasak', 'kisitli')
    order = IG_ORDER + [p['id'] for p in data['p'] if p['id'] not in IG_ORDER] + [q[0] for q in data['kuyruk'] if q[0] not in IG_ORDER]
    order = [x for x in dict.fromkeys(order) if allowed(x) or (x in rel and x not in P)]
    min_i = lambda x: (LAUNCH - 1 + max(0, (rel[x] - EARLIEST).days)) if x in rel else 0
    seq, pending, i = [], list(order), 0
    while pending:
        pick = next((x for x in pending if min_i(x) <= i), None) or pending[0]
        seq.append(pick); pending.remove(pick); i += 1
    # İlk iki post (zencefil, zerdeçal) eski stilde çıktı; açılışın sonunda (13. ve 14. sıra) yeni stille yeniden paylaşılır.
    return seq[:LAUNCH] + REPOST + seq[LAUNCH:]

REPOST = ['zencefil', 'zerdecal']

def posted_count():
    """Kaç post paylaşıldığını sitenin kendisinden öğren (GitHub Actions’ta çalışır).
    Öğrenilemezse None döner ve hiçbir şey üretilmez; yanlış sıradan post üretmekten iyidir."""
    if os.environ.get('IG_N'): return int(os.environ['IG_N'])   # yerelde deneme için
    try:
        import urllib.request
        with urllib.request.urlopen(urllib.request.Request(BASE + '/api/ig-durum', headers={'User-Agent': 'BitkiTabani-build'}), timeout=20) as r:
            return int(json.loads(r.read()).get('sayi') or 0)
    except Exception as e:
        print('ig: paylaşım durumu alınamadı, postlar üretilmedi:', e); return None

PAGE_CSS = 'body{margin:0;padding:16px;background:#F1EADD;color:#1C2140;font-family:system-ui,sans-serif;max-width:1180px;margin:auto}h1{font-family:Georgia,serif}.post{background:#FBF6EC;border:1px solid #DCCFBA;border-radius:12px;padding:16px;margin:0 0 24px}.when{color:#5D5866;margin-top:0}.strip{display:flex;gap:8px;overflow-x:auto;padding-bottom:8px}.strip img{width:216px;height:auto;border-radius:6px;display:block}textarea{width:100%;font:inherit;margin:12px 0 8px;border:1px solid #DCCFBA;border-radius:8px;padding:8px;background:#fff;color:inherit}button{font:inherit;padding:8px 14px;border-radius:8px;border:1px solid #A3271B;background:#A3271B;color:#fff}@media (prefers-color-scheme:dark){body{background:#15131E;color:#F0E7D8}.post{background:#1E1A29;border-color:#3A3247}textarea{background:#15131E}}'

PAUSED = False   # True yapılırsa post dosyası üretilmez ve worker paylaşamaz

def _editoryal_bindir(plan, data):
    """Elle yazılan gönderiler: belirtilen günde belirtilen yuvanın metnini değiştirir.
    Otomasyon olduğu gibi kalır; editoryal kaydı olmayan günlere dokunulmaz.
    `fb` alanı Facebook'a giden tam metni taşır (Threads 495 karakterle sınırlı)."""
    try:
        sys.path.insert(0, ROOT)
        from editoryal import EDITORYAL
    except Exception as ex:
        print('ig: editoryal kuyruk okunamadı:', str(ex)[:100]); return
    P = {q['id']: q for q in data['p']}
    n = 0
    for e in EDITORYAL:
        gun = e.get('yayin')
        if gun not in plan: continue          # yalnızca planın kapsadığı günler
        yuva = e.get('yuva') or 'ogle'
        q = P.get(e.get('bitki') or '')
        gorsel = e.get('gorsel') or (f'https://bitkitabani.com/img/{q["id"]}-960.jpg' if q and q.get('img') else None)
        plan[gun][yuva] = dict(text=(e.get('threads') or e['metin'])[:495], image=gorsel, fb=e['metin'], editoryal=True)
        n += 1
    if n: print('ig: %d editoryal gönderi plana bindirildi' % n)

def threads_plan(data, day, days=4):
    """Threads için günde iki ek metin: sabah 'Biliyor muydunuz?', öğleden sonra rehber/tarif/karşılaştırma."""
    sys.path.insert(0, ROOT)
    from rehber import KONULAR
    from tarif import TARIFLER
    from karsilastirma import KARS
    P = {p['id']: p for p in data['p']}
    img = lambda i: f'https://bitkitabani.com/img/{i}-960.jpg' if i in P and P[i]['img'] else None
    pool = sorted([p for p in data['p'] if p['guv'] != 'yuksek' and not p['yasal'] and p['img'] and len(p['ilginc']) < 330], key=lambda p: p['no'])
    extra = []
    for k in KONULAR:
        ids = [x for x, _ in k['bitkiler'] if x in P]
        if len(ids) >= 2: extra.append(dict(text=f"{k['baslik']}\n\n{k['ozet']}\n\nRehberin tamamı: bitkitabani.com/rehber/{k['slug']}/", image=img(ids[0])))
    for t in TARIFLER:
        if t['bitki'] in P: extra.append(dict(text=f"{t['ad']} nasıl yapılır? ☕\n\n{t['kisa']}\n\nÖlçüler, demleme süresi ve kimlerin dikkat etmesi gerektiği: bitkitabani.com/tarif/{t['slug']}/", image=img(t['bitki'])))
    for c in KARS:
        if c['a'] in P and c['b'] in P: extra.append(dict(text=f"{c['baslik']}\n\n{c['sonuc']}\n\nKarşılaştırmanın tamamı: bitkitabani.com/karsilastirma/{c['a']}-ve-{c['b']}/", image=img(c['a'])))
    try:
        from motifler import MOTIFLER
        for mo in MOTIFLER:
            bt = [x for x, _ in mo['bitkiler'] if x in P]
            # Görsel motifin kendi çizimi: bağlantılı bitki olmayan motiflerde (bukağı gibi)
            # gönderi görselsiz çıkıyordu.
            _mi = os.path.join(ROOT, 'img', 'motif', mo['slug'] + '.png')
            _mu = f"https://bitkitabani.com/img/motif/{mo['slug']}.png" if os.path.exists(_mi) else (img(bt[0]) if bt else None)
            extra.append(dict(text=f"Bir sembol: {mo['ad']} · {mo['bolge']}\n\n{mo['kisa']}" + (f"\n\nBağlantılı bitki: {P[bt[0]]['tr']}" if bt else '') + f"\n\nAnlamı ve kaynakları: bitkitabani.com/semboller/{mo['slug']}/", image=_mu))
    except Exception as ex: print('semboller threads:', ex)
    # rehber, tarif ve karşılaştırmalar karışık sırayla gelsin
    extra = [x for i, x in sorted(enumerate(extra), key=lambda t: (t[0] * 7) % max(1, len(extra)))]
    out = {}
    for d in range(days):
        dd = day + datetime.timedelta(days=d); k = dd.toordinal()
        p = pool[(k * 37) % len(pool)]
        fact = f"Biliyor muydunuz? 🌿\n\n{p['ilginc']}\n\n{p['tr']} ({p['la']}) hakkında daha fazlası: bitkitabani.com/{p['id']}/"
        out[dd.isoformat()] = {'sabah': dict(text=fact[:495], image=img(p['id'])), 'ogle': dict(text=extra[k % len(extra)]['text'][:495], image=extra[k % len(extra)]['image'])}
        def _adl(q): return [x.strip() for x in re.sub(r'\([^)]*\)', '', q.get('yoresel') or '').split(',') if x.strip() and x.strip().lower() != q['tr'].lower()]
        try:
            from takvim import OLAYLAR
            ol = next((o for o in OLAYLAR if o['tarih'] == dd.strftime('%m-%d') or (o['tarih'] == dd.strftime('%m') and dd.day == 1)), None)
            if ol:
                bt = [x for x in ol['bitkiler'] if x in P]
                metin = re.sub(r'\s*\[\d+\]', '', ol['metin'])
                out[dd.isoformat()]['sabah'] = dict(text=(f"Bugün {ol['ad']} 🌿\n\n{metin}" + (f"\n\nMevsimin bitkileri: {', '.join(P[x]['tr'] for x in bt)}." if bt else '') + "\n\nTakvim: bitkitabani.com/takvim/")[:495], image=img(bt[0]) if bt else None)
        except Exception as ex: print('takvim threads:', ex)
        yor = [q for q in pool if 'anadolu' in q['bolge'] and len(_adl(q)) >= 2]
        if yor:
            q = yor[(k * 13) % len(yor)]
            adlar = ', '.join(_adl(q)[:5])
            out[dd.isoformat()]['ad'] = dict(text=f"Sizin yörenizde buna ne denir? 🌿\n\n{q['tr']} ({q['la']}) Anadolu’da farklı adlarla anılıyor: {adlar}.\n\nAynı bitki, altı yörede altı ad. Hepsi kayıtta: bitkitabani.com/{q['id']}/"[:495], image=img(q['id']), bitki=q['id'])
        try:   # 21:30: kaynaklı halk hekimliği kaydı (eski tek satırlık "…sever misiniz?" soruları etkileşim getirmediği için kaldırıldı)
            from halk import HALK, post_metni, _SLUG
            _H = [x for x in HALK if x.get('post')]
            h = _H[(k * 7) % len(_H)]
            _kp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'img', 'hikaye', _SLUG.get(id(h), '') + '.jpg')
            _ki = f"https://bitkitabani.com/img/hikaye/{_SLUG[id(h)]}.jpg" if id(h) in _SLUG and os.path.exists(_kp) else (img(h['bitki']) if h.get('bitki') else None)
            out[dd.isoformat()]['soru'] = dict(text=post_metni(h)[:495], image=_ki)
        except Exception as ex: print('halk threads:', ex)
        try:
            from kavramlar import KAVRAMLAR
            kv = next((x for x in KAVRAMLAR if x['yayin'] == dd.isoformat() and x['bitki'] in P), None)
            if not kv:
                # Kavram kuyruğunda boş gün var (18, 20, 22–25 Kasım gibi): sabah slotu
                # sessiz kalmasın diye dönen havuzdan farklı bir metin konur.
                # Kavram uydurulmaz; yalnız var olan içerik gösterilir.
                _alt = extra[(k * 23 + 11) % len(extra)]
                if _alt['text'] != out[dd.isoformat()].get('ogle', {}).get('text'):
                    out[dd.isoformat()]['kavram'] = dict(text=_alt['text'][:495], image=_alt['image'])
            if kv:
                kb = P[kv['bitki']]
                out[dd.isoformat()]['kavram'] = dict(text=(f"Günün kavramı: {kv['ad']} ✦\n\n{kv['kisa']}\n\nGünün bitkisi: {kb['tr']} ({kb['la']})\n\nKaynaklarıyla: bitkitabani.com/kavram/{kv['slug']}/")[:495], image=img(kb['id']))
        except Exception as ex: print('kavram threads:', ex)
    return out

AYDA = ['Ocak’ta', 'Şubat’ta', 'Mart’ta', 'Nisan’da', 'Mayıs’ta', 'Haziran’da', 'Temmuz’da', 'Ağustos’ta', 'Eylül’de', 'Ekim’de', 'Kasım’da', 'Aralık’ta']
def aylik(data, day, out_root):
    """Ayın ilk günü Instagram ve Threads için 'Bu ay doğada' postu (toplama takvimine yönlendirir)."""
    m = day.month; ids = data.get('takvim', {}).get(str(m)) or data.get('takvim', {}).get(m) or []
    P = {p['id']: p for p in data['p']}
    ps = [P[i] for i in ids if i in P][:10]
    if len(ps) < 3: return
    im = Image.new('RGB', (W, H), C['paper']); d = ImageDraw.Draw(im)
    motif(d, 34, C['accent'])
    d.text((80, 96), 'BİTKİ TABANI · TOPLAMA TAKVİMİ', font=mono(28), fill=C['muted'])
    y = heading(d, 170, 'Bu ay doğada', f'{AYDA[m-1]} hangi şifalı bitkiler toplanır?')
    d.text((80, y), 'Anadolu’da bu ay toplama mevsimi olan bitkiler:', font=sans(36), fill=C['muted']); y += 80
    col = (W - 160) // 2
    for i, p in enumerate(ps):
        x = 80 + (i % 2) * col; yy = y + (i // 2) * 112
        d.text((x, yy), p['tr'], font=serif(44), fill=C['ink'])
        d.text((x, yy + 50), p['la'][:26], font=serif_i(28), fill=C['muted'])
    d.line([(80, H - 120), (W - 80, H - 120)], fill=C['rule'], width=2)
    d.text((80, H - 96), 'Ay ay bütün takvim', font=serif(34), fill=C['ink'])
    u = 'bitkitabani.com/toplama-takvimi'; d.text((W - 80 - d.textlength(u, font=mono(28)), H - 90), u, font=mono(28), fill=C['accent'])
    os.makedirs(os.path.join(out_root, 'aylik'), exist_ok=True)
    key = day.strftime('%Y-%m')
    im.save(os.path.join(out_root, 'aylik', key + '.jpg'), quality=90)
    names = ', '.join(p['tr'] for p in ps)
    cap = (f'{AYDA[m-1]} doğada neler var? 🌿\n\nAnadolu’da bu ay toplama mevsimi olan şifalı bitkiler: {names}.\n\n'
           'Toplarken yalnızca kesin tanıdığınız bitkileri, yol kenarından ve ilaçlanmış alanlardan uzakta toplayın; bitkinin tamamını değil, bir kısmını alın ki yeniden büyüyebilsin.\n\n'
           'Kaydedin, ay boyunca lazım olur. 🔖\n\nAy ay bütün takvim: bitkitabani.com/toplama-takvimi (bağlantı profilde)\n\n'
           '#şifalıbitkiler #toplamatakvimi #doğa #etnobotanik #bitkiçayı')
    th = f'{AYDA[m-1]} doğada neler var? 🌿\n\nAnadolu’da bu ay toplama mevsimi olan şifalı bitkiler: {names}.\n\nAy ay bütün takvim: bitkitabani.com/toplama-takvimi/'
    json.dump({'ay': key, 'image': f'{BASE}/ig/aylik/{key}.jpg', 'caption': cap, 'threads': th[:495],
               'alt': f'{AYDA[m-1]} toplanan şifalı bitkilerin listesi: {names}.'}, open(os.path.join(out_root, 'aylik.json'), 'w', encoding='utf-8'), ensure_ascii=False)

def motif_slide(p, mo, anlam, bag, n=2, total=2):
    """Sembol gönderisinin metin slaytı.

    İki şeyi düzeltir (21 Kasım 2026):
      * Kimlik: sembolün bağlantılı bitkisi yoksa eskiden katalogdaki ilk bitkinin adı ve
        numarası basılıyordu (Lale slaytında 'Üzerlik' / BT-001). Artık slayt 1 ile aynı
        kimliği taşır: 'SEMBOL' ve 'Semboller'.
      * Kırpma: metin sabit 420 karakterde, cümlenin hatta kelimenin ortasında kesiliyordu.
        Artık cümle sonunda biter ve kutuya SIĞDIĞI ölçülerek seçilir; en küçük puntoda bile
        sığmayan metin kısaltılır (eskiden taşıyordu).
    """
    fonts = [sans(62), sans(56), sans(50), sans(44), sans(38)]
    im, d = frame(p, n, total, 'SEMBOL', 'Semboller')
    y = heading(d, 190, 'Ne anlatır?', mo['ad'])
    ust, kutu_h, tavan = y + 20, H - y - 230, H - 230
    olcu = ImageDraw.Draw(Image.new('RGB', (W, H), C['paper']))
    govde = None
    for lim in (640, 560, 500, 440, 380, 320, 260, 200):
        aday = _kirp(anlam, lim) + _kirp(bag, 200)
        if ust + block(olcu, (80, ust), aday, fonts, W - 160, kutu_h, C['ink'], gap=1.34) <= tavan:
            govde = aday; break
    block(d, (80, ust), govde or (_kirp(anlam, 200) + _kirp(bag, 120)), fonts, W - 160, kutu_h, C['ink'], gap=1.34)
    return im

def motif_image(mo, seed=None):
    """Sembol paylaşım görseli (1080x1350): el çizimi görünümlü tek renk motif, ad ve kısa anlam."""
    import random
    r = random.Random(seed or mo['slug'])
    im = Image.new('RGB', (W, H), C['sheet']); d = ImageDraw.Draw(im)
    S, ox, oy = 7.0, (W - 700) // 2, 150
    def P(x, y): return (ox + x * S, oy + y * S)
    def wob(pts, amp):
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 3))
            for k in range(n):
                t = k / n; out.append((x0 + (x1 - x0) * t + r.uniform(-amp, amp), y0 + (y1 - y0) * t + r.uniform(-amp, amp)))
        out.append(pts[-1]); return out
    for p in mo.get('dolu', []): d.polygon([P(*q) for q in wob(p, .4)], fill=C['ink'])
    for p in mo['cizim']:
        q = [P(*x) for x in wob(p, .5)]
        d.line(q, fill=C['ink'], width=22, joint='curve')
        for x, y in (q[0], q[-1]): d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=C['ink'])
    for p in mo['cizim']: d.line([P(*x) for x in wob(p, .9)], fill=C['ink'], width=6)
    d.text((80, 900), up(mo['bolge']), font=mono(28), fill=C['muted'])
    _f, _s = tek(d, mo['ad'], serif(96), W - 160, en_az=56)
    d.text((80, 945), _s, font=_f, fill=C['ink'])
    block(d, (80, 1070), mo['kisa'], [sans(44), sans(40), sans(36)], W - 160, 150, C['ink'])
    d.line([(80, H - 110), (W - 80, H - 110)], fill=C['rule'], width=2)
    d.text((80, H - 86), 'Semboller', font=serif(34), fill=C['ink'])
    u = 'bitkitabani.com'; d.text((W - 80 - d.textlength(u, font=mono(28)), H - 80), u, font=mono(28), fill=C['accent'])
    return im

ONE_CIKAN = ['anadolu-nazara-karsi-tutsulenen-uzerligin-tohumlarinda', 'kuyumcularin-kirat-keciboynuzundan-gelir', 'hakkari-nin-guneyindeki-sanidar-magarasinda-yaklasik',
             'orta-cag-salgin-donemlerinde-hekimler-yuzlerine', 'peru-amazonu-nda-sifaci-olmak-isteyen', 'avrupa-turk-kirmizisi-edirne-kirmizisi-diye']
def _kirp(t, lim):
    """Metni cümle ortasında kesmez: sınırdan önceki son cümle sonunda bitirir."""
    t = t.strip()
    if len(t) <= lim: return t
    kes = t[:lim]
    son = max(kes.rfind('. '), kes.rfind('.\n'), kes.rfind('! '), kes.rfind('? '), kes.rfind('.”'))
    if son > lim * 0.45: return kes[:son + 1].rstrip()
    return kes.rsplit(' ', 1)[0].rstrip(' ,;:·—-') + '…'

def _threads_fit(t, lim=478):
    """Threads 500 karakter sınırı (worker sona '#şifalıbitkiler' ekler): bağlantıyı kesmeden kısaltır."""
    if len(t) <= lim: return t
    paras = t.split('\n\n')
    drop = lambda x: x.startswith(('Siz ', 'Bu iddiayı', 'Sizin ', 'Bir halk kaydıdır', 'Bilgilendirme', 'Toplarken'))
    while len('\n\n'.join(paras)) > lim and any(drop(x) for x in paras):
        paras.remove(next(x for x in paras if drop(x)))
    while len('\n\n'.join(paras)) > lim:
        i = max(range(len(paras)), key=lambda k: 0 if 'bitkitabani.com' in paras[k] else len(paras[k]))
        cut = len('\n\n'.join(paras)) - lim + 1
        paras[i] = _kirp(paras[i], max(20, len(paras[i]) - cut))
    return '\n\n'.join(paras)

def _reel_elde_var(n, pid, yayimlanacak, od):
    """igmedia klonundaki hazır Reels'i kullanır; uygunsa od'ye kopyalar, True döner.

    Uygun sayılması için: video ve ses kaydı duruyor, kayıttaki bitki bu postunki ile aynı,
    ve yayımlanacak post ise sesin cümle başına istekle üretilmiş olması (yontem='cumle').
    """
    kok = os.environ.get('ESKI_MEDYA')
    if not kok: return False
    kaynak = os.path.join(kok, 'p', str(n))
    vid, kyt = os.path.join(kaynak, 'reel.mp4'), os.path.join(kaynak, 'reel.ses.json')
    if not (os.path.exists(vid) and os.path.exists(kyt)): return False
    try:
        with open(kyt, encoding='utf-8') as f: k = json.load(f)
    except Exception:
        return False
    if k.get('slug') != pid: return False                      # kuyruk kaymışsa yanlış video
    if yayimlanacak and k.get('yontem') != 'cumle': return False
    for ad in os.listdir(kaynak):
        if ad.startswith('reel.'):
            shutil.copy2(os.path.join(kaynak, ad), os.path.join(od, ad))
    return True


def paper_slide(p, eyebrow, title, body, n, total, kod=None, alt=None):
    """Metin slaytı: başlık + alana göre bütçelenmiş gövde.

    27 Aralık 2026 — neden `ek_postlar`ın içinden buraya taşındı: PR #97'de
    Sosyal hattı, bu işlevin `ek_postlar` içinde iç içe tanımlı olduğunu ve
    görsel testlerin hiçbirinin onu çağırmadığını buldu. Yani silinen bir
    `ozet()` çağrısı sessizce üretime gidebilirdi: `tasma_testi` ve
    `okunabilirlik` "temiz" der, üretim taşan bir slayt basardı.

    Testin "temiz" demeye yetkili olması için, testin çağırdığı yol ile
    üretimin koştuğu yolun AYNI olması gerekiyor. İşlev modül düzeyine
    alındı ve `tasma_testi.bicimler_ig()` listesine eklendi; kapanışta
    hiçbir yerel değişkene bağlı değildi (frame, heading, ozet,
    alan_butcesi, block, sans, W, H, C — hepsi zaten modül düzeyinde),
    bu yüzden taşıma davranışı değiştirmiyor.
    """
    im, d = frame(p, n, total, kod, alt)
    y = heading(d, 190, eyebrow, title)
    # Kaynak alanları (guvNot ortanca 463, en uzunu 2825 karakter) olduğu gibi
    # basılınca 18 puntoda 31 satırlık duvar çıkıyordu. Gövde alana göre bütçelenir.
    body = ozet(body, alan_butcesi(d, sans(38), W - 160, H - y - 230, 1.34),
                'Tamamı kaynaklarıyla sitede.')
    block(d, (80, y + 20), body, [sans(62), sans(56), sans(50), sans(44), sans(38)], W - 160, H - y - 230, C['ink'], gap=1.34)
    return im


def ek_postlar(data, day, out_root, days=7):
    """Haftalık ek postlar (Instagram + Threads, öğlen): Pazartesi 'Doğru mu, efsane mi?', Çarşamba 'Bunu karıştırmayın', Perşembe 'Hangisi?' (karşılaştırma), Cuma 'Bu hangi bitki?'."""
    import ig2, icerik_kapagi as kapak
    P = {p['id']: p for p in data['p']}
    ok = lambda p: p['img'] and p['guv'] != 'yuksek' and not p['yasal']
    claims = [(pid, c) for pid in sorted(data.get('derin', {})) if pid in P and ok(P[pid]) for c in data['derin'][pid]]
    kar = [(pid, t) for pid, t in sorted(data.get('karisma', {}).items()) if pid in P and ok(P[pid]) and re.search(r'karıştırıl|karıştırma|ile karış|sanıl|diye satıl', t) and not re.search(r'zor karış|karışmaz|karıştırılmaz', t)]
    pop = {x: i for i, x in enumerate(IG_ORDER)}
    kar.sort(key=lambda x: pop.get(x[0], 999))
    quiz = [p for p in sorted(data['p'], key=lambda p: (pop.get(p['id'], 999), p['no'])) if ok(p)]
    try:   # perşembe: iki bitkiyi karşılaştıran post. Sayfası olmayan çift kullanılmaz.
        sys.path.insert(0, ROOT); from karsilastirma import KARS
        kars = [k for k in KARS if k['a'] in P and k['b'] in P and ok(P[k['a']]) and ok(P[k['b']])]
        kars.sort(key=lambda k: min(pop.get(k['a'], 999), pop.get(k['b'], 999)))
    except Exception: kars = []
    try:   # yöre postu: bir saha çalışmasında kaydedilen bitkiler, yöresel adı ve kullanımıyla
        sys.path.insert(0, ROOT); import yore as _yore
        _d = _yore.DETAY
        yoreler = []
        for c in _yore.CALISMALAR:
            kalem = [(pid, _d[c['id'] + ':' + pid]) for _, pid in ((x[0], x[1]) for x in _yore.KAYIT)
                     if _ == c['id'] and pid in P and ok(P[pid]) and (c['id'] + ':' + pid) in _d]
            kalem = [(pid, x) for pid, x in kalem if x.get('kul')]
            if len(kalem) >= 3: yoreler.append((c, kalem[:5]))
    except Exception: yoreler = []
    _etk = re.compile(r'etkileş|kan sulandır|varfarin|antikoagül|antidepresan|MAO|ilaçlarla|ilacıyla|tansiyon ilac|şeker ilac|tiroit ilac|doğum kontrol', re.I)
    # İlaç etkileşimi: GSC'nin baskın "zararları" kalıbı (anahtar-kelime-stratejisi, Bulgu D).
    # Metin kayıttan aynen alınır; kısaltılıp anlamı değiştirilmez.
    _yok = re.compile(r'etkileşim(i| verisi)? (bilinmiyor|yok)|bilinen bir .{0,40}etkileşim.{0,20}yok', re.I)
    etkiler = [p_ for p_ in sorted(data['p'], key=lambda x: (pop.get(x['id'], 999), x['no']))
               if ok(p_) and _etk.search(p_.get('guvNot') or '') and not _yok.search(p_.get('guvNot') or '')]
    imgp = lambda pid: os.path.join(ROOT, 'img', f'{pid}-960.jpg')
    def photo_slide(pid, eyebrow, title, sub=None):
        im = ig2.photo(imgp(pid), W, H) or Image.new('RGB', (W, H), C['ink'])
        im = ig2.shade(im, 0.08, 0.88); d = ImageDraw.Draw(im)
        _f, _s = tek(d, up(eyebrow), sans_b(38), W - 2 * ig2.PAD, en_az=26)
        d.text((ig2.PAD, 700), _s, font=_f, fill=(240, 226, 196))
        y = 760 + ig2.wrap_block(d, (ig2.PAD, 760), title, [serif(96, 800), serif(84, 800), serif(72, 800), serif(62, 800)], W - 2 * ig2.PAD, 420, (255, 255, 255), gap=1.06)
        if sub: ig2.wrap_block(d, (ig2.PAD, min(y + 24, H - 250)), sub, [sans(46), sans(40), sans(36)], W - 2 * ig2.PAD, 160, (236, 230, 218))
        d.text((ig2.PAD, H - 92), 'bitkitabani', font=serif(34, 700), fill=(236, 230, 218))
        return im
    def cta_slide(p, n, total):
        return paper_slide(p, 'Devamı sitede', f'{p["tr"]} hakkında bilmeniz gerekenler', f'Bilimin söyledikleri, kimlerin dikkat etmesi gerektiği, ilaç etkileşimleri ve kaynaklar: bitkitabani.com/{p["id"]}\n\nKaydedin, lazım olunca bulun. 🔖', n, total)
    ILAC_SINIF = [('kan sulandırıcı', r'kan sulandır|varfarin|antikoagül'), ('antidepresan', r'antidepresan|MAO inhibitör|MAO'),
                  ('tansiyon ilacı', r'tansiyon ilac'), ('şeker ilacı', r'şeker ilac|diyabet ilac'), ('tiroit ilacı', r'tiroit ilac'),
                  ('doğum kontrol hapı', r'doğum kontrol'), ('sakinleştirici', r'uyku ilac|sakinleştirici|yatıştırıcı ilac'),
                  ('kalp ilacı', r'kalp ilac'), ('organ nakli ilacı', r'organ nakli')]
    def ilac_siniflari(metin):
        return [ad for ad, kal in ILAC_SINIF if re.search(kal, metin, re.I)]
    def uyari_slide(p, siniflar):
        """İlaç etkileşimi kapağı — onaylı format tools/icerik_kapagi.py'de (Eda, 2 Aralık)."""
        return kapak.ilac_etkilesimi(p['id'], f'{p["tr"]} ve ilaçlar', siniflar)

    def _uyari_slide_eski(p, siniflar):
        """Önceki hâli; icerik_kapagi.py devreye girdiği için kullanılmıyor."""
        KIR, KREM = C['yuksek'], (247, 238, 232)
        ph = ig2.photo(imgp(p['id']), W, H)
        if ph:
            g = ph.convert('L').point(lambda v: 40 + v * 0.62)   # kontrastı kıs, duotona hazırla
            im = Image.merge('RGB', (g.point(lambda v: min(255, int(38 + v * 0.74))),
                                     g.point(lambda v: int(v * 0.30)),
                                     g.point(lambda v: int(v * 0.26))))
            im = Image.blend(im, Image.new('RGB', (W, H), KIR), 0.42)
        else:
            im = Image.new('RGB', (W, H), KIR)
        perde = Image.new('L', (1, H))
        for y in range(H):
            perde.putpixel((0, y), int(255 * (0.18 + 0.60 * (y / H) ** 1.2)))
        im.paste(Image.new('RGB', (W, H), (96, 16, 12)), (0, 0), perde.resize((W, H)))
        d = ImageDraw.Draw(im)
        d.text((80, 92), 'BİTKİ TABANI · İLAÇ ETKİLEŞİMİ', font=mono(28), fill=(255, 214, 204))
        # uyarı baklavası, F13 ve R04'teki motif diliyle
        bx, by, r = 112, 196, 42
        d.polygon([(bx, by - r), (bx + r, by), (bx, by + r), (bx - r, by)], outline=KREM, width=3)
        d.text((bx - d.textlength('!', font=serif(44, 800)) / 2, by - 30), '!', font=serif(44, 800), fill=KREM)
        d.text((176, by - 20), up('Sürekli ilaç kullanıyorsanız'), font=sans_b(32), fill=(255, 226, 218))
        y = 300 + ig2.wrap_block(d, (80, 300), f'{p["tr"]} ve ilaçlar', [serif(92, 800), serif(80, 800), serif(68, 800)],
                                 W - 160, 240, (255, 255, 255), gap=1.05)
        sin = siniflar[:5] or ['hekime danışılması gereken durumlar var']
        ty = max(y + 50, H - 150 - len(sin) * 88 - 60)
        d.text((80, ty), up('Dikkat gereken ilaçlar'), font=sans_b(30), fill=(255, 214, 204)); ty += 52
        for ad in sin:
            d.line([(80, ty + 42), (116, ty + 42)], fill=KREM, width=3)
            d.text((136, ty + 14), ad, font=sans(42), fill=(255, 248, 244))
            ty += 88
        d.text((80, H - 92), 'Hekiminize ya da eczacınıza danışın', font=serif(32), fill=(255, 226, 218))
        u = 'bitkitabani.com'
        d.text((W - 80 - d.textlength(u, font=mono(28)), H - 88), u, font=mono(28), fill=(255, 214, 204))
        return im
    _BOL_AD = {'and': 'And dağları, Güney Amerika', 'amazon': 'Amazon havzası',
               'asya': 'Asya', 'anadolu': 'Anadolu', 'avrupa': 'Avrupa',
               'kamerika': 'Kuzey Amerika', 'afrika': 'Afrika'}

    def _taninmayanlar():
        """veri/taninmiyor.txt — elle yazılmış id listesi.

        Önce çıkarımla yapılmaya çalışıldı ve üç ölçü de yanlış liste verdi:
        `bolge` zencefil ve tarçını "tanınmıyor" saydı; `kul` etiketi buğday,
        dereotu ve antep fıstığını (75 bitki); metin süzgeci eklenince yulaf
        ve yıldız anason hâlâ içerdeydi. "Bu bitki Türkiye'de tanınır mı?"
        sorusunun cevabı kayıtta hiçbir alanda yok — kültürel bilgi bu.

        Dosyanın başında hangi bitkinin neden dışarıda bırakıldığı yazılı.

        Liste TANINIRLIK ölçer, "Türkiye'de bulunur mu" sorusunu DEĞİL. İkisi
        aynı şey değil: fitolakka ve kaliforniyahaşhaşı Türkiye'de yabani
        yetişiyor, Türkçe adları ve Türkçe literatürde kayıtları var — ikisi de
        13 Aralık'ta listeden çıkarıldı.
        """
        yol = os.path.join(ROOT, 'veri', 'taninmiyor.txt')
        if not os.path.exists(yol):
            return set()
        return {s.strip() for s in open(yol, encoding='utf-8')
                if s.strip() and not s.lstrip().startswith('#')}

    _TANINMIYOR = _taninmayanlar()

    def nedir_slide(pid):
        """Tanınmayan bitki için 'nedir' sayfası.

        Karşılaştırma gönderisi "hangisi ne zaman işe yarar" diye başlıyordu;
        okuyan ikisini de tanımıyorsa o soru boşa gidiyor. Önce ne olduğu
        söyleniyor. Metin kayıttan aynen alınır.
        """
        q = P[pid]
        tmz = lambda x: re.sub(r'\s*\[\d+\]', '', str(x or '')).strip()
        nerede = ', '.join(_BOL_AD.get(b, b) for b in (q.get('bolge') or [])) or ''
        kul = q['kul'][0][1] if q.get('kul') else ''
        ilk = re.split(r'(?<=[.!?])\s+', tmz(kul))[0] if kul else ''
        return kapak.nedir(pid, q['tr'], q['la'], tmz(q.get('fam')).split(' ')[0],
                           nerede, ilk, guv=q.get('guv'), yasal=q.get('yasal'))

    def duo_slide(pa, pb, title, sub=None):
        """Karşılaştırma kapağı — onaylı format tools/icerik_kapagi.py'de (Eda, 2 Aralık)."""
        return kapak.karsilastirma(pa, pb, P[pa]['tr'], P[pb]['tr'], title, sub or '')

    def _duo_slide_eski(pa, pb, title, sub=None):
        """Önceki hâli; icerik_kapagi.py devreye girdiği için kullanılmıyor.
        İki bitki yan yana, tam taşan fotoğraf; aralarında ince krem çizgi.
        Degrade aşağı doğru koyulaşıyor, metnin durduğu alt üçte bir ayrıca
        perdeleniyor — okunabilirlik oradan geliyor, renk bloğundan değil."""
        yari = W // 2
        im = Image.new('RGB', (W, H), C['ink'])
        for k, pid in enumerate((pa, pb)):
            ph = ig2.photo(imgp(pid), yari, H)
            if ph: im.paste(ph, (k * yari, 0))
        im = ig2.shade(im, 0.10, 0.62)
        # alt üçte bir: metnin oturduğu yer, ayrıca koyultuluyor
        perde = Image.new('L', (1, H))
        for y in range(H):
            t = max(0.0, (y - H * 0.34) / (H * 0.66))
            perde.putpixel((0, y), int(255 * 0.88 * t ** 1.05))
        im.paste(Image.new('RGB', (W, H), (10, 14, 12)), (0, 0), perde.resize((W, H)))
        d = ImageDraw.Draw(im)
        d.line([(yari, 0), (yari, H)], fill=(236, 230, 218, 90), width=2)
        for k, pid in enumerate((pa, pb)):   # adlar çizginin iki yanında, aynı hizada
            t = up(P[pid]['tr']); f = sans_b(38)
            w = d.textlength(t, font=f)
            cx = yari // 2 + k * yari
            d.text((min(max(cx - w / 2, 40 + k * yari), (k + 1) * yari - w - 40), int(H * 0.645)), t,
                   font=f, fill=(240, 226, 196))
        yb = int(H * 0.70)
        y = yb + ig2.wrap_block(d, (80, yb), title, [serif(84, 800), serif(74, 800), serif(64, 800)],
                                W - 160, 280, (255, 255, 255), gap=1.06)
        if sub: ig2.wrap_block(d, (80, min(y + 16, H - 190)), sub, [sans(40), sans(36)], W - 160, 110, (232, 226, 214))
        d.text((80, H - 92), 'bitkitabani', font=serif(34, 700), fill=(236, 230, 218))
        return im
    try:
        sys.path.insert(0, ROOT); import halk as _halk
        _H = {h['slug']: h for h in _halk.hikayeler() if (h.get('gorsel') or h.get('bitki')) and os.path.exists(imgp(h.get('gorsel') or h.get('bitki')))}
        _one = [x for x in ONE_CIKAN if x in _H]
        hik = [_H[x] for x in _one] + [h for x, h in reversed(list(_H.items())) if x not in _one]
    except Exception: hik = []
    out = {}
    for dd in (day + datetime.timedelta(days=i) for i in range(days)):
        wd, wk = dd.weekday(), dd.isocalendar()[1] + dd.year * 53
        if wd == 0 and claims:
            pid, (iddia, k, note) = claims[(wk * 7) % len(claims)]; p = P[pid]; tur = 'efsane'
            verdict = data['kanad'].get(k, k)
            # Başlık söylemi tekrar etmez: iddia kutuda duruyor, başlık ona işaret eder.
            ims = [kapak.efsane(pid, f'{p["tr"]}: bu doğru mu?',
                                iddia, ig2.sentences(note)[0] if note else verdict,
                                f'Kanıt düzeyi: {verdict.lower()}. Hekiminize ya da eczacınıza danışın.'),
                   paper_slide(p, 'Araştırmalar ne gösteriyor', verdict, f'İddia: “{iddia}”\n\n{note}', 2, 3), cta_slide(p, 3, 3)]
            cap = (f'“{p["tr"]}: {iddia[0].lower() + iddia[1:]}.” Doğru mu, efsane mi? 🤔\n\nBilimin cevabı: {verdict.lower()}. {note}\n\n'
                   f'Kaydedin, bir dahakine elinizin altında olsun. 🔖\n\nKaynaklarıyla birlikte tamamı: bitkitabani.com/{pid} (bağlantı profilde)\n\nBilgilendirme amaçlıdır; tıbbi tavsiye yerine geçmez.\n\n#doğrumuefsanemi #şifalıbitkiler #{re.sub(r"[^a-zçğıöşü]", "", p["tr"].lower())} #bilim')
        elif wd == 2 and kar:
            pid, t = kar[wk % min(len(kar), 40)]; p = P[pid]; tur = 'karisma'
            ims = [photo_slide(pid, 'Bunu karıştırmayın', p['tr'], f'{p["la"]} · Nasıl ayırt edilir? Kaydırın. 👉'),
                   paper_slide(p, 'Karıştırma riski', f'{p["tr"]} nasıl tanınır?', t, 2, 3), cta_slide(p, 3, 3)]
            cap = (f'{p["tr"]}: bunu karıştırmayın! ⚠️\n\n{t}\n\nToplarken ya da satın alırken Latince adına ({p["la"]}) bakmak en güvenli yoldur.\n\n'
                   f'Toplamaya ya da almaya giderken kaydedip yanınızda götürün. 🔖\n\nTamamı: bitkitabani.com/{pid} (bağlantı profilde)\n\n#karıştırmayın #şifalıbitkiler #{re.sub(r"[^a-zçğıöşü]", "", p["tr"].lower())} #doğa')
        elif wd == 3 and etkiler:
            p = etkiler[(wk * 3) % len(etkiler)]; pid = p['id']; tur = 'etkilesim'
            not_ = re.sub(r'\s+', ' ', p['guvNot']).strip()
            _sinif = ilac_siniflari(not_)
            ims = [uyari_slide(p, _sinif),
                   paper_slide(p, 'Güvenlik notu', p['tr'], not_, 2, 3),
                   paper_slide(p, 'Ne yapmalı', 'İlaç kullanıyorsanız sorun', 'Bitkisel ürün kullanmadan önce hekiminize ya da eczacınıza danışın — özellikle sürekli ilaç kullanıyorsanız.\n\nKaynaklarıyla: bitkitabani.com/' + pid + '\n\nKaydedin, eczaneye giderken bakın. 🔖', 3, 3)]
            cap = (f'{p["tr"]} ve ilaçlar: dikkat gereken yer 💊\n\n{not_}\n\n'
                   f'Bitkisel ürün kullanmadan önce hekiminize ya da eczacınıza danışın.\n\n'
                   f'Kaynaklarıyla tamamı: bitkitabani.com/{pid} (bağlantı profilde)\n\n'
                   f'Bilgilendirme amaçlıdır; tıbbi tavsiye yerine geçmez.\n\n'
                   f'#ilaçetkileşimi #bitkiçayı #{re.sub(r"[^a-zçğıöşü]", "", p["tr"].lower())} #güvenlik')
        elif wd == 4 and kars:
            k = kars[(wk * 5) % len(kars)]; pa, pb = P[k['a']], P[k['b']]; p = pa; tur = 'karsilastirma'
            pid = k['a'] + '-ve-' + k['b']
            farklar = '\n\n'.join('• ' + x for x in k['fark'][:3])
            yol = 'bitkitabani.com/karsilastirma/' + pid
            # Türkiye'de tanınmayan bitki varsa önce 'nedir' sayfası gelir.
            tanitim = [nedir_slide(x) for x in (k['a'], k['b']) if x in _TANINMIYOR]
            T = 3 + len(tanitim)
            ims = ([duo_slide(k['a'], k['b'], k['baslik'], 'Farkları ve hangisi ne zaman işe yarar. Kaydırın. 👉')]
                   + tanitim
                   + [paper_slide(pa, 'Farkları', k['baslik'], farklar, T - 1, T),
                      paper_slide(pa, 'Kısaca', 'Hangisi, ne zaman?', k['sonuc'] + '\n\nTamamı ve kaynaklar: ' + yol + '\n\nKaydedin, lazım olunca bulun. 🔖', T, T)])
            cap = (f'{k["baslik"]} 🌿\n\n{k["sonuc"]}\n\n{farklar}\n\n'
                   f'Kaydedin, aktara giderken bakın. 🔖\n\n'
                   f'Karşılaştırmanın tamamı: {yol} (bağlantı profilde)\n\n'
                   f'Bilgilendirme amaçlıdır; tıbbi tavsiye yerine geçmez.\n\n'
                   f'#karşılaştırma #şifalıbitkiler #{re.sub(r"[^a-zçğıöşü]", "", pa["tr"].lower())} #{re.sub(r"[^a-zçğıöşü]", "", pb["tr"].lower())}')
        elif wd == 5:
            try:
                from motifler import MOTIFLER
            except Exception: MOTIFLER = []
            if not MOTIFLER: continue
            mo = MOTIFLER[wk % len(MOTIFLER)]; tur = 'sembol'
            bt = [x for x, _ in mo['bitkiler'] if x in P]
            p = P[bt[0]] if bt else next(iter(P.values())); pid = mo['slug']
            anlam = re.sub(r'\s*\[\d+\]', '', mo['anlam'])
            bag = ('\n\nBağlantılı bitki: ' + P[bt[0]]['tr'] + '. ' + dict(mo['bitkiler'])[bt[0]]) if bt else ''
            ims = [motif_image(mo), motif_slide(p, mo, anlam, bag)]
            cap = (f'Bir sembol: {mo["ad"]} · {mo["bolge"]}\n\n{anlam}{bag}\n\n'
                   f'Kaynaklarıyla: bitkitabani.com/semboller/{mo["slug"]} (bağlantı profilde)\n\n#semboller #kilimmotifleri #etnobotanik #kültür')
        elif wd in (1, 6) and hik:
            h = hik[((wk - (45 + 2026 * 53)) * 2 + (wd == 6)) % len(hik)]; tur = 'hikaye'; pid = h['slug']
            gid = h.get('gorsel') or h.get('bitki'); p = P.get(h.get('bitki')) or P.get(gid) or next(iter(P.values()))
            ims = [photo_slide(gid, 'Halk hekimliğinden' + (' · ' + h['yore'] if h.get('yore') else ''), h['baslik'], 'Kaydırın. 👉'),
                   paper_slide(p, h.get('yore') or 'Bir hikâye', h['baslik'], h['post'], 2, 3),
                   paper_slide(p, 'Kaynağıyla', 'Hikâyenin tamamı sitede', f'Kaynak: {h["kisa"]}\n\nbitkitabani.com → Hikâyeler\n\nKaydedin, sonra okuyun. 🔖', 3, 3)]
            cap = (f'{h["baslik"]} 🌿\n\n{h["post"]}\n\nKaynak: {h["kisa"]}\n\n'
                   f'Tamamı: bitkitabani.com/hikaye/{h["slug"]} (bağlantı profilde)\n\nBir halk kaydıdır; tedavi önerisi değildir.\n\n#halkhekimliği #etnobotanik #şifalıbitkiler #kültür')
        else:
            continue
        key = dd.isoformat(); od = os.path.join(out_root, 'ek', key); os.makedirs(od, exist_ok=True)
        urls = []
        for i, im in enumerate(ims, 1):
            im.convert('RGB').save(os.path.join(od, f'{i}.jpg'), 'JPEG', quality=84, optimize=True); urls.append(f'{BASE}/ig/ek/{key}/{i}.jpg')
        th = _threads_fit(cap.split('\n\n#')[0].replace(' (bağlantı profilde)', '/'))
        out[key] = {'tur': tur, 'id': pid, 'images': urls, 'caption': cap, 'threads': th[:495], 'alts': ([f'{mo["ad"]} motifinin el çizimi.', ''] if tur == 'sembol'
                           else [f'Üstte {pa["tr"]}, altta {pb["tr"]} fotoğrafı.', '', ''] if tur == 'karsilastirma'
                           else [f'{p["tr"]} ({p["la"]}) fotoğrafı.', '', ''])}
    json.dump(out, open(os.path.join(out_root, 'ek.json'), 'w', encoding='utf-8'), ensure_ascii=False)

def bulten(data, day, out_root):
    """Haftalık e-posta bülteni (pazar 10:00'da Worker gönderir): haftanın yeni bitkileri + bir rehber + bir tarif."""
    sys.path.insert(0, ROOT)
    from rehber import KONULAR
    from tarif import TARIFLER
    P = {p['id']: p for p in data['p']}
    sun = day + datetime.timedelta(days=(6 - day.weekday()) % 7)
    hafta = f'{sun.isocalendar()[0]}-W{sun.isocalendar()[1]:02d}'
    yeni = sorted([(d, i) for i, d in data['yeni'].items() if i in P and sun - datetime.timedelta(days=7) < datetime.date.fromisoformat(d) <= sun])
    ks = [k for k in KONULAR if sum(1 for x, _ in k['bitkiler'] if x in P) >= 2]
    ts = [t for t in TARIFLER if t['bitki'] in P]
    wk = sun.toordinal() // 7
    k = ks[wk % len(ks)] if ks else None; t = ts[(wk * 3) % len(ts)] if ts else None
    h = lambda x: html.escape(x or '')
    img = lambda i: f'<img src="{BASE}/img/{i}-500.jpg" width="120" alt="" style="float:right;margin:0 0 8px 14px;border:0;max-width:30%">' if P.get(i, {}).get('img') else ''
    parts, txt = [], []
    if yeni:
        parts.append('<h2 style="font-size:19px;margin:22px 0 8px">Bu hafta kataloğa eklenenler</h2>')
        for d, i in yeni:
            p = P[i]
            parts.append(f'<div style="overflow:hidden;margin:0 0 16px">{img(i)}<p style="margin:0;font-size:17px"><a href="{BASE}/{i}/" style="color:#A3271B;font-weight:bold">{h(p["tr"])}</a> <i style="color:#5D5866">{h(p["la"])}</i></p><p style="margin:6px 0 0;font-family:Arial,sans-serif;font-size:14px;line-height:1.5">{h(p["ilginc"])}</p></div>')
            txt.append(f'- {p["tr"]}: {BASE}/{i}/')
    if k:
        parts.append(f'<h2 style="font-size:19px;margin:24px 0 8px">Haftanın rehberi</h2><p style="margin:0;font-size:17px"><a href="{BASE}/rehber/{k["slug"]}/" style="color:#A3271B;font-weight:bold">{h(k["baslik"])}</a></p><p style="margin:6px 0 0;font-family:Arial,sans-serif;font-size:14px;line-height:1.5">{h(k["ozet"])}</p>')
        txt.append(f'Haftanın rehberi: {k["baslik"]} {BASE}/rehber/{k["slug"]}/')
    if t:
        parts.append(f'<h2 style="font-size:19px;margin:24px 0 8px">Haftanın tarifi</h2><div style="overflow:hidden">{img(t["bitki"])}<p style="margin:0;font-size:17px"><a href="{BASE}/tarif/{t["slug"]}/" style="color:#A3271B;font-weight:bold">{h(t["ad"])}</a></p><p style="margin:6px 0 0;font-family:Arial,sans-serif;font-size:14px;line-height:1.5">{h(t["kisa"])}</p></div>')
        txt.append(f'Haftanın tarifi: {t["ad"]} {BASE}/tarif/{t["slug"]}/')
    giris = f'<p style="font-size:17px;line-height:1.55">Merhaba, bu hafta Bitki Tabanı’na {len(yeni)} yeni bitki eklendi.</p>' if yeni else '<p style="font-size:17px;line-height:1.55">Merhaba, bu haftanın seçkisi:</p>'
    konu = (f'Bu hafta: {", ".join(P[i]["tr"] for _, i in yeni[:3])}' + (' ve dahası' if len(yeni) > 3 else '')) if yeni else f'Haftanın rehberi: {k["baslik"] if k else ""}'
    json.dump({'hafta': hafta, 'konu': 'Bitki Tabanı · ' + konu, 'html': giris + ''.join(parts), 'text': 'Bitki Tabanı bu hafta\n\n' + '\n'.join(txt)},
              open(os.path.join(out_root, 'bulten.json'), 'w', encoding='utf-8'), ensure_ascii=False)

def kurs(data, out_root):
    """7 günlük e-posta kursunun görselleri (1200x630) ve e-posta gövdeleri -> igout/kurs.json, igout/kurs/<n>.jpg"""
    sys.path.insert(0, ROOT)
    from kurs import DERSLER
    import ig2
    P = {p['id']: p for p in data['p']}
    os.makedirs(os.path.join(out_root, 'kurs'), exist_ok=True)
    out = []
    for n, dd in enumerate(DERSLER, 1):
        KW, KH = 1200, 630
        im = Image.new('RGB', (KW, KH), C['paper']); d = ImageDraw.Draw(im)
        ids = [i for i in dd['bitkiler'] if i in P and P[i]['img']][:3]
        pw = 420 if ids else 0
        if ids:   # sağda fotoğraf şeridi
            h = KH // len(ids)
            for j, i in enumerate(ids):
                ph = ig2.photo(os.path.join(ROOT, 'img', f'{i}-960.jpg'), pw, h + 1)
                if ph: im.paste(ph, (KW - pw, j * h))
        x = 60; d.rectangle([0, 0, 14, KH], fill=C['accent'])
        d.text((x, 54), up(f'Şifalı bitkilere başlangıç · Gün {n}/7'), font=sans_b(26), fill=C['accent'])
        y = 104 + block(d, (x, 104), dd['baslik'], [serif(64), serif(56), serif(48)], KW - pw - 2 * x, 300, C['ink'], gap=1.1)
        block(d, (x, y + 18), dd['ozet'], [sans(34), sans(30)], KW - pw - 2 * x, 120, C['muted'])
        d.text((x, KH - 70), 'bitkitabani.com', font=mono(28), fill=C['accent'])
        im.save(os.path.join(out_root, 'kurs', f'{n}.jpg'), 'JPEG', quality=85, optimize=True)
        img = f'<img src="{BASE}/ig/kurs/{n}.jpg" width="516" alt="{html.escape(dd["baslik"])}" style="display:block;width:100%;max-width:516px;height:auto;border:0;margin:0 0 18px">'
        body = ''.join(f'<p style="font-size:17px;line-height:1.6;margin:0 0 14px">{p}</p>' for p in dd['paragraflar'])
        thumbs = ''.join(f'<a href="{BASE}/{i}/" style="display:inline-block;width:31%;margin:0 1% 8px 0;text-decoration:none;color:#1C2140;font-family:Arial,sans-serif;font-size:13px;vertical-align:top"><img src="{BASE}/img/{i}-500.jpg" alt="" style="display:block;width:100%;height:auto;border:0;margin-bottom:4px">{html.escape(P[i]["tr"])}</a>' for i in ids)
        gorev = f'<div style="background:#EAD9C6;border-left:4px solid #A3271B;padding:14px 16px;margin:18px 0"><p style="margin:0 0 6px;font-family:Arial,sans-serif;font-size:12px;letter-spacing:.1em;color:#A3271B">BUGÜNÜN GÖREVİ</p><p style="margin:0;font-size:17px">{html.escape(dd["gorev"])}</p><p style="margin:12px 0 0"><a href="{BASE}{dd["link"]}" style="background:#A3271B;color:#fff;text-decoration:none;padding:10px 18px;border-radius:999px;font-family:Arial,sans-serif;font-size:14px;display:inline-block">Hadi bakalım →</a></p></div>'
        sonraki = f'<p style="font-family:Arial,sans-serif;font-size:13px;color:#5D5866">Yarın: {html.escape(DERSLER[n]["baslik"])}</p>' if n < len(DERSLER) else ''
        txt = re.sub(r'<[^>]+>', '', '\n\n'.join(dd['paragraflar'])) + f'\n\nBugünün görevi: {dd["gorev"]} {BASE}{dd["link"]}'
        out.append({'n': n, 'konu': f'Gün {n}/7 · {dd["baslik"]}', 'html': img + body + (f'<div style="margin:6px 0 4px">{thumbs}</div>' if thumbs else '') + gorev + sonraki, 'text': txt})
    json.dump(out, open(os.path.join(out_root, 'kurs.json'), 'w', encoding='utf-8'), ensure_ascii=False)

def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    global ig2
    import ig2
    data = json.load(open(os.path.join(ROOT, '.cache', 'ig_input.json'), encoding='utf-8'))
    global K, G, R
    K, G, R = data['kanit'], data['guv'], data['reg']
    day = datetime.date.fromisoformat(data['day'])
    P = {p['id']: p for p in data['p']}
    seq = sequence(data)
    n0 = posted_count()
    import shutil
    old = os.path.join(ROOT, 'site', 'ig')            # eski yer; dosyalar artık igmedia dalında
    if os.path.isdir(old): shutil.rmtree(old)
    if n0 is None: return
    out_root = os.path.join(ROOT, 'igout')
    if os.path.isdir(out_root): shutil.rmtree(out_root)
    os.makedirs(out_root)
    json.dump({'n': n0, 'day': day.isoformat()}, open(os.path.join(out_root, 'state.json'), 'w'))
    try:
        _plan = threads_plan(data, day)
        _editoryal_bindir(_plan, data)
        json.dump(_plan, open(os.path.join(out_root, 'threads.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    except Exception as ex: print('threads planı yazılamadı:', ex)
    try: ek_postlar(data, day, out_root)
    except Exception as ex: print('ek postlar yazılamadı:', ex)
    try: kurs(data, out_root)
    except Exception as ex: print('kurs yazılamadı:', ex)
    try: bulten(data, day, out_root)
    except Exception as ex: print('bülten yazılamadı:', ex)
    try: aylik(data, day, out_root)
    except Exception as ex: print('aylık post yazılamadı:', ex)
    cards = []
    if PAUSED:
        open(os.path.join(out_root, 'index.html'), 'w', encoding='utf-8').write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><p>Instagram paylaşımı şu an durduruldu.</p>')
        print('ig: durduruldu'); return
    for n in range(max(0, n0 - 1), n0 + (LAUNCH + 4 if n0 < LAUNCH + len(REPOST) else 3)):   # bir önceki de dursun (telafi gerekirse)
        pid = seq[n % len(seq)]                  # liste bitince başa döner
        if pid not in P:
            print('ig: henüz yayında değil, atlandı:', n, pid); continue
        p = P[pid]
        yd = data['yeni'].get(pid)
        label = 'Yeni eklendi' if yd and (day - datetime.date.fromisoformat(yd)).days < 7 else 'Şifalı bitkiler'
        od = os.path.join(out_root, 'p', str(n)); os.makedirs(od, exist_ok=True)
        ims = ig2.slides2(p, os.path.join(ROOT, 'img', f'{pid}-960.jpg') if p['img'] else None, label)
        urls = []
        for i, im in enumerate(ims, 1):
            im.save(os.path.join(od, f'{i}.jpg'), 'JPEG', quality=82, optimize=True, progressive=False)
            urls.append(f'{BASE}/ig/p/{n}/{i}.jpg')
        cap = ig2.caption2(p, label)
        extra = {}
        if n >= LAUNCH + len(REPOST):                     # günlük postlarda hikâye ve deneme Reels
            ig2.story(p, ims[0]).save(os.path.join(od, 'story.jpg'), 'JPEG', quality=85)
            extra['story'] = f'{BASE}/ig/p/{n}/story.jpg'
            rimg = next((x for x in [os.path.join(ROOT, 'img', f'{pid}-1280.jpg'), os.path.join(ROOT, 'img', f'{pid}-960.jpg')] if p['img'] and os.path.exists(x)), None)
            import reel as _reel
            hedef = os.path.join(od, 'reel.mp4')
            # Var olan video yeniden üretilmesin. Her push bütün videoları baştan üretiyordu;
            # her üretim Gemini'ye gittiği için günlük kota doluyor ve ses yedek yola (hatta
            # Emel'e) düşüyordu — 22 Kasım'da olan buydu. Yayımlanacak post için kayıtta
            # yontem='cumle' aranır; o yoksa bir kez daha denenir.
            if _reel_elde_var(n, p['id'], n == n0, od):
                print('reel: p/%d eski dosyadan alındı' % n)
                ok = True
            else:
                try:   # seslendirmeli + altyazılı Reels; olmazsa eski slayt videosu
                    ok = _reel.make(p, ig2.text_for(p), rimg, hedef)
                except Exception as ex: print('reel (sesli) hatası:', ex); ok = False
                if not ok and ig2.reel(ims, img_path=os.path.join(ROOT, 'img', f'{pid}-960.jpg') if p['img'] else None, out=hedef, p=p):
                    _reel.ses_kaydi(p, [f'{p["tr"]} — sessiz slayt videosu'], hedef, sesli=False, not_='seslendirme yok')
                    ok = True
            if ok:   # yayın kapısı: ses kaydındaki slug videonun konusuyla aynı mı
                gecti, sebep = _reel.kapi(hedef, pid)
                if gecti:
                    extra['reel'] = f'{BASE}/ig/p/{n}/reel.mp4'
                    extra['ses'] = f'{BASE}/ig/p/{n}/reel.ses.json'
                else:
                    print('ig: KAPI DURDURDU —', pid, '—', sebep)
        _yor = re.split(r'[,;]', str(p.get('diger') or ''))[0].strip()
        if _yor.lower() == p['tr'].lower() or len(_yor) < 3: _yor = ''
        json.dump({'n': n, 'id': pid, 'caption': cap, 'images': urls, 'alts': ig2.alts2(p), 'yoresel': _yor, **extra}, open(os.path.join(od, 'post.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        thumbs = ''.join(f'<a href="p/{n}/{i}.jpg" download><img src="p/{n}/{i}.jpg" alt="Slayt {i}" width="216" height="270" loading="lazy"></a>' for i in range(1, len(ims) + 1))
        when = f'Açılış postu {n - 1}/{LAUNCH}' if 2 <= n < LAUNCH + len(REPOST) else ('Sıradaki' if n == n0 else 'Sonra')
        cards.append(f'<section class="post"><h2>{n + 1}. post: {html.escape(p["tr"])}</h2><p class="when">{when}</p><div class="strip">{thumbs}</div>'
                     f'<textarea readonly rows="10">{html.escape(cap)}</textarea>'
                     '<button type="button" onclick="navigator.clipboard.writeText(this.previousElementSibling.value);this.textContent=\'Kopyalandı\'">Açıklamayı kopyala</button></section>')
        print('ig:', n, pid, label)
    intro = (f'Açılışta {LAUNCH} post yarım saat arayla paylaşılır (profilde 4 sıra); sonra her akşam 19:00’da bir post.' if n0 < LAUNCH + len(REPOST)
             else f'Şimdiye kadar {n0} post paylaşıldı. Her akşam 19:00’da sıradaki paylaşılır.')
    page = ('<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex, nofollow"><title>Instagram postları | Bitki Tabanı</title><style>' + PAGE_CSS + '</style></head>'
            f'<body><h1>Instagram postları</h1><p>{intro} Görsele dokununca indirilir.</p>' + ''.join(cards) + '</body></html>')
    open(os.path.join(out_root, 'index.html'), 'w', encoding='utf-8').write(page)

if __name__ == '__main__':
    main()
