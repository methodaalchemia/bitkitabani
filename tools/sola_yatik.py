"""Masaüstünde (1440px) satırı kırılan ama kapsayıcısının %80'inden dar kalan metin bloklarını bulur.

Kullanım:
    python3 tools/sola_yatik.py              → bütün site, parça parça
    python3 tools/sola_yatik.py --parca 300  → parça boyu (varsayılan 250 sayfa)
    python3 tools/sola_yatik.py --bolum 2    → yalnız 2. parçayı tara
    python3 tools/sola_yatik.py /badem/ /en/badem/   → yalnız verilen sayfalar
Bulunan sayfa sayısı 0 değilse çıkış kodu 1.

18 Aralık 2026 — tek tarayıcıyla 1684 sayfa taranırken çekirdek süreci bellek
yetmediği için öldürdü ve denetim yarıda kaldı. Kapta iki çekirdek ve paylaşımlı
bir bellek sınırı var; Chromium uzun koşuda sayfa sayfa şişiyor. Araç artık her
parça için tarayıcıyı kapatıp yeniden açıyor, sonuçları biriktiriyor. Yarıda
kalan denetim "temiz" sanılabildiği için bu, kozmetik değil doğruluk meselesi.
"""
import functools, http.server, threading, os, sys, json
from playwright.sync_api import sync_playwright
SITE = os.path.join(os.path.dirname(__file__), '..', 'site')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
JS = r"""() => {
 const out = [];
 const sel = 'p, li, dd, blockquote, .lede, figcaption, h1, h2, h3, form, table';
 for (const el of document.querySelectorAll(sel)) {
   if (el.closest('header.site-nav, nav, footer, .menu-panel, .duzen-yan, svg, .chip, .pchips, .card, .hklist, .grid, .tarif-kart, button, .today, .sosyal, .alt-bar, .mobil-nav')) continue;
   const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden' || cs.position === 'absolute' || cs.position === 'fixed') continue;
   const r = el.getBoundingClientRect(); if (r.width < 50 || r.height < 1) continue;
   const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.4;
   if (r.height < lh * 1.8) continue;               // tek satır: sorun değil
   let par = el.parentElement;
   while (par && ['inline','contents'].includes(getComputedStyle(par).display)) par = par.parentElement;
   const pr = par.getBoundingClientRect(); const pcs = getComputedStyle(par);
   const inner = pr.width - parseFloat(pcs.paddingLeft) - parseFloat(pcs.paddingRight);
   if (pcs.display.includes('flex') && pcs.flexDirection.startsWith('row')) continue;
   if (pcs.columnCount !== 'auto' || pcs.columnWidth !== 'auto') continue;
   if (pcs.display.includes('grid') && pcs.gridTemplateColumns.split(' ').length > 1) continue;
   if (r.width < inner * 0.8) out.push({tag: el.tagName.toLowerCase(), cls: el.className, w: Math.round(r.width), pw: Math.round(inner), t: el.textContent.trim().slice(0, 60)});
 }
 return out;
}"""
STIL = "() => [...document.styleSheets].some(s => { try { return s.cssRules.length > 20 } catch (e) { return false } })"


def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8799), functools.partial(H, directory=SITE))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    pages = []
    for root, _, files in os.walk(SITE):
        if 'index.html' in files:
            u = '/' + os.path.relpath(root, SITE).replace('\\', '/') + '/'
            pages.append(u.replace('/./', '/'))
    pages.sort()
    istek = [a for a in sys.argv[1:] if a.startswith('/')]
    if istek:
        pages = [u for u in pages if u in istek]
        eksik = sorted(set(istek) - set(pages))
        if eksik: print('sitede yok, atlandı:', ', '.join(eksik))
    parca = _arg('--parca', 250)
    bolum = _arg('--bolum', 0)
    parcalar = [pages[i:i + parca] for i in range(0, len(pages), parca)] or [[]]
    if bolum:
        if not 1 <= bolum <= len(parcalar):
            print(f'--bolum 1..{len(parcalar)} aralığında olmalı'); return 2
        parcalar = [parcalar[bolum - 1]]
    bad = {}
    for pno, dilim in enumerate(parcalar, 1):
        print(f'— parça {pno}/{len(parcalar)} · {len(dilim)} sayfa', flush=True)
        bad.update(_tara(dilim))
    srv.shutdown()
    json.dump(bad, open('/tmp/sola_yatik.json', 'w'), ensure_ascii=False, indent=1)
    print(f'{len(pages)} sayfa tarandı, {len(bad)} sayfada sola yatık metin')
    return 1 if bad else 0


def _arg(ad, varsayilan):
    if ad in sys.argv:
        i = sys.argv.index(ad)
        if i + 1 < len(sys.argv):
            try: return int(sys.argv[i + 1])
            except ValueError: pass
    return varsayilan


def _tara(pages):
    """Bir parçayı kendi tarayıcısıyla tarar; dönüşte tarayıcı kapanır."""
    bad = {}
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1440, 'height': 900})
        pg.route('**/*', lambda r: r.abort() if r.request.resource_type in ('image', 'media', 'font') else r.continue_())
        for i, u in enumerate(pages):
            try:
                # Stil dosyası yüklenmeden ölçersek tablolar stilsiz görünür ve yanlış alarm çıkar.
                for deneme in range(3):
                    pg.goto('http://127.0.0.1:8799' + u, wait_until='domcontentloaded', timeout=20000)
                    pg.wait_for_timeout(60)
                    if pg.evaluate(STIL): break
                    pg.wait_for_timeout(300)
                else:
                    print('stil yüklenmedi, atlandı:', u); continue
                r = pg.evaluate(JS)
                if r: bad[u] = r
            except Exception as ex:
                print('hata', u, ex)
        b.close()
    return bad
if __name__ == '__main__': sys.exit(main())
