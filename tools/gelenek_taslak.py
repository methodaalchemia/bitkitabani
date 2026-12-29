#!/usr/bin/env python3
"""Her kayıt için `gelenek` alanı TASLAĞI üretir — yayımlamaz.

Neden böyle: Bussmann'a verilen söz, her kayıtta "bu bitki neden burada"
satırı. O satır ancak kaydın hangi geleneklerde belgelendiğini bilirsek
yazılabilir, ve bu bilgi hiçbir tipli alanda yok:

  - `kul` başlıkları serbest metin. Mekanik üretim "Kediler ve böcekler
    geleneğinde belgelenmiştir" gibi cümleler verdi.
  - `bolge` köken bölgesi, kullanım bölgesi değil: zencefil yalnız
    `asya`, oysa kullanımı Anadolu ve Avrupa'da belgeli.

Bu araç ikisini de yayımlamıyor. `kul` başlıklarını denetimli bir
coğrafya/kültür sözlüğünden geçirip ÖNERİ üretiyor; insan onaylayınca
kayda girer. 352 satırı sıfırdan yazmak yerine 352 satırı gözden
geçirmek — uydurma riski sıfır, çünkü onaysız hiçbir şey siteye çıkmıyor.

    python3 tools/gelenek_taslak.py        # veri/disa/gelenek-taslak.csv
"""
import csv
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)

# Kaynak/kanıt etiketleri gelenek değildir.
KAYNAK = re.compile(r'resmî liste|resmi liste|monograf|endikasyon|^Bugün|EMA|DSÖ|'
                    r'WHO|TİTCK|Cochrane|klinik|derleme|meta|'
                    # Düzenleyici kurum gelenek değildir: "Avrupa Birliği"
                    # sözlükteki "Avrupa"ya takılıp öneriye giriyordu.
                    r'Avrupa Birliği|Birleşik Krallık düzenleme|FDA', re.I)

VOC = ['Anadolu', 'Türkiye', 'Avrupa', 'Asya', 'Amazon', 'And', 'Kuzey Amerika',
       'Güney Amerika', 'Amerika', 'Afrika', 'Okyanusya', 'Antik Yunan', 'Antik Akdeniz',
       'Antik Mısır', 'Roma', 'Osmanlı', 'Çin', 'Hint', 'Hindistan', 'İran',
       'Japonya', 'Kore', 'Tibet', 'Meksika', 'Peru', 'Ekvador', 'Brezilya',
       'Avustralya', 'Karayipler', 'Mezoamerika', 'Akdeniz', 'Balkanlar',
       'Kafkasya', 'Sibirya', 'Orta Doğu', 'Arap', 'Endonezya', 'Himalaya',
       'Mağrip', 'Etiyopya', 'Ortadoğu', 'Macaristan', 'Küba', 'Shipibo', 'Asháninka', 'Mazatek', 'Navajo',
       'Lakota', 'Maya', 'Aztek', 'İnka', 'Quechua', 'Göbekli Tepe',
       'Mezopotamya', 'Bereketli Hilal', 'Ayurveda', 'Unani', 'Hipokrat',
       'Dioskorides', 'Karadeniz', 'Ege', 'İngiltere', 'Britanya', 'İskoçya',
       'İrlanda', 'Fas', 'Cezayir', 'Tunus', 'Mısır', 'Küba', 'Kolombiya',
       'Şili', 'Bolivya', 'Venezuela', 'Paraguay', 'Arjantin', 'Guyana',
       'Tropik Amerika', 'Orta Amerika', 'Batı Afrika', 'Doğu Afrika',
       'Güney Afrika', 'Madagaskar', 'Yeni Zelanda', 'Polinezya', 'Malezya',
       'Tayland', 'Vietnam', 'Filipinler', 'Sri Lanka', 'Nepal', 'Pakistan',
       'Afganistan', 'Suriye', 'Irak', 'Lübnan', 'Yemen', 'Umman', 'Rusya',
       'Ukrayna', 'Almanya', 'Fransa', 'İtalya', 'İspanya', 'Portekiz',
       'Yunanistan', 'Bulgaristan', 'Macaristan', 'İsviçre', 'Avusturya',
       'Polonya', 'İskandinav', 'Finlandiya', 'Uzak Doğu',
       # 26 Aralık 2026 — Kayıt hattı 149 tanınmayan başlığı tek tek okudu;
       # bunların hepsi adı konmuş bir yer, halk, kültür ya da belgelenmiş
       # metin geleneği. Tanınmadıkları için atılıyor ve kayıt "hiçbir
       # gelenekte belgelenmemiş" görünüyordu.
       'Iquitos', 'Chazuta', 'Alp bölgesi', 'Toroslar', 'Trakya', 'Marmara',
       'Güneydoğu', 'Bursa', 'Girit', 'Sokotra', 'Maluku', 'Valensiya',
       'Barbados', 'Benin', 'Estonya', 'Filistin', 'Ürdün', 'Özbekistan',
       'Galya', 'Florida', 'Teksas', 'Latin Amerika', 'Levant',
       'Kuzey Atlantik', 'Pasifik',
       # Halk ve kültür adları. ⚠️ Teknik'in ilk önerisi "Ardıç: Anadolu |
       # Orta Asya | Hititler" satırından Hititler'i atmaktı; Kayıt hattı
       # haklı olarak itiraz etti ve itiraz kabul edildi: ERA'nın kriteri
       # "en az bir gelenekte BELGELENMİŞ kullanım". Hitit kaydı ya da XIV.
       # yüzyıl Türkçe tıp metni tam olarak budur ve kaynağı belli olduğu
       # için "Anadolu"dan daha güçlü bir belgedir. Coğrafya listede diye
       # kültürü atmak, elimizdeki en iyi kanıtı atmak olur.
       'Hititler', 'Keltler', 'Çeroki', 'İrokua', 'magi',
       'Hinduizm', 'Budizm', 'Kutsal metinler',
       'Ortaçağ İslam tıbbı', 'Türkçe tıp metinleri', 'Orta Çağ', 'Rönesans',
       'Orta Asya']

IL = re.compile(r'(Ağrı|Mardin|Şırnak|Şanlıurfa|Bingöl|Muş|Muğla|Mersin|Adana|'
                r'Sivas|Gaziantep|Kastamonu|Yozgat|Konya|Kayseri|Erzurum|Hatay|'
                r'Isparta|Karaman|Balıkesir|Çanakkale|Kırklareli|Afyonkarahisar|'
                r'Manisa|Bitlis|Van|Tunceli|Elazığ|Diyarbakır|Siirt|Batman|Rize|'
                r'Trabzon|Artvin)\b')


# Tirenin sağındaki parçada bir YER geçebilir ("Baharat olarak — Avustralya'da
# yaprak ve meyve") ama bir ÇALIŞMA da geçebilir ("Sivrisinek denetiminde —
# Küba'da yapılan ölçüm"). Birincisi gelenek, ikincisi değil: Küba'da yapılmış
# bir deney Küba geleneği değildir. Ayıran şey yer adı değil, yanındaki isim.
CALISMA = re.compile(
    r'ölçüm|deneme|çalışma|araştırma|analiz|tarama|test|klinik|'
    r'tüp içi|hücre kültürü|randomize|meta-analiz|derleme|hayvan', re.I)


def oneri(q):
    """kul başlıklarından gelenek önerileri.

    İki sonuç döner: öneriler ve TANINMAYAN başlıklar.

    26 Aralık 2026 — neden ayrıldı: eski sürüm eşleşmeyen başlığı sessizce
    atıyordu ve iki ayrı durumu tek şey sayıyordu:

      1. Başlık gelenek DEĞİL (resmî liste, monograf, endikasyon) — atılmalı.
      2. Başlık sözlükte YOK ("Sivrisinek kovucu", "Halk hekimliğinde — ishal",
         "Baharat olarak — Avustralya'da yaprak ve meyve") — bu bilinmiyor,
         bilinmiyor olması gelenek olmadığı anlamına gelmez.

    İkisi birden atılınca 16 kayıtta öneri tamamen boşalıyor ve kayıt
    "hiçbir gelenekte belgelenmemiş" görünüyor — oysa kaydın kendisi böyle
    bir şey söylemiyor. ERA'nın dahil etme kriterinin yazıldığı alan bu;
    boş alan, hakem için yanlış başlıktan daha kötü. Tanınmayan başlık
    artık ayrı sütunda insana gösteriliyor, sessizce yok sayılmıyor.
    """
    out, bilinmeyen = [], []
    for u in (q.get('kul') or []):
        tam = str(u[0]).strip()
        a = tam.split('—')[0].strip().rstrip(',')
        if KAYNAK.search(a):
            continue                      # gelenek değil: kaynak/kanıt etiketi
        if (IL.match(a) or any(re.search(r'\b' + re.escape(v), a) for v in VOC)):
            if a not in out:
                out.append(a)
            continue
        # Başlığın kendisi tanınmadı; tirenin sağına bak.
        sag = tam.split('—', 1)[1].strip() if '—' in tam else ''
        if sag and not CALISMA.search(sag):
            yer = next((v for v in VOC if re.search(r'\b' + re.escape(v), sag)), None)
            if yer is None and IL.search(sag):
                yer = IL.search(sag).group(0)
            if yer:
                if yer not in out:
                    out.append(yer)
                continue
        if tam not in bilinmeyen:
            bilinmeyen.append(tam)        # sözlükte yok: insan baksın
    return out, bilinmeyen


def main():
    import build
    P = build.P
    yol = os.path.join(KOK, 'veri', 'disa', 'gelenek-taslak.csv')
    os.makedirs(os.path.dirname(yol), exist_ok=True)

    # ⚠️ 26 Aralık 2026: araç dosyayı baştan yazıyordu, yani her yeniden
    # üretim ONAY ve duzeltme sütunlarını siliyordu. 366 satırlık onay turu
    # başlamadan önce bunun düzelmesi gerekiyordu: sözlüğe tek terim eklemek
    # bile o güne kadar verilmiş bütün insan kararlarını götürürdü.
    # İnsanın yazdığı iki sütun korunur; makinenin ürettiği sütunlar yenilenir.
    onceki = {}
    if os.path.exists(yol):
        with open(yol, encoding='utf-8') as f:
            for satir in csv.DictReader(f):
                if satir.get('ONAY', '').strip() or satir.get('duzeltme', '').strip():
                    onceki[satir['id']] = (satir.get('ONAY', ''),
                                           satir.get('duzeltme', ''))
    bos = 0
    with open(yol, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'bitki', 'bilimsel_ad', 'ONERI_gelenek',
                    'TANINMAYAN_baslik', 'ham_kul_basliklari', 'ONAY',
                    'duzeltme'])
        for q in sorted(P, key=lambda x: x.get('no') or 0):
            o, bilinmeyen = oneri(q)
            if not o:
                bos += 1
            w.writerow([q['id'], q.get('tr', ''), q.get('la', ''),
                        ' | '.join(o),
                        ' | '.join(bilinmeyen),
                        ' | '.join(str(u[0]) for u in (q.get('kul') or [])),
                        *onceki.get(q['id'], ('', ''))])
    print('yazıldı: %s' % yol)
    if onceki:
        print('korunan insan kararı: %d satır (ONAY / duzeltme)' % len(onceki))
    print('%d kayıt · öneri çıkan %d · ÖNERİSİ BOŞ %d (elle yazılacak)'
          % (len(P), len(P) - bos, bos))
    if bos:
        print('⚠️ Önerisi boş kayıt ONAYLANMAZ: gelenek alanı boşalır ve kayıt '
              '"hiçbir gelenekte belgelenmemiş" görünür. TANINMAYAN_baslik '
              'sütununa bakıp elle yazın.')
    print()
    print('ONAY sütununa "e" yazılan satır kayda girer. Boş ya da farklı')
    print('bir şey yazılmışsa girmez. `duzeltme` sütunu doluysa öneri')
    print('yerine o kullanılır.')


if __name__ == '__main__':
    main()
