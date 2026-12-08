# WhatsApp Kanalı için günün bitki metnini üretir.
#
#   python3 tools/whatsapp_metni.py hatmi
#   python3 tools/whatsapp_metni.py            → haftalık dosyadaki sıraya göre bugünün bitkisi
#
# WhatsApp Kanalına API ile gönderi atılamıyor (Meta Cloud API kanalları
# programatik açmıyor). O yüzden bu araç göndermiyor, yalnızca yapıştırılmaya
# hazır metni basıyor. Dokunuş Eda'da: kopyala, kanala yapıştır, gönder.
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAYIT = {q['id']: q for q in json.load(open(os.path.join(HERE, 'data.json')))['P']}

# Kanal metni kısa olmalı: telefonda Güncellemeler sekmesinde okunuyor.
SINIR = 380


def cumleler(t):
    return [c.strip() for c in re.split(r'(?<=[.!?])\s+', t or '') if c.strip()]


def metin(pid):
    q = KAYIT[pid]
    ilg = (q.get('ilginc') or '').strip()
    # Yüksek riskli bitkilerde uyarı başa geçer, ilginç olgu sonra.
    riskli = q.get('guv') == 'yuksek'
    bas = '⚠️ *%s*' % q['tr'] if riskli else '🌿 *%s*' % q['tr']
    govde = []
    if riskli:
        uy = cumleler(q.get('guvNot'))
        if uy:
            govde.append(uy[0])
    if ilg:
        govde.append(ilg)
    if not riskli:
        # Yalnızca hazırlamayı anlatan cümle alınır: doz ve yaş sınırı
        # kanal metnine girmez, bağlamsız okunduğunda yanıltıcı olur.
        FIIL = ('demlen', 'pişiril', 'bekletil', 'ezil', 'kaynat', 'haşlan',
                'öğütül', 'yenir', 'içilir', 'sürül', 'yakıl', 'katıl', 'solunur')
        haz = [c for c in cumleler(q.get('haz'))
               if any(f in c.lower() for f in FIIL)
               and 'EMA' not in c and 'monograf' not in c and '⚠' not in c
               and not re.search(r'\d+\s*(g|ml|mg)\b', c)]
        if haz:
            govde.append(haz[0])
    adres = 'bitkitabani.com/%s/' % pid
    while govde:
        t = '%s\n%s\n\n%s' % (bas, '\n'.join(govde), adres)
        if len(t) <= SINIR:
            return t
        govde.pop()
    return '%s\n\n%s' % (bas, adres)


if __name__ == '__main__':
    pid = sys.argv[1] if len(sys.argv) > 1 else None
    if not pid:
        sys.exit('Bitki kimliği ver: python3 tools/whatsapp_metni.py hatmi')
    if pid not in KAYIT:
        sys.exit('Kayıt yok: %s' % pid)
    t = metin(pid)
    print(t)
    print('\n--- %d karakter' % len(t), file=sys.stderr)
