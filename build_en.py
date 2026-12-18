"""English edition of Bitki Tabanı (/en/). Called at the end of build.py with build.py's globals."""
import json, os, re, importlib
from kunye_elle import (ELLE as APA_ELLE, BAYTOP_APA, ingilizce as _tr2en,
                        ema_apa_en, nccih_apa_en, powo_apa_en, powo_adres)
from kunye_elle import METIN as APA_METIN

POWO_KIMLIK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'powo_kimlik.json'), encoding='utf-8'))
MANTAR = ('Amanita', 'Ganoderma', 'Cordyceps', 'Inonotus', 'Lentinula', 'Psilocybe',
          'Cetraria', 'Fucus', 'Laminaria', 'Ascophyllum', 'Chondrus', 'Spirulina',
          'Arthrospira', 'Chlorella', 'Usnea', 'Lobaria', 'Trametes', 'Hericium',
          'Grifola', 'Agaricus', 'Pleurotus', 'Claviceps')


def _guv_aski_en(p):
    """Mirrors guv_aski() in build.py — the 'Generally safe' label is suspended
    (14 Dec 2026). An empty label could read as 'nothing to say'; saying why is
    more honest."""
    if p.get('guv') != 'dusuk':
        return ''
    return ('<p class="aski"><b>Note:</b> The safety label for this plant is '
            'under review. The safety note above applies; until the label is '
            'checked against that note, it should not be read as reassurance.</p>')


_APA_ONBELLEK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                            'kunye_apa.json'), encoding='utf-8'))


def _apa_en(url, yedek):
    """Adres için APA künyesi; bulunamazsa eldeki etiket."""
    if url in APA_ELLE:
        return _tr2en(APA_ELLE[url])
    k = _APA_ONBELLEK.get(url)
    if k and k.get('apa'):
        return _tr2en(k['apa'])
    return _tr2en(APA_METIN.get(yedek, yedek))

def run(G):
    e, short_la, IMG, BASE, OUT, write = G['e'], G['short_la'], G['IMG'], G['BASE'], G['OUT'], G['write']
    ev, duz = G['ev'], G['duz']   # vurgu ve düz metin yardımcıları (build.py)
    NEDEN_EN = G.get('NEDEN_EN') or {}   # id -> İngilizce "neden burada" cümlesi
    P, BR, REG, EK, ETK, DERIN, EXTRA = G['P'], G['BR'], G['REG'], G['EK'], G['ETK'], G['DERIN'], G['D'].get('EXTRA', {})
    YASAL, KORUMA = G['YASAL'], G['KORUMA']
    EMA, NCCIH, OTHER, POWO, BAYTOP = G['EMA'], G['NCCIH'], G['OTHER'], G['POWO'], G['BAYTOP']
    TITCK, TITCK_B = G['TITCK'], G['TITCK_B']   # 14 Ara 2026: monograf kaynakçaya da giriyor
    slug_of, bridge_map, pips, acc, dot = G['slug_of'], G['bridge_map'], G['pips'], G['acc'], G['dot']
    _dot_tr = dot   # Türkçe başlıklı sürüm (yalnızca TR sayfalarda doğru)
    FAV, FONTS, CONTENT_DATE, AUTHOR = G['FAV'], G['FONTS'], G['CONTENT_DATE'], G['AUTHOR']
    taxon_sameas, cite_ld = G['taxon_sameas'], G['cite_ld']   # şemadaki dış kimlikler ve kaynak künyeleri
    import sys; sys.path.insert(0, os.path.join(G['HERE'], 'en'))
    EN = {}
    for n in range(1, 9):
        EN.update(importlib.import_module(f'p{n}').EN)
    from etk_en import ETK_EN
    from derin_en import D_EN
    from guven_en import BKAR_EN
    from rehber_en import R_EN
    from tarif_en import T_EN as T_EN2
    from yazilar_en import Y_EN as Y_EN2
    from motif_en import M_EN as M_EN2
    try:
        from halk_en import H_EN as H_EN2
    except ImportError:
        H_EN2 = {}
    _HSL, _seen = {}, set()
    for _h in G['HIK']:
        if _h['slug'] not in H_EN2: continue
        _s0 = re.sub(r'[^a-z0-9]+', '-', H_EN2[_h['slug']]['baslik'].lower().replace('’', '')).strip('-')[:60].strip('-') or _h['slug']
        _s, _n = _s0, 2
        while _s in _seen: _s = f'{_s0}-{_n}'; _n += 1
        _seen.add(_s); _HSL[_h['slug']] = _s
    from misc_en import ALT_EN, KORUMA_EN, YASAL_EN, YASAL_AD_EN, BR_EN, REG_EN, KAT_EN, KANIT_EN, GUV_EN, KAN_AD_EN, BIO_EN, FAM_EN, LA_TR_EN
    from misc_en import GUV_KISA_EN, GUV_TANIM_EN   # 16 Ara 2026: şerit ve sözlük de buradan
    EN.update(G.get('EN_NEW', {})); ETK_EN.update(G.get('ETK_EN_NEW', {}))
    # 24 Kasım (Eda): İngilizce metin Türkçenin birebir çevirisi olacak. Türkçesi sonradan genişleyip
    # İngilizcesi eski kalan alanların yeni çevirileri en/birebir.py'de; burada asıl metnin üzerine yazılır.
    from birebir import EN_FIX
    for _i, _f in EN_FIX.items():
        if _i in EN: EN[_i] = {**EN[_i], **_f}

    # A5: Türkçe sızıntısı — bölge rozetinin başlığı, familya adı ve Latince ad alanı
    REG_C = G['REG']
    def dot(r): return f'<span class="dot" style="background:var({REG_C[r]["c"]})" title="{e(REG_EN[r])}"></span>'

    def fam_en(p):
        """"Asteraceae (papatyagiller)" -> "Asteraceae (daisy family)"; karşılığı yoksa yalnız Latince."""
        lat = p['fam'].split('(')[0].strip().rstrip(';').strip()
        ek = FAM_EN.get(lat)
        return f'{lat} ({ek})' if ek else lat

    def la_en(p):
        """Latince ad alanındaki Türkçe bağlaçları çevirir ("Sideritis türleri" -> "Sideritis species")."""
        t = p['la']
        for tr, en in LA_TR_EN: t = t.replace(tr, en)
        return t
    def short_la_en(p): return la_en(p).split(',')[0].strip()

    YENI, NEWEST, LOCAL_DAY = G['YENI'], G['NEWEST'], G['LOCAL_DAY']
    missing = [p['id'] for p in P if p['id'] not in EN]
    assert not missing, ('missing English entries', missing)
    # A5: kayıtların İngilizce görünümü — familya ve Latince ad alanındaki Türkçe temizlenir.
    # Kopya üzerinde çalışılır; Türkçe sayfalar zaten yazıldı, asıl kayıtlar değişmez.
    P = [dict(q, fam=fam_en(q), la=la_en(q)) for q in P]
    byId = {p['id']: p for p in P}
    name = lambda p: EN[p['id']]['name']
    PAIRS = {}   # en path -> tr path

    def head(title, desc, path, tr_path, extra='', image=None):
        url = BASE + path; image = image or BASE + '/img/kantaron-960.jpg'
        PAIRS[path] = tr_path
        return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-BMP0ECQ163"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());

  gtag('config', 'G-BMP0ECQ163');
</script>
<meta name="robots" content="max-image-preview:large, max-snippet:-1">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="tr" href="{BASE}{tr_path}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bitki Tabanı">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{image}">
<meta name="theme-color" content="#A3271B">
{FAV}
{FONTS}
<link rel="stylesheet" href="/assets/style.css">
{extra}
</head>
<body>
<div class="wrap{{narrow}}">
'''
    MENU_EN = [('Explore', [('/en/catalog/', 'Catalog', 'kat'), ('/en/bridges/', 'Culture bridges', 'br'), ('/en/regions/', 'Regions of Anatolia', 'regions'), ('/en/harvest-calendar/', 'Harvest calendar', 'calendar'), ('/en/ritual-calendar/', 'Ritual calendar', 'calendar')]),
               ('Guides', [('/en/guides/', 'Herbs by complaint', 'guides'), ('/en/recipes/', 'Herbal tea recipes', 'recipes'), ('/en/concepts/', 'Concept of the day', 'concepts'), ('/en/symbols/', 'Symbols', 'symbols'), ('/en/stories/', 'Stories', 'stories'), ('/en/articles/', 'Articles', 'articles')]),
               ('Bitki Tabanı', [('/en/about/', 'About and method', 'about'), ('https://www.instagram.com/bitkitabani/', 'Instagram', 'ig'), ('https://www.youtube.com/@bitkitabani', 'YouTube', 'yt'), ('/en/account/', 'Account', 'acct'), ('/en/privacy/', 'Privacy', 'priv'), ('mailto:iletisim@bitkitabani.com', 'Contact', 'mail')])]
    def nav(cur, tr_path):
        a = lambda href, label, key: f'<a href="{href}"{" aria-current=\"page\"" if cur == key else ""}{" rel=\"noopener\"" if href.startswith("http") else ""}>{label}</a>'
        groups = ''.join(f'<div class="mgrp"><b>{g}</b>' + ''.join(a(h, l, k) for h, l, k in items) + '</div>' for g, items in MENU_EN)
        return f'''<div class="motif" aria-hidden="true"></div><div class="site-nav"><a class="logo" href="/en/">Bitki <em>Tabanı</em></a><nav class="topnav" aria-label="Main sections">{a("/en/catalog/", "Catalog", "kat")}{a("/en/guides/", "Guides", "guides")}{a("/en/recipes/", "Recipes", "recipes")}<a class="langsw" href="{tr_path}" lang="tr" hreflang="tr">Türkçe</a></nav><div class="navr"><button type="button" class="themebtn" data-l="en" aria-label="Light or dark theme">◐</button><details class="menu"><summary aria-label="Menu"><span class="burger" aria-hidden="true"></span><span class="mlab">Menu</span></summary><nav class="menu-panel" aria-label="Site menu">{groups}<div class="mgrp lang"><a href="{tr_path}" lang="tr" hreflang="tr">Türkçe</a></div></nav></details></div></div>'''
    FOOT = '''<div class="motif indigo" aria-hidden="true"></div>
<footer class="site">
  <!--FOOTNAV-->
  <div>
    <h3>About this site</h3>
    <p>A compilation made for knowledge and curiosity; it is not medical advice. Before using any plant, especially if you take medicines, are pregnant or breastfeeding, talk to a doctor or pharmacist.</p>
    <p>Photos are from Wikimedia Commons under free licences; the author and licence are given on each plant’s page.</p>
  </div>
  <div class="legend">
    <h3>Evidence level</h3>
    <div><span class="pips"><i class="on"></i><i class="on"></i><i class="on"></i></span> Clinical: controlled trials or an approved medicine</div>
    <div><span class="pips"><i class="on"></i><i class="on"></i><i></i></span> Limited: small or few human studies</div>
    <div><span class="pips"><i class="on"></i><i></i><i></i></span> Traditional: no or very few human studies</div>
  </div>
  <div class="legend">
    <h3>Safety</h3>
''' + ''.join(f'    <div><span class="sf {_k}">{GUV_EN[_k]}</span> {GUV_KISA_EN[_k]}</div>\n'
                for _k in ('dusuk', 'orta', 'yuksek')).rstrip('\n') + '''
    <div><span class="lg yasak">Illegal in Türkiye</span> shown with a separate label</div>
  </div>
</footer>
</div>
'''
    FOOT = FOOT.replace('<!--FOOTNAV-->', '<nav class="footnav" aria-label="Site map">' + ''.join(f'<div><h3>{g}</h3><ul>' + ''.join(f'<li><a href="{h}"' + (' rel="noopener"' if h.startswith('http') else '') + f'>{l}</a></li>' for h, l, k in items) + '</ul></div>' for g, items in MENU_EN) + '</nav>')
    def page(title, desc, path, tr_path, body, cur, scripts='', narrow=False, extra='', image=None):
        h = head(title, desc, path, tr_path, extra, image).replace('{narrow}', ' narrow' if narrow else '')
        return h + nav(cur, tr_path) + body + FOOT + '<script src="/assets/theme.js" defer></script><script src="/assets/streak.js" defer></script><script src="/assets/sync.js" defer></script>' + scripts + '\n</body>\n</html>\n'

    def ph(p, size, eager=False):
        m = IMG.get(p['id'])
        if not m: return f'<div class="ph"><span class="ph-mark">{e(short_la(p))}</span></div>'
        w, h = (m['w'], m['h']) if size == 960 else (m.get('w500', 500), m.get('h500', 667))
        load = 'fetchpriority="high"' if eager else 'loading="lazy"'
        src = f'<source type="image/webp" srcset="/img/{p["id"]}-{size}.webp">' if os.path.exists(os.path.join(G['HERE'], 'img', f'{p["id"]}-{size}.webp')) else ''
        return f'<div class="ph loaded"><picture>{src}<img src="/img/{p["id"]}-{size}.jpg" width="{w}" height="{h}" alt="{e(name(p))} ({e(short_la(p))}): {e(ALT_EN.get(p["id"], "plant"))}" {load} decoding="async"></picture></div>'
    def credit(p):
        m = IMG.get(p['id'])
        if not m: return ''
        lic = f'<a href="{e(m["licenseUrl"])}" target="_blank" rel="noopener">{e(m["license"])}</a>' if m.get('licenseUrl') else e(m.get('license', ''))
        parts = [x for x in [e(m.get('artist', '')), lic] if x]
        kaynak = m.get('kaynak') or 'Wikimedia Commons'
        satir = 'Photo: ' + ' · '.join(parts) + f' · <a href="{e(m["page"])}" target="_blank" rel="noopener">{e(kaynak)}</a>'
        return satir + (f' · {e(m.get("notEn") or m.get("not", ""))}' if (m.get('notEn') or m.get('not')) else '')
    def tags(p):
        out = []
        y = YASAL_EN.get(p['id'])
        if y: out.append(f'<span class="lg {y[0]}">{YASAL_AD_EN[y[0]]}</span>')
        k = KORUMA_EN.get(p['id'])
        if k and k.get('rozet'): out.append(f'<span class="lg koruma">{e(k["rozet"])}</span>')
        return f'<div class="tags">{"".join(out)}</div>' if out else ''
    def card(p):
        x = EN[p['id']]
        s = ' '.join([x['name'], p['la'], x['other'], p['fam'], x['part'], x['prep'], x['science'], x['fact']] + [t for u in x['uses'] for t in u] + [KAT_EN[k] for k in p['kat']])
        durum = ([YASAL[p["id"]][0] if YASAL[p["id"]][0] == "yasak" else "kisitli"] if p["id"] in YASAL else []) + (["koruma"] if KORUMA.get(p["id"], {}).get("rozet") else [])
        return f'''<a class="card" href="/en/{p["id"]}/" data-id="{p["id"]}" data-bolge="{" ".join(p["bolge"])}" data-kat="{" ".join(p["kat"])}" data-kanit="{p["kanit"]}" data-guv="{p["guv"]}" data-durum="{" ".join(durum)}" data-s="{e(s)}">
  {ph(p, 500)}
  <div class="body">
    <div class="row"><span class="acc">{acc(p["no"])}</span><span class="regs">{"".join(dot(r) for r in p["bolge"])}</span></div>
    <h2>{e(x["name"])}</h2>
    <div class="latin">{e(p["la"])}</div>
    <div class="fam" lang="la">{e(p["fam"])}</div>
    {tags(p)}
    <div class="foot"><span class="ev" aria-label="Evidence level: {KANIT_EN[p["kanit"]]}">{pips(p["kanit"])} Evidence: {KANIT_EN[p["kanit"]]}</span> <span class="sf {p["guv"]}">{GUV_EN[p["guv"]]}</span></div>
  </div>
</a>'''
    def ref_items(p):
        pid = p['id']; items = []
        for label, url in EMA.get(pid, []):
            if 'ema.europa.eu' in url:
                items.append(('EMA monograph', _apa_en(url, ema_apa_en(label, url)), url))
            else:
                items.append(('Research', _apa_en(url, label), url))
        if pid in NCCIH:
            _u = f'https://www.nccih.nih.gov/health/{NCCIH[pid]}'
            items.append(('NCCIH', nccih_apa_en(NCCIH[pid]), _u))
        for label, url in OTHER.get(pid, []):
            if 'ema.europa.eu' in url: kind = 'EMA report'
            elif any(d in url for d in ('fda.gov', 'unodc.org', 'nobelprize.org', 'ecfr.gov',
                                        'legislation.gov.uk', 'gov.uk', 'inchem.org', 'cancer.gov',
                                        'titck.gov.tr', 'iarc.who.int', 'who.int',
                                        'resmigazete.gov.tr')):
                kind = 'Official source'
            else: kind = 'Research'
            items.append((kind, _apa_en(url, label), url))
        if 'anadolu' in p['bolge'] and any('Anadolu' in w for w, _ in p['kul']):
            items.append(('Book', _tr2en(BAYTOP_APA), ''))
        # Mirrors build.py (14 Dec 2026): the TİTCK monograph was linked in the
        # safety section but missing from the bibliography and the export.
        if pid in TITCK and not any('titck.gov.tr' in (u or '') for _k, _t, u in items):
            _tu = TITCK_B + TITCK[pid][1]
            items.append(('TİTCK monograph',
                          _apa_en(_tu, 'TİTCK. %s.' % TITCK[pid][0].rstrip('.')), _tu))
        nm = POWO.get(pid, short_la(p))
        if nm and not nm.startswith(MANTAR):
            import urllib.parse
            k = POWO_KIMLIK.get(nm) or {}
            if k.get('kimlik'):
                items.append(('Botanical record', powo_apa_en(nm, k.get('yazar')),
                              powo_adres(k['kimlik'])))
            else:
                items.append(('Botanical record', powo_apa_en(nm),
                              'https://powo.science.kew.org/results?q=' + urllib.parse.quote(nm)))
        return items

    def refs(p):
        return '<ol class="refs">' + ''.join((f'<li><span class="kind">{e(k)}</span><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' if u else f'<li><span class="kind">{e(k)}</span><cite>{e(t)}</cite></li>') for k, t, u in ref_items(p)) + '</ol>'

    def toc(html):
        items = []
        def sub(m):
            t = m.group(1); sid = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
            items.append((sid, t)); return f'<section class="sec" id="{sid}"><h2>{t}</h2>'
        html = re.sub(r'<section class="sec"><h2>([^<]+)</h2>', sub, html)
        nav_ = '<nav class="toc" aria-label="On this page"><span class="eyebrow">On this page</span><ol>' + ''.join(f'<li><a href="#{s}">{t}</a></li>' for s, t in items) + '</ol></nav>'
        return html.replace('<!--TOC-->', nav_)

    def map_en(only=None):
        s = bridge_map(only)
        s = s.replace('Kültür köprüleri haritası: Anadolu, Asya, And Dağları, Amazon ve Kuzey Amerika arasındaki bitki bağlantıları', 'Culture bridges map: plant links between Anatolia, Asia, the Andes, the Amazon and North America')
        for i, b in enumerate(BR, 1):
            s = s.replace(f'href="/kopruler/{slug_of(b)}/" class="num" aria-label="Köprü {i}: {e(b["t"])}"', f'href="/en/bridges/{slug_of(b)}/" class="num" aria-label="Bridge {i}: {e(BR_EN[i-1][0])}"')
        LBL = {'Anadolu: üzerlik':'Anatolia: Syrian rue','Amazon: ayahuasca':'Amazon: ayahuasca','Anadolu: sedef otu':'Anatolia: rue','And: ruda':'Andes: ruda','Köyceğiz: sığla':'Köyceğiz: sweetgum',
               'Ekvador kıyısı: palo santo':'Ecuador coast: palo santo','Anadolu: ısırgan':'Anatolia: nettle','And: ortiga':'Andes: ortiga','Kahramanmaraş: salep':'Kahramanmaraş: salep','Junín platosu: maca':'Junín plateau: maca',
               'Anadolu: banotu':'Anatolia: henbane','Amazon: toé':'Amazon: toé','Toroslar: ardıç':'Taurus: juniper','Kırgızistan: arça':'Kyrgyzstan: arça','Kaliforniya: ak adaçayı':'California: white sage',
               'Kahramanmaraş: Maraş otu':'Kahramanmaraş: Maraş otu','Amazon: mapacho':'Amazon: mapacho','Asya: pelin, artemisinin':'Asia: wormwood, artemisinin','And: kınakına':'Andes: cinchona',
               'Anadolu: kına':'Anatolia: henna','Amazon: huito':'Amazon: huito','Uşak: kök boya':'Uşak: madder','Ekvador: achiote':'Ecuador: achiote','Gümüşhane: kuşburnu':'Gümüşhane: rose hip',
               'Amazon: camu camu':'Amazon: camu camu','Asya: efedra':'Asia: ephedra','And: koka':'Andes: coca','Anadolu: kudret narı':'Anatolia: bitter melon','Amazon: sorosi':'Amazon: sorosi',
               'Kore: ginseng':'Korea: ginseng','Akdeniz: adamotu':'Mediterranean: mandrake','Meksika: peyote':'Mexico: peyote','And: San Pedro':'Andes: San Pedro'}
        for k, v in LBL.items():
            s = s.replace(f'>{e(k)}</text>', f'>{e(v)}</text>')
        return s

    DISC = '<aside class="disclaimer" role="note"><b>Not medical advice.</b> This page describes traditional uses as a cultural record and summarises the science; it is not a diagnosis or treatment recommendation. Before using {n} or any other plant, especially if you take medicines, are pregnant or breastfeeding, or have a health condition, talk to your doctor or pharmacist. If you suspect poisoning, call your local poison centre (in Türkiye, UZEM: <b>114</b>).</aside>'
    DATE_TXT = CONTENT_DATE

    # ---------- plant pages ----------
    bridges_of = {}
    for i, b in enumerate(BR, 1):
        for k in (b['a'], b.get('b')):
            if k: bridges_of.setdefault(k, []).append(i)
    for idx, p in enumerate(P):
        pid = p['id']; x = EN[pid]; ek = EK.get(pid, {})
        prev, nxt = P[idx - 1], P[(idx + 1) % len(P)]
        regs_txt = ', '.join(REG_EN[r] for r in p['bolge'])
        first = lambda t: duz(t).split('. ')[0].rstrip('.') + '.'
        y = YASAL_EN.get(pid)
        qa = [(f'What is {x["name"]}?', f'{x["name"]} ({short_la(p)}) is a plant of the {p["fam"]} family. Traditions that use it: {regs_txt}. Part used: {x["part"].lower()}.'),
              (f'What is {x["name"]} used for?', f'Traditional use: {first(x["uses"][0][1])} Scientific evidence: {KANIT_EN[p["kanit"]].lower()}. {first(x["science"])}'),
              (f'Is {x["name"]} safe?', f'Safety label: {GUV_EN[p["guv"]].lower()}. {duz(x["safety"])}' + (f' Legal status: {YASAL_AD_EN[y[0]]}.' if y else ''))]
        kisa = '<section class="kisaca" aria-label="In short"><span class="eyebrow">In short</span>' + ''.join(f'<div class="qa"><h2 class="q">{e(q)}</h2><p>{e(a)}</p></div>' for q, a in qa) + '</section>'
        uses = ''.join(f'<div class="use"><div class="who">{e(w)}</div><p>{e(t)}</p></div>' for w, t in x['uses'])
        sec = lambda h, inner: f'<section class="sec"><h2>{h}</h2>{inner}</section>'
        # 18 Aralık 2026: dahil etme kriterinin bu kayıtta nasıl karşılandığı.
        # Türkçesiyle aynı yerde (geleneksel kullanımdan önce) ve aynı
        # commit'te; İngilizce cümle İngilizce kaydın kendi başlıklarından
        # kuruldu, çeviri yapılmadı.
        _nd_en = (NEDEN_EN.get(pid) or '').strip()
        body_s = (sec('Why this plant is in the catalogue', f'<p>{e(_nd_en)}</p>')
                  if _nd_en else '')
        body_s += sec('Traditional use', f'<div class="uses">{uses}</div>')
        _ad_en = []
        if p.get('kabul_ad'):
            _ad_en.append(('Accepted name', f'<i lang="la">{e(p["kabul_ad"])}</i>'
                           + (f' {e(p["yazar"])}' if p.get('yazar') else '')))
        if p.get('sinonim'):
            _ad_en.append(('Name used in the sources', f'<i lang="la">{e(p["sinonim"])}</i>'))
        if p.get('otorite'):
            _ad_en.append(('Authority', e(p['otorite'])
                           + (f' · checked {e(p["otorite_tarih"])}' if p.get('otorite_tarih') else '')))
        if _ad_en:
            body_s += sec('Nomenclature', '<dl class="kv">'
                          + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in _ad_en) + '</dl>')
        if ek:
            body_s += sec('In nature', f'<dl class="meta wide"><div><dt>Where it grows</dt><dd>{e(x["habitat"])}</dd></div><div><dt>Harvest season</dt><dd>{e(x["season"])}</dd></div><div><dt>Local names</dt><dd>{e(x["local"])}</dd></div></dl>')
            _cf = (x.get('confusion') or '').strip(); _cb = BKAR_EN.get(pid, '')
            if _cf or _cb:
                body_s += sec('Mix-up risk', '<div class="callout orta">' + (f'<p>{e(_cf)}</p>' if _cf else '') + (f'<p>{e(_cb)}</p>' if _cb else '') + '</div>')
        body_s += sec('Preparation', f'<p>{ev(x["prep"])}</p>') + sec('What science says', f'<p>{ev(x["science"])}</p>')
        faq = []
        if pid in D_EN:
            dd = D_EN[pid]
            rows = ''.join(f'<tr><th scope="row">{e(i)}</th><td><span class="kv {k}">{KAN_AD_EN[k]}</span></td><td>{e(n)}</td></tr>' for i, k, n in dd['iddia'])
            body_s += sec('How strong is the evidence?', f'<p class="muted-s">Claims often repeated online about {e(x["name"])}, and what science says today.</p><div class="tablewrap"><table class="cmp etk kanit"><thead><tr><th scope="col">Claim</th><th scope="col">Evidence</th><th scope="col">Note</th></tr></thead><tbody>{rows}</tbody></table></div>')
            body_s += sec('Common mistakes', '<ul class="hatalar">' + ''.join(f'<li>{e(h)}</li>' for h in dd['hata']) + '</ul>')
            body_s += sec('Frequently asked', '<div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in dd['sss']) + '</div>')
            faq = dd['sss']
        body_s += sec('Safety', f'<div class="callout {p["guv"]}"><div class="lvl">{GUV_EN[p["guv"]]}</div><p>{ev(x["safety"])}</p>{_guv_aski_en(p)}</div>')
        if pid in ETK_EN:
            rows = ''.join(f'<tr><th scope="row">{e(g)}</th><td>{ev(w)}</td></tr>' for g, w in ETK_EN[pid])
            body_s += sec('Drug interactions', f'<div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">Medicine or substance</th><th scope="col">Why it matters</th></tr></thead><tbody>{rows}</tbody></table></div><p class="muted-s">This list is not complete. If you take regular medication, ask your pharmacist or doctor before trying {e(x["name"])}.</p>')
        if y:
            body_s += sec('Legal status', f'<div class="callout {"yuksek" if y[0] == "yasak" else "orta"}"><div class="lvl">{YASAL_AD_EN[y[0]]}</div><p>{e(y[1])}</p>' + (f'<p><b>Other countries:</b> {e(x["legal"])}</p>' if x.get('legal') else '') + '<p class="muted-s">Laws differ by country; check local rules before travelling with or buying any plant product.</p></div>')
        elif x.get('legal'):
            # 28 Kasım 2026: kayıt düzeyi `yasal` alanı build_en'de hiç
            # kullanılmıyordu. Türkiye rozeti olmayan ama uluslararası bir
            # yasal notu olan kayıtta (kırmızı melek borazanı) Türkçe sayfada
            # bölüm vardı, İngilizce sayfada hiç yoktu. İngilizce metin
            # kaydın en['legal'] alanından gelir; Türkçe metin asla basılmaz.
            body_s += sec('Legal status', f'<div class="callout orta"><p>{e(x["legal"])}</p><p class="muted-s">Laws differ by country; check local rules before travelling with or buying any plant product.</p></div>')
        k = KORUMA_EN.get(pid)
        if k:
            rows = ''.join(f'<div><dt>{lab}</dt><dd>{e(v)}</dd></div>' for lab, v in [('IUCN', k.get('iucn')), ('CITES', k.get('cites')), ('Note', k.get('not_')), ('Alternative', k.get('alternatif'))] if v)
            body_s += sec('Conservation', f'<dl class="meta wide">{rows}</dl>')
        if pid in bridges_of:
            body_s += sec('Culture bridge', ''.join(f'<p><b>{e(BR_EN[i-1][0])}.</b> {e(BR_EN[i-1][1])} <a class="cta" href="/en/bridges/{slug_of(BR[i-1])}/">Read the comparison →</a></p>' for i in bridges_of[pid]))
        rel = [byId[r] for r in dict.fromkeys(EXTRA.get(pid, [])) if r in byId and r != pid]
        def sim(q): return 2 * len(set(q['bolge']) & set(p['bolge'])) + len(set(q['kat']) & set(p['kat'])) + (2 if q['fam'] == p['fam'] else 0)
        similar = rel[:1] + sorted((q for q in P if q['id'] != pid and q not in rel), key=lambda q: (-sim(q), q['no']))[:3 - len(rel[:1])]
        if rel:
            body_s += '<section class="sec"><h2>Related plants in other cultures</h2><div class="related">' + ''.join(f'<a class="chip" href="/en/{q["id"]}/">{"".join(dot(r) for r in q["bolge"])}{e(name(q))}</a>' for q in rel) + '</div></section>'
        from birebir import MOTIF_NOT
        _mb = []
        for m, n in G['MOTIF_BITKI'].get(pid, []):
            if m['slug'] in M_EN2 and pid in (M_EN2[m['slug']].get('notes') or {}):
                _mb.append((m, f'/en/symbols/{M_EN2[m["slug"]]["slug"]}/', M_EN2[m['slug']]['ad'], M_EN2[m['slug']]['notes'][pid], ''))
            elif (m['slug'], pid) in MOTIF_NOT:
                _ad, _nt = MOTIF_NOT[(m['slug'], pid)]
                _mb.append((m, f'/semboller/{m["slug"]}/', _ad, _nt, ' lang="tr" hreflang="tr"'))
        if _mb:
            body_s += ('<section class="sec"><h2>Symbol in culture</h2><p class="muted-s">It is not claimed that the motif depicts this plant; '
                       'what the link is is written on each line.</p><ul class="motif-bag">'
                       + ''.join(f'<li><a class="mb-a" href="{u}"{hl}>'
                                 + G['motif_svg'](m).replace(f'aria-label="{e(m["ad"])} motifi çizimi"', f'aria-label="{e(ad)} motif drawing"').replace(f'{e(m["ad"])} motifi</title>', f'{e(ad)} motif</title>')
                                 + f'<b>{e(ad)}</b></a><span>{e(nt)}{" (Symbol page in Turkish.)" if hl else ""}</span></li>' for m, u, ad, nt, hl in _mb)
                       + '</ul></section>')
        _rm = [(f'/en/guides/{R_EN[k["slug"]]["slug"]}/', 'Guide: ' + R_EN[k['slug']]['kisa']) for k in G['KONULAR'] if k['slug'] in R_EN and any(x == pid for x, _ in k['bitkiler']) and sum(1 for z, _ in k['bitkiler'] if z in byId) >= 2]
        _rm += [(f'/en/recipes/{T_EN2[t["slug"]]["slug"]}/', 'Recipe: ' + T_EN2[t['slug']]['ad']) for t in G['LIVE_T'] if t['bitki'] == pid and t['slug'] in T_EN2]
        _rm += [(f'/en/articles/{Y_EN2[y["slug"]]["slug"]}/', 'Article: ' + Y_EN2[y['slug']]['baslik']) for y in G['YAZILAR'] if y['slug'] in Y_EN2 and pid in y['bitkiler']]
        if False: _rm += [(f'/en/symbols/{M_EN2[m["slug"]]["slug"]}/', 'Symbol: ' + M_EN2[m['slug']]['ad']) for m in G['MOTIFLER'] if m['slug'] in M_EN2 and any(x == pid for x, _ in m['bitkiler'])]
        _rm += [(f'/en/stories/{_HSL[h["slug"]]}/', 'Story: ' + H_EN2[h['slug']]['baslik']) for h in G['HIK'] if h['slug'] in H_EN2 and h['slug'] in _HSL and G['_hik_bitki'](h) == pid][:3]
        if p['guv'] == 'yuksek' or pid in BKAR_EN: _rm.append(('/en/guides/poisonous-plants/', 'Poisonous plants and look-alikes'))
        if _rm:
            body_s += '<section class="sec"><h2>Read more</h2><div class="brlinks">' + ''.join(f'<a class="chip" href="{u}">{e(t)}</a>' for u, t in _rm) + '</div></section>'
        body_s += f'<section class="sec"><h2>Similar plants</h2><div class="grid sim">{"".join(card(q) for q in similar)}</div></section>'
        # B4: kayıtlar arası bağ — aynı bölge ve kullanımdan komşular (TR tarafıyla aynı hesap)
        _ks = [q for q in G['komsular'](pid) if q in EN]
        if _ks:
            _kc = ''.join(f'<a class="chip" href="/en/{q}/">{e(name(byId[q]))}</a>' for q in _ks)
            body_s += ('<section class="sec"><h2>Same region and use</h2>'
                       '<p class="muted-s">Other records from the same culture area and the same use.</p>'
                       f'<nav class="chips">{_kc}</nav></section>')
        body_s += sec('Sources', refs(p))
        meta = f'''<dl class="meta"><div><dt>Other names</dt><dd>{e(x["other"])}</dd></div><div><dt>Part used</dt><dd>{e(x["part"])}</dd></div><div><dt>Region</dt><dd>{"<br>".join(dot(r) + " " + e(REG_EN[r]) for r in p["bolge"])}</dd></div><div><dt>Use</dt><dd>{", ".join(KAT_EN[c] for c in p["kat"])}</dd></div></dl>'''
        body = f'''
<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/catalog/">Catalog</a><span>/</span><span>{e(x["name"])}</span></nav>
<article class="sheet">
  <header class="sheet-head">
    <div class="titles">
      <span class="eyebrow">{acc(p["no"])} · <span lang="la">{e(p["fam"])}</span></span>
      <h1>{e(x["name"])}</h1>
      <span class="latin">{e(p["la"])}</span>
      <div class="badges"><span class="ev">{pips(p["kanit"])} Evidence: {KANIT_EN[p["kanit"]]}</span> <span class="sf {p["guv"]}">{GUV_EN[p["guv"]]}</span>{tags(p).replace('<div class="tags">','').replace('</div>','')}</div>
      <p class="intro">{ev(x["fact"])}</p>
      {meta}
    </div>
    <figure class="photo">{ph(p, 960, eager=True)}<figcaption>{credit(p)}</figcaption></figure>
  </header>
  {kisa}
  <!--TOC-->
  {body_s}
  {DISC.format(n=e(x["name"]))}
  <p class="updated">Written by <a href="/en/about/#author">Edanaz Tınmazlar</a> · Last reviewed: <time datetime="{CONTENT_DATE}">{DATE_TXT}</time> · <a href="/{pid}/" lang="tr">Türkçe</a></p>
  <div class="sheet-foot"><div class="pager"><a href="/en/{prev["id"]}/">← {e(EN[prev["id"]]["name"])}</a><a href="/en/{nxt["id"]}/">{e(EN[nxt["id"]]["name"])} →</a></div></div>
</article>
'''
        body = toc(body)
        title = (f'{x["name"]}: what it is, effects and toxicity' if p['guv'] == 'yuksek' else f'{x["name"]}: uses, benefits and side effects')
        if len(title) < 46: title += ' | Bitki Tabanı'
        desc = f'{x["name"]} ({short_la(p)}): {first(x["uses"][0][1])} Evidence: {KANIT_EN[p["kanit"]].lower()}. Safety notes and sources.'
        desc = desc if len(desc) <= 160 else desc[:157].rsplit(' ', 1)[0] + '…'
        ld = [{"@context":"https://schema.org","@type":"Article","headline":f'{x["name"]} ({short_la(p)})',"inLanguage":"en","author":{**AUTHOR, 'url': BASE + '/en/about/#author', 'jobTitle': 'Artist and herbalist'},
               "about":{"@type":"Taxon","name":short_la(p),"alternateName":[x['name'], p['tr']],**({"sameAs":_s} if (_s := taxon_sameas(p)) else {})},"citation":cite_ld(ref_items(p)),"description":desc,"dateModified":CONTENT_DATE,"url":f'{BASE}/en/{pid}/',
               "image":(f'{BASE}/img/{pid}-960.jpg' if pid in IMG else None),"publisher":{"@type":"Organization","name":"Bitki Tabanı","url":BASE+"/"}},
              {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/en/"},{"@type":"ListItem","position":2,"name":"Catalog","item":BASE+"/en/catalog/"},{"@type":"ListItem","position":3,"name":x['name'],"item":f'{BASE}/en/{pid}/'}]},
              {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in qa + list(faq)]}]
        write(f'/en/{pid}/', page(title, desc, f'/en/{pid}/', f'/{pid}/', body, 'plant', narrow=True,
              extra=''.join(f'<script type="application/ld+json">{json.dumps(z, ensure_ascii=False)}</script>' for z in ld), image=(f'{BASE}/img/{pid}-960.jpg' if pid in IMG else None)))

    # ---------- catalog ----------
    cnt = lambda fn: sum(1 for p in P if fn(p))
    regs = [k for k in REG if cnt(lambda p, k=k: k in p['bolge']) >= 3]
    durum = [('yasak', 'Illegal in Türkiye', lambda p: YASAL.get(p['id'], ('',))[0] == 'yasak'),
             ('kisitli', 'Restricted or licensed in Türkiye', lambda p: YASAL.get(p['id'], ('',))[0] in ('kisitli', 'lisansli')),
             ('koruma', 'Needs protection', lambda p: bool(KORUMA.get(p['id'], {}).get('rozet')))]
    groups = [('bolge','Region',[(k,REG_EN[k],dot(k),cnt(lambda p,k=k: k in p['bolge'])) for k in regs]),
              ('kat','Use',[(k,v,'',cnt(lambda p,k=k: k in p['kat'])) for k,v in KAT_EN.items()]),
              ('kanit','Evidence',[(k,v,pips(k),cnt(lambda p,k=k: p['kanit']==k)) for k,v in KANIT_EN.items()]),
              ('guv','Safety',[(k,v,f'<span class="dot" style="background:var(--s-{k})"></span>',cnt(lambda p,k=k: p['guv']==k)) for k,v in GUV_EN.items()]),
              ('durum','Legal and conservation',[(k,v,'',cnt(fn)) for k,v,fn in durum])]
    filters = ''.join(f'<div class="fgroup"><span>{lab}</span><div class="chips">' + ''.join(f'<button type="button" class="chip" data-g="{g}" data-k="{k}" aria-pressed="false">{ic}{e(v)} <span class="n">{n}</span></button>' for k,v,ic,n in opts) + '</div></div>' for g,lab,opts in groups)
    srt = sorted(P, key=lambda p: EN[p['id']]['name'].lower())
    kat = f'''
<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Catalog</span></nav>
<header class="page-head"><span class="eyebrow">{len(P)} entries</span><h1>Plant catalog</h1><p>Filter every plant by region, use, evidence level, safety and legal status. Your filters are written to the address bar, so you can share the link.</p></header>
<section class="sec" id="criterion"><h2>Which plants are in this catalogue?</h2>
<p>A plant enters the catalogue if its ritual or medicinal use is <b>documented in at least one tradition, with a citable source</b>. What holds the records together is comparison rather than geography: that is why a plant from the Amazon sits beside one from Anatolia. This is <b>not a regional flora</b> — it makes no claim to list the plants of any one geography exhaustively. Each record’s own page shows which traditions are documented, with the sources.</p></section>
<section style="display:flex;flex-direction:column;gap:18px" aria-label="Catalog">
  <div class="controls">
    <label class="search" for="q"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" stroke="currentColor" stroke-width="2" fill="none"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
      <input id="q" type="search" placeholder="Search plants, Latin names, uses… (e.g. evil eye, cough, incense)" autocomplete="off" aria-label="Search plants"></label>
    <details class="fbox"><summary>Filters <span class="fcount" hidden></span></summary><div class="fgroups">{filters}<p class="muted-s">A plant may be recorded in more than one region and more than one use, so the group counts add up to more than the {len(P)} plants in the catalogue.</p></div></details>
  </div>
  <div class="resultbar"><span id="count" aria-live="polite" data-tpl="Showing {{n}} of {{t}} entries">Showing {len(P)} of {len(P)} entries</span><button class="linkbtn" id="reset" type="button" hidden>Clear filters</button></div>
  <div class="grid">{"".join(card(p) for p in srt)}</div>
  <div class="empty" id="empty" hidden>No plants match these filters. Try removing a filter or a different word.</div>
</section>'''
    ldk = {"@context":"https://schema.org","@type":"CollectionPage","name":"Plant catalog","url":BASE+"/en/catalog/","inLanguage":"en","mainEntity":{"@type":"ItemList","numberOfItems":len(P),"itemListElement":[{"@type":"ListItem","position":i+1,"url":f'{BASE}/en/{p["id"]}/',"name":EN[p['id']]['name']} for i,p in enumerate(srt)]}}
    write('/en/catalog/', page(f'Plant catalog: {len(P)} medicinal and ritual plants | Bitki Tabanı', f'Filter {len(P)} medicinal and ritual plants from Anatolia, Asia, the Andes, the Amazon and North America by region, use, evidence and safety.', '/en/catalog/', '/katalog/', kat, 'kat', '<script src="/assets/catalog.js" defer></script>', extra=f'<script type="application/ld+json">{json.dumps(ldk, ensure_ascii=False)}</script>'))

    # ---------- bridges ----------
    def mini(p):
        return f'<a class="mini" href="/en/{p["id"]}/"><span class="where">{"".join(dot(r) for r in p["bolge"])} {e(" · ".join(REG_EN[r] for r in p["bolge"]))}</span><b>{e(name(p))}</b><span class="latin">{e(p["la"])}</span></a>'
    items = []
    for i, b in enumerate(BR, 1):
        a = byId[b['a']]; c = byId.get(b.get('b')) if b.get('b') else None
        t, d = BR_EN[i-1]
        txt = f'<div class="txt"><h2><span class="bn">{i}</span><a href="/en/bridges/{slug_of(b)}/">{e(t)}</a></h2><p>{e(d)}</p><p><a class="cta" href="/en/bridges/{slug_of(b)}/">Read the comparison →</a></p></div>'
        items.append(f'<article class="bridge" id="kopru-{i}" data-i="{i}" tabindex="-1">{mini(a)}<span class="arrow" aria-hidden="true">↔</span>{mini(c)}{txt}</article>' if c else f'<article class="bridge single" id="kopru-{i}" data-i="{i}" tabindex="-1">{mini(a)}<span class="note">One plant, several cultures</span>{txt}</article>')
    brp = f'''<header class="page-head"><span class="eyebrow">{len(BR)} comparisons</span><h1>Culture bridges</h1><p>Cultures thousands of kilometres apart have often used the same molecules, or the same plant, for similar troubles. Each arc on the map is a bridge; hover over it or pick one from the list below.</p></header>
<figure class="mapwrap">{map_en()}<figcaption>Map: Natural Earth (public domain), Natural Earth projection. Dots show the region, not an exact collection site.</figcaption></figure>
<div class="bridges">{"".join(items)}</div>'''
    write('/en/bridges/', page(f'Culture bridges map: {len(BR)} plant comparisons | Bitki Tabanı', f'{len(BR)} culture bridges between Anatolia, Asia, the Andes, the Amazon and North America: Syrian rue and ayahuasca, ephedra and coca, salep and maca, side by side.', '/en/bridges/', '/kopruler/', brp, 'br', '<script src="/assets/kopruler.js" defer></script>'))
    for i, b in enumerate(BR, 1):
        slug = slug_of(b); a = byId[b['a']]; c = byId.get(b.get('b')) if b.get('b') else None
        ps = [a] + ([c] if c else []); t, d = BR_EN[i-1]
        tn = f'{name(a)} and {name(c)}' if c else name(a)
        yas = lambda q: YASAL_AD_EN[YASAL_EN[q['id']][0]] if q['id'] in YASAL_EN else 'No specific restriction'
        rows = [('Latin name', lambda q: f'<i>{e(q["la"])}</i>'), ('Family', lambda q: e(q['fam'])), ('Region', lambda q: ', '.join(e(REG_EN[r]) for r in q['bolge'])),
                ('Part used', lambda q: e(EN[q['id']]['part'])), ('Use', lambda q: ', '.join(KAT_EN[k] for k in q['kat'])), ('Scientific evidence', lambda q: KANIT_EN[q['kanit']]),
                ('Safety', lambda q: f'<span class="sf {q["guv"]}">{GUV_EN[q["guv"]]}</span>'), ('Legal status in Türkiye', yas)]
        th = '<tr><th scope="col"></th>' + ''.join(f'<th scope="col"><a href="/en/{q["id"]}/">{e(name(q))}</a></th>' for q in ps) + '</tr>'
        tb = ''.join('<tr><th scope="row">' + lab + '</th>' + ''.join(f'<td>{fn(q)}</td>' for q in ps) + '</tr>' for lab, fn in rows)
        blocks = ''.join(f'<section class="sec"><h2>{e(name(q))}</h2><div class="uses">' + ''.join(f'<div class="use"><div class="who">{e(w)}</div><p>{e(tx)}</p></div>' for w, tx in EN[q['id']]['uses']) + f'</div><p><b>Science:</b> {e(EN[q["id"]]["science"])}</p><p><b>Safety:</b> {e(EN[q["id"]]["safety"])}</p><p><a class="cta" href="/en/{q["id"]}/">Full {e(name(q))} page →</a></p></section>' for q in ps)
        others = ''.join(f'<li><a href="/en/bridges/{slug_of(z)}/">{e(BR_EN[j][0])}</a></li>' for j, z in enumerate(BR) if z is not b)
        kay_br = ('<section class="sec"><h2>Sources</h2>'
                  '<p class="muted-s">This comparison rests on the plant records below; the historical and chemical claims are supported by each record\'s own sources.</p>'
                  + ''.join(f'<h3>{e(name(q))} <span class="muted-s" lang="la">{e(q["la"])}</span></h3>{refs(q)}' for q in ps)
                  + '</section>')
        # A3: sayfa görselsizdi; karşılaştırılan bitkilerin fotoğrafları gövdeye konur
        _shots = ''.join(f'<figure class="brshot"><a href="/en/{q["id"]}/">{ph(q, 500)}</a>'
                         f'<figcaption><b>{e(name(q))}</b> <i lang="la">{e(short_la(q))}</i>'
                         f'{("<span class=muted-s>" + credit(q) + "</span>") if q["id"] in IMG else ""}</figcaption></figure>' for q in ps)
        shots = f'<div class="brshots cols{len(ps)}">{_shots}</div>' if any(q['id'] in IMG for q in ps) else ''
        pv, nx = BR[i-2], BR[i % len(BR)]
        body = f'''
<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/bridges/">Culture bridges</a><span>/</span><span>{e(t)}</span></nav>
<article class="sheet">
<header class="page-head"><span class="eyebrow">Culture bridge {i} · {e(tn)}</span><h1>{e(t)}</h1><p>{e(d)}</p></header>
{shots}
<figure class="mapwrap">{map_en(only=i)}<figcaption>Map: Natural Earth (public domain). Dots show the region, not an exact collection site.</figcaption></figure>
<section class="sec"><h2>Side by side</h2><div class="tablewrap"><table class="cmp"><thead>{th}</thead><tbody>{tb}</tbody></table></div></section>
{blocks}
{kay_br}
{DISC.format(n="these plants")}
<p class="updated">Last reviewed: <time datetime="{CONTENT_DATE}">{DATE_TXT}</time> · <a href="/kopruler/{slug}/" lang="tr">Türkçe</a></p>
<section class="sec"><h2>Other bridges</h2><ul class="otherlist">{others}</ul></section>
<div class="sheet-foot"><a class="cta" href="/en/bridges/">All bridges and the map →</a><div class="pager"><a href="/en/bridges/{slug_of(pv)}/">← {e(BR_EN[BR.index(pv)][0])}</a><a href="/en/bridges/{slug_of(nx)}/">{e(BR_EN[BR.index(nx)][0])} →</a></div></div>
</article>'''
        _br_ld = {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": (f'{tn}: ' + d)[:200], "inLanguage": "en",
                  "url": f'{BASE}/en/bridges/{slug}/', "author": AUTHOR, "dateModified": CONTENT_DATE,
                  "about": [{"@type": "Taxon", "name": short_la(q), "alternateName": name(q), **({"sameAs": _s} if (_s := taxon_sameas(q)) else {})} for q in ps],
                  "citation": cite_ld([_it for q in ps for _it in ref_items(q)]),
                  "isPartOf": {"@type": "WebSite", "name": "Bitki Tabanı", "url": BASE + "/"}}
        write(f'/en/bridges/{slug}/', page(f'{t}: {tn} | Bitki Tabanı', (f'{tn}: ' + d)[:157], f'/en/bridges/{slug}/', f'/kopruler/{slug}/', body, 'br', narrow=True, image=(f'{BASE}/img/{a["id"]}-960.jpg' if a['id'] in IMG else None),
              extra='<script type="application/ld+json">' + json.dumps(_br_ld, ensure_ascii=False) + '</script>'))

    # ---------- about ----------
    about = f'''<header class="page-head"><span class="eyebrow">About</span><h1>What is Bitki Tabanı?</h1><p>Bitki Tabanı (“plant base” in Turkish) is an independent, non-commercial ethnobotanical record of plants used for healing and ritual across cultures. It aims to spark curiosity and to set traditional knowledge side by side with today’s science. The main edition is in Turkish; this is the English edition.</p></header>
<section class="sec" id="author"><h2>Who writes it</h2><p>{BIO_EN}</p><p><a href="https://www.instagram.com/teda.naz/" rel="me noopener">Instagram</a></p></section>
<section class="sec"><h2>Sources we use</h2><ol class="srclist"><li><b>Official herbal assessments:</b> monographs of the European Medicines Agency’s Committee on Herbal Medicinal Products (EMA/HMPC) and summaries of the US National Center for Complementary and Integrative Health (NCCIH).</li><li><b>Systematic reviews and clinical trials:</b> Cochrane reviews and peer-reviewed journals indexed in PubMed.</li><li><b>Names and classification:</b> Kew’s Plants of the World Online (POWO).</li><li><b>Conservation and trade:</b> the IUCN Red List and CITES.</li><li><b>Legal status:</b> official legislation and UNODC publications.</li><li><b>Traditional use:</b> ethnobotanical field studies and academic books; for Anatolia, Turhan Baytop’s <i>Türkiye’de Bitkiler ile Tedavi</i>.</li></ol><p>Wikipedia, news sites, and pages of herb shops and supplement sellers are not used as sources.</p></section>
<section class="sec"><h2>Evidence levels</h2><dl class="meta wide"><div><dt>Clinical</dt><dd>Controlled human trials or an officially approved medicinal use.</dd></div><div><dt>Limited</dt><dd>Small or few human studies; promising but not conclusive.</dd></div><div><dt>Traditional</dt><dd>Use is culturally documented, but there are no or very few human studies. This does not mean the plant does not work; it means science does not yet know.</dd></div></dl></section>
<section class="sec"><h2>Safety labels</h2><dl class="meta wide">{''.join(f'<div><dt>{GUV_EN[_k]}</dt><dd>{GUV_TANIM_EN[_k]}</dd></div>' for _k in ('dusuk', 'orta', 'yuksek'))}</dl><p>Legal status is shown separately from safety: a plant can be poisonous without being illegal, and illegal without being poisonous.</p></section>
<section class="sec"><h2>How entries are checked</h2><p>Each entry is written by one person; at the moment no independent expert or pharmacist reviews them. That is why every claim is tied to a source listed at the bottom of the page, so any reader can check it. Medical information comes from official assessments (EMA, NCCIH) and systematic reviews; health claims without a source are not written. If a pharmacist or pharmacognosy expert joins as a reviewer, their name will be shown here and on the entries they review.</p></section>
<section class="sec"><h2>Respect for traditional knowledge</h2><p>Traditional uses are described with the names and context of the communities that keep them alive, using specific names such as Shipibo or Huichol rather than generalisations. Sacred and ceremonial uses are recorded as culture, not as advice.</p></section>
<section class="sec"><h2>Independence</h2><p>Bitki Tabanı sells nothing, carries no ads, uses no affiliate links and takes no money from any company. Corrections are welcome at <a href="mailto:iletisim@bitkitabani.com">iletisim@bitkitabani.com</a>.</p></section>'''
    write('/en/about/', page('About and method | Bitki Tabanı', 'Who writes Bitki Tabanı, which sources it uses, and how evidence levels and safety labels are set.', '/en/about/', '/yontem/', about, 'about', narrow=True))

    # ---------- account and privacy ----------
    hz = f"""<header class="page-head"><span class="eyebrow">Account</span><h1>Keep your progress</h1><p>Sign in with Google and the plants you have learned, your streak and your riddle results are saved to your account, so you see the same progress on your phone and computer. Everything also works without signing in; it then stays in this browser only.</p></header>
<div id="acct" data-client="{e(G['GOOGLE_CLIENT_ID'])}" data-lang="en">
<div class="stats"><span>Learned <strong id="stLearned">0</strong></span><span>Streak <strong id="stStreak">0</strong> days</span><span>Riddles <strong id="stGames">0</strong> days</span></div>
<section class="sec" id="acctOut"><h2>Sign in</h2><div id="gbtn"></div><p class="muted-s">Only your Google account ID is stored; your email, name and photo are not. Details on the <a href="/en/privacy/">privacy</a> page.</p></section>
<section class="sec" id="acctIn" hidden><h2>Signed in</h2><p>Your progress is syncing with this account.</p><p class="btnrow"><button type="button" class="learn" id="logout">Sign out</button> <button type="button" class="learn danger" id="del">Delete my account data</button></p></section>
<p class="muted-s" id="acctMsg" role="status"></p>
</div>"""
    write('/en/account/', page('Account | Bitki Tabanı', 'Sign in with Google to keep the plants you have learned, your streak and riddle results on all your devices.', '/en/account/', '/hesap/', hz, 'acct', '<script src="/assets/hesap.js" defer></script>', narrow=True, extra='<meta name="robots" content="noindex, follow">'))
    pv = """<header class="page-head"><span class="eyebrow">Privacy</span><h1>What do we store?</h1><p>In short: very little. Bitki Tabanı shows no ads, does not track you across sites and sells no data.</p></header>
<section class="sec"><h2>Visit counts</h2><p>We use Cloudflare Web Analytics to see how many people read which page. It sets no cookies, does not identify you and does not track you across sites; it keeps only aggregate numbers (for example how often a page was viewed and which country visitors came from).</p></section>
<section class="sec"><h2>If you do not sign in</h2><p>The plants you mark as learned, your streak and your riddle guesses stay only in your own browser’s storage (localStorage). Nothing reaches us. If you clear your browser data, they are gone.</p></section>
<section class="sec"><h2>If you sign in with Google</h2><p>Google sends us an identity token on your behalf. From it we keep only your Google account ID (a random-looking number). Your email address, name and profile photo are not stored.</p><p>With that ID we store the plants you marked as learned, the days of your streak and your riddle guesses. A cookie valid for 180 days, used only for this, remembers your session.</p><p>Data is kept on Cloudflare’s servers. Google’s own <a href="https://policies.google.com/privacy" rel="noopener">privacy policy</a> applies to Google sign-in.</p></section>
<section class="sec"><h2>Deletion</h2><p>The “Delete my account data” button on the <a href="/en/account/">Account</a> page deletes all stored progress immediately. You can also remove Bitki Tabanı’s access from your Google account at any time.</p></section>
<section class="sec"><h2>Your rights</h2><p>Under Türkiye’s Personal Data Protection Law (KVKK, No. 6698) you have the right to ask about, correct and delete your data. The delete button lets you exercise that right in one click.</p></section>"""
    write('/en/privacy/', page('Privacy | Bitki Tabanı', 'What Bitki Tabanı stores: nothing if you do not sign in; with Google sign-in, only your account ID and your progress.', '/en/privacy/', '/gizlilik/', pv, '', narrow=True))

    # ---------- home ----------
    REG_TXT = {'anadolu': 'Smoke against the evil eye, Anatolian folk healing and plants of the Mediterranean.', 'asya': 'Shamanic smoke of the steppe, Chinese medicine and the roots of Siberia.',
               'and': 'Coca leaf, the San Pedro cactus and cleansing herbs of the high Andes.', 'amazon': 'Ayahuasca, huito body paint and the forest’s teacher plants.', 'kamerika': 'White sage, peyote and the healing plants of the prairies.', 'avrupa': 'Mistletoe of the druids, St John’s wort of Midsummer and the herbs of Celtic and Norse Europe.',
               'afrika': 'Devil’s claw and umckaloabo root: the healing plants of southern Africa.',
               'okyanusya': 'Tea tree and the healing traditions of Australia and the Pacific.'}
    regcards = ''.join(f'<a class="regcard" href="/en/catalog/?bolge={k}"><span class="eyebrow">{dot(k)} {e(REG_EN[k])}</span><b>{cnt(lambda p,k=k: k in p["bolge"])} plants</b><span>{REG_TXT[k]}</span></a>' for k in regs)
    FEAT = ['uzerlik','ayahuasca','salep','maca','kantaron','koka','kina','huito','safran','guarana','sigla','peyote']
    AYL = ['January','February','March','April','May','June','July','August','September','October','November','December']
    newband_en = ''
    if NEWEST:
        q = byId[NEWEST[0]]; d0 = YENI[q['id']]
        lab = 'Added today' if d0 == LOCAL_DAY else 'Added yesterday' if (LOCAL_DAY - d0).days == 1 else f'Latest addition · {d0.day} {AYL[d0.month-1]}'
        prev = ''.join(f'<li><a href="/en/{i}/">{e(EN[i]["name"])}</a> <span class="mono-d">{YENI[i].day} {AYL[YENI[i].month-1][:3]}</span></li>' for i in NEWEST[1:5])
        im = f'<div class="ph"><img src="/img/{q["id"]}-500.jpg" alt="" width="500" height="667" loading="lazy"></div>' if q['id'] in IMG else ''
        newband_en = f'''<section class="newband"><a class="nb-main" href="/en/{q["id"]}/">{im}<span class="nb-txt"><span class="eyebrow">{lab}</span><b>{e(EN[q["id"]]["name"])}</b><i>{e(short_la(q))}</i><span class="nb-fact">{e(EN[q["id"]]["fact"])}</span><span class="cta small">Read the entry →</span></span></a><div class="nb-side"><p class="nb-say"><b>A new plant every day.</b> The catalog grows by one entry every night.</p>{('<ul class="nb-list">' + prev + '</ul>') if prev else ''}<p class="nb-links"><a href="https://www.instagram.com/bitkitabani/" rel="noopener">Daily on Instagram →</a> · <a href="https://www.youtube.com/@bitkitabani" rel="noopener">Shorts on YouTube →</a></p></div></section>'''
    home = f'''
<header class="top">
  <div class="brand">
    <span class="eyebrow">Ethnobotanical record</span>
    <h1 class="wordmark">Bitki <em>Tabanı</em></h1>
    <p class="lede">{len(P)} healing and ritual plants from Anatolia, Asia, the Andes, the Amazon and North America. Each entry brings together traditional use, what science says, safety notes and sources.</p>
    <p><a class="cta" href="/en/catalog/">Open the catalog →</a></p>
  </div>
</header>
<section class="sec"><h2>By region</h2><div class="regs-grid">{regcards}</div><p class="muted-s">A plant may be recorded in more than one region, so these numbers add up to more than the {len(P)} plants in the catalogue.</p></section>
{newband_en}<section class="sec"><h2>Where to start</h2><p>{len(P)} plants can be a lot. Start with these five to get to know the site:</p><ol class="start">
<li><a href="/en/papatya/"><b>Chamomile</b></a>: the science behind a tea everyone knows, with its “How strong is the evidence?” table.</li>
<li><a href="/en/kantaron/"><b>St John’s wort</b></a>: strong evidence but serious drug interactions; why a plant can be both remedy and risk.</li>
<li><a href="/en/uzerlik/"><b>Syrian rue</b></a>: a culture bridge from evil-eye smoke in Anatolia to ayahuasca in the Amazon.</li>
<li><a href="/en/salep/"><b>Salep orchids</b></a>: what a beloved winter drink costs wild orchids.</li>
<li><a href="/en/koka/"><b>Coca</b></a>: a sacred leaf in the Andes, a banned substance elsewhere.</li>
</ol></section>
<section class="sec"><h2>Culture, history and safety</h2><ul class="guidelist"><li><a href="/en/articles/"><b>Articles</b></a><span>Shamanism and the kam tradition, sacred trees, teacher plants, and the history of plant medicine in Anatolia.</span></li><li><a href="/en/symbols/"><b>Symbols</b></a><span>Kilim and textile motifs from Anatolia to the Andes and the plants they are linked to.</span></li><li><a href="/en/regions/"><b>Regions of Anatolia</b></a><span>Medicinal plants recorded in ethnobotanical field studies, province by province, with local names.</span></li><li><a href="/en/guides/poisonous-plants/"><b>Poisonous plants and look-alikes</b></a><span>How to tell autumn crocus, poison hemlock and thorn apple from what they are confused with.</span></li><li><a href="/en/guides/drug-interactions/"><b>Herb–drug interactions</b></a><span>Which plants in the catalog interact with which medicines.</span></li></ul></section>
<section class="sec"><h2>Featured</h2><div class="grid">{"".join(card(byId[i]) for i in FEAT if i in byId)}</div><p><a class="cta" href="/en/catalog/">See all {len(P)} plants →</a></p></section>
<section class="sec"><h2>Culture bridges</h2><p>Cultures thousands of kilometres apart have often used the same molecules, or the same plant, for similar troubles. See {len(BR)} bridges on the map.</p><div class="mapwrap">{map_en()}</div><p><a class="cta" href="/en/bridges/">See all bridges and comparisons →</a></p></section>'''
    ldw = {"@context":"https://schema.org","@type":"WebSite","name":"Bitki Tabanı","url":BASE+"/en/","inLanguage":"en","description":"A sourced, non-commercial ethnobotanical database of healing and ritual plants across cultures."}
    write('/en/', page('Bitki Tabanı: medicinal and ritual plants across cultures', f'{len(P)} healing and ritual plants from Anatolia, Asia, the Andes, the Amazon and North America: traditional use, scientific evidence, safety and sources.', '/en/', '/', home, 'home', extra=f'<script type="application/ld+json">{json.dumps(ldw, ensure_ascii=False)}</script>'))

    # ---------- condition guides (/en/guides/) ----------
    from rehber_en import R_EN
    KONULAR = G['KONULAR']; KS = {'klinik': 0, 'sinirli': 1, 'geleneksel': 2, 'yok': 3}
    DIS = '<aside class="disclaimer" role="note"><b>Not medical advice.</b> This page brings together entries from the catalog and summarises the science; it is not a diagnosis or treatment recommendation. Before using any plant, especially if you take medicines, are pregnant, breastfeeding or have a health condition, talk to your doctor or pharmacist.</aside>'
    live = [k for k in KONULAR if k['slug'] in R_EN and sum(1 for x, _ in k['bitkiler'] if x in byId) >= 2]
    def gitem(p, note):
        th = f'<img src="/img/{p["id"]}-500.jpg" alt="" width="96" height="128" loading="lazy" decoding="async">' if p['id'] in IMG else '<span class="rb-ph"></span>'
        return f'<article class="rb-item" id="{p["id"]}"><a class="rb-img" href="/en/{p["id"]}/" tabindex="-1" aria-hidden="true">{th}</a><div class="rb-txt"><h3><a href="/en/{p["id"]}/">{e(name(p))}</a> <i class="latin">{e(short_la(p))}</i></h3><p class="rb-meta"><span class="ev">{pips(p["kanit"])} Evidence: {KANIT_EN[p["kanit"]]}</span> <span class="sf {p["guv"]}">{GUV_EN[p["guv"]]}</span></p><p>{e(note)}</p><p class="rb-more"><a href="/en/{p["id"]}/">{e(name(p))}: safety, interactions and sources →</a></p></div></article>'
    for k in live:
        r = R_EN[k['slug']]; path = f'/en/guides/{r["slug"]}/'
        ps = sorted([byId[x] for x, _ in k['bitkiler'] if x in byId and x in r['notes']], key=lambda p: KS[p['kanit']])
        others = ''.join(f'<li><a href="/en/guides/{R_EN[x["slug"]]["slug"]}/">{e(R_EN[x["slug"]]["kisa"])}</a></li>' for x in live if x is not k)
        body = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/guides/">Guides</a><span>/</span><span>{e(r["kisa"])}</span></nav>
<article class="sheet">
<header class="page-head"><span class="eyebrow">Condition guide · {len(ps)} plants</span><h1>{e(r["baslik"])}</h1><p>{e(r["giris"])}</p></header>
<section class="kisaca"><h2>In short</h2><p>{e(r["ozet"])}</p></section>
<section class="sec"><h2>The plants, strongest evidence first</h2><div class="rb-list">{"".join(gitem(p, r["notes"][p["id"]]) for p in ps)}</div></section>
<aside class="warnbox" role="note"><b>When to see a doctor:</b> {e(r["uyari"])}</aside>
{"".join(f'<section class="sec"><h2>{e(h)}</h2>' + ''.join(f'<p>{e(x)}</p>' for x in xs) + '</section>' for h, xs in r.get('ek', []))}
{('<section class="sec"><h2>Sources</h2><ol class="refs">' + ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa_en(u, t))}</a></li>' for t, u in k['kaynaklar']) + '</ol></section>') if k.get('kaynaklar') else ''}
{DIS}
<section class="sec"><h2>Other guides</h2><ul class="otherlist">{others}</ul></section>
</article>'''
        ld = [{"@context":"https://schema.org","@type":"Article","headline":r['baslik'],"description":r['aciklama'],"inLanguage":"en","url":BASE+path,"author":AUTHOR,"dateModified":CONTENT_DATE},
              {"@context":"https://schema.org","@type":"ItemList","name":r['baslik'],"itemListElement":[{"@type":"ListItem","position":i+1,"url":f'{BASE}/en/{p["id"]}/',"name":name(p)} for i, p in enumerate(ps)]}]
        img = next((f'{BASE}/img/{p["id"]}-960.jpg' for p in ps if p['id'] in IMG), None)
        write(path, page(f'{r["baslik"]} | Bitki Tabanı', r['aciklama'], path, f'/rehber/{k["slug"]}/', body, 'guides', narrow=True, extra=''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld), image=img))
    gl = ''.join(f'<li><a href="/en/guides/{R_EN[k["slug"]]["slug"]}/"><b>{e(R_EN[k["slug"]]["kisa"])}</b></a><span>{e(R_EN[k["slug"]]["aciklama"])}</span></li>' for k in live)
    hub = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Guides</span></nav>
<header class="page-head"><span class="eyebrow">Guides</span><h1>Which herb for which complaint? With the evidence and the risks</h1><p>Plants from the catalog grouped by complaint. In each guide the plants are ranked from the strongest evidence down, each with its safety label and a link to its page.</p></header>
<section class="sec"><h2>Safety</h2><ul class="guidelist"><li><a href="/en/guides/drug-interactions/"><b>Herb–drug interactions</b></a><span>Pick your medicine group and see which plants in the catalog are reported to interact with it.</span></li><li><a href="/en/guides/pregnancy-breastfeeding/"><b>Pregnancy and breastfeeding</b></a><span>Plants to avoid or use with care in pregnancy and while breastfeeding.</span></li><li><a href="/en/guides/poisonous-plants/"><b>Poisonous plants and look-alikes</b></a><span>Autumn crocus, poison hemlock, thorn apple, mad honey: what they are confused with and how to tell them apart.</span></li></ul></section><section class="sec"><h2>By complaint</h2><ul class="guidelist">{gl}</ul></section>{DIS}'''
    write('/en/guides/', page('Which herb for which complaint? Medicinal plant guides | Bitki Tabanı', 'Herbs for sleep, cough, indigestion, colds, anxiety and more: evidence levels, safety notes and drug interactions.', '/en/guides/', '/rehber/', hub, 'guides', narrow=True))

    # ---------- recipes (/en/recipes/) and comparisons (/en/compare/) ----------
    from tarif_en import T_EN
    from kars_en import K_EN
    TL = [t for t in G['TARIFLER'] if t['bitki'] in byId and t['slug'] in T_EN]
    KL = [c for c in G['KARS'] if c['a'] in byId and c['b'] in byId and f'{c["a"]}-{c["b"]}' in K_EN]
    ld = lambda *xs: ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in xs)
    def dur(m):
        m = int(m)
        if m < 60: return f'{m} min'
        if m < 1440: return f'{m // 60} h' + (f' {m % 60} min' if m % 60 else '')
        g = m // 1440
        return (f'{g // 7} week' + ('s' if g // 7 > 1 else '')) if g % 7 == 0 and g >= 7 else f'{g} day' + ('s' if g > 1 else '')
    # Adım başlıkları (schema.org HowToStep.name) — elle yazıldı, bkz veri/adim_adlari_en.tsv
    ADIM_AD_EN = {}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'veri', 'adim_adlari_en.tsv'), encoding='utf-8') as _f:
        for _s in _f:
            if _s.startswith('#') or '\t' not in _s: continue
            _ad, _metin = _s.rstrip('\n').split('\t', 1)
            ADIM_AD_EN[_metin] = _ad

    def adim_ld(a, yol, i):
        """HowToStep: text, an anchor link to the step on the page, and a hand-written
        title where one exists. No title means the field is simply left out."""
        d = {"@type": "HowToStep", "text": a, "url": f'{BASE}{yol}#step-{i}'}
        if ADIM_AD_EN.get(a): d["name"] = ADIM_AD_EN[a]
        return d

    for t in TL:
        r = T_EN[t['slug']]; p = byId[t['bitki']]; path = f'/en/recipes/{r["slug"]}/'; x = EN[p['id']]
        img = f'<figure class="tarif-img">{ph(p, 960)}<figcaption>{credit(p)}</figcaption></figure>' if p['id'] in IMG else ''
        others = ''.join(f'<li><a href="/en/recipes/{T_EN[o["slug"]]["slug"]}/">{e(T_EN[o["slug"]]["ad"])}</a></li>' for o in TL if o is not t)
        body = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/recipes/">Recipes</a><span>/</span><span>{e(r["ad"])}</span></nav>
<article class="sheet tarif">
<div class="tarif-ust"><header class="page-head"><span class="eyebrow">Recipe · {e(name(p))}</span><h1>{e(r["ad"])}</h1><p>{e(r["kisa"])}</p></header>
<dl class="tarif-sayi"><div><dt>Prep</dt><dd>{dur(t["hazirlik"])}</dd></div><div><dt>Total</dt><dd>{dur(t["toplam"])}</dd></div><div><dt>Makes</dt><dd>{e(r["verim"])}</dd></div></dl>
{('<aside class="doz-kut" role="note"><b>Read this first</b><dl>' + ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in r["doz"]) + '</dl></aside>') if r.get("doz") else ''}
{img}
</div>
<div class="tarif-govde">
<section class="sec malz-kut"><h2>Ingredients</h2><ul class="malz">{"".join(f"<li>{e(m)}</li>" for m in r["malzeme"])}</ul></section>
<section class="sec"><h2>Method</h2><ol class="adim">{"".join(f'<li id="step-{i}">{e(a)}</li>' for i, a in enumerate(r["adim"], 1))}</ol></section>
</div>
<div class="tarif-not"><p class="fact">{e(r["ipucu"])}</p>
<aside class="warnbox" role="note"><b>Who should be careful?</b> {ev(x["safety"])}</aside></div>
<p><a class="cta" href="/en/{p["id"]}/">{e(name(p))}: the science, drug interactions and sources →</a></p>
{DIS}
<section class="sec"><h2>More recipes</h2><ul class="otherlist">{others}</ul></section>
</article>'''
        rl = {"@context":"https://schema.org","@type":"Recipe","name":r['ad'],"description":r['kisa'],"inLanguage":"en","author":AUTHOR,"datePublished":CONTENT_DATE,"prepTime":f'PT{t["hazirlik"]}M',"totalTime":f'PT{t["toplam"]}M',
              "recipeYield":r['verim'],"recipeCategory":"Soup" if 'soup' in r['slug'] else "Drink","keywords":f'{name(p)}, {short_la(p)}, herbal tea',"recipeIngredient":r['malzeme'],"recipeInstructions":[adim_ld(a, path, i) for i, a in enumerate(r['adim'], 1)]}
        if p['id'] in IMG: rl['image'] = [f'{BASE}/img/{p["id"]}-960.jpg']
        write(path, page(f'How to make {r["ad"].lower() if not r["ad"].startswith(("Mountain","Cardamom")) else r["ad"]} | Bitki Tabanı', (r['kisa'] + ' Ingredients, amounts and who should be careful.')[:158], path, f'/tarif/{t["slug"]}/', body, 'recipes', narrow=True, extra=ld(rl), image=(f'{BASE}/img/{p["id"]}-960.jpg' if p['id'] in IMG else None)))
    if TL:
        cards = ''.join(f'<a class="card" href="/en/recipes/{T_EN[t["slug"]]["slug"]}/">{ph(byId[t["bitki"]], 500)}<div class="body"><h2>{e(T_EN[t["slug"]]["ad"])}</h2><p class="muted-s">{e(T_EN[t["slug"]]["kisa"])}</p><div class="foot"><span class="ev">{t["toplam"]} min · {e(T_EN[t["slug"]]["verim"])}</span></div></div></a>' for t in TL)
        write('/en/recipes/', page('Herbal tea recipes with amounts and steeping times | Bitki Tabanı', f'{len(TL)} herbal teas and recipes: linden, chamomile, ginger, rose hip and more, with amounts, steeping times and who should be careful.', '/en/recipes/', '/tarif/',
              f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Recipes</span></nav><header class="page-head"><span class="eyebrow">{len(TL)} recipes</span><h1>Herbal teas and recipes</h1><p>Traditional preparations of plants from the catalog: amounts, steeping times, and under every recipe, who should be careful.</p></header><div class="grid">{cards}</div>{DIS}', 'recipes'))
    import unicodedata
    def _sl(t): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', t.split('(')[0].lower()).encode('ascii', 'ignore').decode()).strip('-')
    def cpath(c): return f'/en/compare/{_sl(name(byId[c["a"]]))}-vs-{_sl(name(byId[c["b"]]))}/'
    yas = lambda q: YASAL_AD_EN[YASAL[q['id']][0]] if q['id'] in YASAL else 'No specific restriction'
    rows = [('Latin name', lambda q: f'<i>{e(q["la"])}</i>'), ('Family', lambda q: e(q['fam'])), ('Region', lambda q: ', '.join(e(REG_EN[r]) for r in q['bolge'])),
            ('Part used', lambda q: e(EN[q['id']]['part'])), ('Use', lambda q: ', '.join(KAT_EN[k] for k in q['kat'])), ('Scientific evidence', lambda q: KANIT_EN[q['kanit']]),
            ('Safety', lambda q: f'<span class="sf {q["guv"]}">{GUV_EN[q["guv"]]}</span>'), ('Legal status in Türkiye', yas)]
    for c in KL:
        r = K_EN[f'{c["a"]}-{c["b"]}']; a, b = byId[c['a']], byId[c['b']]; ps = [a, b]; path = cpath(c)
        th = '<tr><th scope="col"></th>' + ''.join(f'<th scope="col"><a href="/en/{q["id"]}/">{e(name(q))}</a></th>' for q in ps) + '</tr>'
        tb = ''.join('<tr><th scope="row">' + lab + '</th>' + ''.join(f'<td>{fn(q)}</td>' for q in ps) + '</tr>' for lab, fn in rows)
        ets = ''.join(f'<p><b>{e(name(q))}:</b> ' + '; '.join(f'{e(g)} ({e(w.rstrip("."))})' for g, w in ETK_EN[q['id']]) + '.</p>' for q in ps if q['id'] in ETK_EN)
        others = ''.join(f'<li><a href="{cpath(o)}">{e(K_EN[o["a"] + "-" + o["b"]]["baslik"])}</a></li>' for o in KL if o is not c)
        body = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/guides/">Guides</a><span>/</span><span>{e(r["baslik"])}</span></nav>
<article class="sheet">
<header class="page-head"><span class="eyebrow">Comparison</span><h1>{e(r["baslik"])}</h1><p>{e(r["giris"])}</p></header>
<div class="vs">{"".join(f'<a href="/en/{q["id"]}/" class="vs-p">{ph(q, 500)}<b>{e(name(q))}</b><i>{e(short_la(q))}</i></a>' for q in ps)}</div>
<section class="sec"><h2>Side by side</h2><div class="tablewrap"><table class="cmp"><thead>{th}</thead><tbody>{tb}</tbody></table></div></section>
<section class="sec"><h2>Key differences</h2><ul class="farklar">{"".join(f"<li>{e(x)}</li>" for x in r["fark"])}</ul></section>
<section class="kisaca"><h2>Which one, when?</h2><p>{e(r["sonuc"])}</p></section>
<section class="sec"><h2>Details</h2><p>The full evidence, safety notes, drug interactions and sources are on each plant’s own page:</p><p class="brlinks">{"".join(f'<a class="cta" href="/en/{q["id"]}/">{e(name(q))} →</a> ' for q in ps)}</p></section>
{DIS}
<section class="sec"><h2>Other comparisons</h2><ul class="otherlist">{others}</ul></section>
</article>'''
        desc = f'{name(a)} and {name(b)} compared: scientific evidence, uses, safety and drug interactions side by side.'
        write(path, page(f'{r["baslik"]} | Bitki Tabanı', desc, path, f'/karsilastirma/{c["a"]}-ve-{c["b"]}/', body, 'guides', narrow=True,
              extra=ld({"@context":"https://schema.org","@type":"Article","headline":r['baslik'],"description":desc,"inLanguage":"en","url":BASE+path,"author":AUTHOR,"dateModified":CONTENT_DATE}), image=next((f'{BASE}/img/{q["id"]}-960.jpg' for q in ps if q['id'] in IMG), None)))
    GUIDE_EXTRA = (('<section class="sec"><h2>Comparisons</h2><ul class="otherlist">' + ''.join(f'<li><a href="{cpath(c)}">{e(K_EN[c["a"] + "-" + c["b"]]["baslik"])}</a></li>' for c in KL) + '</ul></section>') if KL else '') + \
                  (('<section class="sec"><h2>Recipes</h2><ul class="otherlist">' + ''.join(f'<li><a href="/en/recipes/{T_EN[t["slug"]]["slug"]}/">{e(T_EN[t["slug"]]["ad"])}</a></li>' for t in TL) + '</ul></section>') if TL else '')
    write('/en/guides/', page('Which herb for which complaint? Medicinal plant guides | Bitki Tabanı', 'Herbs for sleep, cough, indigestion, colds, anxiety and more: evidence levels, safety notes, drug interactions, comparisons and recipes.', '/en/guides/', '/rehber/', hub.replace(DIS, GUIDE_EXTRA + DIS), 'guides', narrow=True))

    # ---------- daily concepts (/en/concepts/) ----------
    from kavram_en import K_EN
    KV = [k for k in G['KAV'] if k['slug'] in K_EN]
    def _lnk(m):
        pid = m.group(1)
        return f'<a href="/en/{pid}/">{e(name(byId[pid]))}</a>' if pid in byId else pid
    def _p(t):
        t = re.sub(r'\{([a-z0-9]+)\}', _lnk, e(t))
        return re.sub(r'\[(\d+)\]', lambda m: f'<sup><a href="#k{m.group(1)}">[{m.group(1)}]</a></sup>', t)
    for k in KV:
        r = K_EN[k['slug']]; p = byId[k['bitki']]; path = f'/en/concepts/{r["slug"]}/'
        card_ = f'<a class="kavbitki" href="/en/{p["id"]}/">{ph(p, 500)}<span><span class="eyebrow">The concept’s plant</span><b>{e(name(p))}</b><i>{e(short_la(p))}</i><span class="muted-s">{e(EN[p["id"]]["fact"])}</span><span class="cta small">Plant page →</span></span></a>'
        kay = '<ol class="refs">' + ''.join((f'<li id="k{j}"><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa_en(u, t))}</a></li>' if u else f'<li id="k{j}"><cite>{e(_apa_en(u, t))}</cite></li>') for j, (t, u) in enumerate(k['kaynaklar'], 1)) + '</ol>'
        body = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/concepts/">Concepts</a><span>/</span><span>{e(r["ad"])}</span></nav>
<article class="sheet yazi"><header class="page-head"><span class="eyebrow">Concept of the day</span><h1>{e(r["ad"])}</h1><p class="lede">{e(r["kisa"])}</p></header>
{card_}<section class="sec">{"".join(f"<p>{_p(x)}</p>" for x in r["metin"])}</section>
<section class="sec"><h2>Sources</h2>{kay}</section>
<aside class="disclaimer" role="note"><b>A cultural record.</b> Rituals and beliefs are described as the heritage of the communities that keep them alive; this is not a recommendation for use.</aside></article>'''
        write(path, page(f'What is {r["ad"]}? | Bitki Tabanı', r['kisa'], path, f'/kavram/{k["slug"]}/', body, 'concepts', narrow=True,
              extra=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"DefinedTerm","name":r["ad"],"description":r["kisa"],"url":BASE+path}, ensure_ascii=False)}</script>', image=(f'{BASE}/img/{p["id"]}-960.jpg' if p['id'] in IMG else None)))
    kl = ''.join(f'<a class="scard" href="/en/concepts/{K_EN[k["slug"]]["slug"]}/">{ph(byId[k["bitki"]], 500)}<span class="sc-txt"><b>{e(K_EN[k["slug"]]["ad"])}</b><span class="sc-k">{e(K_EN[k["slug"]]["kisa"])}</span><span class="sc-b">Plant: {e(name(byId[k["bitki"]]))}</span></span></a>' for k in sorted(KV, key=lambda k: K_EN[k['slug']]['ad']))
    write('/en/concepts/', page('Concepts: shamanism, ritual and ancestral knowledge | Bitki Tabanı', 'A concept a day, each paired with a plant: animism, the kam, the evil eye, Pachamama, limpia, teacher plants and more.', '/en/concepts/', '/kavram/',
          f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Concepts</span></nav><header class="page-head"><span class="eyebrow">A concept and a plant every day</span><h1>Concepts</h1><p>From shamanism to folk belief, from ritual to ancestral knowledge: a short, sourced concept every day, each paired with a plant.</p></header>' + (f'<section class="sec"><div class="startcards">{kl}</div></section>' if kl else '<p>The first concept arrives tomorrow.</p>'), 'concepts', narrow=True))

    # ---------- safety guides ----------
    from guven_en import ILAC_EN, FITO_PREG, FITO_PREG_NOTE, FITO_SRC, Z_KARIS, Z_HALK, Z_NEDEN, Z_KAYNAK, Z_EV, Z_EV_T, Z_LISTE_T
    from zehirli import LISTE as _ZL
    ILAC, ETK_TR = G['ILAC'], G['ETK']
    _lw = lambda s: s.replace('I', 'ı').replace('İ', 'i').lower()
    ebys = {c: [] for c, _, _ in ILAC}
    for pid, rows in ETK_TR.items():
        if pid not in byId or pid not in ETK_EN or len(ETK_EN[pid]) != len(rows): continue
        for (g, w), (ge, we) in zip(rows, ETK_EN[pid]):
            for c, _, keys in ILAC:
                if any(kw in _lw(g).replace('göz tansiyonu', 'glokom') for kw in keys) and not any(x[0] == pid for x in ebys[c]):
                    ebys[c].append((pid, ge, we))
    sel = ''.join(f'<li><a href="#{c}">{e(ILAC_EN[c])}</a> ({len(ebys[c])})</li>' for c, _, _ in ILAC if ebys[c])
    secs = ''.join(f'<section class="sec" id="{c}"><h2>{e(ILAC_EN[c])}</h2><div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">Plant</th><th scope="col">Possible interaction</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row"><a href="/en/{pid}/">{e(name(byId[pid]))}</a></th><td>{e(we)}</td></tr>' for pid, ge, we in sorted(ebys[c], key=lambda x: name(byId[x[0]]))) + '</tbody></table></div></section>' for c, _, _ in ILAC if ebys[c])
    nplants = len({pid for v in ebys.values() for pid, _, _ in v})
    path = '/en/guides/drug-interactions/'
    body = f"""<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/guides/">Guides</a><span>/</span><span>Drug interactions</span></nav>
<article class="sheet"><header class="page-head"><span class="eyebrow">Safety tool · {nplants} plants</span><h1>Herb–drug interactions: which plants can cause problems with your medicine?</h1><p>Plants contain active substances just as medicines do. Some can strengthen your medicine’s effect, some weaken it, and some add to its side effects. Below, the interactions reported in the catalog are grouped by medicine.</p></header>
<aside class="warnbox" role="note"><b>This list is not complete.</b> It covers only interactions reported in the catalog entries; a plant missing from the list is not proof that it is safe with your medicine. If you take medicines regularly, ask your pharmacist or doctor before starting any herbal product.</aside>
<section class="sec"><h2>Medicine groups</h2><ul class="otherlist">{sel}</ul></section>
{secs}
<section class="sec"><h2>Take special care</h2><p><a href="/en/kantaron/">St John’s wort</a> is the best-known plant that weakens many medicines, including birth control pills, blood thinners and some heart and transplant drugs. Taken with antidepressants it can cause serotonin syndrome.</p></section>
{DIS}</article>"""
    write(path, page('Herb–drug interactions: which herbs interact with which medicines? | Bitki Tabanı', f'Blood thinners, blood pressure, diabetes and antidepressant medicines and the pill: {nplants} medicinal plants with reported interactions, grouped by medicine.', path, '/rehber/ilac-etkilesimi/', body, 'guides', narrow=True))

    _pr = re.compile(r'[Pp]regnan|[Bb]reastfeed|[Mm]iscarr')
    def _preg_en(pid):
        t = EN[pid].get('safety', '')
        return ' '.join(x for x in re.split(r'(?<=[.!?])\s+', t) if _pr.search(x))
    pg = sorted([(byId[p['id']], _preg_en(p['id'])) for p, _ in G['preg'] if p['id'] in byId and _preg_en(p['id'])], key=lambda x: name(x[0]))
    hi = sorted([p for p in P if p['guv'] == 'yuksek' and not _preg_en(p['id'])], key=name)
    lk = lambda pid, label: f'<a href="/en/{pid}/">{e(label)}</a>' if pid in byId else e(label)
    path = '/en/guides/pregnancy-breastfeeding/'
    body = f"""<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/guides/">Guides</a><span>/</span><span>Pregnancy and breastfeeding</span></nav>
<article class="sheet"><header class="page-head"><span class="eyebrow">Safety guide · {len(pg)} plants</span><h1>Herbs to avoid or use with care in pregnancy and while breastfeeding</h1><p>Herbal teas are often assumed to be harmless because they are “natural”. Yet some plants can stimulate the uterus, some contain substances that pass to the baby, and for many there are simply not enough data to show they are safe in pregnancy. Below are the plants whose catalog safety note carries a specific warning for pregnancy or breastfeeding.</p></header>
<aside class="warnbox" role="note"><b>Important:</b> A plant missing from this list is not safe in pregnancy by default. In pregnancy and while breastfeeding, talk to your doctor or pharmacist before any herbal product, tea course or supplement beyond the amounts used in food.</aside>
<section class="sec"><h2>Plants with a pregnancy or breastfeeding warning</h2><div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">Plant</th><th scope="col">Warning</th><th scope="col">Safety</th></tr></thead><tbody>{"".join(f'<tr><th scope="row"><a href="/en/{p["id"]}/">{e(name(p))}</a></th><td>{e(t)}</td><td><span class="sf {p["guv"]}">{e(GUV_EN[p["guv"]] if isinstance(GUV_EN[p["guv"]], str) else GUV_EN[p["guv"]].get("ad", p["guv"]))}</span></td></tr>' for p, t in pg)}</tbody></table></div></section>
<section class="sec"><h2>According to the Turkish Ministry of Health phytotherapy book</h2><p>The Phytotherapy Practice Book published by the Turkish Ministry of Health in 2022 gives explicit warnings for some plants in its chapters on gynaecology and pregnancy:</p><div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">Plant</th><th scope="col">Warning in the book</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{lk(pid, lab)}</th><td>{e(w)}</td></tr>' for pid, lab, w in FITO_PREG)}</tbody></table></div><p>{e(FITO_PREG_NOTE)}</p><p class="muted-s">Source: {e(FITO_SRC)}</p></section>
{('<section class="sec"><h2>Also: high-risk plants</h2><p>These plants are poisonous or have serious side effects, so they are not recommended in pregnancy or at any other time; they are in the catalog for their cultural and historical importance.</p><ul class="otherlist">' + ''.join(f'<li><a href="/en/{p["id"]}/">{e(name(p))}</a></li>' for p in hi) + '</ul></section>') if hi else ''}
<section class="sec"><h2>For nausea</h2><p>The most researched plant for nausea in pregnancy is ginger; small studies are positive. Talk to your doctor before using it too. <a href="/en/guides/nausea/">See the nausea guide →</a></p></section>
{DIS}</article>"""
    write(path, page('Herbs to avoid in pregnancy and while breastfeeding | Bitki Tabanı', f'{len(pg)} medicinal plants with warnings for pregnancy and breastfeeding: sage, fennel, senna, chaste tree and more.', path, '/rehber/hamilelik-emzirme/', body, 'guides', narrow=True))

    def _zad(pid, ad): return f'<a href="/en/{pid}/">{e(ad)}</a>' if pid in byId else e(ad)
    zhi = sorted([p for p in P if p['guv'] == 'yuksek' and 'anadolu' in p['bolge']], key=name)
    path = '/en/guides/poisonous-plants/'
    body = f"""<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/guides/">Guides</a><span>/</span><span>Poisonous plants</span></nav>
<article class="sheet"><header class="page-head"><span class="eyebrow">Safety guide</span><h1>Poisonous plants in Turkey and their most common look-alikes: how to tell them apart</h1><p>Many plant poisonings happen when an edible or medicinal plant is confused with a poisonous look-alike. Below are the poisonous plants most often confused in Anatolia, how to tell them apart, and folk practices that lead to poisoning.</p></header>
<aside class="warnbox" role="note"><b>If you suspect poisoning:</b> in Turkey call the National Poison Information Centre on <a href="tel:114"><b>114</b></a> (24/7, free), or <a href="tel:112"><b>112</b></a> if the situation is serious; elsewhere call your local poison centre or emergency number. Take a piece or a photo of the plant with you; do not try to induce vomiting or give milk or oil without advice.</aside>
<section class="sec"><h2>The main causes of plant poisoning in Turkey</h2><p>The Turkish Ministry of Health phytotherapy book summarises plant poisonings in Turkey under these causes:</p><ul>{"".join(f"<li>{e(x)}</li>" for x in Z_NEDEN)}</ul><p>According to the book, most cases are in children aged 1–12 who eat poisonous species by mistake.</p></section>
<section class="sec"><h2>Plants that look alike</h2><div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">Poisonous plant</th><th scope="col">Confused with</th><th scope="col">How to tell them apart</th><th scope="col">Symptoms</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{_zad(pid, d["ad"])}<br><i class="muted-s">{e(d["lat"])}</i></th><td>{e(d["benzer"])}</td><td>{e(d["ayirt"])}</td><td>{e(d["belirti"])}</td></tr>' for pid, d in Z_KARIS.items())}</tbody></table></div><p class="muted-s">Do not gather or eat a plant you cannot identify with certainty. Do not rely on identification from a photo or an app.</p></section>
<section class="sec"><h2>Folk practices that lead to poisoning</h2>{"".join(f"<h3>{_zad(pid, ad)}</h3><p>{e(t)}</p>" for pid, (ad, t) in Z_HALK.items())}</section>
<section class="sec"><h2>Poisonous house plants</h2><p>{e(Z_EV_T)}</p><ul class="otherlist">{"".join(f'<li>{e(a)} <i class="muted-s">{e(l)}</i></li>' for a, l in Z_EV)}</ul></section>
<section class="sec"><h2>The dose makes the poison: medicinal plants on the list</h2><p>{e(Z_LISTE_T)}</p><ul class="otherlist">{"".join(f'<li><a href="/en/{x}/">{e(name(byId[x]))}</a> <i class="muted-s">{e(f)}</i></li>' for x, f in _ZL if x in byId)}</ul></section>
{('<section class="sec"><h2>High-risk Anatolian plants in the catalog</h2><p>These plants are poisonous or have serious side effects; they are in the catalog for their cultural and historical importance and are not recommended for use.</p><ul class="otherlist">' + ''.join(f'<li><a href="/en/{p["id"]}/">{e(name(p))}</a></li>' for p in zhi) + '</ul></section>') if zhi else ''}
<section class="sec"><h2>Sources</h2><ol class="refs">{"".join(f"<li><cite>{e(_apa_en('', t))}</cite></li>" for t in Z_KAYNAK)}</ol></section>
{DIS}</article>"""
    write(path, page('Poisonous plants in Turkey and their look-alikes | Bitki Tabanı', 'Autumn crocus, poison hemlock, thorn apple, mad honey, oleander and poisonous house plants: what they are confused with, how to tell them apart and what to do in a poisoning.', path, '/rehber/zehirli-bitkiler/', body, 'guides', narrow=True))

    # ---------- ritual calendar and harvest calendar ----------
    from takvim_en import O_EN, LINK_EN, AYLAR_EN
    import takvim as _tk
    _ol = sorted([o for o in _tk.OLAYLAR if o['slug'] in O_EN], key=lambda o: o['tarih'])
    def _dt(t):
        if t in ('and', 'ay') or not t[:2].isdigit(): return 'August'
        m, d = (t.split('-') + [''])[:2]
        return f'{int(d)} {AYLAR_EN[int(m)-1]}' if d else AYLAR_EN[int(m)-1]
    def _ev(o):
        r = O_EN[o['slug']]
        kay = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa_en(u, t))}</a></li>' for t, u in o['kaynaklar'])
        pl = ''.join(f'<a class="chip" href="/en/{x}/">{e(name(byId[x]))}</a>' for x in o['bitkiler'] if x in byId)
        lu, _ = o['link']; lu = LINK_EN.get(lu) if not lu.startswith('/kavram/') or any(lu == f'/kavram/{k["slug"]}/' for k in G['KAV']) else None
        return (f'<section class="sec" id="{o["slug"]}"><span class="eyebrow">{_dt(o["tarih"])}</span><h2>{e(r["ad"])}</h2><p><b>{e(r["kisa"])}</b></p>'
                f'<p>{re.sub(r"\[(\d+)\]", lambda m: "<sup>[" + m.group(1) + "]</sup>", e(r["metin"]))}</p><p class="muted-s">To prepare: {e(r["hazirlik"])}</p>'
                + (f'<div class="related">{pl}</div>' if pl else '') + (f'<p><a class="cta small" href="{lu}">{e(r["link"])} →</a></p>' if lu else '')
                + (f'<ol class="refs">{kay}</ol>' if kay else '') + '</section>')
    path = '/en/ritual-calendar/'
    write(path, page('Ritual calendar: Nowruz, Hıdrellez, solstices and the Pachamama month | Bitki Tabanı', 'Seasonal festivals and turning points of the year from Anatolia to the Andes, with the plants that belong to them.', path, '/takvim/',
          f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Ritual calendar</span></nav><article class="sheet"><header class="page-head"><span class="eyebrow">{len(_ol)} dates</span><h1>Ritual calendar</h1><p>Seasonal festivals and turning points of the year from Anatolia to the Andes, with the plants that belong to them. Rituals are described as cultural heritage, not as instructions.</p></header>{"".join(_ev(o) for o in _ol)}</article>', 'calendar', narrow=True))

    months_of, AN_EK = G['months_of'], G['EK']
    _cal = {m: [] for m in range(1, 13)}
    for q in P:
        if 'anadolu' in q['bolge'] and q['guv'] != 'yuksek' and q['id'] not in YASAL and not KORUMA.get(q['id'], {}).get('rozet') and q['id'] in AN_EK:
            for m in months_of(AN_EK[q['id']].get('mevsim', '')): _cal[m].append(q)
    _cur = LOCAL_DAY.month
    _order = [(_cur + i - 1) % 12 + 1 for i in range(12)]
    _cs = ''.join(f'<section class="sec" id="m{m}"><h2>{AYLAR_EN[m-1]}{" (this month)" if m == _cur else ""}</h2>' + ('<ul class="adlar">' + ''.join(f'<li><a href="/en/{q["id"]}/"><b>{e(name(q))}</b></a> · {e(EN[q["id"]].get("season", ""))}</li>' for q in sorted(_cal[m], key=name)) + '</ul>' if _cal[m] else '<p class="muted-s">No plants listed for this month.</p>') + '</section>' for m in _order)
    path = '/en/harvest-calendar/'
    write(path, page(f'Medicinal plant harvest calendar for Anatolia: what to gather in {AYLAR_EN[_cur-1]} | Bitki Tabanı', f'Month by month, the medicinal plants gathered in Anatolia. {len(_cal[_cur])} plants are in season in {AYLAR_EN[_cur-1]}.', path, '/toplama-takvimi/',
          f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Harvest calendar</span></nav><article class="sheet"><header class="page-head"><span class="eyebrow">Anatolia · month by month</span><h1>What to gather when: a medicinal plant calendar</h1><p>The gathering season of Anatolian plants in the catalog, starting with this month. High-risk, protected and legally restricted plants are left out.</p></header><aside class="warnbox" role="note"><b>When gathering:</b> pick only plants you can identify with certainty (see <a href="/en/guides/poisonous-plants/">poisonous look-alikes</a>), away from roadsides and sprayed fields; take only part of a plant so it can grow back.</aside>{_cs}</article>', 'calendar', narrow=True))

    # ---------- regions (field studies by province) ----------
    YIL, YSAY, _ils, _YD = G['YORE_IL'], G['YORE_SAYFA'], G['_ilslug'], G['_YD']
    def _map():
        s = G['tr_haritasi']()
        s = re.sub(r'href="/yore/([a-z0-9-]+)/"', r'href="/en/regions/\1/"', s)
        s = re.sub(r'href="/yoreler/#il-([a-z0-9-]+)"', r'href="/en/regions/#\1"', s)
        s = re.sub(r'(\d+) bitki', r'\1 plants', s).replace('Türkiye yöre haritası: saha çalışması olan iller renkli', 'Map of Turkey: provinces with field studies are coloured')
        return s
    def _ilsec(il, d, tag='h2'):
        bl = sorted(d['bitki'], key=lambda q: name(byId[q]))
        def _loc(q):
            ns = sorted({_YD.get(f'{c["id"]}:{q}', {}).get('ad', '') for c in d['bitki'][q]} - {''})
            return f' <i class="muted-s">({e(", ".join(ns))})</i>' if ns else ''
        chips = ''.join(f'<li><a href="/en/{q}/">{e(name(byId[q]))}</a>{_loc(q)}</li>' for q in bl)
        cal = ''.join(f'<li>{e(c["ilce"] + ": ") if c["ilce"] else ""}<a href="{c["url"]}" target="_blank" rel="noopener">{e(c["baslik"])}</a> · {e(c["yazar"].replace(" ve ark.", " et al.").replace(" ve ", " and "))}, <i>{e(c["dergi"])}</i>, {c["yil"]}</li>' for c in d['cal'])
        return f'<{tag}>{e(il)} <small class="muted-s">· {len(bl)} plants</small></{tag}><ul class="adlar">{chips}</ul><p class="muted-s">Field studies:</p><ul class="srclist">{cal}</ul>'
    _order = sorted(YIL, key=lambda il: il.translate(str.maketrans('ÇĞİÖŞÜçğıöşü', 'CGIOSUcgiosu')))
    _nc = len({c['id'] for d in YIL.values() for c in d['cal']})
    WARN = '<aside class="warnbox" role="note"><b>When reading:</b> a plant recorded in a region shows that the use is known locally, not that it works. For evidence and safety, see the plant’s own page.</aside>'
    rb = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Regions</span></nav><header class="page-head"><span class="eyebrow">Regions · {len(YIL)} provinces · {_nc} field studies</span><h1>Which medicinal plants are used where in Anatolia?</h1><p>The provinces where plants in the catalog were recorded in ethnobotanical field studies in Turkey. Tap a coloured province; every record links to its study. Local plant names are given in Turkish as recorded.</p></header>'
          f'<figure class="trmap-w">{_map()}<figcaption>Map: Natural Earth (public domain). Dots mark where a field study was carried out. Names of people and villages are not published.</figcaption></figure>{WARN}'
          + ''.join(f'<section class="sec" id="{_ils(il)}">' + _ilsec(il, YIL[il]) + (f'<p><a class="cta small" href="/en/regions/{_ils(il)}/">{e(il)} page →</a></p>' if il in YSAY else '') + '</section>' for il in _order))
    write('/en/regions/', page('Medicinal plants by region in Turkey: ethnobotanical field studies | Bitki Tabanı', f'Medicinal plants recorded in ethnobotanical field studies in {len(YIL)} Turkish provinces, on a map, with local names and sources.', '/en/regions/', '/yoreler/', rb, 'regions', narrow=True))
    for il in YSAY:
        d = YIL[il]; path = f'/en/regions/{_ils(il)}/'
        top3 = ', '.join(name(byId[q]).lower() for q in sorted(d['bitki'], key=lambda q: -len(d['bitki'][q]))[:3])
        body = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/regions/">Regions</a><span>/</span><span>{e(il)}</span></nav><article class="sheet"><header class="page-head"><span class="eyebrow">Region</span><h1>Medicinal plants used in {e(il)}</h1><p>Plants in the catalog recorded in ethnobotanical field studies in {e(il)} province, with the local names noted by the researchers.</p></header>{WARN}<section class="sec">{_ilsec(il, d)}</section></article>'
        write(path, page(f'Medicinal plants used in {il}, Turkey | Bitki Tabanı', f'{len(d["bitki"])} medicinal plants recorded in field studies in {il}: {top3} and more. With sources.', path, f'/yore/{_ils(il)}/', body, 'regions', narrow=True))

    # ---------- symbols ----------
    from motif_en import M_EN, TEMA_EN
    MOT, msvg = G['MOTIFLER'], G['motif_svg']
    def _esvg(mo): return msvg(mo).replace(' motifi çizimi"', ' motif drawing"').replace(f'aria-label="{e(mo["ad"])} motif drawing"', f'aria-label="{e(M_EN[mo["slug"]]["ad"])} motif drawing"')
    _ms = lambda t: re.sub(r'\[(\d+)\]', lambda m: f'<sup><a href="#k{m.group(1)}">[{m.group(1)}]</a></sup>', e(t))
    MOT = [mo for mo in MOT if mo['slug'] in M_EN]
    for mo in MOT:
        r = M_EN[mo['slug']]; path = f'/en/symbols/{r["slug"]}/'
        bit = ''.join(f'<li><a href="/en/{x}/"><b>{e(name(byId[x]))}</b></a>: {e(r["notes"].get(x, ""))}</li>' for x, n in mo['bitkiler'] if x in byId)
        same = [o for o in MOT if o['tema'] == mo['tema'] and o is not mo]
        kay = '<ol class="refs">' + ''.join((f'<li id="k{j}"><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa_en(u, t))}</a></li>' if u else f'<li id="k{j}"><cite>{e(_apa_en(u, t))}</cite></li>') for j, (t, u) in enumerate(mo['kaynaklar'], 1)) + '</ol>'
        body = f"""<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/symbols/">Symbols</a><span>/</span><span>{e(r["ad"])}</span></nav>
<article class="sheet">
<header class="motif-head"><div class="motif-art">{_esvg(mo)}</div><div><span class="eyebrow">{e(r["bolge"])} · {e(TEMA_EN.get(mo["tema"], ""))}</span><h1>{e(r["ad"])}</h1><p class="lede">{e(r["kisa"])}</p></div></header>
<section class="sec"><h2>What does it mean?</h2><p>{_ms(r["anlam"])}</p></section>
{('<section class="sec"><h2>Related plants</h2><ul class="otherlist">' + bit + '</ul></section>') if bit else ''}
{('<section class="sec"><h2>Same theme</h2><div class="motif-mini">' + ''.join(f'<a href="/en/symbols/{M_EN[o["slug"]]["slug"]}/">{_esvg(o)}<span>{e(M_EN[o["slug"]]["ad"])}</span></a>' for o in same) + '</div></section>') if same else ''}
<section class="sec"><h2>Sources</h2>{kay}</section>
<aside class="disclaimer" role="note"><b>A cultural record.</b> The meanings of motifs are given as the sources state them; the same motif may be read differently in different regions.</aside>
<p class="updated">Drawing: Bitki Tabanı, interpreted from the traditional motif.</p>
</article>"""
        write(path, page(f'{r["ad"]} motif: meaning and origin | Bitki Tabanı', f'{r["ad"]} ({r["bolge"]}): {r["kisa"]}'[:158], path, f'/semboller/{mo["slug"]}/', body, 'symbols', narrow=True,
              extra=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Article","headline":r["ad"] + " motif","description":r["kisa"],"inLanguage":"en","url":BASE+path,"author":AUTHOR,"citation":[t for t, u in mo["kaynaklar"]]}, ensure_ascii=False)}</script>'))
    _chips = '<button type="button" class="chip" data-t="" aria-pressed="true">All</button>' + ''.join(f'<button type="button" class="chip" data-t="{k}" aria-pressed="false">{e(v)}</button>' for k, v in TEMA_EN.items())
    _sc = ''.join(f'<a class="motifcard" data-t="{mo["tema"]}" href="/en/symbols/{M_EN[mo["slug"]]["slug"]}/">{_esvg(mo)}<b>{e(M_EN[mo["slug"]]["ad"])}</b><span class="muted-s">{e(M_EN[mo["slug"]]["bolge"])}</span></a>' for mo in MOT)
    write('/en/symbols/', page('Symbols: from kilim motifs to the chakana, their meanings and origins | Bitki Tabanı', 'Eye, cocklebur, elibelinde, ram’s horn, tree of life, chakana, kené: traditional motifs from Anatolia to the Andes, with meanings, sources and related plants.', '/en/symbols/', '/semboller/',
          f"""<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Symbols</span></nav><header class="page-head"><span class="eyebrow">Symbols · {len(MOT)} motifs</span><h1>Symbols</h1><p>From the evil-eye motif in kilims to the stepped cross of the Andes: motifs woven, dyed and drawn across generations. We have redrawn each by hand and explain its meaning with sources and the plants it is linked to.</p></header>
<div class="chips motif-filtre" role="group" aria-label="By theme">{_chips}</div>
<div class="motifgrid">{_sc}</div>
<script>(function(){{var B=document.querySelectorAll('.motif-filtre .chip');B.forEach(function(b){{b.addEventListener('click',function(){{var t=b.dataset.t;B.forEach(function(x){{x.setAttribute('aria-pressed',x===b?'true':'false')}});document.querySelectorAll('.motifcard').forEach(function(c){{c.hidden=!!t&&c.dataset.t!==t}})}})}})}})();</script>""", 'symbols', narrow=True))

    # ---------- folk medicine stories ----------
    try:
        from halk_en import H_EN
    except ImportError:
        H_EN = {}
    HK = [h for h in G['HIK'] if h['slug'] in H_EN]
    _hb = G['_hik_bitki']
    HSL = _HSL
    def _hcard(h):
        r = H_EN[h['slug']]; bp = _hb(h)
        img = f'<img src="/img/{bp}-500.jpg" alt="" loading="lazy" width="500" height="333">' if bp and bp in IMG else ''
        return f'<li class="hk"><a href="/en/stories/{HSL[h["slug"]]}/">{img}<b>{e(r["baslik"])}</b><span class="muted-s">{e(r.get("yore", ""))}</span></a></li>'
    for h in HK:
        r = H_EN[h['slug']]; bp = _hb(h); path = f'/en/stories/{HSL[h["slug"]]}/'
        rel = [x for x in HK if x is not h and _hb(x) == bp and bp][:3] or [x for x in HK if x is not h][:3]
        src = (f'<a href="{h["kaynak"][1]}" target="_blank" rel="noopener">{e(h["kaynak"][0])}</a>' if h['kaynak'][1] else f'<cite>{e(h["kaynak"][0])}</cite>')
        body = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/stories/">Stories</a><span>/</span><span>{e(r["baslik"])}</span></nav>'
                f'<article class="hikaye"><header class="page-head"><span class="eyebrow">From folk medicine{" · " + e(r["yore"]) if r.get("yore") else ""}</span><h1>{e(r["baslik"])}</h1></header>'
                + (f'<img class="hk-kapak" src="/img/{bp}-960.jpg" alt="{e(name(byId[bp]))}" width="960" height="640">' if bp and bp in IMG else '')
                + f'<p class="lead">{e(r["post"])}</p><p class="muted-s">Source: {src} ({e(r.get("kisa", ""))}). This is a folk record, not a treatment recommendation.</p>'
                + (f'<section class="sec"><h2>The plant in this story</h2><div class="grid sim">{card(byId[bp])}</div></section>' if bp else '')
                + f'</article><section class="sec"><h2>More stories</h2><ul class="hklist">{"".join(_hcard(x) for x in rel)}</ul><p><a href="/en/stories/">All stories →</a></p></section>')
        write(path, page(f'{r["baslik"]} | Bitki Tabanı', r['post'][:155].rsplit(' ', 1)[0] + '…', path, f'/hikaye/{h["slug"]}/', body, 'stories', narrow=True,
              extra=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Article","headline":r["baslik"][:110],"inLanguage":"en","url":BASE+path,"author":AUTHOR,"citation":h["kaynak"][0]}, ensure_ascii=False)}</script>',
              image=(f'{BASE}/img/{bp}-960.jpg' if bp and bp in IMG else None)))
    if HK:
        write('/en/stories/', page('Stories from folk medicine: sourced tales from Anatolia and beyond | Bitki Tabanı', f'{len(HK)} short, sourced stories from Anatolian folk medicine, old medical texts, archaeology and ritual plants around the world.', '/en/stories/', '/blog/',
              f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Stories</span></nav><header class="page-head"><span class="eyebrow">{len(HK)} stories</span><h1>Stories from folk medicine</h1><p>Short stories from Anatolian villages, healers’ hearths, old medical texts and archaeology, and from ritual plant traditions around the world. Every story rests on a source. For longer pieces see the <a href="/en/articles/">articles</a>.</p></header><ul class="hklist">{"".join(_hcard(h) for h in reversed(HK))}</ul>', 'stories', narrow=True))

    # ---------- articles (blog) ----------
    from yazilar_en import Y_EN
    YZ = [y for y in G['YAZILAR'] if y['slug'] in Y_EN]
    for y in YZ:
        r = Y_EN[y['slug']]; path = f'/en/articles/{r["slug"]}/'
        def _al(m):
            pid = m.group(1)
            if pid not in byId: return pid
            nm = name(byId[pid]); nm = nm if nm.startswith(('St ', 'St.', 'Saint')) else nm[:1].lower() + nm[1:]
            return f'<a href="/en/{pid}/">{e(nm)}</a>'
        _ap = lambda t: re.sub(r'\[(\d+)\]', lambda m: f'<sup><a href="#k{m.group(1)}">[{m.group(1)}]</a></sup>', re.sub(r'\{([a-z0-9]+)\}', _al, e(t)))
        secs = ''.join(f'<section class="sec"><h2>{e(h)}</h2>' + ''.join(f'<p>{_ap(x)}</p>' for x in ps) + '</section>' for h, ps in r['bolumler'])
        kay = '<ol class="refs">' + ''.join((f'<li id="k{j}"><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa_en(u, t))}</a></li>' if u else f'<li id="k{j}"><cite>{e(_apa_en(u, t))}</cite></li>') for j, (t, u) in enumerate(y['kaynaklar'], 1)) + '</ol>'
        bit = ''.join(f'<a class="chip" href="/en/{x}/">{e(name(byId[x]))}</a>' for x in y['bitkiler'] if x in byId)
        img = next((f'{BASE}/img/{x}-960.jpg' for x in y['bitkiler'] if x in IMG), None)
        body = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><a href="/en/articles/">Articles</a><span>/</span><span>{e(r["baslik"])}</span></nav>
<article class="sheet yazi"><header class="page-head"><span class="eyebrow">Article · {e(y["tarih"])}</span><h1>{e(r["baslik"])}</h1><p class="lede">{e(r["giris"])}</p></header>
{secs}
{('<section class="sec"><h2>Plants in this article</h2><div class="chips">' + bit + '</div></section>') if bit else ''}
<section class="sec"><h2>Sources</h2>{kay}</section>
<aside class="disclaimer" role="note"><b>A cultural record.</b> Rituals and beliefs are described as the heritage of the communities that keep them alive; this is not a recommendation for use.</aside></article>'''
        write(path, page(f'{r["baslik"]} | Bitki Tabanı', r['aciklama'], path, f'/yazilar/{y["slug"]}/', body, 'articles', narrow=True,
              extra=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Article","headline":r["baslik"],"description":r["aciklama"],"inLanguage":"en","url":BASE+path,"author":AUTHOR,"datePublished":y["tarih"],"citation":[t for t, u in y["kaynaklar"]]}, ensure_ascii=False)}</script>', image=img))
    al = ''.join(f'<li><a href="/en/articles/{Y_EN[y["slug"]]["slug"]}/"><b>{e(Y_EN[y["slug"]]["baslik"])}</b></a><span>{e(Y_EN[y["slug"]]["aciklama"])}</span></li>' for y in YZ)
    write('/en/articles/', page('Articles: shamanism, sacred trees, teacher plants and the history of plant medicine | Bitki Tabanı', 'Sourced articles on shamanism, sacred trees, teacher plants and the history of plant medicine in Anatolia.', '/en/articles/', '/blog/',
          f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span>/</span><span>Articles</span></nav><header class="page-head"><span class="eyebrow">{len(YZ)} articles</span><h1>Articles</h1><p>Longer, sourced pieces on shamanism, sacred trees, teacher plants and the history of plant medicine in Anatolia.</p></header><section class="sec"><ul class="guidelist">{al}</ul></section>', 'articles', narrow=True))

    # ---------- hreflang on Turkish pages ----------
    for en_path, tr_path in PAIRS.items():
        f = os.path.join(OUT, tr_path.strip('/'), 'index.html') if tr_path != '/' else os.path.join(OUT, 'index.html')
        if not os.path.exists(f): continue
        h = open(f, encoding='utf-8').read()
        if 'hreflang="en"' in h: continue
        # x-default İngilizceye: Türkçe ya da İngilizce dışında bir dille gelen
        # ziyaretçi için en makul karşılama o. Eskiden Türkçeye gidiyordu.
        tag = f'<link rel="alternate" hreflang="tr" href="{BASE}{tr_path}">\n<link rel="alternate" hreflang="en" href="{BASE}{en_path}">\n<link rel="alternate" hreflang="x-default" href="{BASE}{en_path}">\n'
        h = h.replace('<link rel="canonical"', tag + '<link rel="canonical"', 1)
        h = h.replace('{a("/hesap/"', '{a("/hesap/"')
        h = h.replace('<!--LANG-->', f'<a href="{en_path}" lang="en" hreflang="en">English</a>', 1)
        # Üst çubuktaki dil düğmesi. İngilizce sayfalarda "Türkçe" bağlantısı
        # zaten üst çubukta duruyordu; Türkçe sayfalarda yalnız menünün içinde
        # gömülüydü, yani geçiş tek yönlü görünüyordu. Yer tutucu yalnız
        # İngilizce karşılığı OLAN sayfalarda doluyor — hreflang kuralıyla
        # aynı: karşılık yoksa bağlantı da yok.
        h = h.replace('<!--LANGNAV-->', f'<a class="langsw" href="{en_path}" lang="en" hreflang="en">English</a>', 1)
        open(f, 'w', encoding='utf-8').write(h)
    return sorted(PAIRS)
