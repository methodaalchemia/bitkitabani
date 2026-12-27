"""Instagram slaytları, 2. sürüm: dergi düzeni, büyük yazı, her slaytta tek fikir, sohbet dili.
tools/ig.py bu modüldeki slides2() ve caption2() işlevlerini kullanır."""
import os, re
from PIL import Image, ImageDraw, ImageFilter
import ig as base
from ig_metin import M

KAN = {'klinik': 'Kanıtı güçlü', 'sinirli': 'Kanıtı sınırlı', 'geleneksel': 'Yalnızca geleneksel bilgiye dayanıyor'}
def sentences(t):
    """Cümle bölücü. "MS 4.", "XI.", "1.000" gibi yerlerde kesmiyor: kesince
    başlıkta yarım cümle çıkıyordu ("…artemisinin’i bulurken MS 4.")."""
    t = t.strip()
    kor = re.sub(r"(\b(?:MS|MÖ|yy|Dr|vb|bkz)\.)|(\b[IVXLC]+\.)|(\b\d+\.)",
                 lambda m: m.group(0).replace(".", "\x00"), t)
    return [x.replace("\x00", ".").strip()
            for x in re.split(r"(?<=[.!?])\s+", kor) if x.strip()]

_BOLGE = {"anadolu": "Anadolu", "and": "And dağları", "amazon": "Amazon",
          "asya": "Asya", "avrupa": "Avrupa", "kamerika": "Kuzey Amerika",
          "afrika": "Afrika"}

def _kucuk(s):
    """Türkçe küçültme. "İncir".lower() birleşik noktalı "i̇ncir" veriyor ve
    bu kapakta görünüyordu."""
    return str(s or "").replace("İ", "i").replace("I", "ı").lower()


_ORTAK = None


def _ortak_cumleler():
    """Katalogda birden fazla kayitta gecen cumleler.

    Kalip metinler ("Elimizdeki kaynaklarda insanda yapilmis bir calisma
    yoktur.", "Bunlar geleneksel kullanimlardir.") kayitlarin cogunda ayni
    cumleyle duruyor; kapak basligina girerse akista sekiz bitki ayni
    kapakla cikiyor. Kelime listesiyle degil, katalogdan sayarak ayikliyoruz.
    """
    global _ORTAK
    if _ORTAK is not None:
        return _ORTAK
    import collections
    say = collections.Counter()
    try:
        import kuyruk
        for q in kuyruk.Q:
            gor = set()
            for alan in ("ilginc", "bilim", "kul"):
                ham = q.get(alan)
                if alan == "kul" and isinstance(ham, list) and ham:
                    ham = ham[0][1] if isinstance(ham[0], (list, tuple)) else ham[0]
                for c in sentences(_ciplak(ham)):
                    gor.add(c.strip())
            say.update(gor)
    except Exception:
        pass
    _ORTAK = {c for c, n in say.items() if n > 1}
    return _ORTAK


def _ciplak(x):
    """Künye işaretlerini ve markdown vurgusunu temizler.

    Kapak metni düz yazıdır; "**artemisinin**" ya da "*Sideritis*" olduğu gibi
    basılıyordu ve beş kapakta yıldızlar görünüyordu."""
    s = re.sub(r"\s*\[\d+\]", "", str(x or ""))
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"\1", s)
    return s.replace("**", "").replace("*", "")

def _k_yore(p):
    b = _BOLGE.get(str(p["kul"][0][0]).lower())
    if b:
        ek = "nda" if b.endswith("ı") else "da"
        return "%s'%s %s ne için kullanılıyor?" % (b, ek, _kucuk(p["tr"]))

def _saglam(c):
    """Cümlenin bütün olup olmadığı.

    sentences() kısaltılmış Latince adın noktasında kırılıyor ve kapağa
    yarım cümle çıkıyordu: "meyvesini yediğimiz tür (P." — dört kapakta
    görünüyordu. Parantez/tırnak dengesi dördünü de yakalıyor; kısaltma
    listesi parantezsiz kırılmayı da kapatıyor."""
    if c[:1] and c[:1] != c[:1].upper() and not c.startswith(("pH", "mg", "ml")):
        return False                  # küçük harfle başlıyor: kırılmanın öbür yarısı
    if c.count("(") != c.count(")"):
        return False
    if c.count('"') % 2 or c.count("“") != c.count("”"):
        return False
    if re.search(r"(?:\b[A-Z]|\bsubsp|\bvar|\bssp|\bsp|\bcf|\bsyn)\.$", c):
        return False
    return True


def _k_olgu(p):
    """Kaydın kendi cümlesi. Bir iddia KURMUYOR, kayıttakini aktarıyor —
    halk adlarından "aynı bitki" çıkarmanın tersine, burada yanlış bir şey
    söyleme riski yok."""
    for alan in ("ilginc", "bilim", "kul"):
        ham = p.get(alan)
        if alan == "kul" and isinstance(ham, list) and ham:
            ham = ham[0][1] if isinstance(ham[0], (list, tuple)) else ham[0]
        for c in sentences(_ciplak(ham)):
            c = c.strip()
            if c in _ortak_cumleler():
                continue              # kalıp metin, kayda özgü değil
            if not _saglam(c):
                continue              # yarım cümle
            if 30 < len(c) <= 96 and not c.lower().startswith(("bu ", "ayrıca", "ancak")):
                return c

def kapak_basligi(p):
    """Kapak başlığı kayıttan kuruluyor.

    Eskiden iki sabit cümle vardı ve elle metni olmayan 88 bitkinin hepsi bu
    ikisinden birini taşıyordu; akışta maca ile mahlep aynı kapakla çıkıyordu.
    Kalıp bitkinin kimliğine göre dönüyor ki art arda aynı biçim gelmesin.

    Halk adlarından "X, Y, Z: aynı bitki" kuran üçüncü bir kalıp vardı ve
    kaldırıldı: adları `diger` alanından çıkarıyordu, o alan serbest metin.
    Süzgeci sıkılaştırmak işe yaramadı — her turda başka bir tür yanlış ad
    geçti (bitki parçası "yaprak", hazırlama biçimi "şurup", yer adı
    "Kafkasya") ve kayıtta olmayan bir kimlik iddiası kuruyordu. Bedeli üç
    başlık; karşılığı yanlış iddia üretmeyen bir hat.
    """
    k = [_k_yore, _k_olgu]
    i = sum(ord(c) for c in p["id"])
    for f in (k[i % 2], k[(i + 1) % 2]):
        b = f(p)
        if b:
            return b
    return ("Neye iyi gelir, kimler dikkat etmeli?" if p["guv"] == "dusuk"
            else "Şifa mı, risk mi?")
_OZEL = None

def _ozel_adlar():
    """Katalog gövdesinden türetilen özel ad sözlüğü: cümle başı OLMAYAN konumda
    en az iki kez büyük harfle geçen kelimeler (Anadolu, Türkiye, Akdeniz, And…).
    Elle liste tutmamak için gövdeden okunuyor; okunamazsa boş küme döner ve
    yalnız kısaltma koruması çalışır."""
    global _OZEL
    if _OZEL is None:
        _OZEL = set()
        try:
            import json
            with open(os.path.join(base.ROOT, 'data.json'), encoding='utf-8') as f:
                P = json.load(f)['P']
            say = {}
            for p in P:
                for k in ('ilginc', 'bilim', 'kul', 'guvNot', 'tarih', 'yoresel'):
                    v = p.get(k)
                    for t in ([v] if isinstance(v, str) else [x for x in (v or []) if isinstance(x, str)]):
                        for c in sentences(t):
                            for w in re.findall(r"[A-ZÇĞİÖŞÜ][\w'’]+", c[1:]):
                                w = re.split(r"['’]", w)[0]
                                say[w] = say.get(w, 0) + 1
            _OZEL = {w for w, n in say.items() if n >= 2}
        except Exception:
            pass
    return _OZEL

def _bas_kucult(t):
    """Kancanın başındaki harfi küçültür, ama kısaltmayı ve özel adı bozmadan.
    Öncesinde "EMA, mürver…" → "eMA, mürver…" ve "Anadolu'da…" → "anadolu'da…"
    oluyordu; ikincisi 119 kancanın 57'sinde görünüyordu."""
    bas = re.split(r"['’]", t.split()[0])[0].rstrip(',:;.') if t.split() else ''
    if len(bas) > 1 and bas.isupper(): return t
    if bas in _ozel_adlar(): return t
    return t[0].replace('İ', 'i').replace('I', 'ı').lower() + t[1:]

def _kanca_disi(aday, kanca, kac):
    """Adaylardan kancaya benzemeyen ilk `kac` cümle. Kanca çoğu zaman cümlenin
    başına bitki adı eklenmiş hâli olduğu için kapsama tek başına yetmiyor."""
    import difflib
    def _a(t):
        t = (t or '').replace('İ', 'i').replace('I', 'ı').lower()
        return re.sub(r'\s+', ' ', re.sub(r'[^a-zçğıöşü0-9 ]', '', t)).strip()
    k, out = _a(kanca), []
    for s in aday:
        if len(out) >= kac: break
        x = _a(s)
        if x and k and (x == k or x in k or k in x or difflib.SequenceMatcher(None, x, k).ratio() > 0.75): continue
        out.append(s)
    return out

def auto(p):
    """Elle yazılmış metni olmayan bitki için katalog verisinden düzgün cümlelerle bir metin.
    Haftalık görev, sıraya yaklaşan her bitki için ig_metin.py'ye elle metin ekler; bu yalnızca yedektir."""
    k = p['kul'][0]; g = sentences(p['guvNot'])
    kap = kapak_basligi(p)
    ilk = (kap + ' 🌿') if ':' in kap else (p['tr'] + ': ' + _bas_kucult(kap) + ' 🌿')
    return dict(
        ilk=ilk, kapak=kap,
        # 26 Aralık 2026: açıklama caption2'de doğrudan kancanın altına yazılıyor ve
        # otomatik metinde kanca zaten ilginc'in ilk cümlesinden türüyordu; aynı cümle
        # arka arkaya iki kez okunuyordu (119 kaydın 46'sı). Kancaya benzeyen cümle
        # atlanıp yerine sıradaki alınır.
        aciklama=' '.join(_kanca_disi(sentences(p['ilginc']), ilk, 1) + _kanca_disi(sentences(p['bilim']), ilk, 1)),
        kisaca=[('Kökeni', ', '.join(x[0] for x in p['kul'][:2])), ('Geleneksel kullanımı', sentences(k[1])[0][:90]), ('Bilimsel kanıt', KAN.get(p['kanit'], ''))],
        hikaye=('Az bilinen bir gerçek', p['ilginc']),
        gelenek=(k[0], ' '.join(sentences(k[1])[:2])),
        bilim=(KAN.get(p['kanit'], 'Araştırmalar ne gösteriyor'), ' '.join(sentences(p['bilim'])[:2])),
        dikkat=g[:3] or ['Bilinen önemli bir riski yoktur'], dikkat_not='',
        nasil=('Ayrıntılar sitede', 'Hazırlanışı, kaynakları ve ilaç etkileşimleri bitkitabani.com’da yer alıyor.'),
        kaydet='Daha sonra okumak için kaydedin.', soru=f'{p["tr"]} hakkında neler biliyorsunuz?')
def text_for(p): return M.get(p['id']) or auto(p)

W, H = 1080, 1350
CREAM = (244, 238, 227); INK = (31, 43, 36); MUTED = (98, 104, 96); LEAF = (46, 92, 64); CLAY = (176, 74, 46); LINE = (214, 204, 186)
serif, serif_i, sans, sans_b = base.serif, base.serif_i, base.sans, base.sans_b
PAD = 96

def up(t): return t.replace('i', 'İ').replace('ı', 'I').upper()

# Bu dosyanın kendi tabanı. ig.TABAN_BOY 32'ye çıkarıldı (gövde yazısı telefonda
# okunsun diye) ama slides2'nin sekiz karesi henüz alana göre bütçelenmedi; ortak
# tabanı kullansaydı metin küçülmek yerine kesilirdi. Bütçeleme yapılınca burası da 32 olur.
TABAN = 18


def wrap_block(d, xy, text, fonts, width, max_h, fill, gap=1.3, align='left'):
    """Aday boylar tükenince de max_h'ye sığdırır.

    Eski hâli ig.block ile aynı hatayı taşıyordu: hiçbir aday sığmazsa en
    küçüğüyle yine de çiziyordu ve metin alttaki bloğun üstüne biniyordu."""
    f = fonts[0]; lines = base.wrap(d, text, f, width); lh = int(f.size * gap)
    for f in fonts:
        lines = base.wrap(d, text, f, width); lh = int(f.size * gap)
        if len(lines) * lh <= max_h: break
    while len(lines) * lh > max_h and f.size > TABAN:
        f = f.font_variant(size=max(TABAN, f.size - 2))
        lines = base.wrap(d, text, f, width); lh = int(f.size * gap)
    if len(lines) * lh > max_h:
        lines = lines[:max(1, max_h // lh)]
        lines[-1] = lines[-1].rstrip() + '…'
    x, y = xy
    for ln in lines:
        lx = x if align == 'left' else x + (width - d.textlength(ln, font=f)) / 2
        d.text((lx, y), ln, font=f, fill=fill); y += lh
    return y - xy[1]

def photo(path, w, h, blur=0):
    if not path or not os.path.exists(path): return None
    src = Image.open(path).convert('RGB')
    s = max(w / src.width, h / src.height); src = src.resize((int(src.width * s + 1), int(src.height * s + 1)), Image.LANCZOS)
    l = (src.width - w) // 2; t = max(0, (src.height - h) // 3)
    im = src.crop((l, t, l + w, t + h))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im

def shade(im, top=0.0, bottom=0.78):
    g = Image.new('L', (1, H))
    for y in range(H): g.putpixel((0, y), int(255 * (top + (bottom - top) * (y / H) ** 1.6)))
    im.paste(Image.new('RGB', (W, H), (12, 18, 14)), (0, 0), g.resize((W, H)))
    return im

def chrome(d, n, total, dark=False):
    c = (236, 230, 218) if dark else MUTED
    d.text((PAD, H - 92), 'bitkitabani', font=serif(34, 700), fill=c)
    dx = W - PAD - total * 22
    for i in range(total):
        r = 6 if i == n - 1 else 4
        cx = dx + i * 22; cy = H - 74
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c if i == n - 1 else None, outline=c, width=2)

def card(n, total):
    im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im)
    chrome(d, n, total); return im, d

def eyebrow(d, y, t, col=CLAY):
    d.text((PAD, y), up(t), font=sans_b(32), fill=col); return y + 64

def slides2(p, img_path, label):
    m = text_for(p); T = 8; out = []
    # 1. kapak: tam fotoğraf, büyük soru
    im = photo(img_path, W, H) or Image.new('RGB', (W, H), LEAF)
    im = shade(im, 0.05, 0.86); d = ImageDraw.Draw(im)
    if label.startswith('Yeni'):
        f = sans_b(28); tw = d.textlength(up('Yeni eklendi'), font=f)
        d.rounded_rectangle([PAD, 90, PAD + tw + 40, 146], radius=28, fill=CREAM); d.text((PAD + 20, 102), up('Yeni eklendi'), font=f, fill=CLAY)
    _f, _s = base.tek(d, up(p['tr']), sans_b(40), W - 2 * PAD)
    d.text((PAD, 760), _s, font=_f, fill=(240, 226, 196))
    wrap_block(d, (PAD, 820), m['kapak'], [serif(108, 800), serif(96, 800), serif(84, 800)], W - 2 * PAD, 340, (255, 255, 255), gap=1.06)
    d.text((PAD, H - 92), 'bitkitabani', font=serif(34, 700), fill=(236, 230, 218))
    t = 'kaydırın'; f = sans_b(30); tx = W - PAD - d.textlength(t, font=f) - 56
    d.text((tx, H - 92), t, font=f, fill=(236, 230, 218))
    ax, ay = W - PAD - 44, H - 74
    d.line([(ax, ay), (ax + 40, ay)], fill=(236, 230, 218), width=4); d.polygon([(ax + 40, ay - 10), (ax + 54, ay), (ax + 40, ay + 10)], fill=(236, 230, 218))
    out.append(im)
    # 2. kısaca
    im, d = card(2, T); y = eyebrow(d, 150, 'Kısaca')
    _f, _s = base.tek(d, p['tr'], serif(96, 800), W - 2 * PAD)
    d.text((PAD, y), _s, font=_f, fill=INK); y += 112
    _f, _s = base.tek(d, p['la'], serif_i(44), W - 2 * PAD)
    d.text((PAD, y), _s, font=_f, fill=MUTED); y += 110
    for k, v in m['kisaca']:
        d.line([(PAD, y), (W - PAD, y)], fill=LINE, width=2); y += 30
        d.text((PAD, y), up(k), font=sans_b(28), fill=LEAF); y += 46
        y += wrap_block(d, (PAD, y), v, [sans(50), sans(44), sans(40)], W - 2 * PAD, 140, INK, gap=1.25) + 24
    out.append(im)
    # 3. hikâye: bulanık fotoğraf üstünde
    im = photo(img_path, W, H, blur=18) or Image.new('RGB', (W, H), LEAF)
    im = shade(im, 0.55, 0.75); d = ImageDraw.Draw(im); chrome(d, 3, T, dark=True)
    y = eyebrow(d, 360, 'Biliyor muydunuz?', (240, 226, 196))
    h = wrap_block(d, (PAD, y), m['hikaye'][0], [serif(92, 800), serif(80, 800), serif(70, 800)], W - 2 * PAD, 320, (255, 255, 255), gap=1.08)
    wrap_block(d, (PAD, y + h + 40), m['hikaye'][1], [sans(48), sans(44), sans(40)], W - 2 * PAD, 420, (236, 230, 218), gap=1.38)
    out.append(im)
    # 4. gelenek, 5. bilim
    for n, key, eb in ((4, 'gelenek', 'Geleneksel kullanım'), (5, 'bilim', 'Araştırmalar ne gösteriyor')):
        def draw(d, y0):
            y = eyebrow(d, y0, eb, LEAF if key == 'bilim' else CLAY)
            h = wrap_block(d, (PAD, y), m[key][0], [serif(88, 800), serif(76, 800), serif(66, 800)], W - 2 * PAD, 300, INK, gap=1.1)
            return y + h + 44 + wrap_block(d, (PAD, y + h + 44), m[key][1], [sans(54), sans(50), sans(46), sans(42), sans(38)], W - 2 * PAD, 700, INK, gap=1.4) - y0
        im, d = card(n, T)
        hh = draw(ImageDraw.Draw(Image.new('RGB', (W, H))), 0)
        draw(d, max(150, (H - 120 - hh) // 2 - 20))
        out.append(im)
    # 6. dikkat
    im, d = card(6, T); y = eyebrow(d, max(150, 470 - 70 * len(m['dikkat'])), 'Dikkat', CLAY)
    d.text((PAD, y), 'Kimler dikkat etmeli?' if p['id'] in M else 'Bilmeniz gerekenler', font=serif(80, 800), fill=INK); y += 140
    for it in m['dikkat']:
        d.ellipse([PAD, y + 22, PAD + 18, y + 40], fill=CLAY)
        y += wrap_block(d, (PAD + 44, y), it, [sans(50), sans(44)], W - 2 * PAD - 44, 140, INK, gap=1.3) + 26
    if m.get('dikkat_not'):
        y += 30; d.line([(PAD, y), (W - PAD, y)], fill=LINE, width=2); y += 34
        wrap_block(d, (PAD, y), m['dikkat_not'], [sans(46), sans(42)], W - 2 * PAD, 200, LEAF, gap=1.3)
    out.append(im)
    # 7. nasıl
    im = Image.new('RGB', (W, H), LEAF); d = ImageDraw.Draw(im); chrome(d, 7, T, dark=True)
    y = eyebrow(d, 380, 'Nasıl kullanılır?', (240, 226, 196))
    h = wrap_block(d, (PAD, y), m['nasil'][0], [serif(96, 800), serif(84, 800)], W - 2 * PAD, 240, (255, 255, 255), gap=1.08)
    wrap_block(d, (PAD, y + h + 44), m['nasil'][1], [sans(54), sans(48), sans(44)], W - 2 * PAD, 520, (236, 230, 218), gap=1.4)
    out.append(im)
    # 8. kapanış
    im, d = card(8, T)
    ph = photo(img_path, 300, 300)
    if ph:
        mask = Image.new('L', (300, 300), 0); ImageDraw.Draw(mask).ellipse([0, 0, 300, 300], fill=255); im.paste(ph, ((W - 300) // 2, 170), mask)
    y = 530
    y += wrap_block(d, (PAD, y), m['kaydet'], [serif(80, 800), serif(70, 800)], W - 2 * PAD, 220, INK, gap=1.1, align='center') + 40
    y += wrap_block(d, (PAD, y), 'Her gün yeni bir bitki için takip edin.', [sans(46)], W - 2 * PAD, 120, INK, align='center') + 50
    t = f'bitkitabani.com/{p["id"]}'; f = sans_b(40); d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=CLAY); y += 64
    t = 'Kaynaklarıyla birlikte tamamı sitede'; f = sans(36); d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=MUTED)
    wrap_block(d, (PAD, H - 230), 'Bilgilendirme amaçlıdır; tıbbi tavsiye yerine geçmez.' + (f' Fotoğraf: {p["foto"][:60]}' if p.get('foto') else ''), [sans(26)], W - 2 * PAD, 100, MUTED, align='center')
    out.append(im)
    return out

def caption2(p, label):
    m = text_for(p)
    lines = (['🆕 Bugün Bitki Tabanı’na eklendi.', ''] if label.startswith('Yeni') else []) + [
        m.get('ilk') or f'{p["tr"]}: {m["kapak"]}', '', m.get('aciklama', ''), '',
        'Kaydırarak bitkinin hikâyesini, bilimin ne söylediğini ve kimlerin dikkat etmesi gerektiğini okuyabilirsiniz.', '',
        m['soru'] + ' Yorumlarda buluşalım. 👇', '',
        f'Kaynaklarıyla birlikte tamamı: bitkitabani.com/{p["id"]} (bağlantı profilde)', '',
        'Bilgilendirme amaçlıdır; tıbbi tavsiye yerine geçmez.', '',
        ' '.join(m.get('etiket') or [base.hashtag(p['tr']), '#şifalıbitkiler', '#bitkiçayı', '#doğalyaşam', '#etnobotanik'])]
    return '\n'.join(x for i, x in enumerate(lines) if x or (i and lines[i - 1]))[:2150]

def alts2(p):
    """Her slayt için alternatif metin (görme engelliler ve Instagram araması için)."""
    m = text_for(p)
    return [f'{p["tr"]} ({p["la"]}) fotoğrafı. {m["kapak"]}',
            f'{p["tr"]} kısaca: ' + '; '.join(f'{a}: {b}' for a, b in m['kisaca']),
            f'{m["hikaye"][0]}. {m["hikaye"][1]}', f'Geleneksel kullanım: {m["gelenek"][0]}. {m["gelenek"][1]}',
            f'Araştırmalar ne gösteriyor: {m["bilim"][0]}. {m["bilim"][1]}', 'Dikkat: ' + '; '.join(m['dikkat']) + '. ' + m.get('dikkat_not', ''),
            f'{m["nasil"][0]}: {m["nasil"][1]}', f'{m["kaydet"]} Her gün yeni bir bitki: bitkitabani.com/{p["id"]}']

def story(p, cover):
    """Hikâye görseli (1080×1920): bulanık arka plan üstünde kapak slaydı ve 'yeni gönderi' notu."""
    SW, SH = 1080, 1920
    bg = cover.resize((int(SH * cover.width / cover.height), SH), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    l = (bg.width - SW) // 2; bg = bg.crop((l, 0, l + SW, SH))
    bg.paste(Image.new('RGB', (SW, SH), (12, 18, 14)), (0, 0), Image.new('L', (SW, SH), 110))
    card = cover.resize((864, 1080), Image.LANCZOS); bg.paste(card, ((SW - 864) // 2, 380))
    d = ImageDraw.Draw(bg)
    t = up('Yeni gönderi'); f = sans_b(40); d.text(((SW - d.textlength(t, font=f)) / 2, 270), t, font=f, fill=(240, 226, 196))
    t = 'Profilde, kaydırarak oku'; f = sans(44); d.text(((SW - d.textlength(t, font=f)) / 2, 1520), t, font=f, fill=(255, 255, 255))
    t = '@bitkitabani'; f = serif(52, 800); d.text(((SW - d.textlength(t, font=f)) / 2, 1600), t, font=f, fill=(255, 255, 255))
    return bg

def reel(ims, img_path=None, out='reel.mp4', sec=3.2, p=None):
    """9:16 hareketli kısa video (Reels): tam ekran fotoğrafla açılış sorusu, yavaş yakınlaşan slaytlar,
    yumuşak geçişler, kapanışta site çağrısı ve arka planda kendi ürettiğimiz sakin bir ambiyans müziği. ffmpeg yoksa False döner."""
    import shutil, subprocess, tempfile
    if not shutil.which('ffmpeg'): return False
    SW, SH, FPS, T = 1080, 1920, 30, 0.45
    base_bg = photo(img_path, SW, SH, blur=30) or Image.new('RGB', (SW, SH), LEAF)
    base_bg.paste(Image.new('RGB', (SW, SH), (12, 18, 14)), (0, 0), Image.new('L', (SW, SH), 120))
    tmp = tempfile.mkdtemp(); scenes = []
    full = photo(img_path, SW, SH)
    if full is not None and p is not None:   # açılış: tam ekran fotoğraf + kapak sorusu
        m = text_for(p)
        g = Image.new('L', (1, SH))
        for y in range(SH): g.putpixel((0, y), int(255 * (0.05 + 0.85 * (y / SH) ** 1.5)))
        op = full.copy(); op.paste(Image.new('RGB', (SW, SH), (12, 18, 14)), (0, 0), g.resize((SW, SH)))
        d = ImageDraw.Draw(op)
        d.text((PAD, 1180), up(p['tr']), font=sans_b(44), fill=(240, 226, 196))
        wrap_block(d, (PAD, 1250), m['kapak'], [serif(112, 800), serif(98, 800), serif(86, 800)], SW - 2 * PAD, 440, (255, 255, 255), gap=1.06)
        d.text((PAD, SH - 150), 'bitkitabani', font=serif(38, 700), fill=(236, 230, 218))
        scenes.append((op, 3.6)); start = 1
    else: start = 0
    for k, im in enumerate(ims[start:]):
        fr = base_bg.copy(); fr.paste(im, (0, (SH - H) // 2)); scenes.append((fr, sec + (0.6 if k == len(ims[start:]) - 1 else 0)))
    end = base_bg.copy(); d = ImageDraw.Draw(end)   # kapanış
    wrap_block(d, (PAD, 760), 'Kaynaklarıyla birlikte tamamı sitede', [serif(84, 800), serif(72, 800)], SW - 2 * PAD, 260, (255, 255, 255), gap=1.08)
    d.text((PAD, 1060), 'bitkitabani.com', font=serif(64, 700), fill=(240, 226, 196))
    d.text((PAD, 1160), 'Her gün yeni bir bitki · @bitkitabani', font=sans_b(36), fill=(236, 230, 218))
    scenes.append((end, 2.6))
    args, fl = ['ffmpeg', '-y', '-loglevel', 'error'], []
    for n, (im, dur) in enumerate(scenes):
        pth = os.path.join(tmp, f'{n}.png'); im.save(pth); args += ['-i', pth]
        fr = int(dur * FPS); zin = n % 2 == 0   # sırayla yakınlaş / uzaklaş
        z = f"1+0.06*on/{fr}" if zin else f"1.06-0.06*on/{fr}"
        fl.append(f"[{n}:v]scale={SW * 2}:{SH * 2},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s={SW}x{SH}:fps={FPS},setsar=1,format=yuv420p[v{n}]")
    last, off = 'v0', scenes[0][1]
    for n in range(1, len(scenes)):
        o = f'x{n}'; fl.append(f"[{last}][v{n}]xfade=transition=fade:duration={T}:offset={off - T:.2f}[{o}]"); last = o; off += scenes[n][1] - T
    total = off   # video süresi
    import random as _r
    rr = _r.Random((p or {}).get('id', 'x'))
    chord = rr.choice([(110, 220, 261.63, 329.63), (73.42, 146.83, 220, 293.66), (82.41, 164.81, 246.94, 329.63), (98, 196, 246.94, 293.66)])
    expr = '+'.join(f'{a:.3f}*sin(2*PI*{f}*t)*(0.65+0.35*sin(2*PI*{m:.3f}*t+{ph:.2f}))' for f, a, m, ph in
                    [(chord[0], .10, .07, 0), (chord[1], .07, .11, 1), (chord[2], .05, .13, 2), (chord[3], .04, .09, 3), (chord[3] * 2, .012, .21, 4)])
    audio = (f"aevalsrc='{expr}|{expr}':s=44100:d={total:.2f},lowpass=f=1600,aecho=0.8:0.6:420|830:0.22|0.15,"
             f"afade=t=in:d=2,afade=t=out:st={max(0, total - 2.5):.2f}:d=2.5,volume=1.6")   # kendi ürettiğimiz sakin bir ambiyans: telif sorunu yok
    args += ['-f', 'lavfi', '-i', audio, '-filter_complex', ';'.join(fl), '-map', f'[{last}]', '-map', f'{len(scenes)}:a', '-shortest',
             '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out]
    r = subprocess.run(args, capture_output=True, text=True)
    shutil.rmtree(tmp, ignore_errors=True)
    if r.returncode != 0: print('reel hatası:', r.stderr[-400:]); return False
    return True
