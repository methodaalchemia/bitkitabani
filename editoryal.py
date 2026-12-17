# -*- coding: utf-8 -*-
"""Elle yazılan editoryal gönderiler. Otomasyon tek biçim kalır; bu dosya yalnızca
belirtilen günde belirtilen yuvanın metnini değiştirir, hattı durdurmaz ya da silmez.

yuva='ogle'  → Facebook 17:30 + Threads 17:24
yuva='soru'  → Threads 21:24–23:30 (anekdot/efsane için; ölçülen en iyi saat)

metin   : Facebook'a giden tam metin (uzunluk sınırı yok)
threads : Threads'e giden kısa sürüm (495 karakterde kesilir)
gorsel  : tam adres; boş bırakılırsa bitkinin site fotoğrafı kullanılır
bitki   : görseli ondan alınır (katalog id)

Kaynak: hepsi kendi kayıtlarımızdan; uydurma iddia yok, kaynak kişi ve köy adı geçmez.
Biçim kuralı (23 Kasım ölçümü): her gönderi soru ya da sezgiye aykırı olguyla açılır;
haftada bir kişisel anı biçimi (etkileşim alan tek biçim); duyuru biçimi kullanılmaz.
"""

EDITORYAL = [

dict(yayin='2026-11-25', yuva='ogle', bitki='zencefil',
 metin="""Zencefil doğada yetişmez.

Yabani hâli yok. Binlerce yıldır yalnızca insan eliyle, rizomundan parça alınarak çoğaltılmış. Yani elinizdeki her zencefil, birinin bir başkasına verdiği parçanın devamı.

Hindistan'da Ayurveda'da "evrensel ilaç" sayılır; Çin'de soğuk algınlığında taze rizomu kaynatılır. Araştırmalara gelince: EMA taşıt tutmasına bağlı bulantıda iyi yerleşmiş kullanım olarak tanıyor. Eklem ağrısı ve kilo verme iddiaları için kanıt zayıf.

Kan sulandırıcı kullanıyorsanız ya da safra taşınız varsa, takviye almadan önce hekiminize danışın.

Kaynaklarıyla: bitkitabani.com/zencefil""",
 threads="""Zencefil doğada yetişmez.

Yabani hâli yok. Binlerce yıldır yalnızca insan eliyle, rizomundan parça alınarak çoğaltılmış. Elinizdeki her zencefil, birinin bir başkasına verdiği parçanın devamı.

EMA, taşıt tutmasına bağlı bulantıda iyi yerleşmiş kullanım olarak tanıyor. Eklem ağrısı ve kilo verme iddiaları için kanıt zayıf.

bitkitabani.com/zencefil"""),

dict(yayin='2026-11-26', yuva='soru', bitki='ardic',
 metin="""Cin içkisinin adı ardıç kozalağından geliyor: Felemenkçe "jenever".

Aynı kozalak Anadolu'da içilmez, yakılır. Yörükler ardıç dalını tutuşturup evi ve ağılı tütsüler.

Binlerce kilometre ötede, Kırgız ve Moğol şamanizminde de aynı şey yapılır: arça dumanı törenden önce mekânı ve insanları arındırır.

Bir ağaç, üç ayrı iş.

bitkitabani.com/ardic""",
 threads="""Cin içkisinin adı ardıç kozalağından geliyor: Felemenkçe "jenever".

Aynı kozalak Anadolu'da içilmez, yakılır. Yörükler ardıç dalını tutuşturup evi ve ağılı tütsüler.

Binlerce kilometre ötede, Kırgız ve Moğol şamanizminde de aynı şey yapılır: arça dumanı törenden önce mekânı ve insanları arındırır.

Bir ağaç, üç ayrı iş.

bitkitabani.com/ardic"""),

dict(yayin='2026-11-26', yuva='ogle', bitki='meyan',
 metin="""Meyan kökünün dünyadaki en büyük alıcılarından biri tütün sanayisi.

Sigaraya tat vermek için kullanılıyor. Oysa Güneydoğu'da Ramazan'da şerbeti içilir, öksürüğe ve mide yanmasına karşı kökü çiğnenir. Çin tıbbında ise en sık kullanılan bitkilerden biridir — diğer otları "uyumlu hâle getirdiği" için neredeyse her reçeteye eklenir.

Şekerden 50 kat tatlı. Ama düzenli ve yüksek miktarda tüketimi tansiyonu yükseltir, potasyumu düşürür. Tansiyon, kalp ve böbrek hastaları ile gebeler kaçınmalı.

Kaynaklarıyla: bitkitabani.com/meyan""",
 threads="""Meyan kökünün dünyadaki en büyük alıcılarından biri tütün sanayisi.

Oysa Güneydoğu'da Ramazan'da şerbeti içilir. Çin tıbbında ise en sık kullanılan bitkilerden biri — diğer otları "uyumlu hâle getirdiği" için neredeyse her reçeteye ekleniyor.

Şekerden 50 kat tatlı. Düzenli ve yüksek tüketim tansiyonu yükseltir; tansiyon, kalp ve böbrek hastaları ile gebeler kaçınmalı.

bitkitabani.com/meyan"""),

dict(yayin='2026-11-27', yuva='soru', bitki='kusburnu',
 metin="""İkinci Dünya Savaşı'nda İngiltere'ye portakal girmiyordu.

C vitamini açığını kapatmak için çocuklar çalılıklara gönderildi: kuşburnu toplamaya.

İşin tuhafı, bugün biliyoruz ki o meyveyi kurutmak ve kaynatmak C vitamininin büyük kısmını götürüyor. Yani kış çayından beklenen şey, beklendiği kadar değil.

bitkitabani.com/kusburnu""",
 threads="""İkinci Dünya Savaşı'nda İngiltere'ye portakal girmiyordu.

C vitamini açığını kapatmak için çocuklar çalılıklara gönderildi: kuşburnu toplamaya.

İşin tuhafı, bugün biliyoruz ki o meyveyi kurutmak ve kaynatmak C vitamininin büyük kısmını götürüyor. Yani kış çayından beklenen şey, beklendiği kadar değil.

bitkitabani.com/kusburnu"""),

dict(yayin='2026-11-30', yuva='ogle', bitki='ihlamur',
 metin="""Üşüttüğümüzde evde çay değil, "o çay" demlenirdi.

Mutfakta ayrı bir kavanozu vardı. Kaynatılmazdı — "kaynatırsan uçar" denirdi; su demlikte biraz dinlendirilir, sonra üstüne dökülürdü. Bardağa konunca kokusu bütün eve yayılırdı.

Yıllar sonra öğrendim ki o çiçekler haziranda toplanıyormuş. Yani kışın içtiğimiz şey, yazdan kalan bir şeymiş.

Ihlamurdan bahsediyorum.

Sizin evinizde kışın hangi çay demlenirdi? Yorumlarda buluşalım.

Kaynaklarıyla: bitkitabani.com/ihlamur""",
 threads="""Üşüttüğümüzde evde çay değil, "o çay" demlenirdi.

Kaynatılmazdı — "kaynatırsan uçar" denirdi; su demlikte dinlendirilir, sonra üstüne dökülürdü.

Yıllar sonra öğrendim ki o çiçekler haziranda toplanıyormuş. Kışın içtiğimiz şey, yazdan kalan bir şeymiş.

Ihlamurdan bahsediyorum.

bitkitabani.com/ihlamur"""),

dict(yayin='2026-12-01', yuva='ogle', bitki='kusburnu',
 metin="""İngiltere'de çocuklar neden kuşburnu toplamaya seferber edildi?

İkinci Dünya Savaşı'nda ülkeye narenciye girmiyordu. C vitamini açığını kapatmak için çocuklar çalılıklara gönderildi.

Bugün bilinen şu: taze meyve C vitamini bakımından gerçekten çok zengin — ama kurutma ve kaynatma bu vitamini büyük ölçüde azaltıyor. Yani kış çayınızdan beklediğiniz C vitamini, beklediğiniz kadar olmayabilir.

Çekirdeklerin çevresindeki tüyler ağzı ve bağırsağı tahriş eder; süzmeden tüketmeyin.

Kaynaklarıyla: bitkitabani.com/kusburnu""",
 threads="""Taze kuşburnu C vitamini bakımından çok zengin.

Ama kurutmak ve kaynatmak bu vitamini büyük ölçüde azaltıyor. Yani kış çayınızdan beklediğiniz C vitamini, beklediğiniz kadar olmayabilir.

Çekirdeklerin çevresindeki tüyler ağzı ve bağırsağı tahriş eder; süzmeden tüketmeyin.

bitkitabani.com/kusburnu"""),

dict(yayin='2026-12-02', yuva='ogle', bitki='ardic',
 metin="""Cin içkisinin adı nereden geliyor?

Ardıç kozalağından. Felemenkçe "jenever" — tadı da oradan.

Aynı kozalağın Anadolu'da bambaşka bir işi var: Yörükler ardıç dalını yakıp evi, ağılı ve hastayı tütsüler. Kırgız, Kazak ve Moğol şamanizminde arça dumanı kötü ruhları kovar; törenlerden önce mekân ve insanlar bu dumanla arındırılır.

Kozalağın uzun süreli ya da yüksek dozda alınması böbreği tahriş edebilir. Gebelikte ve böbrek hastalığında kullanılmamalı.

Kaynaklarıyla: bitkitabani.com/ardic""",
 threads="""Cin içkisinin adı ardıç kozalağından: Felemenkçe "jenever".

Anadolu'da aynı kozalak içilmez, yakılır: Yörükler ardıç dalıyla evi ve ağılı tütsüler.

Kozalağın uzun süreli ya da yüksek dozda alınması böbreği tahriş edebilir. Gebelikte ve böbrek hastalığında kullanılmamalı.

bitkitabani.com/ardic"""),

dict(yayin='2026-11-28', yuva='soru', bitki='meyan',
 metin="""Çin tıbbında meyan kökü neredeyse her reçetede var.

Tek başına bir derde deva olduğu için değil — diğer otları "uyumlu hâle getirdiği" için ekleniyor. Reçetenin arabulucusu gibi.

Güneydoğu'da ise Ramazan'da şerbeti içilir; serinletici ve mide dostu sayılır.

Şekerden 50 kat tatlı olan bu kök, bugün en çok tütün sanayisine satılıyor.

bitkitabani.com/meyan""",
 threads="""Çin tıbbında meyan kökü neredeyse her reçetede var.

Tek başına bir derde deva olduğu için değil — diğer otları "uyumlu hâle getirdiği" için ekleniyor. Reçetenin arabulucusu gibi.

Güneydoğu'da ise Ramazan'da şerbeti içilir.

Şekerden 50 kat tatlı olan bu kök, bugün en çok tütün sanayisine satılıyor.

bitkitabani.com/meyan"""),

dict(yayin='2026-11-27', yuva='ogle', bitki='ihlamur',
 metin="""Kış çayı dediğimiz ıhlamurun çiçekleri haziranda toplanır.

Ağacın kendisi birkaç yüz yıl yaşayabiliyor; Avrupa'da köy meydanlarının, buluşmaların ağacı. İstanbul'da da sokak ağacı olarak yaygın — yazın altından geçtiğiniz ağaç, kışın bardağınızda.

EMA, ıhlamur çiçeğini soğuk algınlığı belirtileri ve hafif zihinsel stres için geleneksel kullanımda tanıyor. Klinik çalışması az.

TİTCK monografı lityumla etkileşim bildiriyor. EMA gebelikte ve emzirirken yeterli veri olmadığı için önermiyor.

Kaynaklarıyla: bitkitabani.com/ihlamur""",
 threads="""Kış çayı dediğimiz ıhlamurun çiçekleri haziranda toplanır.

Ağaç birkaç yüz yıl yaşayabiliyor. İstanbul'da sokak ağacı olarak yaygın — yazın altından geçtiğiniz ağaç, kışın bardağınızda.

EMA soğuk algınlığı belirtileri ve hafif zihinsel stres için geleneksel kullanımda tanıyor; klinik çalışması az.

bitkitabani.com/ihlamur"""),

dict(yayin='2026-11-28', yuva='ogle', bitki='adacayi',
 metin="""Bardağınızdaki adaçayı nereden geldi?

Türkiye'de satılan adaçayının çoğu tarladan değil, yabandan toplanıyor. Aşırı toplama bazı bölgelerde popülasyonları azaltıyor.

Latince adı "salvare" kökünden gelir: iyileştirmek, kurtarmak. Orta Çağ Avrupa'sında her derde deva sayılırdı. Ege ve Akdeniz köylerinde boğaz ağrısı ve soğuk algınlığı için demlenir, ıhlamur ve ayva yaprağıyla karıştırılır.

Tuyon içerdiği için uzun süre ve yüksek dozda kullanılmamalı. Gebelik, emzirme ve epilepside önerilmez.

Kaynaklarıyla: bitkitabani.com/adacayi""",
 threads="""Türkiye'de satılan adaçayının çoğu tarladan değil, yabandan toplanıyor. Aşırı toplama bazı bölgelerde popülasyonları azaltıyor.

Latince adı "salvare" kökünden: iyileştirmek, kurtarmak.

Tuyon içerdiği için uzun süre ve yüksek dozda kullanılmamalı. Gebelik, emzirme ve epilepside önerilmez.

bitkitabani.com/adacayi"""),

# --- Aralık seti: haftada iki editoryal anekdot, 'soru' yuvası (21:24–23:30) ---
# Veri hattının 3 Aralık ölçümü: son on kalıp gönderi 13–100 görüntüleme aldı;
# muskat–Manhattan anekdotu 14.400, Muş gulik efsanesi 4.500. Fark biçim ve saat.
# Kalıp 'Günün kavramı' gönderileri azaltılmadı; yalnız bu günlerin soru yuvası
# anekdotla değişiyor — zaten etkileşim getirmeyen biçim oydu.

dict(yayin='2026-12-06', yuva='soru', bitki='uzerlik',
 metin="""Nazar için yakılan tohum ile Amazon'un tören içeceği aynı maddeyi taşıyor.

Üzerlik tohumu harmin ve harmalin içerir — β-karbolin alkaloitleri. Bu maddeler MAO-A enzimini geri dönüşümlü olarak baskılar. Ayahuasca sarmaşığındaki etken maddeler aynı aileden.

Aynı molekül, iki ayrı iş: Anadolu'da nazar dumanında yanıyor, Amazon'da tören içeceğinin omurgasını oluşturuyor.

Üzerliğin tedavi edici kullanımı için insan çalışması yok ve bitki yüksek riskli sayılıyor. İlaç kullanıyorsanız hekiminize ya da eczacınıza danışın.

Kaynaklarıyla: bitkitabani.com/uzerlik""",
 threads="""Nazar için yakılan tohum ile Amazon'un tören içeceği aynı maddeyi taşıyor.

Üzerlik tohumu harmin ve harmalin içerir; bu maddeler MAO-A enzimini geri dönüşümlü baskılar. Ayahuasca sarmaşığındaki etken maddeler aynı aileden.

Aynı molekül, iki ayrı iş: biri nazar dumanında yanıyor, öteki tören içeceğinin omurgası.

Tedavi edici kullanımı için insan çalışması yok, bitki yüksek riskli. İlaç kullanıyorsanız hekiminize danışın.

bitkitabani.com/uzerlik"""),

dict(yayin='2026-12-07', yuva='soru', bitki='pelin',
 metin="""Bir Nobel ödülü, bitkiyi kaynatmamak gerektiğini fark etmekten çıktı.

Tu Youyou artemisinini arıyordu. Sıcak suyla yaptığı özütler zayıf çıkıyordu. MS 4. yüzyıldan kalma bir Çin tıp kitabındaki tarife döndü: bitkiyi kaynatmak yerine soğuk suda beklet.

Tatlı pelinden (Artemisia annua) çıkarılan artemisinin bugün sıtma tedavisinin temeli. Keşif 2015 Nobel Tıp Ödülü'nü aldı.

Karıştırılmasın: mutfakta ve rafta gördüğünüz acı pelin başka bir tür. EMA onu iştahsızlık ve hazımsızlık için geleneksel kullanımda tanıyor — sıtma ilacı o değil.

Kaynaklarıyla: bitkitabani.com/pelin""",
 threads="""Bir Nobel ödülü, bitkiyi kaynatmamak gerektiğini fark etmekten çıktı.

Tu Youyou'nun sıcak su özütleri zayıf çıkıyordu. MS 4. yüzyıldan kalma bir Çin tıp kitabındaki tarife döndü: kaynatmak yerine soğuk suda beklet.

Tatlı pelinden çıkarılan artemisinin bugün sıtma tedavisinin temeli; keşif 2015 Nobel Tıp Ödülü'nü aldı.

Karıştırılmasın: raftaki acı pelin başka bir tür. EMA onu iştahsızlık ve hazımsızlıkta tanıyor, sıtma ilacı o değil.

bitkitabani.com/pelin"""),

dict(yayin='2026-12-13', yuva='soru', bitki='adamotu',
 metin="""Birbirini hiç görmemiş iki kültür, insana benzeyen köke aynı gücü yükledi.

Doğu Asya'da ginseng, Akdeniz'de adamotu. İkisi de insan biçimli kökü yüzünden kutsal ve büyülü sayıldı. Adamotunun köpekle sökülmesi efsanesi MS 1. yüzyılda tarihçi Josephus'un yazılarında bile geçiyor.

Ama benzerlik biçimde kalıyor. Adamotu kökü skopolamin ve hiyosiyamin içerir; antik çağdaki anestezi kullanımı bu maddelerin uyutucu etkisiyle açıklanıyor. Bitki yüksek riskli, kendi kendine kullanılacak bir şey değil.

Ginsengde ginsenozitler var; bazı çalışmalarda kan şekeri ve bağışıklık üzerinde küçük etkiler bulundu, NCCIH kanıtın sınırlı olduğunu belirtiyor.

Kaynaklarıyla: bitkitabani.com/adamotu""",
 threads="""Birbirini hiç görmemiş iki kültür, insana benzeyen köke aynı gücü yükledi.

Doğu Asya'da ginseng, Akdeniz'de adamotu. Adamotunun köpekle sökülmesi efsanesi MS 1. yüzyılda Josephus'ta bile geçiyor.

Benzerlik biçimde kalıyor: adamotu kökü skopolamin ve hiyosiyamin içerir, antik anestezi kullanımı bununla açıklanıyor. Bitki yüksek riskli.

Ginsengde ginsenozitler var; NCCIH kanıtın sınırlı olduğunu belirtiyor.

bitkitabani.com/adamotu"""),

dict(yayin='2026-12-14', yuva='soru', bitki='achiote',
 metin="""Buzdolabınızdaki kaşarın turuncusu bir Amazon tohumundan geliyor.

Achiote tohumunun kırmızı kaplamasındaki biksin, E160b koduyla dünyada yaygın bir gıda boyası — peynire ve tereyağına rengini veren o. Amazon'da aynı boya yüze ve bedene sürülüyor; İspanyollar Tsáchila halkına bu yüzden "Colorados", yani kırmızılar dedi.

Anadolu'nun kırmızısı başka bir kökten: kök boya. O boya "Türk kırmızısı" adıyla dünyaya yayıldı ve 18. yüzyılda Avrupa tekniğin sırrını çözmeye çalıştı.

Tuhaf bir ayrıntı: kök boya yiyen hayvanların kemikleri pembeleşir. 18. yüzyılda kemik büyümesi bu yolla incelendi.

Kaynaklarıyla: bitkitabani.com/achiote""",
 threads="""Buzdolabınızdaki kaşarın turuncusu bir Amazon tohumundan geliyor.

Achiote tohumundaki biksin, E160b koduyla yaygın bir gıda boyası — peynire ve tereyağına rengini veren o. Amazon'da aynı boya yüze sürülüyor.

Anadolu'nun kırmızısı başka bir kökten: kök boya. "Türk kırmızısı" adıyla dünyaya yayıldı.

Tuhaf ayrıntı: kök boya yiyen hayvanların kemikleri pembeleşir; 18. yüzyılda kemik büyümesi bu yolla incelendi.

bitkitabani.com/achiote"""),

# --- Facebook editoryal: haftada iki, 'ogle' yuvası (Facebook 17:30 + Threads 17:24) ---
# Veri hattı 3 Aralık: geçen hafta 24 Facebook gönderisi 759 izleyici getirdi,
# parça başına ~26 kişi; editoryal gönderiler 400–1.300 bandındaydı. Hedef artık
# gönderi sayısı değil, editoryal gönderi sayısı. Otomasyon aynen sürüyor.

dict(yayin='2026-12-09', yuva='ogle', bitki='salep',
 metin="""Bir bardak salebin arkasında kaç orkide var?

Bir kilogram salep için 1.000 ile 4.000 arasında orkide yumrusu gerekiyor. Yumru demek, bitkinin tamamı demek — toplanınca yerine yenisi gelmiyor.

Salep yalnız bizim kış içeceğimiz değil. 18. yüzyılda Londra sokaklarında "saloop" adıyla sıcak satılıyordu; kahvehaneler yaygınlaşmadan önce sabah içeceği oydu. Maraş dondurmasına o çekilen kıvamı veren de aynı madde: glukomannan denen müsilaj.

Boğazı yumuşattığı söylenir ve müsilaj bunu açıklayabilir, ama tıbbi iddialar için klinik çalışma yok.

Kaynaklarıyla: bitkitabani.com/salep""",
 threads="""Bir bardak salebin arkasında kaç orkide var?

Bir kilogram salep için 1.000–4.000 orkide yumrusu gerekiyor. Yumru demek bitkinin tamamı demek; toplanınca yerine yenisi gelmiyor.

18. yüzyılda Londra sokaklarında "saloop" adıyla satılıyordu. Maraş dondurmasına kıvamını veren de aynı madde.

Boğazı yumuşattığı söylenir, müsilaj bunu açıklayabilir — ama klinik çalışma yok.

bitkitabani.com/salep"""),

dict(yayin='2026-12-12', yuva='ogle', bitki='kina',
 metin="""Kına gecesinde ellere yakılan şeyin Amazon'da bir karşılığı var.

Kına rengini lavson adlı maddeden alıyor; cildin üst katmanındaki keratine bağlanıyor ve birkaç hafta kalıyor. Kalıcı değil, ama bir gecede de çıkmıyor — tam olarak bir geçişi işaretlemeye yetecek kadar.

Amazon'da aynı işi huito görüyor. Ham meyvenin suyu bedene sürülüyor, birkaç saat içinde lacivert-siyaha dönüyor, iki hafta kalıyor. Rengi genipin veriyor, deride proteinlerle tepkimeye girerek.

İki kıta, birbirinden habersiz, aynı fikre varmış: töreni bedene geçici olarak yazmak. Anadolu'da geline, askere gidene ve kurbanlık koça; Kuzey Afrika ve Güney Asya'da mehndi adıyla düğünlerde.

Kaynaklarıyla: bitkitabani.com/kina""",
 threads="""Kına gecesinde ellere yakılan şeyin Amazon'da bir karşılığı var.

Kına rengini lavsondan alır, keratine bağlanır, birkaç hafta kalır. Kalıcı değil ama bir gecede de çıkmıyor — bir geçişi işaretlemeye tam yetecek kadar.

Amazon'da aynı işi huito görüyor: genipin deride proteinlerle tepkimeye girer, lacivert-siyah, iki hafta.

İki kıta birbirinden habersiz aynı fikre varmış.

bitkitabani.com/kina"""),

dict(yayin='2026-12-15', yuva='ogle', bitki='sedef',
 metin="""Nazara karşı Anadolu'da yetiştirilen bitki, Peru pazarlarında aynı iş için satılıyor.

Sedef otu. Anadolu'da kötü göze karşı evde yetiştirilir ya da dalı taşınır. İspanyollar onu ruda adıyla Amerika'ya götürdü; yerli şifacılar kendi arınma törenlerine kattı. Bugün Peru ve Bolivya pazarlarında limpia törenlerinin temel bitkisi.

Aynı bitki, iki kıta, aynı iş: kötü gözden korumak.

Bir uyarı gerekiyor: sedef otu furanokumarin içeriyor ve bu maddeler deriyi güneşe karşı aşırı duyarlı hâle getiriyor. Bitkiye dokunup güneşe çıkmak ciddi yanık yapabilir. Yüksek riskli sayılıyor, içilecek bir şey değil.

Kaynaklarıyla: bitkitabani.com/sedef""",
 threads="""Nazara karşı Anadolu'da yetiştirilen bitki, Peru pazarlarında aynı iş için satılıyor.

Sedef otu. İspanyollar onu ruda adıyla Amerika'ya götürdü; yerli şifacılar arınma törenlerine kattı. Bugün limpia'nın temel bitkisi.

Uyarı: furanokumarin içeriyor, deriyi güneşe aşırı duyarlı hâle getiriyor. Dokunup güneşe çıkmak ciddi yanık yapabilir. Yüksek riskli, içilecek bir şey değil.

bitkitabani.com/sedef"""),

dict(yayin='2026-12-16', yuva='ogle', bitki='isirgan',
 metin="""Ağrıyan dizine ısırganla vurmak Antik Roma'dan beri biliniyor.

Yöntemin adı ürtikasyon. Anadolu'da halk hekimliğinde eklem ağrısına karşı kullanılıyor; And dağlarında ortiga adıyla, limpia sırasında bedene hafifçe vuruluyor. İki gelenek birbirinden habersiz aynı şeyi yapıyor.

Isırgan ayrıca yenen bir bitki: baharda körpe yaprakları çorba, börek ve kavurma oluyor.

Kanıta gelince, ısırgan bu listede sağlam durandan biri: EMA yaprağını eklem ağrısı ve idrar söktürücü olarak, kökünü iyi huylu prostat büyümesine bağlı idrar şikâyetleri için geleneksel kullanımda tanıyor. Kök için yapılan klinik çalışmaların sonuçları orta düzeyde.

Kaynaklarıyla: bitkitabani.com/isirgan""",
 threads="""Ağrıyan dizine ısırganla vurmak Antik Roma'dan beri biliniyor.

Yöntemin adı ürtikasyon. Anadolu'da eklem ağrısına karşı kullanılıyor; And dağlarında ortiga adıyla limpia sırasında bedene vuruluyor. İki gelenek birbirinden habersiz.

Kanıt tarafı da fena değil: EMA yaprağını eklem ağrısı ve idrar söktürücü, kökünü prostat büyümesine bağlı şikâyetler için geleneksel kullanımda tanıyor.

bitkitabani.com/isirgan"""),

# --- Aralık ikinci seti: 19–30 Aralık. Kuyruk 16 Aralık'ta bitiyordu; 17 Aralık
# ölçümünden önce tükenmesin diye önden yazıldı. Kasım setinin 2 Aralık'ta
# bitmesi akışı öldürmüştü, aynı hata tekrarlanmasın.

dict(yayin='2026-12-19', yuva='ogle', bitki='tarcin',
 metin="""Herodot, tarçının dev kuşların yuvalarından toplandığını yazmış.

Kuşlar tarçın çubuklarını yüksek kayalıklara yuva yapmak için taşıyormuş; insanlar da ağır et parçaları bırakıp yuvaların ağırlıktan düşmesini bekliyormuş.

Masal tüccarların işine geliyordu. Tarçının gerçek kaynağını gizlemek, fiyatı yüksek tutmanın yoluydu — ve bu tür hikâyeleri bizzat onlar yaydı.

Bugünün iddiası daha sıkıcı ama aynı derde deva: tarçının kan şekerini düşürdüğü söyleniyor. Çok sayıda küçük çalışma var, sonuçlar tutarsız. NCCIH tarçının herhangi bir hastalıkta işe yaradığına dair kanıtın yetersiz olduğunu belirtiyor.

Kaynaklarıyla: bitkitabani.com/tarcin""",
 threads="""Herodot, tarçının dev kuşların yuvalarından toplandığını yazmış.

Masal tüccarların işine geliyordu: gerçek kaynağı gizlemek fiyatı yüksek tutmanın yoluydu, bu hikâyeleri bizzat onlar yaydı.

Bugünün iddiası daha sıkıcı: tarçının kan şekerini düşürdüğü söyleniyor. Çok sayıda küçük çalışma var, sonuçlar tutarsız. NCCIH kanıtı yetersiz buluyor.

bitkitabani.com/tarcin"""),

dict(yayin='2026-12-20', yuva='ogle', bitki='sigla',
 metin="""Dünyada yalnızca iki yerde doğal yetişen bir ağacımız var.

Sığla ağacı. Türkiye'nin güneybatısı ve Rodos — başka hiçbir yerde doğal olarak bulunmuyor. Muğla Köyceğiz çevresinde kabuğu kazınarak reçinesi toplanıyor.

O reçine antik dünyada storaks adıyla biliniyordu. Mısır'da mumyalama malzemeleri arasında anılıyor.

Reçine sinamik asit ve türevlerini içeriyor; laboratuvarda antimikrobiyal ve yara iyileştirici etkiler görülmüş, insan çalışması az.

Kaynaklarıyla: bitkitabani.com/sigla""",
 threads="""Dünyada yalnızca iki yerde doğal yetişen bir ağacımız var.

Sığla ağacı: Türkiye'nin güneybatısı ve Rodos. Başka hiçbir yerde doğal olarak bulunmuyor. Köyceğiz çevresinde kabuğu kazınarak reçinesi toplanıyor.

O reçine antik dünyada storaks adıyla biliniyordu; Mısır'da mumyalama malzemeleri arasında anılıyor.

Laboratuvarda antimikrobiyal etki görülmüş, insan çalışması az.

bitkitabani.com/sigla"""),

dict(yayin='2026-12-21', yuva='ogle', bitki='kinin',
 metin="""Bir ülkenin armasında ağaç varsa, o ağacın hikâyesi büyüktür.

Peru'nun armasında kınakına ağacı duruyor. Kabuğundaki kinin yüzyıllarca sıtmanın temel ilacıydı — tropik kuşakta yaşamayı mümkün kılan madde buydu.

Bugün yerini artemisinine ve sentetik ilaçlara bıraktı, ama bazı durumlarda hâlâ kullanılıyor.

İki hafta önce buradan tatlı pelini yazmıştım: sıtma ilacının öteki yarısı o. And dağları bir yanıyla, Asya öbür yanıyla aynı hastalığı çözmüş.

Kinin kendi başına kullanılacak bir madde değil: kulak çınlaması, işitme kaybı ve kalp ritmi bozukluğu yapabilir. Tonik suyundaki miktar çok düşüktür.

Kaynaklarıyla: bitkitabani.com/kinin""",
 threads="""Bir ülkenin armasında ağaç varsa, o ağacın hikâyesi büyüktür.

Peru'nun armasında kınakına ağacı duruyor. Kabuğundaki kinin yüzyıllarca sıtmanın temel ilacıydı; tropik kuşakta yaşamayı mümkün kılan madde oydu.

Bugün yerini artemisinine bıraktı ama bazı durumlarda hâlâ kullanılıyor. And dağları bir yanıyla, Asya öbür yanıyla aynı hastalığı çözmüş.

Kinin kendi başına kullanılacak bir madde değil: kulak çınlaması, işitme kaybı ve kalp ritmi bozukluğu yapabilir.

bitkitabani.com/kinin"""),

dict(yayin='2026-12-23', yuva='ogle', bitki='karanfil',
 metin="""17. yüzyılda Hollandalılar, karanfil fiyatını yüksek tutmak için ağaçları kestirdi.

Maluku Adaları'nda kendi denetimleri dışında kalan bütün karanfil ağaçlarının kesilmesini emrettiler. Az olsun, pahalı olsun.

Bugün aynı baharat mutfak rafında, kilosu birkaç yüz lira.

Karanfilin dişçilikle ilişkisi tesadüf değil: yağındaki öjenol lokal ağrı kesici ve antiseptik olarak uzun süredir kullanılıyor. EMA karanfil yağını ağız ve boğaz iltihabı ile diş ağrısında geleneksel kullanımda tanıyor.

Diş ağrısı geçmiyorsa bu bir çözüm değil, erteleme olur — hekime gitmek gerekiyor.

Kaynaklarıyla: bitkitabani.com/karanfil""",
 threads="""17. yüzyılda Hollandalılar, karanfil fiyatını yüksek tutmak için ağaçları kestirdi.

Maluku'da kendi denetimleri dışındaki bütün karanfil ağaçlarının kesilmesini emrettiler. Az olsun, pahalı olsun. Bugün aynı baharat mutfak rafında.

Dişçilikle ilişkisi tesadüf değil: yağındaki öjenol lokal ağrı kesici. EMA diş ağrısında geleneksel kullanımda tanıyor.

Ağrı geçmiyorsa erteleme olur, hekime gitmek gerekir.

bitkitabani.com/karanfil"""),

dict(yayin='2026-12-26', yuva='ogle', bitki='kusburnu',
 metin="""Kış için kuşburnu kaynatıyorsanız, kötü bir haberim var.

Taze kuşburnu C vitamini bakımından gerçekten çok zengin. Ama kurutma ve kaynatma bu vitamini büyük ölçüde azaltıyor. Yani demlediğiniz çayda beklediğiniz şeyin çoğu kalmıyor.

İkinci Dünya Savaşı'nda İngiltere'ye narenciye girmiyordu. Çocuklar C vitamini için kuşburnu toplamaya seferber edildi — ve o zaman da şurup yapılıyordu, çay değil.

Kuşburnunun ölçülmüş bir başka tarafı var: tozuyla yapılan birkaç klinik çalışmada diz kireçlenmesinde ağrının hafiflediği bildirildi.

Yani çayı için için değil, keyfi için için.

Kaynaklarıyla: bitkitabani.com/kusburnu""",
 threads="""Kış için kuşburnu kaynatıyorsanız, kötü bir haberim var.

Taze kuşburnu C vitamini bakımından çok zengin. Ama kurutma ve kaynatma bu vitamini büyük ölçüde azaltıyor; demlediğiniz çayda beklediğinizin çoğu kalmıyor.

İkinci Dünya Savaşı'nda İngiliz çocukları kuşburnu toplamaya seferber edildi — ama şurup yapılıyordu, çay değil.

bitkitabani.com/kusburnu"""),

dict(yayin='2026-12-27', yuva='ogle', bitki='kudretnari',
 metin="""Aynı bitki Anadolu'da ülser ilacı, Amazon'da sıtma çayı.

Kudret narı. Anadolu'da olgun meyvesi zeytinyağında bekletiliyor; o yağ mide ülseri ve yaralar için sürülüyor. Peru Amazonu'nda sorosi adıyla yaprakları ateş ve sıtma için demleniyor.

İki gelenek aynı bitkiden bambaşka iki iş çıkarmış.

Kanıta gelince: bazı küçük çalışmalarda kan şekerini düşürdüğü görülmüş, ama sistematik derlemeler kanıtın yetersiz ve tutarsız olduğunu söylüyor. Şeker ilacı kullanıyorsanız hekiminize ya da eczacınıza danışın.

Kaynaklarıyla: bitkitabani.com/kudretnari""",
 threads="""Aynı bitki Anadolu'da ülser ilacı, Amazon'da sıtma çayı.

Kudret narı. Anadolu'da olgun meyvesi zeytinyağında bekletilir, o yağ ülser ve yaralar için sürülür. Peru Amazonu'nda sorosi adıyla yaprakları ateş ve sıtma için demlenir.

Kan şekerini düşürdüğüne dair küçük çalışmalar var ama derlemeler kanıtı yetersiz buluyor. Şeker ilacı kullanıyorsanız hekiminize danışın.

bitkitabani.com/kudretnari"""),

dict(yayin='2026-12-28', yuva='ogle', bitki='efedra',
 metin="""Soğuk algınlığı ilacınızın içindeki madde 2.000 yıllık bir Çin bitkisinden geliyor.

Efedra. Çin tıbbında ma huang adıyla en az iki bin yıldır astım, öksürük ve soğuk algınlığında kullanılıyor. 1885'te Japon kimyager Nagai Nagayoshi efedrini bu bitkiden saflaştırdı; bugün hâlâ soğuk algınlığı ilaçlarında bulunuyor.

Ama bitkinin kendisi ilaç değil. Efedrin ve psödoefedrin bronşları açarken kalbi de uyarıyor. ABD'de efedralı zayıflama ürünleri ciddi kalp sorunları nedeniyle 2004'te yasaklandı.

Yüksek riskli bir bitki. Kendi başına kullanılacak bir şey değil.

Kaynaklarıyla: bitkitabani.com/efedra""",
 threads="""Soğuk algınlığı ilacınızın içindeki madde 2.000 yıllık bir Çin bitkisinden geliyor.

Efedra, Çin tıbbında ma huang. 1885'te Nagai Nagayoshi efedrini bu bitkiden saflaştırdı; bugün hâlâ soğuk algınlığı ilaçlarında.

Ama bitkinin kendisi ilaç değil: kalbi de uyarıyor. ABD'de efedralı zayıflama ürünleri 2004'te yasaklandı. Yüksek riskli, kendi başına kullanılacak bir şey değil.

bitkitabani.com/efedra"""),

dict(yayin='2026-12-30', yuva='ogle', bitki='nar',
 metin="""Yılbaşında nar kırma geleneği nereden geliyor?

Bir narda ortalama 600 civarında tane var. Anadolu'da bereket ve bolluğun simgesi; yeni eve taşınınca ya da yılbaşında eşikte kırılıyor. Tanelerin saçılması bolluğun saçılması sayılıyor.

"Her narda bir cennet tanesi vardır" denir.

Antik Akdeniz'de aynı meyve başka bir işi görüyordu: Persephone'nin yediği nar taneleri onu yer altına bağlar, mevsimlerin döngüsü böyle açıklanır. Bereket ile bağlanma, aynı meyvede.

Sağlık tarafı daha ölçülü: nar polifenol bakımından zengin, küçük çalışmalarda suyunun tansiyonu hafifçe düşürdüğü bildirilmiş. Prostat kanseri gibi iddialar için kanıt yetersiz.

Kaynaklarıyla: bitkitabani.com/nar""",
 threads="""Yılbaşında nar kırma geleneği nereden geliyor?

Bir narda ortalama 600 tane var. Anadolu'da bereket simgesi; eşikte kırılır, tanelerin saçılması bolluğun saçılması sayılır.

Antik Akdeniz'de aynı meyve başka iş görüyordu: Persephone'nin yediği nar taneleri onu yer altına bağlar.

Sağlık tarafı ölçülü: küçük çalışmalarda nar suyunun tansiyonu hafifçe düşürdüğü bildirilmiş.

bitkitabani.com/nar"""),


# --- Kısıtlama ekseni denemesi (15 Aralık 2026, Sosyal hattı) ---
# Mevcut editoryal gönderiler kültür/hikâye ekseninde açıyor (16, 19, 20, 21, 23 Aralık).
# Aşağıdaki dört gönderi aynı kanalda, aynı yuva tiplerinde, yalnızca ekseni değiştirerek
# açıyor: "kimler kullanmamalı · hangi ilaçla çakışır". Amaç iki hafta sonra ikisini
# karşılaştırmak. Bütün iddialar katalog kaydından; uydurma yok, kaynak kişi/köy adı yok.

dict(yayin='2026-12-17', yuva='ogle', bitki='sarimsak',
 metin="""Ameliyat olacaksanız sarımsağı önceden bırakmanız isteniyor.

Sebebi şu: yüksek dozda sarımsak kan sulandırıcı ilaçların etkisini artırabiliyor. Yemekte kullandığınız miktar güvenli — mesele takviye ve yüksek doz.

Sarımsak, etkileşim listesi en uzun bitkilerden biri. TİTCK monografı şunları sayıyor: kan sulandırıcılar, şeker ve tansiyon ilaçları, statinler, proteaz inhibitörleri, siklosporin, izoniyazit, indometazin. Aynı monograf, yeterli veri olmadığı için hamilelikte ve emzirirken kullanılmamasını yazıyor.

Bunların hiçbiri sarımsağın işe yaramadığı anlamına gelmiyor: meta-analizler sarımsak preparatlarının tansiyonu ve kolesterolü hafifçe düşürdüğünü gösteriyor. NCCIH etkinin küçük olduğunu belirtiyor.

Düzenli ilaç kullanıyorsanız ve sarımsak takviyesi düşünüyorsanız eczacınıza danışın.

Kaynaklarıyla: bitkitabani.com/sarimsak""",
 threads="""Ameliyat olacaksanız sarımsağı önceden bırakmanız isteniyor.

Yüksek doz sarımsak kan sulandırıcıların etkisini artırabiliyor. Yemekteki miktar güvenli; mesele takviye.

TİTCK monografında etkileşim listesi uzun: kan sulandırıcı, şeker ve tansiyon ilaçları, statinler, siklosporin. Hamilelikte ve emzirirken önerilmiyor.

İşe yaramadığı anlamına gelmiyor — tansiyonu ve kolesterolü hafifçe düşürüyor.

Takviye düşünüyorsanız eczacınıza danışın.

bitkitabani.com/sarimsak"""),

dict(yayin='2026-12-18', yuva='ogle', bitki='melisa',
 metin="""Melisa çayı masum görünür. Tiroit ilacı kullanıyorsanız o kadar değil.

Adı Yunanca bal arısı demek: arıcılar kovanları bu otla ovarak arı oğulunu çekiyordu, adı oradan geliyor. Çayı Anadolu'da uyku ve sinir için içilir. EMA da hafif stres, uyku sorunları ve hafif sindirim şikâyetleri için geleneksel kullanımda tanıyor; küçük klinik çalışmalarda kaygı ve uykuda iyileşme bildirilmiş.

Sınır şurada: TİTCK monografı melisanın alkol, yatıştırıcı ilaçlar, şeker ilaçları ve tiroit ilaçlarıyla etkileştiğini yazıyor. Hamilelikte ve emzirirken kullanılmamasını öneriyor.

Akşam çayı olarak içilen bir bitkinin ilaç etkileşimi olması tuhaf gelebilir. Oluyor — çay kelimesi dozu küçültmüyor, sadece öyle hissettiriyor.

Tiroit ya da uyku ilacı kullanıyorsanız eczacınıza danışın.

Kaynaklarıyla: bitkitabani.com/melisa""",
 threads="""Melisa çayı masum görünür. Tiroit ilacı kullanıyorsanız o kadar değil.

Adı Yunanca bal arısı demek: arıcılar kovanları bu otla ovup oğul çekerdi.

EMA hafif stres ve uyku için geleneksel kullanımda tanıyor. Ama TİTCK monografı melisanın alkol, yatıştırıcılar, şeker ve tiroit ilaçlarıyla etkileştiğini yazıyor.

Çay kelimesi dozu küçültmüyor, sadece öyle hissettiriyor.

Tiroit ya da uyku ilacı kullanıyorsanız eczacınıza danışın.

bitkitabani.com/melisa"""),

dict(yayin='2026-12-22', yuva='ogle', bitki='rezene',
 metin="""Bebeklerde gaz sancısı için verilen rezene çayının bir sınırı var.

Anadolu'da bebek gazına ve emziren annede süte iyi geldiği için içilir. EMA rezene tohumunu hafif sindirim şikâyetleri, gaz ve adet sancısı için tanıyor; bebek koliğiyle ilgili küçük çalışmalar da var.

Sınır şurada: rezene estragol içeriyor. Bu yüzden EMA küçük çocuklarda ve gebelikte uzun süreli kullanımı önermiyor. TİTCK monografı da yeterli veri olmadığı için emzirirken kullanılmasını önermiyor. Kereviz ya da havuç alerjiniz varsa çapraz alerji görülebilir.

Yani soru rezene zararlı mı değil; ne kadar süre ve kime.

Bebeğinize düzenli vermeyi düşünüyorsanız hekiminize ya da eczacınıza danışın.

Kaynaklarıyla: bitkitabani.com/rezene""",
 threads="""Bebeklerde gaz sancısı için verilen rezene çayının bir sınırı var.

EMA rezene tohumunu gaz ve hafif sindirim şikâyetleri için tanıyor; bebek koliğiyle ilgili küçük çalışmalar da var.

Sınır şu: rezene estragol içeriyor. EMA küçük çocuklarda ve gebelikte uzun süreli kullanımı önermiyor. TİTCK emzirirken önermiyor. Kereviz ve havuç alerjisinde çapraz alerji olabilir.

Soru zararlı mı değil; ne kadar süre ve kime.

bitkitabani.com/rezene"""),

dict(yayin='2026-12-24', yuva='ogle', bitki='cemen',
 metin="""Çemen yiyenlerin terine ve idrarına akçaağaç şurubu gibi tatlı bir koku geçer.

Pastırmayı saran çemenin temeli, çemen otunun öğütülmüş tohumu. Anadolu'da emziren annelerde süt ve şeker için kullanılır; Ayurveda'da sindirim ve şeker için.

Kanıt tarafı ölçülü: bazı çalışmalarda kan şekerinde düşüş görülmüş, NCCIH kanıtın kesin olmadığını belirtiyor. EMA tohumu iştahsızlık ve hafif cilt iltihabı için geleneksel kullanımda tanıyor.

Dikkat edilecek yer tam da o şekere iyi geliyor kısmı: çemen, şeker ve kan sulandırıcı ilaçların etkisini artırabiliyor. Gebelikte yüksek dozda kullanılmamalı. Fıstık ve nohut alerjisi olanlarda alerji yapabilir.

Şeker ilacı kullanıyorsanız ve çemen takviyesi düşünüyorsanız eczacınıza danışın.

Kaynaklarıyla: bitkitabani.com/cemen""",
 threads="""Çemen yiyenlerin terine akçaağaç şurubu gibi tatlı bir koku geçer.

Pastırmayı saran çemenin temeli çemen otunun tohumu. Halk arasında süt ve şeker için kullanılır.

Bazı çalışmalarda kan şekerinde düşüş görülmüş; NCCIH kanıtın kesin olmadığını söylüyor.

Dikkat tam da orada: çemen şeker ve kan sulandırıcı ilaçların etkisini artırabiliyor. Gebelikte yüksek doz kullanılmamalı.

Şeker ilacı kullanıyorsanız eczacınıza danışın.

bitkitabani.com/cemen"""),

]
