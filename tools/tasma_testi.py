# Görsel üreticilerinde metin taşması ve üst üste binme testi.
#
#   python3 tools/tasma_testi.py            → bütün kayıtlar, bütün biçimler
#   python3 tools/tasma_testi.py --hizli    → en uzun 25 kayıt
#
# Yöntem: PIL'in text çizimi sarmalanıyor, her yazılan metnin kutusu
# kaydediliyor. Sonra iki şey denetleniyor:
#   1. Kutu tuvalin güvenli alanı dışına taşıyor mu
#   2. İki metin kutusu üst üste biniyor mu
#
# Bu test, taşmayı gözle aramaya son vermek için var. Yeni bir kayıt
# eklendiğinde ya da bir biçim değiştiğinde önce bu koşulmalı.
import os, sys, json
from PIL import ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(HERE)
sys.path.insert(0, HERE)

KENAR = 40          # tuval kenarından bu kadar içeride kalınmalı
BINME_TOLERANS = 4  # bu kadar pikselden küçük kesişme yok sayılır

# Bilerek başka metnin üstüne gelen süsler
SERBEST = ('“', '”', '"', '•', '·')

_kutular = []
_ac = False
_tuval_no = {}
_tuval_ref = []      # güçlü referans: silinen nesnenin id'si başka kareye düşmesin


def tuval_kimlik(d):
    k = id(d)
    if k not in _tuval_no:
        _tuval_no[k] = len(_tuval_ref)
        _tuval_ref.append(d)
    return _tuval_no[k]


def _kaydet(kutu, metin, tuval=None):
    """tuval: çizimin yapıldığı ImageDraw nesnesinin kimliği. Çok kareli
    biçimlerde (ig2.slides2 sekiz kare döndürür) kareler ayrı denetlenmeli;
    aynı listede toplanınca birinci karedeki yazı ikincidekiyle biniyor
    sayılıyordu."""
    if _ac and metin and str(metin).strip():
        _kutular.append((kutu, str(metin), tuval))


_eski_text = ImageDraw.ImageDraw.text
_eski_multiline = ImageDraw.ImageDraw.multiline_text


def _text(self, xy, text, *a, **k):
    # ⚠️ tuval_kimlik YALNIZ _ac iken çağrılır. _tuval_ref güçlü referans
    # tutuyor; kapalıyken de çağrılırsa her tuval sonsuza kadar bellekte
    # kalır. okunabilirlik.py Izle kullanmadığı için _ac hep False'tu ve
    # araç 3600 çizimlik tam koşuda çekirdek tarafından öldürülüyordu.
    if _ac:
        try:
            kutu = self.textbbox(xy, text, font=k.get('font'), anchor=k.get('anchor'))
            _kaydet(kutu, text, tuval_kimlik(getattr(self, '_image', self)))
        except Exception:
            pass
    return _eski_text(self, xy, text, *a, **k)


def _multiline(self, xy, text, *a, **k):
    if _ac:                      # gerekçe: _text'in üstündeki not
        try:
            kutu = self.multiline_textbbox(xy, text, font=k.get('font'), anchor=k.get('anchor'))
            _kaydet(kutu, text, tuval_kimlik(getattr(self, '_image', self)))
        except Exception:
            pass
    return _eski_multiline(self, xy, text, *a, **k)


ImageDraw.ImageDraw.text = _text
ImageDraw.ImageDraw.multiline_text = _multiline


class Izle:
    """Bir görsel üretimi boyunca yazılan metin kutularını toplar."""

    def __enter__(self):
        global _ac
        _kutular.clear(); _tuval_no.clear(); _tuval_ref.clear(); _ac = True
        return self

    def __exit__(self, *a):
        global _ac
        _ac = False
        self.kutular = list(_kutular)
        return False


def yayimlanan(kutular, sonuc):
    """Yalnız gerçekten döndürülen karelerdeki kutular.

    ig2.slides2 yüksekliği ölçmek için atılacak bir tuvale y=0'dan deneme
    çizimi yapıyor; o çizimler kimseye görünmüyor ama kaydediliyordu."""
    gorseller = sonuc if isinstance(sonuc, (list, tuple)) else [sonuc]
    izin = set()
    for g in gorseller:
        if hasattr(g, 'size'):
            izin.add(tuval_kimlik(g))
    if not izin:
        return kutular
    return [k for k in kutular if k[2] in izin]


def kesisim(a, b):
    x = min(a[2], b[2]) - max(a[0], b[0])
    y = min(a[3], b[3]) - max(a[1], b[1])
    return (x, y) if x > 0 and y > 0 else None


def denetle(kutular, w, h):
    """Taşma ve binme bulgularını döndürür. Binme yalnız aynı kare içinde."""
    hata = []
    for kutu, metin, _tuval in kutular:
        kirpik = ' '.join(metin.split())[:46]
        if kutu[0] < KENAR or kutu[1] < KENAR or kutu[2] > w - KENAR or kutu[3] > h - KENAR:
            nasil = []
            if kutu[0] < KENAR: nasil.append('sol %d' % (KENAR - kutu[0]))
            if kutu[1] < KENAR: nasil.append('üst %d' % (KENAR - kutu[1]))
            if kutu[2] > w - KENAR: nasil.append('sağ %d' % (kutu[2] - (w - KENAR)))
            if kutu[3] > h - KENAR: nasil.append('alt %d' % (kutu[3] - (h - KENAR)))
            hata.append('TAŞMA  [%s] %s' % (', '.join(nasil), kirpik))
    for i in range(len(kutular)):
        for j in range(i + 1, len(kutular)):
            (ka, ma, ta), (kb, mb, tb) = kutular[i], kutular[j]
            if ta != tb:            # ayrı kare
                continue
            if ma.strip() in SERBEST or mb.strip() in SERBEST:
                continue
            k = kesisim(ka, kb)
            if k and k[0] > BINME_TOLERANS and k[1] > BINME_TOLERANS:
                hata.append('BİNME  %dx%d px · "%s" ↔ "%s"' % (
                    k[0], k[1], ' '.join(ma.split())[:30], ' '.join(mb.split())[:30]))
    return hata


GIRDI = os.path.join(KOK, '.cache', 'ig_input.json')


def girdi():
    """Üreticilerin gerçek girdisi. data.json 119 kayıt tutuyor; burada 334 var."""
    return json.load(open(GIRDI, encoding='utf-8'))


def kayitlar(hizli=False):
    ks = girdi()['p']
    # en uzun metinler en riskli: ada, ilginç alanına ve latinceye göre sırala
    ks.sort(key=lambda q: -(len(q.get('tr') or '') * 3 + len(q.get('la') or '')
                            + len(q.get('ilginc') or '') // 10))
    return ks[:25] if hizli else ks


# --- biçimler --------------------------------------------------------------

def bicimler_ig():
    import ig, ig2
    d = girdi()
    ig.K, ig.G, ig.R = d['kanit'], d['guv'], d['reg']
    globals()['ig2'] = ig2
    return [
        ('ig.cover', lambda q: ig.cover(q, None, 6, 'GÜNÜN BİTKİSİ'), ig.W, ig.H),
        ('ig.frame', lambda q: ig.frame(q, 2, 6)[0], ig.W, ig.H),
        ('ig2.slides2', lambda q: ig2.slides2(q, None, 'GÜNÜN BİTKİSİ'), ig.W, ig.H),
        # 27 Aralık 2026 — paper_slide üretimde kullanılıyordu ama hiçbir test
        # onu çağırmıyordu (PR #97, Sosyal hattının bulgusu): silinen bir
        # ozet() çağrısı sessizce üretime gidebilirdi. İşlev ek_postlar'ın
        # içinden modül düzeyine alındı ve buraya eklendi. Gövde, kayıtların
        # en uzun metin alanından (guvNot, en uzunu 2825 karakter) besleniyor
        # ki bütçeleme gerçekten sınanabilsin.
        ('ig.paper_slide',
         lambda q: ig.paper_slide(q, 'Güvenlik notu', q['tr'],
                                  (q.get('guvNot') or q.get('bilim')
                                   or q.get('ilginc') or q['tr']), 2, 3),
         ig.W, ig.H),
    ]


def kos(hizli=False):
    ks = kayitlar(hizli)
    toplam, bozuk = 0, {}
    tekli = bicimler_ig() + bicimler_kapak()
    for ad, uret, w, h in tekli:
        for q in ks:
            toplam += 1
            try:
                with Izle() as iz:
                    sonuc = uret(q)
            except Exception as e:
                bozuk.setdefault('%s · HATA' % ad, []).append('%s: %s' % (q['id'], e))
                continue
            for h_ in denetle(yayimlanan(iz.kutular, sonuc), w, h):
                bozuk.setdefault('%s · %s' % (ad, h_.split()[0]), []).append('%s — %s' % (q['id'], h_))
    for ad, uret, w, h in bicimler_ciftli():
        for i, q in enumerate(ks):
            q2 = ks[(i + 1) % len(ks)]
            toplam += 1
            try:
                with Izle() as iz:
                    sonuc = uret(q, q2)
            except Exception as e:
                bozuk.setdefault('%s · HATA' % ad, []).append('%s: %s' % (q['id'], e))
                continue
            for h_ in denetle(yayimlanan(iz.kutular, sonuc), w, h):
                bozuk.setdefault('%s · %s' % (ad, h_.split()[0]), []).append('%s — %s' % (q['id'], h_))
    return toplam, bozuk


def izle_yaz(K):
    """icerik_kapagi.yaz harf harf çiziyor; her harfi ayrı kutu saymak
    yanlış binme ve taşma üretiyordu. Burada çağrı bir bütün olarak
    kaydediliyor, alt seviye kayıt o sırada susturuluyor."""
    if getattr(K, '_izleniyor', False):
        return
    asil = K.yaz

    def sarmal(d, xy, metin, font, fill, ls=0, anchor=None):
        global _ac
        onceki = _ac
        _ac = False
        try:
            sonuc = asil(d, xy, metin, font, fill, ls=ls, anchor=anchor)
        finally:
            _ac = onceki
        try:
            kutu = d.textbbox(xy, metin, font=font, anchor=anchor)
            ek = ls * max(0, len(metin) - 1)
            _kaydet((kutu[0], kutu[1], kutu[2] + ek, kutu[3]), metin, tuval_kimlik(getattr(d, '_image', d)))
        except Exception:
            pass
        return sonuc

    K.yaz = sarmal
    K._izleniyor = True


def _cumle(t):
    import re
    t = re.sub(r'\s*\[\d+\]', '', str(t or '')).strip()
    c = re.split(r'(?<=[.!?])\s+', t)
    return c[0] if c else ''


def bicimler_kapak():
    """icerik_kapagi'nin dokuz biçimi, her kaydın kendi metinleriyle.

    Fotoğraf yüklemesi atlanıyor: yerleşimi metin belirliyor, görsel değil.
    Böylece 334 kayıt × 9 biçim makul sürede koşuyor."""
    import icerik_kapagi as K
    K.foto = lambda im, pid, x=0, y=0, w=K.W, h=K.H: True
    izle_yaz(K)

    def ad(q): return q.get('tr') or q['id']
    def kul(q): return _cumle(q['kul'][0][1]) if q.get('kul') else 'Geleneksel kullanımı kayıtlıdır.'
    def guvnot(q): return str(q.get('guvNot') or 'Monografta kısıtlama belirtilmemiştir.')
    def adlar(q):
        d = [a.strip() for a in str(q.get('diger') or '').split(',') if a.strip()][:4]
        return [(a, 'yöresel ad') for a in d] or [(ad(q), 'kayıtlı ad')]
    ILAC = ['kan sulandırıcı', 'şeker ilacı', 'tansiyon ilacı', 'tiroit ilacı',
            'organ nakli ilacı', 'kalp ilacı']

    return [
        ('K.nedir', lambda q: K.nedir(q['id'], ad(q), q['la'], str(q.get('fam') or '').split(' ')[0],
                                      ', '.join(q.get('bolge') or []), kul(q)), K.W, K.H),
        ('K.gebelik', lambda q: K.gebelik(q['id'], ad(q), 'Gebelikte kullanılır mı?', guvnot(q)), K.W, K.H),
        ('K.ilac', lambda q: K.ilac_etkilesimi(q['id'], '%s ve ilaçlar' % ad(q), ILAC), K.W, K.H),
        ('K.efsane', lambda q: K.efsane(q['id'], '%s: bu doğru mu?' % ad(q),
                                        _cumle(q.get('ilginc')) or kul(q), guvnot(q),
                                        'Kanıt düzeyi: geleneksel. Hekiminize ya da eczacınıza danışın.'), K.W, K.H),
        ('K.yoresel', lambda q: K.yoresel_adlar(q['id'], '%s başka nasıl biliniyor?' % ad(q),
                                                adlar(q), 'Kayıtlı yöresel adlar'), K.W, K.H),
        ('K.yore', lambda q: K.yore(q['id'], '%s nerede kullanılıyor?' % ad(q),
                                    [('Bölge', ', '.join(q.get('bolge') or []) or '—'),
                                     ('Kullanım', kul(q)[:90]),
                                     ('Kanıt', str(q.get('kanit') or '—'))],
                                    'Kaynak kişi ve köy adı yazılmaz.'), K.W, K.H),
        ('K.takvim', lambda q: K.takvim(q['id'], 12, 'Aralıkta ne toplanır?', ad(q),
                                        [ad(q), 'Ardıç', 'Kuşburnu']), K.W, K.H),
    ]


def bicimler_ciftli():
    """İki bitkili biçimler; kayıtlar ardışık eşleniyor."""
    import icerik_kapagi as K
    K.foto = lambda im, pid, x=0, y=0, w=K.W, h=K.H: True
    izle_yaz(K)

    def ad(q): return q.get('tr') or q['id']

    def karsi(q, q2):
        return K.karsilastirma(q['id'], q2['id'], ad(q), ad(q2),
                               '%s mi %s mi?' % (ad(q), ad(q2)),
                               'İkisi de aynı adla satılıyor; farkı kayıtta.')

    def karistir(q, q2):
        return K.karistirmayin(q['id'],
                               (ad(q), '%s · %s' % (q['la'], str(q.get('fam') or '')), 'Monografı var.'),
                               (ad(q2), '%s · %s' % (q2['la'], str(q2.get('fam') or '')), 'Zehirlidir.'),
                               'Bunu karıştırmayın', '%s ile %s' % (ad(q), ad(q2)),
                               'Zehirlenme şüphesinde 114 ya da 112.')
    return [('K.karsilastirma', karsi, K.W, K.H), ('K.karistirmayin', karistir, K.W, K.H)]


def _kesme_raporu():
    """Kaç metin kısaltıldı. Taşmamak yetmiyor: kart sığıyor görünürken
    cümlenin kuyruğu gitmiş olabilir ve bunu kimse fark etmez. Sayı sıfır
    değilse hangi biçimde ne kesildiği görünsün. 15 Aralık 2026, yayın kapısı."""
    try:
        from icerik_kapagi import KESILENLER
    except Exception:
        return
    if not KESILENLER:
        print('Kısaltılan metin yok.')
        return
    print('\nKISALTILAN METİN: %d' % len(KESILENLER))
    sayi = {}
    for nerede, _m in KESILENLER:
        sayi[nerede] = sayi.get(nerede, 0) + 1
    for k, v in sorted(sayi.items(), key=lambda x: -x[1]):
        print('  %-12s %4d' % (k, v))
    for nerede, metin in KESILENLER[:6]:
        print('   %-12s %s' % (nerede, metin))
    if len(KESILENLER) > 6:
        print('   … %d tane daha' % (len(KESILENLER) - 6))


if __name__ == '__main__':
    hizli = '--hizli' in sys.argv
    toplam, bozuk = kos(hizli)
    print('%d render denetlendi\n' % toplam)
    if not bozuk:
        print('Taşma yok.')
        _kesme_raporu()
        sys.exit(0)
    _kesme_raporu()
    n = 0
    for baslik in sorted(bozuk):
        liste = bozuk[baslik]; n += len(liste)
        print('## %s — %d' % (baslik, len(liste)))
        for s in liste[:6]:
            print('   ', s)
        if len(liste) > 6:
            print('    … %d tane daha' % (len(liste) - 6))
        print()
    print('TOPLAM %d bulgu' % n)
    sys.exit(1)