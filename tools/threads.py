# Threads API istemcisi. Anahtar ortam değişkeninden okunur: THREADS_TOKEN
#
#   python3 tools/threads.py ben                      → hesap kimliği ve kullanıcı adı
#   python3 tools/threads.py ara "boğaz ağrısına"     → anahtar kelimeyle gönderi arar
#   python3 tools/threads.py sorular                  → soru soran gönderileri derler (asıl iş)
#   python3 tools/threads.py gonder "metin"           → gönderi yayımlar
#   python3 tools/threads.py yanitla <id> "metin"     → bir gönderiye yanıt yazar
#   python3 tools/threads.py olcum                    → hesabın ölçüm sayıları
#
# Gereken izinler (hepsi 8 Aralık'ta "ready for testing"):
#   threads_basic · threads_content_publish · threads_manage_replies
#   threads_keyword_search · threads_manage_insights
#
# NOT: Bu dosya otomatik koşmaz, bir iş akışına bağlı değildir. Kurulu otomasyona dokunmaz;
# elle çağrılan bir araçtır. Yanıt metnini her zaman insan yazar — şablon yanıt spam sayılır.
import json, os, sys, time, urllib.parse, urllib.request

KOK = 'https://graph.threads.com/v1.0'
SINIR = 495  # Threads gönderi/yanıt karakter sınırı


def _anahtar():
    t = os.environ.get('THREADS_TOKEN', '').strip()
    if not t:
        sys.exit('THREADS_TOKEN tanımlı değil. Anahtar depo gizli anahtarlarında durur, koda yazılmaz.')
    return t


def _cagir(yol, alan=None, gonder=False):
    alan = dict(alan or {}); alan['access_token'] = _anahtar()
    if gonder:
        veri = urllib.parse.urlencode(alan).encode()
        istek = urllib.request.Request(KOK + yol, data=veri, method='POST')
    else:
        istek = urllib.request.Request(KOK + yol + '?' + urllib.parse.urlencode(alan))
    try:
        with urllib.request.urlopen(istek, timeout=60) as c:
            return json.loads(c.read().decode())
    except urllib.error.HTTPError as e:
        govde = e.read().decode('utf-8', 'replace')
        sys.exit('Threads API %s: %s' % (e.code, govde[:500]))


def ben():
    return _cagir('/me', {'fields': 'id,username'})


# --- arama ---------------------------------------------------------------

ALANLAR = 'id,text,permalink,timestamp,username,has_replies,is_reply,is_quote_post'


def ara(kelime, tur='TOP', az=25):
    d = _cagir('/keyword_search', {'q': kelime, 'search_type': tur, 'fields': ALANLAR, 'limit': az})
    return d.get('data', [])


# Soru biçimini tanıyan kaba ama işe yarar bir süzgeç. Amaç kusursuzluk değil,
# "az beğeni çok yanıt" biçimindeki soru gönderilerini elle gezmeden önümüze getirmek.
IZLER = ('mi?', 'mı?', 'mu?', 'mü?', 'var mı', 'iyi gelir', 'önerir', 'tavsiye',
         'ne yapmalı', 'nasıl', 'hangi', 'yok mu', 'ne içsem', 'lazım')

TOHUM = ['boğaz ağrısına', 'öksürüğe iyi gelen', 'hangi bitki çayı', 'mide bulantısına',
         'uyku için bitki çayı', 'bitki çayı önerir misiniz', 'salep', 'ıhlamur']


def soru_mu(g):
    t = (g.get('text') or '').lower()
    return not g.get('is_reply') and any(iz in t for iz in IZLER)


def sorular(tohumlar=None, tur='RECENT'):
    gorulen, cikti = set(), []
    for k in (tohumlar or TOHUM):
        for g in ara(k, tur=tur):
            if g['id'] in gorulen or not soru_mu(g):
                continue
            gorulen.add(g['id']); g['_sorgu'] = k; cikti.append(g)
    return sorted(cikti, key=lambda g: g.get('timestamp', ''), reverse=True)


# --- yayımlama -----------------------------------------------------------

def _yayimla(metin, yanit_id=None):
    metin = metin.strip()
    if not metin:
        sys.exit('Metin boş.')
    if len(metin) > SINIR:
        sys.exit('Metin %d karakter, sınır %d. Kısalt.' % (len(metin), SINIR))
    alan = {'media_type': 'TEXT', 'text': metin}
    if yanit_id:
        alan['reply_to_id'] = yanit_id
    kap = _cagir('/me/threads', alan, gonder=True)
    time.sleep(30)  # Threads işleme hattı için belgelerin istediği bekleme
    return _cagir('/%s/threads_publish' % ben()['id'], {'creation_id': kap['id']}, gonder=True)


def olcum():
    ol = 'views,likes,replies,quotes,reposts,followers_count'
    return _cagir('/%s/threads_insights' % ben()['id'], {'metric': ol})


# --- komut satırı --------------------------------------------------------

def _yaz(gonderiler):
    if not gonderiler:
        print('Sonuç yok.'); return
    for g in gonderiler:
        t = ' '.join((g.get('text') or '').split())
        print('\n@%s · %s · %s' % (g.get('username', '?'), (g.get('timestamp') or '')[:16],
                                   'yanıt var' if g.get('has_replies') else 'yanıt yok'))
        if g.get('_sorgu'):
            print('  sorgu: %s' % g['_sorgu'])
        print('  %s' % (t[:300] + ('…' if len(t) > 300 else '')))
        print('  %s' % g.get('permalink', ''))
        print('  id: %s' % g['id'])


if __name__ == '__main__':
    komut = sys.argv[1] if len(sys.argv) > 1 else ''
    if komut == 'ben':
        print(json.dumps(ben(), ensure_ascii=False, indent=2))
    elif komut == 'ara':
        _yaz(ara(sys.argv[2], tur='RECENT' if '--son' in sys.argv else 'TOP'))
    elif komut == 'sorular':
        ek = [a for a in sys.argv[2:] if not a.startswith('--')]
        _yaz(sorular(ek or None, tur='TOP' if '--tepe' in sys.argv else 'RECENT'))
    elif komut == 'gonder':
        print(json.dumps(_yayimla(sys.argv[2]), ensure_ascii=False))
    elif komut == 'yanitla':
        print(json.dumps(_yayimla(sys.argv[3], yanit_id=sys.argv[2]), ensure_ascii=False))
    elif komut == 'olcum':
        print(json.dumps(olcum(), ensure_ascii=False, indent=2))
    else:
        print(__doc__ or '', end='')
        sys.exit('Komut: ben | ara | sorular | gonder | yanitla | olcum')
