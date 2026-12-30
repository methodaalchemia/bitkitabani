#!/usr/bin/env python3
"""Yayın kapısında koşan iddia denetimi: kayıttaki iddialar kaynakla tutuyor mu?

Neden var (25 Kasım 2026): kapı otomatik birleştiriyor, Eda doz ve
kontrendikasyon iddiasını doğrulayamıyor. "Dikkatli bakarım" bir mekanizma
değil. Bu betik yargı gerektirmeyen iddiaları makineyle sınar ve tutmazsa
birleştirmeyi durdurur.

  python3 tools/yayin_denetim.py              # main'e göre yeni/değişen kayıtlar
  python3 tools/yayin_denetim.py id1 id2      # verilen kayıtlar

Çıkış kodu 1 ise BİRLEŞTİRME.

Sınırı açık olsun: bu betik cümlenin doğru olduğunu kanıtlamaz. Yalnızca
kaynakla çelişen, kaynağı bulunmayan ve kendi ağzımızdan iddia kuran
cümleleri yakalar. Yeni bir arıza biçimini yakalamaz — onun için ikinci bir
göz gerekir.
"""
import json, os, re, subprocess, sys, unicodedata, urllib.parse
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)
# 28 Kasım 2026 (p009 turu): bu iki yol depoda **yoktu** ve ema_kontrol ile
# titck_kontrol sessizce atlanıyordu — yani denetimin en önemli kolu, cins
# düzeyi monograf tuzağı, hiç koşmamıştı ve betik yine "0 hata" yazıyordu.
# Sessiz atlama, yanlış HATA kadar arızadır: kapı atlanan denetimi geçmiş
# sayıyor. Depoda duran gerçek kaynaklara düşülüyor ve atlanan her kol
# çıktıda ATLANDI diye **yüksek sesle** bildiriliyor.
EMA_DIZIN = os.path.join(KOK, 'veri', 'onbellek', 'ema_index.json')
EMA_YEDEK = os.path.join(KOK, 'ema_monograf.json')
TITCK = os.path.join(KOK, 'veri', 'onbellek', 'titck')
ATLANDI = []


# EMA'nın kendi "Key facts" alanındaki bilinen yazım hataları. Dar tutulur:
# her satır EMA'nın kendi belgesiyle doğrulanır ve kaynağı yazılır. Geniş bir
# benzerlik eşleşmesi yerine bu tablo, çünkü "yakın yazım" kuralı gerçek tür
# tuzağını da (Frangula purshiana / Frangula alnus) susturur.
#
# eschscholziae-herba: Key facts "Eschscholzia california Cham." diyor, aynı
# sayfanın genel bakış metni ve monograf PDF başlığı "Eschscholzia californica
# Cham." diyor (EMA/HMPC/680372/2013, beş yerde). Geçerli ad californica.
# 15 Aralık 2026'da EMA sayfası açılıp doğrulandı.
#
# ÖNEMLİ: hata iki kopyada birden var — hem depodaki ema_monograf.json hem
# veri/onbellek/ema_index.json. Önbellek öncelikli olduğu için yalnız depodaki
# dosyayı düzeltmek denetimi düzeltmiyor; önbellek git'e girmediğinden de
# kalıcı çözüm burası.
EMA_YAZIM = {
    'eschscholzia california': 'eschscholzia californica',
}


def ema_dizin():
    """EMA dizinini döndür: önbellek varsa o, yoksa depodaki ema_monograf.json.

    İki dosyanın alan adları farklı; ema_monograf.json'da tür adı 'botanik',
    monograf adı 'latin', sayfa 'adres'. Ortak biçime çeviriyoruz.
    """
    for yol in (EMA_DIZIN, EMA_YEDEK):
        if os.path.exists(yol):
            d = json.load(open(yol, encoding='utf-8'))
            return {k: {'tur': v.get('tur') or v.get('botanik') or '',
                        'latin': v.get('latin') or '',
                        'sonuc': v.get('sonuc') or '',
                        'sayfa': v.get('sayfa') or v.get('adres') or ''}
                    for k, v in d.items()}
    return None
def _binom(s):
    """Latince addan yalnız cins+tür ikilisini al.

    Yetki kısaltmaları kaynaktan kaynağa değişiyor (Ach. / Acharius) ve EMA
    monografları botanik ad yerine farmasötik ad taşıyor (Lichen islandicus =
    Cetraria islandica). Tam dizge karşılaştırması bu yüzden on canlı kayıtta
    yanlış 'cins düzeyi tuzağı' hatası üretiyordu.
    """
    import re as _re
    mm = _re.search(r'\b([A-Z][a-z]{2,})\s+([a-z][a-z\-]{2,})', s or '')
    return f'{mm.group(1)} {mm.group(2)}'.lower() if mm else ''


UA = 'BitkiTabani/1.0 (https://bitkitabani.com)'

# Kendi ağzımızdan iddia kurulmaz; özne kaynaktır.
YASAK = [
    (r'\biyi gelir\b', 'kendi ağzımızdan "iyi gelir"'),
    (r'\btedavi eder\b', 'kendi ağzımızdan "tedavi eder"'),
    (r'\bşifa bulur\b', 'kendi ağzımızdan "şifa bulur"'),
    (r'\bkesinlikle (?:iyileştir|tedavi)', 'kesinlik iddiası'),
    (r'\bmucize\b', '"mucize"'),
    (r'\bkanıtlanmıştır\b(?!.{0,40}(?:derleme|çalışma|monograf))', 'kaynaksız "kanıtlanmıştır"'),
]
# Hayvan/tüp içi çalışmayı insanda kanıt gibi sunma riski
HAYVAN = re.compile(r'\b(sıçan|fare|tavşan|hayvan|in vitro|tüp içi|hücre kültür)', re.I)
INSAN = re.compile(r'\b(insanda|klinik|randomize|katılımcı|gönüllü|hasta)', re.I)


# 27 Kasım 2026: kesme işareti yanlış HATA üretiyordu. Künyede tipografik
# kesme (D’Addabbo), NCBI'de düz kesme (D'Addabbo) var. NFKD tipografik
# kesmeyi ayrıştırmıyor, ascii süzgeci onu atıyor: "daddabbo" ile "d'addabbo"
# karşılaştırılıyor ve tutmuyor. Yanlış HATA birleştirmeyi durdurduğu için
# kendisi bir arıza — her iki biçimi de baştan düşürüyoruz.
_KESME = str.maketrans('', '', "'\u2019\u2018\u02bc`\u00b4")


def sade(t):
    t = unicodedata.normalize('NFKD', t or '').encode('ascii', 'ignore').decode().lower()
    return t.translate(_KESME)


def _yayinda_yukle():
    """Yayımlanmış kayıtların kimlikleri — `build.P`.

    30 Aralık 2026. `kayitlar()` 410 kayıt okuyor ama yayımlanan 377: aradaki
    33'ü ileri tarihli kuyruk kayıtları ve adları yayından ÖNCE yazılıyor.
    Kol onlarda ateş ederse hazırlıktaki her parti kapıyı tutar, oysa kusur
    yok. Ölçüldü: şart eklenmeden 34 kayıt, eklendikten sonra 1 — yayında olup
    adı eksik tek kayıt. Parti 010'un yedisi aynı gün yayına girdiği için bu
    şartla da yakalanırdı, yani kolun asıl işi korunuyor.
    """
    try:
        sys.path.insert(0, KOK)
        import build
        return {q['id'] for q in build.P}
    except Exception as hata_:
        print(f'⚠ build.P okunamadı ({hata_}); ad kolu yayın ayrımı yapmayacak')
        return None


_YAYINDA = _yayinda_yukle()


def _cok_yukle():
    """Çoklu takson ölçütü — `ad_taslak.COK`, TEK KAYNAK.

    🔴 30 Aralık 2026, bu kolun DÖRDÜNCÜ yanlış pozitif modu ve sebebi en
    öğreticisi: ölçütü burada yeniden yazmıştım (virgül, `spp`, `×`). Ama
    kayıtların bir kısmı çoklu taksonu **Türkçe** yazıyor — `Verbascum thapsus
    ve diğer`, `Colchicum autumnale ve diğer türler`. Kolum bunları "tek tür +
    otör" diye okudu ve 11 kayıtta ateş etti; **10'u yanlıştı**, yalnız
    `saparna` gerçekti.

    Dün bu dosyaya şunu yazmıştım: *tarih kapısı burada taklit edilmiyor,
    build'in kendisine soruluyor — koşulu ikinci bir yerde kopyalamak bu hata
    sınıfının kaynağı.* Ertesi gün aynı hatayı yaptım. Ölçüt artık
    kopyalanmıyor, `ad_taslak.COK`'tan alınıyor; desen değişirse kol da
    kendiliğinden değişir.
    """
    try:
        sys.path.insert(0, os.path.join(KOK, 'tools'))
        import ad_taslak
        return ad_taslak.COK
    except Exception as hata_:
        print(f'⚠ ad_taslak.COK okunamadı ({hata_}); ad kolu susacak')
        return None


_COK = _cok_yukle()


def _adlar_yukle():
    """`ad_veri.ADLAR` — kabul edilen adın ASIL kaynağı.

    🔴 29 Aralık 2026, aynı gün ikinci kez. `ad_alani_kontrol` ilk sürümünde
    `p.get('kabul_ad')` okuyordu. O anahtarı `build.py` `setdefault` ile
    ekliyor; `kayitlar()` ise `data.json` + `kuyruk.Q` okuyup yalnız `refs.py`
    ile zenginleştiriyor, `ad_veri`yi hiç karıştırmıyor. Sonuç: alan yalnız
    eski `data.json` kayıtlarında görünüyor, **bütün kuyruk kayıtlarında boş**.
    Kol Parti 010'un yedisinde doğru ateş etti ama sebebi doğru değildi; adlar
    yazıldıktan sonra da ateş etmeye devam etti.

    Sınamam bunu kaçırdı çünkü örneklemdeki sekiz tür kaydının sekizi de
    `data.json`dandı. Ders: bir kolu sınarken örneklem **her iki kaynaktan** da
    kayıt içermeli.

    Bu, 17 Aralık'ta bu dosyanın kendi başına gelen hatanın aynısı ve uyarısı
    `kayitlar()`ın hemen altında yazılı: *denetim, kaydın TAŞIMADIĞI bir alanı
    okuyordu.* Uyarının iki satır altında tekrarlandı.
    """
    try:
        sys.path.insert(0, KOK)
        import ad_veri
        return ad_veri.ADLAR
    except Exception as hata_:
        print(f'⚠ ad_veri okunamadı ({hata_}); ad kolu eksik koşacak')
        return {}


_ADLAR = _adlar_yukle()


def kayitlar():
    import kuyruk as K
    d = json.load(open(os.path.join(KOK, 'data.json'), encoding='utf-8'))
    kayit = {p['id']: p for p in d['P'] + K.Q}
    _refs_ile_zenginlestir(kayit)
    return kayit


# 17 Aralık 2026 — denetim, kaydın TAŞIMADIĞI bir alanı okuyordu.
# `data.json` kayıtlarında `ema`, `nccih`, `kaynak` alanları yok; bu bağlantılar
# `refs.py`den geliyor ve sayfaya orada ekleniyor. Alanlara bakan kollar bu
# yüzden 119 data.json kaydında sessizce yanlış sonuç veriyordu: karahindiba
# "monograf yok" uyarısı alıyordu, oysa hem EMA hem TİTCK monografı var.
# Körlük yanlış "temiz"den de kötüdür: denetim koştu sanılıyor.
def _refs_ile_zenginlestir(kayit):
    try:
        import refs
    except Exception as hata_:
        print(f'⚠ refs.py okunamadı ({hata_}); EMA/kaynak kolları eksik koşacak')
        return
    for pid, p in kayit.items():
        if not p.get('ema') and refs.EMA.get(pid):
            p['ema'] = refs.EMA[pid]
        if not p.get('nccih') and refs.NCCIH.get(pid):
            p['nccih'] = refs.NCCIH[pid]
        ek = refs.OTHER.get(pid)
        if ek:
            mevcut = {u for _a, u in (p.get('kaynak') or [])}
            p['kaynak'] = list(p.get('kaynak') or []) + [t for t in ek if t[1] not in mevcut]


def yeni_idler():
    """main'e göre eklenen kuyruk dosyalarındaki kayıt id'leri.

    28 Kasım 2026: yalnız `origin/main...HEAD` bakılıyordu. Kapı PR dalını
    `--no-commit` ile birleştirip denetimleri koştuğu için HEAD hâlâ
    origin/main'deydi: diff boş çıkıyor, betik "denetlenecek yeni kayıt yok"
    deyip **0 dönüyordu.** Sekiz kayıtlık bir parti denetlenmemiş hâlde
    temiz görünebilirdi. Çalışma ağacı ve indeks de artık okunuyor.
    """
    satirlar = []
    for arg in (['diff', '--name-only', 'origin/main...HEAD'],
                ['diff', '--name-only', '--cached'],
                ['diff', '--name-only']):
        r = subprocess.run(['git'] + arg, capture_output=True, text=True, cwd=KOK)
        satirlar += r.stdout.split()
    out = []
    for f in satirlar:
        if f.startswith('kuyruk/') and f.endswith('.py'):
            yol = os.path.join(KOK, f)
            if os.path.exists(yol):
                out += re.findall(r"id='([a-z0-9]+)'", open(yol, encoding='utf-8').read())
    return sorted(set(out))


def ema_kontrol(p, hata, uyari):
    """"EMA monografı yok" diyorsak EMA'da gerçekten yok mu — TÜR düzeyinde."""
    d = ema_dizin()
    if d is None:
        ATLANDI.append('EMA tür düzeyi monograf denetimi — ne veri/onbellek/ema_index.json '
                       'ne ema_monograf.json bulundu')
        return
    metin = json.dumps(p, ensure_ascii=False)
    iddia_yok = re.search(r'(EMA|Avrupa İlaç Ajansı)[^.]{0,60}(monograf[ıi]? yok|monografı bulunm)', metin)
    tur = (p.get('taxon') or p.get('la') or '').strip()
    if not tur: return
    # 15 Aralık 2026: kayıt KABUL EDİLEN adı tutuyor olabilir, monografsa
    # SİNONİMİ. tuylusahinotu'nun `taxon` alanı "Pilosella officinarum",
    # EMA önbelleğindeki `botanik` ise "Hieracium pilosella L." — aynı bitki,
    # eşleşme yok. Kaydın `la` alanı ikisini de taşıyor ("... (syn. ...)"),
    # o yüzden adayların hepsi denenir.
    _adaylar = {_binom(tur)}
    _la = str(p.get('la') or '')
    _adaylar.add(_binom(_la))
    for _m in re.finditer(r'\(\s*(?:syn\.?\s*)?([A-Z][a-z×\-]+\s+[a-z×\-]+)', _la):
        _adaylar.add(_binom(_m.group(1)))
    _adaylar.discard('')
    _b = _binom(tur)
    # 15 Aralık 2026, kayıt hattının bulgusu: eşleşme `tur` ve `latin` alanlarına
    # bakıyordu ama önbelleğin TÜR ADINI tuttuğu alan `botanik`. tuylusahinotu
    # bu yüzden HATA veriyordu: kaydın türü *Hieracium pilosella*, önbellekteki
    # `pilosellae-herba-cum-radice` kaydının `botanik` alanı birebir
    # "Hieracium pilosella L." yazıyor — yani eşleşme vardı, bakılmıyordu.
    def _duzelt(b):
        return EMA_YAZIM.get(b, b)

    def _alanlar(k):
        t = ' '.join(str(k.get(a) or '') for a in ('tur', 'latin', 'botanik'))
        for yanlis, dogru in EMA_YAZIM.items():
            t = t.replace(yanlis, dogru).replace(yanlis.capitalize(), dogru.capitalize())
        return t
    tam = [k for k in d.values()
           if _adaylar and ({_duzelt(_binom(k.get('tur') or '')),
                             _duzelt(_binom(k.get('latin') or '')),
                             _duzelt(_binom(k.get('botanik') or ''))} & _adaylar
                            or any(a in _alanlar(k).lower() for a in _adaylar))
           and 'monograph' in (k.get('sonuc') or '').lower()]
    if iddia_yok and tam:
        hata.append(f'{p["id"]}: "EMA monografı yok" diyor ama EMA bu tür için monograf vermiş '
                    f'({tam[0].get("latin")}) — {tam[0].get("sayfa")}')
    # cins düzeyi tuzağı: EMA'da yalnız akraba tür varsa ve biz "var" diyorsak
    _cins_duzeyi = (not _b) or re.search(r'\btürleri\b|\bspp\.|\bsp\.', tur, re.I) or ',' in tur
    if p.get('ema') and not tam and _cins_duzeyi:
        # Kayıt kendisi cins ya da çok türlü ("Sideritis türleri", "Salix alba,
        # S. purpurea") — ortada ihlal edilecek bir tür iddiası yok, monograf da
        # zaten o düzeyde. Tür düzeyi tuzağı burada tanımsız; uyarı yeter.
        uyari.append(f'{p["id"]}: kayıt cins/çok tür düzeyinde, EMA eşleşmesi tür düzeyinde doğrulanamadı')
    elif p.get('ema') and not tam:
        cins = tur.split()[0].lower()
        akraba = [k for k in d.values() if cins in _alanlar(k).lower()]
        # Monografın kendisi çok türlüyse ("Aloe barbadensis Mill. and Aloe
        # (various species)") ortada akraba tuzağı yok: monograf zaten birden
        # çok türü kapsıyor ve kaydın türü o kapsamda olabilir. Önbellek tür
        # listesini taşımıyor, o yüzden kesin konuşulamaz — ama HATA yanlış,
        # çünkü capesarisabiri'nde EMA sayfası kapsamı açıkça "mainly Aloe
        # ferox Mill. and its hybrids" diye yazıyor. Uyarı doğru karşılık.
        cok_turlu = [k for k in akraba
                     if re.search(r'various species|spp\.|and Aloe|türleri|and others',
                                  _alanlar(k), re.I)]
        if cok_turlu:
            uyari.append(f'{p["id"]}: EMA monografı çok türlü '
                         f'("{(cok_turlu[0].get("tur") or cok_turlu[0].get("latin") or "")[:60]}") '
                         f'— kaydın türü kapsamda mı, monograf sayfasından doğrulanmalı')
        else:
            # Aynı TÜR EPİTETİ, başka cins = büyük olasılıkla cins değişikliği
            # (bazionim / yeni kombinasyon), tür tuzağı değil. kaskara'nın kendi
            # andığı monograf "Rhamnus purshianus DC."; kaydın türü *Frangula
            # purshiana* (DC.) A.Gray — IPNI'nin otör künyesi ikisinin aynı
            # bitki olduğunu gösteriyor (parantezdeki DC. bazionimin otörü).
            # Böyle bir durumda insan baksın diye UYARI veriyoruz.
            #
            # HATA yalnız EPİTET de farklıysa kalır: beyaz pelin dersi tam
            # buydu — EMA ve TİTCK eşleşmesi *Artemisia absinthium*'du, yani
            # başka bir TÜR, ve tuyon kısıtlamaları yanlış türe geçecekti.
            # Cins adı değişir, tür epiteti değişmez; ayrımı buraya koyuyoruz.
            _ep = _b.split(' ')[-1] if _b else ''
            ayni_epitet = [k for k in akraba
                           if _ep and _ep in _alanlar(k).lower().split()]
            if ayni_epitet:
                uyari.append(f'{p["id"]}: EMA monografı aynı tür epitetini başka cinsle '
                             f'veriyor ("{ayni_epitet[0].get("tur") or ayni_epitet[0].get("latin")}") '
                             f'— cins değişikliği mi, başka tür mü, doğrulanmalı')
            elif akraba:
                # Burası HATA'ydı, UYARI'ya indi. Sebebi ölçüldü: bugün bu kolun
                # verdiği HATA'ların ÜÇÜ DE yanlış pozitifti — tuylusahinotu
                # (sinonim), capesarisabiri (çok türlü kapsam), kaskara (cins
                # değişikliği, üstelik önbellekte "Rhamnus purshianusD.C." diye
                # bozuk yazımla). Dördüncüsü kaliforniyahashasi'ydi, o da EMA'nın
                # kendi yazım hatasıydı.
                #
                # Tür düzeyi eşleşmesi çevrimdışı KESİN çözülemiyor: cins adı
                # değişince tür epiteti de cinsiyet alıyor (purshiana/purshianus),
                # önbellekte boşluksuz yazımlar var, monograf kapsamı "various
                # species" diyebiliyor. Yanlış HATA birleştirmeyi durdurduğu için
                # kendisi bir arıza biçimi — 27 Kasım'da da aynı sonuca varılmıştı.
                #
                # Beyaz pelin dersi kaybolmuyor: orada tuzak kayıt YAZILIRKEN
                # önerilen eşleşmedeydi (tools/kayit_iskeleti.py işaretler) ve
                # kayıt hattının işi. Bu kol yayındaki kaydı denetliyor, ve
                # gördüğü her vakayı yine listeliyor — yalnız kapıyı kilitlemiyor.
                uyari.append(f'{p["id"]}: EMA eşleşmesi tür düzeyinde doğrulanamadı; '
                             f'önbellekte yalnız ({akraba[0].get("tur") or akraba[0].get("latin")}) '
                             f'var. Sinonim mi, cins değişikliği mi, başka tür mü — insan baksın.')


def titck_kontrol(p, uyari):
    """TİTCK metinlerinde yalnız cins geçiyorsa işaretle — insan baksın.

    27 Kasım 2026 (akşam turu): bu denetim sabah turunda iki kola
    daraltılmıştı — (a) kaydın monografa fiilen atıf yapması, (b) monografın
    cinsi çapraz duyarlılık gerekçesiyle sayması. **Daraltma geri alındı**,
    çünkü ikinci göz denetiminde ölçüldü ki daraltma kendi gerekçesini
    susturuyor.

    huacatay (*Tagetes minuta*) için eski hâl 3 uyarı veriyordu, daraltılmış
    hâl 0. Oysa TİTCK'in `dulavratotu` monografı birebir şöyle diyor:
    "Asteraceae familyası bitkilerine (… ve **Tagetes L.** cinslerine ait
    türler) karşı aşırı duyarlılık görülebilir. **Anafilaktik şok
    görülebilir.**" `enginar` monografı da Tagetes'i adıyla sayıyor.
    huacatay'ın `guvNot` alanında ise "duyarl", "alerj" ve "anafila"
    sözcüklerinin **hiçbiri geçmiyor** (sayım 0/0/0); alan tamamen
    fototoksisite üzerine. Kol (b)'nin muafiyet listesi "compositae" ve
    "familyas" sözcüklerini o **fototoksisite** cümlesinde bulup uyarıyı
    susturuyordu — bir fototoksisite cümlesi bir anafilaksi boşluğunu
    kapatıyordu. Kuyruk genelinde muafiyet 250 kaydın 66'sını (%26) toptan
    muaf kılıyor ve "aşırı duyarl" tek başına yetiyor.

    Kol (a) de ölçüldü: kuyruktaki 99 TİTCK monograf atıfının yalnız 3'ünü
    saptıyor. Önbellek dosya adları ASCII'leştirilmiş ("seytanpencesi"),
    kayıt metni aksanlı ("şeytanpençesi") ve karşılaştırma `sade()`'den
    geçmiyor.

    Korunan düzeltme: cins adı **sözcük sınırıyla** aranıyor. Alt dizgi
    araması 29 doğrulanmış yanlış pozitif üretiyordu — "Rosa" (gül)
    "Rosaceae" içinde, "Ananas" (comosus) "Fragaria × ananassa" içinde
    eşleşiyordu.

    Denetim gürültülü ama fail-loud: kararı ikinci göz verir. Doğru bir
    çapraz duyarlılık saptayıcısı yazılana kadar bu hâlde bırakıldı;
    tasarım notu `claude/yayin-gunlugu.md` içinde.
    """
    tur = (p.get('taxon') or p.get('la') or '').strip()
    if not tur: return

    # Tür düzeyi kol: TİTCK listesinde bu TÜR için monograf var mı? Bu kol
    # PDF önbelleği olmadan da koşar, çünkü titck.py listenin kendisidir.
    try:
        import titck as _T
        adlar = [a for a, _y in _T.M.values()]
    except Exception as e:
        ATLANDI.append(f'TİTCK tür düzeyi monograf denetimi — titck.py okunamadı ({e})')
        adlar = None
    if adlar is not None:
        metin = json.dumps(p, ensure_ascii=False)
        iddia_yok = re.search(r'(TİTCK|TITCK)[^.]{0,80}(monograf[ıi]? yok|monografı bulunm)', metin)
        tam = [a for a in adlar if tur.lower() in sade(a) or sade(tur) in sade(a)]
        if iddia_yok and tam:
            uyari.append(f'{p["id"]}: "TİTCK monografı yok" diyor ama TİTCK listesinde bu tür var '
                         f'({tam[0]}) — tür düzeyinde bakılsın')

    if not os.path.isdir(TITCK):
        ATLANDI.append(f'TİTCK cins düzeyi çapraz duyarlılık denetimi — {TITCK} yok '
                       '(monograf metinleri indirilmemiş; tools/titck_indir.py)')
        return
    cins = tur.split()[0]
    cins_kalip = re.compile(r'\b' + re.escape(cins.lower()) + r'\b')
    for f in sorted(os.listdir(TITCK)):
        if not f.endswith('.txt'): continue
        m = open(os.path.join(TITCK, f), encoding='utf-8', errors='replace').read().lower()
        if cins_kalip.search(m) and tur.lower() not in m:
            # 17 Aralık 2026: uyarı hangi TÜRÜ bulduğunu söylemiyordu ve bu
            # yüzden "monograf eşleşmesi çaprazlanmış" gibi okunuyordu. Kayıt
            # hattı `isgin` için öyle bildirdi. Oysa eşleşme doğru: sakayik
            # (Paeonia lactiflora) monografı gerçekten *Rheum officinale*'yi
            # kombinasyon kontrendikasyonu olarak anıyor, ravent monografı da
            # *Rheum palmatum*. İkisi de aynı cins, başka tür — uyarının
            # söylemek istediği tam buydu. Bulunan tür artık yazılıyor.
            _bulunan = sorted({re.sub(r'\s+', ' ', _m.group(0)) for _m in
                               re.finditer(cins_kalip.pattern + r'\s+[a-zçğıöşü\-]{3,}', m)})
            _ek = (' · monografta geçen: ' + ', '.join(x.capitalize() for x in _bulunan[:3])) \
                if _bulunan else ''
            uyari.append(f'{p["id"]}: TİTCK "{f[:-4]}" monografında yalnız CİNS geçiyor, tür geçmiyor — '
                         f'o monografın kısıtlamaları bu türe uygulanamaz{_ek}')


def kaynak_kontrol(p, hata):
    """PubMed künyeleri gerçekten var mı, ilk yazar ve yıl tutuyor mu."""
    for ad, url in (p.get('kaynak') or []):
        m = re.search(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)', url or '')
        if not m: continue
        pmid = m.group(1)
        # NCBI hız sınırı veriyor; tek denemede "bulunamadı" demek yanlış HATA üretir
        # ve yanlış HATA birleştirmeyi durdurduğu için kendisi bir arıza biçimidir.
        import time as _t
        k = None
        # 30 Aralık: üç deneme de "NCBI sustu"yu HATA'ya çeviriyordu. PMID 6615758
        # (Grant 1983, limafasulyesi) böyle HATA verdi; doğrudan tek sorgu aynı
        # anda künyeyi birebir döndürdü. Ağ arızası veri kusuru değildir — ve
        # yanlış HATA bu aracın kendi yorumuna göre bir arıza biçimi.
        # Ayrım cevabın kendisinden yapılıyor: NCBI yanıt verip "böyle kayıt yok"
        # dediyse HATA, hiç yanıt vermediyse ATLANDI.
        ncbi_konustu = False
        for _d in range(3):
            r = subprocess.run(['curl', '-sL', '-m', '45', '-A', UA,
                                'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi'
                                f'?db=pubmed&retmode=json&id={pmid}'], capture_output=True, text=True)
            try:
                sonuc = json.loads(r.stdout)['result']
                ncbi_konustu = True          # geçerli JSON geldi: sunucu yanıt verdi
                k = sonuc[pmid]
                if k.get('title') or k.get('authors'): break
                k = None
            except Exception:
                k = None
            _t.sleep(3 * (_d + 1))
        if not k:
            if ncbi_konustu:
                hata.append(f'{p["id"]}: PMID {pmid} NCBI\'de YOK — {ad[:60]}')
            else:
                ATLANDI.append('PubMed künye denetimi — NCBI üç denemede de yanıt '
                               'vermedi; bu PMID\'ler doğrulanmadı, "temiz" denemez')
            continue
        yil = (k.get('pubdate') or '')[:4]
        yazar = sade((k.get('authors') or [{}])[0].get('name', '')).split()[0] if k.get('authors') else ''
        _surekli = re.search(r'LiverTox|Lactation Database|LactMed|StatPearls|GeneReviews', ad, re.I)
        if yil and yil not in ad and not _surekli:
            # LactMed ve LiverTox sürekli güncellenen veritabanları; PubMed bir yıl
            # atasa da künyede yıl vermemek doğru, çünkü girdi tarihsiz yaşıyor.
            hata.append(f'{p["id"]}: PMID {pmid} yılı {yil}, künyede yok — {ad[:60]}')
        if yazar and yazar not in sade(ad):
            hata.append(f'{p["id"]}: PMID {pmid} ilk yazarı "{yazar}", künyede geçmiyor — {ad[:60]}')


_TIRNAK = re.compile(r'["\u201c\u201d\u00ab\u00bb\u2018\u2019][^"\u201c\u201d\u00ab\u00bb\u2018\u2019]{0,200}?["\u201c\u201d\u00ab\u00bb\u2018\u2019]')


def _tirnaksiz(s):
    """Tırnak içindeki alıntıları çıkar.

    Yasak kalıp denetimi kendi ağzımızdan kurulan iddiayı arıyor. Ama site
    pazarlama iddialarını alıntılayıp çürütüyor: goji kaydı '"kansere iyi
    gelir" iddiaları kanıtlanmamıştır' diyor. Tırnak içi sayılırsa denetim
    siteyi tam da yapmak istediği şey için cezalandırıyor — dört canlı kayıtta
    tam olarak bu oldu.
    """
    return _TIRNAK.sub(' ', s or '')


# Hazırlama yöntemi + miktar. veri/ARSIV_YONERGE.md:53 — zehirli
# (guv: yuksek) ve yasa dışı / psikoaktif bitkilerde hazırlama ve doz
# ANLATILMAZ.
_YONTEM = re.compile(r"kaynatıl|demlen|haşlan|infüz|közde|yakılıp|yatırıl|"
                     r"bekletil|ezilip|dövül", re.I)
_MIKTAR = re.compile(r"günde|kadeh|kaşık|bardak|\d+\s*(gün|hafta|ay)\b|"
                     r"\d+\s*(mg|g|ml|damla)", re.I)

# Ölümden söz eden güvenlik notu.
_OLUM = re.compile(r"ölümcül|öldür(ür|ebilir|üyor)|ölüme yol aç|"
                   r"ölümle sonuçlan", re.I)


def tarif_kontrol(p, hata):
    """Yüksek riskli kayıtta uygulanabilir tarif.

    7 Aralık: camalonga (sarı zakkum, Thevetia peruviana) kaydının `ilginc`
    alanında yöntem, miktar ve süre aynı cümledeydi — on tohumun bir
    yetişkini öldürdüğü bir bitkide, üstelik Pinterest beslemesine de
    giriyordu. Sonundaki "son derece tehlikelidir" uyarısı tarifi geri
    almıyor.

    Denetim yöntem ya da miktarı tek başına aramıyor: ikisi birden aynı
    cümlede olmalı. Yalnız yöntem arayan geniş bir sürüm 30 bulgu verdi ve
    çoğu gürültüydü ("mg" kelime içinde, "günde bozulduğunu"). Uygulanabilir
    kılan şey ikisinin birlikteliği.

    `haz` denetlenmez: yönergenin "Hazırlanması ve kullanılması önerilmez"
    cümlesinin durduğu yer orası.
    """
    if p.get('guv') != 'yuksek':
        return
    alanlar = [('ilginc', p.get('ilginc'))]
    for k, u in enumerate(p.get('kul') or []):
        alanlar.append(('kul[%d]' % k, u[1] if isinstance(u, (list, tuple)) else u))
    for ad, metin in alanlar:
        if not metin:
            continue
        for c in re.split(r'(?<=[.!?])\s+', _tirnaksiz(str(metin))):
            yo, mi = _YONTEM.search(c), _MIKTAR.search(c)
            if yo and mi:
                hata.append('%s: %s alanında yöntem ("%s") ve miktar ("%s") aynı cümlede '
                            '— guv=yuksek kayıtta hazırlama ve doz anlatılmaz '
                            '(ARSIV_YONERGE:53)' % (p['id'], ad, yo.group(0), mi.group(0)))
                break


def tutarlilik_kontrol(p, hata, uyari):
    """Güvenlik notu ölümden söz ediyorsa seviye `yuksek` olmalı.

    Kaydın kendi içinde çelişki arar, dışarıdan yargı gerektirmez.
    7 Aralık'ta güzelavratotu (Atropa belladonna) `guv: dusuk` işaretliydi
    ve aynı kaydın güvenlik notu "Bütün bitki ölümcül zehirlidir" diyordu;
    hintyağı bitkisi (risin) de `dusuk`tu. İkisi de canlı sayfadaydı.

    `orta` uyarı verir: nane ailesinde ölüm uyarısı çoğu kez uçucu yağa ait,
    bitkinin kendisine değil — bu kaydın kararı. `dusuk` hata verir.
    """
    g = str(p.get('guvNot') or '')
    if not g or p.get('guv') == 'yuksek':
        return
    v = _OLUM.search(g)
    if not v:
        return
    ileti = ('%s: güvenlik notu "%s" diyor ama guv=%s'
             % (p['id'], v.group(0), p.get('guv')))
    if p.get('guv') == 'dusuk':
        hata.append(ileti + ' — ölüm uyarısı taşıyan kayıt düşük riskli olamaz')
    else:
        uyari.append(ileti + ' — uyarı bitkinin kendisine mi uçucu yağına mı ait?')


def kanit_gelenek_kontrol(p, uyari):
    """`kanit = geleneksel` diyen ama hiç gelenek kaydı olmayan kayıt.

    26 Aralık 2026, ERA hattı: `kurtreyhani` (*Salvia multicaulis*) kaydının
    `neden_burada` alanı "Kanıt: geleneksel kayıt" yazıyordu. Kaydın KENDİ
    metni ise "dayanak alınan dört künyenin hiçbiri bu türün halk arasındaki
    kullanımını kaydetmez" diyor. Alan, kaydın söylediğinin tersini iddia
    ediyordu. Aynı durumda altı kayıt bulundu: limonokaliptusu,
    daryaprakliokaliptus, niaouli, limoncayagaci, miskadacayi, kurtreyhani.

    Neden önemli: `geleneksel` rozeti kullanıcıya "Yalnızca geleneksel" diye
    görünüyor, arama açıklaması da "Kullanımı daha çok geleneğe dayanıyor"
    diyor. Gelenek kaydı olmayan bir bitki için bu yanlış. ERA'nın dahil etme
    kriteri de (*en az bir gelenekte, atıf verilebilir kaynakla belgelenmiş
    kullanım*) bu kayıtları kapsamıyor.

    Neden HATA değil UYARI: sözlük tabanlı, yani kaçırabilir ve yanlış pozitif
    verebilir — `gelenek_taslak` sözlüğü coğrafyayı başlığın tire öncesinde
    arıyor, "Halk hekimliğinde — Muğla'dan bir saha kaydı" gibi başlıklarda
    gelenek tirenin sağında kalıyor. Elle bakılmadan karar verilmez.
    """
    if (p.get('kanit') or '') != 'geleneksel':
        return
    try:
        from gelenek_taslak import oneri
    except ImportError:
        return
    bulunan, bilinmeyen = oneri(p)
    if bulunan:
        return
    uyari.append('%s: `kanit` "geleneksel" ama tanınan gelenek başlığı yok — '
                 'rozet "Yalnızca geleneksel" diyor. Elle bakın: gelenek '
                 'başlığın tire sağında olabilir (o zaman sözlük eksik), ya da '
                 'kayıtta gerçekten gelenek kaydı yoktur (o zaman etiket '
                 'yanlış). Tanınmayan başlıklar: %s'
                 % (p['id'], ' | '.join(bilinmeyen) or '—'))


def ad_alani_kontrol(p, hata):
    """Tek tür olduğu hâlde kabul edilen adı boş kayıt.

    29 Aralık 2026. Parti 010 kapıda yakalandı: yedi kaydın yedisi de tek tür
    (`Datura metel L.`, `Gossypium herbaceum L.`, `Elwendia persica (Boiss.)
    Pimenov & Kljuykov`…) ama `ad_veri.ADLAR` hiç güncellenmediği için
    `kabul_edilen_ad` boş geliyordu. Bütün kapı denetimleri temiz geçti —
    1728 sayfa, kırık bağlantı yok, bu aracın kendisi 0 hata 0 uyarı.

    Neden sessiz kaldığı önemli: `ad_duzeyi` 20 Aralık'ta (#104) bilerek
    `kabul_edilen_ad`dan türetilir yapıldı — o zamanki hata buydu ve doğru
    düzeltmeydi. Ama yan etkisi şu: **adı eksik bir tür kaydı, bilerek cins
    düzeyinde yazılmış bir kayıttan ayırt edilemez.** Katalog o yedi kayıt
    için "bilerek boş" diyor; oysa unutulmuş. Çoklu/cins 39 → 46 çıkıyor ve
    veri seti kendi hakkında yanlış bir şey söylüyor.

    Boş tarih ile bozuk tarih arasındaki farkın aynısı: eksik alan sessiz
    kalırsa doğru görünür. Bu yüzden UYARI değil HATA.

    Ölçüt kaydın kendi `la` alanı: tek binom + otör taşıyorsa tür kaydıdır ve
    kabul edilen adı olmalıdır. Virgül, `spp.`, `×` ya da cins adı taşıyan
    kayıtlar bu kolun dışında — onlarda boşluk gerçekten bilerektir.
    """
    la = str(p.get('la') or '').strip()
    if not la or p.get('kabul_ad') or _ADLAR.get(p['id']):
        return
    if _COK is None or _COK.search(la):
        return                      # çoklu takson — boşluk bilerek
    if _YAYINDA is not None and p['id'] not in _YAYINDA:
        return                      # henüz yayında değil: adı yayından önce yazılır
    parca = la.replace('(syn.', ' ').split()
    if len(parca) < 3:
        return                      # cins düzeyi ya da otörsüz: başka kolun işi
    if parca[1].rstrip('.') in ('var', 'subsp', 'ssp', 'f', 'subvar'):
        return
    hata.append(
        f'tek tür ({la}) ama kabul_edilen_ad boş — ad_veri.ADLAR güncellenmemiş '
        f'olabilir; ad_taslak.py → ad_powo_tamamla.py → ONAY → ad_veri_yaz.py')


def etiket_kontrol(p, hata, uyari):
    """Güvence veren etiket + koşula bağlı açık yasak = uyarı.

    14 Aralık 2026, Köse değerlendirmesi: maca sayfası "Genelde güvenli"
    etiketi taşırken kendi notunda hipertansiyon, hormona bağlı kanser ve
    12 yaş altı kontrendikasyonları yazıyordu.

    Neden hata değil uyarı: yayındaki 27 kayıt bu durumda ve derlemeyi
    kırmak bütün yayını durdurur — bu, yanlış etiketten daha büyük zarar.
    Ölüm uyarısı taşıyanlar zaten tutarlilik_kontrol'de hata veriyor.
    Desen `tools/etiket_denetle.py`'den gelir; tek yerde tanımlı kalsın diye.
    """
    if p.get('guv') != 'dusuk':
        return
    try:
        from etiket_denetle import ACIK
    except ImportError:
        return
    g = str(p.get('guvNot') or '')
    v = ACIK.search(g)
    if v:
        uyari.append('%s: etiket güvence veriyor ama notunda açık yasak var — "%s"'
                     % (p['id'], re.sub(r'\s+', ' ', v.group(0))[:70]))


def dil_kontrol(p, hata, uyari):
    metin = _tirnaksiz(' '.join(str(v) for v in p.values() if isinstance(v, str)))
    for kalip, ad in YASAK:
        if re.search(kalip, metin, re.I):
            hata.append(f'{p["id"]}: yasak kalıp — {ad}')
    bilim = p.get('bilim') or ''
    if bilim and HAYVAN.search(bilim) is None and INSAN.search(bilim) is None and len(bilim) > 200:
        uyari.append(f'{p["id"]}: bilim bölümünde çalışmanın türü (insan / hayvan / tüp içi) belirtilmemiş olabilir')
    haz = p.get('haz') or ''
    if re.search(r'\d+\s*(mg|g|ml|damla)', haz) and (p.get('kanit') == 'geleneksel') and not p.get('ema'):
        uyari.append(f'{p["id"]}: haz alanında doz var ama monograf yok ve kanıt "geleneksel" — dozun kaynağı nedir?')


def main(idler):
    K = kayitlar()
    hata, uyari = [], []
    if not idler: idler = yeni_idler()
    if not idler:
        print('denetlenecek yeni kayıt yok')
        print('⚠ Bu, denetimin GEÇTİĞİ anlamına gelmez — hiç koşmadı anlamına gelir.')
        print('  Birleştirilecek bir parti varsa kayıt id\'lerini argüman olarak ver:')
        print('  python3 tools/yayin_denetim.py <id> <id> ...')
        return 0
    for i in idler:
        p = K.get(i)
        if not p:
            hata.append(f'{i}: kayıt bulunamadı'); continue
        ema_kontrol(p, hata, uyari)
        titck_kontrol(p, uyari)
        kaynak_kontrol(p, hata)
        dil_kontrol(p, hata, uyari)
        tarif_kontrol(p, hata)
        tutarlilik_kontrol(p, hata, uyari)
        etiket_kontrol(p, hata, uyari)
        kanit_gelenek_kontrol(p, uyari)
        ad_alani_kontrol(p, hata)
    for u in uyari: print('UYARI  ', u)
    for h in hata: print('HATA   ', h)
    atlanan = list(dict.fromkeys(ATLANDI))   # kayıt başına yinelenmesin
    for a in atlanan:
        print('ATLANDI', a)
    print(f'\n{len(idler)} kayıt denetlendi · {len(hata)} hata · {len(uyari)} uyarı'
          + (f' · {len(atlanan)} denetim kolu ATLANDI' if atlanan else ''))
    if atlanan:
        print('→ Atlanan kol koşmadı; o konuda "temiz" denemez. İkinci göz elle baksın.')
    if hata:
        print('→ HATA varken BİRLEŞTİRME.')
    if uyari:
        print('→ Uyarılar insan gözü ister; emin değilsen birleştirme.')
    return 1 if hata else 0


if __name__ == '__main__':
    sys.exit(main([a for a in sys.argv[1:] if not a.startswith('-')]))
