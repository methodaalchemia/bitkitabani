# -*- coding: utf-8 -*-
"""İddia–kaynak bağı: bir kayıttaki hangi cümlenin hangi kaynağa dayandığı.

Neden var (14 Aralık 2026, Köse değerlendirmesi): kaynaklar sayfanın altında
toplu duruyor, hangi cümlenin nereden geldiği belli değil. Koka'daki Pachamama
adakları ve maca'daki İnka askerleri anlatısı için kaynakçada etnografik bir
kaynak yok; okur bunu göremiyor. Kanıt düzeyi de bitki başına tek bir etiket:
maca'da cinsel işlev ile menopoz kanıtı aynı düzeyde değil.

Yapı (veri/iddia.json):
  {kayıt_id: [{"alan":   "bilim" | "guvNot" | "haz" | "kul" | "ilginc",
               "cumle":  kayıt metninde AYNEN geçen cümle (çapa; metin
                         değişirse bağ kopar ve denetim bunu söyler),
               "kaynak": [kaynak kimliği, ...]   # ref_kimlik() ile,
               "kanit":  "klinik" | "sinirli" | "geleneksel" | "yok"
                         (isteğe bağlı, iddia başına kanıt düzeyi)}]}

Kaynak kimliği kaynakçadaki kaynağın adresinden türetilir ve sıradan bağımsızdır:
pmid:20691074, pmc:PMC3184420, doi:10.1186/..., ema:thymi-herba, titck,
nccih, powo, baytop. Bir kaydın geçerli kimlikleri: kaynak_kimlikleri(items).

İş bölümü: Teknik yalnız bu yapıyı, sayfadaki işareti ve denetimi kurar.
Hangi cümlenin hangi kaynağa dayandığına kayıt hattı karar verir:
  python3 tools/iddia_taslak.py   -> veri/disa/iddia-taslak.csv (öneri)
  ONAY sütununa "e", gerekiyorsa "kaynak" ve "kanit" sütunları doldurulur
  python3 tools/iddia_al.py       -> veri/iddia.json
  python3 tools/iddia_denetim.py  -> kopan bağ ve bilinmeyen kimlik listesi
Dosya boşken sitede hiçbir şey değişmez.
"""
import json, os, re, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
YOL = os.path.join(HERE, 'veri', 'iddia.json')
ALANLAR = ('bilim', 'guvNot', 'haz', 'kul', 'ilginc')
KANITLAR = ('klinik', 'sinirli', 'geleneksel', 'yok')


def yukle(yol=YOL):
    if not os.path.exists(yol):
        return {}
    with open(yol, encoding='utf-8') as f:
        return json.load(f)


def _slug(s):
    s = re.sub(r'[^a-z0-9]+', '-', (s or '').lower()).strip('-')
    return s[:48] or 'x'


def ref_kimlik(kind, title, url):
    """Kaynakça satırına (tür, künye, adres) sıradan bağımsız, kararlı bir kimlik verir."""
    u = (url or '').strip()
    if not u:
        if 'Baytop' in (title or ''):
            return 'baytop'
        return 'kitap:' + _slug(title)[:32]
    p = urllib.parse.urlsplit(u)
    host = p.netloc.lower().removeprefix('www.')
    yol = p.path.rstrip('/')
    son = yol.rsplit('/', 1)[-1]
    if host == 'pubmed.ncbi.nlm.nih.gov':
        return 'pmid:' + son
    if host in ('pmc.ncbi.nlm.nih.gov', 'ncbi.nlm.nih.gov') and 'PMC' in yol:
        return 'pmc:' + re.search(r'PMC\d+', yol).group(0)
    if host in ('doi.org', 'dx.doi.org'):
        return 'doi:' + yol.lstrip('/').lower()
    if host.endswith('ema.europa.eu'):
        return 'ema:' + _slug(son)
    if host.endswith('titck.gov.tr'):
        return 'titck'
    if host.endswith('nccih.nih.gov'):
        return 'nccih'
    if host.endswith('kew.org'):
        return 'powo'
    return _slug(host.split('.')[0]) + ':' + _slug(son or p.query)


def kaynak_kimlikleri(items):
    """ref_items() çıktısı -> [(kimlik, sıra_no_1den, tür, künye)]. Aynı kimlik
    iki kez çıkarsa ikincisine -2, -3 eklenir ki bağ belirsiz kalmasın."""
    out, gor, adres = [], {}, {}
    for n, (k, t, u) in enumerate(items, 1):
        if u and u in adres:                # aynı adres ikinci kez: aynı kaynak, aynı kimlik
            out.append((adres[u], n, k, t))
            continue
        kid = ref_kimlik(k, t, u)
        if kid in gor:
            gor[kid] += 1
            kid = f'{kid}-{gor[kid]}'
        else:
            gor[kid] = 1
        if u:
            adres[u] = kid
        out.append((kid, n, k, t))
    return out


def cumleler(metin):
    """Kayıt metnini cümlelere böler (taslak için; çapa her zaman metnin kendisi)."""
    t = re.sub(r'\s+', ' ', (metin or '').replace('**', '')).strip()
    if not t:
        return []
    return [s.strip() for s in re.split(r'(?<=[.!?…])\s+(?=[A-ZÇĞİÖŞÜ0-9“"(⚠])', t) if s.strip()]


def alan_metni(p, alan):
    if alan == 'kul':
        return [str(t) for _w, t in p.get('kul', [])]
    return [str(p.get(alan, '') or '')]


def denetle(p, iddialar, items):
    """Bir kaydın bağlarını denetler: [(sorun, ayrıntı)]."""
    gecerli = {kid for kid, *_ in kaynak_kimlikleri(items)}
    sorun = []
    for i, d in enumerate(iddialar):
        alan, cumle = d.get('alan'), (d.get('cumle') or '').strip()
        if alan not in ALANLAR:
            sorun.append(('bilinmeyen alan', f'{i}: {alan}'))
            continue
        duz = [m.replace('**', '') for m in alan_metni(p, alan)]
        if not cumle or not any(cumle in m for m in duz):
            sorun.append(('cümle metinde yok (bağ koptu)', f'{alan}: {cumle[:70]}'))
        if not d.get('kaynak'):
            sorun.append(('kaynaksız iddia', f'{alan}: {cumle[:70]}'))
        for kid in d.get('kaynak', []):
            if kid not in gecerli:
                sorun.append(('kaynakçada olmayan kimlik', f'{alan}: {kid}'))
        if d.get('kanit') and d['kanit'] not in KANITLAR:
            sorun.append(('bilinmeyen kanıt düzeyi', f'{alan}: {d["kanit"]}'))
    return sorun
