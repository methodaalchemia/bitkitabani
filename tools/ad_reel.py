"""Yoresel ad serisi: igout/ad/<id>/reel.mp4

Tek eksen: bir bitkinin kac adi var. Katalogdaki `yoresel` alanindan beslenir,
baska hicbir iddia uretmez — metnin her satiri kayittaki veriden gelir.

    python3 tools/ad_reel.py            # eksiklerden AD_REEL_LIMIT kadarini uret
    AD_REEL_LIMIT=1 python3 tools/ad_reel.py

Ses uretim yolunu kullanir (reel.voice): Gemini anahtari varsa Gemini, yoksa Edge.
Yayin kapisi reel.ses_kaydi/reel.kapi ile ayni; worker ad/index.json'dan okur.
"""
import os, sys, json, re, math, subprocess, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, ROOT)
import reel
import ad_sema as S
import cairocffi as cairo

LIMIT = int(os.environ.get('AD_REEL_LIMIT', '3'))
EN_AZ_AD = int(os.environ.get('AD_REEL_EN_AZ', '3'))   # kac yoresel ad gerekli
KAPANIS = 2.6
BASE = 'https://bitkitabani.com'

DIL = re.compile(r'\b(ca|ce|da|de)\b|İspanyolca|Arapça|Farsça|Yunanca|Latince|İngilizce|Almanca|Orta Asya', re.I)


def adlar(p):
    """Kayittaki yoresel adlar: parantez ici atilir, dil notlari ve bitkinin
    kendi adiyla ayni olanlar elenir. Turkce kucultme kullanilir, cunku
    'Isırgan'.lower() 'isırgan' verip 'ısırgan' ile eslesmiyor."""
    t = re.sub(r'\([^)]*\)', '', p.get('yoresel') or '')
    out, gor = [], {S.tr_kucuk(p['tr'])}
    for x in re.split(r'[;,]', t):
        x = x.strip(' .')
        if not x or len(x) > 26 or DIL.search(x): continue
        k = S.tr_kucuk(x)
        if k in gor: continue
        gor.add(k); out.append(x)
    return out


def ilk_cumle(t, en_cok=62):
    """Ilk cumle, gerekirse kisaltilmis. Kesme noktasinda kalan virgul/iki nokta
    temizlenir, yoksa "...sanri,." gibi bitiyor."""
    t = re.sub(r'\s+', ' ', (t or '').strip())
    m = re.split(r'(?<=[.!?])\s', t)
    s = m[0] if m else t
    if len(s) > en_cok:
        s = s[:en_cok].rsplit(' ', 1)[0]
    return s.rstrip(' ,;:.…') + '.'


def senaryo(p, ad):
    """8 satir, hepsi kayittaki veriden. 1 Ocak kurali: ilk satirda bitki adi yok."""
    gosterilen = ad[:4]
    s = ['Bu bitkinin kaç adı var?',
         ', '.join(gosterilen) + '.',
         'Hepsi aynı bitkinin adı.',
         p['tr'] + '.',
         'Latince adı ise tek: %s.' % p['la'],
         'Yöresel ad tek başına bitkiyi tanımaya yetmiyor.']
    gn = ilk_cumle(p.get('guvNot') or '')
    if gn and p.get('guv') in ('orta', 'yuksek'):
        s.append('Dikkat: %s Hekiminize ya da eczacınıza danışın.' % gn)
    else:
        s.append('Kayıt bir öneri değil; hekiminize ya da eczacınıza danışın.')
    s.append('Sizin yörenizde adı ne?')
    return s


KANIT_AD = {'geleneksel': 'Kanıt: geleneksel', 'sinirli': 'Kanıt: sınırlı', 'klinik': 'Kanıt: klinik'}


def sahne(i, c, u, t, p, ad):
    """Sekiz sahne. Bitki bir kez cizilir ve ekranda kalir: sahneler kisa oldugu
    icin her sahnede yeniden kurmak kadraji bos birakiyordu."""
    gos = ad[:4]
    orta = S.W / 2
    y_bitki = S.UST + S.GUVENLI * 0.30
    # bitkinin parlakligi: once cizilir, sonra arkaya cekilir, ad kartinda one gelir
    f = {0: min(1.0, u / 0.8), 1: 1.0, 2: 1.0, 3: 1.0, 4: 1.0, 5: 1.0, 6: 1.0}.get(i, 0.0)
    solgun = {0: 0.0, 1: 0.58, 2: 0.58, 3: 0.12, 4: 0.12, 5: 0.66, 6: 0.66}.get(i, 1.0)
    if f > 0:
        c.push_group()
        S.ciz(c, S.sema_bitki, y_bitki, f)
        g = c.pop_group()
        c.set_source(g); c.paint_with_alpha(max(0.0, 1.0 - solgun))

    if i == 1:
        S.ad_listesi(c, gos, min(1.0, u / 0.75), y=S.UST + S.GUVENLI * 0.53)
    elif i == 2:
        S.ad_listesi(c, gos, 1.0, solgun=0.5 * S.yum(u / 0.6), y=S.UST + S.GUVENLI * 0.53)
        a = S.yum((u - 0.2) / 0.55)                     # adlari tek govdede toplayan cizgi
        if a > 0.01:
            y0 = S.UST + S.GUVENLI * 0.53 - 54
            c.set_source_rgba(*S.BAL, 0.5 * a); c.set_line_width(3)
            c.move_to(orta, y0); c.line_to(orta, y0 + (78 * (len(gos) - 1) + 24) * a); c.stroke()
    elif i == 3:
        S.ad_karti(c, p['tr'], '', S.yum(u / 0.4), y=S.UST + S.GUVENLI * 0.58)
    elif i == 4:
        S.ad_karti(c, p['tr'], p['la'], 1.0, y=S.UST + S.GUVENLI * 0.58)
    elif i == 5:
        S.serit(c, ['yöresel ad tek başına', 'bitkiyi tanımaya yetmiyor'],
                S.UST + S.GUVENLI * 0.56, S.yum(u / 0.35), S.ZEYTIN)
    elif i == 6:
        # Altyazi zaten uyarinin tamamini okuyor; serit onu tekrarlamasin, tek
        # kelimelik bir isaret birakir.
        uyari = p.get('guv') in ('orta', 'yuksek') and bool(p.get('guvNot'))
        S.serit(c, ['zehirlenme bildirilmiş'] if uyari else ['kayıt bir öneri değil'],
                S.UST + S.GUVENLI * 0.56, S.yum(u / 0.35),
                S.KIREMIT if uyari else S.ZEYTIN)
    elif i >= 7:
        S.kapanis(c, u)


def uret(p, hedef):
    ad = adlar(p)
    sents = senaryo(p, ad)
    reel.ses_kaydi(p, sents, hedef)                 # kapi kaydi: ses URETILMEDEN once
    tmp = tempfile.mkdtemp()
    try:
        segs, sesli, toplam = reel.voice(sents, tmp)
    except Exception as ex:
        shutil.rmtree(tmp, ignore_errors=True)
        print('ad reel: ses alinamadi', p['id'], str(ex)[:160]); return False
    sesli_segs = [(t0, mp3) for t0, _d, mp3, _ws in segs if mp3 and os.path.exists(mp3)]
    if len(sesli_segs) < len(segs):
        print('ad reel: %d/%d cumle seslendirildi' % (len(sesli_segs), len(segs)))
    if not sesli_segs:
        shutil.rmtree(tmp, ignore_errors=True)
        print('ad reel: ses yok, video uretilmedi', p['id']); return False
    bas = [s[0] for s in segs]
    son = segs[-1][0] + segs[-1][1]
    sure = son + KAPANIS
    kelime = {i: [[a, b] for a, b, _w in (s[3] or [])] for i, s in enumerate(segs)}
    snc = [(bas[i + 1] if i + 1 < len(bas) else son) - bas[i] for i in range(len(bas))]

    def kare(t):
        i = 0
        while i < len(bas) - 1 and t >= bas[i + 1]: i += 1
        bitti = t >= son
        yuzey = cairo.ImageSurface(cairo.FORMAT_RGB24, S.W, S.H)
        c = cairo.Context(yuzey)
        S.zemin(c)
        k = 1.0 + 0.018 * (t / max(1.0, sure))
        c.save(); c.translate(S.W / 2, S.H / 2); c.scale(k, k)
        c.translate(-S.W / 2, -S.H / 2 - 10 * math.sin(t * 0.22))
        if bitti: S.kapanis(c, (t - son) / KAPANIS)
        else:
            u = (t - bas[i]) / max(0.4, snc[i])
            sahne(i, c, u, t, p, ad)
        c.restore()
        if not bitti:
            S.altyazi(c, u, sents[i] if i < len(sents) else '', kelime.get(i), t - bas[i])
        S.kunye(c, t, p['tr'], p['la'])
        S.alt_serit(c, 'Yöresel ad kaydı', KANIT_AD.get(p.get('kanit'), 'Kanıt: geleneksel'))
        return yuzey

    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                           '-s', '%dx%d' % (S.W, S.H), '-r', str(S.FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '24',
                           '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                           hedef + '.gorsel.mp4'], stdin=subprocess.PIPE)
    for f in range(int(sure * S.FPS)):
        # Yuzey bir degiskende TUTULMALI: bytes(kare(...).get_data()) yazarken
        # yuzey get_data() doner donmez serbest kaliyor ve tampon serbest bellege
        # bakiyor (yerelde sessizce calisiyor, CI'da segfault).
        yz = kare(f / S.FPS)
        yz.flush()
        ff.stdin.write(bytes(yz.get_data()))
        del yz
    ff.stdin.close(); ff.wait()

    # Yayin kapisi videonun yaninda birlesik bir ses dosyasi ariyor (reel.ses.mp3),
    # o yuzden ses once tek dosyaya basilir, sonra videoya bindirilir.
    ses_yolu = reel._taban(hedef) + '.ses.mp3'
    args, fl, mix = ['ffmpeg', '-v', 'error', '-y'], [], []
    for n, (t0, mp3) in enumerate(sesli_segs):
        args += ['-i', mp3]
        fl.append('[%d:a]adelay=%d|%d[a%d]' % (n, int(t0 * 1000), int(t0 * 1000), n))
        mix.append('[a%d]' % n)
    fl.append('%samix=inputs=%d:normalize=0:duration=longest,apad=whole_dur=%.2f,'
              'afade=t=out:st=%.2f:d=1,alimiter=limit=0.95[aout]'
              % (''.join(mix), len(mix), sure, max(0.1, sure - 1)))
    args += ['-filter_complex', ';'.join(fl), '-map', '[aout]', '-b:a', '160k', ses_yolu]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        shutil.rmtree(tmp, ignore_errors=True)
        print('ad reel: ses dosyasi yazilamadi', p['id'], r.stderr[-300:]); return False

    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', hedef + '.gorsel.mp4', '-i', ses_yolu,
                        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                        '-movflags', '+faststart', hedef], capture_output=True, text=True)
    shutil.rmtree(tmp, ignore_errors=True)
    try: os.remove(hedef + '.gorsel.mp4')
    except Exception: pass
    if r.returncode != 0:
        print('ad reel: ses binmedi', p['id'], r.stderr[-300:]); return False
    return True


def altyazi_metni(p, ad):
    g = ', '.join(ad[:4])
    return ('%s kaç adla biliniyor? 🌿\n\n%s… hepsi aynı bitkinin adı: %s (%s).\n\n'
            'Yöresel ad tek başına bitkiyi tanımaya yetmez; Latince ad bu yüzden önemli.\n\n'
            'Sizin yörenizde adı ne? Yorumlarda buluşalım. 👇\n\n'
            'Kaynaklarıyla birlikte tamamı: bitkitabani.com/%s\n\n'
            'Bilgilendirme amaçlıdır; tıbbi tavsiye yerine geçmez.'
            % (p['tr'], g, p['tr'], p['la'], p['id']))[:1900]


def main():
    if not S.yazi_tiplerini_kur():
        # fontconfig'siz bir ortamda cairo'nun select_font_face'i cokuyor (segfault).
        # Sessizce bozuk video uretmektense burada duruyoruz.
        print('ad reel: yazi tipleri kurulamadi (libcairo2/fontconfig eksik olabilir), uretim durdu')
        return 1
    data = json.load(open(os.path.join(ROOT, '.cache', 'ig_input.json'), encoding='utf-8'))
    out_root = os.path.join(ROOT, 'igout', 'ad'); os.makedirs(out_root, exist_ok=True)
    ix = os.path.join(out_root, 'index.json')
    done = json.load(open(ix, encoding='utf-8')) if os.path.exists(ix) else {}

    uygun = [p for p in data['p'] if len(adlar(p)) >= EN_AZ_AD and not p.get('yasal')]
    uygun.sort(key=lambda p: p['no'])
    eksik = [p for p in uygun if not os.path.exists(os.path.join(out_root, p['id'], 'reel.mp4'))]
    print('ad reel: %d uygun bitki, %d hazir, %d eksik' % (len(uygun), len(uygun) - len(eksik), len(eksik)))
    if LIMIT > 0: eksik = eksik[:LIMIT]

    for p in eksik:
        od = os.path.join(out_root, p['id']); os.makedirs(od, exist_ok=True)
        hedef = os.path.join(od, 'reel.mp4')
        ok = uret(p, hedef)
        if ok:
            ok, sebep = reel.kapi(hedef, p['id'])
            if not ok: print('ad reel: KAPI DURDURDU —', p['id'], '—', sebep)
        print('ad reel:', p['id'], 'ok' if ok else 'HATA')
        if ok:
            done[p['id']] = {'reel': '%s/ig/ad/%s/reel.mp4' % (BASE, p['id']),
                             'tr': p['tr'],
                             'caption': altyazi_metni(p, adlar(p)),
                             'yoresel': (adlar(p) or [''])[0]}

    for pid in list(done):                      # dosyasi gitmisse indeksten dus
        if not os.path.exists(os.path.join(out_root, pid, 'reel.mp4')): done.pop(pid)
    json.dump(done, open(ix, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ad indeks:', len(done), 'video')


if __name__ == '__main__':
    main()
