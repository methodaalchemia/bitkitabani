# Threads yanıt taslağı üreticisi.
#
# Şablon DEĞİL: her taslak, eşleşen bitkinin kendi kaydından kuruluyor. Aynı iki
# taslak çıkmıyor, çünkü her kaydın EMA ifadesi, hazırlama ayrıntısı ve uyarısı
# ayrı. Model çağırmıyor, veri okuyor — çalıştırması bedava.
#
#   python3 tools/yanit_taslagi.py "kuru öksürüğe ne iyi gelir"
#
# Çıktı bir TASLAK. Gönderilmeden önce insan okuyacak. Riskli gönderilerde
# taslak üretilmez, "ELLE" denir ve sebebi yazılır.
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAYIT = {q['id']: q for q in json.load(open(os.path.join(HERE, 'data.json')))['P']}
SINIR = 495

# Gönderide bunlardan biri geçiyorsa taslak üretilmez. Kayıtlarımızdaki
# bitkilerin çoğunda gebelik/emzirme için "kullanılmamalı" yazıyor; çocuk
# dozları yaşa göre değişiyor; ilaç kullananlarda etkileşim listesi uzun.
# Bu gönderilere yanıt yazılacaksa kaydı insan açıp okuyacak.
# Kendine zarar EN BAŞTA: kurallar sırayla bakılıyor ve bu satır sondayken
# "hamileyim ve kendime zarar vermek istiyorum" gönderisi "gebelik" diye
# işaretleniyordu — en ağır işaret görünmez oluyordu.
DURDUR = [
    (r'intihar|kendime zarar|yaşamak istemiyorum|canıma kıy',
     'bitki içeriğiyle yanıt YAZILMAZ. Taslak da üretilmez. Hesap sahibi '
     'insan olarak karşılık verecekse yalnız profesyonel desteğe yönlendirir.'),
]

RISK = [
    (r'gebe|hamile|emzir|süt ver', 'gebelik/emzirme — çoğu kayıtta kullanılmamalı yazıyor'),
    (r'bebe|\b\d+\s*ayl[ıi]k', 'bebek — yaş sınırlarının altında'),
    (r'\b\d+\s*ya[şs][ıi]nda|çocu|k[ıi]z[ıi]m|o[ğg]lum|torun', 'çocuk — doz yaşa göre değişiyor, kayıt açılmalı'),
    (r'kanser|tümör|kemoterapi', 'onkoloji — yanıt yazılmaz'),
    (r'antibiyotik|kan sulandır|tansiyon ilac|şeker ilac|antidepresan|tiroit ilac', 'ilaç etkileşimi — kayıt açılmalı'),
]

# Şikâyet kökü → EMA ifadesinde aranacak terim. Kökler kelime sınırıyla
# aranıyor: "boğaz" içindeki "gaz" eşleşmesin diye. Sıra önemli, uzun/özel
# olan önce bakılıyor.
SIKAYET = [
    (r'kuru\s+öksür',      'kuru öksürük'),
    (r'\bboğaz',           'boğaz'),
    (r'\böksür',           'öksürük'),
    (r'\bbulant|\bkusma',  'bulantı'),
    (r'\buyku|uyuyam',     'uyku'),
    (r'hazımsız',          'hazımsızlık'),
    (r'\bgaz\b|şişkin',    'gaz'),
    (r'\bmide|sindirim',   'sindirim'),
    (r'\bstres|kaygı',     'stres'),
    (r'\bâdet|\badet',     'adet sancısı'),
]


# Gönderi metinlerinde Türkçe harfler sık düşüyor ("bogaz", "oksuruk").
# Eşleşme için hem metni hem kalıbı sadeleştiriyoruz; kaçan eşleşme zararsız
# ama yanlış eşleşme değil, o yüzden sadeleştirme yalnız harf düzeyinde.
_SADE = str.maketrans('ğşıİüöçĞŞÜÖÇ', 'gsiiuocgsuoc')


def sade(x):
    return (x or '').lower().translate(_SADE)


def cumleler(t):
    return [c.strip() for c in re.split(r'(?<=[.!?])\s+', t or '') if c.strip()]


def riskli(metin):
    """(durum, sebep) döndürür. DURDUR her şeyden önce bakılır."""
    m = sade(metin)
    for kalip, sebep in DURDUR:
        if re.search(sade(kalip), m):
            return 'YANITLAMA', sebep
    for kalip, sebep in RISK:
        if re.search(sade(kalip), m):
            return 'ELLE', sebep
    return None, None


def esle(metin):
    """Gönderideki şikâyeti bulur ve EMA ifadesi o şikâyeti anan kayıtları döndürür."""
    m = sade(metin)
    for kalip, aranan in SIKAYET:
        if not re.search(sade(kalip), m):
            continue
        ids = []
        for i, q in KAYIT.items():
            if q.get('guv') != 'dusuk':
                continue
            e = _ema(q)
            # Eşleşme kaydın EMA cümlesinden çıkıyor; kaydın gövdesinden değil.
            if e and sade(aranan) in sade(e):
                ids.append(i)
        if ids:
            ids.sort(key=lambda i: sade(_ema(KAYIT[i])).index(sade(aranan)))
            return aranan, ids
    return None, []


def _ema(q):
    for c in cumleler(q.get('bilim')):
        if 'EMA' in c:
            return c
    return None


def _hazirlama(q):
    """Kayıttaki pratik hazırlama ayrıntısı — monograf ölçüsünden önceki kısım."""
    for c in cumleler(q.get('haz')):
        if 'EMA' in c or 'monograf' in c or '⚠' in c:
            break
        return c
    return None


def _uyari(q):
    for c in cumleler(q.get('guvNot')):
        if c.lower().startswith(('genelde', 'bilinen', 'mutfak', 'yiyecek', 'tüketimi')):
            continue
        return c
    return None


def taslak(pid):
    q = KAYIT[pid]
    parca = [p for p in (_ema(q), _hazirlama(q), _uyari(q)) if p]
    if not parca:
        return None
    metin = ' '.join(parca) + ' Bir haftayı geçerse hekime.'
    while len(metin) > SINIR and len(parca) > 1:
        parca.pop()
        metin = ' '.join(parca) + ' Bir haftayı geçerse hekime.'
    return metin if len(metin) <= SINIR else None


def uret(gonderi_metni):
    durum, sebep = riskli(gonderi_metni)
    if durum:
        return {'durum': durum, 'sebep': sebep, 'taslaklar': []}
    sikayet, ids = esle(gonderi_metni)
    if not ids:
        return {'durum': 'ESLESME YOK', 'sebep': 'şikâyet kayıtlarla eşleşmedi', 'taslaklar': []}
    out = []
    for i in ids[:3]:
        t = taslak(i)
        if t:
            out.append({'bitki': KAYIT[i]['tr'], 'id': i, 'metin': t,
                        'adres': 'bitkitabani.com/%s/' % i})
    return {'durum': 'TASLAK', 'sikayet': sikayet, 'taslaklar': out}


if __name__ == '__main__':
    s = uret(' '.join(sys.argv[1:]))
    print('durum:', s['durum'], '·', s.get('sikayet') or s.get('sebep', ''))
    for t in s['taslaklar']:
        print('\n--- %s (%d karakter) · %s' % (t['bitki'], len(t['metin']), t['adres']))
        print(t['metin'])
