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
       'Güney Amerika', 'Afrika', 'Okyanusya', 'Antik Yunan', 'Antik Akdeniz',
       'Antik Mısır', 'Roma', 'Osmanlı', 'Çin', 'Hint', 'Hindistan', 'İran',
       'Japonya', 'Kore', 'Tibet', 'Meksika', 'Peru', 'Ekvador', 'Brezilya',
       'Avustralya', 'Karayipler', 'Mezoamerika', 'Akdeniz', 'Balkanlar',
       'Kafkasya', 'Sibirya', 'Orta Doğu', 'Arap', 'Endonezya', 'Himalaya',
       'Mağrip', 'Etiyopya', 'Shipibo', 'Asháninka', 'Mazatek', 'Navajo',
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
       'Polonya', 'İskandinav', 'Finlandiya', 'Uzak Doğu']

IL = re.compile(r'^(Ağrı|Mardin|Şırnak|Şanlıurfa|Bingöl|Muş|Muğla|Mersin|Adana|'
                r'Sivas|Gaziantep|Kastamonu|Yozgat|Konya|Kayseri|Erzurum|Hatay|'
                r'Isparta|Karaman|Balıkesir|Çanakkale|Kırklareli|Afyonkarahisar|'
                r'Manisa|Bitlis|Van|Tunceli|Elazığ|Diyarbakır|Siirt|Batman|Rize|'
                r'Trabzon|Artvin)\b')


def oneri(q):
    """kul başlıklarından gelenek önerileri. Eşleşmeyen başlık atlanır."""
    out = []
    for u in (q.get('kul') or []):
        a = str(u[0]).split('—')[0].strip().rstrip(',')
        if KAYNAK.search(a):
            continue
        if (IL.match(a) or any(re.search(r'\b' + re.escape(v), a) for v in VOC)) \
                and a not in out:
            out.append(a)
    return out


def main():
    import build
    P = build.P
    yol = os.path.join(KOK, 'veri', 'disa', 'gelenek-taslak.csv')
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    bos = 0
    with open(yol, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'bitki', 'bilimsel_ad', 'ONERI_gelenek',
                    'ham_kul_basliklari', 'ONAY', 'duzeltme'])
        for q in sorted(P, key=lambda x: x.get('no') or 0):
            o = oneri(q)
            if not o:
                bos += 1
            w.writerow([q['id'], q.get('tr', ''), q.get('la', ''),
                        ' | '.join(o),
                        ' | '.join(str(u[0]) for u in (q.get('kul') or [])),
                        '', ''])
    print('yazıldı: %s' % yol)
    print('%d kayıt · öneri çıkan %d · elle bakılacak %d'
          % (len(P), len(P) - bos, bos))
    print()
    print('ONAY sütununa "e" yazılan satır kayda girer. Boş ya da farklı')
    print('bir şey yazılmışsa girmez. `duzeltme` sütunu doluysa öneri')
    print('yerine o kullanılır.')


if __name__ == '__main__':
    main()
