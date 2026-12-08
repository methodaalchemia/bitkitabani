# WhatsApp Kanalı için günün bitki metnini üretir.
#
#   python3 tools/whatsapp_metni.py hatmi
#
# Kanala API ile gönderi atılamıyor (Meta Cloud API kanalları programatik
# açmıyor, resmî uç yok). Bu araç göndermiyor, yapıştırılmaya hazır metni
# basıyor. Gönderme dokunuşu Eda'da.
#
# Threads'in 495 karakter sınırı burada yok. Kanal metni uzun olabilir ve
# olmalı: insanların merak ettiği şey kayıtlarımızın içinde duruyor —
# kültürel kullanım, hangi kurum neyi tanıyor, nasıl hazırlanıyor, uyarı.
# İlk iki satır kancadır; WhatsApp gerisini "devamını oku" ardına koyar.
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAYIT = {q['id']: q for q in json.load(open(os.path.join(HERE, 'data.json')))['P']}

GENEL = ('genelde', 'bilinen bir yan', 'mutfak miktar', 'yiyecek olarak',
         'tüketimi güvenli', 'bilinen bir', 'yemek miktar')


def cumleler(t):
    return [c.strip() for c in re.split(r'(?<=[.!?])\s+', t or '') if c.strip()]


def _temiz(c):
    """Ölçü ve monograf göndermesi olan cümleler kanal metnine girmez."""
    return ('EMA' not in c and 'monograf' not in c and '⚠' not in c
            and 'TİTCK' not in c and not re.search(r'\d+\s*(g|ml|mg)\b', c))


def _ema(q):
    cs = cumleler(q.get('bilim'))
    for c in cs:
        if 'EMA' in c:
            return c
    # EMA ifadesi yoksa kanıt düzeyini anlatan cümle aranır.
    for c in cs:
        if any(k in c for k in ('NCCIH', 'meta-analiz', 'Meta-analiz', 'klinik', 'Klinik')):
            return (cs[0] + ' ' + c) if c is not cs[0] and len(cs[0] + c) < 220 else c
    # Hiçbiri yoksa (zakkum gibi) ilk bilimsel cümle: etken madde ve etkisi.
    return cs[0] if cs else None


def _uyari(q):
    for c in cumleler(q.get('guvNot')):
        if any(c.lower().startswith(g) for g in GENEL):
            continue
        return c
    return None


def metin(pid):
    q = KAYIT[pid]
    riskli = q.get('guv') == 'yuksek'
    p = []
    p.append('%s *%s* · _%s_' % ('⚠️' if riskli else '🌿', q['tr'], q['la']))

    # Kanca: ilginç olgu. Yüksek riskli bitkide uyarı öne geçer.
    if riskli:
        u = _uyari(q)
        if u:
            p.append(u)
    if (q.get('ilginc') or '').strip():
        p.append(q['ilginc'].strip())

    # Kültürel kullanım — kayıtlarımızın kimsede olmayan tarafı.
    for bolge, anlatim in (q.get('kul') or [])[:2]:
        p.append('*%s:* %s' % (bolge, anlatim))

    # Ne tanınıyor
    e = _ema(q)
    if e:
        p.append('*Bilim ne diyor:* %s' % e)

    # Hazırlama
    haz = [c for c in cumleler(q.get('haz')) if _temiz(c)]
    if haz and not riskli:
        p.append('*Nasıl hazırlanıyor:* %s' % haz[0])

    # Uyarı (riskli bitkide başta verildi)
    if not riskli:
        u = _uyari(q)
        if u:
            p.append('⚠️ *Dikkat:* %s' % u)

    kapanis = ('Neden kullanılmaması gerektiği ve kaynaklar:' if riskli
               else 'Ölçüler, yaş sınırları ve kaynaklar:')
    p.append('%s\nbitkitabani.com/%s/' % (kapanis, pid))
    return '\n\n'.join(p)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('Bitki kimliği ver: python3 tools/whatsapp_metni.py hatmi')
    pid = sys.argv[1]
    if pid not in KAYIT:
        sys.exit('Kayıt yok: %s' % pid)
    t = metin(pid)
    print(t)
    print('\n--- %d karakter' % len(t), file=sys.stderr)
