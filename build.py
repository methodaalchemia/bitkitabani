import json, os, shutil, html, re, urllib.parse, datetime
from kunye_ld import cite_ld
HERE = os.path.dirname(os.path.abspath(__file__))
from refs import WIKI, POWO, NCCIH, EMA, OTHER, FILES, BAYTOP
from monograflar import MONOGRAF as _MONOGRAF
# Tür düzeyinde eşleşen TİTCK monografları EMA listesine katılıyor; etiketi
# ref_items() içinde 'TİTCK monografı' olarak basılıyor.
for _mid, (_mla, _murl) in _MONOGRAF.items():
    if not any('titck.gov.tr' in _u for _, _u in EMA.get(_mid, [])):
        EMA.setdefault(_mid, []).append((_mla, _murl))
SON_DOGRULAMA = {}
from metinler import UI
from kunye_elle import ELLE as APA_ELLE, BAYTOP_APA, ema_apa, nccih_apa, powo_apa, powo_adres
from kunye_elle import METIN as APA_METIN

# POWO kalıcı kayıt kimlikleri (tools/powo.py üretir). Künyelerde arama
# sorgusu adresi yerine kaydın kendi adresi kullanılır; çözülemeyen adlar
# eski arama adresine düşer. POWO damarlı bitki listesi olduğu için
# mantarlar burada yok: onlara POWO künyesi yazılmaz.
POWO_KIMLIK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'powo_kimlik.json'), encoding='utf-8'))
# POWO (Plants of the World Online) damarlı bitkilerin kontrol listesidir:
# mantarlar, likenler ve algler orada yoktur. Bu cinslerden hiçbiri için
# POWO künyesi üretilmez — yoksa sayfada var olmayan bir botanik kayda
# atıf yapılmış olur.
MANTAR = ('Amanita', 'Ganoderma', 'Cordyceps', 'Inonotus', 'Lentinula', 'Psilocybe',
          'Cetraria', 'Fucus', 'Laminaria', 'Ascophyllum', 'Chondrus', 'Spirulina',
          'Arthrospira', 'Chlorella', 'Usnea', 'Lobaria', 'Trametes', 'Hericium',
          'Grifola', 'Agaricus', 'Pleurotus', 'Claviceps')

from baytop_kar import KAR as BKAR
from extra import EK, KORUMA, YASAL, YASAL_AD, BR_GEO, ALT
from etkilesim import ETK
from seo import SEO
from zehirli import KARIS as ZKARIS, HALK as ZHALK, NEDEN as ZNEDEN, KAYNAK as ZKAYNAK, EV as ZEV, EV_METIN as ZEV_M, LISTE as ZLISTE, LISTE_METIN as ZLISTE_M, BENZER as ZBENZER
from derin import D as DERIN
from gozden import KISI as GZ_KISI, SAYFALAR as GZ
KAN_AD = {'klinik': 'Klinik kanıt', 'sinirli': 'Sınırlı kanıt', 'geleneksel': 'Yalnızca geleneksel', 'yok': 'Kanıt yok'}
AUTHOR = {'@type': 'Person', 'name': 'Edanaz Tınmazlar', 'alternateName': 'Edanaz Tinmazlar', 'url': 'https://bitkitabani.com/yontem/#hazirlayan', 'jobTitle': 'Bitki Tabanı kurucusu ve yazarı', 'alumniOf': ['Özyeğin Üniversitesi', 'Pekin Üniversitesi', 'Bournemouth University', 'Anadolu Üniversitesi'], 'sameAs': ['https://www.linkedin.com/in/edanaz-tinmazlar-%E6%B8%B8%E5%AD%90%E6%84%8F-588285110/', 'https://www.instagram.com/teda.naz/']}
SOCIAL = '<span class="social"><a href="https://www.linkedin.com/in/edanaz-tinmazlar-%E6%B8%B8%E5%AD%90%E6%84%8F-588285110/" rel="me noopener">LinkedIn</a> · <a href="https://www.instagram.com/teda.naz/" rel="me noopener">Instagram</a></span>'
BIO = 'Edanaz Tınmazlar, Bitki Tabanı’nın kurucusu ve yazarı. Özyeğin Üniversitesi’nde Uluslararası İlişkiler okudu; Pekin Üniversitesi’nde Çince eğitimi aldı ve İngiltere’de Bournemouth Üniversitesi’nde Dijital Pazarlama Yönetimi yüksek lisansını derece ile tamamladı. Bu akademik geçmişin ve beyaz yakalı bir kariyerin ardından yön değiştirerek kendini bitkilere adadı; bugün Anadolu Üniversitesi’nde Tarım Teknolojisi okuyor. Bitki Tabanı’ndaki her kaydı akademik saha çalışmalarına, resmî monograflara ve hakemli yayınlara dayandırarak hazırlıyor; halk bilgisini bilimsel kanıttan ayrı tutuyor, okur katkılarını kaynak olmadan yayımlamıyor. Gelibolu’da yaşıyor; Saros ile Çanakkale Boğazı arasında, adını kendisinden ve kardeşi Alp’ten alan aile bahçesi <a href="https://alpedaciftligi.com/" target="_blank" rel="noopener">Alp’Eda Çiftliği</a>’nin pazarlamasını yürütüyor. 1.450 Chandler ceviz ağacının bulunduğu bahçede ceviz damla sulamayla yetiştiriliyor, gölgede doğal hava akımıyla kurutuluyor; hasattan sevkiyata her aşama aynı çiftlikte yapılıyor.'
import mapgeo, math
IMG = json.load(open(os.path.join(HERE, 'images.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'images.json')) else {}

BASE = 'https://bitkitabani.com'
OUT = os.path.join(HERE, 'site')
shutil.rmtree(OUT, ignore_errors=True)   # her derleme temiz başlar: kaldırılan sayfalar yayında kalmasın
D = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))
REG, KAT, KANIT, GUV, P, BR, EXTRA = D['REG'], D['KAT'], D['KANIT'], D['GUV'], D['P'], D['BR'], D['EXTRA']
for i, p in enumerate(P): p['no'] = i + 1

# ---------- veri makalesi alanları: neden_burada + kabul edilen ad ----------
# 18 Aralık 2026, makale hattının onayıyla. Alanlar kayıt kaynaklarına
# dağıtılmıyor; türetilmiş veri `ad_veri.py`de tek dosyada duruyor (refs.OTHER
# ve titck.TITCK ile aynı desen). Kayıt kendi alanını taşıyorsa o kazanır.
try:
    import ad_veri as _AV
    NEDEN_EN = {}
    for _p in P:
        _nd = _AV.NEDEN.get(_p['id'])
        if _nd:
            _p.setdefault('neden', _nd[0])
            NEDEN_EN[_p['id']] = _nd[1]
        _ad = _AV.ADLAR.get(_p['id'])
        if _ad:
            # 18 Aralık: beşinci öğe otorite; boşsa POWO. Mantar, liken ve alg
            # POWO'nun kapsamı dışında ve kendi sicillerine soruldu.
            _kad, _yzr, _syn, _trh = _ad[:4]
            _otr = _ad[4] if len(_ad) > 4 and _ad[4] else _AV.OTORITE
            _p.setdefault('kabul_ad', _kad)
            if _yzr: _p.setdefault('yazar', _yzr)
            if _syn: _p.setdefault('sinonim', _syn)
            _p.setdefault('otorite', _otr)
            _p.setdefault('otorite_tarih', _trh)
except ImportError:
    NEDEN_EN = {}
    print('⚠ ad_veri.py yok; neden_burada ve kabul edilen ad alanları boş kalacak')
GUV['yuksek'] = 'Yüksek risk'
# 14 Aralık 2026 — 'Genelde güvenli' etiketi askıya alındı. Köse değerlendirmesi:
# maca sayfası bu etiketi taşırken metninde hipertansiyon, hormona bağlı kanser,
# hamilelik, emzirme ve 12 yaş altı kontrendikasyonları yazıyor. Ölçüldü: 132
# 'dusuk' kaydın 107'sinin metninde bir uyarı geçiyor, 12'sinde ölüm/zehirlenme.
# Hangisinin doğru olduğu kayıt hattının kararı; o karar verilene kadar etiket
# güvence vermiyor, metne yönlendiriyor. Geri almak bu satırı silmek.
GUV['dusuk'] = 'Güvenlik notuna bakın'

# 16 Aralık 2026 — askı YARIM KALMIŞTI. Rozet sözlükten geldiği için değişti,
# ama açıklama şeridi ile etiket sözlüğünün metni ELDE yazılıydı: 883 sayfada
# "Genelde güvenli" kaldı. maca sayfası aynı anda hem "Güvenlik notuna bakın"
# hem "Genelde güvenli" diyordu — düzeltme okurun tarafında hiç gerçekleşmemiş,
# yalnız yer değiştirmişti. Makale hattı ölçüp bildirdi.
#
# Artık üçü de tek yerden geliyor: aşağıdaki sözlükler ve yukarıdaki satır
# silinince rozet, şerit ve sözlük birlikte eski hâline döner.
GUV_KISA = {'dusuk': 'etiket gözden geçiriliyor, notu okuyun',
            'orta': 'etkileşim ya da doz riski',
            'yuksek': 'zehirli ya da ciddi yan etkili'}
GUV_TANIM = {'dusuk': 'Bu etiket askıya alındı: bir kısmı kendi güvenlik notundaki '
                      'kontrendikasyonlarla çelişiyordu. Denetim bitene kadar '
                      'sayfadaki güvenlik notu geçerlidir.',
             'orta': 'İlaç etkileşimi, doz ya da belirli gruplar (hamileler, çocuklar, '
                     'kronik hastalar) için risk var.',
             'yuksek': 'Zehirli ya da ciddi yan etkileri olan bitkiler. Kültürel ve '
                       'tarihî önemleri için yer alırlar; kullanım önerisi değildir.'}

def guv_aski(p):
    """Etiketin neden güvence vermediğini sayfada yazar. Boş etiket bırakmak,
    okuyana 'söylenecek bir şey yok' dedirtebilir; sebebini yazmak daha dürüst."""
    if p.get('guv') != 'dusuk':
        return ''
    return ('<p class="aski"><b>Not:</b> Bu bitkinin güvenlik etiketi gözden '
            'geçiriliyor. Yukarıdaki güvenlik notu geçerlidir; etiket, notla '
            'tutarlılığı denetlenene kadar bir güvence olarak okunmamalıdır.</p>')
byId = {p['id']: p for p in P}
INAT = json.load(open(os.path.join(HERE, 'inat.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'inat.json')) else {}
AYLAR = ['ocak', 'şubat', 'mart', 'nisan', 'mayıs', 'haziran', 'temmuz', 'ağustos', 'eylül', 'ekim', 'kasım', 'aralık']
def kar_blok(ek, pid):
    """Karıştırma riski bölümü: yalnızca kaynakta karışma riski varsa yazılır."""
    k = (ek.get('karisma') or '').strip()
    b = BKAR.get(pid, '')
    if not k and not b: return ''
    return ('<h3 class="alt-h">Karıştırma riski</h3><div class="callout orta">'
            + (f'<p>{e(k)}</p>' if k else '') + (f'<p>{e(b)}</p>' if b else '') + '</div>')


def inat_satir(pid):
    x = INAT.get(pid) or {}
    if not x.get('toplam') or x['toplam'] < 5: return ''
    ay = x['ay']; m = max(ay); yog = [i for i in range(12) if ay[i] >= m * 0.5]
    bar = ''.join(f'<span title="{AYLAR[i].capitalize()}: {ay[i]}" style="height:{max(2, round(28 * ay[i] / m))}px"></span>' for i in range(12))
    return (f'<div><dt>Türkiye’de gözlem</dt><dd><span class="inat-bar" aria-hidden="true">{bar}</span> {x["toplam"]} doğrulanmış gözlem; en çok {AYLAR[yog[0]]}–{AYLAR[yog[-1]]} aylarında. '
            f'<a href="https://www.inaturalist.org/observations?taxon_id={x["taxon_id"]}&amp;place_id=7183&amp;quality_grade=research" rel="noopener">iNaturalist</a></dd></div>')
_TM = os.path.join(HERE, 'img', 'tanima', 'meta.json')
TANIMA = json.load(open(_TM, encoding='utf-8')) if os.path.exists(_TM) else {}
TANIMA_AD = {'cizim': 'Botanik çizim', 'cicek': 'Çiçekli hâli', 'kuru': 'Kurutulmuş hâli'}
def tanima_html(pid, h2=True):
    figs = []
    for t in ('cizim', 'kuru'):  # ana fotoğraf zaten çiçekli hâli
        x = TANIMA.get(f'{pid}:{t}')
        if isinstance(x, dict) and os.path.exists(os.path.join(HERE, 'img', 'tanima', f'{pid}-{t}.jpg')):
            figs.append(f'<figure class="tn-{t}"><img src="/img/tanima/{pid}-{t}.jpg" alt="{TANIMA_AD[t]}" loading="lazy" width="400" height="500"><figcaption><b>{TANIMA_AD[t]}</b><br><a href="{x["page"]}" rel="noopener">{e(x.get("artist", ""))}</a> · {e(x.get("license", ""))}</figcaption></figure>')
    if not figs: return ''
    return (f'<section class="sec" id="tanima"><h2>{UI.TANIMA}</h2>' if h2 else '') + f'<div class="tanima">{"".join(figs)}</div>' + ('</section>' if h2 else '')
# kaynaklı halk hekimliği kayıtları (halk.py): bitki sayfasının geleneksel kullanım bölümüne ve kaynaklarına eklenir
from halk import site_kul as _site_kul
from ege import EGE, KAYNAK as EGE_KAYNAK
def ege_html(pid, ad):
    x = EGE.get(pid)
    if not x: return ''
    c = []
    if x.get('genel'):
        sira, kay, yay = x['genel']
        c.append(f'Türkiye’de 1928–2014 arasında yapılmış etnobotanik çalışmalarda en sık kaydedilen {sira}. bitki: {yay} yayında {kay} kullanım kaydı.')
    if x.get('kul'): c.append(f'Tıbbi kullanımı {x["lit"]} yayında kayıtlı. En sık geçen amaçlar (yayın sayısı): {x["kul"]}.')
    if x.get('alan'):
        c.append('Halk arasında en sık kullanılan bitkiler sıralamasında: ' + '; '.join(f'{a} için {i}. sırada ({cs} çalışma)' for a, i, k, cs in x['alan']) + '.')
    if x.get('adlar'): c.append(f'Kayıtlı yöresel adları (çalışma sayısı): {x["adlar"]}.')
    if x.get('yaraotu'): c.append(f'{x["yaraotu"]}’da “yara otu” adıyla anılıyor.')
    return ('<aside class="ege"><h3>Türkiye’deki halk kayıtları</h3>' + ''.join(f'<p>{e(t)}</p>' for t in c) +
            f'<p class="muted-s">Bunlar halk arasında kayıtlı kullanımlardır, etkinlik kanıtı değildir. Kaynak: <a href="{EGE_KAYNAK[1]}" target="_blank" rel="noopener">Türkiye’nin Etnobotanik Veritabanı (Ege Üniversitesi, 2020)</a>; 930 çalışmadan 81.526 kayıt.</p></aside>')
_hk, _hs = _site_kul()
for _i, _u in _hk.items():
    if _i in byId: byId[_i]['kul'] = [list(x) for x in byId[_i]['kul']] + [list(x) for x in _u]
for _i, _s in _hs.items():
    for _x in _s:
        if _x not in OTHER.get(_i, []): OTHER.setdefault(_i, []).append(_x)
TODAY =datetime.date.today().isoformat()
def _git_date():
    try:
        import subprocess
        out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', 'data.json', 'extra.py', 'refs.py', 'build.py'], cwd=HERE, capture_output=True, text=True, timeout=10).stdout.strip()
        return out or TODAY
    except Exception:
        return TODAY
CONTENT_DATE = _git_date()
try:
    _wr = re.sub(r'^\s*//.*$', '', open(os.path.join(HERE, 'wrangler.jsonc'), encoding='utf-8').read(), flags=re.M)
    GOOGLE_CLIENT_ID = json.loads(_wr).get('vars', {}).get('GOOGLE_CLIENT_ID', '')
except Exception:
    GOOGLE_CLIENT_ID = ''
try:
    from zoneinfo import ZoneInfo
    LOCAL_DAY = datetime.datetime.now(ZoneInfo('Europe/Istanbul')).date()
except Exception:
    LOCAL_DAY = datetime.date.today()
if os.environ.get('BT_DAY'): LOCAL_DAY = datetime.date.fromisoformat(os.environ['BT_DAY'])   # deneme için

# ---------- yayın kuyruğu: her gün bir yeni bitki (kuyruk/ klasörü) ----------
import kuyruk as _K
YENI, EN_NEW, ETK_EN_NEW, KUYRUK_LEFT = {}, {}, {}, []
ARSIV = set()
for _q in _K.Q:
    _d = datetime.date.fromisoformat(_q['yayin'])
    if _q['id'] in byId: continue
    if _d > LOCAL_DAY: KUYRUK_LEFT.append(_q); continue
    _q = dict(_q); _id = _q['id']; YENI[_id] = _d
    if _q.pop('arsiv', None): ARSIV.add(_id)   # toplu eklenen kayıt: yayında, ama "günün yeni bitkisi" akışına girmez
    # Vurgu yıldızları yalnızca gövde metninde anlamlı (bkz. ev()). `diger`,
    # `ek` ve `ilginc` alanları JSON-LD'ye, RSS'e, veri dosyalarına ve
    # llms-full.txt'ye de gidiyor; oralarda yıldız düz metin olarak
    # görüneceği için bu alanlarda baştan temizleniyor.
    if isinstance(_q.get('diger'), str): _q['diger'] = _q['diger'].replace('**', '')
    if isinstance(_q.get('ilginc'), str): _q['ilginc'] = _q['ilginc'].replace('**', '')
    if isinstance(_q.get('ek'), dict):
        _q['ek'] = {_k2: (_v2.replace('**', '') if isinstance(_v2, str) else _v2)
                    for _k2, _v2 in _q['ek'].items()}
    EK[_id] = _q.pop('ek'); POWO[_id] = _q.pop('taxon')
    EN_NEW[_id] = _q.pop('en')
    if _q.get('etk_en'): ETK_EN_NEW[_id] = _q['etk_en']
    if _q.get('etk'): ETK[_id] = _q['etk']
    if _q.get('ema'): EMA[_id] = _q['ema']
    if _q.get('son_dogrulama'): SON_DOGRULAMA[_id] = _q['son_dogrulama']
    if _q.get('nccih'): NCCIH[_id] = _q['nccih']
    if _q.get('kaynak'): OTHER.setdefault(_id, []).extend(_q['kaynak'])
    if _q.get('koruma'): KORUMA[_id] = _q['koruma']
    # 27 Kasım 2026: bu satır kuyruk kaydının `yasal` METNİNİ, (seviye, metin)
    # demeti bekleyen YASAL sözlüğüne yazıyordu. tags() `y[0]`'ı seviye sanıp
    # metnin ilk harfini okuyor ve YASAL_AD['B'] diye patlıyordu — derleme
    # yarıda kalıyor, site 70 sayfada kesiliyor. Yayımdaki 13 kayıtta bu alan
    # istisnasız string ve data.json'dan geldiği için bu satırdan hiç geçmiyor;
    # hata ancak `yasal` taşıyan bir KUYRUK kaydı etkinleşince ortaya çıkıyor
    # (kırmızı melek borazanı, yayın 27 Kasım). Üstelik extra.YASAL'da zaten
    # doğru demeti olan bir kaydın (chaliponga) demetini de eziyordu.
    # Kural: Türkiye rozeti yalnız extra.YASAL'dan gelir; kaydın `yasal`
    # metni "Diğer ülkeler" paragrafıdır ve kayıtta kalır.
    EXTRA[_id] = list(_q.get('rel', []))
    for _r in _q.get('rel', []):
        if _r in byId or _r in YENI: EXTRA.setdefault(_r, []).append(_id)
    for _k in ('etk', 'etk_en', 'ema', 'nccih', 'kaynak', 'koruma', 'rel', 'yayin', 'foto', 'ig'): _q.pop(_k, None)
    P.append(_q); byId[_id] = _q
for i, p in enumerate(P): p['no'] = i + 1

# ---------- veri makalesi alanları: neden_burada + kabul edilen ad ----------
# 18 Aralık 2026, makale hattının onayıyla. Alanlar kayıt kaynaklarına
# dağıtılmıyor; türetilmiş veri `ad_veri.py`de tek dosyada duruyor (refs.OTHER
# ve titck.TITCK ile aynı desen). Kayıt kendi alanını taşıyorsa o kazanır.
try:
    import ad_veri as _AV
    NEDEN_EN = {}
    for _p in P:
        _nd = _AV.NEDEN.get(_p['id'])
        if _nd:
            _p.setdefault('neden', _nd[0])
            NEDEN_EN[_p['id']] = _nd[1]
        _ad = _AV.ADLAR.get(_p['id'])
        if _ad:
            # 18 Aralık: beşinci öğe otorite; boşsa POWO. Mantar, liken ve alg
            # POWO'nun kapsamı dışında ve kendi sicillerine soruldu.
            _kad, _yzr, _syn, _trh = _ad[:4]
            _otr = _ad[4] if len(_ad) > 4 and _ad[4] else _AV.OTORITE
            _p.setdefault('kabul_ad', _kad)
            if _yzr: _p.setdefault('yazar', _yzr)
            if _syn: _p.setdefault('sinonim', _syn)
            _p.setdefault('otorite', _otr)
            _p.setdefault('otorite_tarih', _trh)
except ImportError:
    NEDEN_EN = {}
    print('⚠ ad_veri.py yok; neden_burada ve kabul edilen ad alanları boş kalacak')

# ---------- familya adının normalleştirilmesi ----------
# Katalogda `fam` alanı iki biçimde yazılmış: "Lamiaceae" ve "Lamiaceae (ballıbabagiller)".
# Bu, 30 familyayı ikiye bölüyordu (Lamiaceae 14 + 7 ayrı sayfa sayılıyordu) ve slug
# parantezli addan üretildiği için sitemap'e boşluklu, istenemeyen 8 adres giriyordu.
# Latince ad tek doğru anahtar; Türkçe karşılık zaten familya.py'deki FAM_TR'de duruyor.
# Parantez dışı kalan serbest not (tek kayıtta "eski sınıflamalarda Dracaenaceae")
# atılmıyor, `fam_not` alanında saklanıp bitki sayfasında gösteriliyor.
def _fam_ayir(f):
    """'Adoxaceae (mürvergiller; TİTCK Caprifoliaceae de yazıyor)'
       -> ('Adoxaceae', 'mürvergiller', 'TİTCK Caprifoliaceae de yazıyor')"""
    lat = re.split(r'[(;]', f)[0].strip().rstrip(',').strip()
    notlar = []
    m = re.search(r'\(([^)]*)\)', f)
    tr = ''
    if m:
        tr, _, ic_not = m.group(1).partition(';')
        tr = tr.strip()
        if ic_not.strip(): notlar.append(ic_not.strip())
        dis = f[m.end():]                      # parantezden sonra kalan ("; eski sınıflamalarda ...")
    else:
        dis = f[len(lat):]
    d = dis.lstrip(' ;').strip().rstrip('.')
    if d: notlar.append(d)
    return lat, tr, '; '.join(notlar)
FAM_TR_VERI = {}        # veride parantez içinde duran Türkçe familya adları
for p in P:
    _lat, _ftr, _fnot = _fam_ayir(p['fam'])
    if _ftr: FAM_TR_VERI.setdefault(_lat, _ftr)
    if _fnot: p['fam_not'] = _fnot
    p['fam'] = _lat
NEWEST = sorted((k for k in YENI if k not in ARSIV), key=lambda k: YENI[k], reverse=True)
def is_new(pid, days=7): return pid in YENI and (LOCAL_DAY - YENI[pid]).days < days
AYLAR =['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık']
GUNLER = ['Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi','Pazar']
def tr_date(d): return f'{d.day} {AYLAR[d.month-1]} {d.year}, {GUNLER[d.weekday()]}'
def slug_of(br): return br['a'] + ('-' + br['b'] if br.get('b') else '')
# Kaçırma ve vurgu. Kuyruk metinlerinde güvenlik açısından kritik cümleler
# **yıldızla** işaretleniyor. `ev` bunu <strong> yapar; gövde metninde
# kullanılır. `e` ise yıldızları sessizce atar: bir çağrı yeri `ev` yerine
# `e` kullanırsa sayfada yıldız görünmez, yalnızca vurgu kaybolur — meta
# etiketlerine ve JSON-LD'ye etiket sızmasın diye ayrımı böyle kuruyoruz.
_KACIR = lambda s: html.escape(str(s), quote=True)
_VURGU = re.compile(r'\*\*(.+?)\*\*', re.S)
e = lambda s: _KACIR(s).replace('**', '')
duz = lambda s: str(s).replace('**', '')
ev = lambda s: _VURGU.sub(r'<strong>\1</strong>', _KACIR(s)).replace('**', '')

# ---------- simgeler (basit çizgi simgeleri) ----------
IC = {'share': 'M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7 M12 3v13 M7 8l5-5 5 5', 'link': 'M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1 M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1',
      'print': 'M6 9V3h12v6 M6 18H4v-7h16v7h-2 M6 14h12v7H6z', 'chat': 'M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.9A8 8 0 1 1 21 12z',
      'uyku': 'M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z', 'oksuruk': 'M3 8h11a3 3 0 1 0-3-3 M3 12h15a3 3 0 1 1-3 3 M3 16h7', 'bogaz-agrisi': 'M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z',
      'mide-hazimsizlik': 'M5 19c0-8 5-14 14-14 0 9-6 14-14 14z M5 19l8-8', 'bulanti': 'M3 9c3-3 6 3 9 0s6 3 9 0 M3 15c3-3 6 3 9 0s6 3 9 0', 'soguk-alginligi': 'M12 2v20 M3.5 7l17 10 M20.5 7l-17 10',
      'kaygi-stres': 'M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z', 'eklem-agrisi': 'M8 8l8 8 M5 9a2 2 0 1 1 1.5-3.5A2 2 0 1 1 9 4 M19 15a2 2 0 1 1-1.5 3.5A2 2 0 1 1 15 20',
      'kabizlik': 'M12 4v14 M7 13l5 5 5-5', 'idrar-yolu': 'M8 4s4 5 4 8a4 4 0 0 1-8 0c0-3 4-8 4-8z M16 10s3 3.5 3 6a3 3 0 0 1-6 0c0-2.5 3-6 3-6z', 'kolesterol-tansiyon': 'M3 12h4l2-5 4 10 2-5h6',
      'cilt-yara': 'M8 3l13 13-5 5L3 8z M10 10l4 4', 'bacak-damar': 'M8 3c0 6 4 6 4 12s-2 6-2 6 M16 3c0 4-3 6-3 9', 'adet': 'M12 3a9 9 0 1 0 0 18 9 9 0 1 0 0-18z M12 3v18',
      'prostat': 'M12 3l7 3v6c0 5-3 8-7 9-4-1-7-4-7-9V6z', 'hafiza': 'M12 3v4 M12 17v4 M3 12h4 M17 12h4 M6 6l2.5 2.5 M15.5 15.5L18 18 M6 18l2.5-2.5 M15.5 8.5L18 6',
      'etk': 'M8 16l8-8a3.5 3.5 0 0 1 5 5l-8 8a3.5 3.5 0 0 1-5-5z M12 12l4 4', 'gebe': 'M12 7a2 2 0 1 0 0-4 2 2 0 0 0 0 4z M12 9v4c3 0 4 2 4 4s-2 4-4 4 M12 13v8',
      'tarif': 'M5 10h12v5a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5z M17 11h2a2 2 0 0 1 0 4h-2 M9 3c0 2 2 2 2 4 M13 3c0 2 2 2 2 4', 'takvim': 'M4 6h16v14H4z M4 10h16 M8 3v5 M16 3v5',
      'adlar': 'M4 5h16 M4 10h10 M4 15h16 M4 20h8', 'kars': 'M8 4v16 M16 4v16 M4 8h8 M12 16h8'}
def ico(n, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{IC[n]}"/></svg>' if n in IC else ''

# ---------- paylaş / yazdır çubuğu ----------
def sharebar(title, path):
    u = urllib.parse.quote(BASE + path, safe=''); t = urllib.parse.quote(title, safe='')
    wa = _icon('whatsapp', '') if os.path.exists(os.path.join(HERE, 'assets', 'icons', 'whatsapp.svg')) else ico('chat')
    return f'''<div class="sharebar noprint" data-url="{BASE}{path}" data-title="{e(title)}"><button type="button" class="sb-share" title="Paylaş" aria-label="Paylaş">{ico('share')}</button><a class="sb-wa" href="https://wa.me/?text={t}%20{u}" rel="noopener" target="_blank" title="WhatsApp’ta paylaş" aria-label="WhatsApp’ta paylaş">{wa}</a><button type="button" class="sb-copy" title="Bağlantıyı kopyala" aria-label="Bağlantıyı kopyala">{ico('link')}</button><button type="button" class="sb-print" title="Yazdır" aria-label="Yazdır">{ico('print')}</button><span class="sb-msg muted-s" role="status"></span></div>'''

# ---------- bülten kayıt kutusu ----------
def abone(kaynak, baslik='Ücretsiz e-posta kursu: Şifalı bitkilere başlangıç', alt='7 gün boyunca her sabah kısa, görsel bir ders: kanıtı okumak, doğru demlemek, güvenli kullanmak, doğada toplamak. Sonra her pazar haftanın bitkileri. Yazdırılabilir “Bitki–ilaç etkileşimi kartı” da hediye.', kurs=True):
    return f'''<section class="abone" aria-labelledby="ab-{kaynak[:20]}"><h2 id="ab-{kaynak[:20]}">{baslik}</h2><p>{alt}</p>
<form class="abone-form" data-kaynak="{e(kaynak)}"{' data-kurs="1"' if kurs else ''} novalidate><label class="vh" for="ab-e-{kaynak[:20]}">E-posta adresi</label><div class="row"><input id="ab-e-{kaynak[:20]}" type="email" name="email" placeholder="e-posta adresin" autocomplete="email" required><button type="submit" class="learn">{'Kursa başla' if kurs else 'Kaydol'}</button></div>
<input type="text" name="hp" tabindex="-1" autocomplete="off" class="vh" aria-hidden="true">
<label class="chk"><input type="checkbox" name="riza" required><span>{'E-posta adresimin 7 günlük kurs ve ardından haftalık bülten için saklanmasına ve bana e-posta gönderilmesine izin veriyorum.' if kurs else 'E-posta adresimin haftalık bülten için saklanmasına ve bana e-posta gönderilmesine izin veriyorum.'} <a href="/gizlilik/#bulten">Ayrıntılar</a></span></label>
<label class="chk"><input type="checkbox" name="duyuru"><span>İsteğe bağlı: Bitki Tabanı’nın atölye, doğa yürüyüşü ve gezi gibi duyurularını da almak istiyorum.</span></label>
<p class="muted-s abone-msg" role="status"></p></form><p class="tg-cta"><a class="cta" href="https://t.me/bitkitabani" rel="noopener" target="_blank">Telegram kanalında her akşam bir bitki →</a> <span class="muted-s tg-not">Bildirimle gelir, e-posta gerekmez.</span></p></section>'''

# ---------- rehber, tarif ve karşılaştırma bağlantıları (bitki sayfalarına da eklenir) ----------
from rehber import KONULAR
if 'pasiflora' not in byId:   # çarkıfelek kataloğa girene kadar rehber metinlerinde anılmaz
    for _k in KONULAR:
        for _f in ('ozet', 'aciklama'):
            if isinstance(_k.get(_f), str): _k[_f] = _k[_f].replace('Kediotu, melisa ve çarkıfelek', 'Kediotu ve melisa').replace(', çarkıfelek ve ashwagandha', ' ve ashwagandha')
from tarif import TARIFLER
from titck import M as TITCK, B as TITCK_B, LISTE as TITCK_LISTE
# --- yöre haritası: saha çalışmalarında bitkilerin kaydedildiği iller ---
import trmap as _TM
from yore import CALISMALAR as _YC, KAYIT as _YK, DETAY as _YD
_YCAL = {c['id']: c for c in _YC}
YORE_BITKI = {}   # bitki id → [çalışma]
YORE_IL = {}      # il → {'cal': [çalışma], 'bitki': {bitki id: [çalışma]}}
for _cid, _pid in _YK:
    if _pid not in byId: continue
    _c = _YCAL[_cid]
    YORE_BITKI.setdefault(_pid, []).append(_c)
    _d = YORE_IL.setdefault(_c['il'], {'cal': [], 'bitki': {}})
    if _c not in _d['cal']: _d['cal'].append(_c)
    _d['bitki'].setdefault(_pid, []).append(_c)
def _ilslug(il): return re.sub(r'[^a-z0-9]+', '-', il.lower().translate(str.maketrans('çğıöşüâîİ', 'cgiosuaii')).replace('i̇', 'i')).strip('-')
YORE_SAYFA = {il for il, d in YORE_IL.items() if len(d['bitki']) >= 8}   # az kayıtlı iller ince sayfa olmasın diye yayınlanmaz
def _ydet(c, pid):
    d = _YD.get(f"{c['id']}:{pid}")
    if not d: return ''
    return ' (' + '; '.join(x for x in [('yöresel adları: ' + e(d['ad'])) if d.get('ad') else '', ('kullanım: ' + e(d['kul'])) if d.get('kul') else ''] if x) + ')'
def _cal_ref(c): return f'<a href="{c["url"]}" target="_blank" rel="noopener">{e(c["yazar"])}, {c["yil"]}</a>'
def yore_html(pid):
    L = YORE_BITKI.get(pid)
    if not L: return ''
    by = {}
    for c in L: by.setdefault(c['il'], []).append(c)
    items = []
    for il in sorted(by, key=_trkey0):
        _ih = f'/yore/{_ilslug(il)}/' if il in YORE_SAYFA else f'/yoreler/#il-{_ilslug(il)}'
        ad = f'<a href="{_ih}">{e(il)}</a>'
        items.append(f'<li><b>{ad}</b>' + (' (' + ', '.join(e(c['ilce']) for c in by[il] if c['ilce']) + ')' if any(c['ilce'] for c in by[il]) else '') + ' · ' + '; '.join(_cal_ref(c) + _ydet(c, pid) for c in by[il]) + '</li>')
    return (f'<aside class="yore-k"><h3>Saha çalışmalarında kaydedildiği yöreler</h3><ul>{"".join(items)}</ul>'
            f'<p class="muted-s"><a href="/yoreler/">Bütün yöreler haritada →</a></p></aside>')
def halk_kutu(pid, ad):
    a, b = ege_html(pid, ad), yore_html(pid)
    if a and b:   # tek kutu: önce veritabanı sayıları, sonra yöreler
        b = b.replace('<aside class="yore-k"><h3>Saha çalışmalarında kaydedildiği yöreler</h3>', '<h4>Saha çalışmalarında kaydedildiği yöreler</h4>').replace('</aside>', '')
        return a.replace('<p class="muted-s">Bunlar halk', b + '<p class="muted-s">Bunlar halk', 1)
    return a or b
def _trkey0(w):
    T = 'abcçdefgğhıijklmnoöprsştuüvyz'
    return [(-1 if c == ' ' else T.index(c) if c in T else 100 + ord(c)) for c in w.replace('I', 'ı').replace('İ', 'i').lower()]
def tr_haritasi(vurgu=None):
    out = [f'<svg class="trmap" viewBox="{" ".join(map(str, _TM.VIEW))}" role="img" aria-label="Türkiye yöre haritası: saha çalışması olan iller renkli">']
    for il, d in _TM.IL.items():
        n = len(YORE_IL.get(il, {}).get('bitki', {}))
        cls = 'il' + (' var' if n else '') + (' on' if il == vurgu else '')
        if n:
            href = f'/yore/{_ilslug(il)}/' if il in YORE_SAYFA else f'/yoreler/#il-{_ilslug(il)}'
            out.append(f'<a href="{href}" aria-label="{e(il)}: {n} bitki"><path class="{cls}" d="{d}"><title>{e(il)}: {n} bitki</title></path></a>')
        else:
            out.append(f'<path class="{cls}" d="{d}"><title>{e(il)}</title></path>')
    for c in _YC:
        x, y = _TM.P(c['lon'], c['lat'])
        out.append(f'<circle class="nokta" cx="{x:.0f}" cy="{y:.0f}" r="6"><title>{e(c["il"])}{" · " + e(c["ilce"]) if c["ilce"] else ""}: {e(c["baslik"])}</title></circle>')
    return ''.join(out) + '</svg>'
def _il_bolum(il, d, baslik_tag='h2', kunye=True, kunye_acik=True):
    """kunye=False: dizinde yalnız il adı, bitki çipleri ve sayfa bağı kalır.
    Tam künyeler ilin kendi sayfasında; dizin yirmi il boyunca künye tekrarıyla ağırlaşıyordu."""
    bl = sorted(d['bitki'], key=lambda q: _trkey0(byId[q]['tr']))
    kartlar = ''.join(card(byId[q]) for q in bl)
    bas = f'<{baslik_tag}>{e(il)} <small class="muted-s">· {len(bl)} bitki</small></{baslik_tag}><div class="grid yore-grid">{kartlar}</div>'
    if not kunye:
        return bas + f'<p class="muted-s">{len(d["cal"])} saha çalışmasından derlendi.</p>'
    cal = ''.join(f'<li>{e(c["ilce"] + ": ") if c["ilce"] else ""}<a href="{c["url"]}" target="_blank" rel="noopener">{e(c["baslik"])}</a> · {e(c["yazar"])}, <i>{e(c["dergi"])}</i>, {c["yil"]}</li>' for c in d['cal'])
    if baslik_tag == 'h2' and not kunye_acik:
        # Dizinde künyeler kapalı durur: kendi sayfası olmayan illerde de liste
        # "il adı + bitki çipleri" olarak okunsun, künye isteyen açsın.
        return bas + (f'<details class="srcdet"><summary>{len(d["cal"])} saha çalışmasından derlendi · kaynakları gör</summary>'
                      f'<ul class="srclist">{cal}</ul></details>')
    return bas + f'<p class="muted-s">Kaynak saha çalışmaları:</p><ul class="srclist">{cal}</ul>'
from karsilastirma import KARS
from motifler import MOTIFLER as _MOTIF_HEPSI, TEMALAR, ESKI as MOTIF_ESKI, MSEO
from yazilar import YAZILAR
from kavramlar import KAVRAMLAR
KAV = sorted([k for k in KAVRAMLAR if datetime.date.fromisoformat(k['yayin']) <= LOCAL_DAY and k['bitki'] in byId], key=lambda k: k['yayin'])
# yayın tarihi verilmiş motifler o tarihe kadar görünmez (bağlı bitkisi henüz yayında değilse)
MOTIFLER = [m for m in _MOTIF_HEPSI if not m.get('yayin') or datetime.date.fromisoformat(m['yayin']) <= LOCAL_DAY]

import random as _rnd
def motif_svg(mo, size=None, cls='motif-svg', dosya=False):
    # dosya=True: Google Görseller satır içi <svg>'yi indekslemiyor, yalnız
    # <img src> içindeki görseli alıyor. Aynı çizim, bağımsız dosya olarak.
    r = _rnd.Random(mo['slug'])
    def wob(pts, amp):
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 3))
            for k in range(n):
                t = k / n; out.append((x0 + (x1 - x0) * t + r.uniform(-amp, amp), y0 + (y1 - y0) * t + r.uniform(-amp, amp)))
        out.append((pts[-1][0] + r.uniform(-amp, amp), pts[-1][1] + r.uniform(-amp, amp)))
        return out
    def path(pts):
        if len(pts) < 2: return ''
        d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
        for (ax, ay), (bx, by) in zip(pts[1:], pts[2:] + [pts[-1]]):
            d += f' Q{ax:.1f} {ay:.1f} {(ax + bx) / 2:.1f} {(ay + by) / 2:.1f}'
        return d
    _ink = MOTIF_INK if dosya else 'currentColor'
    body = ''.join(f'<path class="f" d="{path(wob(p, .45))}" fill="{_ink}" stroke="none" opacity=".9"/>' for p in mo.get('dolu', []))
    body += ''.join(f'<path d="{path(wob(p, .55))}"/>' for p in mo['cizim'])
    body += ''.join(f'<path d="{path(wob(p, .9))}" stroke-width="1.1" opacity=".55"/>' for p in mo['cizim'])
    if dosya:
        # Karanlık mod kuralı dosyadan çıkarıldı: <img>'e konan SVG, sayfanın temasını
        # değil işletim sisteminin ayarını dinliyor. Telefonu karanlık modda olup siteyi
        # aydınlıkta okuyanda çizimler krem rengine dönüp kayboluyordu. Dosya her zaman
        # koyu çizer; karanlık temada görüntüyü CSS çeviriyor (img.motif-svg filter).
        _st = f'path{{stroke:{MOTIF_INK}}}.f{{fill:{MOTIF_INK}}}'
        return ('<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 108 108" width="512" height="512" '
                f'fill="none" stroke="{MOTIF_INK}" stroke-width="3.3" stroke-linecap="round" stroke-linejoin="round" '
                f'role="img" aria-labelledby="mt md">'
                f'<title id="mt">{e(mo["ad"])} motifi</title>'
                f'<desc id="md">{e(mo["kisa"])} Çizim: Edanaz Tınmazlar, Bitki Tabanı (bitkitabani.com). CC BY-SA 4.0.</desc>'
                f'<style>{_st}</style>{body}</svg>\n')
    sz = f' width="{size}" height="{size}"' if size else ''
    return f'<svg class="{cls}" viewBox="-4 -4 108 108"{sz} fill="none" stroke="currentColor" stroke-width="3.3" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="{e(mo["ad"])} motifi çizimi">{body}</svg>'
import math

KAV_TODAY = KAV[-1] if KAV else None
GLINKS = {}
def _glinks():
    for k in KONULAR:
        if sum(1 for x, _ in k['bitkiler'] if x in byId) < 2: continue
        for pid, _ in k['bitkiler']:
            if pid in byId: GLINKS.setdefault(pid, []).append((f'/rehber/{k["slug"]}/', ('Yazı: ' if k.get('blog') else 'Rehber: ') + k['kisa']))
    for t in TARIFLER:
        if t['bitki'] in byId: GLINKS.setdefault(t['bitki'], []).append((f'/tarif/{t["slug"]}/', 'Tarif: ' + t['ad']))
    for mo in MOTIFLER:
        for x, _ in mo['bitkiler']:
            if x in byId and (mo['slug'], x) not in (('karanfil-motifi', 'karanfil'),):
                GLINKS.setdefault(x, []).append((f'/semboller/{mo["slug"]}/', 'Sembol: ' + mo['ad']))
    for c in KARS:
        if c['a'] in byId and c['b'] in byId:
            for x in (c['a'], c['b']): GLINKS.setdefault(x, []).append((f'/karsilastirma/{c["a"]}-ve-{c["b"]}/', c['baslik']))
_glinks()

def related(pid):
    s = list(EXTRA.get(pid, []))
    for b in BR:
        if b['a'] == pid and b.get('b'): s.append(b['b'])
        if b.get('b') == pid: s.append(b['a'])
    out = []
    for x in s:
        if x != pid and x in byId and x not in out: out.append(x)
    return out

acc = lambda n: f'BT-{n:03d}'
dot = lambda r: f'<span class="dot" style="background:var({REG[r]["c"]})" title="{e(REG[r]["ad"])}"></span>'
def pips(k):
    n = KANIT[k]['n']
    return '<span class="pips" aria-hidden="true">' + ''.join(f'<i class="{"on" if i <= n else ""}"></i>' for i in (1,2,3)) + '</span>'
short_la = lambda p: p['la'].split(',')[0].strip()
def sade_la(p):
    """Yazar atıfsız yalın ad: 'Cola nitida (Vent.) Schott et Endl. ve varyeteleri' -> 'Cola nitida'."""
    t = re.split(r'[;,]', p['la'])[0].strip()
    t = re.sub(r'\([^)]*\)', ' ', t)
    w = t.split()
    n = 3 if len(w) > 2 and w[1] in ('×', 'x', 'X') else 2
    return ' '.join(w[:n])

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,500;0,700;0,800;1,400&family=Alegreya+Sans:ital,wght@0,400;0,700;1,400&family=Courier+Prime&display=swap">'
FONTS = '<script>try{var t=localStorage.getItem("bt-theme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>' + FONTS
if os.path.exists(os.path.join(HERE, 'assets', 'fonts', 'alegreya.woff2')):   # yazı tipleri siteden: Google'a bağlantı yok, daha hızlı açılış
    _ff = [('Alegreya', 'alegreya', '400 900', 'normal'), ('Alegreya', 'alegreya-italic', '400 900', 'italic'), ('Alegreya Sans', 'alegreya-sans', '400', 'normal'),
           ('Alegreya Sans', 'alegreya-sans-bold', '700', 'normal'), ('Alegreya Sans', 'alegreya-sans-italic', '400', 'italic'), ('Courier Prime', 'courier-prime', '400', 'normal')]
    FONTS = ('<script>try{var t=localStorage.getItem("bt-theme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>'
             '<link rel="preload" href="/assets/fonts/alegreya-sans.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/alegreya.woff2" as="font" type="font/woff2" crossorigin>'
             '<style>' + ''.join(f'@font-face{{font-family:"{fam}";src:url(/assets/fonts/{f}.woff2) format("woff2");font-weight:{w};font-style:{st};font-display:swap}}' for fam, f, w, st in _ff
                                 if os.path.exists(os.path.join(HERE, 'assets', 'fonts', f + '.woff2'))) + '</style>')
FAV = '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">'

def head(title, desc, path, extra='', image=None):
    url = BASE + path
    image = image or BASE + '/assets/logo-512.png'
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<!-- Google tag (gtag.js) -->
<script>
  // Ölçümden çıkarılmış tarayıcıda Analytics HİÇ yüklenmez.
  // Hatların ve 4004 ekibinin kendi ziyaretleri altı haftadır "okur" diye
  // sayılıyordu: TR doğrudan trafikte sayfa/ziyaret 1,00, Apple payı %52,
  // tepeler bizim iş günlerimizde. İşaret /yontem/ sayfasındaki düğmeyle
  // konuyor. İşaret yoksa her şey bugünkü gibi.
  (function () {{
    try {{ if (localStorage.getItem('bt_ic') === '1') return; }} catch (e) {{}}
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () {{ dataLayer.push(arguments); }};
    gtag('js', new Date());
    gtag('config', 'G-BMP0ECQ163');
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=G-BMP0ECQ163';
    document.head.appendChild(s);
  }})();
</script>
<meta name="robots" content="max-image-preview:large, max-snippet:-1">
<meta name="p:domain_verify" content="e3e9bfbe0eae8412bc7dead5c2e3540e"/><meta name="yandex-verification" content="47d7313e57781f89"/>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/rss+xml" title="Bitki Tabanı: günün bitkisi" href="/gunun-bitkisi/rss.xml"><link rel="alternate" type="application/rss+xml" title="Bitki Tabanı: yeni eklenen bitkiler" href="/yeni/rss.xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bitki Tabanı">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="tr_TR">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{image}">
<meta name="theme-color" content="#A3271B">
{FAV}
{FONTS}
<link rel="stylesheet" href="/assets/style.css?v={CSSV}">
{extra}
</head>
<body>
<div class="wrap{{narrow}}">
'''

MENU = [('Bitkiler', [('/katalog/', 'Katalog', 'kat'), ('/familya/', 'Familyalar', 'kat'), ('/toplama-takvimi/', 'Doğada bu ay', 'toplama'), ('/yoreler/', 'Yöreler', 'yore'), ('/yeni/', 'Yeni eklenenler', 'yeni')]),
        ('Şifa', [('/rehber/', 'Derde göre bitkiler', 'rehber'), ('/tarif/', 'Çay tarifleri', 'tarif'), ('/karsilastirma/', 'Karşılaştırmalar', 'kars'), ('/rehber/ilac-etkilesimi/', 'İlaç etkileşimi', 'etk'), ('/rehber/zehirli-bitkiler/', 'Zehirli bitkiler', 'zehir')]),
        ('Kültür', [('/kavram/', 'Kavramlar', 'kavram'), ('/semboller/', 'Semboller', 'sembol'), ('/kopruler/', 'Kültür köprüleri', 'br'), ('/blog/', 'Blog', 'yazi'), ('/takvim/', 'Ritüel takvimi', 'takvim')]),
        ('Bitki Tabanı', [('/hakkinda/', 'Hakkında', 'about'), ('/yontem/', 'Yöntem, kaynaklar ve veri', 'yontem'), ('/bulten/', 'Bülten ve e-posta kursu', 'bulten'), ('/kartlar/', 'Yazdırılabilir kartlar', 'kartlar'), ('/hesap/', 'Hesabım', 'acct'), ('/iletisim/', 'İletişim', 'mail')])]
MENU_HUB = {'Bitkiler': '/katalog/', 'Şifa': '/rehber/', 'Kültür': '/kultur/', 'Bitki Tabanı': '/hakkinda/'}
_TABICO = {'ara': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>', 'kat': '<path d="M12 21V9"/><path d="M12 13c-4 0-6-3-6-7 4 0 6 3 6 7z"/><path d="M12 11c3 0 5-2 5-5-3 0-5 2-5 5z"/>',
           'rehber': '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>', 'kultur': '<path d="M12 3l2.5 5.5L20 9l-4 4 1 6-5-3-5 3 1-6-4-4 5.5-.5z"/>', 'gun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/>'}
def tabbar(cur):
    it = [('/#ara', 'Ara', 'ara'), ('/katalog/', 'Bitkiler', 'kat'), ('/rehber/', 'Şifa', 'rehber'), ('/kultur/', 'Kültür', 'kultur')]
    return '<nav class="tabbar" aria-label="Ana bölümler">' + ''.join(f'<a href="{h}"' + (' aria-current="page"' if cur == k else '') + f'><svg viewBox="0 0 24 24" aria-hidden="true">{_TABICO[k]}</svg><span>{l}</span></a>' for h, l, k in it) + '</nav>'
def nav(cur):
    a = lambda href, label, key: f'<a href="{href}"{" aria-current=\"page\"" if cur == key else ""}{" rel=\"noopener\"" if href.startswith("http") else ""}>{label}</a>'
    groups = ''.join(f'<div class="mgrp"><b>' + (f'<a href="{MENU_HUB[g]}">{g} →</a>' if g in MENU_HUB else g) + '</b>' + ''.join(a(h, l, k) for h, l, k in items) + '</div>' for g, items in MENU)
    return f'''<div class="motif" aria-hidden="true"></div><div class="site-nav"><a class="logo" href="/">Bitki <em>Tabanı</em></a><nav class="topnav" aria-label="Ana bölümler">{a("/katalog/", "Bitkiler", "kat")}{a("/rehber/", "Şifa", "rehber")}{a("/kultur/", "Kültür", "kultur")}<!--LANGNAV--></nav><div class="navr"><button type="button" class="themebtn" data-l="tr" aria-label="Açık ya da koyu tema">◐</button><details class="menu"><summary aria-label="Menü"><span class="burger" aria-hidden="true"></span><span class="mlab">Menü</span></summary><nav class="menu-panel" aria-label="Site menüsü">{groups}<div class="mgrp lang"><!--LANG--></div></nav></details></div></div>''' + tabbar(cur)

FOOT = '''<div class="motif indigo" aria-hidden="true"></div>
<footer class="site">
  <!--FOOTNAV-->
  <div>
    <h3>Bu site nedir</h3>
    <p>Bilgi ve merak için hazırlanmış bir derlemedir; tedavi önerisi değildir. Bir bitkiyi kullanmadan önce, özellikle ilaç kullanıyorsan, hamileysen ya da emziriyorsan bir hekime veya eczacıya danış.</p>
    <p>Fotoğraflar Wikimedia Commons’tan özgür lisanslarla alınmıştır; yazarı ve lisansı her bitkinin sayfasında yazılıdır.</p>
    <p>Sitedeki metinler, aksi belirtilmedikçe <a href="/yontem/#lisans">CC BY-SA 4.0</a> ile lisanslıdır: kaynak göstererek ve türev işi aynı lisansla paylaşarak serbestçe kullanabilirsin.</p>
  </div>
  <div class="legend">
    <h3>Kanıt düzeyi</h3>
    <div><span class="pips"><i class="on"></i><i class="on"></i><i class="on"></i></span> Klinik: kontrollü çalışmalar ya da onaylı ilaç</div>
    <div><span class="pips"><i class="on"></i><i class="on"></i><i></i></span> Sınırlı: küçük ya da az sayıda insan çalışması</div>
    <div><span class="pips"><i class="on"></i><i></i><i></i></span> Geleneksel: insan çalışması yok ya da çok az</div>
  </div>
  <div class="legend">
    <h3>Güvenlik</h3>
''' + ''.join(f'    <div><span class="sf {_k}">{GUV[_k]}</span> {GUV_KISA[_k]}</div>\n'
                for _k in ('dusuk', 'orta', 'yuksek')).rstrip('\n') + '''
    <div><span class="lg yasak">Türkiye’de yasak</span> ayrı bir etiketle gösterilir</div>
  </div>
</footer>
</div>
'''

FOOT_GIZLI = {'/kartlar/', '/hesap/'}   # menüde var, altbilgide yok
FOOTNAV = '<nav class="footnav" aria-label="Site haritası">' + ''.join(f'<div><h3>{g}</h3><ul>' + ''.join(f'<li><a href="{h}"' + (' rel="noopener"' if h.startswith('http') else '') + f'>{l}</a></li>' for h, l, k in items if h not in FOOT_GIZLI) + '</ul></div>' for g, items in sorted(MENU, key=lambda m: m[0] != 'Bitki Tabanı')) + '</nav>'   # footer'da Bitki Tabanı en başta
SOSYAL = [('instagram', 'Instagram', 'https://www.instagram.com/bitkitabani/'), ('threads', 'Threads', 'https://www.threads.net/@bitkitabani'),
          ('facebook', 'Facebook', 'https://www.facebook.com/profile.php?id=61595314033889'), ('pinterest', 'Pinterest', 'https://www.pinterest.com/bitkitabani/'), ('youtube', 'YouTube', 'https://www.youtube.com/@bitkitabani'), ('telegram', 'Telegram', 'https://t.me/bitkitabani')]
def _icon(n, label):
    f = os.path.join(HERE, 'assets', 'icons', n + '.svg')
    if os.path.exists(f):
        svg = re.sub(r'<title>.*?</title>', '', open(f, encoding='utf-8').read())
        return svg.replace('<svg ', '<svg aria-hidden="true" focusable="false" fill="currentColor" width="22" height="22" ', 1)
    return f'<span class="sicon-t">{label}</span>'
FOOTNAV += '<div class="sosyal" aria-label="Sosyal medya">' + ''.join(f'<a href="{u}" title="{l}" aria-label="Bitki Tabanı {l}"' + (' rel="noopener" target="_blank"' if u.startswith('http') else '') + f'>{_icon(n, l)}</a>' for n, l, u in SOSYAL) + '</div>'
FOOT = FOOT.replace('<!--FOOTNAV-->', FOOTNAV)
import hashlib as _hl
CSSV = _hl.md5(open(os.path.join(HERE, 'assets', 'style.css'), 'rb').read()).hexdigest()[:8]
def _de(ad):
    v = [c for c in ad.lower() if c in 'aıoueöüiâ']; son = v[-1] if v else 'e'
    return ('t' if ad[-1].lower() in 'fstkçşhp' else 'd') + ('a' if son in 'aıouâ' else 'e')
# Ücretsiz e-posta kursu her sayfanın sonunda, footer'ın hemen üstünde (Eda, 22 Kasım).
# Gövdenin ortasındaki kurs kutuları buraya taşınır; bir sayfada tek kutu olur.
_KURS_ICI = re.compile(r'<section class="abone"[^>]*>(?:(?!</section>).)*?data-kurs="1"(?:(?!</section>).)*?</section>', re.S)
_KURS_YOK = ('/bulten/', '/kurs/', '/katki-onay/', '/hesap/', '/404.html')


# ---------- Uzun sayfa düzeni (22 Kasım) ----------
# Masaüstünde metin 72 karakterde kesilip sağ yarı boş kalıyordu ("telefonda
# açılmış gibi"). Uzun sayfalar artık iki sütun: içerik solda, sağda kayarken
# yerinde duran "Bu sayfada" sütunu. Başlıklardan kendiliğinden kurulur.
_YAN_TIP = {'plant', 'br', 'kavram', 'yazi', 'hikaye', 'about', 'yontem', 'kars', 'sembol', 
            'rehber', 'gebe', 'zehir', 'etk', 'aile', 'fam'}
_YAN_YOL = ('/eczaci-cagrisi/', '/gizlilik/', '/iletisim/', '/hakkinda/', '/yontem/', '/lisans/')
_YAN_DIZIN = ('/rehber/', '/kavram/', '/semboller/', '/kopruler/', '/karsilastirma/', '/yoreler/', '/familya/',
              '/blog/', '/tarif/', '/katalog/', '/toplama-takvimi/', '/takvim/', '/gunun-bitkisi/', '/yeni/')
_H2 = re.compile(r'<h2(\s[^>]*)?>(.*?)</h2>', re.S)


def _yan_slug(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = t.translate(str.maketrans('çğıöşüâîûÇĞİÖŞÜ', 'cgiosuaiucgiosu')).lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:48] or 'bolum'


def uzun_duzen(body, path, cur):
    if path in _YAN_DIZIN or path == '/':
        return body
    if cur not in _YAN_TIP and path not in _YAN_YOL and not (cur == '' and path.startswith(('/hikaye/', '/yazilar/'))):
        return body
    basliklar, kullanilan = [], set()

    def _ekle(m):
        attr, metin = m.group(1) or '', m.group(2)
        if 'id="ab-' in attr:
            return m.group(0)
        duz = re.sub(r'<[^>]+>', '', metin).strip()
        if not duz:
            return m.group(0)
        mid = re.search(r'id="([^"]+)"', attr)
        if mid:
            hid = mid.group(1); yeni = m.group(0)
        else:
            hid = _yan_slug(duz); k = 2
            while hid in kullanilan:
                hid = f'{_yan_slug(duz)}-{k}'; k += 1
            yeni = f'<h2 id="{hid}"{attr}>{metin}</h2>'
        kullanilan.add(hid); basliklar.append((hid, duz))
        return yeni
    body2 = _H2.sub(_ekle, body)
    if len(basliklar) < 3:
        return body
    kirinti = ''
    if body2.lstrip().startswith('<nav class="crumbs"'):
        b = body2.lstrip(); j = b.find('</nav>') + 6
        kirinti, body2 = b[:j], b[j:]
    yan = ('<aside class="duzen-yan" aria-label="Bu sayfada"><nav class="yan-toc"><b>Bu sayfada</b><ol>'
           + ''.join(f'<li><a href="#{h}">{e(t)}</a></li>' for h, t in basliklar) + '</ol></nav></aside>')
    return f'{kirinti}<div class="duzen"><div class="duzen-ana">{body2}</div>{yan}</div>'


def kurs_alti(body, path):
    if path.startswith(_KURS_YOK) or path.startswith('/bulten/') or path.startswith('/kartlar/') or path.startswith('/indir/'):
        return body
    kaynak = 'alt-' + (re.sub(r'[^a-z0-9]+', '-', path.lower()).strip('-') or 'anasayfa')
    return _KURS_ICI.sub('', body) + abone(kaynak[:40])


def page(title, desc, path, body, cur, scripts='', narrow=False, extra='', image=None):
    body = kurs_alti(uzun_duzen(body, path, cur), path)
    h = head(title, desc, path, extra, image).replace('{narrow}', ' narrow' if narrow else '')
    return h + nav(cur) + body + FOOT + ('<script src="/assets/yan.js" defer></script>' if 'class="duzen-yan"' in body else '') + '<script src="/assets/theme.js" defer></script><script src="/assets/streak.js" defer></script><script src="/assets/sync.js" defer></script>' + ('<script src="/assets/bulten.js" defer></script>' if 'abone-form' in body and 'bulten.js' not in scripts else '') + scripts.replace('<script src="/assets/streak.js" defer></script>', '') + '\n</body>\n</html>\n'

_BIG = re.compile(re.escape(BASE) + r'/img/([a-z0-9]+)-960\.jpg')
def _big(m):   # paylaşım önizlemesi ve Google Discover için 1280 px görsel (varsa)
    return f'{BASE}/img/{m.group(1)}-1280.jpg' if os.path.exists(os.path.join(HERE, 'img', f'{m.group(1)}-1280.jpg')) else m.group(0)
def write(path, content):
    content = _BIG.sub(_big, content)
    if path.strip('/') in byId or (path.startswith('/yazilar/') and path.count('/') > 2) or path.startswith('/rehber/') and path != '/rehber/':   # tekil içerik sayfaları
        content = content.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">', 1)
    full = os.path.join(OUT, path.strip('/'), 'index.html') if not path.endswith('.html') and not '.' in path.split('/')[-1] else os.path.join(OUT, path.strip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(content)

_AVG_F = os.path.join(HERE, '.cache', 'avgcolor.json')
try: _AVGC = json.load(open(_AVG_F))
except Exception: _AVGC = {}
def _avg(pid):   # fotoğraf yüklenene kadar kutuda fotoğrafın ortalama rengi görünsün
    if pid not in _AVGC:
        try:
            from PIL import Image
            im = Image.open(os.path.join(HERE, 'img', f'{pid}-500.jpg')).convert('RGB').resize((1, 1), Image.LANCZOS)
            _AVGC[pid] = '#%02x%02x%02x' % im.getpixel((0, 0))
            os.makedirs(os.path.dirname(_AVG_F), exist_ok=True); json.dump(_AVGC, open(_AVG_F, 'w'))
        except Exception: return ''
    return f' style="background:{_AVGC[pid]}"'
def ph(p, size, eager=False):
    m = IMG.get(p['id'])
    if not m:
        # Fotoğrafı olmayan kayıt: 3:4'lük koca boş alan yerine ince bir şerit.
        return f'<div class="ph yok"><span class="ph-mark">{e(sade_la(p))}<small>fotoğraf aranıyor</small></span></div>'
    w, h = (m['w'], m['h']) if size == 960 else (m.get('w500', 500), m.get('h500', 667))
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    src = f'<source type="image/webp" srcset="/img/{p["id"]}-{size}.webp">' if os.path.exists(os.path.join(HERE, 'img', f'{p["id"]}-{size}.webp')) else ''
    return f'<div class="ph loaded"{_avg(p["id"])}><picture>{src}<img src="/img/{p["id"]}-{size}.jpg" width="{w}" height="{h}" alt="{e(p["tr"])} ({e(short_la(p))}): {e(ALT.get(p["id"], "bitki"))}" {load} decoding="async"></picture></div>'

def galeri(p):
    """Bitki sayfasının üst görseli: ana fotoğraf + tanıma görselleri (çizim, çiçekli, kurutulmuş).
    Telefonda yatay kaydırmalı, geniş ekranda büyük ana fotoğraf ve yanında küçük ızgara."""
    pid = p['id']; ek = []
    for t in ('cizim', 'kuru'):  # ana fotoğraf zaten çiçekli hâli
        x = TANIMA.get(f'{pid}:{t}')
        if isinstance(x, dict) and os.path.exists(os.path.join(HERE, 'img', 'tanima', f'{pid}-{t}.jpg')): ek.append((t, x))
    ana = f'<figure class="g-ana">{ph(p, 960, eager=True)}<figcaption>{credit(p)}</figcaption></figure>'
    if not ek: return f'<figure class="photo">{ph(p, 960, eager=True)}<figcaption>{credit(p)}</figcaption></figure>'
    sl = ''.join(f'<figure class="g-{t}"><div class="ph loaded"><img src="/img/tanima/{pid}-{t}.jpg" alt="{e(p["tr"])}: {TANIMA_AD[t].lower()}" loading="lazy" decoding="async"></div>'
                 f'<figcaption><b>{TANIMA_AD[t]}</b> · {e(x.get("artist", ""))} · {e(x.get("license", ""))} · <a href="{x["page"]}" target="_blank" rel="noopener">Commons</a></figcaption></figure>' for t, x in ek)
    dots = ''.join(f'<button type="button" aria-label="{l}"></button>' for l in ['Fotoğraf'] + [TANIMA_AD[t] for t, _ in ek])
    return f'<div class="photo galeri" data-n="{len(ek) + 1}"><div class="g-track">{ana}{sl}</div><div class="g-dots" aria-hidden="true">{dots}</div></div>'

def credit(p):
    m = IMG.get(p['id'])
    if not m: return ''
    lic = f'<a href="{e(m["licenseUrl"])}" target="_blank" rel="noopener">{e(m["license"])}</a>' if m.get('licenseUrl') else e(m.get('license', ''))
    parts = [x for x in [e(m.get('artist', '')), lic] if x]
    # Kaynak Commons olmayabilir (ör. iNaturalist); 'not' alanı türü yazar —
    # cins düzeyinde bir kayda tek bir türün fotoğrafı konduğunda gerekli.
    kaynak = m.get('kaynak') or 'Wikimedia Commons'
    satir = 'Fotoğraf: ' + ' · '.join(parts) + f' · <a href="{e(m["page"])}" target="_blank" rel="noopener">{e(kaynak)}</a>'
    return satir + (f' · {e(m["not"])}' if m.get('not') else '')

def tags(p, small=False):
    out = []
    y = YASAL.get(p['id'])
    if y: out.append(f'<span class="lg {y[0]}">{YASAL_AD[y[0]]}</span>')
    k = KORUMA.get(p['id'])
    if k and k.get('rozet'): out.append(f'<span class="lg koruma">{e(k["rozet"])}</span>')
    return f'<div class="tags">{"".join(out)}</div>' if out else ''

APA_ONBELLEK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kunye_apa.json'), encoding='utf-8'))


def _apa(url, yedek):
    """Künyeyi APA 7 biçiminde döndürür. Kaynak sırası: yayıncı üstverisinden
    üretilen önbellek, sonra elle yazılmış tablo, sonra eski serbest metin."""
    if url in APA_ELLE:
        return APA_ELLE[url]
    k = APA_ONBELLEK.get(url)
    if k and k.get('apa'):
        return k['apa']
    return APA_METIN.get(yedek, yedek)


def ref_items(p):
    pid = p['id']; items = []
    for label, url in EMA.get(pid, []):
        if 'ema.europa.eu' in url: items.append(('EMA monografisi', _apa(url, ema_apa(label, url)), url))
        elif 'titck.gov.tr' in url: items.append(('TİTCK monografı', _apa(url, label), url))
        else: items.append(('Araştırma', _apa(url, label), url))
    if pid in NCCIH:
        _u = f'https://www.nccih.nih.gov/health/{NCCIH[pid]}'
        items.append(('NCCIH', nccih_apa(NCCIH[pid]), _u))
    for label, url in OTHER.get(pid, []):
        if 'ema.europa.eu' in url: kind = 'EMA raporu'
        elif any(_d in url for _d in ('fda.gov', 'unodc.org', 'nobelprize.org', 'ecfr.gov',
                                       'legislation.gov.uk', 'gov.uk', 'inchem.org',
                                       'cancer.gov', 'titck.gov.tr', 'iarc.who.int', 'who.int',
                                       'resmigazete.gov.tr')): kind = 'Resmî kaynak'
        else: kind = 'Araştırma'
        items.append((kind, _apa(url, label), url))
    if pid in BKAR or ('anadolu' in p['bolge'] and any('Anadolu' in w for w, _ in p['kul'])):
        items.append(('Kitap', BAYTOP_APA, ''))
    # 14 Aralık 2026 — TİTCK monografı kaynakçaya da girsin. Sayfanın güvenlik
    # bölümünde zaten bağlantılıydı (class="titck"), ama kaynakçada ve dışa
    # aktarımda yoktu; makale hattı CSV'ye bakıp "maca'nın kontrendikasyonlarının
    # dayanağı kayıtta yok" sonucuna böyle vardı. Bağlantı sayfada vardı, veride
    # yoktu. 54 kayıt bu durumdaydı. Yeni iddia eklenmiyor — zaten gösterilen
    # kaynak, gösterildiği yerin yanında bir de kaynakçaya yazılıyor.
    if pid in TITCK and not any('titck.gov.tr' in (u or '') for _k, _t, u in items):
        _tu = TITCK_B + TITCK[pid][1]
        items.append(('TİTCK monografı',
                      _apa(_tu, 'TİTCK. %s.' % TITCK[pid][0].rstrip('.')), _tu))
    name = POWO.get(pid, short_la(p))
    if name and not name.startswith(MANTAR):
        k = POWO_KIMLIK.get(name) or {}
        if k.get('kimlik'):
            items.append(('Botanik kayıt', powo_apa(name, k.get('yazar')), powo_adres(k['kimlik'])))
        else:
            items.append(('Botanik kayıt', powo_apa(name),
                          'https://powo.science.kew.org/results?q=' + urllib.parse.quote(name)))
    return items

# 15 Aralık 2026 — iddia–kaynak bağı (iddia.py, veri/iddia.json). Kaydı olan
# sayfada kaynakça satırları numara çapası alır ve bağlı cümlenin ardına o
# numara (ve varsa iddia başına kanıt düzeyi) basılır. Bağı olmayan kayıtta
# sayfa bir bayt bile değişmez. Hangi cümlenin neye dayandığını kayıt hattı yazar.
from iddia import yukle as _iddia_yukle, kaynak_kimlikleri as _ik_kimlik, denetle as _ik_denetle
IDDIA = _iddia_yukle()

def refs(p):
    _cp = p['id'] in IDDIA
    return '<ol class="refs">' + ''.join(((f'<li id="kaynak-{n}">' if _cp else '<li>') + (f'<span class="kind">{e(k)}</span><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' if u else f'<span class="kind">{e(k)}</span><cite>{e(t)}</cite></li>')) for n, (k, t, u) in enumerate(ref_items(p), 1)) + '</ol>'

# 2 Ocak 2027 — taslaktaki cümleler ** işaretsiz tutuluyor (iddia.cumleler),
# sayfada ise o yıldızlar <strong> oluyor. Cümle kalın bir yerden geçiyorsa
# düz `in` araması onu bulamıyor ve işaret sessizce basılmıyordu (PR #134'ün
# 192 bağından 81'i). Burada <strong> etiketleri yok sayılarak aranıyor.
_IK_ETIKET = re.compile(r'</?strong>')
IK_YERLESEN = set()


def _ik_son(html_, hedef):
    """hedef'in html_ içinde bittiği konum; arada <strong> etiketi olsa da bulur.
    Cümle kalın bölümün sonunda bitiyorsa işaret kapanış etiketinden sonra gelir."""
    i = html_.find(hedef)
    if i >= 0:
        son = i + len(hedef)
    else:
        aranan = _IK_ETIKET.sub('', hedef)
        duz_, yer, j = [], [], 0
        for m in _IK_ETIKET.finditer(html_):
            duz_.append(html_[j:m.start()]); yer.extend(range(j, m.start())); j = m.end()
        duz_.append(html_[j:]); yer.extend(range(j, len(html_)))
        k = ''.join(duz_).find(aranan)
        if k < 0 or not aranan:
            return None
        son = yer[k + len(aranan) - 1] + 1
    while html_.startswith('</strong>', son):
        son += len('</strong>')
    return son


def ik(p, alan, html_):
    """Bağlı cümlenin ardına kaynak numarasını basar. Cümle metinde yoksa
    (bağ koptuysa) dokunmaz; tools/iddia_denetim.py onu listeler."""
    bag = [d for d in IDDIA.get(p['id'], ()) if d.get('alan') == alan and d.get('cumle')]
    if not bag:
        return html_
    no = {kid: n for kid, n, _k, _t in _ik_kimlik(ref_items(p))}
    for d in bag:
        hedef = ev(d['cumle'].strip())
        nlar = sorted({no[k] for k in d.get('kaynak', []) if k in no})
        son = _ik_son(html_, hedef) if nlar else None
        if son is None:
            continue
        IK_YERLESEN.add((p['id'], alan, d['cumle']))
        # Güvenlik notunda kaynak numarası basılır ama KANIT ROZETİ BASILMAZ.
        # Kontrendikasyonun kaynağını göstermek Köse'nin istediği şeydi; yanına
        # "Sınırlı kanıt" ya da "Kanıt yok" yazmak ise tersini yapar — okuyan
        # bunu "uyarıyı dikkate almaya gerek yok" diye okuyabilir. Güvenlik
        # uyarısı ihtiyat ilkesine dayanır, kanıt gücüne değil: zaten "yeterli
        # veri olmadığı için hamilelikte kullanılmamalı" diyen monograflarla
        # dolu. Kanıt düzeyi yarar iddiaları için var, risk uyarıları için değil.
        rozet = (f' <span class="kv {d["kanit"]}">{KAN_AD[d["kanit"]]}</span>'
                 if d.get('kanit') in KAN_AD and alan != 'guvNot' else '')
        isaret = ('<sup class="ik">' + ','.join(f'<a href="#kaynak-{n}" title="Kaynak {n}">{n}</a>' for n in nlar) + '</sup>'
                  + rozet)
        html_ = html_[:son] + isaret + html_[son:]
    return html_

# --- dış kimlikler: Taxon düğümünü Wikidata, POWO/IPNI ve GBIF'e bağlar ---
# Kaynak: dis_kimlik.csv (bilimsel ada göre eşleştirildi, Türkçe ada göre değil).
# Kayıt birden çok tür sayıyorsa (ıhlamur, ardıç, meşe…) tür yerine CİNS öğesine bağlanır
# ve rütbe de genus yazılır; ilk türe bağlamak sayfanın söylemediği bir şeyi söylemek olurdu.
import csv as _csv
DIS_KIMLIK = {}
try:
    with open(os.path.join(HERE, 'dis_kimlik.csv'), encoding='utf-8') as _f:
        for _r in _csv.DictReader(_f):
            if _r.get('id'): DIS_KIMLIK[_r['id'].strip()] = _r
except Exception as _ex:
    print('dis_kimlik.csv okunamadı:', _ex)

def _kimlik_uyar():
    """Kimliksiz kayıt uyarısı: sameAs bu dosyadan geliyor, kuyruktan gelen yeni
    bitki dosyaya eklenmezse kimliksiz yayımlanır. tools/dis_kimlik_ekle.py tamamlar."""
    yok = [p['id'] for p in P if p['id'] not in DIS_KIMLIK]
    eksik = [p['id'] for p in P if p['id'] in DIS_KIMLIK
             and not (DIS_KIMLIK[p['id']].get('wikidata_qid') or '').strip()]
    if yok: print(f'⚠ dis_kimlik.csv\'de yok ({len(yok)}): ' + ', '.join(yok) + ' — python3 tools/dis_kimlik_ekle.py')
    if eksik: print(f'  dış kimliği eksik ({len(eksik)}): ' + ', '.join(eksik))
def taxon_sameas(p):
    r = DIS_KIMLIK.get(p['id']) or {}
    out = []
    if r.get('wikidata_qid'): out.append('https://www.wikidata.org/wiki/' + r['wikidata_qid'].strip())
    if r.get('powo_id'): out.append('https://powo.science.kew.org/taxon/' + r['powo_id'].strip())
    elif (POWO_KIMLIK.get(POWO.get(p['id'], short_la(p))) or {}).get('kimlik'):
        out.append(powo_adres(POWO_KIMLIK[POWO.get(p['id'], short_la(p))]['kimlik']))
    if r.get('gbif_id'): out.append('https://www.gbif.org/species/' + r['gbif_id'].strip())
    return out
def taxon_rank(p):
    return 'genus' if (DIS_KIMLIK.get(p['id'], {}).get('not') or '').startswith('cins') else 'species'

KANIT_ICIN = {'kantaron': 'depresyonda', 'lavanta': 'kaygıda (kapsül)', 'hayit': 'adet öncesi sendromda', 'hashas': 'ağrıda (morfin)', 'kinin': 'sıtmada',
              'nane': 'huzursuz bağırsakta', 'sarimsak': 'tansiyon ve kolesterolde', 'keten': 'kabızlıkta', 'gucigdemi': 'gut ve FMF’de (kolşisin)', 'efedra': 'bronş açmada (efedrin)',
              'kenevir': 'kemoterapi bulantısı ve epilepside', 'sinameki': 'kısa süreli kabızlıkta', 'atkestanesi': 'toplardamar yetmezliğinde', 'ceviz': 'kolesterolde',
              'turnayemisi': 'idrar yolu enfeksiyonunu önlemede', 'mayiselmasi': 'kemoterapide (etoposid)'}
def kan_txt(p): return KANIT[p["kanit"]]["ad"] + (' · ' + KANIT_ICIN[p['id']] if p['kanit'] == 'klinik' and p['id'] in KANIT_ICIN else '')
def desc_for(p):
    """Arama sonucu açıklaması: doğal cümle; önce kanıt, sonra güvenlik. Kesme işareti (…) olmadan ≤160 karakter."""
    if p['id'] in SEO: return SEO[p['id']][1][:160]
    k = p['kanit']
    if k == 'klinik': kc = (KANIT_ICIN[p['id']][0].upper() + KANIT_ICIN[p['id']][1:] + ' klinik kanıtı var') if p['id'] in KANIT_ICIN else 'Kontrollü insan çalışmalarıyla desteklenen bir kullanımı var'
    elif k == 'sinirli': kc = 'Umut verici ama sınırlı insan çalışmaları var'
    else: kc = 'Kullanımı daha çok geleneğe dayanıyor'
    g = p['guv']
    gc = ('zehirli ya da yüksek riskli, kullanım önerisi değildir' if g == 'yuksek' else
          ('ilaç etkileşimleri nedeniyle dikkat ister' if p['id'] in ETK else 'bazı gruplar için dikkat ister') if g == 'orta' else 'ölçülü kullanımda genelde güvenli')
    # 23 Kasım: aramalar "X zararları" diye geliyor; zarar cümlesi açıklamanın başında olsun
    if g != 'yuksek':
        ilk = re.sub(r'\*\*|—', '', str(p.get('guvNot') or '')).strip()
        cs = [c.rstrip('.').strip() for c in re.split(r'(?<=[a-zçğıöşü\)])\.\s', ilk) if c.strip()]
        risk = [c for c in cs if re.search(r'kullanılmamal|kullanmamal|yapabilir|zehirli|etkileş|zarar|vaka|tahriş|alerji|yükselt|düşür|kaçınmal|dikkat|önerilmez|yol açabilir', c, re.I)]
        ilk = risk[0] if risk else (cs[0] if cs else '')
        if 15 < len(ilk) <= 125:
            d = f'{p["tr"]} zararları ve faydaları: {ilk}.'
            for son in (f' {kc}; kaynaklarıyla.', f' {kc}.', ' Kanıtı ve kaynakları.', ''):
                if len(d + son) <= 160: return d + son
    bas = f'{p["tr"]} ({short_la(p)}) ne işe yarar? {kc}; {gc}.'
    for son in (' Geleneksel kullanımı, kanıtı ve kaynakları.', ' Kanıtı ve kaynakları.', ''):
        if len(bas + son) <= 160: return bas + son
    return f'{p["tr"]} ne işe yarar? {kc}; {gc}.'[:160]

KISIM = [('yaprak', 'Yaprak', r'yaprak'), ('cicek', 'Çiçek', r'çiçek'), ('kok', 'Kök ve yumru', r'kök|rizom|yumru|soğan'), ('tohum', 'Tohum ve meyve', r'tohum|meyve|bakla|kozalak|tane'),
         ('kabuk', 'Kabuk ve odun', r'kabuk|odun|gövde'), ('herba', 'Toprak üstü kısımlar', r'toprak üstü|dal|herba|bütün bitki'), ('recine', 'Reçine, yağ ve özsu', r'reçine|yağ|sakız|özsu|lateks|jel|süt'), ('mantar', 'Mantar', r'mantar|şapka|miselyum')]
def kisim_of(p): return ' '.join(k for k, _, rx in KISIM if re.search(rx, p['kisim'].lower()))
def adlar_of(p):
    """`diger` alanından JSON-LD'ye konacak ad adaylarını ayıklar.

    Alan ilk kayıtlarda virgülle ayrılmış bir ad listesiydi ("Cranberry,
    Amerikan turna yemişi"). Sonraki kayıtlarda düzyazı yazılmaya başlandı
    ve virgülle bölmek cümle parçalarını ad diye JSON-LD'ye taşıyor. Bu
    yüzden yalnızca ada benzeyen parçalar alınır: kısa, cümle noktalaması
    taşımayan, fiil gibi bir sözcükle bitmeyen parçalar. Hiçbiri uymazsa
    liste boş döner ve sayfada yalnızca Türkçe ad kalır.
    """
    out = []
    for x in re.split(r'[,;]', duz(p.get('diger') or '')):
        x = x.strip(' "“”\'()⚠️.')
        if not x or len(x) > 34 or len(x.split()) > 4:
            continue
        if re.search(r'[.:!?]|\bve\b|\bdiye\b|\bdeğil\b', x):
            continue
        if x.lower().startswith(('tİtck', 'titck', 'ingilizce', 'i̇ngilizce',
                                 'sinonim', 'monograf', 'eski', 'adı', 'hem')):
            continue
        out.append(x)
    return out[:4]


def ay_of(p): return ' '.join(f'a{m}' for m in sorted(months_of(EK.get(p['id'], {}).get('mevsim', '')))) if 'months_of' in globals() else ''
def pmini(p):      # küçük fotoğraflı bitki kartı: salt bağlantı listelerinin yerine
    return f'<a class="pmini" href="/{p["id"]}/">{ph(p, 500)}<b>{e(p["tr"])}</b></a>'
def pminis(ps, son=''):
    return f'<div class="pminis">' + ''.join(pmini(p) for p in ps) + son + '</div>'
def card(p):
    s = ' '.join([p['tr'], p['la'], p['diger'], p['fam'], p['kisim'], p['haz'], p['bilim'], p['ilginc']] + [x for u in p['kul'] for x in u] + [KAT[k] for k in p['kat']])
    return f'''<a class="card" href="/{p["id"]}/" data-id="{p["id"]}" data-bolge="{" ".join(p["bolge"])}" data-kat="{" ".join(p["kat"])}" data-kanit="{p["kanit"]}" data-no="{p["no"]}" data-ad="{e(p["tr"])}" data-guv="{p["guv"]}" data-kisim="{kisim_of(p)}" data-ay="{ay_of(p)}" data-durum="{" ".join(([YASAL[p["id"]][0] if YASAL[p["id"]][0]=="yasak" else "kisitli"] if p["id"] in YASAL else []) + (["zehir"] if "zehir" in p["kat"] else []) + (["koruma"] if KORUMA.get(p["id"], {}).get("rozet") else []))}" data-s="{e(s)}">
  {ph(p, 500)}
  <div class="body">
    <div class="row"><span class="acc">{'<span class="newb">Yeni</span>' if is_new(p["id"]) else ''}</span><span class="regs">{"".join(dot(r) for r in p["bolge"])}</span></div>
    <h2>{e(p["tr"])}</h2>
    <div class="latin">{e(p["la"])}</div>
    <div class="fam" lang="la">{e(p["fam"])}</div>
    {tags(p)}
    <div class="foot"><span class="ev" aria-label="Kanıt düzeyi: {kan_txt(p)}">{pips(p["kanit"])} Kanıt: {kan_txt(p)}</span> <span class="sf {p["guv"]}">{GUV[p["guv"]]}</span></div>
  </div>
</a>'''

import collections, re as _re
FAMC = collections.Counter(p['fam'] for p in P)
from familya import FAM_TR, FAM_BILGI, fam_kaynak
# familya.py elle tutulan 20 adı veriyor; kalanlar veriden gelen parantez içi adlar.
# Çakışmada familya.py kazanır (ör. Anacardiaceae: "sakızağacıgiller", veride "sumakgiller").
for _k, _v in FAM_TR_VERI.items(): FAM_TR.setdefault(_k, _v)
FAM_MIN = 3   # kendi sayfası olan familya için en az bitki sayısı; altındakiler /familya/ sayfasında toplanır
def fam_slug(f):
    """Familya adresi yalnız Latince addan üretilir (boşluk ve parantez adrese girmez)."""
    return re.sub(r'[^a-z0-9-]+', '-', _fam_ayir(f)[0].lower()).strip('-')
def fam_link(p):
    f = p['fam']
    # Türkçe karşılık FAM_TR'den; eskiden `fam` alanının içinde parantezle duruyordu
    tr = FAM_TR.get(f)
    ad = f'<span lang="la">{e(f)}</span>' + (f' <span class="fam-tr">({e(tr)})</span>' if tr else '')
    _not = f' <span class="fam-tr">· {e(p["fam_not"])}</span>' if p.get('fam_not') else ''
    if FAMC[f] >= FAM_MIN: return f'<a href="/familya/{fam_slug(f)}/">{ad}</a>' + _not
    if f in FAM_BILGI: return f'<a href="/familya/#{fam_slug(f)}">{ad}</a>' + _not
    return ad + _not
DATE_TXT = tr_date(datetime.date.fromisoformat(CONTENT_DATE)).rsplit(',', 1)[0]
CONTACT = 'iletisim@bitkitabani.com'
def contrib(p):
    return (f'<p class="katki-link muted-s">{e(p["tr"])} için yöresel bir ad, kullanım ya da bir hata mı biliyorsun? '
            f'<a href="/iletisim/?konu=kullanim&amp;bitki={p["id"]}&amp;ad={urllib.parse.quote(p["tr"])}">Bize yaz →</a></p>')
def contrib_eski(p):
    subj = urllib.parse.quote(f'Bitki Tabanı: {p["tr"]} için yöresel kullanım')
    body = urllib.parse.quote(f'Bitki: {p["tr"]} ({short_la(p)})\nYöre (il, ilçe, köy ya da topluluk): \nBitkinin oradaki adı: \nNasıl ve ne için kullanılır: \nBunu kimden ya da nereden öğrendin: \nAdının sitede yazılmasını ister misin (evet/hayır): \n')
    return (f'<aside class="contrib" id="katki"><h2>Yöresel bir ad ya da kullanım biliyor musun?</h2><p>Annenden, köyünden ya da bir ustadan duyduğun bir adı ya da kullanımı yaz. Her not okunur; uygun bulunanlar “Okurlardan” başlığıyla, yöresiyle birlikte bu sayfaya eklenir.</p><details class="katki-ac"><summary class="cta">Not bırak</summary>'
            f'<form class="katki-form" data-bitki="{p["id"]}"><label>Ne paylaşıyorsun? <select name="tur"><option value="ad">Yöresel ad</option><option value="kullanim" selected>Yöresel kullanım</option><option value="duzeltme">Düzeltme</option></select></label>'
            f'<label>Notun <textarea name="metin" rows="3" maxlength="600" required placeholder="Örn. Bizim köyde kurutulup kışın çay olarak içilir."></textarea></label>'
            f'<label>Yöre (il, ilçe, köy ya da topluluk) <input name="yore" maxlength="80"></label>'
            f'<label>Bunu kimden ya da nereden öğrendin? <input name="kaynak" maxlength="200"></label>'
            f'<label>Adın (sitede yazılsın istersen) <input name="ad" maxlength="60"></label><input name="hp" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">'
            f'<button type="submit" class="cta">Gönder</button> <span class="katki-durum muted-s" role="status"></span></form></details>'
            f'<p class="muted-s">E-postayla da yazabilirsin: <a href="mailto:{CONTACT}?subject={subj}&amp;body={body}">{CONTACT}</a></p></aside>')
def toc_and_ids(html):
    items = []
    def sub(m):
        t = m.group(2); sid = m.group(1) or _re.sub(r'[^a-z0-9]+', '-', t.lower().translate(str.maketrans('çğıöşüâî', 'cgiosuai'))).strip('-')
        items.append((sid, t)); return f'<section class="sec" id="{sid}"><h2>{t}</h2>'
    html = _re.sub(r'<section class="sec"(?: id="([^"]+)")?><h2>([^<]+)</h2>', sub, html)
    nav_ = '<div class="toc"><p class="toc-h"><span class="eyebrow">Bu sayfada</span></p><nav aria-label="Bu sayfada"><ol>' + ''.join(f'<li><a href="#{s}">{t}</a></li>' for s, t in items) + '</ol></nav></div>'
    return html.replace('<!--TOC-->', nav_)

ILAC = [('kan', 'Kan sulandırıcılar (varfarin, aspirin vb.)', ['kan sulandırıcı', 'varfarin', 'kan pulcuğu']),
        ('seker', 'Şeker ilaçları ve insülin', ['şeker']),
        ('tansiyon', 'Tansiyon ilaçları', ['tansiyon', 'beta bloker', 'kalsiyum kanal', 'nitrat']),
        ('kalp', 'Kalp ilaçları (digoksin, kalp ritmi ilaçları)', ['digoksin', 'kalp ritmi', 'kalp glikozit', 'qt süresini', 'kalp ilaç']),
        ('antidep', 'Antidepresanlar ve migren ilaçları (triptanlar)', ['antidepresan', 'mao', 'ssri', 'triptan', 'serotonin']),
        ('uyku', 'Uyku ilaçları, yatıştırıcılar ve alkol', ['yatıştırıcı', 'uyku ilaç', 'sakinleştirici', 'opioid', 'alkol']),
        ('hormon', 'Doğum kontrol hapı ve hormon tedavisi', ['doğum kontrol', 'hormon']),
        ('bagisiklik', 'Bağışıklığı baskılayan ve organ nakli ilaçları', ['bağışıklı', 'organ nakli', 'siklosporin']),
        ('diuretik', 'İdrar söktürücüler (diüretikler)', ['idrar söktürücü', 'diüretik']),
        ('lityum', 'Lityum', ['lityum']),
        ('nobet', 'Nöbet (epilepsi) ilaçları', ['nöbet']),
        ('karaciger', 'Karaciğerde yıkılan ya da karaciğere yük getiren ilaçlar', ['karaciğer', 'cyp3a4', 'p-glikoprotein', 'parasetamol']),
        ('kortizon', 'Kortizon ilaçları', ['kortizon', 'kortikosteroid']),
        ('uyarici', 'Uyarıcılar ve kafein', ['uyarıcı', 'kafein']),
        ('antibiyotik', 'Antibiyotikler', ['antibiyotik', 'siprofloksasin']),
        ('kanser', 'Kanser ve HIV ilaçları', ['kanser', 'hiv']),
        ('demir', 'Demir takviyeleri', ['demir takviye']),
        ('mide', 'Mide asidi düşürücüler', ['mide asidi']),
        ('tum', 'Ağızdan alınan bütün ilaçlar (emilimi etkileyenler)', ['ağızdan alınan'])]
from ilac_ticari import TICARI as ILAC_TICARI, ETKEN as ILAC_ETKEN
def _low(s): return s.replace('I', 'ı').replace('İ', 'i').lower()

# Etkileşim satırının kanıt düzeyi, kaydın KENDİ cümlesinden okunur — uydurulmaz.
# Yalnız açık ifadeler sayılır; şüpheli satıra rozet konmaz, metin olduğu gibi durur.
ETK_KANIT = [
    ('yok',    'Çalışılmamış',  ('çalışılmış bir etkileşim yoktur', 'doğrulanmış bir etkileşim çalışması olmasa')),
    ('teorik', 'Teorik',        ('teorik olarak', 'teorik bir kaygı', 'düşünülür', 'olabileceği düşünül')),
    ('vaka',   'Vaka bildirimi',('vakaları bildirilmiş', 'vaka bildiril', 'bildirilmiştir')),
    ('belge',  'Belgelenmiş',   ('titck monograf', 'ema monograf', 'monografı', 'klinik çalışma', 'çalışmalarda gösteril')),
]
def etk_kanit(w):
    t = _low(w)
    for kod, ad, anahtarlar in ETK_KANIT:
        if any(k in t for k in anahtarlar): return kod, ad
    return None, None

def etk_grup(g):
    """Bir etkileşim satırındaki ilaç tanımını ilaç grubuna bağlar (çift yönlü bağ)."""
    t = _low(g).replace('göz tansiyonu', 'glokom')
    for c, _, keys in ILAC:
        if any(k in t for k in keys): return c
    return None

# ---------- komşu kayıtlar (B4: iç bağlantı dağılımı) ----------
# Bağlar hub'larda toplanmıştı: katalogdan gelen bağ her kayda eşit düşüyor ama kayıtlar
# arasında bağ yok denecek kadar azdı. En az bağ alan kayıtlar Amazon ve And bitkileri:
# saha çalışması kaydı yok, karşılaştırması yok, motifi yok. Burada her kayda aynı bölgeyi
# ve aynı kullanımı paylaşan altı komşu veriliyor; sıralama "bağı en az olan önce" diye
# yapıldığı için yeni bağlar ucu kalın değil, ince olan tarafa düşüyor.
def _bag_puani(q):
    """Kaydın hâlihazırda kaç yerden bağ aldığı (yaklaşık)."""
    n = len(EXTRA.get(q, []))
    n += sum(1 for b in BR if b['a'] == q or b.get('b') == q)
    n += sum(1 for c in KARS if c['a'] == q or c['b'] == q)
    n += len(MOTIF_BITKI.get(q, []))
    n += len(YORE_BITKI.get(q, []))
    n += sum(1 for t in TARIFLER if t['bitki'] == q)
    return n

def _komsu_hesapla(n=6):
    """Bütün katalog için bir kerede hesaplanır. İki ölçüt: kaydın hâlihazırda aldığı bağ
    (az olan önce) ve bu turda kaç kez komşu gösterildiği (az olan önce). İkincisi olmadan
    bağlar birkaç ince kaydın üstünde yığılıyordu — 178 bağ alan tek bir kayıt çıkmıştı."""
    puan = {q: _bag_puani(q) for q in byId}
    kullanim = {q: 0 for q in byId}
    sira = sorted(byId, key=lambda q: (puan[q], _trkey0(byId[q]['tr'])))
    out = {}
    for pid in sira:
        p = byId[pid]
        bol, kat = set(p['bolge']), set(p['kat'])
        aday = [q for q in byId if q != pid and (set(byId[q]['bolge']) & bol) and (set(byId[q]['kat']) & kat)]
        if len(aday) < 3:   # kullanım eşleşmesi tutmazsa yalnız bölge
            aday = [q for q in byId if q != pid and (set(byId[q]['bolge']) & bol)]
        zaten = set(related(pid))
        aday = [q for q in aday if q not in zaten]
        # 14 Aralık 2026 (Köse): maca'nın "Aynı bölgeden" bölümü papatya, sarımsak,
        # keten tohumu ve ebegümeci listeliyordu. Sebep algoritma değil veri:
        # bu dördü `bolge: ['anadolu','and']` etiketli, maca ise ['and'].
        # Alan iki anlamda birden kullanılmış — zencefil için köken bölgesi
        # ('asya'), papatya için kullanım bölgesi. Etiketleri düzeltmek kayıt
        # hattının işi; burada yapılan, zayıf eşleşmeyle listeyi DOLDURMAYI
        # bırakmak. Altıya tamamlamak için uzak kayıt eklemek, bölümün
        # başlığında verilen sözü ("aynı kültür bölgesinden") bozuyordu.
        def _benzerlik(q):
            a, b2 = set(byId[q]['bolge']), bol
            return len(a & b2) / len(a | b2) if (a | b2) else 0
        aday.sort(key=lambda q: (-_benzerlik(q), kullanim[q], puan[q],
                                 _trkey0(byId[q]['tr'])))
        sec = [q for q in aday if _benzerlik(q) >= 0.5][:n]
        if len(sec) < 2:
            sec = []   # iki yakın komşu yoksa bölüm hiç çıkmasın
        for q in sec: kullanim[q] += 1
        out[pid] = sec
    return out

KOMSU = None
def komsular(pid, n=6):
    global KOMSU
    if KOMSU is None: KOMSU = _komsu_hesapla(n)
    return KOMSU.get(pid, [])

def komsu_html(pid):
    ks = komsular(pid)
    if not ks: return ''
    chips = ''.join(f'<a class="chip" href="/{q}/">{e(byId[q]["tr"])}</a>' for q in ks)
    return (f'<section class="sec"><h2>{UI.KOMSULAR}</h2>'
            '<p class="muted-s">Aynı kültür bölgesinden ve aynı kullanım başlığından başka kayıtlar.</p>'
            f'<nav class="chips">{chips}</nav></section>')

# ---------- motif ↔ bitki bağı (B4: iç bağlantı) ----------
# Bağ motifler.py'de motiften bitkiye yazılı; bitki sayfasında karşılığı yoktu.
# Dışarıda bırakılan çift: /semboller/karanfil-motifi/ ile /karanfil/ — motifteki karanfil
# Dianthus (çiçek), katalogdaki Syzygium aromaticum (baharat); aynı ad, akraba olmayan iki bitki.
MOTIF_BAG_DISI = {('karanfil-motifi', 'karanfil')}
MOTIF_BITKI = {}
for _mo in MOTIFLER:
    for _x, _n in (_mo.get('bitkiler') or []):
        if (_mo['slug'], _x) in MOTIF_BAG_DISI: continue
        MOTIF_BITKI.setdefault(_x, []).append((_mo, _n))

def motif_bag(pid):
    """Bitki sayfasındaki 'Kültürdeki simgesi' bölümü: çizim, motif adı ve bağın ne olduğu."""
    ms = MOTIF_BITKI.get(pid) or []
    if not ms: return ''
    li = ''.join(f'<li><a class="mb-a" href="/semboller/{m["slug"]}/">{motif_svg(m)}'
                 f'<b>{e(m["ad"])}</b></a><span>{e(n)}</span></li>' for m, n in ms)
    return (f'<section class="sec"><h2>{UI.SIMGE}</h2><p class="muted-s">Motifin bu bitkiyi gösterdiği ileri sürülmez; '
            'bağın ne olduğu her satırda yazılıdır.</p><ul class="motif-bag">' + li + '</ul></section>')

# ---------- bitki sayfaları ----------
for i, p in enumerate(P):
    pid = p['id']; rel = related(pid)
    prev, nxt = P[i-1], P[(i+1) % len(P)]
    title = (f'{p["tr"]} zehirli mi? Etkileri, belirtileri ve tarihi' if p['guv'] == 'yuksek' else f'{p["tr"]} nedir, ne işe yarar? Faydaları ve zararları')
    if pid in SEO: title = SEO[pid][0]
    if len(title) < 44: title += ' | Bitki Tabanı'
    ld = {"@context":"https://schema.org","@type":"Article","headline":f'{p["tr"]} ({short_la(p)})',"inLanguage":"tr","about":{"@type":"Taxon","name":short_la(p),"alternateName":[p['tr']] + adlar_of(p),"taxonRank":taxon_rank(p),**({"sameAs":_tsa} if (_tsa := taxon_sameas(p)) else {}),"parentTaxon":{"@type":"Taxon","name":p['fam'].split(' ')[0],"taxonRank":"family"}},"citation":cite_ld(ref_items(p)),"description":desc_for(p),"author":AUTHOR,"isPartOf":{"@type":"WebSite","name":"Bitki Tabanı","url":BASE+"/"},"dateModified":(max(CONTENT_DATE, YENI[pid].isoformat()) if pid in YENI else CONTENT_DATE),**({"datePublished":YENI[pid].isoformat()} if pid in YENI else {}),**({"reviewedBy":{"@type":"Person","name":GZ_KISI['ad'],"jobTitle":GZ_KISI.get('unvan','Eczacı')},"lastReviewed":GZ[pid]} if GZ_KISI and pid in GZ else {}),"url":f'{BASE}/{pid}/',"image":(f'{BASE}/img/{pid}-960.jpg' if pid in IMG else None),"publisher":{"@type":"Organization","name":"Bitki Tabanı","url":BASE+"/","logo":BASE+"/assets/logo-512.png","sameAs":["https://www.instagram.com/bitkitabani/","https://www.threads.net/@bitkitabani","https://www.facebook.com/profile.php?id=61595314033889","https://www.pinterest.com/bitkitabani/","https://www.youtube.com/@bitkitabani","https://t.me/bitkitabani"]}}
    crumbs = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Katalog","item":BASE+"/katalog/"},{"@type":"ListItem","position":3,"name":p['tr'],"item":f'{BASE}/{pid}/'}]}
    uses = ''.join(f'<div class="use"><div class="who">{e(w)}</div><p>{ik(p, "kul", ev(t))}</p></div>' for w, t in p['kul'])
    # Veri makalesi için açılan alanlar (Faz 0). Hepsi isteğe bağlı: boşken
    # sayfada hiçbir şey değişmiyor. `la` alanına DOKUNULMADI — taşımaya
    # Eda karar verecek. `otorite` ve `otorite_tarih` kendiliğinden
    # doldurulmuyor; her adın POWO'da tek tek doğrulanması gerekiyor ve
    # yapılmamış bir kontrolü yapılmış göstermek makalede savunulamaz.
    _neden = (p.get('neden') or '').strip()
    nedenhtml = (f'<section class="sec" id="neden"><h2>{UI.NEDEN_BURADA}</h2>'
                 f'<p>{ev(_neden)}</p></section>') if _neden else ''
    _adsat = []
    if p.get('kabul_ad'):
        _adsat.append(('Kabul edilen ad', f'<i lang="la">{e(p["kabul_ad"])}</i>'
                       + (f' {e(p["yazar"])}' if p.get('yazar') else '')))
    if p.get('sinonim'):
        _adsat.append(('Kaynakta geçen ad', f'<i lang="la">{e(p["sinonim"])}</i>'))
    if p.get('otorite'):
        _adsat.append(('Otorite', e(p['otorite']) + (f' · kontrol {e(p["otorite_tarih"])}'
                                                     if p.get('otorite_tarih') else '')))
    adhtml = ('<section class="sec" id="adlandirma"><h2>Adlandırma</h2><dl class="kv">'
              + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in _adsat)
              + '</dl></section>') if _adsat else ''
    relhtml = ''
    etkhtml = ''
    derhtml = ''; faqld = None; der_fayda = der_hata = der_sss = ''
    trl = p['tr'].replace('I', 'ı').replace('İ', 'i')
    def _first(t): 
        s = duz(t).split('. ')[0].rstrip('.'); return s + '.'
    regs_txt = ', '.join(REG[r]['ad'] for r in p['bolge'])
    _kis = p["kisim"].lower(); _fam = p["fam"].split(" ")[0]
    q_nedir = (f'{p["tr"]} nedir?', f'{p["tr"]} ({short_la(p)}), {_fam} familyasından bir bitkidir. {regs_txt} geleneklerinde en çok {_kis} kullanılır.')
    q_ne = (f'{p["tr"]} ne işe yarar?', f'Bilimsel kanıt düzeyi {KANIT[p["kanit"]]["ad"].lower()}. {_first(p["bilim"])} Geleneksel kullanımları aşağıda, yöresiyle birlikte anlatılıyor.')
    q_guv = (f'{p["tr"]} zararlı mı, kimler kullanmamalı?' if p['guv'] != 'yuksek' else f'{p["tr"]} güvenli mi?', f'Güvenlik düzeyi: {GUV[p["guv"]].lower()}. {_first(p["guvNot"])}' + (' Yasal durum: ' + YASAL_AD[YASAL[pid][0]] + '.' if pid in YASAL else '') + ' Ayrıntılar “Güvenlik” bölümünde.')
    q_guv = (q_guv[0], q_guv[1].replace(' Ayrıntılar “Güvenlik” bölümünde.', ''))
    kisaca = [q_nedir, q_ne, q_guv]
    _kl = ['<a href="#geleneksel-kullanim">Gelenekte nasıl kullanılıyor →</a>', f'<a href="#{"faydalari-ne-kadar-kanitli" if pid in DERIN else "bilim-ne-diyor"}">Kanıtın ayrıntısı →</a>', '<a href="#guvenlik">Güvenlik ayrıntısı →</a>']
    kisahtml = '<div class="kisaca"><p class="toc-h"><span class="eyebrow">30 saniyede</span></p>' + ''.join(f'<div class="qa"><h2 class="q">{e(q)}</h2><p>{e(a)} {_kl[i]}</p></div>' for i, (q, a) in enumerate(kisaca)) + '</div>'
    if pid in DERIN:
        dd = DERIN[pid]
        rows_ = ''.join(f'<tr><th scope="row">{e(i)}</th><td><span class="kv {k}">{KAN_AD[k]}</span></td><td>{e(n)}</td></tr>' for i, k, n in dd['iddia'])
        der_fayda = f'<section class="sec"><h2>{UI.KANIT}</h2><p>{ik(p, "bilim", ev(p["bilim"]))}</p><p class="muted-s">İnternette {e(p["tr"].replace("I","ı").replace("İ","i").lower())} için sık tekrarlanan iddialar ve bilimin bugün söyledikleri.</p><div class="tablewrap"><table class="cmp etk kanit"><thead><tr><th scope="col">İddia</th><th scope="col">Kanıt</th><th scope="col">Açıklama</th></tr></thead><tbody>{rows_}</tbody></table></div></section>'
        der_hata = f'<section class="sec"><h2>{UI.HATALAR}</h2><ul class="hatalar">' + ''.join(f'<li>{e(h)}</li>' for h in dd['hata']) + '</ul></section>'
        der_sss = f'<section class="sec"><h2>{UI.SSS}</h2><div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in dd['sss']) + '</div></section>'
        faqld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in dd['sss']]}
    if pid in ETK:
        def _etk_sat(g, w):
            c = etk_grup(g)
            bag = (f' <a class="grupbag" href="/rehber/ilac-etkilesimi/#{c}" title="Bu ilaç grubuyla etkileşimi bildirilen bütün bitkiler">bu grupla etkileşenler →</a>') if c else ''
            kk, ka = etk_kanit(w)
            roz = f'<span class="kanitr" data-k="{kk}">{ka}</span> ' if kk else ''
            return f'<tr><th scope="row">{e(g)}{bag}</th><td>{roz}{ev(w)}</td></tr>'
        rows_ = ''.join(_etk_sat(g, w) for g, w in ETK[pid])
        etkhtml = f'<section class="sec" id="etk"><h2>{UI.ETKILESIM}</h2><div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">İlaç ya da madde</th><th scope="col">Neden önemli</th></tr></thead><tbody>{rows_}</tbody></table></div><p class="muted-s">Bu liste eksiksiz değildir. Düzenli ilaç kullanıyorsan {e(p["tr"])} denemeden önce eczacına ya da hekimine sor.</p></section>'
    _gp = {k['slug'] for k in KONULAR if any(x == pid for x, _ in k['bitkiler'])}
    def _sim(q):
        _gq = {k['slug'] for k in KONULAR if any(x == q['id'] for x, _ in k['bitkiler'])}
        return 4 * len(_gp & _gq) + 2 * len(set(q['kat']) & set(p['kat'])) + (2 if q['fam'] == p['fam'] else 0) + len(set(q['bolge']) & set(p['bolge']))
    similar = sorted((q for q in P if q['id'] != pid and q['id'] not in rel), key=lambda q: (-_sim(q), q['no']))[:3]
    _rg = [k for k in KONULAR if any(x == pid for x, _ in k['bitkiler']) and sum(1 for y, _ in k['bitkiler'] if y in byId) >= 2]
    simhtml = f'<section class="sec"><h2>{UI.BENZER}</h2><p class="muted-s">Aynı derde kullanılan ya da aynı familyadan bitkiler.</p><div class="grid sim">' + ''.join(card(q) for q in similar) + '</div></section>'
    mybridges = [(i, x) for i, x in enumerate(BR, 1) if pid in (x['a'], x.get('b'))]
    brlinks = ''.join(f'<a class="chip" href="/kopruler/{slug_of(x)}/">Karşılaştırma: {e(x["t"])}</a>' for i, x in mybridges)
    # Motifler "Kültürdeki simgesi" bölümünde çizimiyle ve bağıyla duruyor; çip olarak tekrarlanmaz.
    _mb_var = bool(MOTIF_BITKI.get(pid))
    brlinks += ''.join(f'<a class="chip" href="{u}">{e(t)}</a>' for u, t in GLINKS.get(pid, [])
                       if not t.startswith('Tarif: ') and not (_mb_var and t.startswith('Sembol: ')))
    tarifler = ''.join(f'<a class="chip" href="{u}">{e(t)}</a>' for u, t in GLINKS.get(pid, []) if t.startswith('Tarif: '))
    if rel:
        relhtml = f'<section class="sec"><h2>{UI.KOPRU}</h2><div class="related">' + ''.join(f'<a class="chip" href="/{r}/">{"".join(dot(x) for x in byId[r]["bolge"])}{e(byId[r]["tr"])}</a>' for r in rel) + '</div></section>'
    ek = EK.get(pid, {})
    kor = KORUMA.get(pid)
    y = YASAL.get(pid)
    yas = ''
    if y or (p.get('yasal') and pid not in ('sigla', 'palosanto', 'akadacayi', 'salep')):
        inner = ''
        if y: inner += f'<div class="callout yasal {y[0]}"><div class="lvl">{YASAL_AD[y[0]]}</div><p>{e(y[1])}</p></div>'
        if p.get('yasal') and pid not in ('sigla', 'palosanto', 'akadacayi', 'salep'): inner += f'<p><b>Diğer ülkeler:</b> {e(p["yasal"])}</p>'
        yas = f'<section class="sec"><h2>{UI.YASAL}</h2>{inner}</section>'
    korhtml = ''
    if kor:
        rows = []
        if kor.get('iucn'): rows.append(f'<div><dt>IUCN Kırmızı Liste</dt><dd>{e(kor["iucn"])}</dd></div>')
        if kor.get('cites'): rows.append(f'<div><dt>CITES</dt><dd>{e(kor["cites"])}</dd></div>')
        alt = f'<div class="alt"><b>Sürdürülebilir alternatif:</b> {e(kor["alternatif"])}</div>' if kor.get('alternatif') else ''
        korhtml = f'<section class="sec"><h2>{UI.KORUMA}</h2>{"<dl class=meta>" + "".join(rows) + "</dl>" if rows else ""}<p>{e(kor["not_"])}</p>{alt}</section>'
    dogada = ''
    if ek:
        dogada = f'''<section class="sec"><h2>{UI.DOGADA}</h2><dl class="meta wide">
      <div><dt>Nerede yetişir</dt><dd>{e(ek["yetisme"])}</dd></div>
      <div><dt>Toplama mevsimi</dt><dd>{e(ek["mevsim"])}</dd></div>
      <div><dt>Yöresel adlar</dt><dd>{e(ek["yoresel"])}</dd></div>
      {inat_satir(pid)}
    </dl>{kar_blok(ek, pid)}</section>'''
    body = f'''
<nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><a href="/katalog/">Katalog</a><span>/</span><span>{e(p["tr"])}</span></nav>
<article class="sheet">
  <header class="sheet-head">
    <div class="titles">
      <span class="eyebrow">{acc(p["no"])} · {fam_link(p)}</span>
      <h1>{e(p["tr"])}</h1>
      <span class="latin">{e(p["la"])}</span>
      <div class="badges"><span class="ev">{pips(p["kanit"])} Kanıt: {kan_txt(p)}</span> <span class="sf {p["guv"]}">{GUV[p["guv"]]}</span>{tags(p).replace('<div class="tags">','').replace('</div>','')}</div>
      <p class="intro">{ik(p, "ilginc", ev(p["ilginc"]))}</p>
      <dl class="meta">
    <div><dt>Diğer adlar</dt><dd>{e(p["diger"])}</dd></div>
    <div><dt>Kullanılan kısım</dt><dd>{e(p["kisim"])}</dd></div>
    <div><dt>Bölge</dt><dd>{"<br>".join(dot(r) + " " + e(REG[r]["ad"]) for r in p["bolge"])}</dd></div>
    <div><dt>Kullanım</dt><dd>{", ".join(KAT[k] for k in p["kat"])}</dd></div>
  </dl>
    </div>
    {galeri(p)}
  </header>
  {sharebar(p['tr'] + ': ne işe yarar, kanıtı ve güvenliği', '/' + pid + '/')}
  {kisahtml}
  <!--TOC-->
  {nedenhtml}
  <section class="sec"><h2>{UI.GELENEKSEL}</h2><div class="uses">{uses}</div>{halk_kutu(pid, p["tr"])}</section>
  {adhtml}
  {der_fayda if pid in DERIN else f'<section class="sec"><h2>{UI.ARASTIRMALAR}</h2><p>' + ik(p, "bilim", ev(p["bilim"])) + '</p></section>'}
  <section class="sec"><h2>{UI.GUVENLIK}</h2><div class="callout {p["guv"]}"><div class="lvl">{GUV[p["guv"]]}</div><p>{ik(p, "guvNot", ev(p["guvNot"]))}</p>{guv_aski(p)}</div><div class="safelinks"><a href="{('#etk' if pid in ETK else '/rehber/ilac-etkilesimi/?q=' + urllib.parse.quote(p["tr"]))}">{ico('etk','ico-s')}<span>{'Bu bitkinin ilaç etkileşimleri' if pid in ETK else 'İlaç kullanıyorsan: etkileşim aracı'}</span></a><a href="/rehber/hamilelik-emzirme/">{ico('gebe','ico-s')}<span>Hamilelik ve emzirme</span></a>{('<a href="/rehber/zehirli-bitkiler/">' + ico('etk','ico-s') + '<span>Zehirli bitkiler ve karıştırılanlar</span></a>') if p["guv"] == "yuksek" or pid in BKAR else ""}</div>{(f'<p class="titck">Türkiye İlaç ve Tıbbi Cihaz Kurumu (TİTCK) bu bitki için resmî bir monograf yayımladı: kullanım alanları, dozu, kimlerin kullanmaması gerektiği ve etkileşimleri. <a href="{TITCK_B + TITCK[pid][1]}" target="_blank" rel="noopener">TİTCK monografı ({e(TITCK[pid][0])}, {('DOCX' if TITCK[pid][1].endswith('.docx') else 'PDF')}) →</a></p>' if pid in TITCK else '')}</section>
  {etkhtml}
  {yas}
  <section class="sec"><h2>{UI.HAZIRLAMA}</h2><p>{ik(p, "haz", ev(p["haz"]))}</p>{('<div class="brlinks" style="margin-top:10px">' + tarifler + '</div>') if tarifler else ''}</section>
  {dogada}
  {korhtml}
  {der_hata}
  {der_sss}
  {relhtml}
  {motif_bag(pid)}
  {komsu_html(pid)}
  <section class="sec"><h2>{UI.KAYNAKLAR}</h2>{refs(p)}</section>
  <aside class="disclaimer" role="note"><b>Tıbbi tavsiye değildir.</b> Bu sayfa geleneksel kullanımları kültürel bir kayıt olarak anlatır ve bilimsel bilgiyi özetler; teşhis ya da tedavi önerisi değildir. {e(p["tr"])} ya da başka bir bitkiyi kullanmadan önce, özellikle ilaç kullanıyorsan, hamileysen, emziriyorsan ya da bir hastalığın varsa hekimine veya eczacına danış. Zehirlenme şüphesinde Ulusal Zehir Danışma Merkezi’ni (UZEM) <b>114</b> numaradan ara.</aside>
  <p class="updated">Hazırlayan: <a href="/yontem/#hazirlayan">Edanaz Tınmazlar</a> · {('Gözden geçiren: <a href="/yontem/#gozden">' + e(GZ_KISI['ad']) + '</a> (<time datetime="' + GZ[pid] + '">' + tr_date(datetime.date.fromisoformat(GZ[pid])).rsplit(',', 1)[0] + '</time>) · ') if GZ_KISI and pid in GZ else ''}{('Eklendi: <time datetime="' + YENI[pid].isoformat() + '">' + tr_date(YENI[pid]).rsplit(',', 1)[0] + '</time> · ') if pid in YENI else ''}Son gözden geçirme: <time datetime="{CONTENT_DATE}">{DATE_TXT}</time></p>
  {contrib(p)}
  {abone('bitki:' + pid)}
  {(f'<section class="sec"><h2>{UI.DEVAM}</h2><div class="brlinks">' + brlinks + '</div></section>') if brlinks else ''}
  {simhtml}
  <div class="sheet-foot">
    <div class="learnbox"><button type="button" class="learn" id="learnBtn" data-id="{pid}" aria-pressed="false">{UI.OGRENDIM}</button><span class="muted-s">Bu tarayıcıda saklanır. <a href="/hesap/">Google ile giriş yaparsan</a> bütün cihazlarında görünür.</span><span class="muted-s streak" id="streakNote"></span></div>
    <div class="pager"><a href="/{prev["id"]}/">← {e(prev["tr"])}</a><a href="/{nxt["id"]}/">{e(nxt["tr"])} →</a></div>
  </div>
</article>
'''
    body = toc_and_ids(body)
    allqa = kisaca + (DERIN[pid]['sss'] if pid in DERIN else [])
    faqld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in allqa]}
    crumbs = [crumbs, faqld]
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>'
    write(f'/{pid}/', page(title, desc_for(p), f'/{pid}/', body, 'plant', '<script src="/assets/streak.js" defer></script><script src="/assets/plant.js" defer></script><script src="/assets/katki.js" defer></script>', narrow=True, extra=extra, image=(f'{BASE}/img/{pid}-960.jpg' if pid in IMG else None)))

# ---------- familya sayfaları ----------
# FAM_MIN'in altındaki familyaların ayrı sayfası yok; hepsi /familya/ sayfasında, kendi bölümleriyle duruyor.
FAM_URLS = []
def _lds(*xs): return ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in xs)
def _crumb_ld(*xs):
    items = [("/", "Ana sayfa")] + list(xs)
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"item":BASE+u} for i, (u, t) in enumerate(items)]}
def _crumbs(*xs):
    out = '<a href="/">Ana sayfa</a>'
    for i, (u, t) in enumerate(xs):
        out += '<span>/</span>' + (f'<a href="{u}">{e(t)}</a>' if i < len(xs) - 1 else f'<span>{e(t)}</span>')
    return f'<nav class="crumbs" aria-label="Konum">{out}</nav>'
def _fam_kaynak_html(f, ps):
    anadolu = any('anadolu' in q['bolge'] for q in ps)
    return '<ol class="refs">' + ''.join(
        (f'<li><span class="kind">{e(k)}</span><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' if u
         else f'<li><span class="kind">{e(k)}</span><cite>{e(t)}</cite></li>') for k, t, u in fam_kaynak(f, anadolu)) + '</ol>'

def _fam_govde(f, ps, basligi_goster=True):
    trn = FAM_TR.get(f); ortak, dikkat = FAM_BILGI.get(f, ('', ''))
    bas = f'<h2 id="{fam_slug(f)}" lang="la">{e(f)}</h2>' if basligi_goster else ''
    ad = f'<p class="muted-s">{e(trn[0].upper() + trn[1:])} familyası · {len(ps)} bitki</p>' if trn else f'<p class="muted-s">{len(ps)} bitki</p>'
    o = f'<p>{e(ortak)}</p>' if ortak else ''
    d = f'<aside class="warnbox" role="note"><b>Familya düzeyinde dikkat:</b> {e(dikkat)}</aside>' if dikkat else ''
    return bas + ad + o + d

_FAMS = sorted([(f, n) for f, n in FAMC.items() if f in FAM_BILGI], key=lambda x: (-x[1], x[0]))
for f, n in sorted(FAMC.items()):
    if n < FAM_MIN: continue
    ps = [p for p in P if p['fam'] == f]; trn = FAM_TR.get(f)
    others = ' · '.join((f'<a href="/familya/{fam_slug(g)}/" lang="la">{g}</a>' if m >= FAM_MIN else f'<a href="/familya/#{fam_slug(g)}" lang="la">{g}</a>') for g, m in _FAMS if g != f)
    ortak, dikkat = FAM_BILGI.get(f, ('', ''))
    fb = f'''
<nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><a href="/katalog/">Katalog</a><span>/</span><a href="/familya/">Familyalar</a><span>/</span><span lang="la">{f}</span></nav>
<header class="page-head"><span class="eyebrow">Familya · {n} bitki</span><h1 lang="la">{f}</h1><p class="lede">{(trn[0].upper() + trn[1:] + ' familyası. ') if trn else ''}{e(ortak)}</p></header>
{('<aside class="warnbox" role="note"><b>Familya düzeyinde dikkat:</b> ' + e(dikkat) + '</aside>') if dikkat else ''}
<section class="sec"><h2>Bu familyadan {n} bitki</h2><div class="grid">{"".join(card(p) for p in ps)}</div></section>
<section class="sec"><h2>{UI.KAYNAKLAR}</h2>{_fam_kaynak_html(f, ps)}<p class="muted-s">Familya düzeyindeki bilgiler bitkiye özel öneri değildir; her bitkinin kendi sayfasındaki kanıt düzeyine ve güvenlik notuna bakın.</p></section>
<section class="sec"><h2>Diğer familyalar</h2><p class="famlist">{others}</p><p><a class="cta" href="/familya/">Bütün familyalar →</a></p></section>'''
    url = f'/familya/{fam_slug(f)}/'; FAM_URLS.append(url)
    ldf = {"@context":"https://schema.org","@type":"CollectionPage","name":f,"url":BASE+url,"inLanguage":"tr","mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":k+1,"url":f'{BASE}/{p["id"]}/',"name":p['tr']} for k, p in enumerate(ps)]}}
    write(url, page(f'{f}{" (" + trn + ")" if trn else ""} familyası: ortak özellikleri ve {n} bitkisi | Bitki Tabanı', f'{f} familyasının ortak bileşikleri, familya düzeyinde dikkat edilecekler ve Bitki Tabanı’ndaki {n} bitkisi.', url, fb, 'kat',
          extra=f'<script type="application/ld+json">{json.dumps(ldf, ensure_ascii=False)}</script>' + _lds(_crumb_ld(('/katalog/', 'Katalog'), ('/familya/', 'Familyalar'), (url, f)))))

# /familya/ : bütün familyalar tek sayfada
_bolumler = []
for f, n in _FAMS:
    ps = [p for p in P if p['fam'] == f]
    kendi = f'<p><a class="cta" href="/familya/{fam_slug(f)}/">{e(f)} familyasının sayfası →</a></p>' if n >= FAM_MIN else ''
    _bolumler.append('<section class="sec fam-sec">' + _fam_govde(f, ps) + pminis(ps) + kendi + '</section>')
_fi = f'''{_crumbs(('/katalog/', 'Katalog'), ('/familya/', 'Familyalar'))}
<header class="page-head"><span class="eyebrow">{len(_FAMS)} familya</span><h1>Bitki familyaları</h1><p class="lede">Familya, bir bitki hakkında adından önce bilgi verir: aynı familyanın üyeleri çoğu zaman benzer bileşik gruplarını taşır, bu yüzden benzer işe yarar ve benzer riskleri paylaşır. Aşağıda Bitki Tabanı’ndaki her familyanın ortak özellikleri, familya düzeyinde dikkat edilecekler ve üyeleri var.</p></header>
<aside class="warnbox" role="note"><b>Familya her şeyi söylemez:</b> aynı familyada hem gıda hem ölümcül zehirli tür bulunabilir. Familya bilgisi bir bitkiyi tanımaya başlamanın yolu, teşhis yerine geçmez.</aside>
<nav class="pchips" aria-label="Familyalar">{"".join(f'<a class="chip" href="#{fam_slug(_f)}" lang="la">{e(_f)} <small>{_n}</small></a>' for _f, _n in _FAMS)}</nav>
{''.join(_bolumler)}
<section class="sec"><h2>{UI.KAYNAKLAR}</h2>{_fam_kaynak_html('Lamiaceae', P)}<p class="muted-s">Familya düzeyindeki bileşik grupları farmakognozi el kitabına, taksonomi Kew Plants of the World Online kaydına dayanır.</p></section>'''
_ldfi = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Bitki familyaları", "url": BASE + "/familya/", "inLanguage": "tr",
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": f,
                        "url": (BASE + f'/familya/{fam_slug(f)}/' if n >= FAM_MIN else BASE + f'/familya/#{fam_slug(f)}')} for k, (f, n) in enumerate(_FAMS)]}}
write('/familya/', page('Bitki familyaları: ortak özellikleri ve şifalı üyeleri | Bitki Tabanı', f'Bitki Tabanı’ndaki {len(_FAMS)} bitki familyası: ortak bileşik grupları, familya düzeyinde güvenlik notları ve her familyanın bitkileri.', '/familya/', _fi, 'kat',
      extra=_lds(_ldfi, _crumb_ld(('/katalog/', 'Katalog'), ('/familya/', 'Familyalar')))))
FAM_URLS.append('/familya/')

# ---------- mevsim (Anadolu'da şu an toplananlar) ----------
_AY = {m.lower(): i+1 for i, m in enumerate(AYLAR)}
def months_of(txt):
    t = txt.lower()
    if 'yıl boyu' in t or 'toplanmamalı' in t or 'önerilmez' in t or 'sonra sökülür' in t: return set()
    ms = set()
    for a, c in _re.findall(r'(ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık)\w*\s*[–-]\s*(ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık)', t):
        x, y = _AY[a], _AY[c]
        while True:
            ms.add(x)
            if x == y: break
            x = x % 12 + 1
    for m in _re.findall(r'(ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık)', t): ms.add(_AY[m])
    if 'sonbahar' in t: ms |= {9, 10, 11}
    if 'ilkbahar' in t or _re.search(r'(?<!son)bahar', t): ms |= {3, 4, 5}
    if _re.search(r'\byaz', t): ms |= {6, 7, 8}
    if _re.search(r'\bkış', t): ms |= {12, 1, 2}
    return ms
season = [p for p in P if 'anadolu' in p['bolge'] and p['guv'] != 'yuksek' and p['id'] not in YASAL and not p.get('yasal') and not KORUMA.get(p['id'], {}).get('rozet') and LOCAL_DAY.month in months_of(EK[p['id']]['mevsim'])]

# ---------- katalog ----------

def cnt(fn): return sum(1 for p in P if fn(p))
regs = [(k, v) for k, v in REG.items() if cnt(lambda p: k in p['bolge']) >= 3]
# Bölge listesi veride tanımlı, ama kuyruktaki bitkiler günü gelince
# yayımlanıyor: yeni bir bölge bir süre boş kalabiliyor. Boş bölge ne
# sayılır ne de çip olarak gösterilir, yoksa boş sonuç veren bir filtre
# bağlantısı çıkıyor.
REG_DOLU = {k: v for k, v in REG.items() if cnt(lambda p, k=k: k in p['bolge'])}
REG_LIST = ', '.join(v['ad'].split(' ve ')[0] for k, v in regs[:-1]) + ' ve ' + regs[-1][1]['ad']
durum = [('yasak', 'Türkiye’de yasak', lambda p: YASAL.get(p['id'], ('',))[0] == 'yasak'),
         ('kisitli', 'Türkiye’de kısıtlı veya lisanslı', lambda p: YASAL.get(p['id'], ('',))[0] in ('kisitli', 'lisansli')),
         ('koruma', 'Koruma gerektiren', lambda p: bool(KORUMA.get(p['id'], {}).get('rozet'))),
         ('zehir', 'Zehirli', lambda p: 'zehir' in p['kat'])]
groups = [('bolge','Bölge',[(k,v['ad'],dot(k),cnt(lambda p,k=k: k in p['bolge'])) for k,v in regs]),
          ('kat','Kullanım',[(k,v,'',cnt(lambda p,k=k: k in p['kat'])) for k,v in KAT.items() if k != 'zehir']),
          ('kanit','Kanıt düzeyi',[(k,v['ad'],pips(k),cnt(lambda p,k=k: p['kanit']==k)) for k,v in KANIT.items()]),
          ('guv','Güvenlik',[(k,v,f'<span class="dot" style="background:var(--s-{k})"></span>',cnt(lambda p,k=k: p['guv']==k)) for k,v in GUV.items()]),
          ('durum','Zehir, yasal durum ve koruma',[(k,v,'',cnt(fn)) for k,v,fn in durum]),
          ('kisim','Kullanılan kısım',[(k,v,'',cnt(lambda p,k=k: k in kisim_of(p).split())) for k,v,_ in KISIM]),
          ('ay','Toplama ayı',[(f'a{m}',AYLAR[m-1],'',cnt(lambda p,m=m: f'a{m}' in ay_of(p).split())) for m in range(1, 13)])]
filters = ''.join(f'<div class="fgroup"><span>{lab}</span><div class="chips">' + ''.join(f'<button type="button" class="chip" data-g="{g}" data-k="{k}" aria-pressed="false">{ic}{e(v)} <span class="n">{n}</span></button>' for k,v,ic,n in opts) + '</div></div>' for g,lab,opts in groups)
FEATURED = ['uzerlik','ayahuasca','salep','maca','kantaron','koka','kina','huito','safran','guarana','sigla','peyote']
learn_note = '<p class="hint" id="learnHint"><b>Öğrendiklerim</b> sayacı, bitki sayfalarının sonundaki “Öğrendim” düğmesiyle işaretlediğin bitkileri gösterir. Giriş yapmadan da çalışır; o zaman yalnızca bu tarayıcıda saklanır. <a href="/hesap/">Google ile giriş yaparsan</a> bütün cihazlarında görünür.</p>'
katalog = f'''
<nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><span>Katalog</span></nav>
<header class="page-head"><span class="eyebrow" id="headCount">{len(P)} kayıt</span><h1>Bitki kataloğu</h1><p>Bütün bitkileri bölgeye, kullanıma, kanıt düzeyine, güvenliğe ve yasal duruma göre süz. Seçtiğin filtreler adres çubuğuna yazılır; bağlantıyı paylaşabilirsin.</p></header>
<section class="sec" id="olcut"><h2>Bu katalogda hangi bitkiler var?</h2>
<p>Bir bitki, ritüel ya da tıbbi kullanımı <b>en az bir gelenekte kaynaklı olarak belgelenmişse</b> kataloğa giriyor. Kayıtları bir arada tutan şey coğrafya değil, karşılaştırma: Amazon’dan bir bitkinin Anadolu’dan birinin yanında durmasının sebebi bu. Burası bir <b>bölge florası değil</b> — tek bir coğrafyanın bitkilerini eksiksiz listelemek gibi bir iddiası yok. Hangi geleneklerin belgelendiğini her kaydın kendi sayfasında, kaynaklarıyla görebilirsin.</p></section>
<section style="display:flex;flex-direction:column;gap:18px" aria-label="Katalog">
  <div class="controls">
    <label class="search" for="q">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" stroke="currentColor" stroke-width="2" fill="none"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
      <input id="q" type="search" placeholder="Bitki, Latince ad, kullanım ara… (ör. nazar, öksürük, tütsü)" autocomplete="off" aria-label="Bitki ara">
    </label>
    <details class="fbox"><summary>Filtreler <span class="fcount" hidden></span></summary><div class="fgroups">{filters}<p class="muted-s">Bir bitki birden fazla bölgede ve kullanımda kayıtlı olabilir; bu yüzden grup sayılarının toplamı {len(P)} bitkiden fazladır.</p></div></details>
  </div>
  <div class="resultbar"><span id="count" aria-live="polite">{len(P)} / {len(P)} kayıt gösteriliyor</span><button class="linkbtn" id="reset" type="button" hidden>Filtreleri temizle</button><label class="sortsel">Sırala <select id="sort"><option value="no">Katalog sırası</option><option value="az">A’dan Z’ye</option><option value="kanit">Kanıtı en güçlü</option></select></label></div>
  <div class="grid">{"".join(card(p) for p in P)}</div>
  <div class="empty" id="empty" hidden>{UI.KATALOG_BOS} {UI.KATALOG_BOS_NOT}<br><a class="cta" href="/bitki-bul/">Ne arayacağını bilmiyorsan: üç soruda bul →</a></div>
</section>
<details class="kstats"><summary>İstatistikler ve öğrendiklerim</summary><div class="stats"><span><strong>{len(P)}</strong> bitki</span><span><strong>{len(regs)}</strong> bölge</span><span><strong>{len(BR)}</strong> kültür köprüsü</span><span>Öğrendiklerim <strong id="learnedCount">0</strong>/{len(P)} <span class="muted-s">(<a href="/hesap/">giriş yaparsan</a> her cihazda)</span></span></div>
{learn_note}</details>
'''
ld_kat = [{"@context":"https://schema.org","@type":"CollectionPage","name":"Bitki kataloğu","url":BASE+"/katalog/","inLanguage":"tr","isPartOf":{"@type":"WebSite","name":"Bitki Tabanı","url":BASE+"/"},
           "mainEntity":{"@type":"ItemList","numberOfItems":len(P),"itemListElement":[{"@type":"ListItem","position":i+1,"url":f'{BASE}/{p["id"]}/',"name":p['tr']} for i,p in enumerate(P)]}}]
# ---------- açık veri: indirilebilir veri seti ----------
import csv as _csv
_VERI_BASLIK = ['id', 'turkce_ad', 'bilimsel_ad', 'familya', 'diger_adlar', 'bolgeler',
                'kategoriler', 'kullanilan_kisim', 'kanit_duzeyi', 'guvenlik',
                'turkiyede_yasal_durum', 'url']
def _veri_satir(p):
    return [p['id'], p['tr'], p['la'], p['fam'], p.get('diger', ''),
            '; '.join(REG[b]['ad'] for b in p['bolge'] if b in REG),
            '; '.join(KAT[k] for k in p['kat'] if k in KAT),
            p.get('kisim', ''), KANIT[p['kanit']]['ad'], GUV[p['guv']],
            p.get('yasal', ''), f'{BASE}/{p["id"]}/']
_VERI = [_veri_satir(p) for p in P]
os.makedirs(os.path.join(OUT, 'veri'), exist_ok=True)
with open(os.path.join(OUT, 'veri', 'bitkiler.csv'), 'w', encoding='utf-8-sig', newline='') as _f:
    _w = _csv.writer(_f); _w.writerow(_VERI_BASLIK); _w.writerows(_VERI)
json.dump([dict(zip(_VERI_BASLIK, r)) for r in _VERI],
          open(os.path.join(OUT, 'veri', 'bitkiler.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
# Güncel sayılar: tek yetkili kaynak. Hibe başvurusu, seminer ve doküman metinleri
# sayıyı elle yazmak yerine buradan okur; her derlemede kendiliğinden tazelenir.
_bek = [q for q in _K.Q if datetime.date.fromisoformat(q['yayin']) > LOCAL_DAY]
# Panel sayfası için kuyruk: hangi kayıt hangi gün çıkacak. Tam kayıt değil,
# yalnızca listede gösterilecek alanlar — dosya küçük kalsın.
def _kis(t, n=240):
    t = re.sub(r'\*\*|\[|\]\(.*?\)', '', str(t or '')).strip()
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '…'
os.makedirs(os.path.join(OUT, 'veri'), exist_ok=True)
json.dump([{'yayin': q['yayin'], 'id': q['id'], 'tr': q.get('tr', ''), 'la': q.get('la', ''),
            'fam': q.get('fam', ''), 'kanit': q.get('kanit', ''), 'guv': q.get('guv', ''),
            'ozet': _kis(q.get('ilginc') or (q.get('kul') or [['', '']])[0][1])} for q in _bek],
          open(os.path.join(OUT, 'veri', 'kuyruk.json'), 'w', encoding='utf-8'), ensure_ascii=False)
# Dosyaları artık igmedia'da bulunmayan eski YouTube videolarının caption arşivi
_ars = os.path.join(HERE, 'veri', 'arsiv.json')
if os.path.exists(_ars): shutil.copy(_ars, os.path.join(OUT, 'veri', 'arsiv.json'))
json.dump({
    'tarih': LOCAL_DAY.isoformat(),
    'bitki': len(P),
    'kuyrukta_bekleyen': len(_bek),
    'kuyruk_son_tarih': _bek[-1]['yayin'] if _bek else None,
    'sembol': len(MOTIFLER),
    'yazi': len(YAZILAR),
    'bolge': len(REG_DOLU),
    'kanit': {KANIT[k]['ad']: sum(1 for p in P if p.get('kanit') == k) for k in KANIT},
    'guvenlik': {GUV[g]: sum(1 for p in P if p.get('guv') == g) for g in GUV},
    'yasal_kisitli': sum(1 for p in P if p['id'] in YASAL),
}, open(os.path.join(OUT, 'veri', 'sayilar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

_csv_boy = os.path.getsize(os.path.join(OUT, 'veri', 'bitkiler.csv'))
_json_boy = os.path.getsize(os.path.join(OUT, 'veri', 'bitkiler.json'))
_kb = lambda n: f'{round(n / 1024)} KB'

# Zenodo sürümü. 10.5281/zenodo.23972634 **concept DOI**'dir: eskimez, her
# zaman en yeni sürüme götürür. Aşağıdaki iki satır o sürümün numarası ve
# kendi DOI'si; her Zenodo yayınında ELLE güncellenir.
# tools/zenodo_denetle.py ikisini Zenodo'ya karşı doğrular.
VERI_SURUM = '2.0'
VERI_SURUM_DOI = '10.5281/zenodo.24816942'
VERI_KONSEPT_DOI = '10.5281/zenodo.23972634'

ld_veri = {"@context": "https://schema.org", "@type": "Dataset",
    "name": "Bitki Tabanı: şifalı ve ritüel bitkiler veri seti",
    "description": f"{REG_LIST}’dan {len(P)} şifalı ve ritüel bitkisi; her kayıtta Türkçe ve bilimsel ad, familya, yöresel adlar, bölge, kullanım kategorisi, kullanılan kısım, bilimsel kanıt düzeyi (klinik / sınırlı / geleneksel), güvenlik düzeyi ve Türkiye’deki yasal durum. Kanıt düzeyleri EMA–HMPC monografları, Cochrane derlemeleri ve NCCIH özetleri esas alınarak verilmiştir.",
    "url": BASE + "/yontem/#veri-seti", "inLanguage": "tr", "isAccessibleForFree": True,
    "identifier": "https://doi.org/" + VERI_KONSEPT_DOI,
    "version": VERI_SURUM,
    # Konsept DOI ile sürüm DOI'si birbirine bağlanıyor: biri "en yeni",
    # öbürü "tam olarak bu sürüm" demek. Atıf veren hangisini istediğini
    # seçebilsin.
    "sameAs": ["https://doi.org/" + VERI_KONSEPT_DOI,
               "https://doi.org/" + VERI_SURUM_DOI],
    "license": "https://creativecommons.org/licenses/by-sa/4.0/",
    "creator": AUTHOR,
    "publisher": {"@type": "Organization", "name": "Bitki Tabanı", "url": BASE + "/", "logo": BASE + "/assets/logo-512.png"},
    "dateModified": CONTENT_DATE,
    "keywords": ["etnobotanik", "şifalı bitkiler", "ritüel bitkiler", "halk hekimliği", "geleneksel tıp", "bitki–ilaç etkileşimi", "Anadolu", "Amazon", "And Dağları"],
    "variableMeasured": ["Türkçe ad", "Bilimsel ad", "Familya", "Yöresel adlar", "Bölge", "Kullanım kategorisi", "Kullanılan kısım", "Kanıt düzeyi", "Güvenlik düzeyi", "Türkiye’de yasal durum"],
    "spatialCoverage": [{"@type": "Place", "name": v['ad']} for k, v in REG_DOLU.items()],
    "distribution": [
        {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": BASE + "/veri/bitkiler.csv", "contentSize": _kb(_csv_boy), "name": "bitkiler.csv"},
        {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": BASE + "/veri/bitkiler.json", "contentSize": _kb(_json_boy), "name": "bitkiler.json"}]}

VERI = f'''<section class="sec" id="veri-seti"><h2>Veri setini indir</h2><p>Sitedeki {len(P)} bitki kaydının yapılandırılmış hâli, CSV ve JSON olarak. İzin istemeden, kaynak göstererek kullanabilirsin.</p><p><a class="cta" href="/veri/bitkiler.csv" download>bitkiler.csv ({_kb(_csv_boy)}) →</a></p><p><a class="cta" href="/veri/bitkiler.json" download>bitkiler.json ({_kb(_json_boy)}) →</a></p>
<p class="muted-s">CSV dosyası UTF-8 BOM ile yazılmıştır; Excel’de Türkçe karakterler bozulmadan açılır.</p>
<p>Veri setinin kalıcı kimliği (DOI): <a href="https://doi.org/{VERI_KONSEPT_DOI}" rel="noopener">{VERI_KONSEPT_DOI}</a>. Zenodo’daki arşiv kaydı her sürümü saklar; bu bağlantı her zaman en yeni sürüme götürür. Tam olarak bir sürüme atıf vermek istersen, yayımdaki sürüm <b>{VERI_SURUM}</b> ve kendi kimliği <a href="https://doi.org/{VERI_SURUM_DOI}" rel="noopener">{VERI_SURUM_DOI}</a>.</p></section>
<section class="sec"><h2>İçindeki alanlar</h2><ul class="kart-list">
<li><b>id, turkce_ad, bilimsel_ad, familya</b> — kaydın kimliği ve adlandırması.</li>
<li><b>diger_adlar</b> — yöresel ve halk arasındaki adlar.</li>
<li><b>bolgeler</b> — {REG_LIST}.</li>
<li><b>kategoriler</b> — şifa, ritüel ve şamanik, tütsü ve koruma, besin, zehirli.</li>
<li><b>kullanilan_kisim</b> — yaprak, çiçek, kök, tohum, reçine gibi.</li>
<li><b>kanit_duzeyi</b> — klinik, sınırlı ya da geleneksel. EMA–HMPC monografları, Cochrane derlemeleri ve NCCIH özetleri esas alınarak verilir.</li>
<li><b>guvenlik</b> — genelde güvenli, dikkat ya da yüksek risk.</li>
<li><b>turkiyede_yasal_durum</b> — yalnızca kısıtlı bitkilerde doludur.</li>
<li><b>url</b> — kaydın sitedeki kalıcı adresi.</li>
</ul></section>
<section class="sec"><h2>Veri setinde olmayanlar</h2><p>Geleneksel kullanım anlatıları, hazırlama tarifleri, bilimsel değerlendirme metinleri, güvenlik notları ve kaynakça her bitkinin kendi sayfasında duruyor; onlar da aynı lisansla kullanılabilir. Fotoğraflar veri setinin dışındadır: çoğu Wikimedia Commons’tan alınmıştır ve her birinin kendi lisansı vardır.</p></section>
<section class="sec"><h2>Adresler kalıcıdır</h2><p>Her bitki ve her motif için tek ve değişmeyen bir adres tutulur. Bir kaydı kaynak gösterirsen bağlantının kırılmaması için adresi koruyoruz; bir adres değişmek zorunda kalırsa eski adresten yenisine yönlendirme konur.</p></section>
<section class="sec"><h2>Veri setini kullanırsan</h2><p>Veri setinin künyesi:</p><p class="muted-s">Tınmazlar, E. ({CONTENT_DATE[:4]}). <i>Bitki Tabanı: şifalı ve ritüel bitkiler veri seti</i> (sürüm {VERI_SURUM}). Zenodo. https://doi.org/{VERI_SURUM_DOI}. CC BY-SA 4.0.</p>
<p>Veriyi kullanıp bir şey ürettiysen <a href="mailto:iletisim@bitkitabani.com">iletisim@bitkitabani.com</a> adresine yazmanı çok isterim; nerede kullanıldığını bilmek işin en keyifli tarafı.</p></section>
<section class="sec" id="olcum"><h2>Bu tarayıcıyı ölçümden çıkar</h2>
<p>Sitede çalışanlar için. Basınca bu tarayıcıdan gelen ziyaretler ziyaretçi sayımına girmez; okur rakamı böylece temiz ölçülür. İşaret yalnız bu tarayıcıda durur, hesapla ilgisi yoktur ve istediğinde geri alınır.</p>
<p><button type="button" class="cta" id="olcumdis" aria-live="polite">Yükleniyor…</button></p>
<p class="muted-s">Ayar bu tarayıcıda saklanır. Değişikliğin etkili olması için sayfayı yenile.</p></section>
<script>
  (function () {{
    var b = document.getElementById('olcumdis');
    if (!b) return;
    function oku() {{ try {{ return localStorage.getItem('bt_ic') === '1'; }} catch (e) {{ return null; }} }}
    function ciz() {{
      var d = oku();
      if (d === null) {{ b.textContent = 'Tarayıcı bu ayarı saklamıyor'; b.disabled = true; return; }}
      b.textContent = d ? 'Ölçüm dışındasın — geri al' : 'Bu tarayıcıyı ölçümden çıkar';
    }}
    b.addEventListener('click', function () {{
      try {{ oku() ? localStorage.removeItem('bt_ic') : localStorage.setItem('bt_ic', '1'); }} catch (e) {{}}
      ciz();
    }});
    ciz();
  }})();
</script>'''

write('/katalog/', page(f'Bitki çayı ve şifalı bitkiler: {len(P)} bitkilik katalog | Bitki Tabanı', f'Bitki çayı olarak demlenenler dâhil {len(P)} şifalı ve ritüel bitki: bölgeye, kullanıma, bilimsel kanıta, güvenliğe ve Türkiye’deki yasal duruma göre süz.', '/katalog/', katalog, 'kat', '<script src="/assets/catalog.js" defer></script>', extra=''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld_kat)))

# ---------- köprüler ----------
def mini(p):
    return f'<a class="mini" href="/{p["id"]}/"><span class="where">{"".join(dot(r) for r in p["bolge"])} {e(" · ".join(REG[r]["ad"] for r in p["bolge"]))}</span><b>{e(p["tr"])}</b><span class="latin">{e(p["la"])}</span></a>'
def bridge_map(only=None):
    x0 = mapgeo.project(-128, 0)[0]; x1 = mapgeo.project(128, 0)[0]
    y0 = mapgeo.project(0, 66)[1]; y1 = mapgeo.project(0, -42)[1]
    K = [0.10, 0.30, 0.20, 0.42, 0.14, 0.36, 0.24, 0.50, 0.06, 0.26, 0.46, 0.18, 0.34, 0.04, 0.22, 0.40]
    T = [0.50, 0.40, 0.60, 0.40, 0.66, 0.46, 0.55, 0.20, 0.62, 0.16, 0.72, 0.68, 0.88, 0.45, 0.25, 0.58]
    out = [f'<svg class="map{" focus" if only else ""}" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" role="img" aria-labelledby="mapTitle{only or ''}"><title id="mapTitle{only or ''}">Kültür köprüleri haritası: Anadolu, Asya, And Dağları, Amazon ve Kuzey Amerika arasındaki bitki bağlantıları</title>',
           f'<path class="land" d="{mapgeo.land_path()}"/>']
    for i, pts in enumerate(BR_GEO, 1):
        P0 = mapgeo.project(*pts[0][:2])
        g = [f'<g class="arc{" on" if only == i else ""}" data-i="{i}">']
        labels, mids = [], []
        for j, pt in enumerate(pts[1:]):
            P1 = mapgeo.project(*pt[:2])
            dx, dy = P1[0] - P0[0], P1[1] - P0[1]
            d = math.hypot(dx, dy) or 1
            nx, ny = -dy / d, dx / d
            if ny > 0: nx, ny = -nx, -ny          # yay hep kuzeye doğru kabarsın
            k = K[(i - 1) % len(K)] + 0.06 * j
            C = ((P0[0] + P1[0]) / 2 + nx * d * k, (P0[1] + P1[1]) / 2 + ny * d * k)
            g.append(f'<path class="line" d="M{P0[0]} {P0[1]} Q{C[0]:.1f} {C[1]:.1f} {P1[0]} {P1[1]}"/>')
            t = T[(i - 1) % len(T)]
            mids.append(((1-t)**2 * P0[0] + 2*(1-t)*t * C[0] + t*t * P1[0], (1-t)**2 * P0[1] + 2*(1-t)*t * C[1] + t*t * P1[1]))
        for pt in pts:
            x, y = mapgeo.project(*pt[:2])
            g.append(f'<circle class="end" cx="{x}" cy="{y}" r="4.5" style="fill:var({REG[pt[3]]["c"]})"/>')
            anchor = 'start' if (x < x0 + 140 or x > 420) and not x > x1 - 160 else 'end'
            dxl = -9 if anchor == 'end' else 9
            g.append(f'<text class="lbl" x="{x + dxl}" y="{y + 4}" text-anchor="{anchor}">{e(pt[2])}</text>')
        mx, my = mids[0]
        g.append(f'<a href="/kopruler/{slug_of(BR[i-1])}/" class="num" aria-label="Köprü {i}: {e(BR[i-1]["t"])}"><circle cx="{mx:.1f}" cy="{my:.1f}" r="11"/><text x="{mx:.1f}" y="{my + 4:.1f}" text-anchor="middle">{i}</text></a>')
        g.append('</g>')
        out.append(''.join(g))
    out.append('</svg>')
    return ''.join(out)

items = []
for i, b in enumerate(BR, 1):
    a = byId[b['a']]; c = byId.get(b.get('b')) if b.get('b') else None
    txt = f'<div class="txt"><h2><span class="bn">{i}</span><a href="/kopruler/{slug_of(b)}/">{e(b["t"])}</a></h2><p>{e(b["d"])}</p><p><a class="cta" href="/kopruler/{slug_of(b)}/">Karşılaştırmayı oku →</a></p></div>'
    items.append(f'<article class="bridge" id="kopru-{i}" data-i="{i}" tabindex="-1">{mini(a)}<span class="arrow" aria-hidden="true">↔</span>{mini(c)}{txt}</article>' if c else f'<article class="bridge single" id="kopru-{i}" data-i="{i}" tabindex="-1">{mini(a)}<span class="note">Aynı bitki, birden fazla kültür</span>{txt}</article>')
br = f'''<header class="page-head"><span class="eyebrow">{len(BR)} karşılaştırma</span><h1>Kültür köprüleri</h1><p>Birbirinden binlerce kilometre uzaktaki kültürler, çoğu zaman aynı molekülleri ya da aynı bitkiyi benzer dertlere kullanmış. Haritadaki her yay bir köprü; üzerine gel ya da numarasına dokun, ya da aşağıdaki listeden birini seç.</p></header>
<figure class="mapwrap">{bridge_map()}<figcaption>Harita: Natural Earth (kamu malı), Natural Earth izdüşümü. Noktalar bölgeyi temsil eder, kesin toplama yerini değil.</figcaption></figure>
<div class="bridges">{"".join(items)}</div>'''
write('/kopruler/', page(f'Kültür köprüleri haritası: {len(BR)} bitki karşılaştırması | Bitki Tabanı', f'{REG_LIST} arasındaki {len(BR)} kültür köprüsü: üzerlik ve ayahuasca, efedra ve koka, salep ve maca gibi bitkileri yan yana karşılaştır.', '/kopruler/', br, 'br', '<script src="/assets/kopruler.js" defer></script>'))

# ---------- köprü karşılaştırma sayfaları ----------
def cmp_rows(ps):
    yas = lambda q: YASAL_AD[YASAL[q['id']][0]] if q['id'] in YASAL else 'Özel bir kısıt yok'
    rows = [('Latince adı', lambda q: f'<i>{e(q["la"])}</i>'), ('Familya', lambda q: e(q['fam'])), ('Bölge', lambda q: ', '.join(e(REG[r]['ad']) for r in q['bolge'])),
            ('Kullanılan kısım', lambda q: e(q['kisim'])), ('Kullanım', lambda q: ', '.join(KAT[k] for k in q['kat'])), ('Bilimsel kanıt', lambda q: KANIT[q['kanit']]['ad']),
            ('Güvenlik', lambda q: f'<span class="sf {q["guv"]}">{GUV[q["guv"]]}</span>'), ('Türkiye’de yasal durum', yas)]
    head = '<tr><th scope="col"></th>' + ''.join(f'<th scope="col"><a href="/{q["id"]}/">{e(q["tr"])}</a></th>' for q in ps) + '</tr>'
    body = ''.join('<tr><th scope="row">' + lab + '</th>' + ''.join(f'<td>{fn(q)}</td>' for q in ps) + '</tr>' for lab, fn in rows)
    return f'<div class="tablewrap"><table class="cmp"><thead>{head}</thead><tbody>{body}</tbody></table></div>'

for i, br_ in enumerate(BR, 1):
    slug = slug_of(br_); a = byId[br_['a']]; c = byId.get(br_.get('b')) if br_.get('b') else None
    ps = [a] + ([c] if c else [])
    title_names = f'{a["tr"]} ve {c["tr"]}' if c else a['tr']
    # A3: sayfa görselsizdi; karşılaştırılan bitkilerin fotoğrafları gövdeye konur
    _shots = ''.join(f'<figure class="brshot"><a href="/{q["id"]}/">{ph(q, 500)}</a>'
                     f'<figcaption><b>{e(q["tr"])}</b> <i lang="la">{e(short_la(q))}</i>'
                     f'{("<span class=muted-s>" + credit(q) + "</span>") if q["id"] in IMG else ""}</figcaption></figure>' for q in ps)
    shots = f'<div class="brshots cols{len(ps)}">{_shots}</div>' if any(q['id'] in IMG for q in ps) else ''
    blocks = ''
    for q in ps:
        uses = ''.join(f'<div class="use"><div class="who">{e(w)}</div><p>{e(t)}</p></div>' for w, t in q['kul'])
        blocks += f'<section class="sec"><h2>{e(q["tr"])}</h2><div class="uses">{uses}</div><p><b>Bilim:</b> {e(q["bilim"])}</p><p><b>Güvenlik:</b> {e(q["guvNot"])}</p><p><a class="cta" href="/{q["id"]}/">{e(q["tr"])} sayfasının tamamı →</a></p></section>'
    others = ''.join(f'<li><a href="/kopruler/{slug_of(x)}/">{e(x["t"])}</a></li>' for x in BR if x is not br_)
    kay_br = (f'<section class="sec"><h2>{UI.KAYNAKLAR}</h2>'
              '<p class="muted-s">Bu sayfadaki karşılaştırma, aşağıdaki bitki kayıtlarına dayanır; tarihsel ve kimyasal iddialar ilgili kaydın kaynaklarıyla desteklenir.</p>'
              + ''.join(f'<h3>{e(q["tr"])} <span class="muted-s" lang="la">{e(short_la(q))}</span></h3>{refs(q)}' for q in ps)
              + '</section>')
    prev_, next_ = BR[i-2], BR[i % len(BR)]
    body = f'''
<nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><a href="/kopruler/">Kültür köprüleri</a><span>/</span><span>{e(br_["t"])}</span></nav>
<article class="sheet">
<header class="page-head"><span class="eyebrow">Kültür köprüsü {i} · {e(title_names)}</span><h1>{e(br_["t"])}</h1><p>{e(br_["d"])}</p></header>
{shots}
<figure class="mapwrap">{bridge_map(only=i)}<figcaption>Harita: Natural Earth (kamu malı). Noktalar bölgeyi temsil eder, kesin toplama yerini değil.</figcaption></figure>
<section class="sec"><h2>{UI.YANYANA}</h2>{cmp_rows(ps)}</section>
{blocks}
<aside class="disclaimer" role="note"><b>Tıbbi tavsiye değildir.</b> Bu sayfa geleneksel kullanımları kültürel bir kayıt olarak karşılaştırır; teşhis ya da tedavi önerisi değildir. Herhangi bir bitkiyi kullanmadan önce hekimine ya da eczacına danış. Zehirlenme şüphesinde Ulusal Zehir Danışma Merkezi’ni (UZEM) <b>114</b> numaradan ara.</aside>
{kay_br}
<p class="updated">Son gözden geçirme: <time datetime="{CONTENT_DATE}">{DATE_TXT}</time></p>
<section class="sec"><h2>{UI.DIGER_KOPRU}</h2><ul class="otherlist">{others}</ul></section>
<div class="sheet-foot"><a class="cta" href="/kopruler/">Bütün köprüler ve harita →</a><div class="pager"><a href="/kopruler/{slug_of(prev_)}/">← {e(prev_["t"])}</a><a href="/kopruler/{slug_of(next_)}/">{e(next_["t"])} →</a></div></div>
</article>'''
    ldb = [{"@context":"https://schema.org","@type":"Article","author":AUTHOR,"headline":br_['t'],"description":br_['d'],"inLanguage":"tr","url":f'{BASE}/kopruler/{slug}/',"dateModified":CONTENT_DATE,
            "about":[{"@type":"Taxon","name":short_la(q),"alternateName":q['tr'],**({"sameAs":_s} if (_s := taxon_sameas(q)) else {})} for q in ps],"citation":cite_ld([_it for q in ps for _it in ref_items(q)]),"isPartOf":{"@type":"WebSite","name":"Bitki Tabanı","url":BASE+"/"},
            "image":[f'{BASE}/img/{q["id"]}-960.jpg' for q in ps if q['id'] in IMG]},
           {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Kültür köprüleri","item":BASE+"/kopruler/"},{"@type":"ListItem","position":3,"name":br_['t'],"item":f'{BASE}/kopruler/{slug}/'}]}]
    desc = (f'{title_names}: ' + br_['d'])[:157]
    write(f'/kopruler/{slug}/', page(f'{br_["t"]}: {title_names} | Bitki Tabanı', desc, f'/kopruler/{slug}/', body, 'br', narrow=True,
          extra=''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ldb), image=(f'{BASE}/img/{a["id"]}-960.jpg' if a['id'] in IMG else None)))

# ---------- hakkında ----------
about = '''<header class="page-head"><span class="eyebrow">Hakkında</span><h1>Bitki Tabanı nedir?</h1></header>
<section class="sec"><p>Bitki Tabanı, farklı kültürlerde şifa ve ritüel için kullanılan bitkileri bir araya getiren bağımsız ve kaynaklı bir başvuru sitesidir. Amacı merak uyandırmak ve geleneksel bilgiyi bugünkü bilimsel bilgiyle yan yana koymak.</p></section>
<section class="sec"><h2>Kim hazırlıyor</h2><p>''' + BIO + '''</p><p>''' + SOCIAL + ''' · <a href="/yontem/">Kayıtları nasıl hazırladığını oku →</a></p></section>
<section class="sec"><h2>Bağımsız</h2><p>Bitki Tabanı’nın bilgi içeriği hiçbir satıcıdan ve şirketten bağımsızdır: bitki, takviye ya da tören satmaz; inziva veya ayahuasca seremonisi düzenlemez, bunlara yönlendirmez ve reklam almaz. İleride düzenlenebilecek atölye ve doğa yürüyüşleri ayrıca duyurulur; sitedeki bilgiyi etkilemez. Kayıtlarda adı geçen hiçbir marka ya da satıcıyla bağı yoktur.</p></section>
<section class="sec"><h2>İletişim</h2><p>Bir hata gördüysen ya da yöresel bir kullanım biliyorsan <a href="mailto:iletisim@bitkitabani.com">iletisim@bitkitabani.com</a> adresine yaz.</p></section>
<section class="sec"><h2>Kayıtlar nasıl hazırlanıyor</h2><p>Ayrıntılı kurallar, içerik lisansı ve indirilebilir veri seti <a href="/yontem/">Yöntem, kaynaklar ve veri</a> sayfasında. Her kayıt; geleneksel kullanımı, hazırlama biçimini, bilimin bugün ne söylediğini ve güvenlik notlarını içerir. Kanıt düzeyi Avrupa İlaç Ajansı (EMA/HMPC) monografileri, ABD NCCIH özetleri, Cochrane derlemeleri ve hakemli literatüre göre belirlenir. Kaynaklar her bitkinin sayfasının sonunda listelenir.</p></section>
<section class="sec"><h2>Önemli not</h2><p>Bu site tıbbi tavsiye vermez. Burada anlatılan geleneksel kullanımlar bir öneri değil, kültürel bir kayıttır. Zehirli ve yasal kısıtlı bitkiler, tarihleri ve riskleri anlaşılsın diye yer alır. Herhangi bir bitkiyi kullanmadan önce bir hekime ya da eczacıya danış.</p></section>
<section class="sec"><h2>Yerel bilgiye saygı</h2><p>Kayıtlardaki geleneksel bilgi, onu kuşaklar boyunca koruyan toplulukların mirasıdır. Bitki Tabanı bu bilginin kaynağını görünür kılmayı ve aşırı toplanan türler konusunda farkındalık yaratmayı amaçlar.</p></section>
<section class="sec"><h2>Renklerimiz ve motifimiz</h2><p>Sitenin renkleri, Anadolu ile Amazon ve And Dağları’nın ortak boya geleneklerinden geliyor. Motif ise Anadolu kilimlerindeki göz ve baklava desenini, Shipibo halkının kené çizgileri ve And dokumalarının basamaklı baklavasıyla birleştiriyor.</p>
<div class="palette">
<div class="swatch"><i style="background:var(--accent)"></i><b>Kırmızı</b><span>Anadolu’da kök boya ve kırmız böceği (“kırmızı” kelimesi buradan gelir); And’larda koşnil, Amazon’da achiote.</span></div>
<div class="swatch"><i style="background:var(--indigo)"></i><b>Çivit</b><span>Anadolu kilimlerinin çivit mavisi; Amazon’da huito meyvesiyle yapılan lacivert beden boyası.</span></div>
<div class="swatch"><i style="background:var(--ochre)"></i><b>Safran</b><span>Anadolu’da safran ve cehri sarısı; And dokumalarının toprak sarısı tonları.</span></div>
<div class="swatch"><i style="background:var(--paper);border:1px solid var(--rule)"></i><b>Yün</b><span>Boyanmamış yünün doğal rengi; iki coğrafyada da dokumanın zemini.</span></div>
</div></section>
<section class="sec"><h2>Görseller</h2><p>Fotoğraflar Wikimedia Commons’tan özgür lisanslarla kullanılır. Hepsi aynı dikey kadrajda, bitkiyi tanıtan kısma yakın çekimdir; yazar ve lisans bilgisi her fotoğrafın altında yazar.</p></section>'''
ILETISIM = '''<header class="page-head"><span class="eyebrow">İletişim</span><h1>Bize yaz</h1><p>Soru, öneri, iş birliği, basın ya da bir bitkinin yöresel adı ve kullanımı: hepsi için aşağıdaki formu kullanabilirsin. Her mesaj okunur; yanıt bekliyorsan e-posta adresini yaz.</p></header>
<section class="sec"><form class="katki-form iletisim-form" data-bitki="">
<label>Konu <select name="tur"><option value="iletisim">Genel soru ya da öneri</option><option value="isbirligi">İş birliği</option><option value="basin">Basın</option><option value="kullanim">Yöresel kullanım</option><option value="ad">Yöresel ad</option><option value="duzeltme">Hata ya da düzeltme</option></select></label>
<label>İlgili bitki (varsa) <input name="bitki_ad" maxlength="60" placeholder="Örn. papatya"></label>
<label>Mesajın <textarea name="metin" rows="6" maxlength="2000" required></textarea></label>
<label class="yore-alan">Yöre (il, ilçe ya da topluluk) <input name="yore" maxlength="80"></label>
<label class="yore-alan">Bunu kimden ya da nereden öğrendin? <input name="kaynak" maxlength="200" placeholder="Örn. anneannem, bir kitap, bir makale"></label>
<label>Adın <input name="ad" maxlength="60"></label>
<label>E-posta adresin (yanıt için) <input name="eposta" type="email" maxlength="120"></label>
<input name="hp" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<button type="submit" class="cta">Gönder</button> <span class="katki-durum muted-s" role="status"></span></form>
<p class="muted-s">Yöresel bilgiler kaynağıyla birlikte değerlendirilir; yazılı bir kaynakla doğrulanamayan bilgi sitede yayımlanmaz. E-posta adresin yalnızca sana yanıt vermek için kullanılır.</p>
<p class="muted-s">E-postayla da yazabilirsin: <a href="mailto:iletisim@bitkitabani.com">iletisim@bitkitabani.com</a></p></section>'''
write('/iletisim/', page('İletişim | Bitki Tabanı', 'Bitki Tabanı ile iletişime geç: soru, öneri, iş birliği, basın ya da yöresel bir bitki adı ve kullanımı.', '/iletisim/', ILETISIM, 'about', '<script src="/assets/katki.js" defer></script>', narrow=True))
ld_about = {"@context":"https://schema.org","@type":"AboutPage","name":"Hakkında | Bitki Tabanı","url":BASE+"/hakkinda/","inLanguage":"tr","license":"https://creativecommons.org/licenses/by-sa/4.0/",
            "mainEntity":{"@type":"Organization","name":"Bitki Tabanı","url":BASE+"/","email":"iletisim@bitkitabani.com","logo":BASE+"/assets/logo-512.png","founder":AUTHOR,"description":"Şifalı ve ritüel bitkiler için kaynaklı, reklamsız ve ticari olmayan bir bitki veritabanı."},
            "about":AUTHOR}
write('/hakkinda/', page('Hakkında | Bitki Tabanı', 'Bitki Tabanı’nın amacı, kayıtların nasıl hazırlandığı ve kaynak yaklaşımı.', '/hakkinda/', about, 'about', narrow=True,
      extra=f'<script type="application/ld+json">{json.dumps(ld_about, ensure_ascii=False)}</script>'))

LISANS = '''<section class="sec" id="lisans"><h2>İçerik nasıl kullanılabilir?</h2><p>Bitki Tabanı’ndaki metinler açık lisanslıdır: izin istemeden, kaynak göstererek kullanabilirsin.</p><p>Aksi belirtilmedikçe sitedeki metinler <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.tr" rel="noopener">Creative Commons Atıf–AynıLisanslaPaylaş 4.0 (CC BY-SA 4.0)</a> ile lisanslıdır. İki koşulu var: kaynağı göstermek ve metinden türeteceğin işi aynı lisansla paylaşmak. Ticari kullanım yasak değildir; ders notunda, bültende, haberde, sunumda kullanılabilir.</p></section>
<section class="sec"><h2>Lisans neyi kapsar</h2><p>Bitki Tabanı’nın kendi yazdığı metinler: bitki kayıtları, halk hekimliği hikâyeleri, yöre kayıtları, kavram ve sembol açıklamaları, rehber ve karşılaştırma sayfaları. Sitenin kendi çizdiği motif çizimleri de bu lisansa dahildir.</p></section>
<section class="sec"><h2>Kapsamadıkları</h2><ul class="kart-list">
<li><b>Fotoğraflar.</b> Çoğu Wikimedia Commons’tan alınmıştır ve her birinin kendi lisansı vardır; fotoğrafçı ve lisans bilgisi ilgili bitkinin sayfasında yazılıdır. Fotoğrafı kullanacaksan oradaki lisansa bakman gerekir.</li>
<li><b>Alıntılanan metinler.</b> Kaynak gösterilen makale, kitap ve monograflardan yapılan alıntılar kendi sahiplerine aittir.</li>
<li><b>Üçüncü taraf logoları ve marka adları.</b></li>
</ul><p>Bilimsel olgular telif hakkına tabi değildir: lisans metnin ifade biçimini korur, bilginin kendisini değil.</p></section>
<section class="sec" id="atif"><h2>Nasıl atıf verilir</h2><p>Kısa kullanım için bağlantı yeterli: <i>Kaynak: Bitki Tabanı (bitkitabani.com), CC BY-SA 4.0.</i></p>
<p>Akademik atıf için:</p><p class="muted-s">Tınmazlar, E. ''' + f'({CONTENT_DATE[:4]})' + '''. <i>Kantaron (Hypericum perforatum)</i>. Bitki Tabanı. https://bitkitabani.com/kantaron/ (erişim tarihi: GG.AA.YYYY). CC BY-SA 4.0.</p>
<p>Veri setinin tamamına atıf vermek istersen DOI’siyle kaynak gösterebilirsin: ''' + f'<a href="https://doi.org/{VERI_KONSEPT_DOI}" rel="noopener">{VERI_KONSEPT_DOI}</a> (en yeni sürüm) ya da <a href="https://doi.org/{VERI_SURUM_DOI}" rel="noopener">{VERI_SURUM_DOI}</a> (sürüm {VERI_SURUM})' + '''. CSV ve JSON olarak <a href="#veri-seti">aşağıdan</a> indirilebilir.</p></section>
<section class="sec"><h2>İzin gerektiren durumlar</h2><p>Metinleri kaynak göstermeden ya da kapalı bir lisansla yeniden yayımlamak lisansa aykırıdır. Bunun dışında bir kullanım biçimi aklındaysa <a href="mailto:iletisim@bitkitabani.com">iletisim@bitkitabani.com</a> adresine yazabilirsin; işbirliğine açığım.</p></section>'''


# ---------- fotoğraf seçim sayfası (gizli) ----------
def taxon_of(p):
    t = POWO.get(p['id']) or short_la(p)
    t = re.sub(r'\s+ve diğer.*$', '', t)
    return 'Amanita muscaria' if p['id'] == 'sinekmantari' else t
order = sorted(P, key=lambda p: (p['id'] in FILES, p['no']))
def pickrow(p):
    m = IMG.get(p['id'], {})
    durum = 'Elle seçildi' if p['id'] in FILES else ('Otomatik seçildi, onay bekliyor' if m else 'Fotoğraf yok')
    return f'<section class="pick-row" data-id="{p["id"]}" data-taxon="{e(taxon_of(p))}"><h2>{acc(p["no"])} · {e(p["tr"])} <span class="latin">{e(taxon_of(p))}</span> <span class="lg">{durum}</span></h2><div class="cands"><p class="muted">Adaylar yükleniyor…</p></div></section>'
rows = ''.join(pickrow(p) for p in order)
secim = f'''<header class="page-head"><span class="eyebrow">Yalnızca yönetici için</span><h1>Fotoğraf seçimi</h1><p>Otomatik seçilen fotoğraflar en üstte. Beğenmediğin bitki için daha iyi bir yakın çekime tıkla; beğendiklerine dokunmana gerek yok. Seçimlerin bu tarayıcıda saklanır. Bitince alttaki listeyi kopyalayıp Claude’a gönder.</p></header>
{rows}
<div class="result-box"><div class="row"><span id="done"></span><button type="button" id="copy">Listeyi kopyala</button><span id="copied"></span></div><textarea id="result" readonly aria-label="Seçim listesi"></textarea></div>'''
write('/secim/', page('Fotoğraf seçimi | Bitki Tabanı', 'Fotoğraf seçimi', '/secim/', secim, '', '<script src="/assets/photo.js" defer></script><script src="/assets/secim.js" defer></script>', extra='<meta name="robots" content="noindex, nofollow">'))


# ---------- ana sayfa ----------
pool = [p for p in P if p['guv'] != 'yuksek']
def day_pick(d):
    pl = [p for p in pool if YENI.get(p['id'], datetime.date.min) <= d]
    return pl[(d - datetime.date(1970, 1, 1)).days % len(pl)]
today_p = day_pick(LOCAL_DAY)
LEDE = f'Anadolu’dan Amazon’a şifalı ve ritüel bitkiler: her birinin hikâyesi, bilimsel araştırmaları ve riskleri, kaynaklarıyla. Her akşam yeni bir bitki için sitemizi ve sosyal medya hesaplarımızı takip etmeyi unutma.'

REG_TXT = {'anadolu':'Nazar tütsüsünden kına gecesine, Anadolu’nun şifa ve ritüel otları.','asya':'İskit tütsülerinden Sibirya şamanlarına, bozkırın ve taygaların bitkileri.',
           'and':'Koka yaprağından kantuta çiçeğine, And Dağları’nın kutsal bitkileri.','amazon':'Ayahuasca sarmaşığından huito boyasına, yağmur ormanının öğretmen bitkileri.',
           'kamerika':'Ak adaçayından peyoteye, Kuzey Amerika yerli halklarının bitkileri.',
           'avrupa':'Druidlerin ökse otundan Kupala gecesinin kantaronuna, Kelt ve İskandinav Avrupası’nın bitkileri.',
           'afrika':'Şeytanpençesinden umckaloabo köküne, Güney Afrika’nın şifa bitkileri.',
           'okyanusya':'Çay ağacından Aborijin şifa geleneğine, Avustralya ve Pasifik’in bitkileri.'}
regcards = ''.join(f'<a class="regcard" href="/katalog/?bolge={k}"><span class="where">{dot(k)} {e(v["ad"])}</span><b>{cnt(lambda p,k=k: k in p["bolge"])} bitki</b><span>{e(REG_TXT.get(k,""))}</span></a>' for k,v in regs)

# ---------- her gün yeni bitki: ana sayfa bandı ----------
IG_URL = 'https://www.instagram.com/bitkitabani/'
NEXT_Q = min(KUYRUK_LEFT, key=lambda q: q['yayin']) if KUYRUK_LEFT else None
def teaser():
    if not NEXT_Q: return ''
    nd = datetime.date.fromisoformat(NEXT_Q['yayin'])
    when = 'Yarın' if (nd - LOCAL_DAY).days == 1 else tr_date(nd).rsplit(',', 1)[0]
    return f'<p class="teaser"><b>{when}:</b> {e(REG[NEXT_Q["bolge"][0]]["ad"])} bölgesinden yeni bir bitki geliyor.</p>'
def newband():
    if not NEWEST: return ''
    np_ = byId[NEWEST[0]]; d0 = YENI[np_['id']]
    lab = 'Bugün eklendi' if d0 == LOCAL_DAY else 'Dün eklendi' if (LOCAL_DAY - d0).days == 1 else 'Son eklenen · ' + tr_date(d0).rsplit(',', 1)[0]
    prev = ''.join(f'<li><a href="/{i}/">{e(byId[i]["tr"])}</a> <span class="mono-d">{YENI[i].day} {AYLAR[YENI[i].month-1]}</span></li>' for i in NEWEST[1:5])
    return f"""<section class="newband" aria-labelledby="nbh">
  <a class="nb-main" href="/{np_["id"]}/">{ph(np_, 500)}<span class="nb-txt"><span class="eyebrow">{lab}</span><b id="nbh">{e(np_["tr"])}</b><i>{e(short_la(np_))}</i><span class="nb-fact">{e(np_["ilginc"])}</span><span class="cta small">Sayfayı oku →</span></span></a>
  <div class="nb-side"><p class="nb-say"><b>Her gün yeni bir bitki.</b> Katalog her gece bir kayıt büyüyor.</p>{teaser()}{('<ul class="nb-list">' + prev + '</ul>') if prev else ''}<p class="nb-links"><a href="/yeni/">Bütün yeni eklenenler →</a><a href="{IG_URL}" rel="noopener">Instagram’da her gün →</a><a href="/yeni/rss.xml">RSS</a></p></div>
</section>"""
# ---------- ritüel ve mevsim takvimi ----------
from takvim import OLAYLAR
def olay_tarihi(o, yil):
    if len(o['tarih']) == 2: return datetime.date(yil, int(o['tarih']), 1), datetime.date(yil, int(o['tarih']) % 12 + 1, 1) - datetime.timedelta(days=1) if o['tarih'] != '12' else datetime.date(yil, 12, 31)
    m, d = map(int, o['tarih'].split('-')); g = datetime.date(yil, m, d); return g, g
def aktif_olay(gun):
    for o in OLAYLAR:
        bas, son = olay_tarihi(o, gun.year)
        if bas - datetime.timedelta(days=o['once']) <= gun <= son: return o, bas
    return None, None
AKTIF, AKTIF_T = aktif_olay(LOCAL_DAY)
def _olink(o):
    u, t = o['link']
    if u.startswith('/kavram/') and not any(u == f'/kavram/{k["slug"]}/' for k in KAV): return ('/toplama-takvimi/', 'Bu ay doğada neler var?')
    return u, t
def takvim_band():
    if not AKTIF: return ''
    o = AKTIF; ne = 'bugün' if AKTIF_T == LOCAL_DAY else ('bu ay' if len(o['tarih']) == 2 else f'{AKTIF_T.day} {AYLAR[AKTIF_T.month - 1]}')
    bt = ''.join(f'<a class="chip" href="/{x}/">{e(byId[x]["tr"])}</a>' for x in o['bitkiler'] if x in byId)
    return f'<section class="takvimband"><span class="eyebrow">Takvim · {ne}</span><h2><a href="/takvim/#{o["slug"]}">{e(o["ad"])}</a></h2><p>{e(o["kisa"])}</p>{("<div class=related>" + bt + "</div>") if bt else ""}<p><a class="cta small" href="{_olink(o)[0]}">{e(_olink(o)[1])} →</a></p></section>'

# Ana sayfa: kültür köprülerinden üçü, "Nereden başlamalı"nın üstünde
def _kopru_kart(br_):
    _ps = [byId[x] for x in (br_['a'], br_.get('b')) if x and x in byId]
    _fo = next((q for q in _ps if q['id'] in IMG), None)
    _ad = ' · '.join(q['tr'] for q in _ps)
    return (f'<a class="scard" href="/kopruler/{slug_of(br_)}/">' + (ph(_fo, 500) if _fo else '')
            + f'<span class="sc-txt"><b>{e(br_["t"])}</b><span class="sc-k">{e(br_["d"])}</span>'
            + f'<span class="sc-b">{e(_ad)}</span></span></a>')
_KOPRU_ANA = [x for x in BR if all((y in byId) for y in (x['a'],) if y)][:3]
_kopru_html = ''.join(_kopru_kart(x) for x in _KOPRU_ANA)
# Ana sayfadaki köprü haritası için üzerine gelince açılan kart verisi
def _kopru_veri(i, br_):
    _ps = [byId[x] for x in (br_['a'], br_.get('b')) if x and x in byId]
    return {'i': str(i), 'u': f'/kopruler/{slug_of(br_)}/', 't': br_['t'], 'd': br_['d'],
            'b': ' · '.join(q['tr'] for q in _ps),
            'f': [f'/img/{q["id"]}-500.jpg' for q in _ps if q['id'] in IMG][:2]}
_KOPRU_VERI = json.dumps([_kopru_veri(i, x) for i, x in enumerate(BR, 1)], ensure_ascii=False).replace('</', '<\\/')

# Ana sayfa: motif modülü — sitenin kendi çizimleri, sekiz tanesi
_MOTIF_ANA = ['elibelinde', 'pitrak', 'goz', 'hayat-agaci', 'bereket', 'su-yolu', 'chakana', 'kene']
_mo_by = {m['slug']: m for m in MOTIFLER}
_mo_sec = [_mo_by[x] for x in _MOTIF_ANA if x in _mo_by] or MOTIFLER[:8]
# motif_svg() bu noktada henüz tanımlı değil; çizimler zaten /img/motif/<slug>.svg olarak yazılıyor
# Satır içi SVG: <img>'e konan dosya, sayfanın temasını değil işletim sisteminin
# karanlık modunu dinliyordu; telefonu karanlık modda olan okuyucuda çizimler
# aydınlık sayfanın üstünde krem rengine dönüp kayboluyordu.
_motif_html = ''.join(f'<a href="/semboller/{m["slug"]}/">{motif_svg(m)}<span>{e(m["ad"])}</span></a>' for m in _mo_sec[:8])

# Nereden başlamalı: fotoğraflı kartlar
_BASLA = [('papatya', 'Herkesin bildiği bir çayın arkasındaki bilim.'),
          ('kantaron', 'Kanıtı güçlü, ama ilaç etkileşimleri ciddi.'),
          ('uzerlik', 'Nazar dumanından ayahuascaya uzanan bir köprü.'),
          ('salep', 'Sevdiğimiz bir içeceğin yabani orkidelere bedeli.'),
          ('koka', 'And’larda kutsal bir yaprak, başka yerde yasak bir madde.')]
_basla_html = ''.join(f'<a class="scard" href="/{pid}/">{ph(byId[pid], 500)}<span class="sc-txt"><b>{e(byId[pid]["tr"])}</b><span>{e(not_)}</span></span></a>'
                      for pid, not_ in _BASLA if pid in byId)
home = f'''
<header class="top">
  <div class="brand">
    <span class="eyebrow">Şifalı ve ritüel bitkiler</span>
    <h1 class="wordmark">Bitki <em>Tabanı</em></h1>
    <p class="lede">{LEDE}</p>
    <div class="takip-not"><div class="sosyal" aria-label="Sosyal medya">{"".join(f'<a href="{u}" title="{l}" aria-label="Bitki Tabanı {l}" rel="noopener" target="_blank">{_icon(n, l)}</a>' for n, l, u in SOSYAL)}</div></div>
    <form class="hsearch" id="ara" action="/katalog/" method="get" role="search" autocomplete="off">
      <input id="hq" name="q" type="search" placeholder="Bitki ara ya da derdini yaz: kantaron, ardıç, uyku tutmuyor…" aria-label="Bitki ara" aria-controls="hqList" aria-autocomplete="list">
      <button type="submit" class="cta">Ara</button>
      <ul id="hqList" class="hq-list" role="listbox" hidden></ul>
    </form>
    <p class="hbul">Ne arayacağını bilmiyor musun? <a href="/bitki-bul/">Üç soruda sana uygun bitkiyi bul →</a></p>
    <script id="hqData" type="application/json">{json.dumps([[p['id'], p['tr'], short_la(p), p['diger']] for p in P], ensure_ascii=False).replace('</', '<\\/')}</script>
  </div>
  <div class="todaybox"><a class="today" id="today" href="/{today_p["id"]}/" data-pool="{e(json.dumps([[p["id"], p["tr"], sade_la(p), 1 if p["id"] in IMG else 0] for p in pool], ensure_ascii=False))}"><img id="todayImg" class="today-ph" src="/img/{today_p["id"]}-500.jpg" alt="" width="500" height="667" decoding="async"{'' if today_p["id"] in IMG else ' hidden'}><span class="today-t"><span class="eyebrow">Bugünün bitkisi</span><b id="todayName">{e(today_p["tr"])}</b><i id="todayLatin">{e(sade_la(today_p))}</i></span></a><a class="cta small" href="/gunun-bitkisi/">Geçmiş günlerin bitkileri →</a><p class="streak" id="streak" hidden></p></div>
</header>
<a class="cagri" href="/eczaci-cagrisi/"><span class="cagri-t">{UI.ECZACI_BASLIK}</span><span class="cagri-d">Güvenlik, etkileşim ve kontrendikasyon bölümlerini mesleki gözle değerlendirecek beş eczacıyı davet ediyoruz. Son başvuru 31 Ocak 2027.</span><span class="cagri-c">Ayrıntılar →</span></a>
{takvim_band()}
<section class="pillars">
  <a class="pillar" href="/katalog/"><span class="eyebrow">Bitkiler</span><b>{len(P)} bitki, {len(REG_DOLU)} bölge</b><span>Anadolu’dan Amazon’a, fotoğrafı, çizimi ve kaynaklarıyla her bitki.</span></a>
  <div class="pchips">{"".join(f'<a class="chip" href="/katalog/?bolge={k}">{dot(k)} {e(v["ad"])}</a>' for k, v in REG_DOLU.items())}<a class="chip" href="/toplama-takvimi/">Doğada bu ay →</a></div>
  <a class="pillar" href="/rehber/"><span class="eyebrow">Şifa</span><b>Hangi derde hangi bitki?</b><span>Kanıtı en güçlü olandan başlayarak; güvenlik ve ilaç etkileşimiyle.</span></a>
  <div class="pchips">{"".join(f'<a class="chip" href="/rehber/{k["slug"]}/">{e(k["kisa"])}</a>' for k in [k for k in KONULAR if not k.get("blog") and sum(1 for pid, _ in k["bitkiler"] if pid in byId) >= 2][:6])}<a class="chip" href="/bitki-bul/">Üç soruda bul →</a></div>
  <a class="pillar" href="/kultur/"><span class="eyebrow">Kültür ve ritüel</span><b>Bitkiler yalnızca ilaç değildir</b><span>Şamanizm, animizm, semboller, kutsal ağaçlar ve ritüel takvimi.</span></a>
  <div class="pchips"><a class="chip" href="/kavram/">Kavramlar</a><a class="chip" href="/semboller/">Semboller</a><a class="chip" href="/kopruler/">Kültür köprüleri</a><a class="chip" href="/blog/">Blog</a><a class="chip" href="/takvim/">Takvim</a></div>
</section>
<section class="sec"><h2>Kültür köprüleri</h2>
<p class="sec-intro genis">Anadolu ile Amazon ve And’larda aynı işi gören bitkiler, aynı molekülün iki ayrı ritüelde karşımıza çıkışı: bir bitkinin tek bir kültüre ait olmadığı yerler.</p>
<figure class="mapwrap mini harita-ana" id="kopru-harita">{bridge_map()}<div class="hk-ipucu" hidden></div><script type="application/json" id="kopru-veri">{_KOPRU_VERI}</script><figcaption>Haritadaki her yay bir köprü; üzerine gel ya da numarasına dokun, ya da <a href="/kopruler/">{len(BR)} köprünün hepsini gör →</a></figcaption></figure></section>
<section class="sec"><h2>Türkiye’de nerede ne derleniyor</h2>
<p class="sec-intro genis">Türkiye’de yapılmış hakemli bilimsel saha çalışmalarında kayda geçen bitkileri il il gösteriyor. Yeşil renkli illerde kayıt var; bir ile tıklayınca o ilde derlenen bitkiler açılır. Bilgi veren kişilerin ve köylerin adları yer almaz.</p>
<figure class="trmap-w mini harita-ana">{tr_haritasi()}<figcaption>Renkli bir ile tıkla ya da <a href="/yoreler/">{len(YORE_IL)} ilin ve {len(_YC)} saha çalışmasının tamamına bak →</a></figcaption></figure></section>
<section class="sec"><h2>Semboller</h2>
<p class="sec-intro genis">Kilim motiflerinden Shipibo kené desenlerine: her motifin anlamı kaynağıyla yazılı, çizimleri açık lisanslı. {len(MOTIFLER)} sembol.</p>
<div class="motif-mini ana">{_motif_html}</div>
<p><a class="cta" href="/semboller/">Bütün semboller →</a></p></section>
<section class="sec"><h2>Nereden başlamalı?</h2>
<p class="sec-intro genis">Kataloğun tamamı {len(P)} bitki; ilk kez bakıyorsan aşağıdaki beşi iyi bir başlangıç. Her biri sitenin ne yaptığını başka bir yönüyle gösteriyor: bildiğin bir çayın arkasındaki kanıtı okumak, bir bitkinin riskini tartmak, kültürdeki yerini görmek.</p>
<div class="startcards">{_basla_html}</div></section>
'''
ldsite = {"@context":"https://schema.org","@type":"WebSite","name":"Bitki Tabanı","url":BASE+"/","inLanguage":"tr","description":"Şifalı ve ritüel bitkiler: kaynaklı, Türkçe bitki veritabanı."}
# Ana sayfa en sonda yazılıyor (bkz. 'Son hikâyeler'): hikâye kartları ancak orada hazır.


# ---------- /yeni/: her gün eklenen bitkiler ----------
nl = ''.join(f'<li><span class="mono-d">{tr_date(YENI[i])}</span><a href="/{i}/">{e(byId[i]["tr"])}</a> <i class="latin">{e(short_la(byId[i]))}</i></li>' for i in NEWEST)
yn = f"""
<nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><span>Yeni eklenenler</span></nav>
<header class="page-head"><span class="eyebrow">Her gün yeni bir bitki</span><h1>Yeni eklenenler</h1><p>Bitki Tabanı her gece yarısı bir kayıt büyüyor. Her yeni bitki öteki kayıtlar gibi geleneksel kullanım, bilimsel kanıt, güvenlik notu ve kaynaklarla gelir. Şu an katalogda {len(P)} bitki var.</p></header>
{teaser()}
{('<div class="grid">' + ''.join(card(byId[i]) for i in NEWEST[:12]) + '</div>') if NEWEST else '<p>İlk yeni bitki bu gece geliyor.</p>'}

"""
write('/yeni/', page(f'Yeni eklenen bitkiler | Bitki Tabanı', f'Bitki Tabanı’na her gün yeni bir şifalı ya da ritüel bitki ekleniyor. Son eklenenler ve tarihleri.', '/yeni/', yn, 'yeni', image=(f'{BASE}/img/{NEWEST[0]}-960.jpg' if NEWEST and NEWEST[0] in IMG else None)))
from email.utils import format_datetime as _fd
_it = ''
for i in NEWEST[:30]:
    q = byId[i]; d = YENI[i]; dt = datetime.datetime(d.year, d.month, d.day, 0, 5, tzinfo=datetime.timezone(datetime.timedelta(hours=3)))
    _it += f'<item><title>Yeni bitki: {e(q["tr"])} ({e(short_la(q))})</title><link>{BASE}/{i}/</link><guid>{BASE}/{i}/</guid><pubDate>{_fd(dt)}</pubDate><description>{e(q["ilginc"])} {e(q["kul"][0][1])}</description></item>'
open(os.path.join(OUT, 'yeni', 'rss.xml'), 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Bitki Tabanı: yeni eklenen bitkiler</title><link>{BASE}/yeni/</link><description>Her gün kataloğa eklenen yeni bitki.</description><language>tr</language>{_it}</channel></rss>')

# ---------- günün bitkisi arşivi ----------
days = [LOCAL_DAY - datetime.timedelta(days=n) for n in range(14)]
tp = today_p
past = ''.join(f'<li><span class="mono-d">{tr_date(d)}</span><a href="/{day_pick(d)["id"]}/">{e(day_pick(d)["tr"])}</a> <i class="latin">{e(short_la(day_pick(d)))}</i></li>' for d in days[1:])
gb = f'''
<nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><span>Günün bitkisi</span></nav>
<header class="page-head"><span class="eyebrow">{tr_date(LOCAL_DAY)}</span><h1>Günün bitkisi: {e(tp["tr"])}</h1><p>Her gün katalogdan bir bitki öne çıkıyor. Ölümcül zehirli ya da yüksek riskli bitkiler bu döngüye alınmaz.</p></header>
<div class="gun-ust"><div class="grid sim">{card(tp)}</div>
<section class="sec"><h2>Bugün okumak için</h2><p>{e(tp["kul"][0][1])}</p><p class="fact">{e(tp["ilginc"])}</p><p><a class="cta" href="/{tp["id"]}/">{e(tp["tr"])} sayfasının tamamı →</a></p></section></div>
<section class="sec"><h2>Son iki hafta</h2><ul class="daylist">{past}</ul></section>
'''
write('/gunun-bitkisi/', page(f'Günün bitkisi: {tp["tr"]} | Bitki Tabanı', f'Bugünün bitkisi {tp["tr"]} ({short_la(tp)}) ve son iki haftanın bitkileri.', '/gunun-bitkisi/', gb, '', narrow=True,
      image=(f'{BASE}/img/{tp["id"]}-960.jpg' if tp['id'] in IMG else None)))

# ---------- RSS ----------
from email.utils import format_datetime
items = ''
for d in days:
    q = day_pick(d); dt = datetime.datetime(d.year, d.month, d.day, 0, 5, tzinfo=datetime.timezone(datetime.timedelta(hours=3)))
    items += f'<item><title>{e(tr_date(d))}: {e(q["tr"])} ({e(short_la(q))})</title><link>{BASE}/{q["id"]}/</link><guid isPermaLink="false">{BASE}/gunun-bitkisi/#{d.isoformat()}</guid><pubDate>{format_datetime(dt)}</pubDate><description>{e(q["kul"][0][1])} {e(q["ilginc"])}</description></item>'
os.makedirs(os.path.join(OUT, 'gunun-bitkisi'), exist_ok=True)
open(os.path.join(OUT, 'gunun-bitkisi', 'rss.xml'), 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Bitki Tabanı: günün bitkisi</title><link>{BASE}/gunun-bitkisi/</link><description>Her gün bir şifalı ya da ritüel bitkisi.</description><language>tr</language>{items}</channel></rss>')

# ---------- günün bilmecesi ----------
def mask(txt, p):
    words = set()
    for src in [p['tr'], p['diger'], p['la'].split()[0]]:
        for w in _re.split(r'[\s,;/()]+', src):
            w = w.strip('.’\'"')
            if len(w) >= 3 and w.lower() not in ('ve', 'otu', 'ağacı', 'kökü', 'çiçeği', 'yaprağı', 'tohumu'): words.add(w)
    for w in sorted(words, key=len, reverse=True):
        txt = _re.sub(r'(?i)\b' + _re.escape(w) + r'\w*', '＿＿＿', txt)
        txt = _re.sub(r'\b' + _re.escape(w.replace('i', 'İ').replace('ı', 'I').upper()[:1] + w[1:]) + r'\w*', '＿＿＿', txt)
    return txt
gp = []
for q in P:
    c = [['Bölge ve kullanım', ', '.join(REG[r]['ad'] for r in q['bolge']) + ' · ' + ', '.join(KAT[k] for k in q['kat'])],
         ['Kullanılan kısım', q['kisim']],
         ['Familya', q['fam'] + (f' ({FAM_TR[q["fam"]]})' if q['fam'] in FAM_TR else '')],
         ['Geleneksel kullanım', mask(q['kul'][0][0] + ': ' + q['kul'][0][1], q)],
         ['İlginç bilgi', mask(q['ilginc'], q)]]
    if q['id'] in IMG: c.append(['img', f'/img/{q["id"]}-500.jpg'])
    gp.append({'id': q['id'], 'tr': q['tr'], 'la': short_la(q), 'fam': q['fam'], 'bolge': q['bolge'], 'c': c})
opts = ''.join(f'<option value="{e(q["tr"])}">' for q in sorted(P, key=lambda q: q['tr']))
oy = f'''
<nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><span>Günün bilmecesi</span></nav>
<header class="page-head"><span class="eyebrow">Her gün yeni bir bitki</span><h1>Günün bilmecesi</h1><p>Katalogdaki {len(P)} bitkiden biri saklı. İlk ipucuyla tahmin et; her yanlış tahminde yeni bir ipucu açılır. Altı hakkın var. Sarı kare, tahminin bölge ya da familya olarak yakın olduğunu gösterir.</p></header>
<div id="game">
<div class="gprog" id="gprog" aria-live="polite"></div>
<ol class="clues" id="clues"><li class="clue"><p>Bilmece yükleniyor… JavaScript kapalıysa <a href="/gunun-bitkisi/">günün bitkisine</a> bakabilirsin.</p></li></ol>
<form id="guessForm" class="guess" autocomplete="off"><label for="guessInput" class="eyebrow">Tahminin</label><div class="row"><input id="guessInput" list="plantNames" placeholder="Bitki adı yaz, listeden seç" required><button type="submit" class="learn">Tahmin et</button></div><p class="muted-s"><span id="left"></span> <span id="gameMsg" role="status"></span></p><datalist id="plantNames">{opts}</datalist></form>
<ul class="guesses" id="guesses"></ul>
<div class="gameend" id="gameEnd" hidden></div>
</div>
<p class="muted-s">Tahminlerin ve serin yalnızca bu tarayıcıda saklanır.</p>
<script type="application/json" id="gameData">{json.dumps({"p": gp, "ay": AYLAR}, ensure_ascii=False)}</script>'''
pass   # bilmece sayfası kaldırıldı (/oyun/ → / yönlenir)

# ---------- hesap ve gizlilik ----------
hz = f'''
<header class="page-head"><span class="eyebrow">Hesap</span><h1>İlerlemeni sakla</h1><p>Google hesabınla giriş yaparsan öğrendiğin bitkiler, serin ve bilmece sonuçların hesabında saklanır; telefonda da bilgisayarda da aynısını görürsün. Giriş yapmadan da her şey çalışır, yalnızca bu tarayıcıda kalır.</p></header>
<div id="acct" data-client="{e(GOOGLE_CLIENT_ID)}">
<div class="stats"><span>Öğrendiklerim <strong id="stLearned">0</strong></span><span>Seri <strong id="stStreak">0</strong> gün</span><span>Bilmece <strong id="stGames">0</strong> gün</span></div>
<section class="sec" id="acctOut"><h2>Giriş</h2>{'<div id="gbtn"></div>' if GOOGLE_CLIENT_ID else '<p>Google ile giriş çok yakında açılacak.</p>'}<p class="muted-s">Yalnızca Google hesap kimlik numaran saklanır; e-postan, adın ve fotoğrafın saklanmaz. Ayrıntılar <a href="/gizlilik/">gizlilik</a> sayfasında.</p></section>
<section class="sec" id="acctIn" hidden><h2>Giriş yapıldı</h2><p>İlerlemen bu hesapla eşitleniyor.</p><p class="btnrow"><button type="button" class="learn" id="logout">Çıkış yap</button> <button type="button" class="learn danger" id="del">Hesabımdaki veriyi sil</button></p></section>
<p class="muted-s" id="acctMsg" role="status"></p>
</div>'''
write('/hesap/', page('Hesap | Bitki Tabanı', 'Google ile giriş yaparak öğrendiğin bitkileri, serini ve bilmece sonuçlarını bütün cihazlarında sakla.', '/hesap/', hz, 'acct', '<script src="/assets/hesap.js" defer></script>', narrow=True,
      extra='<meta name="robots" content="noindex, follow">'))
gz = '''
<header class="page-head"><span class="eyebrow">Gizlilik</span><h1>Hangi bilgileri saklıyorum?</h1><p>Kısaca: çok az. Bitki Tabanı reklam göstermez, seni siteler arasında izlemez ve kimseye veri satmaz.</p></header>
<section class="sec"><h2>Ziyaret sayıları</h2><p>Kaç kişinin hangi sayfayı okuduğunu görmek için Cloudflare Web Analytics ve Google Analytics kullanıyorum. Cloudflare Web Analytics çerez yazmaz ve yalnızca toplu sayılar tutar.</p><p>Google Analytics, ziyaretleri ayırt etmek için tarayıcına çerez yazar ve hangi sayfaları açtığın, siteye nereden geldiğin, cihaz türün ve yaklaşık konumun (ülke, şehir) gibi bilgileri Google’a gönderir. Bu bilgileri yalnızca toplu raporlar olarak görürüz; seni kişi olarak tanımlamak için kullanmam. Google’ın verileri nasıl işlediği için <a href="https://policies.google.com/technologies/partner-sites?hl=tr" rel="noopener">Google’ın açıklamasına</a> bakabilirsin. İstemezsen tarayıcının çerez ayarlarından ya da Google’ın <a href="https://tools.google.com/dlpage/gaoptout?hl=tr" rel="noopener">devre dışı bırakma eklentisiyle</a> engelleyebilirsin.</p></section>
<section class="sec"><h2>Arama kutusu</h2><p>Sitedeki arama kutularına yazılan sorguların metni ve kaç kez arandığı, ay ay sayılarak saklanır; böylece aranıp bulunamayan bitkileri görüp kataloğa ekleyebiliyoruz. Bu kayıtta kim aradığı, IP adresi ya da tarih tutulmaz; e-posta adresi, telefon numarası gibi görünen sorgular hiç kaydedilmez. Kayıtlar üç ay sonra silinir.</p></section>
<section class="sec"><h2>Giriş yapmazsan</h2><p>Öğrendiğin bitkiler, serin ve bilmece tahminlerin yalnızca kendi tarayıcının hafızasında (localStorage) durur. Bize hiçbir şey gelmez. Tarayıcı verilerini silersen bunlar da silinir.</p></section>
<section class="sec"><h2>Google ile giriş yaparsan</h2><p>Google bize senin adına bir kimlik belgesi gönderir. Bunun içinden yalnızca Google hesap kimlik numaranı (rastgele görünen bir sayı) saklarız. E-posta adresin, adın ve profil fotoğrafın saklanmaz.</p><p>Bu numarayla birlikte şunları saklarız: öğrendim olarak işaretlediğin bitkiler, serinin günleri ve bilmece tahminlerin. Oturumunu hatırlamak için tarayıcına yalnızca bu iş için kullanılan, 180 gün geçerli bir çerez yazılır.</p><p>Veriler Cloudflare’in sunucularında tutulur. Google ile girişte Google’ın kendi <a href="https://policies.google.com/privacy?hl=tr" rel="noopener">gizlilik politikası</a> geçerlidir.</p></section>
<section class="sec" id="bulten"><h2>Bülten</h2><p>Bültene kaydolursan yalnızca e-posta adresin, kayıt ve onay tarihi, kaydolduğun sayfa ve isteğe bağlı duyuru tercihin saklanır. Kayıt çift onaylıdır: gelen e-postadaki bağlantıya tıklamadıkça listeye eklenmezsin; onaylanmayan adresler 7 gün sonra silinir. E-postalar Resend aracılığıyla gönderilir. Her e-postadaki “Bültenden çık” bağlantısı adresini listeden hemen ve tamamen siler. Adresin kimseyle paylaşılmaz, satılmaz ve reklam için kullanılmaz. Duyuru kutusunu işaretlediysen, bülten dışında atölye, doğa yürüyüşü ya da gezi gibi Bitki Tabanı etkinliklerinin duyurularını da alırsın.</p></section>
<section class="sec"><h2>Silme</h2><p><a href="/hesap/">Hesap</a> sayfasındaki “Hesabımdaki veriyi sil” düğmesi saklanan bütün ilerlemeni hemen siler. Google hesabından da Bitki Tabanı’nın erişimini dilediğin zaman kaldırabilirsin.</p></section>
<section class="sec"><h2>Haklarına dair</h2><p>6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında verilerin hakkında bilgi isteme, düzeltme ve silme hakların vardır. Yukarıdaki silme düğmesi bu hakkı tek tıkla kullanmanı sağlar.</p></section>
'''
write('/gizlilik/', page('Gizlilik | Bitki Tabanı', 'Bitki Tabanı hangi bilgileri saklar: giriş yapmazsan hiçbirini; Google ile girişte yalnızca hesap kimlik numaranı ve ilerlemeni.', '/gizlilik/', gz, '', narrow=True))

# ---------- yöntem ----------
GZ_HTML = (f'<section class="sec" id="gozden"><h2>Uzman gözden geçirmesi</h2><p><b>{e(GZ_KISI["ad"])}</b>, {e(GZ_KISI.get("unvan", "Eczacı"))}. {e(GZ_KISI.get("aciklama", ""))}</p><p>Gözden geçirilen sayfalarda güvenlik notları, ilaç etkileşimleri ve kullanım bilgileri bir eczacı tarafından kontrol edilmiştir; kontrol tarihi her sayfanın altında yazar. Şu ana kadar {len(GZ)} bitki sayfası gözden geçirildi.</p></section>') if GZ_KISI else ''
yt = """
<header class="page-head"><span class="eyebrow">Yöntem, kaynaklar ve veri</span><h1>Kayıtları nasıl hazırlıyorum?</h1><p>Bitki Tabanı bağımsız, ticari olmayan bir projedir. Her kayıt aynı kurallarla hazırlanır; bu sayfa o kuralları açıkça yazar ki neye ne kadar güvenebileceğini bil. Aşağıda ayrıca içeriğin <a href="#lisans">lisansı</a>, <a href="#atif">nasıl atıf verileceği</a> ve <a href="#veri-seti">indirilebilir veri seti</a> var.</p></header>
<section class="sec" id="hazirlayan"><h2>Kim hazırlıyor</h2><p>""" + BIO + """</p><p>""" + SOCIAL + """</p><p>Bitki Tabanı’ndaki her kayıt onun tarafından hazırlanır ve aşağıdaki kurallarla kaynaklara dayandırılır.</p></section>
<section class="sec"><h2>Hangi kaynakları kullanıyorum</h2><ol class="srclist">
<li><b>Resmî bitkisel ilaç değerlendirmeleri:</b> Avrupa İlaç Ajansı Bitkisel Ürünler Komitesi (EMA/HMPC) monografları ve ABD Ulusal Tamamlayıcı ve Bütünleştirici Sağlık Merkezi (NCCIH) özetleri.</li>
<li><b>Sistematik derlemeler ve klinik çalışmalar:</b> Cochrane derlemeleri ve PubMed’de dizinlenen hakemli dergiler.</li>
<li><b>Bitki adı ve sınıflandırma:</b> Kew Kraliyet Botanik Bahçeleri’nin Plants of the World Online (POWO) veri tabanı.</li>
<li><b>Koruma ve ticaret:</b> IUCN Kırmızı Liste ve CITES.</li>
<li><b>Yasal durum:</b> resmî mevzuat ve BM Uyuşturucu ve Suç Ofisi (UNODC) yayınları.</li>
<li><b>Geleneksel kullanım:</b> etnobotanik saha çalışmaları ve akademik kitaplar; Anadolu için Turhan Baytop’un <i>Türkiye’de Bitkiler ile Tedavi</i> kitabı temel başvuru kaynağıdır.</li>
</ol><p>Vikipedi, haber siteleri, aktar ve takviye satıcılarının sayfaları kaynak olarak kullanılmaz.</p></section>
<section class="sec"><h2>Kanıt düzeyleri</h2><dl class="meta wide">
<div><dt>Klinik</dt><dd>Kontrollü insan çalışmaları ya da resmî olarak onaylanmış bir ilaç kullanımı var.</dd></div>
<div><dt>Sınırlı</dt><dd>Küçük ya da az sayıda insan çalışması var; sonuçlar umut verici ama kesin değil.</dd></div>
<div><dt>Geleneksel</dt><dd>Kullanım kültürel olarak belgelenmiş, ama insan çalışması yok ya da çok az. Bu, bitkinin işe yaramadığı anlamına gelmez; yalnızca bilimin henüz bilmediğini söyler.</dd></div>
</dl></section>
<section class="sec"><h2>Güvenlik etiketleri</h2><dl class="meta wide">
""" + ''.join(f'<div><dt>{GUV[_k]}</dt><dd>{GUV_TANIM[_k]}</dd></div>'
                    for _k in ('dusuk', 'orta', 'yuksek')) + """
</dl><p>Yasal durum, güvenlik etiketinden ayrı gösterilir: bir bitki yasak olmadan zehirli, zehirli olmadan yasak olabilir.</p></section>
<section class="sec"><h2>Geleneksel bilgiye yaklaşım</h2><p>Geleneksel kullanımlar, onları yaşatan toplulukların adıyla ve bağlamıyla anlatılır; “Amazon yerlileri” gibi genellemeler yerine Shipibo, Huichol gibi somut adlar kullanılır. Kutsal ve törensel kullanımlar bir tavsiye olarak değil, kültürel bir kayıt olarak yazılır.</p></section>
""" + GZ_HTML + """<section class="sec"><h2>Nasıl doğrulanıyor</h2><p>Her kayıt bir kişi tarafından hazırlanır""" + ('' if GZ_KISI else '; şu an bağımsız bir uzman ya da eczacı kayıtları gözden geçirmiyor') + """. Bu yüzden her iddia, sayfanın altında listelenen kaynağa bağlanır ve okuyan herkes onu kendisi kontrol edebilir. Tıbbi bilgiler resmî değerlendirmelerden (EMA, NCCIH) ve sistematik derlemelerden alınır; kaynağı olmayan sağlık iddiası yazılmaz. Bir eczacı ya da farmakognozi uzmanı gözden geçirmeye katılırsa adı bu sayfada ve ilgili kayıtlarda belirtilecek.</p></section>
<section class="sec" id="yapay-zeka"><h2>Yapay zekâ ve otomasyon</h2><p>Sitenin yazılımı, kaynak taramaları ve metin taslaklarının bir kısmı yapay zekâ yardımıyla (Anthropic’in Claude modeli) hazırlanıyor. Görseller Wikimedia Commons’tan kurallara göre otomatik seçiliyor; sosyal medya paylaşımları, sesli videolar ve “derdini yaz” anlam araması da otomatik çalışıyor.</p><p>Yapay zekâ kaynak yerine geçmez: her sağlık bilgisi bağlantısı verilen bir kaynağa dayanır, kanıt ve güvenlik etiketleri yukarıdaki kurallarla belirlenir ve içeriğin sorumluluğu Edanaz Tınmazlar’dadır. Otomatik süreçlerde gözden kaçan bir hata görürsen aşağıdaki adrese yaz; düzeltilir.</p></section>
<section class="sec"><h2>Güncelleme ve düzeltme</h2><p>Her sayfanın altında son gözden geçirme tarihi yazar. Bir hata görürsen ya da yöresel bir kullanım biliyorsan <a href="mailto:iletisim@bitkitabani.com">iletisim@bitkitabani.com</a> adresine yaz; düzeltmeler kaynağıyla birlikte kontrol edilip eklenir.</p></section>
<section class="sec"><h2>Bağımsızlık</h2><p>Bitki Tabanı ürün satmaz, reklam almaz, satış ortaklığı (affiliate) bağlantısı kullanmaz ve hiçbir şirketten destek almaz.</p></section>
""" + LISANS + VERI
write('/yontem/', page('Yöntem, kaynaklar, lisans ve veri seti | Bitki Tabanı',
      'Bitki Tabanı hangi kaynakları kullanır, kanıt düzeylerini ve güvenlik etiketlerini nasıl belirler; içerik hangi lisansla kullanılabilir, nasıl atıf verilir ve veri seti nereden indirilir.',
      '/yontem/', yt, 'yontem', narrow=True,
      extra=f'<script type="application/ld+json">{json.dumps(ld_veri, ensure_ascii=False)}</script>'))

# ---------- rehberler: derde göre, hamilelik, ilaç etkileşimi, tarifler, karşılaştırmalar ----------
GUIDE_URLS = []
KAN_SIRA = {'klinik': 0, 'sinirli': 1, 'geleneksel': 2, 'yok': 3}
DISCL = '<aside class="disclaimer" role="note"><b>Tıbbi tavsiye değildir.</b> Bu sayfa katalogdaki kayıtları bir araya getirir ve bilimsel bilgiyi özetler; teşhis ya da tedavi önerisi değildir. Bir bitkiyi kullanmadan önce, özellikle ilaç kullanıyorsan, hamileysen, emziriyorsan ya da bir hastalığın varsa hekimine veya eczacına danış. Zehirlenme şüphesinde Ulusal Zehir Danışma Merkezi’ni (UZEM) <b>114</b> numaradan ara.</aside>'
UPD = f'<p class="updated">Son gözden geçirme: <time datetime="{CONTENT_DATE}">{DATE_TXT}</time></p>'
def crumbs(*xs):
    out = '<a href="/">Ana sayfa</a>'
    for i, (u, t) in enumerate(xs):
        out += '<span>/</span>' + (f'<a href="{u}">{e(t)}</a>' if i < len(xs) - 1 else f'<span>{e(t)}</span>')
    return f'<nav class="crumbs" aria-label="Konum">{out}</nav>'
def crumb_ld(*xs):
    items = [("/", "Ana sayfa")] + list(xs)
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"item":BASE+u} for i, (u, t) in enumerate(items)]}
def lds(*xs): return ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in xs)
def rb_item(p, note):
    thumb = f'<img src="/img/{p["id"]}-500.jpg" alt="" width="96" height="128" loading="lazy" decoding="async">' if p['id'] in IMG else '<span class="rb-ph"></span>'
    return f'''<article class="rb-item" id="{p["id"]}"><a class="rb-img" href="/{p["id"]}/" tabindex="-1" aria-hidden="true">{thumb}</a><div class="rb-txt"><h3><a href="/{p["id"]}/">{e(p["tr"])}</a> <i class="latin">{e(short_la(p))}</i></h3>
<p class="rb-meta"><span class="ev">{pips(p["kanit"])} Kanıt: {kan_txt(p)}</span> <span class="sf {p["guv"]}">{GUV[p["guv"]]}</span></p><p>{e(note)}</p><p class="rb-more"><a href="/{p["id"]}/">{e(p["tr"])}: güvenlik notu, etkileşimler ve kaynaklar →</a></p></div></article>'''
def gimage(ids):
    for i in ids:
        if i in IMG: return f'{BASE}/img/{i}-960.jpg'
    return None

_K_HAZIR = [k for k in KONULAR if sum(1 for pid, _ in k['bitkiler'] if pid in byId) >= 2]
LIVE_K = [k for k in _K_HAZIR if not k.get('blog')]      # "derde göre" rehber listelerinde görünenler
BLOG_K = [k for k in _K_HAZIR if k.get('blog')]          # rehber değil: blogun altında duran uzun yazılar
LIVE_T = [t for t in TARIFLER if t['bitki'] in byId]

# Adım başlıkları (schema.org HowToStep.name). Elle yazıldı, bkz veri/adim_adlari.tsv.
ADIM_AD = {}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'veri', 'adim_adlari.tsv'), encoding='utf-8') as _f:
    for _s in _f:
        if _s.startswith('#') or '\t' not in _s: continue
        _ad, _metin = _s.rstrip('\n').split('\t', 1)
        ADIM_AD[_metin] = _ad
LIVE_C = [c for c in KARS if c['a'] in byId and c['b'] in byId]
# 23 Kasım (Eda): bitkilerinden biri henüz kuyrukta olan karşılaştırmalar da yayında; o bitkinin adı
# yayımlandığı gün kendiliğinden bağlantıya dönüşür (site her gün yeniden derleniyor).
_QBY = {q['id']: q for q in KUYRUK_LEFT}
PEND_C = [c for c in KARS if c not in LIVE_C and all(x in byId or x in _QBY for x in (c['a'], c['b']))]
ALL_C = LIVE_C + PEND_C
def takvim_tabs(cur): return '<nav class="tabs" aria-label="Takvim">' + ''.join(f'<a href="{h}"' + (' aria-current="page"' if k == cur else '') + f'>{l}</a>' for h, l, k in [('/takvim/', 'Ritüeller', 'r'), ('/toplama-takvimi/', 'Doğada bu ay', 'd')]) + '</nav>'
def other_guides(cur):
    return '<ul class="otherlist">' + ''.join(f'<li><a href="/rehber/{k["slug"]}/">{e(k["kisa"])}</a></li>' for k in LIVE_K if k['slug'] != cur) + '<li><a href="/rehber/hamilelik-emzirme/">Hamilelik ve emzirme</a></li><li><a href="/rehber/ilac-etkilesimi/">İlaç etkileşimi</a></li></ul>'

# --- derde göre rehberler (blog=True olanlar aynı şablonla, ama blogun altında) ---
for k in LIVE_K + BLOG_K:
    _ust = ('/blog/', 'Blog') if k.get('blog') else ('/rehber/', 'Rehberler')
    ps = sorted([(byId[pid], n) for pid, n in k['bitkiler'] if pid in byId], key=lambda x: KAN_SIRA[x[0]['kanit']])
    ids = [p['id'] for p, _ in ps]
    trs = [t for t in LIVE_T if t['bitki'] in ids]
    cms = [c for c in LIVE_C if c['a'] in ids and c['b'] in ids]
    extra_links = ''
    if trs: extra_links += '<section class="sec"><h2>Nasıl hazırlanır?</h2><ul class="otherlist">' + ''.join(f'<li><a href="/tarif/{t["slug"]}/">{e(t["ad"])}</a></li>' for t in trs) + '</ul></section>'
    if cms: extra_links += '<section class="sec"><h2>Karşılaştır</h2><ul class="otherlist">' + ''.join(f'<li><a href="/karsilastirma/{c["a"]}-ve-{c["b"]}/">{e(c["baslik"])}</a></li>' for c in cms) + '</ul></section>'
    path = f'/rehber/{k["slug"]}/'
    _kn = k['kisa']; _ad = [p['tr'] for p, _ in ps]
    _guclu = [p['tr'] for p, _ in ps if p['kanit'] in ('klinik', 'sinirli')]
    _etk = [p['tr'] for p, _ in ps if p['id'] in ETK]
    _risk = [p['tr'] for p, _ in ps if p['guv'] in ('dikkat', 'yuksek')]
    _sss = [(f'{_kn} için hangi bitkiler kullanılır?', f'Bu rehberde {len(_ad)} bitki var: {", ".join(_ad)}.' + (f' Bilimsel çalışması olanlar (kanıt düzeyi klinik ya da sınırlı): {", ".join(_guclu)}.' if _guclu else ' Hiçbirinin güçlü bilimsel kanıtı yok; kullanımları geleneğe dayanıyor.')),
            ('Bu bitkileri ilaçla birlikte kullanabilir miyim?', (f'{", ".join(_etk)} için bilinen ilaç etkileşimleri var; ayrıntılar her bitkinin sayfasında. ' if _etk else 'Bu rehberdeki bitkiler için kayıtlarımızda önemli bir ilaç etkileşimi yok. ') + 'Düzenli ilaç kullanıyorsan bitkisel bir ürüne başlamadan önce eczacına ya da hekimine danış.'),
            ('Hamilelikte ve emzirirken kullanılabilir mi?', (f'Güvenlik etiketi “dikkat” ya da “yüksek risk” olanlar: {", ".join(_risk)}. ' if _risk else '') + 'Hamilelikte ve emzirirken bitkisel ürünlere hekime danışmadan başlama. Ayrıntılı liste Hamilelik ve emzirme rehberinde.')]
    _sss_html = f'<section class="sec"><h2>{UI.SSS}</h2><div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in _sss) + '</div></section>'

    body = f'''{crumbs(_ust, (path, k['kisa']))}
<article class="sheet">
<header class="page-head"><span class="eyebrow">{'Yazı' if k.get('blog') else 'Derde göre rehber'} · {len(ps)} bitki</span><h1>{e(k["baslik"])}</h1><p>{e(k["giris"])}</p></header>
{sharebar(k['baslik'], path)}
<section class="kisaca"><h2>Kısaca</h2><p>{e(k["ozet"])}</p></section>
<section class="sec"><h2>Bitkiler, kanıtı en güçlü olandan başlayarak</h2><div class="rb-list">{"".join(rb_item(p, n) for p, n in ps)}</div></section>
<aside class="warnbox" role="note"><b>Ne zaman hekime gitmeli?</b> {e(k["uyari"])}</aside>
{"".join(f'<section class="sec"><h2>{e(h)}</h2>' + "".join(f'<p>{e(x)}</p>' for x in ps_) + '</section>' for h, ps_ in k.get('ek', []))}
{(f'<section class="sec"><h2>{UI.KAYNAKLAR}</h2><ol class="refs">' + "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa(u, t))}</a></li>' for t, u in k['kaynaklar']) + '</ol></section>') if k.get('kaynaklar') else ''}
{extra_links}
{_sss_html}
{abone('rehber:' + k['slug'])}
{DISCL}
<p class="updated">Hazırlayan: <a href="/yontem/#hazirlayan">Edanaz Tınmazlar</a> · Son gözden geçirme: <time datetime="{CONTENT_DATE}">{DATE_TXT}</time></p>
<section class="sec"><h2>{'Rehberler' if k.get('blog') else 'Diğer rehberler'}</h2>{other_guides(k["slug"])}</section>
</article>'''
    ld = [{"@context":"https://schema.org","@type":"Article","headline":k['baslik'],"description":k['aciklama'],"inLanguage":"tr","url":BASE+path,"author":AUTHOR,"dateModified":CONTENT_DATE,
           "isPartOf":{"@type":"WebSite","name":"Bitki Tabanı","url":BASE+"/"},"image":[f'{BASE}/img/{i}-960.jpg' for i in ids if i in IMG][:3]},
          {"@context":"https://schema.org","@type":"ItemList","name":k['baslik'],"itemListElement":[{"@type":"ListItem","position":i+1,"url":f'{BASE}/{p["id"]}/',"name":p['tr']} for i, (p, _) in enumerate(ps)]},
          crumb_ld(_ust, (path, k['kisa'])),
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in _sss]}]
    write(path, page(f'{k["baslik"]} | Bitki Tabanı', k['aciklama'], path, body, 'rehber', narrow=True, extra=lds(*ld), image=gimage(ids)))
    GUIDE_URLS.append(path)

# --- hamilelik ve emzirme ---
def _preg(p):
    return [s for s in re.split(r'(?<=[.!?])\s+', duz(p['guvNot'])) if re.search(r'[Hh]amile|[Gg]ebe|[Ee]mzir', s)]
preg = sorted([(p, ' '.join(_preg(p))) for p in P if _preg(p)], key=lambda x: x[0]['tr'])
hi = [p for p in P if p['guv'] == 'yuksek' and not _preg(p)]
path = '/rehber/hamilelik-emzirme/'
body = f'''{crumbs(('/rehber/', 'Rehberler'), (path, 'Hamilelik ve emzirme'))}
<article class="sheet">
<header class="page-head"><span class="eyebrow">Güvenlik rehberi · {len(preg)} bitki</span><h1>Hamilelikte ve emzirirken dikkat edilmesi gereken bitkiler</h1><p>Bitki çayları “doğal” olduğu için çoğu zaman zararsız sanılır. Oysa bazı bitkiler rahmi uyarabilir, bazılarının içerdiği maddeler bebeğe geçebilir; birçoğu için ise hamilelikte güvenli olduğunu gösteren yeterli veri yoktur. Aşağıda, katalogdaki kayıtların güvenlik notunda hamilelik ya da emzirme için ayrıca uyarı bulunan bitkiler var.</p></header>
<aside class="warnbox" role="note"><b>Önemli:</b> Bir bitkinin bu listede olmaması, hamilelikte güvenli olduğu anlamına gelmez. Hamilelikte ve emzirirken yemekteki miktarı aşan her bitkisel ürün, çay kürü ya da takviye için önce hekimine ya da eczacına danış.</aside>
<section class="sec"><h2>Güvenlik notunda hamilelik ya da emzirme uyarısı olan bitkiler</h2><div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">Bitki</th><th scope="col">Uyarı</th><th scope="col">Güvenlik</th></tr></thead><tbody>
{"".join(f'<tr><th scope="row"><a href="/{p["id"]}/">{e(p["tr"])}</a></th><td>{e(t)}</td><td><span class="sf {p["guv"]}">{GUV[p["guv"]]}</span></td></tr>' for p, t in preg)}
</tbody></table></div></section>
{('<section class="sec"><h2>Ayrıca: yüksek riskli bitkiler</h2><p>Bu bitkiler zehirli ya da ciddi yan etkili oldukları için hamilelikte de, hamilelik dışında da kullanım önerisi değildir; katalogda kültürel ve tarihî önemleri için yer alırlar.</p><ul class="otherlist">' + ''.join(f'<li><a href="/{p["id"]}/">{e(p["tr"])}</a></li>' for p in sorted(hi, key=lambda p: p["tr"])) + '</ul></section>') if hi else ''}
<section class="sec"><h2>Sağlık Bakanlığı’nın Fitoterapi kitabına göre</h2><p>T.C. Sağlık Bakanlığı’nın 2022’de yayımladığı <cite>Fitoterapi Uygulaması Kitabı</cite>, kadın hastalıkları ve gebelik bölümlerinde bazı bitkiler için açık uyarılar veriyor:</p><div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">Bitki</th><th scope="col">Kitaptaki uyarı</th></tr></thead><tbody><tr><th scope="row"><a href="/yarpuz/">Yarpuz (Mentha pulegium)</a></th><td>Adet söktürücü (emenagog) bitkiler arasında sayılıyor; bu bitkilerin çoğu düşük yaptırıcı etkili olduğu için gebelikte kontrendike.</td></tr><tr><th scope="row"><a href="/sedef/">Sedef otu (Ruta graveolens)</a></th><td>Adet söktürücü bitkiler arasında; gebelikte kontrendike.</td></tr><tr><th scope="row"><a href="/adacayi/">Tıbbi adaçayı (Salvia officinalis)</a></th><td>Adet söktürücü bitkiler arasında; östrojenik etkisi de bildiriliyor. Gebelikte kontrendike.</td></tr><tr><th scope="row"><a href="/pelin/">Pelin türleri (Artemisia vulgaris)</a></th><td>Adet söktürücü bitkiler arasında; gebelikte kontrendike.</td></tr><tr><th scope="row"><a href="/tarcin/">Tarçın (Cinnamomum cassia)</a></th><td>Rahim dolaşımını uyaran bitkiler arasında; bu gruptakiler çoğunlukla gebelikte kontrendike.</td></tr><tr><th scope="row"><a href="/hayit/">Hayıt</a></th><td>Gebelikte ve emzirirken kullanılmamalı; yalnızca erken gebelikteki özel bir durumda hekim kontrolünde kullanılabileceği belirtiliyor.</td></tr><tr><th scope="row"><a href="/cemen/">Çemen otu</a></th><td>Gebelik boyunca kullanılması uygun değil; emzirme döneminde de yeterli veri olmadığı için önerilmiyor.</td></tr><tr><th scope="row"><a href="/meyan/">Meyan kökü</a></th><td>Halk arasında süt artırıcı olarak kullanılsa da gebelikte ve emzirirken kullanılmaması gerektiği, risk taşıdığı belirtiliyor.</td></tr><tr><th scope="row"><a href="/keten/">Keten tohumu</a></th><td>Yeterli veri olmadığı için gebelikte ve emzirirken tıbbi tavsiye olmadan kullanılmamalı.</td></tr><tr><th scope="row"><a href="/kediotu/">Kedi otu</a></th><td>Gebelik ve emzirme süresince hekim kontrolü olmadan önerilmiyor.</td></tr></tbody></table></div><p>Aynı kitap zencefili hem rahim dolaşımını uyaran bitkiler arasında sayıyor hem de gebelik bulantısındaki kullanımının klinik verilerle desteklendiğini belirtiyor; bu yüzden zencefil de hekime danışılarak kullanılmalı. Rezene çayının önerilen dozlarda gebelikte ve emzirirken kullanılabileceği, ancak bazı kaynaklara göre iki haftadan uzun sürmemesi gerektiği; anason çayının da yemekteki miktarları çok aşmadığında kullanılabileceği bildiriliyor.</p><p class="muted-s">Kaynak: T.C. Sağlık Bakanlığı Sağlık Hizmetleri Genel Müdürlüğü, <cite>Fitoterapi Uygulaması Kitabı</cite> (ed. A. Tekin, İ. Tatlı Çankaya, A. U. Zeybek), Ankara, 2022; “Kadın Hastalıkları ve Doğumda Fitoterapi Uygulamaları” ve “Gebelik, Doğum Sonrası ve Emzirme Döneminde Fitoterapi” bölümleri.</p></section>
<section class="sec"><h2>Bulantı için</h2><p>Hamilelik bulantısında en çok araştırılan bitki zencefil; küçük çalışmalar olumlu sonuç veriyor. Bunu da kullanmadan önce hekimine danış. <a href="/rehber/bulanti/">Bulantı rehberine bak →</a></p></section>
{DISCL}
{UPD}
<section class="sec"><h2>{UI.DIGER_REHBER}</h2>{other_guides("")}</section>
</article>'''
write(path, page('Hamilelikte ve emzirirken dikkat edilmesi gereken bitkiler | Bitki Tabanı', f'Hamilelikte ve emzirirken kullanılmaması ya da dikkatle kullanılması gereken {len(preg)} şifalı bitki ve uyarıları: adaçayı, rezene, sinameki, hayıt ve diğerleri.', path, body, 'gebe', narrow=True,
      extra=lds({"@context":"https://schema.org","@type":"Article","headline":"Hamilelikte ve emzirirken dikkat edilmesi gereken bitkiler","inLanguage":"tr","url":BASE+path,"author":AUTHOR,"dateModified":CONTENT_DATE}, crumb_ld(('/rehber/', 'Rehberler'), (path, 'Hamilelik ve emzirme')))))
GUIDE_URLS.append(path)

# --- ilaç etkileşimi aracı ---
etk_by = {c: [] for c, _, _ in ILAC}
for pid, rows in ETK.items():
    if pid not in byId: continue
    for g, w in rows:
        for c, _, keys in ILAC:
            if any(kw in _low(g).replace('göz tansiyonu', 'glokom') for kw in keys):
                if not any(x[0] == pid for x in etk_by[c]): etk_by[c].append((pid, g, w))
sel = ''.join(f'<option value="{c}">{e(ad)} ({len(etk_by[c])})</option>' for c, ad, _ in ILAC if etk_by[c])
secs = ''
for c, ad, _ in ILAC:
    if not etk_by[c]: continue
    rows_ = ''.join(
        f'<tr data-p="{pid}"><th scope="row">'
        f'<label class="etksec"><input type="checkbox" class="etkchk" value="{pid}" aria-label="{e(byId[pid]["tr"])} kullandıklarıma ekle">'
        f'<a href="/{pid}/">{e(byId[pid]["tr"])}</a></label>'
        f'<span class="sf {byId[pid]["guv"]}">{GUV[byId[pid]["guv"]]}</span></th>'
        f'<td>{("<span class=kanitr data-k=" + etk_kanit(w)[0] + ">" + etk_kanit(w)[1] + "</span> ") if etk_kanit(w)[0] else ""}{e(w)}</td></tr>'
        for pid, g, w in sorted(etk_by[c], key=lambda x: byId[x[0]]['tr']))
    _tic = ILAC_TICARI.get(c, []); _etk2 = ILAC_ETKEN.get(c, [])
    _adlar = (f'<p class="ilacad muted-s"><b>Bu grupta sık kullanılanlar:</b> '
              + ', '.join(e(x) for x in _tic + _etk2) + '</p>') if (_tic or _etk2) else ''
    secs += (f'<section class="sec etkgrp" id="{c}" data-c="{c}" data-ara="{e(_low(" ".join([ad] + _tic + _etk2)))}">'
             f'<h2>{e(ad)}</h2>{_adlar}<div class="tablewrap"><table class="cmp etk">'
             f'<thead><tr><th scope="col">Bitki <span class="th-not">kullanıyorsan işaretle</span></th><th scope="col">Olası etkileşim</th></tr></thead>'
             f'<tbody>{rows_}</tbody></table></div></section>')
path = '/rehber/ilac-etkilesimi/'
nplants = len({pid for v in etk_by.values() for pid, _, _ in v})
body = f'''{crumbs(('/rehber/', 'Rehberler'), (path, 'İlaç etkileşimi'))}
<article class="sheet">
<header class="page-head"><span class="eyebrow">Güvenlik aracı · {nplants} bitki</span><h1>Bitki ve ilaç etkileşimi: kullandığın ilaçla hangi bitkiler sorun çıkarabilir?</h1><p>Bitkiler de ilaçlar gibi etken maddeler içerir. Bazıları ilacının etkisini artırır, bazıları azaltır, bazıları da aynı yan etkiyi büyütür. Kullandığın ilaç grubunu seç; katalogda o grupla etkileşimi bildirilen bitkileri gör.</p></header>
<form class="etkform" id="etkform" data-gonderme><label for="etksel" class="eyebrow">İlaç grubu</label><select id="etksel"><option value="">{UI.ILAC_HEPSI}</option>{sel}</select><input id="etkq" type="search" placeholder="ya da ilaç/bitki adı yaz: Coumadin, Beloc, kantaron…" aria-label="İlaç ya da bitki adıyla süz"><p class="muted-s" id="etkmsg" role="status"></p></form>
<p class="etk-ipucu">İlacının kutusundaki adı yazman yeterli: ticari adlar (Coumadin, Beloc, Glucophage…) ve etken maddeler (varfarin, metoprolol, metformin…) aranıyor. <b>Kullandığın bitkilerin yanındaki kutuyu işaretlersen</b> “Hekime götür” listen oluşur.</p>
<aside class="gotur" id="gotur" hidden>
  <p class="eyebrow">Hekime götür listem <span id="goturSay"></span></p>
  <p class="muted-s gotur-bos">Kullandığın bitkilerin yanındaki kutuyu işaretle. Liste burada birikir; yazdırıp ya da kopyalayıp hekimine veya eczacına gösterebilirsin.</p>
  <ul id="goturList"></ul>
  <p class="gotur-btns"><button class="cta" id="goturYaz" type="button">Yazdır</button> <button class="linkbtn" id="goturKopya" type="button">Kopyala</button> <button class="linkbtn" id="goturSil" type="button">Listeyi temizle</button></p>
</aside>
<aside class="warnbox" role="note"><b>Bu liste eksiksiz değildir.</b> Yalnızca katalogdaki kayıtlarda bildirilen etkileşimleri içerir; bir bitkinin listede olmaması ilacınla güvenle kullanılabileceği anlamına gelmez. Düzenli ilaç kullanıyorsan, bir bitkisel ürüne başlamadan önce eczacına sor. İlacını kendi başına bırakma ya da dozunu değiştirme.</aside>
<div id="etkres">{secs}</div>
<section class="sec"><h2>Özellikle dikkat</h2><p><a href="/kantaron/">Sarı kantaron</a>, doğum kontrol hapı, kan sulandırıcılar, bazı kalp ve organ nakli ilaçları dahil pek çok ilacın etkisini azaltan, en iyi bilinen bitkidir. Antidepresanlarla birlikte kullanıldığında serotonin sendromuna yol açabilir.</p></section>
{DISCL}
{UPD}
<section class="sec"><h2>{UI.DIGER_REHBER}</h2>{other_guides("")}</section>
</article>'''
write(path, page('Bitki ve ilaç etkileşimi: hangi bitki hangi ilaçla sorun çıkarır? | Bitki Tabanı', f'Kan sulandırıcı, tansiyon, şeker, antidepresan ve doğum kontrol hapı gibi ilaçlarla etkileşen {nplants} şifalı bitki. İlaç grubunu seç, etkileşimleri gör.', path, body, 'etk', '<script src="/assets/etkilesim.js" defer></script>', narrow=True,
      extra=lds({"@context":"https://schema.org","@type":"Article","headline":"Bitki ve ilaç etkileşimi","inLanguage":"tr","url":BASE+path,"author":AUTHOR,"dateModified":CONTENT_DATE}, crumb_ld(('/rehber/', 'Rehberler'), (path, 'İlaç etkileşimi')))))
GUIDE_URLS.append(path)

# --- zehirli bitkiler ve karıştırılanlar ---
def _zad(d): return f'<a href="/{d["id"]}/">{e(d["ad"])}</a>' if d['id'] and d['id'] in byId else e(d['ad'])
def _zroz(d):
    """Şiddet rozeti: katalogdaki güvenlik düzeyi (uydurulmaz, kayıttan gelir)."""
    p = byId.get(d['id'] or '')
    return f' <span class="sf {p["guv"]}">{GUV[p["guv"]]}</span>' if p else ''
def _zfoto(pid, altyazi=''):
    q = byId.get(pid)
    if not q: return ''
    return (f'<figure class="zf"><a href="/{pid}/">{ph(q, 500)}</a>'
            f'<figcaption><b>{e(q["tr"])}</b> <i lang="la">{e(sade_la(q))}</i>'
            + (f'<span class="muted-s">{credit(q)}</span>' if pid in IMG else '')
            + (f'<span class="zf-not">{e(altyazi)}</span>' if altyazi else '') + '</figcaption></figure>')
def _zkaris_kart(d):
    """Zehirli bitki ile katalogdaki benzeri yan yana; altında ayırt edici cümle."""
    bz = ZBENZER.get(d['id'] or '') or []
    if not (d['id'] in byId and bz): return ''
    ciftler = ''.join(
        f'<div class="zcift">{_zfoto(d["id"])}<span class="zvs" aria-hidden="true">≠</span>{_zfoto(bid, not_)}</div>'
        for bid, not_ in bz if bid in byId)
    if not ciftler: return ''
    return (f'<div class="zkart"><p class="eyebrow">{e(d["ad"])} · neyle karıştırılıyor</p>{ciftler}'
            f'<p class="zayirt"><b>Şuna bak:</b> {e(d["ayirt"])}</p></div>')

_zhi = sorted([p for p in P if p['guv'] == 'yuksek' and 'anadolu' in p['bolge']], key=lambda p: p['tr'])
_zbk = sorted([pid for pid in BKAR if pid in byId], key=lambda x: byId[x]['tr'])
path = '/rehber/zehirli-bitkiler/'
body = f"""{crumbs(('/rehber/', 'Rehberler'), (path, 'Zehirli bitkiler'))}
<article class="sheet">
<header class="page-head"><span class="eyebrow">Güvenlik rehberi</span><h1>Türkiye’de zehirli bitkiler ve en çok karıştırılanlar: nasıl ayırt edilir?</h1><p>Bitki zehirlenmelerinin önemli bir kısmı, yenen ya da şifalı bilinen bir bitkinin zehirli bir benzeriyle karıştırılmasından kaynaklanır. Aşağıda Anadolu’da en sık karıştırılan zehirli bitkiler, onları ayırt etmenin yolları ve halk kullanımında zehirlenmeye yol açan örnekler var.</p></header>
<aside class="warnbox yapiskan" role="note"><b>Zehirlenme şüphesinde:</b> Ulusal Zehir Danışma Merkezi’ni ara: <a href="tel:114"><b>114</b></a> (7/24, ücretsiz). Durum ağırsa <a href="tel:112"><b>112</b></a>. Bitkinin bir parçasını ya da fotoğrafını yanına al; danışmadan kusturmaya çalışma, süt ya da yağ içirme.</aside>
<section class="sec"><h2>Türkiye’de bitki zehirlenmesinin başlıca nedenleri</h2><p>Sağlık Bakanlığı’nın Fitoterapi kitabı, Türkiye’deki bitki zehirlenmelerini şu nedenlerle özetliyor:</p><ul>{"".join(f"<li>{e(x)}</li>" for x in ZNEDEN)}</ul><p>Kitaba göre vakaların çoğu 1–12 yaş arası çocuklarda, zehirli türlerin yanlışlıkla yenmesiyle görülüyor.</p>
<aside class="cocukbox" role="note"><p class="eyebrow">Evde küçük çocuk varsa</p>
<ul>
<li>Zehirlenmelerin çoğu 1–12 yaş arasında ve <b>yanlışlıkla yemekle</b> oluyor: renkli meyve, parlak tohum ve dikenli kapsül çocuğun ilgisini çekiyor.</li>
<li>Saksı ve bahçedeki süs bitkilerini adıyla bil; aşağıdaki listede olanları çocuğun erişemeyeceği yere al.</li>
<li>Kurutulmuş bitki, tohum ve aktar poşetlerini mutfakta baharatın yanında değil, kilitli ya da yüksek bir yerde tut.</li>
<li>Şüphede <b>114</b>'ü ara; bitkinin bir parçasını ya da fotoğrafını yanına al. Danışmadan kusturma, süt ya da yağ içirme.</li>
</ul></aside></section>
<section class="sec"><h2>Birbirine benzeyen bitkiler</h2>
<p>İşi görsel ayırt etme olan bir liste; yan yana fotoğrafı olan çiftlerde önce fotoğraflara bak, sonra ayırt edici özelliği oku.</p>
{"".join(_zkaris_kart(d) for d in ZKARIS)}
<div class="tablewrap"><table class="cmp etk"><thead><tr><th scope="col">Zehirli bitki</th><th scope="col">Neyle karıştırılır?</th><th scope="col">Nasıl ayırt edilir?</th><th scope="col">Zehirlenme belirtileri</th></tr></thead><tbody>
{"".join(f'<tr><th scope="row">{_zad(d)}{_zroz(d)}<br><i class="muted-s">{e(d["lat"])}</i></th><td>{e(d["benzer"])}</td><td>{e(d["ayirt"])}</td><td>{e(d["belirti"])}</td></tr>' for d in ZKARIS)}
</tbody></table></div><p class="muted-s">Kesin tanımadığın bir bitkiyi toplama ve yeme. Fotoğraftan ya da uygulamadan yapılan tanımaya güvenme.</p>
<p><a class="cta" href="/indir/karistirilan-bitkiler/">Yazdırılabilir poster: karıştırılan bitkiler →</a> <span class="muted-s">Mutfağa, atölyeye ya da sınıfa asmak için.</span></p></section>
<section class="sec"><h2>Halk kullanımında zehirlenmeye yol açanlar</h2>{"".join(f"<h3>{_zad(d)}</h3><p>{e(d['metin'])}</p>" for d in ZHALK)}</section>
<section class="sec"><h2>Evdeki zehirli süs bitkileri</h2><p>{e(ZEV_M)}</p><ul class="otherlist">{"".join(f'<li>{e(a)} <i class="muted-s">{e(l)}</i></li>' for a, l in ZEV)}</ul></section>
<section class="sec"><h2>Zehir dozdadır: listede yer alan şifalı bitkiler</h2><p>{e(ZLISTE_M)}</p><ul class="otherlist">{"".join(f'<li><a href="/{x}/">{e(byId[x]["tr"])}</a> <i class="muted-s">{e(f)}</i></li>' for x, f in ZLISTE if x in byId)}</ul></section>
{('<section class="sec"><h2>Katalogdaki yüksek riskli Anadolu bitkileri</h2><p>Bu bitkiler zehirli ya da ciddi yan etkili; katalogda kültürel ve tarihî önemleri için yer alırlar, kullanım önerisi değildir.</p><ul class="otherlist">' + "".join(f'<li><a href="/{p["id"]}/">{e(p["tr"])}</a></li>' for p in _zhi) + '</ul></section>') if _zhi else ''}
<section class="sec"><h2>Aktarda karıştırılanlar ve yöresel adlar</h2><p>Zehirli olmasa da aktarlarda başka bir bitkiyle karıştırılan ya da yerine başkası satılan bitkilerin notları kendi sayfalarında: {", ".join(f'<a href="/{x}/">{e(byId[x]["tr"])}</a>' for x in _zbk)}. Aynı yöresel adın birden fazla bitkiye verildiği durumlar için <a href="/yoreler/#adlar">yöresel adlar dizinine</a>, toplama mevsimleri için <a href="/toplama-takvimi/">toplama takvimine</a> bak.</p></section>
<section class="sec"><h2>{UI.KAYNAKLAR}</h2><ol class="refs">{"".join(f"<li><cite>{e(t)}</cite></li>" for t, u in ZKAYNAK)}</ol></section>
{DISCL}
{UPD}
<section class="sec"><h2>{UI.DIGER_REHBER}</h2>{other_guides("")}</section>
</article>"""
write(path, page('Türkiye’de zehirli bitkiler ve en çok karıştırılanlar | Bitki Tabanı', 'Güz çiğdemi, baldıran, tatula, deli bal, zakkum ve evdeki zehirli süs bitkileri: zehirli bitkiler neyle karıştırılır, nasıl ayırt edilir, zehirlenmede ne yapılır?', path, body, 'zehir', narrow=True,
      extra=lds({"@context":"https://schema.org","@type":"Article","headline":"Türkiye’de zehirli bitkiler ve en çok karıştırılanlar","inLanguage":"tr","url":BASE+path,"author":AUTHOR,"dateModified":CONTENT_DATE,"citation":[t for t, u in ZKAYNAK]}, crumb_ld(('/rehber/', 'Rehberler'), (path, 'Zehirli bitkiler')))))
GUIDE_URLS.append(path)

# --- bitki bulucu: derde göre, hamilelik ve ilaç durumuna göre süzen sihirbaz (tamamen tarayıcıda) ---
_tarif_of = {}
for t in LIVE_T: _tarif_of.setdefault(t['bitki'], t['slug'])
_preg_ids = {p['id'] for p, _ in preg}
_BB = {'k': [], 'g': [[c, ad] for c, ad, _ in ILAC if etk_by[c]], 'gk': {c: keys for c, _, keys in ILAC}, 'e': {c: sorted({pid for pid, _, _ in etk_by[c]}) for c, _, _ in ILAC if etk_by[c]}, 'p': {}, 'K': {k: [v['n'], v['ad']] for k, v in KANIT.items()}, 'G': {k: (v['ad'] if isinstance(v, dict) else v) for k, v in GUV.items()}}
for k in LIVE_K:
    ids = [(x, n) for x, n in k['bitkiler'] if x in byId]
    _BB['k'].append({'s': k['slug'], 'a': k['kisa'], 'i': ico(k['slug'], 'ico-b'), 'b': [x for x, _ in ids], 'n': {x: n for x, n in ids}, 'u': k['uyari']})
    for x, _ in ids:
        q = byId[x]
        _BB['p'][x] = {'t': q['tr'], 'l': short_la(q), 'k': q['kanit'], 'g': q['guv'], 'h': x in _preg_ids, 'y': bool(YASAL.get(x)), 'r': _tarif_of.get(x), 'm': x in IMG}
path = '/bitki-bul/'
body = f'''{crumbs((path, 'Bitki bulucu'))}
<article class="sheet">
<header class="page-head"><span class="eyebrow">Üç soruda</span><h1>Bana uygun bitki hangisi?</h1><p>Derdini seç, birkaç soruyu yanıtla; katalogdan sana uygun bitkileri, kanıtı en güçlü olandan başlayarak listeleyelim. Hamileysen ya da ilaç kullanıyorsan riskli olanlar kendiliğinden elenir.</p></header>
<div id="bb" class="bb">
 <section class="bbstep" data-s="1"><h2><span class="bbn">1</span> Derdin ne?</h2><div class="icongrid bbk"></div></section>
 <section class="bbstep" data-s="2" hidden><h2><span class="bbn">2</span> Hamile misin ya da emziriyor musun?</h2><div class="bbopts"><button type="button" class="chip" data-h="0">Hayır</button><button type="button" class="chip" data-h="1">Evet</button></div></section>
 <section class="bbstep" data-s="3" hidden><h2><span class="bbn">3</span> Düzenli kullandığın bir ilaç var mı?</h2><p class="muted-s">Birden fazla seçebilirsin.</p><div class="bbopts bbg"><button type="button" class="chip" data-g="yok">İlaç kullanmıyorum</button></div><p><button type="button" class="cta bbgo">Sonuçları göster →</button></p></section>
 <section class="bbstep" data-s="4" hidden><h2>Bu dert için öne çıkan bitkiler</h2><div class="bbres"></div><p><button type="button" class="linkbtn bbagain">Baştan başla</button></p></section>
</div>
<noscript><p>Bu araç JavaScript ile çalışır. <a href="/rehber/">Derde göre bitkiler</a> sayfasından da aynı listelere ulaşabilirsin.</p></noscript>
{DISCL}
<section class="sec"><h2>{UI.DIGER_REHBER}</h2>{other_guides("")}</section>
</article>
<script id="bbdata" type="application/json">{json.dumps(_BB, ensure_ascii=False).replace("</", "<\\/")}</script>'''
write(path, page('Derde göre bitki çayı bulucu: bana uygun hangisi? | Bitki Tabanı', 'Derdini seç, hamilelik ve ilaç durumunu belirt: katalogdan sana uygun bitki çayları ve şifalı bitkiler, kanıtı en güçlü olandan başlayarak. Riskli olanlar kendiliğinden elenir.', path, body, 'bul', scripts='<script src="/assets/bitkibul.js" defer></script>',
      extra=lds({"@context":"https://schema.org","@type":"WebPage","name":"Bitki bulucu","inLanguage":"tr","url":BASE+path,"author":AUTHOR,"dateModified":CONTENT_DATE})))
GUIDE_URLS.append(path)

# --- tarifler ---
def iso_min(m): return f'PT{m}M'
def sure(m):
    m = int(m)
    if m < 60: return f'{m} dk'
    if m < 1440: return f'{m // 60} saat' + (f' {m % 60} dk' if m % 60 else '')
    g = m // 1440
    return f'{g // 7} hafta' if g % 7 == 0 and g >= 7 else f'{g} gün'
def adim_ld(a, yol, i):
    """HowToStep: metin, sayfadaki adıma çapa bağlantısı ve varsa elle yazılmış başlık.

    Başlık yoksa alan hiç yazılmaz — uydurma özet yayına çıkmasın."""
    d = {"@type": "HowToStep", "text": a, "url": f'{BASE}{yol}#adim-{i}'}
    if ADIM_AD.get(a): d["name"] = ADIM_AD[a]
    return d

for t in LIVE_T:
    p = byId[t['bitki']]; path = f'/tarif/{t["slug"]}/'
    others = [x for x in LIVE_T if x is not t][:8]
    img = f'<figure class="tarif-img">{ph(p, 960, eager=True)}<figcaption>{credit(p)}</figcaption></figure>' if p['id'] in IMG else ''
    def _tk(x):
        q = byId[x['bitki']]
        f = (f'<img src="/img/{q["id"]}-500.jpg" alt="" loading="lazy" width="500" height="375">' if q['id'] in IMG else '')
        return f'<li><a href="/tarif/{x["slug"]}/">{f}<b>{e(x["ad"])}</b><span>{sure(x["toplam"])} · {e(x["verim"])}</span></a></li>'
    body = f'''{crumbs(('/tarif/', 'Tarifler'), (path, t['ad']))}
<article class="sheet tarif">
<div class="tarif-ust">
<header class="page-head"><span class="eyebrow">Tarif · {e(p["tr"])}</span><h1>{e(t["ad"])}</h1><p>{e(t["kisa"])}</p></header>
<dl class="tarif-sayi"><div><dt>Hazırlık</dt><dd>{sure(t["hazirlik"])}</dd></div><div><dt>Toplam</dt><dd>{sure(t["toplam"])}</dd></div><div><dt>Verim</dt><dd>{e(t["verim"])}</dd></div></dl>
{('<aside class="doz-kut" role="note"><b>Önce bunu oku</b><dl>' + ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in t["doz"]) + '</dl></aside>') if t.get("doz") else ''}
{sharebar(t['ad'] + ' nasıl yapılır?', path)}
{img}
</div>
<div class="tarif-govde">
<section class="sec malz-kut"><h2>Malzemeler</h2><ul class="malz">{"".join(f'<li>{e(m)}</li>' for m in t["malzeme"])}</ul></section>
<section class="sec"><h2>Hazırlanışı</h2><ol class="adim">{"".join(f'<li id="adim-{i}">{e(a)}</li>' for i, a in enumerate(t["adim"], 1))}</ol></section>
</div>
<div class="tarif-not">
<p class="fact">{e(t["ipucu"])}</p>
<aside class="warnbox" role="note"><b>Kimler dikkat etmeli?</b> {ev(p["guvNot"])}{(' <a href="/' + p["id"] + '/">İlaç etkileşimleri bitkinin sayfasında.</a>') if p["id"] in ETK else ''}</aside>
</div>
<p><a class="cta" href="/{p["id"]}/">{e(p["tr"])}: araştırmalar, ilaç etkileşimleri ve kaynaklar →</a></p>
{DISCL}
<section class="sec"><h2>Diğer tarifler</h2><ul class="tarif-kart">{"".join(_tk(x) for x in others)}</ul><p><a class="cta" href="/tarif/">Bütün tarifler →</a></p></section>
</article>'''
    ld = {"@context":"https://schema.org","@type":"Recipe","name":t['ad'],"description":t['kisa'],"inLanguage":"tr","author":AUTHOR,"datePublished":CONTENT_DATE,
          "prepTime":iso_min(t['hazirlik']),"totalTime":iso_min(t['toplam']),"recipeYield":t['verim'],"recipeCategory":"İçecek" if 'corba' not in t['slug'] else 'Çorba',"recipeCuisine":"Türk",
          "keywords":f'{p["tr"]}, {short_la(p)}, bitki çayı',"recipeIngredient":t['malzeme'],"recipeInstructions":[adim_ld(a, path, i) for i, a in enumerate(t['adim'], 1)]}
    if p['id'] in IMG: ld['image'] = [f'{BASE}/img/{p["id"]}-960.jpg']
    write(path, page(f'{t["ad"]} nasıl yapılır? | Bitki Tabanı', (t['kisa'] + f' Malzemeler, ölçüler ve kimlerin dikkat etmesi gerektiği.')[:158], path, body, 'tarif', narrow=True,
          extra=lds(ld, crumb_ld(('/tarif/', 'Tarifler'), (path, t['ad']))), image=gimage([p['id']])))
    GUIDE_URLS.append(path)
tl = ''.join(f'<a class="card" href="/tarif/{t["slug"]}/">{ph(byId[t["bitki"]], 500)}<div class="body"><h2>{e(t["ad"])}</h2><p class="muted-s">{e(t["kisa"])}</p><div class="foot"><span class="ev">{t["toplam"]} dk · {e(t["verim"])}</span></div></div></a>' for t in LIVE_T)
write('/tarif/', page('Bitki çayı tarifleri: ölçüleri ve demleme süreleriyle | Bitki Tabanı', f'Ihlamur, papatya, zencefil, kuşburnu ve {len(LIVE_T)-4} bitki çayı ve tarifi: ölçüler, demleme süreleri ve kimlerin dikkat etmesi gerektiği.', '/tarif/',
      f'{crumbs(("/tarif/", "Tarifler"))}<header class="page-head"><span class="eyebrow">{len(LIVE_T)} tarif</span><h1>Bitki çayları ve tarifler</h1><p>Katalogdaki bitkilerin geleneksel hazırlanışları: ölçüler, demleme süreleri ve her tarifin altında kimlerin dikkat etmesi gerektiği.</p></header><div class="grid">{tl}</div>{DISCL}', 'tarif',
      extra=lds(crumb_ld(('/tarif/', 'Tarifler')))))
GUIDE_URLS.append('/tarif/')

# --- karşılaştırmalar ---
def _vs_kart(q):
    if q['id'] in byId:
        return f'<a href="/{q["id"]}/" class="vs-p">{ph(q, 500)}<b>{e(q["tr"])}</b><i>{e(short_la(q))}</i></a>'
    _g = datetime.date.fromisoformat(q['yayin'])
    return (f'<div class="vs-p vs-yakinda">{ph(q, 500) if q["id"] in IMG else "<span class=\"rb-ph\"></span>"}<b>{e(q["tr"])}</b><i>{e(short_la(q))}</i>'
            f'<small>Sayfası {_g.day} {AYLAR[_g.month - 1]} {_g.year} günü yayında</small></div>')
def _mini_rows(ps):
    return ('<table class="cmp"><thead><tr><th></th>' + ''.join(f'<th>{e(q["tr"])}</th>' for q in ps) + '</tr></thead><tbody>'
            + '<tr><th>Bilimsel ad</th>' + ''.join(f'<td><i>{e(short_la(q))}</i></td>' for q in ps) + '</tr>'
            + '<tr><th>Kanıt düzeyi</th>' + ''.join(f'<td>{e(KANIT.get(q["kanit"], {}).get("ad", q["kanit"]))}</td>' for q in ps) + '</tr>'
            + '<tr><th>Güvenlik</th>' + ''.join(f'<td><span class="sf {q["guv"]}">{GUV[q["guv"]]}</span></td>' for q in ps) + '</tr></tbody></table>')
for c in ALL_C:
    a, b = (byId.get(c['a']) or _QBY[c['a']]), (byId.get(c['b']) or _QBY[c['b']]); path = f'/karsilastirma/{c["a"]}-ve-{c["b"]}/'
    _ikisi = a['id'] in byId and b['id'] in byId
    ets = ''
    for q in (a, b):
        if q['id'] in ETK: ets += f'<p><b>{e(q["tr"])}:</b> ' + '; '.join(f'{e(g)} ({e(w.rstrip("."))})' for g, w in ETK[q['id']]) + '.</p>'
    body = f'''{crumbs(('/rehber/', 'Rehberler'), (path, c['baslik']))}
<article class="sheet">
<header class="page-head"><span class="eyebrow">Karşılaştırma</span><h1>{e(c["baslik"])}</h1><p>{e(c["giris"])}</p></header>
<div class="vs">{''.join(_vs_kart(q) for q in (a, b))}</div>
{sharebar(c['baslik'], path)}
<section class="sec"><h2>{UI.YANYANA}</h2>{cmp_rows([a, b]) if _ikisi else _mini_rows([a, b])}</section>
<section class="sec"><h2>Başlıca farklar</h2><ul class="farklar">{"".join(f'<li>{e(x)}</li>' for x in c["fark"])}</ul></section>
<section class="kisaca"><h2>Hangisi, ne zaman?</h2><p>{e(c["sonuc"])}</p></section>
<section class="sec"><h2>Ayrıntılar</h2><p>Bilimsel kanıtın tamamı, güvenlik notları, ilaç etkileşimleri ve kaynaklar her bitkinin kendi sayfasında:</p><p class="brlinks">{"".join(f'<a class="cta" href="/{q["id"]}/">{e(q["tr"])} →</a> ' for q in (a, b) if q['id'] in byId)}</p>{'' if _ikisi else '<p class="muted-s">' + ''.join(e(q['tr']) for q in (a, b) if q['id'] not in byId) + ' sayfası yayımlandığında bağlantısı burada açılacak.</p>'}</section>
{DISCL}
{UPD}
<section class="sec"><h2>Diğer karşılaştırmalar</h2><ul class="otherlist">{"".join(f'<li><a href="/karsilastirma/{x["a"]}-ve-{x["b"]}/">{e(x["baslik"])}</a></li>' for x in ALL_C if x is not c)}</ul></section>
</article>'''
    desc = f'{a["tr"]} ve {b["tr"]} arasındaki farklar: bilimsel kanıt, kullanım, güvenlik ve ilaç etkileşimleri yan yana.'
    write(path, page(f'{c["baslik"]} | Bitki Tabanı', desc, path, body, 'kars', narrow=True,
          extra=lds({"@context":"https://schema.org","@type":"Article","headline":c['baslik'],"description":desc,"inLanguage":"tr","url":BASE+path,"author":AUTHOR,"dateModified":CONTENT_DATE,
                     "about":[{"@type":"Taxon","name":short_la(q),"alternateName":q['tr'],**({"sameAs":_s} if (_s := taxon_sameas(q)) else {})} for q in (a, b)],"image":[f'{BASE}/img/{q["id"]}-960.jpg' for q in (a, b) if q['id'] in IMG]},
                    crumb_ld(('/rehber/', 'Rehberler'), (path, c['baslik']))), image=gimage([a['id'], b['id']])))
    GUIDE_URLS.append(path)

kl = ''.join(f'<li><a href="/karsilastirma/{c["a"]}-ve-{c["b"]}/"><b>{e(c["baslik"])}</b></a><span>{e(c["sonuc"])}</span></li>' for c in ALL_C)
write('/karsilastirma/', page('Bitki karşılaştırmaları: hangisi, ne zaman? | Bitki Tabanı', 'Zencefil mi zerdeçal mı, adaçayı mı dağ çayı mı? Sık karıştırılan şifalı bitkiler kanıt, kullanım ve güvenlik açısından yan yana.', '/karsilastirma/',
      f'{crumbs(("/karsilastirma/", "Karşılaştırmalar"))}<header class="page-head"><span class="eyebrow">{len(ALL_C)} karşılaştırma</span><h1>Hangisi, ne zaman?</h1><p>Sık karıştırılan ya da aynı dert için kullanılan bitkiler yan yana: kanıt düzeyi, güvenlik ve başlıca farklar.</p></header><section class="sec"><ul class="guidelist">{kl}</ul></section>{DISCL}', 'kars', narrow=True, extra=lds(crumb_ld(('/karsilastirma/', 'Karşılaştırmalar')))))
GUIDE_URLS.append('/karsilastirma/')

# --- semboller: el çizimi tek renk motifler ---
MOTIF_INK = '#1b1b1b'       # bağımsız dosyada currentColor çalışmaz: sabit mürekkep
MOTIF_INK_DARK = '#e9e4da'  # <img> içindeki SVG kendi medya sorgusunu okuyabiliyor
def _msrc(t):
    return re.sub(r'\[(\d+)\]', lambda m: f'<sup><a href="#k{m.group(1)}">[{m.group(1)}]</a></sup>', e(t))
MOTIF_DIR = os.path.join(OUT, 'img', 'motif')
os.makedirs(MOTIF_DIR, exist_ok=True)
def motif_alt(mo):   # alt metni motifi tarif etmeli, adını tekrarlamamalı
    k = re.sub(r'\s*\[\d+\]', '', duz(mo['kisa'])).strip().rstrip('.')
    return f'{mo["ad"]} motifi çizimi: {k[0].lower() + k[1:]}' if k else f'{mo["ad"]} motifi çizimi'
def motif_og(mo):    # paylaşım önizlemesi SVG oluşturamıyor; PNG varsa o, yoksa logo
    return (BASE + f'/img/motif/{mo["slug"]}.png'
            if os.path.exists(os.path.join(HERE, 'img', 'motif', f'{mo["slug"]}.png')) else None)
for mo in MOTIFLER:
    open(os.path.join(MOTIF_DIR, f'{mo["slug"]}.svg'), 'w', encoding='utf-8').write(motif_svg(mo, dosya=True))
    path = f'/semboller/{mo["slug"]}/'
    bit = ''.join(f'<li><a href="/{x}/"><b>{e(byId[x]["tr"])}</b></a>: {e(n)}</li>' for x, n in mo['bitkiler']
                  if x in byId and (mo['slug'], x) not in MOTIF_BAG_DISI)
    same = [o for o in MOTIFLER if o['tema'] == mo['tema'] and o is not mo]
    _ilg = [o for o in MOTIFLER if o['slug'] in (mo.get('ilgili') or [])]
    kay = '<ol class="refs">' + ''.join((f'<li id="k{j}"><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa(u, t))}</a></li>' if u else f'<li id="k{j}"><cite>{e(_apa(u, t))}</cite></li>') for j, (t, u) in enumerate(mo['kaynaklar'], 1)) + '</ol>'
    body = f'''{crumbs(('/semboller/', 'Semboller'), (path, mo['ad']))}
<article class="sheet">
<header class="motif-head"><div class="motif-art"><img class="motif-svg" src="/img/motif/{mo["slug"]}.svg" width="512" height="512" alt="{e(motif_alt(mo))}" decoding="async"></div><div><span class="eyebrow">{e(mo["bolge"])} · {e(TEMALAR[mo["tema"]])}</span><h1>{e(mo["ad"])}</h1><p class="lede">{e(mo["kisa"])}</p></div></header>
{sharebar(mo['ad'] + ' motifi: ' + mo['kisa'], path)}
<section class="sec"><h2>{UI.MOTIF_ANLAM}</h2><p>{_msrc(mo["anlam"])}</p></section>
{('<section class="sec"><h2>Bağlantılı bitkiler</h2><ul class="otherlist">' + bit + '</ul></section>') if bit else ''}
{('<section class="sec"><h2>Yakın motif</h2><div class="motif-mini">' + ''.join(f'<a href="/semboller/{o["slug"]}/">{motif_svg(o)}<span>{e(o["ad"])}</span></a>' for o in _ilg) + '</div></section>') if _ilg else ''}
{('<section class="sec"><h2>Aynı temadan</h2><div class="motif-mini">' + ''.join(f'<a href="/semboller/{o["slug"]}/">{motif_svg(o)}<span>{e(o["ad"])}</span></a>' for o in same) + '</div></section>') if same else ''}
<section class="sec"><h2>{UI.KAYNAKLAR}</h2>{kay}</section>
<aside class="disclaimer" role="note"><b>Kültürel kayıt.</b> Motiflerin anlamları kaynaklarda yazdığı biçimde verilmiştir; aynı motif farklı yörelerde farklı yorumlanabilir.</aside>
<p class="updated">Çizim: Bitki Tabanı, geleneksel motiften yorumlanmıştır.</p>
</article>'''
    _kilim = 'Anadolu' in mo['bolge'] or mo['tema'] in ('koruma', 'bereket')
    _mt = (f'{mo["ad"]} motifi anlamı: kilimde ve nazarlıkta ne anlatır?' if _kilim else f'{mo["ad"]} sembolü: anlamı, kökeni ve bağlantılı bitkiler')
    _mseo = MSEO.get(mo['slug'])
    if 'motifi' in mo['ad'].lower(): _mt = _mt.replace(' motifi anlamı', ' anlamı')
    if len(_mt) > 62: _mt = f'{mo["ad"]}: anlamı ve kökeni | Bitki Tabanı'
    _m1 = re.sub(r'\s*\[\d+\]', '', mo['anlam']).split('. ')[0].strip().rstrip('.')
    _md = f'{mo["kisa"]} {_m1}. Hangi yörede, hangi dokumada görülür; kaynaklarıyla.'
    if len(_md) > 158: _md = (f'{mo["kisa"]} {_m1}.')[:158].rsplit(' ', 1)[0] + '…'
    if len(_md) > 158: _md = mo['kisa'][:158].rsplit(' ', 1)[0] + '…'
    if _mseo: _mt, _md = _mseo
    write(path, page(_mt, _md, path, body, 'sembol', narrow=True, image=motif_og(mo),
          extra=lds({"@context":"https://schema.org","@type":"Article","headline":mo['ad'] + ' motifi',"description":mo['kisa'],"inLanguage":"tr","url":BASE+path,"author":AUTHOR,"image":BASE + f'/img/motif/{mo["slug"]}.svg',"citation":[t for t, u in mo['kaynaklar']]}, crumb_ld(('/semboller/', 'Semboller'), (path, mo['ad'])))))
    GUIDE_URLS.append(path)
_chips = '<button type="button" class="chip" data-t="" aria-pressed="true">Hepsi</button>' + ''.join(f'<button type="button" class="chip" data-t="{k}" aria-pressed="false">{e(v)}</button>' for k, v in TEMALAR.items())
_sc = ''.join(f'<a class="motifcard" data-t="{mo["tema"]}" href="/semboller/{mo["slug"]}/">{motif_svg(mo)}<b>{e(mo["ad"])}</b><span class="muted-s">{e(mo["bolge"])}</span></a>' for mo in MOTIFLER)
_pop = [x for x in ['goz', 'elibelinde', 'kocboynuzu', 'hayat-agaci', 'pitrak', 'bereket', 'su-yolu', 'cengel', 'yildiz', 'el'] if any(o['slug'] == x for o in MOTIFLER)]
_poplinks = ' · '.join(f'<a href="/semboller/{x}/">{e(next(o["ad"] for o in MOTIFLER if o["slug"] == x))}</a>' for x in _pop)
write('/semboller/', page(f'Kilim motifleri ve anlamları: {len(MOTIFLER)} sembol, kaynaklarıyla | Bitki Tabanı', 'Göz, pıtrak, elibelinde, koçboynuzu, hayat ağacı: kilim motifleri ve anlamları, hangi yörede hangi dokumada göründüğü, kaynakları ve bağlantılı bitkileriyle.', '/semboller/',
      f'''{crumbs(('/semboller/', 'Semboller'))}<header class="page-head"><span class="eyebrow">Semboller · {len(MOTIFLER)} motif</span><h1>Kilim motifleri ve anlamları</h1><p>Kilimlerdeki nazar gözünden And’ların basamaklı haçına, kuşaklar boyunca dokunan, boyanan ve çizilen motifler. Her birini el çizimiyle yeniden çizdik; anlamlarını kaynaklarıyla ve bağlantılı oldukları bitkilerle birlikte anlatıyoruz.</p>
<p class="muted-s">Bir motifin anlamı yöreden yöreye değişir: aynı çengel bir kilimde nazarı uzaklaştırır, başkasında evliliği anlatır. Bu yüzden burada tek bir “doğru anlam” verilmiyor; her anlam hakemli bir yayına ya da coğrafi işaret tescil belgesine dayandırılıyor ve kaynağı sayfanın altında yazıyor.</p>
<p>En çok sorulanlar: {_poplinks}</p></header>
<div class="chips motif-filtre" role="group" aria-label="Temaya göre">{_chips}</div>
<div class="motifgrid">{_sc}</div>
<p><a class="cta" href="/blog/">Şamanizm, ritüel bitkiler ve kadim bilgi üzerine yazılar →</a></p>
<script>(function(){{var B=document.querySelectorAll('.motif-filtre .chip');B.forEach(function(b){{b.addEventListener('click',function(){{var t=b.dataset.t;B.forEach(function(x){{x.setAttribute('aria-pressed',x===b?'true':'false')}});document.querySelectorAll('.motifcard').forEach(function(c){{c.hidden=!!t&&c.dataset.t!==t}})}})}})}})();</script>''', 'sembol', extra=lds(crumb_ld(('/semboller/', 'Semboller')))))
GUIDE_URLS.insert(0, '/semboller/')
_redir = ''.join(f'/semboller/{old}/ /semboller/{news[0]}/ 301\n' for old, news in MOTIF_ESKI.items() if old != news[0])
def _rel_motifs(slugs):
    out = []
    for sl in slugs:
        for m in MOTIF_ESKI.get(sl, [sl]):
            mo = next((x for x in MOTIFLER if x['slug'] == m), None)
            if mo and mo not in out: out.append(mo)
    return out
def _motif_list(slugs):
    ms = _rel_motifs(slugs)
    return ''.join(f'<li><a href="/semboller/{mo["slug"]}/">{e(mo["ad"])}</a></li>' for mo in ms)

# --- kavram yazıları ---
def _trlow(t): return t.replace('I', 'ı').replace('İ', 'i').lower()
_KUY_AD = {q['id']: q['tr'] for q in _K.Q}
def _ylink(m):
    pid = m.group(1)
    if pid in byId: return f'<a href="/{pid}/">{e(_trlow(byId[pid]["tr"]))}</a>'
    # kuyrukta ama henüz yayında değil: bağlantısız, doğru adıyla yaz
    return e(_trlow(_KUY_AD[pid])) if pid in _KUY_AD else pid
def _yp(t):
    t = e(t)
    t = re.sub(r'\{([a-z0-9]+)\}', _ylink, t)
    return re.sub(r'\[(\d+)\]', lambda m: f'<sup><a href="#k{m.group(1)}">[{m.group(1)}]</a></sup>', t)
for y in YAZILAR:
    path = f'/yazilar/{y["slug"]}/'
    secs = ''.join(f'<section class="sec"><h2>{e(h)}</h2>' + ''.join(f'<p>{_yp(p)}</p>' for p in ps) + '</section>' for h, ps in y['bolumler'])
    kay = '<ol class="refs">' + ''.join((f'<li id="k{i}"><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa(u, t))}</a></li>' if u else f'<li id="k{i}"><cite>{e(_apa(u, t))}</cite></li>') for i, (t, u) in enumerate(y['kaynaklar'], 1)) + '</ol>'
    bit = ''.join(f'<a class="chip" href="/{x}/">{"".join(dot(r) for r in byId[x]["bolge"])}{e(byId[x]["tr"])}</a>' for x in y['bitkiler'] if x in byId)
    sem = _motif_list(y['semboller'])
    body = f'''{crumbs(('/blog/', 'Blog'), (path, y['baslik']))}
<article class="sheet yazi">
<header class="page-head"><span class="eyebrow">Yazı · {tr_date(datetime.date.fromisoformat(y["tarih"])).rsplit(",", 1)[0]}</span><h1>{e(y["baslik"])}</h1><p class="lede">{e(y["giris"])}</p></header>
{sharebar(y['baslik'], path)}
{secs}
{('<section class="sec"><h2>Yazıda geçen bitkiler</h2><div class="related">' + bit + '</div></section>') if bit else ''}
{(f'<section class="sec"><h2>{UI.ILGILI_SEMBOL}</h2><ul class="otherlist">' + sem + '</ul></section>') if sem else ''}
<section class="sec"><h2>{UI.KAYNAKLAR}</h2>{kay}</section>
<p class="updated">Yazan: <a href="/yontem/#hazirlayan">Edanaz Tınmazlar</a> · <time datetime="{y["tarih"]}">{tr_date(datetime.date.fromisoformat(y["tarih"])).rsplit(",", 1)[0]}</time></p>
{abone('yazi:' + y['slug'])}
</article>'''
    write(path, page(f'{y["baslik"]} | Bitki Tabanı', y['aciklama'], path, body, 'yazi', narrow=True,
          extra=lds({"@context":"https://schema.org","@type":"Article","headline":y['baslik'],"description":y['aciklama'],"inLanguage":"tr","url":BASE+path,"author":AUTHOR,"datePublished":y['tarih'],"dateModified":y['tarih'],"citation":[t for t, u in y['kaynaklar']]}, crumb_ld(('/blog/', 'Blog'), (path, y['baslik']))),
          image=next((f'{BASE}/img/{x}-960.jpg' for x in y['bitkiler'] if x in IMG), None)))
    GUIDE_URLS.append(path)

# --- günün kavramı ---
def kav_plant(k):
    p = byId[k['bitki']]
    return f'''<a class="kavbitki" href="/{p["id"]}/">{ph(p, 500)}<span><span class="eyebrow">Kavramın bitkisi</span><b>{e(p["tr"])}</b><i>{e(short_la(p))}</i><span class="muted-s">{e(p["ilginc"])}</span><span class="cta small">Bitkinin sayfası →</span></span></a>'''
for i, k in enumerate(KAV):
    path = f'/kavram/{k["slug"]}/'
    d = datetime.date.fromisoformat(k['yayin'])
    secs = ''.join(f'<p>{_yp(p)}</p>' for p in k['metin'])
    kay = '<ol class="refs">' + ''.join((f'<li id="k{j}"><a href="{e(u)}" target="_blank" rel="noopener">{e(_apa(u, t))}</a></li>' if u else f'<li id="k{j}"><cite>{e(_apa(u, t))}</cite></li>') for j, (t, u) in enumerate(k['kaynaklar'], 1)) + '</ol>'
    bit = ''.join(f'<a class="chip" href="/{x}/">{"".join(dot(r) for r in byId[x]["bolge"])}{e(byId[x]["tr"])}</a>' for x in k['bitkiler'] if x in byId and x != k['bitki'])
    sem = _motif_list(k['semboller'])
    yz = ''.join(f'<li><a href="/yazilar/{y["slug"]}/">{e(y["baslik"])}</a></li>' for y in YAZILAR if y['slug'] in k['yazilar'])
    prev_, next_ = (KAV[i - 1] if i else None), (KAV[i + 1] if i + 1 < len(KAV) else None)
    body = f'''{crumbs(('/kavram/', 'Kavramlar'), (path, k['ad']))}
<article class="sheet yazi">
<header class="page-head"><span class="eyebrow">Günün kavramı · {tr_date(d).rsplit(",", 1)[0]}</span><h1>{e(k["ad"])}</h1><p class="lede">{e(k["kisa"])}</p></header>
{sharebar(k['ad'] + ': ' + k['kisa'], path)}
{kav_plant(k)}
<section class="sec">{secs}</section>
{('<section class="sec"><h2>İlgili bitkiler</h2><div class="related">' + bit + '</div></section>') if bit else ''}
{(f'<section class="sec"><h2>{UI.ILGILI_SEMBOL}</h2><ul class="otherlist">' + sem + '</ul></section>') if sem else ''}
{('<section class="sec"><h2>Daha fazlası</h2><ul class="otherlist">' + yz + '</ul></section>') if yz else ''}
<section class="sec"><h2>{UI.KAYNAKLAR}</h2>{kay}</section>
<aside class="disclaimer" role="note"><b>Kültürel kayıt.</b> Ritüel ve inançlar, onları yaşatan toplulukların mirası olarak anlatılır; kullanım önerisi değildir.</aside>
<div class="sheet-foot"><a class="cta" href="/kavram/">Bütün kavramlar →</a><div class="pager">{(f'<a href="/kavram/{prev_["slug"]}/">← {e(prev_["ad"])}</a>') if prev_ else ''}{(f'<a href="/kavram/{next_["slug"]}/">{e(next_["ad"])} →</a>') if next_ else ''}</div></div>
{abone('kavram:' + k['slug'])}
</article>'''
    write(path, page(f'{k["ad"]} nedir? {k["kisa"][:60].rsplit(" ", 1)[0]}… | Bitki Tabanı' if len(k['kisa']) > 60 else f'{k["ad"]} nedir? {k["kisa"]} | Bitki Tabanı', k['kisa'], path, body, 'kavram', narrow=True,
          extra=lds({"@context":"https://schema.org","@type":"DefinedTerm","name":k['ad'],"description":k['kisa'],"inDefinedTermSet":BASE + '/kavram/',"url":BASE+path},
                    {"@context":"https://schema.org","@type":"Article","headline":k['ad'],"description":k['kisa'],"inLanguage":"tr","url":BASE+path,"author":AUTHOR,"datePublished":k['yayin'],"citation":[t for t, u in k['kaynaklar']]},
                    crumb_ld(('/kavram/', 'Kavramlar'), (path, k['ad']))), image=(f'{BASE}/img/{k["bitki"]}-960.jpg' if k['bitki'] in IMG else None)))
    GUIDE_URLS.append(path)
if True:
    _kl = ''.join(f'<a class="scard" href="/kavram/{k["slug"]}/">{ph(byId[k["bitki"]], 500)}<span class="sc-txt"><b>{e(k["ad"])}</b><span class="sc-k">{e(k["kisa"])}</span><span class="sc-b">Bitkisi: {e(byId[k["bitki"]]["tr"])}</span></span></a>' for k in sorted(KAV, key=lambda k: k['ad'].replace('Ç','C~').replace('Ö','O~').replace('Ş','S~').replace('Ü','U~').replace('İ','I~')))
    write('/kavram/', page('Kavramlar sözlüğü: şamanizm, ritüel ve kadim bilgi | Bitki Tabanı', 'Her gün bir kavram ve onunla eşleşen bir bitki: animizm, kam, nazar, Pachamama, limpia, öğretmen bitkiler ve daha fazlası.', '/kavram/',
          f'''{crumbs(('/kavram/', 'Kavramlar'))}<header class="page-head"><span class="eyebrow">Her gün bir kavram, bir bitki · {len(KAV)} madde</span><h1>Kavramlar sözlüğü</h1><p>Şamanizmden halk inançlarına, ritüellerden kadim bilgiye: her gün kısa, kaynaklı bir kavram ve onunla eşleşen bir bitki.</p></header>
{('<section class="sec"><h2>Bugünün kavramı</h2><p><a class="cta" href="/kavram/' + KAV_TODAY["slug"] + '/">' + e(KAV_TODAY["ad"]) + ' →</a></p>' + kav_plant(KAV_TODAY) + '</section>') if KAV_TODAY else ''}
{('<section class="sec"><h2>A’dan Z’ye</h2><div class="startcards">' + _kl + '</div></section>') if _kl else '<p>İlk kavram yarın sabah burada.</p>'}''', 'kavram'))
    GUIDE_URLS.insert(0, '/kavram/')

# --- takvim bileşeni (ritüel + toplama, aylık ızgara; tıklayınca takvime ekle / paylaş) ---
_TK_KIS = {'cicek': 'Çiçek', 'yaprak': 'Yaprak', 'herba': 'Toprak üstü', 'kok': 'Kök', 'tohum': 'Meyve ve tohum', 'kabuk': 'Kabuk', 'recine': 'Reçine'}
def _tk_kisim(p):
    for k in ('cicek', 'yaprak', 'herba', 'kok', 'tohum', 'kabuk', 'recine'):
        if k in kisim_of(p).split(): return k
    return 'herba'
def _tk_data():
    ol = [{'s': o['slug'], 'ad': o['ad'], 'kisa': o['kisa'], 'tur': o.get('tur', 'halk'), 't': o['tarih'], 'not': o.get('hazirlik', ''),
           'b': [[x, byId[x]['tr']] for x in o['bitkiler'] if x in byId], 'l': list(_olink(o))} for o in OLAYLAR]
    tp = []
    for p in P:
        if 'anadolu' in p['bolge'] and p['guv'] != 'yuksek' and p['id'] not in YASAL and not KORUMA.get(p['id'], {}).get('rozet') and p['id'] in EK:
            ay = sorted(months_of(EK[p['id']].get('mevsim', '')))
            if ay: tp.append({'id': p['id'], 'ad': p['tr'], 'ay': ay, 'k': _tk_kisim(p), 'm': EK[p['id']]['mevsim'], 'a': 1 if isinstance(TANIMA.get(p['id'] + ':kuru'), dict) else 0})
    _T = 'abcçdefgğhıijklmnoöprsştuüvyz'
    tp.sort(key=lambda x: [(-1 if c == ' ' else _T.index(c) if c in _T else 100 + ord(c)) for c in x['ad'].replace('I', 'ı').replace('İ', 'i').lower()])
    return {'o': ol, 'p': tp, 'k': _TK_KIS}
TK = _tk_data()
def takvim_widget(odak):
    return ('<section class="tk" data-odak="' + odak + '" aria-label="Takvim"><div class="tk-govde"><p class="muted-s">Takvim yükleniyor…</p></div>'
        '<p class="tk-abone muted-s">Bütün ritüelleri ve toplama mevsimlerini telefonunun takvimine ekle: <a href="webcal://bitkitabani.com/takvim.ics">Takvime abone ol</a> · <a href="/takvim.ics" download>.ics indir</a></p>'
        '<dialog class="tk-dlg"><form method="dialog"><button class="tk-x" aria-label="Kapat">×</button></form><div class="tk-ic"></div></dialog>'
        '<script type="application/json" id="tkData">' + json.dumps(TK, ensure_ascii=False).replace('</', '<\\/') + '</script></section>'
        # 23 Kasım CLS: takvim yer tutucuyla değil, doğrudan son hâliyle boyansın diye betik bölümün hemen ardından, ertelenmeden çalışır
        '<script src="/assets/takvim.js"></script>')
def _ics_esc(t): return str(t).replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')
_ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Bitki Tabani//Takvim//TR', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'X-WR-CALNAME:Bitki Tabanı', 'X-WR-TIMEZONE:Europe/Istanbul', 'REFRESH-INTERVAL;VALUE=DURATION:P7D']
_y0 = LOCAL_DAY.year
for o in OLAYLAR:
    _b, _s = olay_tarihi(o, _y0)
    _ics += ['BEGIN:VEVENT', f'UID:olay-{o["slug"]}@bitkitabani.com', f'DTSTAMP:{_y0}0101T000000Z', f'DTSTART;VALUE=DATE:{_b:%Y%m%d}', f'DTEND;VALUE=DATE:{(_s + datetime.timedelta(days=1)):%Y%m%d}', 'RRULE:FREQ=YEARLY',
             'SUMMARY:' + _ics_esc(o['ad']), 'DESCRIPTION:' + _ics_esc(o['kisa'] + (' ' + o['hazirlik'] if o.get('hazirlik') else '') + ' ' + BASE + '/takvim/#' + o['slug']), f'URL:{BASE}/takvim/#{o["slug"]}', 'END:VEVENT']
for x in TK['p']:
    _m = x['ay'][0]
    _ics += ['BEGIN:VEVENT', f'UID:toplama-{x["id"]}@bitkitabani.com', f'DTSTAMP:{_y0}0101T000000Z', f'DTSTART;VALUE=DATE:{_y0}{_m:02d}01', f'DTEND;VALUE=DATE:{_y0}{_m:02d}02', 'RRULE:FREQ=YEARLY',
             'SUMMARY:' + _ics_esc('🌿 ' + x['ad'] + ' toplama mevsimi'), 'DESCRIPTION:' + _ics_esc(x['m'] + ' ' + BASE + '/' + x['id'] + '/'), f'URL:{BASE}/{x["id"]}/', 'END:VEVENT']
_ics.append('END:VCALENDAR')
def _fold(l):
    b = l.encode('utf-8'); out = []
    while len(b) > 73:
        i = 73
        while (b[i] & 0xC0) == 0x80: i -= 1
        out.append(b[:i].decode('utf-8')); b = b[i:]
    out.append(b.decode('utf-8')); return '\r\n '.join(out)
open(os.path.join(OUT, 'takvim.ics'), 'w', encoding='utf-8', newline='').write('\r\n'.join(_fold(l) for l in _ics) + '\r\n')

# --- takvim sayfası ---
_ol = []
for o in OLAYLAR:
    bas, son = olay_tarihi(o, LOCAL_DAY.year)
    if son < LOCAL_DAY: bas, son = olay_tarihi(o, LOCAL_DAY.year + 1)
    _ol.append((bas, o))
_ol.sort(key=lambda x: x[0])
def _olay_html(bas, o):
    tarih = AYLAR[bas.month - 1] + ' boyunca' if len(o['tarih']) == 2 else f'{bas.day} {AYLAR[bas.month - 1]}'
    bt = ''.join(f'<a class="chip" href="/{x}/">{e(byId[x]["tr"])}</a>' for x in o['bitkiler'] if x in byId)
    mo = ''.join(f'<a class="motif-mini-a" href="/semboller/{m["slug"]}/" title="{e(m["ad"])}">{motif_svg(m)}</a>' for m in MOTIFLER if m['slug'] in o['motifler'])
    kv = next((k for k in KAV if k['slug'] == o.get('kavram')), None)
    kay = ''.join(f' <a href="{e(u)}" target="_blank" rel="noopener">[{i}]</a>' for i, (t, u) in enumerate(o['kaynaklar'], 1))
    metin = re.sub(r'\s*\[\d+\]', '', o['metin'])
    return f'''<article class="olay{' aktif' if AKTIF is o else ''}" id="{o["slug"]}"><div class="olay-t"><b>{tarih}</b></div><div><h2>{e(o["ad"])}</h2><p>{e(metin)}{kay}</p>{('<div class="related">' + bt + '</div>') if bt else ''}{('<div class="olay-mo">' + mo + '</div>') if mo else ''}<p class="muted-s">{('<a href="/kavram/' + kv["slug"] + '/">Kavram: ' + e(kv["ad"]) + '</a> · ') if kv else ''}<a href="{_olink(o)[0]}">{e(_olink(o)[1])}</a></p></div></article>'''
write('/takvim/', page('Ritüel ve mevsim takvimi: Nevruz, Hıdrellez, gündönümleri | Bitki Tabanı', 'Nevruz, Hıdrellez, gündönümleri, ekinokslar ve And’larda Pachamama ayı: yılın ritüel ve mevsim takvimi, bitkileri ve sembolleriyle.', '/takvim/',
      f'''{crumbs(('/takvim/', 'Takvim'))}{takvim_tabs('r')}<header class="page-head"><span class="eyebrow">Ritüel ve mevsim takvimi</span><h1>Yılın dönüm noktaları</h1><p>Bayramlar, gündönümleri ve doğadaki büyük değişimler; her biri kendi bitkileri ve sembolleriyle. Çarktaki noktalar yılın dönüm noktaları; birine dokun, takvimine ekle ya da paylaş.</p></header>
{takvim_widget('o')}<details class="tk-detay" id="ayrinti"><summary>Ayrıntılar, semboller ve kaynaklar</summary>
<div class="olaylar">{"".join(_olay_html(b, o) for b, o in _ol)}</div></details>''', 'takvim', '', extra=lds(crumb_ld(('/takvim/', 'Takvim')))))
GUIDE_URLS.append('/takvim/')

# --- yöresel ve diğer adlar sözlüğü ---
import unicodedata as _ud
_TRA = 'abcçdefgğhıijklmnoöprsştuüvyz'
def _trkey(w): return [(-1 if c == ' ' else _TRA.index(c) if c in _TRA else 100 + ord(c)) for c in w.replace('I', 'ı').replace('İ', 'i').lower()]
def _cap(w): return (w[0].replace('i', 'İ').replace('ı', 'I').upper() + w[1:]) if w else w
_BAD = re.compile(r'\b(akrabası|türleri|türü|denir|olarak|adıyla|anlamına|bilinir|ve|ile|gibi|da|de)\b', re.I)
_names = {}
for p in P:
    if p['guv'] == 'yuksek' and False: pass
    srcs = [p['diger']] + [EK.get(p['id'], {}).get('yoresel', '')]
    for src in srcs:
        for n in re.split(r'[,;/]', re.sub(r'\([^)]*\)', '', src or '')):
            n = n.strip().strip('.').strip()
            if 2 < len(n) < 32 and len(n.split()) <= 3 and not _BAD.search(n) and not re.search(r'[A-Z][a-z]+ [a-z]+$', n) and n.replace('I', 'ı').replace('İ', 'i').lower() != p['tr'].replace('I', 'ı').replace('İ', 'i').lower():
                _names.setdefault(n.replace('I', 'ı').replace('İ', 'i').lower(), (_cap(n), set()))[1].add(p['id'])
_rows = sorted(_names.values(), key=lambda x: _trkey(x[0]))
_groups = {}
for n, ids in _rows:
    L = n.replace('i', 'İ').replace('ı', 'I').upper()[0] if n else '#'
    _groups.setdefault(L, []).append((n, ids))
_letters = ''.join(f'<a href="#harf-{_ud.normalize("NFKD", L).encode("ascii", "ignore").decode() or "x"}{i}">{L}</a>' for i, L in enumerate(_groups))
_sec = ''.join(f'<details class="harf" id="harf-{_ud.normalize("NFKD", L).encode("ascii", "ignore").decode() or "x"}{i}"><summary><b>{L}</b> <span class="muted-s">{len(items)} ad</span></summary><ul class="adlar2">' + ''.join(f'<li data-s="{e(n.lower())}"><b>{e(n)}</b> <span aria-hidden="true">→</span> ' + ', '.join(f'<a href="/{x}/">{e(byId[x]["tr"])}</a>' for x in sorted(ids)) + '</li>' for n, ids in items) + '</ul></details>' for i, (L, items) in enumerate(_groups.items()))
_ADLAR_N = len(_rows)
_ADLAR_HTML = f'''<section class="sec" id="adlar"><h2>Yöresel adlar: hangi ad hangi bitki?</h2><p>Aynı bitki farklı yörelerde farklı adlarla anılır; bazen de aynı ad birbirinden çok farklı bitkilere verilir. Katalogdaki bitkilerin {len(_rows)} yöresel, halk arasındaki ve yabancı adı A’dan Z’ye; her ad doğru bitkiye bağlanır.</p>
<div class="adara"><input type="search" id="adq" placeholder="Bir ad yazın (ör. kömeç, akpüren)" aria-label="Adlarda ara"><span class="muted-s" id="adn" role="status"></span></div>
<nav class="harfler" aria-label="Harfler">{_letters}</nav><div class="harfler-list">{_sec}</div>
<script>(function(){{var q=document.getElementById('adq'),n=document.getElementById('adn'),D=document.querySelectorAll('details.harf');
function low(t){{return t.replace(/I/g,'ı').replace(/İ/g,'i').toLowerCase()}}
q.addEventListener('input',function(){{var t=low(q.value.trim()),c=0;D.forEach(function(d){{var k=0;d.querySelectorAll('li').forEach(function(li){{var v=!t||low(li.textContent).indexOf(t)>-1;li.hidden=!v;if(v)k++}});d.hidden=!k;d.open=!!t&&k>0;c+=k}});n.textContent=t?c+' sonuç':''}});
document.querySelectorAll('.harfler a').forEach(function(a){{a.addEventListener('click',function(){{var d=document.querySelector(a.getAttribute('href'));if(d)d.open=true}})}});
if(location.hash){{var d=document.querySelector(location.hash);if(d&&d.tagName==='DETAILS')d.open=true}}}})();</script>
<aside class="warnbox" role="note"><b>Karıştırma:</b> Bir ad birden fazla bitkiye bağlanıyorsa, o bitkiler halk arasında aynı adla anılıyor demektir. Toplarken ya da satın alırken Latince adına ve bitkinin sayfasındaki “karıştırma riski” notuna bak.</aside></section>'''

# --- halk hekimliğinden hikâyeler: her kaynaklı hikâyenin kendi sayfası (Threads/Instagram gönderileri buraya bağlanır) ---
from halk import hikayeler as _hik
HIK = _hik()
def _hik_bitki(h):
    if h.get('bitki') in byId: return h['bitki']
    l = (h.get('link') or '').strip('/')
    return l if l in byId else None
def _hik_link(h):   # yayın takvimi gelmemiş kavrama bağlanma: sayfa yok, bağlantı kırık olur
    l = (h.get('link') or '').strip('/')
    if not l: return None
    if l.startswith('kavram/') and not any(l == f'kavram/{k["slug"]}' for k in KAV): return None
    return l
from halk_tarif import TARIF as HTARIF
ETIKET = [('halk-hekimligi', 'Halk hekimliği'), ('tarifler', 'Tarifler'), ('ocaklar', 'Ocaklar ve şifacılar'), ('nazar-ritueller', 'Nazar ve ritüeller'), ('soylenceler', 'Söylenceler'), ('eski-tip', 'Eski tıp metinleri'), ('yoresel-adlar', 'Yöresel adlar'), ('saha', 'Yöreden kayıtlar'), ('samanizm', 'Şamanizm')]
_ET = dict(ETIKET)
_ETK = [('ocaklar', r'ocağ|\bocak(?:lı|lar|çı)?\b|şifacı|otçu|toplayıp hastalara'), ('nazar-ritueller', r'nazar|dilek|tören|bayram|tütsü|duman|doğum|ritüel|kutsal|bez bağla'), ('soylenceler', r'söylence|efsane|peri|mit|anlatılan'),
        ('eski-tip', r'yüzyıl|hacı paşa|sabuncuoğlu|edviye|saray|mevlân|osmanlı|hitit'), ('yoresel-adlar', r'yöresel ad|adlar|adıyla|adlarıyla|yörede [a-zçğıöşü\-]+\)|“[^”]+” adı')]
def etiketler(h):
    t = (h['baslik'] + ' ' + (h.get('post') or '')).lower()
    L = ['halk-hekimligi'] + (['tarifler'] if h.get('slug') in HTARIF else []) + [k for k, r in _ETK if re.search(r, t)]
    if h.get('yore') and not re.search(r'yüzyıl|hitit|antik|söylence', h['yore'].lower()): L.append('saha')
    return L
def _htarif(sl):
    out = ''
    for t in HTARIF.get(sl, []):
        out += (f'<section class="htarif"><h2><span class="eyebrow">Kaynaktaki tarif</span>{e(t["ad"])}</h2>'
                f'<div class="ht-g"><div><h3>Malzemeler</h3><ul>{"".join(f"<li>{e(m)}</li>" for m in t["malzeme"])}</ul></div>'
                f'<div><h3>Hazırlanışı</h3><ol>{"".join(f"<li>{e(a)}</li>" for a in t["adim"])}</ol></div></div>'
                + (f'<p class="muted-s">{e(t["olcu"])}</p>' if t.get('olcu') else '<p class="muted-s">Kaynakta ölçü verilmiyor; tarif olduğu gibi aktarılmıştır.</p>')
                + (f'<p class="ht-uyari"><b>Dikkat:</b> {e(t["uyari"])}</p>' if t.get('uyari') else '') + '</section>')
    return out
def _etk_html(L): return ''.join(f'<a class="etk" href="/blog/#{k}">#{e(_ET[k])}</a>' for k in L)
def _hik_kart(h, kat=None):
    b = _hik_bitki(h)
    img = f'<img src="/img/hikaye/{h["slug"]}.jpg" alt="" loading="lazy" width="1200" height="800">' if os.path.exists(os.path.join(HERE, 'img', 'hikaye', h['slug'] + '.jpg')) else ''
    return f'<li class="hk" data-etk="{" ".join(etiketler(h))}"><a href="/hikaye/{h["slug"]}/">{img}{f'<span class="hk-kat">{e(kat)}</span>' if kat else ''}<b>{e(h["baslik"])}</b><span class="muted-s">{e(h.get("yore") or h["kisa"])}</span></a></li>'
for h in HIK:
    pth = f'/hikaye/{h["slug"]}/'
    b = _hik_bitki(h)
    ilgili = [x for x in HIK if x is not h and (_hik_bitki(x) == b and b)][:3] or [x for x in HIK if x is not h][:3]
    body = (f'{crumbs(("/blog/", "Blog"), (pth, h["baslik"][:40]))}<article class="hikaye"><header class="page-head"><span class="eyebrow">Halk hekimliğinden{" · " + e(h["yore"]) if h.get("yore") else ""}</span><h1>{e(h["baslik"])}</h1><p class="etks">{_etk_html(etiketler(h))}</p></header>'
            + (f'<img class="hk-kapak" src="/img/hikaye/{h["slug"]}.jpg" alt="{e(h["baslik"])}" width="1200" height="800">' if os.path.exists(os.path.join(HERE, 'img', 'hikaye', h['slug'] + '.jpg')) else '')
            + f'{sharebar(h["baslik"], pth)}<p class="lead">{e(h["post"])}</p>'
            + _htarif(h['slug'])
            + (f'<p class="muted-s">Kaynak: <a href="{h["kaynak"][1]}" target="_blank" rel="noopener">{e(h["kaynak"][0])}</a>. Bu bir halk kaydıdır, tedavi önerisi değildir.</p>' if h["kaynak"][1] else f'<p class="muted-s">Kaynak: <cite>{e(h["kaynak"][0])}</cite>. Bu bir halk kaydıdır, tedavi önerisi değildir.</p>')
            + (f'<section class="sec"><h2>Bu hikâyenin bitkisi</h2><div class="grid sim">{card(byId[b])}</div></section>' if b else (f'<p><a class="cta" href="/{_hik_link(h)}/">Devamı →</a></p>' if _hik_link(h) else ''))
            + f'</article>{abone("hikaye-" + h["slug"][:30], "Her hafta bir halk hekimliği hikâyesi", "Anadolu’dan kaynaklı şifa hikâyeleri, bitkileri ve uyarılarıyla; her pazar e-postanda.", kurs=False)}'
            + f'<section class="sec"><h2>Başka hikâyeler</h2><ul class="hklist">{"".join(_hik_kart(x) for x in ilgili)}</ul><p><a href="/blog/">Bloğun tamamı →</a></p></section>')
    _ut = h.get('uzun') or h['baslik']
    if len(_ut) > 120: _ut = _ut[:120].rsplit(' ', 1)[0].rstrip(',;:')
    write(pth, page(f'{_ut} | Bitki Tabanı', h['post'][:155].rsplit(' ', 1)[0] + '…', pth, body, 'hikaye', narrow=True,
          extra=lds({"@context": "https://schema.org", "@type": "Article", "headline": h["baslik"][:110], "alternativeHeadline": (h.get("uzun") or "")[:200], "inLanguage": "tr", "url": BASE + pth, "image": BASE + "/img/hikaye/" + h["slug"] + ".jpg", "author": AUTHOR, "citation": h["kaynak"][0]}, crumb_ld(("/blog/", "Blog"), (pth, h["baslik"][:40]))),
          image=(f'{BASE}/img/hikaye/{h["slug"]}.jpg' if os.path.exists(os.path.join(HERE, 'img', 'hikaye', h['slug'] + '.jpg')) else (f'{BASE}/img/{b}-960.jpg' if b and b in IMG else None))))
    GUIDE_URLS.append(pth)
def _yazi_etk(y): return ['samanizm', 'nazar-ritueller', 'soylenceler']
def _yazi_kart(y):
    k = f'/img/hikaye/yazi-{y["slug"]}.jpg'
    img = f'<img src="{k}" alt="" loading="lazy" width="1200" height="800">' if os.path.exists(os.path.join(HERE, k.lstrip('/'))) else ''
    return f'<li class="hk uzun" data-etk="{" ".join(_yazi_etk(y))}"><a href="/yazilar/{y["slug"]}/">{img}<b>{e(y["baslik"])}</b><span class="muted-s">Uzun yazı · {e(y["aciklama"][:90])}</span></a></li>'
_cagri_kart = ('<li class="hk uzun" data-etk=""><a href="/eczaci-cagrisi/">'
               + ('<img src="/img/hikaye/cagri-eczaci.jpg" alt="" loading="lazy" width="1200" height="800">' if os.path.exists(os.path.join(HERE, 'img', 'hikaye', 'cagri-eczaci.jpg')) else '')
               + f'<b>{UI.ECZACI_BASLIK}</b>'
               '<span class="muted-s">Çağrı · güvenlik bölümlerini değerlendirecek beş eczacı, son başvuru 31 Ocak 2027</span></a></li>')
def _rehber_kart(k):   # blog=True işaretli uzun rehber yazıları blog listesinde
    _p = next((byId[pid] for pid, _ in k['bitkiler'] if pid in byId and pid in IMG), None)
    img = f'<img src="/img/{_p["id"]}-500.jpg" alt="" loading="lazy" width="500" height="667">' if _p else ''
    return f'<li class="hk uzun" data-etk=""><a href="/rehber/{k["slug"]}/">{img}<b>{e(k["baslik"])}</b><span class="muted-s">Uzun yazı · {e(k["aciklama"][:90])}</span></a></li>'
_ys = sorted(YAZILAR, key=lambda y: y['tarih'], reverse=True)
_say = {k: 0 for k, _ in ETIKET}
for h in HIK:
    for k in etiketler(h): _say[k] += 1
for y in _ys:
    for k in _yazi_etk(y): _say[k] += 1
_chips = '<a class="chip on" href="#" data-k="">Hepsi</a>' + ''.join(f'<a class="chip" href="#{k}" data-k="{k}">{e(t)} <small>{_say[k]}</small></a>' for k, t in ETIKET if _say[k])
_bjs = """<script>(function(){var c=document.querySelectorAll('.blog-etk .chip'),L=document.querySelectorAll('.blog-l .hk'),n=document.getElementById('blog-n');function f(){var k=decodeURIComponent(location.hash.slice(1)),m=0;c.forEach(function(a){a.classList.toggle('on',a.dataset.k===k)});L.forEach(function(x){var g=!k||(' '+x.dataset.etk+' ').indexOf(' '+k+' ')>-1;x.hidden=!g;if(g)m++});if(n)n.textContent=m+' yazı'}window.addEventListener('hashchange',f);f()})();</script>"""
write('/blog/', page('Blog: halk hekimliği hikâyeleri, ritüeller, söylenceler ve şamanizm | Bitki Tabanı', f'Anadolu’dan {len(HIK)} kaynaklı halk hekimliği hikâyesi; ocaklar, nazar, söylenceler, eski tıp metinleri ve şamanizm üzerine yazılar.', '/blog/',
      f'{crumbs(("/blog/", "Blog"))}<header class="page-head"><span class="eyebrow">Blog · her hafta yeni hikâye</span><h1>Blog</h1><p>Anadolu’nun köylerinden, ocaklarından ve eski tıp metinlerinden kaynaklı şifa hikâyeleri; ritüeller, söylenceler ve şamanizm üzerine uzun yazılar. Hepsi bir kaynağa dayanır.</p></header>'
      f'<nav class="pchips blog-etk" aria-label="Konular">{_chips}</nav><p class="muted-s" id="blog-n" aria-live="polite"></p>'
      f'<ul class="hklist blog-l">{_cagri_kart}{"".join(_rehber_kart(k) for k in BLOG_K)}{"".join(_yazi_kart(y) for y in _ys)}{"".join(_hik_kart(h) for h in reversed(HIK))}</ul>{abone("hikaye-liste", "Her hafta bir halk hekimliği hikâyesi", "Anadolu’dan kaynaklı şifa hikâyeleri, bitkileri ve uyarılarıyla; her pazar e-postanda.", kurs=False)}{_bjs}',
      'yazi', extra=lds(crumb_ld(("/blog/", "Blog")))))
GUIDE_URLS.insert(0, '/blog/')

# --- yöre sayfaları ---
_ils = sorted(YORE_IL, key=_trkey0)
_yb = sum(len(d['bitki']) for d in YORE_IL.values())
_ybody = f'''{crumbs(('/yoreler/', 'Yöreler'))}<header class="page-head"><span class="eyebrow">Yöreler · {len(YORE_IL)} il · {len(_YC)} saha çalışması</span><h1>Anadolu’da hangi yörede hangi bitki kullanılıyor?</h1><p>Türkiye’de yapılmış bilimsel saha çalışmalarında katalogdaki bitkilerin kaydedildiği yöreler. Renkli illere dokun; her kayıt kaynağına bağlıdır. Harita yeni çalışmalar işlendikçe büyüyor.</p></header>
<figure class="trmap-w">{tr_haritasi()}<figcaption>Harita: Natural Earth (kamu malı). Noktalar saha çalışmasının yapıldığı yeri gösterir. Kişi ve köy adları yayımlanmaz.</figcaption></figure>
<aside class="warnbox" role="note"><b>Okurken:</b> Bir bitkinin bir yörede kaydedilmiş olması, o kullanımın işe yaradığını göstermez; yalnızca halk arasında bilindiğini gösterir. Kanıt ve güvenlik için bitkinin kendi sayfasına bak.</aside>
<div id="iller"></div>''' + ''.join(f'<section class="sec" id="il-{_ilslug(il)}">' + _il_bolum(il, YORE_IL[il], kunye=il not in YORE_SAYFA, kunye_acik=False) + (f'<p><a class="cta small" href="/yore/{_ilslug(il)}/">{e(il)} sayfası ve kaynakları →</a></p>' if il in YORE_SAYFA else '') + '</section>' for il in _ils)
write('/yoreler/', page(f'Yöreler: Anadolu’da hangi yörede hangi şifalı bitki? | Bitki Tabanı', f'{len(YORE_IL)} ilde bilimsel saha çalışmalarında kaydedilen şifalı bitkiler haritada, il il ve kaynaklarıyla.', '/yoreler/', _ybody, 'yore', extra=lds(crumb_ld(('/yoreler/', 'Yöreler')))))
GUIDE_URLS.append('/yoreler/')
# sorted(): YORE_SAYFA bir küme ve küme sırası koşudan koşuya değişiyor.
# Sırasız gezilince GUIDE_URLS, dolayısıyla sitemap.xml her derlemede farklı
# sırada çıkıyordu: içerik birebir aynı, yalnız satır sırası — her derleme
# gürültü commit'i üretiyordu. (26 Aralık 2026)
for il in sorted(YORE_SAYFA):
    _p = f'/yore/{_ilslug(il)}/'
    _d = YORE_IL[il]
    _ad3 = ', '.join(byId[q]['tr'].lower() for q in sorted(_d['bitki'], key=lambda q: -len(_d['bitki'][q]))[:3])
    _body = f'''{crumbs(('/yoreler/', 'Yöreler'), (_p, il))}<div class="yore-top"><header class="page-head"><span class="eyebrow">Yöre · {len(_d['bitki'])} bitki · {len(_d['cal'])} saha çalışması</span><h1>{e(il)} yöresinde kullanılan şifalı bitkiler</h1><p>{e(il)}’{_de(il)} yapılmış bilimsel saha çalışmalarında halk arasında kullanıldığı kaydedilen ve Bitki Tabanı kataloğunda yer alan bitkiler. Her bitkinin kanıtı ve güvenlik notu kendi sayfasında.</p></header>
<figure class="trmap-w mini">{tr_haritasi(il)}</figure></div>
<section class="sec">{_il_bolum(il, _d, 'h2')}</section>
<aside class="warnbox" role="note"><b>Okurken:</b> Halk arasında kaydedilmiş bir kullanım, bitkinin o derde iyi geldiğini göstermez. İlaç kullanıyorsan, hamileysen ya da emziriyorsan bitkileri kullanmadan önce eczacına danış.</aside>
<p><a href="/yoreler/">Bütün yöreler →</a></p>'''
    write(_p, page(f'{il} yöresinde kullanılan şifalı bitkiler | Bitki Tabanı', f'{il}’{_de(il)} bilimsel saha çalışmalarında kaydedilen {len(_d["bitki"])} şifalı bitki: {_ad3} ve diğerleri. Kaynaklarıyla.', _p, _body, 'yore', extra=lds(crumb_ld(('/yoreler/', 'Yöreler'), (_p, il)))))
    GUIDE_URLS.append(_p)

# --- toplama takvimi (ay ay) ---
_cal = {m: [] for m in range(1, 13)}
for p in P:
    if 'anadolu' in p['bolge'] and p['guv'] != 'yuksek' and p['id'] not in YASAL and not KORUMA.get(p['id'], {}).get('rozet') and p['id'] in EK:
        for m in months_of(EK[p['id']].get('mevsim', '')): _cal[m].append(p)
_cur = LOCAL_DAY.month
_order = [(_cur + i - 1) % 12 + 1 for i in range(12)]
_cs = ''.join(f'<section class="sec" id="ay-{m}"><h2>{AYLAR[m-1]}{" (bu ay)" if m == _cur else ""}</h2>' + ('<ul class="adlar">' + ''.join(f'<li><a href="/{q["id"]}/"><b>{e(q["tr"])}</b></a> · {e(EK[q["id"]]["mevsim"])}</li>' for q in sorted(_cal[m], key=lambda q: _trkey(q["tr"]))) + '</ul>' if _cal[m] else '<p class="muted-s">Bu ay katalogda toplama mevsimi olan bir bitki yok.</p>') + '</section>' for m in _order)
path = '/toplama-takvimi/'
write(path, page(f'Şifalı bitki toplama takvimi: {AYLAR[_cur-1]} ayında hangi bitkiler toplanır? | Bitki Tabanı', f'Anadolu’da ay ay toplanan şifalı bitkiler. {AYLAR[_cur-1]} ayında toplama mevsimi olan {len(_cal[_cur])} bitki ve yılın geri kalanı.', path,
      f'''{crumbs(('/takvim/', 'Takvim'), (path, 'Doğada bu ay'))}{takvim_tabs('d')}<header class="page-head"><span class="eyebrow">Ay ay · {AYLAR[_cur-1]} başta</span><h1>Şifalı bitki toplama takvimi</h1><p>Anadolu’da yetişen bitkilerin toplama mevsimleri, kayıtlardaki “Doğada” bilgisinden derlendi. Liste her ay kendiliğinden içinde bulunduğumuz aydan başlar. Koruma altındaki, yasal kısıtlı ve yüksek riskli bitkiler bu listeye alınmaz.</p></header>
<aside class="warnbox" role="note"><b>Toplarken:</b> Yalnızca kesin tanıdığın bitkileri (<a href="/rehber/zehirli-bitkiler/">en çok karıştırılan zehirli bitkiler</a>), yol kenarından ve ilaçlanmış alanlardan uzakta topla; bir bitkinin tamamını değil bir kısmını alın ki yeniden büyüyebilsin.</aside>{takvim_widget('p')}<details class="tk-detay"><summary>Ay ay liste</summary>{_cs}</details>''', 'rehber', '', extra=lds(crumb_ld(('/rehber/', 'Rehberler'), (path, 'Toplama takvimi')))))
GUIDE_URLS.append(path)

# --- rehber ana sayfası ---
gl = ''.join(f'<li class="gi"><a href="/rehber/{k["slug"]}/">{ico(k["slug"], "ico-b")}<b>{e(k["kisa"])}</b></a><span>{e(k["aciklama"])}</span></li>' for k in LIVE_K)
hub = f'''{crumbs(('/rehber/', 'Rehberler'))}
<header class="page-head"><span class="eyebrow">Şifa</span><h1>Hangi derde hangi bitki? Kanıtıyla ve riskleriyle</h1><p>Derdini kendi cümlelerinle yaz, üç soruda bul ya da aşağıdaki rehberlerden birini seç. Her rehberde bitkiler kanıtı en güçlü olandan başlayarak sıralanır; her birinin yanında güvenlik etiketi var.</p></header><section class="sec" id="ara"><h2>Derdini yaz</h2><form id="araForm" class="katki-form"><input id="araQ" name="q" maxlength="200" placeholder="Örn. uykuya dalmakta zorlanıyorum; hamileyim, mide bulantısı" required><button class="cta" type="submit">Ara</button></form><div id="araSonuc" role="status"></div><p class="muted-s">Yapay zekâ destekli anlam araması. Sonuçlar tavsiye değildir; her bitkinin güvenlik notuna bak. Ya da <a href="/bitki-bul/"><b>üç soruda bul</b></a>: hamilelik ve ilaç durumuna göre riskli olanlar kendiliğinden elenir.</p></section>
<section class="sec"><h2>{UI.GUVENLIK}</h2><ul class="guidelist"><li><a href="/rehber/ilac-etkilesimi/"><b>İlaç etkileşimi aracı</b></a><span>Kullandığın ilaç grubunu seç, katalogda o ilaçla etkileşimi bildirilen bitkileri gör.</span></li><li><a href="/rehber/hamilelik-emzirme/"><b>Hamilelik ve emzirme</b></a><span>Hamilelikte ve emzirirken kullanılmaması ya da dikkatle kullanılması gereken bitkiler.</span></li><li><a href="/rehber/zehirli-bitkiler/"><b>Zehirli bitkiler ve karıştırılanlar</b></a><span>Güz çiğdemi, baldıran, tatula, deli bal: neyle karıştırılır, nasıl ayırt edilir?</span></li></ul></section>
<section class="sec"><h2>Derde göre</h2><ul class="guidelist">{gl}</ul></section>
<section class="sec"><h2>Karşılaştırmalar</h2><ul class="otherlist">{"".join(f'<li><a href="/karsilastirma/{c["a"]}-ve-{c["b"]}/">{e(c["baslik"])}</a></li>' for c in ALL_C)}</ul></section>
<section class="sec"><h2>Tarifler</h2><ul class="otherlist">{"".join(f'<li><a href="/tarif/{t["slug"]}/">{e(t["ad"])}</a></li>' for t in LIVE_T)}</ul></section>
{DISCL}'''
write('/rehber/', page('Hangi derde hangi bitki çayı? Bulucu ve rehberler | Bitki Tabanı', 'Uyku, öksürük, mide, soğuk algınlığı, kaygı ve daha fazlası için bitki çayları ve şifalı bitkiler: kanıt düzeyleri, güvenlik notları, ilaç etkileşimleri ve tarifler.', '/rehber/', hub, 'rehber', '<script src="/assets/ara.js" defer></script>', narrow=True,
      extra=lds(crumb_ld(('/rehber/', 'Rehberler')))))
GUIDE_URLS.insert(0, '/rehber/')

# --- Pinterest için RSS (pano otomatik dolar) ---
from email.utils import format_datetime as _fdp
_pin = []
_d0 = datetime.datetime.fromisoformat(CONTENT_DATE + 'T09:00:00+03:00')
_KANIT_TR = {'klinik': 'Klinik çalışma var', 'sinirli': 'Kanıt sınırlı',
             'geleneksel': 'Geleneksel kullanım'}

def _ilk_cumle(t, en_az=40):
    """İlk cümle; çok kısaysa ikinciyi de al. Kesme yok — yarım kalan
    Türkçe cümle pin açıklamasında kötü görünüyor."""
    t = re.sub(r'\s*\[\d+\]', '', duz(t or '')).strip()
    p = re.split(r'(?<=[.!?])\s+', t)
    c = p[0] if p else ''
    if len(c) < en_az and len(p) > 1:
        c += ' ' + p[1]
    return c.strip()

_TARIF_IZI = re.compile(
    r"kaynat|demle|haşla|infüz|közde|yakıl|duman|çiğne|ezilip|dövül|macun|"
    r"lapa|merhem|tentür|bekletil|içildi|içilir|kadeh|kaşık|bardak|damla|"
    r"\bgram\b|\bmg\b|günde\s+\w+", re.I)


def _pdesc(q):
    """Pinterest pin açıklaması, kayıttan kurulur.

    Eskiden `ilginc` alanı tek başına kullanılıyordu: ortalama 107 karakter
    ve çoğu zaman aranan kelimeyi hiç içermiyordu ("Tohumlarından elde edilen
    kırmızı boya..."). Pinterest araması 200-400 karakterlik, ne için
    kullanıldığını söyleyen açıklamaları öne çıkarıyor.

    Sıra: ne için kullanılıyor (kul) -> hangi kısmı -> kanıt düzeyi ->
    güvenlik uyarısı -> ilginç not (yer kalırsa). Hepsi kayıttan; iddia
    üretilmiyor.
    """
    par = []
    # Yüksek riskli kayıtta uyarı başa: beslemede okuyan ilk cümleyi görüyor,
    # "kansere karşı kullanılmıştır" ile açılan bir zakkum pini kabul edilemez.
    if q.get('guv') == 'yuksek' and q.get('guvNot'):
        par.append(_ilk_cumle(q['guvNot']))
    # guv=yuksek kayıtta kullanım anlatısı pine GİRMEZ. veri/ARSIV_YONERGE.md:
    # zehirli bitkilerde hazırlama ve doz anlatılmaz. `kul` serbest metin ve
    # 44 yüksek riskli kaydın 5'inde yöntem taşıyor: zakkum "yaprakları
    # kaynatılarak", yarpuz "demlenir", banotu "tohumu közde yakılıp dumanı
    # ağza çekilirdi", ökse otu "dalları demlenir", karakafesotu "lapası".
    # Sayfada dururlar (kayıt hattının kararı); Pinterest beslemesinde
    # durmazlar — orada insan kaydedip denemek için bakıyor.
    if q.get('guv') != 'yuksek':
        kul = q.get('kul') or []
        # Anadolu kaydı varsa önce o: aramanın çoğu Türkçe.
        sira = sorted(kul, key=lambda x: 0 if 'anadolu' in str(x[0]).lower() else 1)
        if sira:
            par.append(_ilk_cumle(sira[0][1]))
    if q.get('kisim'):
        par.append('Kullanılan kısım: %s.' % duz(q['kisim']).rstrip('.'))
    if q.get('kanit') in _KANIT_TR:
        par.append(_KANIT_TR[q['kanit']] + '.')
    if q.get('guv') == 'orta' and q.get('guvNot'):
        par.append(_ilk_cumle(q['guvNot']))
        par.append('Hekiminize ya da eczacınıza danışın.')
    elif q.get('guv') == 'yuksek':
        par.append('Hekiminize ya da eczacınıza danışın.')
    elif q.get('ilginc'):
        par.append(_ilk_cumle(q['ilginc']))
    t = ' '.join(x for x in par if x)
    if len(t) < 240 and q.get('ilginc') and duz(q['ilginc'])[:30] not in t:
        son = _ilk_cumle(q['ilginc'])
        # Yüksek riskli kayıtta `ilginc` de tarif taşıyabiliyor: camalonga
        # (sarı zakkum) kaydında "şaraba konup sekiz gün bekletildikten sonra
        # yirmi gün boyunca günde küçük bir kadeh içildiği" yazıyor — yöntem,
        # doz ve süre birlikte. Uyarıyla çevrelenmiş olması pinde işe yaramaz.
        # Şüpheliyse atılır: bir cümle kaybetmek, tarif yaymaktan iyidir.
        if not (q.get('guv') == 'yuksek' and _TARIF_IZI.search(son)):
            t += ' ' + son
    return t.strip()

def _pitem(title, url, desc, pid, when):
    f = f'{pid}-1280.jpg' if os.path.exists(os.path.join(HERE, 'img', f'{pid}-1280.jpg')) else f'{pid}-960.jpg'
    return f'<item><title>{e(title)}</title><link>{BASE}{url}</link><guid>{BASE}{url}</guid><pubDate>{_fdp(when)}</pubDate><description>{e(f'<img src="{BASE}/img/{f}" alt="{title}"/><p>{desc}</p>')}</description><enclosure url="{BASE}/img/{f}" type="image/jpeg" length="0"/><media:content url="{BASE}/img/{f}" medium="image" type="image/jpeg"/></item>'
for i in NEWEST[:20]:
    if i in IMG:
        q = byId[i]; d = YENI[i]
        _pin.append(_pitem(f'{q["tr"]} ({short_la(q)})', f'/{i}/', _pdesc(q), i, datetime.datetime(d.year, d.month, d.day, 9, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=3)))))
for t in LIVE_T:
    if t['bitki'] in IMG: _pin.append(_pitem(t['ad'] + ' nasıl yapılır?', f'/tarif/{t["slug"]}/', t['kisa'], t['bitki'], _d0))
for k in LIVE_K:
    pid = next((x for x, _ in k['bitkiler'] if x in byId and x in IMG), None)
    if pid: _pin.append(_pitem(k['baslik'], f'/rehber/{k["slug"]}/', k['ozet'], pid, _d0))
open(os.path.join(OUT, 'pinterest.xml'), 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel><title>Bitki Tabanı</title><link>{BASE}/</link><description>Şifalı bitkiler: tarifler, rehberler ve yeni eklenen bitkiler.</description><language>tr</language>{"".join(_pin)}</channel></rss>')
def _pfeed(fn, title, desc, items):
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel><title>{e(title)}</title><link>{BASE}/</link><description>{e(desc)}</description><language>tr</language>{"".join(items)}</channel></rss>')
def _pimg(title, url, desc, img, when):
    _t = 'image/png' if img.lower().endswith('.png') else 'image/jpeg'
    return f'<item><title>{e(title)}</title><link>{BASE}{url}</link><guid>{BASE}{url}#{img.rsplit("/",1)[-1]}</guid><pubDate>{_fdp(when)}</pubDate><description>{e(f'<img src="{BASE}{img}" alt="{title}"/><p>{desc}</p>')}</description><enclosure url="{BASE}{img}" type="{_t}" length="0"/><media:content url="{BASE}{img}" medium="image" type="{_t}"/></item>'
# katalogun tamamı (her bitki bir pin)
_pfeed('pinterest-katalog.xml', 'Bitki Tabanı: şifalı bitkiler kataloğu', 'Her şifalı bitki: ne işe yarar, kanıtı ve uyarıları.',
       [_pitem(f'{q["tr"]} ({short_la(q)}): ne işe yarar, kimler kullanmamalı?', f'/{q["id"]}/', _pdesc(q), q['id'], _d0) for q in P if q['id'] in IMG])
# botanik çizimler (Köhler/Thomé levhaları)
_pfeed('pinterest-cizim.xml', 'Bitki Tabanı: botanik çizimler', 'Köhler ve Thomé’nin 19. yüzyıl tıbbi bitki levhaları.',
       [_pimg(f'{byId[k.split(":")[0]]["tr"]} botanik çizimi ({short_la(byId[k.split(":")[0]])})', f'/{k.split(":")[0]}/', (v.get('artist') or '') + '. ' + byId[k.split(":")[0]]['ilginc'], f'/img/tanima/{k.split(":")[0]}-cizim.jpg', _d0)
        for k, v in sorted(TANIMA.items()) if k.endswith(':cizim') and isinstance(v, dict) and k.split(':')[0] in byId])
# kültür köprüleri (iki bitkinin fotoğrafı yan yana)
def _kop_dosya(br):
    return '%s-%s' % (br['a'], br['b']) if br.get('b') else br['a']
_pfeed('pinterest-kopru.xml', 'Bitki Tabanı: kültür köprüleri',
       'Birbirinden uzak kültürler, aynı bitki ya da aynı molekül etrafında.',
       [_pimg(br['t'], '/kopruler/', duz(br['d']), f'/img/kopru-pin/{_kop_dosya(br)}.jpg', _d0)
        for br in BR if os.path.exists(os.path.join(HERE, 'img', 'kopru-pin', _kop_dosya(br) + '.jpg'))])

# bitki tanıma (çiçek fotoğrafıyla dikey kart; fotoğrafçı ve lisans kartın üstünde)
_pfeed('pinterest-tanima.xml', 'Bitki Tabanı: bitkiler çiçeğiyle nasıl tanınır',
       'Her bitkinin çiçeği, Latincesi ve familyası; kaynaklı kayda bağlı.',
       [_pimg(f'{q["tr"]} nasıl tanınır? ({short_la(q)})', f'/{q["id"]}/',
              re.sub(r'\s*\[\d+\]', '', duz(q.get('ilginc') or '')),
              f'/img/cicek-pin/{q["id"]}.jpg', _d0)
        for q in P if os.path.exists(os.path.join(HERE, 'img', 'cicek-pin', q['id'] + '.jpg'))])

# tarifler (dikey kart: tarifler zaten pinterest.xml'de ama yatay bitki fotoğrafıyla;
# bu besleme ölçü, süre ve adımların okunduğu dikey kartı veriyor)
_pfeed('pinterest-tarif.xml', 'Bitki Tabanı: bitki çayı ve şifalı bitki tarifleri',
       'Ölçüsü ve süresiyle: hangi bitki nasıl demlenir, nasıl pişirilir.',
       [_pimg(f'{t["ad"]} — ölçüsü ve süresiyle tarif', f'/tarif/{t["slug"]}/', t['kisa'],
              f'/img/tarif-pin/{t["slug"]}.jpg', _d0)
        for t in LIVE_T if os.path.exists(os.path.join(HERE, 'img', 'tarif-pin', t['slug'] + '.jpg'))])

# kilim motifleri (Pinterest için dikey 1000x1500 kartlar)
_pfeed('pinterest-motif.xml', 'Bitki Tabanı: kilim motifleri ve semboller',
       'Anadolu kilim motifleri: anlamı, yöresi ve eşleştiği bitkiler. Çizimler CC BY-SA 4.0.',
       [_pimg(f'{mo["ad"]} motifi — {mo.get("bolge", "")} kilim sembolü'.strip(' —'),
              f'/semboller/{mo["slug"]}/',
              re.sub(r'\s*\[\d+\]', '', duz(mo['kisa'])).strip(),
              f'/img/pin/{mo["slug"]}.png', _d0)
        for mo in MOTIFLER if os.path.exists(os.path.join(HERE, 'img', 'pin', mo['slug'] + '.png'))])

# botanik duvar kâğıdı (Köhler/Thomé levhaları, kamu malı; tek levha tek pin)
# Değer görselin kendisinde: insan ekranına koymak için kaydeder. Izgaraya
# koymak bunu öldürüyordu — her levha 300 piksele düşüyordu.
def _duvar_desc(q):
    v = TANIMA.get(q['id'] + ':cizim') or {}
    a = duz(v.get('artist') or '').split(',')[0].strip()
    p = ['%s (%s), %s familyası.' % (q['tr'], short_la(q), q['fam'].split(' ')[0])]
    if a:
        p.append('19. yüzyıl botanik levhası: %s. Kamu malı, serbestçe kullanılır.' % a)
    p.append(_ilk_cumle(q.get('ilginc')))
    return ' '.join(x for x in p if x)

_pfeed('pinterest-duvar.xml', 'Bitki Tabanı: botanik duvar kâğıtları',
       'Köhler ve Thomé’nin 19. yüzyıl tıbbi bitki levhaları, telefon ve masaüstü için. Kamu malı.',
       [_pimg('%s duvar kâğıdı (%s)' % (q['tr'], short_la(q)), f'/{q["id"]}/',
              _duvar_desc(q), f'/img/duvar-pin/{q["id"]}.jpg', _d0)
        for q in P
        if os.path.exists(os.path.join(HERE, 'img', 'duvar-pin', q['id'] + '.jpg'))])

# şikâyet ızgaraları (bir pinde o derde kayıtlı bitkilerin tamamı; pin
# /rehber/<slug>/ sayfasına iniyor, ızgara o sayfanın kendi listesinden kuruluyor)
_pfeed('pinterest-sikayet.xml', 'Bitki Tabanı: derde göre bitkiler',
       'Hangi şikâyette hangi bitki kullanılıyor: kaynaklı kayıtlar, kanıt düzeyi ve uyarılarıyla.',
       [_pimg(k['baslik'], f'/rehber/{k["slug"]}/', duz(k['ozet']),
              f'/img/sikayet-pin/{k["slug"]}.jpg', _d0)
        for k in LIVE_K if os.path.exists(os.path.join(HERE, 'img', 'sikayet-pin', k['slug'] + '.jpg'))])

# kavramlar ve kültür
_pfeed('pinterest-kultur.xml', 'Bitki Tabanı: şamanizm, ritüel ve kavramlar', 'Bitkilerle ilgili kavramlar, ritüeller ve semboller.',
       [_pitem(f'{k["ad"]} nedir? {k["kisa"]}'[:100], f'/kavram/{k["slug"]}/', k['kisa'], k['bitki'], _d0) for k in KAV if k['bitki'] in IMG] + [_pimg(h['baslik'][:100], f'/hikaye/{h["slug"]}/', h['post'][:300], f'/img/hikaye/{h["slug"]}.jpg', _d0) for h in HIK if os.path.exists(os.path.join(HERE, 'img', 'hikaye', h['slug'] + '.jpg'))])

# ---------- bülten sayfaları ve kayıt hediyeleri ----------
_bscript = '<script src="/assets/bulten.js" defer></script>'
write('/bulten/', page('Bitki Tabanı bülteni: her pazar haftanın bitkileri | Bitki Tabanı', 'Haftada bir e-posta: yeni eklenen şifalı bitkiler, bir rehber ve bir tarif. Kaydolunca yazdırılabilir bitki–ilaç etkileşimi kartı hediye.', '/bulten/',
      f'''<header class="page-head"><span class="eyebrow">Bülten</span><h1>Her pazar, haftanın bitkileri</h1><p>Haftada yalnızca bir e-posta: o hafta kataloğa eklenen bitkiler, bir “derde göre” rehber ve bir çay tarifi. Reklam yok, adresin kimseyle paylaşılmaz, tek tıkla çıkabilirsin.</p></header>
<section class="sec"><h2>Kaydolunca hediye</h2><ul class="otherlist"><li><b>Bitki–ilaç etkileşimi kartı:</b> kan sulandırıcı, tansiyon, şeker ilacı ya da antidepresan kullananların dikkat etmesi gereken bitkiler, tek sayfada.</li><li><b>Hamilelikte dikkat listesi:</b> hamilelikte ve emzirirken kullanılmaması gereken bitkiler, buzdolabına asılacak boyutta.</li></ul></section>
{abone('bulten-sayfasi', 'Bültene kaydol', 'E-posta adresini yaz; gelen e-postadaki bağlantıya tıklayınca kaydın tamamlanır.', kurs=False)}
<p>Yeni başlıyorsanız: <a href="/kurs/">7 günlük ücretsiz e-posta kursu “Şifalı bitkilere başlangıç” →</a></p>''', '', narrow=True, scripts=_bscript))
from kurs import DERSLER
write('/kurs/', page('Ücretsiz e-posta kursu: Şifalı bitkilere başlangıç | Bitki Tabanı', '7 gün boyunca her sabah kısa ve görsel bir ders: kanıtı okumak, doğru demlemek, güvenli kullanmak, doğada toplamak ve kültürler arası bağlar. Ücretsiz.', '/kurs/',
      f'''<header class="page-head"><span class="eyebrow">Ücretsiz · 7 gün · e-posta</span><h1>Şifalı bitkilere başlangıç</h1><p>Yedi gün boyunca her sabah e-postana kısa, görsel bir ders ve küçük bir görev gelir. Sonunda bir bitki çayını bilinçli seçmeyi, güvenli kullanmayı ve internette okuduğun bir iddiayı kontrol etmeyi öğrenmiş olursun.</p></header>
<section class="sec"><h2>Dersler</h2><ol class="start">{"".join(f'<li><b>{e(d["baslik"])}</b>: {e(d["ozet"])}</li>' for d in DERSLER)}</ol></section>
{abone('kurs-sayfasi', 'Kursa kaydol', 'E-posta adresini yaz; gelen e-postadaki bağlantıya tıklayınca ilk ders hemen gelir.')}''', '', narrow=True))
GUIDE_URLS.append('/kurs/')
write('/bulten/onaylandi/', page('Kaydın tamamlandı | Bitki Tabanı', 'Bitki Tabanı bültenine kaydın tamamlandı.', '/bulten/onaylandi/',
      '''<header class="page-head"><span class="eyebrow">Bülten</span><h1>Teşekkürler, kaydın tamamlandı 🌿</h1><p>Kursa kaydolduysanız ilk ders birkaç dakika içinde e-postanızda; değilseniz ilk bülten pazar günü gelecek. Söz verdiğimiz iki hediye burada; yazdırmak için sayfayı açıp tarayıcının “Yazdır” ya da “PDF olarak kaydet” seçeneğini kullan.</p></header>
<section class="sec"><p><a class="cta" href="/indir/etkilesim-karti/">Bitki–ilaç etkileşimi kartı →</a></p><p><a class="cta" href="/indir/hamilelik-listesi/">Hamilelikte dikkat listesi →</a></p></section>''', '', narrow=True, extra='<meta name="robots" content="noindex, follow">'))
write('/bulten/ayrildiniz/', page('Bültenden ayrıldın | Bitki Tabanı', 'Bitki Tabanı bülteninden ayrıldın.', '/bulten/ayrildiniz/',
      '<header class="page-head"><span class="eyebrow">Bülten</span><h1>Bültenden ayrıldın</h1><p>E-posta adresin listemizden tamamen silindi; bir daha e-posta almayacaksın. Fikrini değiştirirseniz <a href="/bulten/">yeniden kaydolabilirsin</a>.</p></header>', '', narrow=True, extra='<meta name="robots" content="noindex, follow">'))
_kart = ''.join(f'<div class="kart-g"><h2>{e(ad)}</h2><p>{", ".join(e(byId[pid]["tr"]) for pid, _, _ in sorted(etk_by[c], key=lambda x: _trkey(byId[x[0]]["tr"])))}</p></div>' for c, ad, _ in ILAC if etk_by[c] and c != 'tum')
write('/indir/etkilesim-karti/', page('Bitki–ilaç etkileşimi kartı (yazdırılabilir) | Bitki Tabanı', 'Yazdırılabilir bitki–ilaç etkileşimi kartı.', '/indir/etkilesim-karti/',
      f'''<article class="kart"><header><p class="eyebrow">Bitki Tabanı · yazdırılabilir kart</p><h1>Bu ilacı kullanıyorsanız, bu bitkilere dikkat</h1><p>Aşağıdaki bitkilerle, yanındaki ilaç grubu arasında etkileşim bildirilmiştir. Liste eksiksiz değildir; bir bitkisel ürüne başlamadan önce eczacına sorun. İlacını kendi başına bırakma.</p></header>
<div class="kart-grid">{_kart}</div><footer><p>Ayrıntılar ve kaynaklar: bitkitabani.com/rehber/ilac-etkilesimi · Zehir Danışma: 114 · Tıbbi tavsiye değildir.</p></footer></article>
<p class="noprint"><button type="button" class="learn" data-yazdir>Yazdır / PDF olarak kaydet</button></p>''', '', narrow=True, extra='<meta name="robots" content="noindex, follow">'))
write('/indir/hamilelik-listesi/', page('Hamilelikte dikkat listesi (yazdırılabilir) | Bitki Tabanı', 'Yazdırılabilir hamilelikte dikkat listesi.', '/indir/hamilelik-listesi/',
      f'''<article class="kart"><header><p class="eyebrow">Bitki Tabanı · yazdırılabilir liste</p><h1>Hamilelikte ve emzirirken dikkat edilecek bitkiler</h1><p>Bu bitkilerin güvenlik notunda hamilelik ya da emzirme için ayrıca uyarı vardır. Listede olmayan bir bitki de güvenli demek değildir; yemekteki miktarı aşan her bitkisel ürün için hekimine danış.</p></header>
<ul class="kart-list">{"".join(f'<li><b>{e(p["tr"])}</b>: {e(t)}</li>' for p, t in preg)}</ul><footer><p>Ayrıntılar ve kaynaklar: bitkitabani.com/rehber/hamilelik-emzirme · Tıbbi tavsiye değildir.</p></footer></article>
<p class="noprint"><button type="button" class="learn" data-yazdir>Yazdır / PDF olarak kaydet</button></p>''', '', narrow=True, extra='<meta name="robots" content="noindex, follow">'))
GUIDE_URLS.append('/bulten/')

# ---------- 404, robots, sitemap, favicon ----------
nf = '<header class="page-head"><span class="eyebrow">404</span><h1>Bu sayfa bulunamadı</h1><p>Aradığın kayıt taşınmış ya da adres yanlış yazılmış olabilir.</p></header><section class="sec" id="nfs" hidden><h2>Bunu mu arıyordun?</h2><ul class="otherlist" id="nfList"></ul></section><p><a class="cta" id="nfSearch" href="/katalog/">Katalogda ara →</a></p>' + f'<script type="application/json" id="nfData">{json.dumps([[p["id"], p["tr"], p["la"]] for p in P] + [["kopruler/" + slug_of(x), x["t"], ""] for x in BR], ensure_ascii=False)}</script><script src="/assets/404.js" defer></script>'
open(os.path.join(OUT,'404.html'),'w',encoding='utf-8').write(page('Sayfa bulunamadı | Bitki Tabanı','Sayfa bulunamadı.','/404.html',nf,'', narrow=True))
_rules = 'Allow: /\nDisallow: /secim/\nDisallow: /api/\nDisallow: /hesap/\nDisallow: /*?\n'
_ai = ['Googlebot', 'Google-Extended', 'Bingbot', 'YandexBot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'Perplexity-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'Applebot', 'Applebot-Extended', 'DuckAssistBot', 'meta-externalagent', 'CCBot']
open(os.path.join(OUT,'robots.txt'),'w').write('# Bitki Tabanı arama motorlarına ve yapay zekâ asistanlarına açıktır; alıntı yaparken kaynak göster.\n# Özet: ' + BASE + '/llms.txt\n\n' + ''.join(f'User-agent: {a}\n' for a in _ai) + _rules + '\nUser-agent: *\n' + _rules + f'\nSitemap: {BASE}/sitemap.xml\n')
import build_en
EN_URLS = build_en.run(globals())
# ---------- /istatistik/ : sitenin kendi rakamları ----------
from istatistik import ARAMA as _AR
import importlib.util as _ilu
_rs = _ilu.spec_from_file_location('_refs_ist', os.path.join(HERE, 'refs.py')); _RF = _ilu.module_from_spec(_rs); _rs.loader.exec_module(_RF)
_kan = collections.Counter(p['kanit'] for p in P)
_guv = collections.Counter(p['guv'] for p in P)
_bol = collections.Counter(b for p in P for b in p['bolge'])
_ema = sum(1 for p in P if p['id'] in _RF.EMA); _ncc = sum(1 for p in P if p['id'] in _RF.NCCIH); _oth = sum(1 for p in P if p['id'] in _RF.OTHER)
_yas = sum(1 for p in P if (p.get('yasal') or '').strip())

def _bar(baslik, sayilar, toplam):
    satir = ''.join(f'<tr><th scope="row">{e(ad)}</th><td>{n}</td><td>%{round(100 * n / toplam)}</td></tr>' for ad, n in sayilar)
    return f'<table class="ist"><caption>{e(baslik)}</caption><thead><tr><th scope="col">Düzey</th><th scope="col">Kayıt</th><th scope="col">Pay</th></tr></thead><tbody>{satir}</tbody></table>'

_sorgu = ''.join(f'<tr><th scope="row">{e(q)}</th><td>{g}</td><td>{k}</td><td>{t}</td></tr>' for q, g, k, t in _AR['sorgular'])

IST = f'''{_crumbs(('/hakkinda/', 'Hakkında'), ('/istatistik/', 'Rakamlar'))}
<header class="page-head"><span class="eyebrow">Açık rakamlar · {e(_AR["tarih"])}</span><h1>Bitki Tabanı rakamlarla</h1><p class="lede">Bu sayfa sitenin kendi ölçümlerini olduğu gibi yayımlar: ne kadar kayıt var, kaçı hangi kanıt düzeyinde, arama motorundan kaç kişi geliyor. İyi görünen rakamlar kadar görünmeyenler de burada; bir veri tabanının güvenilirliği kendi sayılarını saklamamasıyla da ölçülür.</p></header>

<section class="sec"><h2>Kapsam</h2>
<ul class="ist-kutu">
<li><b>{len(P)}</b> bitki kaydı</li>
<li><b>{len(_bol)}</b> bölge</li>
<li><b>{len(MOTIFLER)}</b> motif sayfası</li>
<li><b>{len(HIK)}</b> halk hekimliği hikâyesi</li>
<li><b>{len(YORE_SAYFA)}</b> yöre sayfası</li>
<li><b>{_yas}</b> kayıtta Türkiye’deki yasal durum notu</li>
</ul>
<p class="muted-s">Bölge dağılımı: {", ".join(f"{e(REG[b]['ad'])} {n}" for b, n in _bol.most_common() if b in REG)}. Bir bitki birden çok bölgede sayılabilir.</p></section>

<section class="sec"><h2>Kanıt ve güvenlik dağılımı</h2>
<p>Her kullanım aynı ağırlıkta değil. Kanıt düzeyi, o kullanımın hakemli klinik çalışmaya mı yoksa geleneksel aktarıma mı dayandığını söyler.</p>
{_bar('Kanıt düzeyi', [(KANIT[k]['ad'], _kan[k]) for k in ('klinik', 'sinirli', 'geleneksel') if _kan[k]], len(P))}
{_bar('Güvenlik düzeyi', [(GUV[g], _guv[g]) for g in ('dusuk', 'orta', 'yuksek') if _guv[g]], len(P))}
<p class="muted-s">Klinik kanıtlı kayıt sayısının düşük olması bir eksiklik değil, alanın gerçeği: bitkisel kullanımların çoğu kontrollü insan çalışmasıyla sınanmamıştır. Sitenin işi bunu gizlemek değil, etiketlemek.</p></section>

<section class="sec"><h2>{UI.KAYNAKLAR}</h2>
<ul class="ist-kutu">
<li><b>{_ema}</b> kayıtta EMA–HMPC monografı</li>
<li><b>{_ncc}</b> kayıtta NCCIH özeti</li>
<li><b>{_oth}</b> kayıtta ek hakemli ya da resmî kaynak</li>
</ul>
<p class="muted-s">Her kaydın ayrıca botanik kaydı (Kew POWO) ve Anadolu kayıtlarının çoğunda Baytop referansı var. Wikipedia kaynak olarak kullanılmıyor.</p></section>

<section class="sec"><h2>Aramadan gelen trafik</h2>
<p class="muted-s">Google Search Console, {e(_AR["donem"])}, {e(_AR["tarih"])} itibarıyla. Site {e(_AR["kuruldu"])} tarihinde kuruldu.</p>
<ul class="ist-kutu">
<li><b>{_AR["gosterim"]:,}</b> gösterim</li>
<li><b>{_AR["tiklama"]}</b> tıklama</li>
<li><b>{e(_AR["to"])}</b> tıklama oranı</li>
<li><b>{e(_AR["konum"])}</b> ortalama konum</li>
<li><b>{_AR["dizinli"]}</b> dizinlenen sayfa</li>
</ul>
<p>Ortalama konum 16,8, yani ikinci sayfa; orada %0,5–1 tıklama oranı olağandır. Yani buradaki düşük oran bir arıza göstergesi değil, yeni bir sitenin henüz ilk sayfaya çıkamamış olmasının sonucu.</p>
<h3>En çok gösterim alan sorgular</h3>
<table class="ist"><thead><tr><th scope="col">Sorgu</th><th scope="col">Gösterim</th><th scope="col">Konum</th><th scope="col">Tıklama</th></tr></thead><tbody>{_sorgu}</tbody></table>
<p class="muted-s">Sıfır tıklamalı satırlar da burada duruyor. En yüksek orana sahip sorgu “mersin yaprağının zararları”: sekiz gösterim, iki tıklama. İnsanlar bir bitkinin ne işe yaradığından çok zararını merak ediyor.</p></section>

<section class="sec"><h2>Bu rakamların söylemediği</h2>
<ul>
<li>Sunucu kayıtlarındaki sayfa görüntüleme sayısı (28 binin üzerinde) insan trafiği değildir; büyük bölümü arama motoru ve yapay zekâ tarayıcısıdır. İnsan ölçüsü olarak Search Console tıklaması alınır.</li>
<li>Gösterim, birinin sayfayı gördüğü anlamına gelmez; arama sonucunun ekranda belirmesi yeterlidir.</li>
<li>Bu sayfadaki arama verileri elle güncellenir; kapsam ve dağılım rakamları her derlemede veriden yeniden hesaplanır.</li>
</ul></section>

<section class="sec"><h2>Veriye kendin bak</h2><p>Kayıtların tamamı CSV ve JSON olarak indirilebilir, kalıcı kimliğiyle birlikte: <a href="/yontem/#veri-seti">veri seti</a>. Yöntem ve kanıt düzeylerinin nasıl verildiği: <a href="/yontem/">Yöntem, kaynaklar ve veri</a>.</p></section>'''
write('/istatistik/', page('Bitki Tabanı rakamlarla: kapsam, kanıt dağılımı ve arama verisi | Bitki Tabanı',
      f'Bitki Tabanı’nın kendi ölçümleri: {len(P)} kaydın kanıt ve güvenlik dağılımı, kaynak sayıları ve Google Search Console verileri.',
      '/istatistik/', IST, 'about', narrow=True,
      extra='<meta name="robots" content="noindex, nofollow">'))
# Sayfa canlı kalır ama ziyaretçiye gösterilmez: menüde yok, hiçbir sayfadan
# bağlantısı yok, sitemapte yok ve aramaya kapalı. Adresi bilen açabilir.


# ---------- gözden geçiren eczacı çağrısı ----------
ECZ_YOL = '/eczaci-cagrisi/'
ECZ_BAS = UI.ECZACI_BASLIK
ECZ_OZET = 'Bitki Tabanı’nın güvenlik, etkileşim ve kontrendikasyon bölümlerini mesleki gözle değerlendirecek beş eczacıyı davet ediyoruz. Son başvuru 31 Ocak 2027.'
ECZ_ALAN = ['Fark etmez', 'İlaç etkileşimleri', 'Toksikoloji', 'Fitoterapi', 'Farmakognozi']
ecz = f'''{crumbs((ECZ_YOL, 'Eczacı çağrısı'))}
<article class="sheet">
<header class="page-head"><span class="eyebrow">Çağrı · son başvuru 31 Ocak 2027</span><h1>{ECZ_BAS}</h1>
<p>{ECZ_OZET}</p></header>
<section class="sec"><p>Bitki Tabanı, şifalı ve ritüel bitkilerin açık erişimli bir kaydıdır. Her kayıt kaynağıyla, kanıt düzeyiyle ve gerektiğinde Türkiye’deki yasal durumuyla birlikte yayımlanır. Sitede reklam bulunmaz, herhangi bir ürün satılmaz. İçerik CC BY-SA 4.0 lisanslıdır ve veri setinin DOI’si vardır.</p>
<p>Kataloğun en hassas bölümü güvenlik katmanıdır. Bir bitkinin hangi ilaçlarla etkileşebileceğini, kimlerin kullanmaması gerektiğini, hangi hazırlanış biçimlerinde risk taşıdığını güvenilir kaynaklara dayanarak yazıyoruz. Mesleğin içinden bakan bir değerlendirmenin bundan farklı bir karşılığı olduğunu biliyoruz.</p>
<p><b>Bu nedenle beş eczacıyı, bu bölümleri gözden geçirmeye davet ediyoruz.</b></p></section>
<section class="sec"><h2>Katkıda bulunan eczacılara sunduklarımız</h2>
<ul class="duz-list">
<li>Değerlendirdiğiniz her kaydın altında adınız, unvanınız ve gözden geçirme tarihi yer alır.</li>
<li>Sitede size ait bir gözden geçiren sayfası açılır; dilerseniz uzmanlık alanınız ve mesleki profilinize bağlantı eklenebilir.</li>
<li>Adınız sayfalara yapılandırılmış veri olarak işlenir, böylece arama motorları ve yapay zekâ sistemleri için okunabilir hâle gelir.</li>
<li>İçerik CC BY-SA 4.0 lisanslı, veri setinin DOI’si var ve kayıtların adresi değişmiyor; katkınız kalıcıdır ve atıf verilebilir.</li>
<li>Değerlendirmeniz metin üzerinde bağlayıcıdır; bir bölümü hatalı bulursanız düzeltilir, düzeltilmezse adınız o sayfada yer almaz.</li>
<li>Kayıtlar ilgi alanınıza göre dağıtılır: ilaç etkileşimleri, toksikoloji, fitoterapi veya farmakognozi.</li>
</ul>
<p>Mevzuat gereği eczane adı, adresi ve iletişim bilgisi yayımlanmaz. Sitede yer alan, kişisel mesleki kimliğinizdir.</p></section>
<section class="sec"><h2>Katkının kapsamı</h2><p>Yüksek riskli olarak sınıflandırdığımız 39 kaydın güvenlik, etkileşim ve kontrendikasyon bölümleri gözden geçirilecek. Kişi başına sekiz kayıt düşmektedir ve değerlendirmeler şubat ayı içinde, kendi programınıza göre yapılabilir.</p></section>
<section class="sec"><h2>Değerlendirmenizin sınırı</h2><p>Adınız yalnızca güvenlik, etkileşim ve kontrendikasyon bölümlerinin altında görünür. Kültürel ve etnobotanik içerik, ritüel katmanı, kanıt düzeyi etiketleri ve yasal durum bilgisi değerlendirmenizin kapsamı dışında kalır. Bu ayrım ilgili sayfalarda da açıkça belirtilir.</p></section>
<section class="sec"><h2>Gönüllülük esası</h2><p>Çalışma gönüllülük esasına dayanır; katkıda bulunanlardan ücret talep edilmez, kendilerine ödeme yapılmaz. Bu çalışmanın hakemli bir yayın katkısı niteliği taşımadığını ve sertifika düzenlenmediğini başvuru öncesinde belirtmek isteriz.</p>
<p>Başvurularda eczacı odası kaydı teyit edilir. Son başvuru tarihi <b>31 Ocak 2027</b>’dir.</p></section>
<section class="sec" id="basvuru"><h2>Başvuru</h2>
<form class="katki-form ecz-form" data-ok="Başvurunuz ulaştı, teşekkürler. İlk temasta eczacı odası kaydı teyit edilecek.">
<input type="hidden" name="tur" value="eczaci">
<label>Ad ve soyad <input name="ad" maxlength="60" required autocomplete="name"></label>
<label>İncelemek istediğiniz alan <select name="alan">{"".join(f'<option>{a}</option>' for a in ECZ_ALAN)}</select></label>
<label>Telefon <input name="tel" type="tel" maxlength="30" required autocomplete="tel"></label>
<label>E-posta <input name="eposta" type="email" maxlength="120" required autocomplete="email"></label>
<input name="hp" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<button type="submit" class="cta">Başvur</button> <span class="katki-durum muted-s" role="status"></span></form>
<p class="muted-s">Verdiğiniz telefon ve e-posta yalnızca başvurunuzun değerlendirilmesi ve sizinle iletişim kurulması için kullanılır; sitede yayımlanmaz, üçüncü kişilerle paylaşılmaz ve talep etmeniz hâlinde silinir. Ayrıntı: <a href="/gizlilik/">gizlilik</a>.</p>
<p class="muted-s">Dilerseniz doğrudan yazabilirsiniz: <a href="mailto:iletisim@bitkitabani.com">iletisim@bitkitabani.com</a></p></section>
</article>'''
_ecz_ld = {"@context":"https://schema.org","@type":"WebPage","name":ECZ_BAS,"url":BASE+ECZ_YOL,"inLanguage":"tr","description":ECZ_OZET,
           "datePublished":CONTENT_DATE,"author":AUTHOR,"isPartOf":{"@type":"WebSite","name":"Bitki Tabanı","url":BASE+"/"}}
write(ECZ_YOL, page(f'{ECZ_BAS} | Bitki Tabanı', ECZ_OZET[:158], ECZ_YOL, ecz, 'about',
      '<script src="/assets/katki.js" defer></script>', narrow=True, image=BASE + '/img/kapak-eczaci-cagrisi.jpg',
      extra=lds(_ecz_ld, crumb_ld((ECZ_YOL, 'Eczacı çağrısı')))))

urls = ['/', '/katalog/', '/kultur/', '/kopruler/', '/gunun-bitkisi/', '/yeni/', '/hakkinda/', '/yontem/', '/gizlilik/', ECZ_YOL] + [f'/kopruler/{slug_of(x)}/' for x in BR] + FAM_URLS + [f'/{p["id"]}/' for p in P] + GUIDE_URLS + EN_URLS
_MOTIF_SLUG = {m['slug'] for m in MOTIFLER}
def _imgtag(u):   # görsel site haritası: bitki sayfalarına fotoğraflarını ekle
    pid = u.strip('/').split('/')[-1]
    if u.startswith('/semboller/') and pid in _MOTIF_SLUG:
        return f'<image:image><image:loc>{BASE}/img/motif/{pid}.svg</image:loc></image:image>'
    if pid not in IMG or pid not in byId: return ''
    f = f'{pid}-1280.jpg' if os.path.exists(os.path.join(HERE, 'img', f'{pid}-1280.jpg')) else f'{pid}-960.jpg'
    return f'<image:image><image:loc>{BASE}/img/{f}</image:loc></image:image>'
urls = [u for u in urls if u != '/familya/amaranthaceae/']   # Eda'nın kararı, 22 Kasım
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{(LOCAL_DAY.isoformat() if u in ('/', '/gunun-bitkisi/', '/oyun/', '/yeni/', '/katalog/', '/en/', '/en/catalog/') else max(CONTENT_DATE, YENI[u.strip('/').split('/')[-1]].isoformat()) if u.strip('/').split('/')[-1] in YENI else CONTENT_DATE)}</lastmod>{_imgtag(u)}</url>\n' for u in urls) + '</urlset>\n')
# ---------- llms.txt: yapay zekâ asistanları için özet ve tam metin ----------
def _md_plant(p, full=False):
    pid = p['id']; L = [f'## {p["tr"]} ({short_la(p)})', '', f'URL: {BASE}/{pid}/', f'Familya: {p["fam"]} · Bölge: {", ".join(REG[r]["ad"] for r in p["bolge"])} · Kullanılan kısım: {p["kisim"]}',
        f'Bilimsel kanıt: {KANIT[p["kanit"]]["ad"]} · Güvenlik: {GUV[p["guv"]]}' + (f' · Türkiye’de: {YASAL_AD[YASAL[pid][0]]}' if pid in YASAL else ''), '']
    if not full:
        return L[:4] + ['']
    L += ['### Geleneksel kullanım'] + [f'- {w}: {duz(t)}' for w, t in p['kul']] + ['', '### Hazırlama', duz(p['haz']), '', '### Araştırmalar ne gösteriyor', duz(p['bilim']), '', '### Güvenlik', duz(p['guvNot']), '']
    if pid in ETK: L += ['### İlaç etkileşimleri'] + [f'- {g}: {duz(w)}' for g, w in ETK[pid]] + ['']
    if pid in DERIN: L += ['### İddialar ve kanıt'] + [f'- {i}: {KAN_AD[k]}. {n}' for i, k, n in DERIN[pid]['iddia']] + ['']
    ek = EK.get(pid, {})
    if ek: L += ['### Doğada', f'Nerede yetişir: {ek.get("yetisme","")}', f'Toplama mevsimi: {ek.get("mevsim","")}', f'Yöresel adlar: {ek.get("yoresel","")}', f'Karıştırma riski: {ek.get("karisma","")}', '']
    L += ['### İlginç bilgi', p['ilginc'], '']
    return L
_head = ['# Bitki Tabanı', '', f'> Şifalı ve ritüel bitkiler için Türkçe, kaynaklı ve ticari olmayan bir etnobotanik veri tabanı: {len(P)} bitki; Anadolu, Asya, And Dağları, Amazon ve Kuzey Amerika. Her kayıtta geleneksel kullanım, bilimsel kanıt düzeyi, güvenlik ve ilaç etkileşimleri, Türkiye’deki yasal durum ve kaynaklar yer alır. Hazırlayan: Edanaz Tınmazlar. Tıbbi tavsiye değildir.', '',
         'Alıntı yaparken lütfen bitkinin sayfasını kaynak olarak göster.', '', '## Sayfalar', f'- [Katalog]({BASE}/katalog/): bütün bitkiler, bölge, kullanım, kanıt ve güvenliğe göre', f'- [Kültür köprüleri]({BASE}/kopruler/): farklı kültürlerde benzer kullanılan bitkilerin karşılaştırması',
         f'- [Yöntem]({BASE}/yontem/): kaynaklar, kanıt düzeyleri ve güvenlik etiketleri nasıl belirlenir', f'- [Tam metin]({BASE}/llms-full.txt): bütün kayıtların düz metin hâli', f'- [English edition]({BASE}/en/): the same database in English', '', '## Bitkiler']
open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(_head + [f'- [{p["tr"]} ({short_la(p)})]({BASE}/{p["id"]}/): {GUV[p["guv"]]}, kanıt: {KANIT[p["kanit"]]["ad"].lower()}' for p in P]) + '\n\n## Kültür köprüleri\n' + '\n'.join(f'- [{x["t"]}]({BASE}/kopruler/{slug_of(x)}/): {x["d"]}' for x in BR) + '\n')
open(os.path.join(OUT, 'llms-full.txt'), 'w', encoding='utf-8').write('\n'.join(_head[:5] + ['Tıbbi tavsiye değildir. Zehirlenme şüphesinde Türkiye’de Ulusal Zehir Danışma Merkezi: 114.', ''] + [l for p in P for l in _md_plant(p, True)]))

os.makedirs(os.path.join(OUT,'assets'), exist_ok=True)
for f in os.listdir(os.path.join(HERE, 'assets')):
    _src = os.path.join(HERE, 'assets', f)
    if os.path.isdir(_src): shutil.copytree(_src, os.path.join(OUT, 'assets', f), dirs_exist_ok=True)
    else: shutil.copy(_src, os.path.join(OUT, 'assets', f))
if os.path.isdir(os.path.join(HERE, 'img')):
    shutil.copytree(os.path.join(HERE, 'img'), os.path.join(OUT, 'img'), dirs_exist_ok=True)
for f in os.listdir(os.path.join(HERE, 'kok')):   # site köküne olduğu gibi kopyalanan doğrulama dosyaları
    shutil.copy(os.path.join(HERE, 'kok', f), os.path.join(OUT, f))
_redir += '/lisans/ /yontem/#lisans 301\n/veri/ /yontem/#veri-seti 301\n/hikaye/ /blog/ 301\n/yazilar/ /blog/ 301\n/yoresel-adlar/ /yoreler/#adlar 301\n/ara/ /rehber/#ara 301\n/oyun/ / 301\n'

# Google'ın dizinlediği, artık üretilmeyen adresler. Üç kaynağı var:
#   1. 5 Kasım'daki ileri tarih sızıntısı — o sayfaların çoğu yayın tarihi
#      gelince kendiliğinden dönüyor, onlara yönlendirme gerekmiyor.
#   2. Eski familya adres biçimi: slug Türkçe adı da içeriyordu
#      ("fabaceae (baklagiller)"). Biçim düzeldi, eski adresler dizinde kaldı.
#   3. Kaldırılan ya da adı değişen sayfalar.
# Buradakiler kendiliğinden dönmeyecek olanlar; hepsi 301 ile karşılanıyor.
# ⚠️ Listeye adres eklemeden önce canlıda gerçekten 404 verdiği görülmeli:
# depoda üretilmeyen ama canlıda duran sayfalar var (/ig/ böyle — Worker'a
# ayrıca yüklenmiş, noindex bir önizleme sayfası). Depo geçmişine bakıp
# yönlendirme eklemek çalışan bir sayfayı kırabilir.
_ESKI_ADRES = [
    # Artık familya listesinde olmayanlar.
    # ⚠️ Sayfası olan familyaya yönlendirme yazılmaz: aşağıda kendiliğinden süzülüyor.
    # (Familya adları normalleştirilince bölünmüş gruplar birleşti, amaranthaceae ve
    #  burseraceae yeniden kendi sayfasını hak etti; eski kuralları 301 döndürüyordu.)
    ('/familya/amaranthaceae/', '/familya/'),
    ('/familya/burseraceae/', '/familya/'),
    ('/familya/ericaceae/', '/familya/'),
    ('/familya/meliaceae/', '/familya/'),
    # Eski slug biçimi: Latince adın yanında Türkçe adı da vardı
    ('/familya/fabaceae (baklagiller)/', '/familya/fabaceae/'),
    ('/familya/poaceae (buğdaygiller)/', '/familya/'),
    ('/familya/rosaceae (gülgiller)/', '/familya/rosaceae/'),
    # Mükerrer kayıt: çayır üçgülü ve üçgül aynı tür (Trifolium pratense);
    # içeriği üçgüle taşındı (24 Kasım 2026).
    ('/cayirucgulu/', '/ucgul/'),
    ('/en/cayirucgulu/', '/en/ucgul/'),
    # Hikâyenin slug'ı uzadı, eskisi dizinde kaldı
    ('/hikaye/hititlerin-yaklasik-bayramindan-biri-antahsum/',
     '/hikaye/hititlerin-yaklasik-bayramindan-biri-antahsum-adini/'),
]
_ESKI_ATLANAN = []
for _eski, _yeni in _ESKI_ADRES:
    # Yönlendirme, yayımlanan bir sayfanın önüne geçmemeli: /familya/amaranthaceae/
    # sayfası yeniden üretildiği hâlde eski kural yüzünden 301 dönüyordu.
    if os.path.exists(os.path.join(OUT, _eski.strip('/'), 'index.html')):
        _ESKI_ATLANAN.append(_eski); continue
    # Boşluk içeren adres yüzde kodlu yazılmalı: Cloudflare'in _redirects
    # çözümleyicisi satırı boşluktan bölüyor, çiğ boşluk derlemeyi düşürüyor
    # ("Expected exactly 2 or 3 whitespace-separated tokens").
    _redir += f'{_eski.replace(" ", "%20")} {_yeni.replace(" ", "%20")} 301\n'
if _ESKI_ATLANAN:
    print('yönlendirme atlandı (sayfası var):', ', '.join(_ESKI_ATLANAN))

# kendi sayfası kapatılan familyalar: /familya/ sayfasındaki kendi bölümlerine
_redir += ''.join(f'/familya/{fam_slug(f)}/ /familya/#{fam_slug(f)} 301\n' for f, n in sorted(FAMC.items()) if f in FAM_BILGI and n < FAM_MIN)
open(os.path.join(OUT, '_redirects'), 'w').write(_redir)
# Statik sayfalar Worker'a uğramıyor (run_worker_first yalnızca /api/* ve /ig/*),
# bu yüzden güvenlik başlıkları burada, varlık sunucusunun _headers dosyasında.
# CSP en sonda _csp() ile eklenir (satır içi betik özetleri derlemenin bütün çıktısından hesaplanır).
open(os.path.join(OUT, '_headers'), 'w').write('''/*
  Cache-Control: public, max-age=0, must-revalidate
  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin-allow-popups
/assets/*
  Cache-Control: public, max-age=3600
/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/img/*
  Cache-Control: public, max-age=2592000
/robots.txt
  Content-Type: text/plain; charset=utf-8
/llms.txt
  Content-Type: text/plain; charset=utf-8
/llms-full.txt
  Content-Type: text/plain; charset=utf-8
''')
# ---------- Instagram postları için veri (tools/ig.py okur; yayımlanmaz) ----------
os.makedirs(os.path.join(HERE, '.cache'), exist_ok=True)
json.dump({'day': LOCAL_DAY.isoformat(), 'yeni': {k: v.isoformat() for k, v in YENI.items() if k not in ARSIV},
           'kuyruk': [[q['id'], q['yayin']] for q in _K.Q],
           'kanit': {k: v['ad'] for k, v in KANIT.items()}, 'guv': GUV, 'reg': {k: v['ad'] for k, v in REG.items()}, 'takvim': {m: [q['id'] for q in sorted(_cal[m], key=lambda q: _trkey(q['tr']))] for m in _cal}, 'derin': {k: [list(x) for x in v['iddia']] for k, v in DERIN.items() if k in byId}, 'karisma': {k: v.get('karisma', '') for k, v in EK.items() if k in byId and v.get('karisma')}, 'kanad': KAN_AD,
           'p': [dict(id=p['id'], no=p['no'], tr=p['tr'], la=short_la(p), fam=p['fam'], kisim=p['kisim'], yoresel=EK.get(p['id'], {}).get('yoresel', ''), bolge=p['bolge'], kat=p['kat'], kul=p['kul'], bilim=p['bilim'], kanit=p['kanit'],
                      guv=p['guv'], guvNot=duz(p['guvNot']), ilginc=duz(p['ilginc']), yasal=(YASAL[p['id']][0] if p['id'] in YASAL else None), img=(p['id'] in IMG),
                      foto=((IMG[p['id']].get('artist') or '') + (' · ' + IMG[p['id']].get('license', '') if IMG[p['id']].get('license') else '')) if p['id'] in IMG else '') for p in P]},
          open(os.path.join(HERE, '.cache', 'ig_input.json'), 'w', encoding='utf-8'), ensure_ascii=False)
# ---------- IndexNow: yeni sayfaları Bing ve Yandex'e bildir (tools/indexnow.py gönderir) ----------
INDEXNOW_KEY = '23b565a8462d297646dd69b30ae82bcf'
open(os.path.join(OUT, INDEXNOW_KEY + '.txt'), 'w').write(INDEXNOW_KEY)
_today = [i for i in YENI if YENI[i] == LOCAL_DAY]
_inx = ['/', '/yeni/', '/gunun-bitkisi/', '/katalog/', '/rehber/', '/tarif/'] + [f'/{i}/' for i in _today] + [u for i in _today for u, _ in GLINKS.get(i, [])]
json.dump({'key': INDEXNOW_KEY, 'urls': sorted(set(BASE + u for u in _inx))}, open(os.path.join(HERE, '.cache', 'indexnow.json'), 'w'))
# ---------- QR kartlar: aktar, pazar ve atölyeler için yazdırılabilir bitki kartları ----------
# 28 Kasım 2026: segno kurulu olmadığında bu blok **sessizce** atlanıyordu.
# /kartlar/ altındaki 10 sayfa (dizin + aktar.py'deki her aktar) hiç
# yazılmıyor, build.py yine 'ok N sayfa' deyip 0 dönüyordu. CI'da segno
# kurulu (images.yml), yerelde değil — yani kapı turunda derlenen site
# canlıdakinden 10 sayfa eksik çıkıyor ve bu hiçbir yerde görünmüyordu.
# site_saglik.py de yakalamıyor: sayfa sayısı eşiğinin üstünde kalıyor.
# 24 Kasım'da yarım derlenen siteyi gönderten arıza da tam bu biçimdeydi.
# Atlanan bölüm artık ATLANAN'a yazılıyor ve sonda yüksek sesle bildiriliyor.
ATLANAN = []
try:
    import segno
    def _qr(u): return segno.make(u, error='m').svg_inline(scale=4, border=1, dark='#1C2140')
except Exception:
    _qr = None
    ATLANAN.append(('/kartlar/ (dizin + her aktar) — QR kartları',
                    'segno kurulu değil: pip install segno'))
if _qr:
    def _kart(p, k=''):
        im = f'<img src="/img/{p["id"]}-500.jpg" alt="">' if p['id'] in IMG else ''
        bil = p['ilginc'].split('. ')[0].rstrip('.') + '.'
        return (f'<article class="kart"><div class="kart-ust">{im}<div><h2>{e(p["tr"])}</h2><p class="la">{e(short_la(p))}</p>'
                f'<p class="guv {p["guv"]}">{GUV[p["guv"]]}</p></div></div><p>{e(bil)}</p>'
                f'<div class="kart-alt">{_qr(BASE + "/api/q/" + p["id"] + (("?k=" + k) if k else ""))}<p>Okut: geleneksel kullanımı, bilimsel kanıtı, güvenliği ve kaynakları.<br><b>bitkitabani.com/{p["id"]}/</b></p></div></article>')
    _KCSS = ('<style>.kartlar{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}.kart{border:1px solid #cfc4ae;border-radius:10px;padding:14px;background:#fbf7ee;color:#1c2140;break-inside:avoid;page-break-inside:avoid}'
             '.kart-ust{display:flex;gap:12px;align-items:center}.kart-ust img{width:96px;height:96px;object-fit:cover;border-radius:8px}.kart h2{margin:0;font-size:1.3rem}.kart .la{margin:2px 0;font-style:italic}.kart .guv{margin:0;font-size:.8rem}'
             '.kart-alt{display:flex;gap:12px;align-items:center;font-size:.8rem}.kart-alt svg{width:96px;height:96px;flex:none}'
             '@media print{header.site,nav,footer,.page-head,.noprint{display:none!important}body{background:#fff}.kartlar{grid-template-columns:1fr 1fr;gap:8mm}.kart{height:95mm;overflow:hidden}}</style>')
    _ks = ''.join(_kart(p) for p in P if p['guv'] != 'yuksek')
    write('/kartlar/index.html', page('Yazdırılabilir bitki kartları (QR kodlu) | Bitki Tabanı', 'Aktarlar, pazarlar ve atölyeler için QR kodlu, yazdırılabilir şifalı bitki kartları.', '/kartlar/',
          _KCSS + '<header class="page-head"><h1>Yazdırılabilir bitki kartları</h1><p>Aktar, pazar ve atölyeler için: her kartta bitkinin adı, güvenlik düzeyi, kısa bir bilgi ve okutunca sayfasına götüren bir QR kod var. Yazdır de; A4 sayfaya dört kart sığar. Yüksek riskli bitkiler bu listede yok.</p><p class="noprint"><button type="button" data-yazdir>Yazdır</button></p></header><div class="kartlar">' + _ks + '</div>', 'kat'))
    # Aktar başına kart sayfası: QR okutmaları aktar koduyla sayılır (aktar.py). Arama motorlarına kapalı.
    try:
        from aktar import AKTAR
    except Exception as _e:
        AKTAR = {}
        ATLANAN.append(('/kartlar/<aktar>/ — aktar başına kart sayfaları',
                        f'aktar.py okunamadı: {_e}'))
    for _k, _ad in AKTAR.items():
        write(f'/kartlar/{_k}/index.html', page(f'{_ad} için bitki kartları | Bitki Tabanı', 'QR kodlu, yazdırılabilir şifalı bitki kartları.', f'/kartlar/{_k}/',
              _KCSS + f'<header class="page-head"><h1>{e(_ad)} için bitki kartları</h1><p>Rafınıza ya da tezgâhınıza koyabileceğiniz ücretsiz kartlar: her kartta bitkinin adı, güvenlik düzeyi, kısa bir bilgi ve okutunca bitkinin geleneksel kullanımını, bilimsel kanıtını ve güvenlik notunu gösteren bir QR kod var. A4 sayfaya dört kart sığar. İstediğiniz kartları yazdırabilirsiniz.</p><p class="noprint"><button type="button" data-yazdir>Yazdır</button></p></header><div class="kartlar">' + ''.join(_kart(p, _k) for p in P if p['guv'] != 'yuksek') + '</div>',
              'kat', extra='<meta name="robots" content="noindex, nofollow">'))
# ---------- Eczaneler için bitki–ilaç etkileşimi kartı (yalnızca Anadolu'da kullanılan bitkiler) ----------
_ana = lambda pid: 'anadolu' in byId[pid]['bolge']
_ekart = ''.join(f'<div class="kart-g"><h2>{e(ad)}</h2><p>{", ".join(e(byId[pid]["tr"]) for pid, _, _ in sorted(etk_by[c], key=lambda x: _trkey(byId[x[0]]["tr"])) if _ana(pid))}</p></div>' for c, ad, _ in ILAC if c != 'tum' and any(_ana(pid) for pid, _, _ in etk_by[c]))
_eqr = (_qr(BASE + '/rehber/ilac-etkilesimi/') if _qr else '')
write('/indir/eczane-karti/', page('Eczaneler için bitki–ilaç etkileşimi kartı | Bitki Tabanı', 'Eczanede müşterilere verilebilecek, yazdırılabilir bitki–ilaç etkileşimi kartı.', '/indir/eczane-karti/',
      f'''<article class="kart ekart"><header><p class="eyebrow">Bitki Tabanı · eczaneler için</p><h1>Bu ilacı kullanıyorsanız, bu bitkilere dikkat</h1><p>Anadolu’da halk arasında sık kullanılan bitkilerden, yanındaki ilaç grubuyla etkileşimi bildirilenler. Liste eksiksiz değildir. Bitki çayı ya da bitkisel bir ürüne başlamadan önce eczacınıza sorun; ilacınızı kendi başınıza bırakmayın.</p></header>
<div class="kart-grid">{_ekart}</div><footer class="ekart-alt">{_eqr}<p>Bitkilerin ayrıntılı etkileşimleri ve kaynakları: <b>bitkitabani.com/rehber/ilac-etkilesimi</b><br>Zehirlenme şüphesinde Ulusal Zehir Danışma Merkezi: <b>114</b> · Tıbbi tavsiye değildir.</p></footer></article>
<p class="noprint"><button type="button" class="learn" data-yazdir>Yazdır / PDF olarak kaydet</button></p>''', '', narrow=True, extra='<meta name="robots" content="noindex, follow">'))
# ---------- Yazdırılabilir poster: en çok karıştırılan bitkiler ----------
# D8: işi görsel ayırt etme olan sayfanın çıktı alınabilir hâli (mutfağa, atölyeye, sınıfa).
def _poz_sat(d):
    """Poster satırı: zehirli bitki, (varsa) katalogdaki benzeri ve ayırt edici notlar."""
    q = byId[d['id']]
    bz = [b for b, _ in (ZBENZER.get(d['id']) or [])[:1] if b in byId]
    ikinci = (f'<div class="poz-vs" aria-hidden="true">≠</div><div class="poz-fo">{ph(byId[bz[0]], 500)}</div>') if bz else ''
    return (f'<div class="poz-sat"><div class="poz-ad"><b>{e(d["ad"])}</b>'
            f'<span class="sf {q["guv"]}">{GUV[q["guv"]]}</span><i lang="la">{e(d["lat"])}</i></div>'
            f'<div class="poz-fo">{ph(q, 500)}</div>{ikinci}'
            f'<div class="poz-not"><p><b>Neyle karıştırılır:</b> {e(d["benzer"])}</p>'
            f'<p><b>Nasıl ayırt edilir:</b> {e(d["ayirt"])}</p>'
            f'<p class="poz-bel"><b>Belirtiler:</b> {e(d["belirti"])}</p></div></div>')
_zsat = ''.join(_poz_sat(d) for d in ZKARIS if d['id'] in byId)
_zqr = (_qr(BASE + '/rehber/zehirli-bitkiler/') if _qr else '')
write('/indir/karistirilan-bitkiler/', page('Yazdırılabilir poster: en çok karıştırılan zehirli bitkiler | Bitki Tabanı',
      'Mutfağa, atölyeye ya da sınıfa asılabilecek, yazdırılabilir karıştırma posteri: zehirli bitki, benzeri ve ayırt edici özelliği.', '/indir/karistirilan-bitkiler/',
      f'''<article class="kart poz"><header><p class="eyebrow">Bitki Tabanı · yazdırılabilir</p><h1>Karıştırmayın: zehirli bitki ve benzeri</h1>
<p>Türkiye’de bitki zehirlenmelerinin önemli bir kısmı, yenen ya da şifalı bilinen bir bitkinin zehirli benzeriyle karıştırılmasından çıkıyor. Aşağıdaki çiftlerde soldaki zehirli, sağdaki karıştırıldığı bitki.</p></header>
{_zsat}
<footer class="ekart-alt">{_zqr}<p><b>Zehirlenme şüphesinde Ulusal Zehir Danışma Merkezi: 114</b> (7/24, ücretsiz). Bitkinin bir parçasını ya da fotoğrafını yanına alın; danışmadan kusturmaya çalışmayın, süt ya da yağ içirmeyin.<br>Ayrıntılar, kaynaklar ve fotoğraf künyeleri: <b>bitkitabani.com/rehber/zehirli-bitkiler</b> · Tıbbi tavsiye değildir.</p></footer></article>
<p class="noprint"><button type="button" class="learn" data-yazdir>Yazdır / PDF olarak kaydet</button></p>''', '', narrow=True, extra='<meta name="robots" content="noindex, follow">'))

write('/eczaneler/', page('Eczaneler için ücretsiz bitki–ilaç etkileşimi kartı | Bitki Tabanı', 'Eczaneler için ücretsiz, kaynaklı ve yazdırılabilir bitki–ilaç etkileşimi kartı: kan sulandırıcı, tansiyon, şeker ilacı ve antidepresan kullananlar için.', '/eczaneler/',
      '''<header class="page-head"><span class="eyebrow">Eczaneler için</span><h1>Ücretsiz bitki–ilaç etkileşimi kartı</h1><p>Bitki çayı ya da bitkisel ürün soran müşterilere verebileceğiniz tek sayfalık bir kart. Kan sulandırıcı, tansiyon, şeker, antidepresan gibi ilaç gruplarının yanında, Anadolu’da sık kullanılan ve o grupla etkileşimi bildirilen bitkiler yer alıyor. Karttaki QR kod, her bitkinin etkileşimlerini kaynaklarıyla gösteren sayfaya götürür.</p></header>
<section class="sec"><p><a class="cta" href="/assets/indir/bitki-ilac-etkilesimi-karti.pdf" download>Kartı indir (PDF, A4) →</a></p><p><a href="/indir/eczane-karti/">Kartı tarayıcıda aç</a> · <a href="/rehber/ilac-etkilesimi/">Etkileşim aracı</a></p></section>
<section class="sec"><h2>Nasıl hazırlandı</h2><p>Kart, Bitki Tabanı’ndaki bitki sayfalarının güvenlik ve ilaç etkileşimi bölümlerinden derlenir; bu bölümler EMA monografları, ABD Ulusal Tamamlayıcı ve Bütünleştirici Sağlık Merkezi (NCCIH) özetleri ve TİTCK monograflarına dayanır. Bitki Tabanı bağımsızdır; bitki ya da takviye satmaz, reklam almaz. Kartı ücretsiz basıp dağıtabilirsiniz.</p><p>Bir eksik ya da hata görürseniz <a href="/iletisim/?konu=duzeltme">bize yazın</a>.</p></section>''', '', narrow=True))
# ---------- Kültür ve ritüel ana sayfası ----------
_MO_SLUG = {m['slug']: m for m in MOTIFLER}
_kh = [('/kavram/', 'Kavramlar', 'Şamanizm, animizm, Pachamama, Hıdrellez… Her kavram bir bitkiyle, kaynaklarıyla.', 'kam-davulu'),
       ('/semboller/', 'Semboller', 'Kilim motiflerinden Shipibo kené desenlerine: çizilebilir semboller ve anlamları.', 'goz'),
       ('/kopruler/', 'Kültür köprüleri', 'Anadolu ile Amazon ve And’larda aynı işi gören bitkiler ve ritüeller, yan yana.', 'chakana'),
       ('/blog/', 'Blog', 'Halk hekimliği hikâyeleri, ritüeller, söylenceler ve şamanizm üzerine kaynaklı yazılar.', 'kus'),
       ('/takvim/', 'Ritüel takvimi', 'Nevruz, Hıdrellez, gündönümleri, Pachamama ayı: yılın dönüm noktaları ve bitkileri.', 'carkifelek')]
_khh = ''.join(f'<a class="hubcard" href="{h}"><span class="hc-art" aria-hidden="true">{motif_svg(_MO_SLUG[mo]) if mo in _MO_SLUG else ""}</span><b>{l}</b><span class="hc-d">{d}</span></a>' for h, l, d, mo in _kh)
write('/kultur/', page('Kültür ve ritüel: şamanizm, animizm, semboller ve kutsal bitkiler | Bitki Tabanı',
      'Bitkilerin kültürel ve ritüel dünyası: şamanizm, animizm, doğa kültü, semboller, kültür köprüleri ve ritüel takvimi; kaynaklarıyla.', '/kultur/',
      f'''{crumbs(('/kultur/', 'Kültür ve ritüel'))}<header class="page-head"><span class="eyebrow">Kültür ve ritüel</span><h1>Bitkiler yalnızca ilaç değildir</h1>
<p>Anadolu’da ardıç dumanıyla arınılır, dut ağacına dilek bezi bağlanır; And’larda koka yaprağı toprak anaya sunulur, Amazon’da bazı bitkilerin öğretmen olduğuna inanılır. Bu bölüm, bitkilerin insanlarla kurduğu bu ilişkiyi, onu yaşatan toplulukların adıyla ve kaynaklarıyla anlatır. Ritüel kullanım önerisi değil, kültürel bir kayıttır.</p></header>
<div class="hubcards">{_khh}</div>
<section class="sec"><h2>Son yazılar</h2><ul class="hklist dort">{"".join(_yazi_kart(y) for y in sorted(YAZILAR, key=lambda y: y["tarih"], reverse=True)[:4])}</ul><p><a class="cta" href="/blog/">Bütün yazılar ve hikâyeler →</a></p></section>''',
      'kultur', extra=lds(crumb_ld(('/kultur/', 'Kültür ve ritüel')))))
# ---------- ana sayfa (en sonda) ----------
# 89 hikâye ana sayfadan görünmüyordu; üç kartlık bir blok eklendi.
# Her kategoriden bir hikâye: en yeniden geriye, henüz temsil edilmemiş ilk
# kategoriyi taşıyan hikâye seçilir. "Halk hekimliği" ve "saha" her hikâyede
# olduğu için kategori sayılmaz.
_GENEL_ETK = {'halk-hekimligi', 'saha'}
_son_hik, _kat_gor = [], set()
for _h in reversed(HIK):
    _k = next((t for t in etiketler(_h) if t not in _GENEL_ETK and t not in _kat_gor), None)
    if _k:
        _son_hik.append((_h, _k)); _kat_gor.add(_k)
    if len(_son_hik) == 4: break
home += ('<section class="sec"><h2>Son hikâyeler</h2>'
         '<p class="sec-intro">Halk hekimliğinden kaynaklı anlatılar: bitkinin hangi yörede, kim tarafından, ne için kullanıldığı; '
         'her hikâyenin altında dayandığı kaynak var.</p>'
         f'<ul class="hklist dort">{"".join(_hik_kart(h, _ET[k]) for h, k in _son_hik)}</ul>'
         f'<p><a class="cta" href="/blog/">{len(HIK)} hikâyenin tamamı →</a></p></section>')
write('/index.html', page('Bitki Tabanı: bitki çayı ve şifalı bitkiler veri tabanı', f'{REG_LIST}’dan {len(P)} bitki — bitki çayı olarak demlenenler dâhil: geleneksel kullanım, bilimsel kanıt, güvenlik ve kaynaklar.', '/', home, 'home', '<script src="/assets/streak.js" defer></script><script src="/assets/home.js" defer></script><script src="/assets/kopru-ipucu.js" defer></script>', extra=f'<script type="application/ld+json">{json.dumps(ldsite, ensure_ascii=False)}</script>'))
# ---------- akıllı arama verisi ve sayfası ----------
import hashlib as _hl
def _cumleler(p):   # aramada gösterilecek cümleler: (etiket, sayfadaki bölüm, cümle)
    out = []
    for w, t in p['kul']:
        out += [(f'Geleneksel kullanım · {w}', 'geleneksel-kullanim', c) for c in re.split(r'(?<=[.!?])\s+', duz(t)) if len(c) > 15]
    for lab, an, t in [('Araştırmalar ne gösteriyor', 'bilim-ne-diyor', duz(p['bilim'])), ('Güvenlik', 'guvenlik', duz(p['guvNot'])), ('Hazırlama', 'hazirlama', duz(p['haz'])),
                       ('Doğada', 'dogada', ' '.join(str(EK.get(p['id'], {}).get(x, '')) for x in ('yoresel', 'mevsim')))]:
        out += [(lab, an, c) for c in re.split(r'(?<=[.!?])\s+', t or '') if len(c) > 15]
    return [list(x) for x in out]
_ara = [dict(id=p['id'], tr=p['tr'], la=short_la(p), guv=GUV[p['guv']], kisa=duz(p['kul'][0][1]).split('. ')[0][:140], c=_cumleler(p),
             t=f"{p['tr']} ({p['la']}). Diğer adları: {p['diger']}. Kullanım: {', '.join(KAT[k] for k in p['kat'])}. " + ' '.join(f'{w}: {duz(x)}' for w, x in p['kul'])[:700] + f" Bilim: {duz(p['bilim'])[:300]} Güvenlik: {GUV[p['guv']]}. {duz(p['guvNot'])[:300]}") for p in P]
_ver = _hl.sha1(json.dumps([x['t'] for x in _ara], ensure_ascii=False).encode()).hexdigest()[:12]
open(os.path.join(OUT, 'ara.json'), 'w', encoding='utf-8').write(json.dumps({'ver': _ver, 'p': _ara}, ensure_ascii=False))
# ---------- okur katkıları onay sayfası (yalnızca site sahibi; dizine eklenmez) ----------
write('/katki-onay/index.html', page('Katkı onayı | Bitki Tabanı', 'Okur katkıları', '/katki-onay/',
      '<header class="page-head"><h1>Okur katkıları</h1><p>Site formundan ve Threads yanıtlarından gelen notlar. Onayladıkların bir sonraki derlemede bitki sayfasına “Okurlardan” başlığıyla eklenir. Görmek için <a href="/hesap/">Google ile giriş yap</a>.</p>'
      '<p><label><input type="checkbox" id="kSadece" checked> Yalnızca bekleyenler</label></p></header><div id="kListe">Yükleniyor…</div>',
      'kat', '<script src="/assets/katki-onay.js" defer></script>', extra='<meta name="robots" content="noindex">'))
# ---------- tanıma görselleri kontrol sayfası (dizine eklenmez) ----------
_rows = ''.join(f'<section class="sec"><h2><a href="/{p["id"]}/">{e(p["tr"])}</a> <small>{e(p["id"])}</small></h2>{tanima_html(p["id"], h2=False) or "<p>Görsel yok.</p>"}'
                + ''.join(f'<p class="muted-s">{TANIMA_AD[t]}: bulunamadı</p>' for t in ('cizim', 'cicek', 'kuru') if TANIMA.get(f'{p["id"]}:{t}') == 'yok') + '</section>' for p in P)
write('/tanima-kontrol/index.html', page('Tanıma görselleri kontrolü | Bitki Tabanı', 'Tanıma görselleri kontrol listesi', '/tanima-kontrol/',
      '<header class="page-head"><h1>Tanıma görselleri: kontrol</h1><p>Beğenmediğin görselin bitki kimliğini ve türünü (çizim, çiçek, kuru) Claude’a yaz; yenisiyle değiştirilir.</p></header>' + _rows,
      'kat', extra='<meta name="robots" content="noindex">'))
_kimlik_uyar()
# ---------- CSP (23 Kasım): satır içi betiklerin özetleri her derlemede yeniden hesaplanır ----------
def _csp():
    import hashlib, base64, glob
    oz = set()
    for f in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
        h = open(f, encoding='utf-8').read()
        for m in re.finditer(r'<script(?![^>]*\bsrc=)([^>]*)>(.*?)</script>', h, re.S):
            if re.search(r'type="application/(ld\+)?json"', m.group(1)): continue
            oz.add("'sha256-" + base64.b64encode(hashlib.sha256(m.group(2).encode('utf-8')).digest()).decode() + "'")
        if re.search(r'\son[a-z]+="', h): raise SystemExit(f'CSP: satır içi olay işleyicisi kaldı: {f}')
    pol = ("default-src 'self'; "
           "script-src 'self' " + ' '.join(sorted(oz)) + " https://www.googletagmanager.com https://accounts.google.com https://static.cloudflareinsights.com; "
           "style-src 'self' 'unsafe-inline' https://accounts.google.com; "
           "img-src 'self' data: blob: https:; font-src 'self' data:; media-src 'self' blob: https:; "
           "connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com https://accounts.google.com https://cloudflareinsights.com https://commons.wikimedia.org https://www.wikidata.org; "
           "frame-src https://accounts.google.com https://www.youtube.com https://www.youtube-nocookie.com; "
           "object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'; upgrade-insecure-requests")
    hp = os.path.join(OUT, '_headers'); hs = open(hp).read()
    hs = hs.replace('/*\n', '/*\n  Content-Security-Policy: ' + pol + '\n', 1)
    open(hp, 'w').write(hs)
    return len(oz)
# İçerik paneli: yayımlanan görsel/video/metinleri tek sayfada toplar. Menüde yok,
# noindex. Veriyi çalışma anında /ig/ altındaki index dosyalarından çeker, derlemeye
# yük bindirmez. _csp()'den önce kopyalanır ki satır içi betiği özete girsin.
_pnl = os.path.join(HERE, 'panel.html')
if os.path.exists(_pnl):
    os.makedirs(os.path.join(OUT, 'panel'), exist_ok=True)
    shutil.copy(_pnl, os.path.join(OUT, 'panel', 'index.html'))
    print('panel sayfası yazıldı')

print('CSP', _csp(), 'satır içi betik özeti')
# İddia–kaynak bağında kopan çapa, kaynakçada olmayan kimlik: derlemeyi durdurmaz.
_ik_sorun = sum(len(_ik_denetle(byId[_i], _d, ref_items(byId[_i]))) if _i in byId else 1
                for _i, _d in IDDIA.items())
if _ik_sorun:
    print(f'UYARI — iddia–kaynak bağı: {_ik_sorun} sorun. ayrıntı için: python3 tools/iddia_denetim.py')
# Denetimden geçen ama sayfada yerine oturmayan bağ (metin başka biçimde basılıyor).
_ik_kacan = sorted((_i, _d['alan'], _d['cumle'][:70]) for _i, _b in IDDIA.items() if _i in byId
                   for _d in _b if (_i, _d.get('alan'), _d.get('cumle')) not in IK_YERLESEN)
if _ik_kacan:
    print(f'UYARI — iddia–kaynak bağı: {len(_ik_kacan)} cümlenin işareti sayfaya basılamadı.')
    for _k in _ik_kacan[:10]:
        print('  ', *_k)
# Türkçeye eklenen bir kısıtlama ya da miktar İngilizceye geçmemişse burada görünür.
# Derlemeyi durdurmaz: yarım kalan site gönderilmesin diye (24 Kasım 2026 kesintisi).
try:
    import sys as _sys, subprocess
    _k = subprocess.run([_sys.executable, os.path.join(HERE, 'kontrol_tr_en.py')],
                        capture_output=True, text=True, timeout=120)
    if _k.returncode:
        print('UYARI — Türkçe/İngilizce eşitliği:', _k.stdout.strip().split(chr(10))[0])
        print('  ayrıntı için: python3 kontrol_tr_en.py')
except Exception as _e:
    print('UYARI — tr/en kontrolü çalıştırılamadı:', _e)

if ATLANAN:
    print()
    for _b, _n in ATLANAN:
        print(f'⚠ ATLANDI {_b} — {_n}')
    print('⚠ Bu derleme EKSİKTİR: yukarıdaki sayfalar yazılmadı. Canlıda duran '
          'sayfalar olabilir; bu çıktıyı site/ olarak commit etmek onları SİLER.')
    print(f'eksik {len(urls)} sayfa ({len(ATLANAN)} bölüm atlandı)')
else:
    print('ok', len(urls), 'sayfa')

