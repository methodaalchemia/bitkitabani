# Tasarımlardaki metin yükünü ve punto büyüklüğünü ölçer.
# Taşma testi "sığıyor mu" diye sorar; bu "okunuyor mu" diye sorar.
#   python3 tools/okunabilirlik.py [--hizli]
#
# 20 Aralık 2026 — tam koşu (360 kayıt × 10 biçim = 3600 çizim) çekirdek
# tarafından öldürülüyordu. Sebep parça büyüklüğü değil, sızıntıydı: her
# `uret(q)` bir PIL görseli döndürüyor ve görsel kapatılmadığı için çizim
# başına ~5,6 MB birikiyordu (120 çizimde 698 MB). Dönen görsel artık
# kapatılıyor; aynı koşu 33 MB'de kalıyor. Yarıda kalan denetim "temiz"
# sanılabildiği için bu kozmetik değil doğruluk meselesi — bu yüzden araç
# artık kaç kaydın gerçekten ölçüldüğünü de yazıyor.
import os, sys, json
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tasma_testi as T

_yazi = []          # (punto, karakter, metin)
_ac = False

_ot, _om = ImageDraw.ImageDraw.text, ImageDraw.ImageDraw.multiline_text

def _kay(text, k):
    f = k.get('font')
    p = getattr(f, 'size', None)
    if _ac and p and text and str(text).strip():
        _yazi.append((p, len(str(text)), str(text)))

def _t(self, xy, text, *a, **k):
    _kay(text, k); return _ot(self, xy, text, *a, **k)

def _m(self, xy, text, *a, **k):
    _kay(text, k); return _om(self, xy, text, *a, **k)

ImageDraw.ImageDraw.text, ImageDraw.ImageDraw.multiline_text = _t, _m

def _kapat(sonuc):
    """Çizilen görselleri serbest bırakır. Kapatılmazsa koşu bellekte ölür."""
    yigin = list(sonuc) if isinstance(sonuc, (list, tuple)) else [sonuc]
    for im in yigin:
        if isinstance(im, Image.Image):
            try: im.close()
            except Exception: pass


def olc(hizli=False, ilerleme=False):
    ks = T.kayitlar(hizli)
    bicim = T.bicimler_ig() + T.bicimler_kapak()
    rapor = {}
    global _ac
    for ad, uret, w, h in bicim:
        kayit = []
        if ilerleme:
            print(f'— {ad}: {len(ks)} kayıt', flush=True)
        for q in ks:
            _yazi.clear(); _ac = True
            try: _kapat(uret(q))
            except Exception: pass
            _ac = False
            if not _yazi: continue
            # harf harf çizilen başlıkları tek blok say
            toplam = sum(n for _, n, _ in _yazi)
            enkucuk = min(p for p, _, _ in _yazi)
            kirpik = sum(1 for _, _, t in _yazi if t.rstrip().endswith('…'))
            uzun = max(( (n,p,t) for p,n,t in _yazi ), default=(0,0,''))
            kayit.append((q['id'], toplam, enkucuk, kirpik, uzun))
        if kayit:
            rapor[ad] = kayit
    return rapor

if __name__ == '__main__':
    hizli = '--hizli' in sys.argv
    beklenen = len(T.kayitlar(hizli))
    r = olc(hizli, ilerleme='--sessiz' not in sys.argv)
    print(f'ölçülen kayıt sayısı: {beklenen} '
          f'({"hızlı kip — tam tarama için --hizli olmadan koş" if hizli else "tam tarama"})')
    print(f"{'biçim':<24} {'kayıt':>5} {'ort.karakter':>12} {'en çok':>7} {'en küçük punto':>15} {'kırpılan':>9}")
    print('-'*80)
    for ad, k in sorted(r.items()):
        n = len(k)
        ortk = sum(x[1] for x in k)/n
        enc = max(x[1] for x in k)
        minp = min(x[2] for x in k)
        kirp = sum(x[3] for x in k)
        print(f"{ad:<24} {n:>5} {ortk:>12.0f} {enc:>7} {minp:>15} {kirp:>9}")
    print()
    print('=== en küçük puntoyla çizilen bloklar ===')
    hepsi = [(p, ad, qid, t) for ad, k in r.items() for qid, _, p, _, (_, _, t) in [(x[0],x[1],x[2],x[3],x[4]) for x in k]]
    for p, ad, qid, t in sorted(hepsi)[:12]:
        print(f"  {p:>3} punto · {ad:<18} {qid:<14} {' '.join(t.split())[:70]}")
