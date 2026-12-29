# Parti 010 — Asya (veri/parti/p010.txt), 29 Aralık 2026.
# kuyruk/a010.py 4 Aralık'ta tek kayıtlık 4004 istisnası (peygamber çiçeği)
# için kullanıldığından partinin kayıtları bu dosyada. Sekiz adaydan YEDİSİ
# yazıldı; salkım söğüt (Salix babylonica) kardeş tür ölçütünde düştü ve
# Eda'nın 29 Aralık kararıyla `sogut` kaydında (kuyruk/k2.py) paragraf oldu.
#
# Yordam: bitki-kaydi-partisi becerisi + claude/kayit-yazma-global-bitkiler.md.
# Sekiz adayın sekizi için de:
#   · Ad Kew WCVP'nin yerel kopyasından çözüldü (tools/ad_bul.py); POWO
#     adresleri WCVP kaydındaki IPNI kimliğinden kuruldu.
#   · EMA'nın bitkisel ilaç tablosunda (ema-herbal.xlsx, 29 Aralık 2026) ve
#     TİTCK monograf önbelleğinde (170 metin) tür adıyla arandı. Sekiz türün
#     hiçbirinin kendi monografı yok. Tek cins düzeyi eşleşme Salix:
#     "Salicis cortex" monografı S. purpurea, S. daphnoides ve S. fragilis'i
#     adıyla sayıyor, S. babylonica'yı saymıyor — o monografın dozu ve
#     kısıtlamaları salkım söğüt kaydına ALINMADI.
#   · Yasal kısıt sorusu soruldu. Yalnız Datura metel'de karşılığı var
#     (kayıtta yazılı: Çin'de 1988 sınırlaması); öteki türler için kontrollü
#     madde listesiyle ilişkilendirilecek bir bileşik ya da kayıt bulunmadı.
#   · Monografsız kayıtta doz yazılmadı; klinik çalışmalar anlatılırken
#     çalışmanın kullandığı miktar bilerek verilmedi.
#   · İkinci göz (ayrı ajan, kaynaklara bakarak) 29 Aralık'ta koştu; dokuz
#     hata bulgusunun hepsi ve şüpheli bulgular bu dosyada işlendi.
#     İşlenemeyen iki nokta PR gövdesinde: yaseminde adı konmuş kültür var,
#     adı konmuş kullanım yok; Langgut'un AGRUMED bölümünün künyesinde yıl yok.
#   · Ad notu: Kew, sofralık mandalinaları (satsuma, klementin, tangerin)
#     Citrus reticulata'ya değil Citrus × aurantium f. deliciosa'ya bağlıyor;
#     mandalina kaydının "karıştırma" alanında yazılı.
Q = [

    dict(
        yayin='2026-12-29',
        arsiv=True,
        id='agackavunu',
        foto='',
        tr='Ağaç kavunu',
        la='Citrus medica L.',
        taxon='Citrus medica',
        fam='Rutaceae (sedefotugiller)',
        diger='Etrog (İbranice), balang (Farsça), citron (İngilizce), Med '
              'elması ya da Pers elması (Theophrastos’un verdiği ad)',
        bolge=['asya'],
        kat=['besin', 'ritual', 'sifa'],
        kisim='Meyvesi: kalın kabuğu ve suyu',
        kul=[
            ['Yahudilik — Sukot’un etrogu',
             'Ağaç kavunu, Yahudi geleneğinde etrog adıyla Sukot '
             'bayramında kullanılan dört bitkiden biridir. Langgut’un '
             '2017’de HortScience’ta yayımlanan çalışmasına göre Levililer '
             '23:40’taki ifade belirli bir ağacı açıkça adlandırmaz; '
             'meyvenin bu törene yerleşmesi MS 1. yüzyılda, Josephus’un ve '
             'dönemin haham kaynaklarının tanıklığıyla netleşir. Büyük '
             'İsyan’ın dördüncü yılına (MS 69–70) ait sikkelerde hurma '
             'dalının yanında iki ağaç kavunu, Bar Kohba sikkelerinde (MS '
             '132–136) dört bitkinin tamamı görülür.'],
            ['Yunanistan — güve kovucu ve panzehir',
             'Theophrastos MÖ 310 dolaylarında meyveyi “Med elması” ya da '
             '“Pers elması” adıyla anar: giysilerin arasına konunca güveyi '
             'uzak tuttuğunu, şarapla verildiğinde mideyi bulandırıp zehri '
             'çıkarttığını, meyvesinin ve yaprağının güzel koktuğunu '
             'yazar. Langgut’un çalışmasına göre ağaç kavunu Akdeniz’e '
             'ulaşan ilk narenciyedir ve yolu büyük olasılıkla İran '
             'üzerinden geçmiştir. Akdeniz havzasındaki en eski güvenilir '
             'bitki kalıntısı, Kudüs yakınındaki Ramat Rahel’de bir Pers '
             'kraliyet bahçesinin havuz sıvasında bulunan polenlerdir; '
             'sıva MÖ 5.–4. yüzyıla tarihlenir.'],
            ['İran — balang şerbeti',
             'İran geleneksel tıbbında migren için kullanılan ilaçlar '
             'arasında, meyve suyu ve şekerle hazırlanan ağaç kavunu '
             'şerbeti (şerbet-i balang) vardır; tarif 1773 tarihli '
             'Karâbâdîn-i Kebîr’de yer alır. Bu şerbet 2016’da randomize '
             'bir klinik çalışmada sınanmıştır; sonucu “Bilim ne diyor” '
             'bölümünde.'],
            ['Hindistan — Ayurveda',
             'Benedetto ve arkadaşlarının 2023 tarihli sistematik '
             'derlemesi türün Ayurveda’da yaygın kullanıldığını, kullanım '
             'amaçları arasında gaz gidermenin ve mikrop kırmanın '
             'sayıldığını aktarır. Aynı derleme, klinik ve klinik öncesi '
             'çalışmaların azlığını türün tıbbi uygulamaya girmesinin '
             'önündeki engel olarak yazar.'],
        ],
        haz='Ağaç kavununu öteki narenciyelerden ayıran şey kabuğudur: '
            'Langgut’un AGRUMED kitabındaki bölümü, meyvenin beyaz iç '
            'kabuğunun (albedo) çok kalın olduğunu yazar. İran '
            'geleneğindeki şerbet meyve suyu ve şekerden yapılır. Tıbbi '
            'kullanım için kabul edilmiş bir doz yoktur: EMA’nın bitkisel '
            'ilaç tablosunda ve TİTCK’in monograf listesinde Citrus medica '
            'adıyla bir monograf geçmiyor. Klinik çalışmada kullanılan '
            'şerbetin miktarı bu yüzden buraya alınmadı; tek bir küçük '
            'çalışmanın protokolü bir doz önerisi değildir.',
        bilim='Ağaç kavunu üzerine insan çalışması çok azdır. PubMed’de '
              'tür adı ve klinik çalışma süzgeciyle yapılan taramada tek '
              'bir çalışma çıkıyor: Jafarpour ve arkadaşlarının 2016’da '
              'Journal of Ethnopharmacology’de yayımladığı randomize, çift '
              'kör çalışmada 90 migren hastası üç kola ayrılmış (ağaç '
              'kavunu şerbeti, propranolol ya da plasebo) ve dört hafta '
              'izlenmiştir. Çalışmanın özetine göre şerbet atakların '
              'şiddetini ve süresini plaseboya göre azaltmış, bu iki '
              'ölçüde propranololden farklı bulunmamış, **atak sıklığını '
              'ise plaseboya göre anlamlı biçimde azaltmamıştır**; ciddi '
              'bir yan etki gözlenmemiştir. Bu tek ve küçük bir '
              'çalışmadır, başka bir ekipçe yinelenmemiştir ve bu kayıt '
              'için yalnız özeti okunabilmiştir. Benedetto ve '
              'arkadaşlarının 2023 tarihli sistematik derlemesi kabuk, '
              'meyve ve yaprak özütleri için antioksidan, mikrop kırıcı ve '
              'hücre kültüründe kanser hücrelerine karşı etkinlik bildiren '
              'çalışmaları toplar; derlemenin kendi sonucu, klinik ve '
              'klinik öncesi çalışmaların azlığı nedeniyle bu etkilerin '
              'tıbbi uygulamaya taşınamadığıdır. Dugrand-Judek ve '
              'arkadaşlarının 2015’te PLoS One’da yayımladığı ölçüm ağaç '
              'kavununu narenciyenin dört ata taksonundan biri olarak ele '
              'alır ve kabuğunun kumarin ve furanokumarin bakımından '
              'zengin olduğunu gösterir.',
        kanit='sinirli',
        guv='dusuk',
        guvNot='Meyvesi ve kabuğu gıda olarak yenir. Tıbbi amaçlı '
               'kullanımı için resmî bir güvenlik değerlendirmesi yoktur: '
               'EMA’nın bitkisel ilaç tablosunda ve TİTCK’in monograf '
               'listesinde bu türün monografı geçmediğinden '
               'kontrendikasyon ve etkileşim bilgisi bir monograftan '
               'okunamıyor. Dugrand-Judek ve arkadaşlarının ölçümüne göre '
               'ağaç kavunu, pomelo ve papedalarla birlikte kabuğunda en '
               'çok kumarin ve furanokumarin taşıyan narenciyeler '
               'arasındadır; çalışma, ağaç kavununun kendi soyundan gelen '
               'türlere heraklenin gibi **ışığa duyarlılık yapan '
               '(fototoksik)** bileşikler aktardığını yazar. Kabuk yağı ya '
               'da kabuk özütü cilde sürüldüyse bu göz önünde '
               'tutulmalıdır. Aynı çalışma, greyfurtun ilaç '
               'etkileşimleriyle bilinen bergamottin grubunu pomelo soyuna '
               'bağlar; ağaç kavununda baskın olan furanokumarinler başka '
               'kümelerdendir ve PubMed’de tür adıyla yapılan taramada bu '
               'meyve için insanda yapılmış bir ilaç etkileşimi çalışması '
               'çıkmıyor — yani etkileşim için “yok” denemez, “ölçülmemiş” '
               'denebilir. Gebelik, emzirme ve çocuklarda tıbbi amaçlı '
               'kullanımına ilişkin veri yoktur; bu dönemlerde yemeklik '
               'miktarın ötesine geçilmemelidir. Düzenli ilaç kullananlar '
               'özüt ya da yoğun şerbet kullanmadan önce hekimine ya da '
               'eczacısına danışmalıdır.',
        ilginc='Langgut’a göre ağaç kavunu ve limon, bin yılı aşkın bir '
               'süre Akdeniz havzasında bilinen tek narenciyelerdi: '
               'limonun Roma’daki en erken güvenilir kalıntıları MÖ 1. '
               'yüzyılın sonu ile MS 1. yüzyılın başına tarihlenir, turunç '
               'ise ancak MS 10. yüzyılda gelir. Ramat Rahel’deki havuz '
               'sıvasında narenciye poleni, polen topluluğunun %32’sine '
               'kadar çıkıyordu.',
        ek=dict(
            mevsim='Dayanak alınan kaynaklarda Türkiye için bir hasat '
                   'takvimi yoktur; bitki Türkiye’de doğal olarak yetişmez.',
            yetisme='Langgut’a göre türün kökeni büyük olasılıkla '
                    'kuzeydoğu Hindistan ile Güneydoğu Asya’nın kuzeyidir: '
                    'Assam, Myanmar ve Yunnan’dan Doğu Himalaya eteklerine '
                    'uzanan bölge. Kew’in dünya damarlı bitkiler listesi '
                    '(WCVP) doğal yayılışını Assam, Bangladeş, Doğu ve '
                    'Batı Himalaya, Myanmar ve Nepal olarak verir; Türkiye '
                    'doğal yayılış alanında değildir. Bu, tarımının '
                    'olmadığı anlamına gelmez.',
            yoresel='Dayanak alınan kaynaklarda Türkçe bir yöresel ad '
                    'geçmiyor.',
            karisma='Limon (Citrus × limon) aynı cinstendir ama ayrı bir '
                    'türdür; ağaç kavununu ayıran, çok kalın beyaz iç '
                    'kabuğudur. Bir türün monografı ve kısıtlamaları '
                    'akrabasına ait değildir.',
        ),
        kaynak=[
            ['Citrus medica L., Plants of the World Online / World '
             'Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/'
             'urn:lsid:ipni.org:names:59603-2'],
            ['D. Langgut, “The Citrus Route Revealed: From Southeast Asia '
             'into the Mediterranean”, HortScience 52(6), 2017, s. 814–822',
             'https://doi.org/10.21273/HORTSCI11023-16'],
            ['D. Langgut, “The history of Citrus medica (citron) in the '
             'Near East: Botanical remains and ancient art and texts”, '
             'AGRUMED: Archaeology and history of citrus fruit in the '
             'Mediterranean, Publications du Centre Jean Bérard',
             'https://books.openedition.org/pcjb/2184'],
            ['M. Jafarpour, G. Yousefi, A. Hamedi ve ark., “Effect of a '
             'traditional syrup from Citrus medica L. fruit juice on '
             'migraine headache: A randomized double blind placebo '
             'controlled clinical trial”, Journal of Ethnopharmacology '
             '179, 2016, s. 170–176',
             'https://pubmed.ncbi.nlm.nih.gov/26721220/'],
            ['N. Benedetto, V. Carlucci, I. Faraone ve ark., “An Insight '
             'into Citrus medica Linn.: A Systematic Review on '
             'Phytochemical Profile and Biological Activities”, Plants '
             '(Basel) 12(12), 2023 (sistematik derleme)',
             'https://pubmed.ncbi.nlm.nih.gov/37375892/'],
            ['A. Dugrand-Judek, A. Olry, A. Hehn ve ark., “The '
             'Distribution of Coumarins and Furanocoumarins in Citrus '
             'Species Closely Matches Citrus Phylogeny and Reflects the '
             'Organization of Biosynthetic Pathways”, PLoS One 10(11), '
             '2015, e0142757',
             'https://pubmed.ncbi.nlm.nih.gov/26558757/'],
        ],
        rel=['limon', 'turunc', 'portakal', 'greyfurt'],
        en=dict(
            name='Citron',
            other='Etrog (Hebrew), balang (Persian), citron (English), '
                  'Median apple or Persian apple (the name Theophrastus '
                  'gave it)',
            part='Fruit: the thick peel and the juice',
            uses=[
                ['Judaism — the etrog of Sukkot',
                 'In Jewish tradition the citron, under the name etrog, is '
                 'one of the four plants used at the festival of Sukkot. '
                 'According to Langgut’s study published in HortScience in '
                 '2017, the wording of Leviticus 23:40 does not clearly '
                 'name a specific tree; the fruit’s place in this rite '
                 'becomes clear in the 1st century AD, on the testimony of '
                 'Josephus and the rabbinic sources of the period. Coins '
                 'of the fourth year of the Great Revolt (AD 69–70) show '
                 'two citrons beside a palm branch, and the Bar Kokhba '
                 'coins (AD 132–136) show all four plants.'],
                ['Greece — moth repellent and antidote',
                 'Around 310 BC Theophrastus mentions the fruit as the '
                 '“Median apple” or “Persian apple”: he writes that it '
                 'keeps moths away when placed among clothes, that given '
                 'in wine it upsets the stomach and brings up poison, and '
                 'that its fruit and leaf are fragrant. According to '
                 'Langgut’s study the citron was the first citrus to reach '
                 'the Mediterranean, and its route most probably ran '
                 'through Persia. The oldest secure plant remains in the '
                 'Mediterranean Basin are pollen grains found at Ramat '
                 'Rahel near Jerusalem, in the plaster of a pool in a '
                 'Persian royal garden; the plaster is dated to the '
                 '5th–4th centuries BC.'],
                ['Iran — balang syrup',
                 'Among the remedies used for migraine in Persian '
                 'traditional medicine is a citron syrup '
                 '(sharbat-e-balang) prepared from the fruit juice and '
                 'sugar; the recipe appears in the Qarabadin-e-kabir of '
                 '1773. This syrup was tested in a randomized clinical '
                 'trial in 2016; the result is in the “What the science '
                 'says” section.'],
                ['India — Ayurveda',
                 'The 2023 systematic review by Benedetto and colleagues '
                 'reports that the species is widely used in Ayurveda, and '
                 'that carminative and antimicrobial purposes are counted '
                 'among its uses. The same review writes that the scarcity '
                 'of clinical and preclinical studies is the obstacle to '
                 'the species entering medical practice.'],
            ],
            prep='What sets the citron apart from other citrus is its '
                 'peel: Langgut’s chapter in the AGRUMED volume writes '
                 'that the white inner peel (albedo) of the fruit is very '
                 'thick. The syrup of the Persian tradition is made from '
                 'the fruit juice and sugar. There is no accepted dose for '
                 'medicinal use: no monograph under the name Citrus medica '
                 'appears in the EMA table of herbal medicines or in the '
                 'TİTCK list of monographs. For that reason the amount of '
                 'syrup used in the clinical trial is not given here; the '
                 'protocol of a single small trial is not a dose '
                 'recommendation.',
            science='There are very few human studies of the citron. A '
                    'PubMed search under the species name with the '
                    'clinical trial filter returns a single study: in the '
                    'randomized, double-blind trial Jafarpour and '
                    'colleagues published in the Journal of '
                    'Ethnopharmacology in 2016, 90 migraine patients were '
                    'allocated to three arms (citron syrup, propranolol or '
                    'placebo) and followed for four weeks. According to '
                    'the abstract of the study the syrup reduced the '
                    'intensity and duration of attacks compared with '
                    'placebo, was not found different from propranolol on '
                    'these two measures, **but did not significantly '
                    'reduce the frequency of attacks compared with '
                    'placebo**; no serious side effect was observed. This '
                    'is a single, small trial, it has not been replicated '
                    'by another team, and only its abstract could be read '
                    'for this record. The 2023 systematic review by '
                    'Benedetto and colleagues gathers studies reporting '
                    'antioxidant and antimicrobial activity and activity '
                    'against cancer cells in cell culture for peel, fruit '
                    'and leaf extracts; the review’s own conclusion is '
                    'that, because of the scarcity of clinical and '
                    'preclinical studies, these effects have not been '
                    'carried into medical practice. The measurement '
                    'Dugrand-Judek and colleagues published in PLoS One in '
                    '2015 treats the citron as one of the four ancestral '
                    'taxa of citrus and shows that its peel is rich in '
                    'coumarins and furanocoumarins.',
            safety='The fruit and its peel are eaten as food. There is no '
                   'official safety assessment for medicinal use: since no '
                   'monograph for this species appears in the EMA table of '
                   'herbal medicines or in the TİTCK list of monographs, '
                   'contraindication and interaction information cannot be '
                   'read from a monograph. According to the measurement by '
                   'Dugrand-Judek and colleagues, the citron, together '
                   'with pummelos and papedas, is among the citrus '
                   'carrying the most coumarins and furanocoumarins in the '
                   'peel; the study writes that the citron passes '
                   '**photosensitizing (phototoxic)** compounds such as '
                   'heraclenin on to the species descended from it. This '
                   'should be kept in mind if peel oil or peel extract has '
                   'been applied to the skin. The same study ties the '
                   'bergamottin group, known from grapefruit’s drug '
                   'interactions, to the pummelo lineage; the '
                   'furanocoumarins dominant in the citron belong to other '
                   'clusters, and a PubMed search under the species name '
                   'returns no drug interaction study carried out in '
                   'humans for this fruit — so for interactions one cannot '
                   'say “none”, one can say “not measured”. There are no '
                   'data on medicinal use in pregnancy, while '
                   'breastfeeding or in children; in these periods '
                   'culinary amounts should not be exceeded. People on '
                   'regular medication should consult their doctor or '
                   'pharmacist before using an extract or a concentrated '
                   'syrup.',
            fact='According to Langgut, for more than a thousand years the '
                 'citron and the lemon were the only citrus known in the '
                 'Mediterranean Basin: the earliest reliable remains of '
                 'the lemon in Rome are dated to the late 1st century BC '
                 'and the early 1st century AD, while the sour orange '
                 'arrives only in the 10th century AD. In the pool plaster '
                 'at Ramat Rahel, citrus pollen reached up to 32% of the '
                 'pollen assemblage.',
            season='The sources relied on here give no harvest calendar '
                   'for Türkiye; the plant does not grow there naturally.',
            habitat='According to Langgut the species most probably '
                    'originated in north-eastern India and the north of '
                    'Southeast Asia: the area stretching from Assam, '
                    'Myanmar and Yunnan to the foothills of the eastern '
                    'Himalaya. Kew’s World Checklist of Vascular Plants '
                    '(WCVP) gives its native range as Assam, Bangladesh, '
                    'the East and West Himalaya, Myanmar and Nepal; '
                    'Türkiye is not in the native range. This does not '
                    'mean it is not cultivated there.',
            local='No Turkish local name appears in the sources relied on '
                  'here.',
            confusion='The lemon (Citrus × limon) is in the same genus but '
                      'is a separate species; what sets the citron apart '
                      'is its very thick white inner peel. One species’ '
                      'monograph and restrictions do not belong to its '
                      'relative.',
        ),
    ),

    dict(
        yayin='2026-12-29',
        arsiv=True,
        id='mandalina',
        foto='',
        tr='Mandalina',
        la='Citrus reticulata Blanco',
        taxon='Citrus reticulata',
        fam='Rutaceae (sedefotugiller)',
        diger='Chenpi (Çincede bekletilmiş kabuğun adı), Citri Reticulatae '
              'Pericarpium (farmakope adı), mandarin, tangerine (İngilizce)',
        bolge=['asya'],
        kat=['besin', 'sifa'],
        kisim='Meyvesi; olgun meyvenin kurutulup bekletilmiş kabuğu '
              '(chenpi)',
        kul=[
            ['Çin — chenpi, bekletilmiş kabuk',
             'Mandalinanın kurutulup bekletilmiş olgun kabuğu Çin tıbbında '
             'chenpi adıyla bilinir. Yu ve arkadaşlarının 2018’de Journal '
             'of Ethnopharmacology’de yayımladığı derlemeye göre chenpi, '
             'binlerce Çin tıbbı reçetesinde çoğunlukla “qi düzenleyici” '
             'bir drog olarak yer alır; bulantı, kusma, hazımsızlık, '
             'iştahsızlık, ishal, öksürük ve balgam için '
             'kullanılagelmiştir. Çin Halk Cumhuriyeti Farmakopesi’nde '
             'kayıtlıdır.'],
            ['Çin — Xinhui’nin Guangchenpi’si',
             'Shi ve arkadaşlarının 2024’te Foods’ta yayımladığı derlemeye '
             'göre farmakope birkaç mandalina çeşidinin kabuğunu tanır '
             '(“Chachi”, “Dahongpao”, “Unshiu” ve “Tangerina”); bunlardan '
             'Guangdong eyaletinin Xinhui bölgesinde yetişen “Chachi” '
             'çeşidinin kabuğu Guangchenpi adıyla çok itibar görür ve '
             'bölgenin saygın bir ilaç ürünü sayılır. Derleme kabuğun uzun '
             'bir doğal bekletme sürecinden geçtiğini, üç yıldan uzun '
             'bekletilmiş kabuğun ilgi gördüğünü yazar. Chenpi yalnız ilaç '
             'değildir; Çin’de yemeklere tat vermek için de kullanılır, '
             'çayla ve yiyecekle birlikte tüketilir.'],
        ],
        haz='Çin geleneğinde kullanılan kısım, olgun meyvenin kurutulup '
            'bekletilmiş kabuğudur; taze meyve yemeklik olarak tüketilir. '
            'Yu ve arkadaşlarının derlemesine göre farmakope, drogun '
            'niteliğini hesperidin miktarıyla ölçer ve **aflatoksin '
            'miktarının farmakopedeki sınırı aşmamasını** şart koşar. Evde '
            'kurutulup yıllarca saklanan kabuk böyle bir denetimden '
            'geçmez. Bu kayıtta doz verilmiyor: EMA’nın bitkisel ilaç '
            'tablosunda ve TİTCK’in monograf listesinde Citrus reticulata '
            'adıyla bir monograf geçmiyor; Çin Farmakopesi’nin kendi metni '
            'ise bu kayıt için okunamadı, yalnız derlemelerin aktardığı '
            'kadarıyla biliniyor.',
        bilim='Chenpi üzerine yayınların çoğu bileşik ölçümü, hücre ve '
              'hayvan çalışmasıdır. Yu ve arkadaşlarının derlemesi '
              'kabuktan yaklaşık 140 bileşiğin ayrıldığını, uçucu yağların '
              've flavonoitlerin başlıca etken sayıldığını yazar. Shi ve '
              'arkadaşlarının 2024 derlemesi, chenpi içeren **karışım** '
              'preparatlarıyla yapılan klinik çalışmalarda fonksiyonel '
              'hazımsızlık ve kronik atrofik gastritte iyileşme '
              'bildirildiğini aktarır; bunlar çok bileşenli reçetelerdir, '
              'kabuğun tek başına etkisini göstermez ve derlemenin kendi '
              'sonucu, insanda güvenlik ve etkinliği doğrulayacak ek '
              'klinik çalışmaların gerektiğidir. PubMed’de tür adı ve '
              'randomize kontrollü çalışma süzgeciyle yapılan taramada '
              'kabuğu tek başına sınayan bir çalışma çıkmıyor; “chenpi” '
              'adıyla arandığında tek bir pilot çalışma çıkıyor: Tan ve '
              'arkadaşları 2025’te Frontiers in Endocrinology’de, '
              'mandalina kabuğundan yapılan **fermente bir içeceği** kan '
              'yağları yüksek 72 kişide (55’i çalışmayı tamamlamıştır) '
              'sekiz hafta sınamış ve içecek grubunda vücut ağırlığında ve '
              'trigliserit düzeyinde anlamlı düşüş bildirmiştir; özet bu '
              'düşüşün kontrol grubuna göre mi başlangıca göre mi olduğunu '
              'açıkça söylemez. Bu küçük bir pilot çalışmadır ve sınanan '
              'şey kabuğun kendisi değil, fermente bir üründür. Meyve '
              'suyuyla yapılmış birkaç küçük insan çalışması vardır. '
              'Backman ve arkadaşları 2000’de Clinical Pharmacology & '
              'Therapeutics’te, sekiz sağlıklı gönüllüde mandalina suyunun '
              'midazolam adlı ilacın emilimini biraz geciktirdiğini, '
              'toplam ilaç maruziyetini ise değiştirmediğini bildirmiş ve '
              'mandalina suyunun insanda CYP3A4 enzimi üzerinde kayda '
              'değer bir etkisinin beklenmediği sonucuna varmıştır. Sorkhi '
              've arkadaşları 2007’de Transplantation Proceedings’te, '
              'böbrek nakli olmuş on hastada mandalina suyunun (Unshiu '
              'çeşidi; satsuma) siklosporinin kandaki düzeyini suya göre '
              'değiştirmediğini bildirmiştir. Codoñer-Franch ve '
              'arkadaşlarının 2010’da Acta Paediatrica’da yayımladığı '
              'çalışmada, düşük kalorili diyetine dört hafta boyunca '
              'mandalina suyu eklenen ağır obez çocuklarda (çalışmaya 40 '
              'çocuk alınmıştır) oksidatif stres göstergeleri '
              'iyileşmiştir; bu bir kan göstergesi sonucudur, bir hastalık '
              'sonucu değil (bu dört çalışmanın özetleri okunmuştur). '
              'Dugrand-Judek ve arkadaşlarının 2015 tarihli ölçümüne göre '
              'mandalinalar, pomelo ve ağaç kavununun aksine, kumarin ve '
              'furanokumarin bakımından neredeyse boştur.',
        kanit='sinirli',
        guv='dusuk',
        guvNot='Meyvesi yaygın bir besindir. Greyfurtla '
               'karıştırılmamalıdır: Dugrand-Judek ve arkadaşlarının '
               'ölçümüne göre mandalinalar furanokumarin bakımından '
               'neredeyse boştur; Backman ve arkadaşlarının sekiz '
               'gönüllüyle yaptığı çalışma mandalina suyunun midazolamın '
               'toplam kan düzeyini, Sorkhi ve arkadaşlarının on böbrek '
               'nakli hastasıyla yaptığı çalışma da siklosporin düzeyini '
               'değiştirmediğini bildirir. **Bu bulgular iki ilaca ve iki '
               'küçük çalışmaya dayanır; “mandalina hiçbir ilaçla '
               'etkileşmez” anlamına gelmez.** Bekletilmiş kabuk (chenpi) '
               'için Çin Farmakopesi aflatoksin sınırı koyar; kaynağı '
               'belirsiz ya da evde uzun süre saklanmış kabukta bu denetim '
               'yoktur. Kabuğun tıbbi amaçla kullanımı için EMA’nın '
               'bitkisel ilaç tablosunda ve TİTCK’in monograf listesinde '
               'monograf geçmediğinden gebelik, emzirme ve çocuklar için '
               'bir monograftan okunabilecek kısıtlama da güvence de '
               'yoktur; bu dönemlerde yemeklik miktarın ötesine '
               'geçilmemelidir. Düzenli ilaç kullananlar kabuk özütü ya da '
               'chenpi içeren hazır karışımları kullanmadan önce hekimine '
               'ya da eczacısına danışmalıdır.',
        ilginc='Langgut’un 2017 tarihli çalışması mandalinayı batıya giden '
               'son büyük narenciye olarak anar: ilk çeşit 1805’te Çin’den '
               'İngiltere’ye, oradan İtalya’ya ulaşmış ve İtalya’da '
               '1850’den önce yerleşmiştir. Wu ve arkadaşlarının 2018’de '
               'Nature’da yayımladığı genom çalışması, mandalinalarda '
               'yaygın bir pomelo karışması bulur ve bunun meyve iriliği '
               've asitliğiyle ilişkisine bakarak, damağa uygun '
               'mandalinaların seçilmesinde pomelodan geçen genlerin rol '
               'oynamış olabileceğini öne sürer.',
        ek=dict(
            mevsim='Dayanak alınan kaynaklarda Türkiye için bir hasat '
                   'takvimi yoktur.',
            yetisme='Kew’in dünya damarlı bitkiler listesi (WCVP) türün '
                    'doğal yayılışını yalnız Güneydoğu Çin olarak verir; '
                    'Türkiye doğal yayılış alanında değildir. Bu, '
                    'tarımının olmadığı anlamına gelmez. Yu ve '
                    'arkadaşlarına göre chenpi başlıca Guangdong, Guangxi, '
                    'Sichuan, Fujian ve Zhejiang eyaletlerinde üretilir.',
            yoresel='Dayanak alınan kaynaklarda Türkçe bir yöresel ad '
                    'geçmiyor.',
            karisma='Ad konusu karışıktır. Kew’in listesi Citrus '
                    'reticulata’yı kabul edilen bir tür sayar; ama '
                    'sofralık mandalina diye bilinen satsuma, klementin ve '
                    'tangerini (Citrus × unshiu, Citrus × clementina, '
                    'Citrus × tangerina) bu türe değil, Citrus × aurantium '
                    'melez adının bir formuna (f. deliciosa) bağlar. Çin '
                    'Farmakopesi’ni aktaran derlemeler ve tıp yayınları '
                    'ise bu çeşitleri Citrus reticulata adı altında anar; '
                    'bu kayıt yayınların kullandığı adı izler ve bir '
                    'çalışmanın hangi çeşitle yapıldığını, biliniyorsa, '
                    'belirtir. Kew portakalı ve greyfurtu da turunçla aynı '
                    'melez adın altında toplar; yine de greyfurtun ilaç '
                    'etkileşimi uyarıları mandalinaya, mandalinanın '
                    'ölçülmüş tablosu da greyfurta aktarılamaz.',
        ),
        kaynak=[
            ['Citrus reticulata Blanco, Plants of the World Online / World '
             'Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/'
             'urn:lsid:ipni.org:names:772038-1'],
            ['X. Yu, S. Sun, Y. Guo ve ark., “Citri Reticulatae '
             'Pericarpium (Chenpi): Botany, ethnopharmacology, '
             'phytochemistry, and pharmacology of a frequently used '
             'traditional Chinese medicine”, Journal of Ethnopharmacology '
             '220, 2018, s. 265–282 (derleme)',
             'https://pubmed.ncbi.nlm.nih.gov/29628291/'],
            ['M. Shi, Q. Guo, Z. Xiao ve ark., “Recent Advances in the '
             'Health Benefits and Application of Tangerine Peel (Citri '
             'Reticulatae Pericarpium): A Review”, Foods 13(13), 2024 '
             '(derleme)',
             'https://pubmed.ncbi.nlm.nih.gov/38998484/'],
            ['J. T. Backman, J. Mäenpää, D. J. Belle ve ark., “Lack of '
             'correlation between in vitro and in vivo studies on the '
             'effects of tangeretin and tangerine juice on midazolam '
             'hydroxylation”, Clinical Pharmacology & Therapeutics 67(4), '
             '2000, s. 382–390',
             'https://pubmed.ncbi.nlm.nih.gov/10801247/'],
            ['H. Sorkhi, F. Oliaei, A. A. Moghadamnia ve ark., “Effect of '
             'orange and tangerine juice on cyclosporine levels in renal '
             'transplant recipients”, Transplantation Proceedings 39(4), '
             '2007, s. 1228–1230',
             'https://pubmed.ncbi.nlm.nih.gov/17524940/'],
            ['P. Codoñer-Franch, A. B. López-Jaén, A. De La Mano-Hernández '
             've ark., “Oxidative markers in children with severe obesity '
             'following low-calorie diets supplemented with mandarin '
             'juice”, Acta Paediatrica 99(12), 2010, s. 1841–1846',
             'https://pubmed.ncbi.nlm.nih.gov/20528796/'],
            ['F. Tan, Y. Zheng, C. Wang ve ark., “Effects of Chenpi Jiaosu '
             'on serum metabolites and intestinal microflora in a '
             'dyslipidemia population: a randomized controlled pilot '
             'trial”, Frontiers in Endocrinology 16, 2025, 1552117',
             'https://pubmed.ncbi.nlm.nih.gov/40225325/'],
            ['A. Dugrand-Judek, A. Olry, A. Hehn ve ark., “The '
             'Distribution of Coumarins and Furanocoumarins in Citrus '
             'Species Closely Matches Citrus Phylogeny and Reflects the '
             'Organization of Biosynthetic Pathways”, PLoS One 10(11), '
             '2015, e0142757',
             'https://pubmed.ncbi.nlm.nih.gov/26558757/'],
            ['D. Langgut, “The Citrus Route Revealed: From Southeast Asia '
             'into the Mediterranean”, HortScience 52(6), 2017, s. 814–822',
             'https://doi.org/10.21273/HORTSCI11023-16'],
            ['G. A. Wu, J. Terol, V. Ibanez ve ark., “Genomics of the '
             'origin and evolution of Citrus”, Nature 554(7692), 2018, s. '
             '311–316',
             'https://pubmed.ncbi.nlm.nih.gov/29414943/'],
        ],
        rel=['portakal', 'turunc', 'greyfurt', 'limon'],
        en=dict(
            name='Mandarin',
            other='Chenpi (the Chinese name of the aged peel), Citri '
                  'Reticulatae Pericarpium (pharmacopoeial name), '
                  'mandarin, tangerine (English)',
            part='Fruit; the dried and aged peel of the ripe fruit (chenpi)',
            uses=[
                ['China — chenpi, the aged peel',
                 'The dried and aged ripe peel of the mandarin is known in '
                 'Chinese medicine as chenpi. According to the review Yu '
                 'and colleagues published in the Journal of '
                 'Ethnopharmacology in 2018, chenpi appears in thousands '
                 'of Chinese medicine prescriptions, mostly as a '
                 '“qi-regulating” drug; it has long been used for nausea, '
                 'vomiting, indigestion, loss of appetite, diarrhoea, '
                 'cough and phlegm. It is listed in the Pharmacopoeia of '
                 'the People’s Republic of China.'],
                ['China — the Guangchenpi of Xinhui',
                 'According to the review Shi and colleagues published in '
                 'Foods in 2024, the pharmacopoeia recognizes the peel of '
                 'several mandarin varieties (“Chachi”, “Dahongpao”, '
                 '“Unshiu” and “Tangerina”); among them the peel of the '
                 '“Chachi” variety grown in the Xinhui district of '
                 'Guangdong province, under the name Guangchenpi, is '
                 'highly esteemed and is considered a prestigious '
                 'medicinal product of the region. The review writes that '
                 'the peel goes through a long natural ageing process and '
                 'that peel aged for more than three years attracts '
                 'interest. Chenpi is not only a medicine; in China it is '
                 'also used to flavour food, and is consumed with tea and '
                 'with food.'],
            ],
            prep='The part used in the Chinese tradition is the dried and '
                 'aged peel of the ripe fruit; the fresh fruit is eaten as '
                 'food. According to the review by Yu and colleagues, the '
                 'pharmacopoeia measures the quality of the drug by its '
                 'hesperidin content and requires **that the amount of '
                 'aflatoxin not exceed the limit in the pharmacopoeia**. '
                 'Peel dried at home and stored for years goes through no '
                 'such control. No dose is given in this record: no '
                 'monograph under the name Citrus reticulata appears in '
                 'the EMA table of herbal medicines or in the TİTCK list '
                 'of monographs; the text of the Chinese Pharmacopoeia '
                 'itself could not be read for this record and is known '
                 'only as far as the reviews report it.',
            science='Most publications on chenpi are compound measurements '
                    'and cell and animal studies. The review by Yu and '
                    'colleagues writes that approximately 140 compounds '
                    'have been isolated from the peel and that the '
                    'volatile oils and flavonoids are considered the main '
                    'active constituents. The 2024 review by Shi and '
                    'colleagues reports that clinical studies with '
                    '**combination** preparations containing chenpi '
                    'described improvement in functional dyspepsia and '
                    'chronic atrophic gastritis; these are multi-component '
                    'prescriptions, they do not show the effect of the '
                    'peel on its own, and the review’s own conclusion is '
                    'that additional clinical studies are needed to '
                    'confirm safety and efficacy in humans. A PubMed '
                    'search under the species name with the randomized '
                    'controlled trial filter returns no study testing the '
                    'peel on its own; a search under the name “chenpi” '
                    'returns a '
                    'single pilot trial: in Frontiers in Endocrinology in '
                    '2025, Tan and colleagues tested **a fermented drink** '
                    'made from tangerine peel for eight weeks in 72 people '
                    'with raised blood lipids (55 of whom completed the '
                    'trial) and reported a significant reduction in body '
                    'weight and triglyceride level in the drink group; the '
                    'abstract does not state clearly whether this '
                    'reduction is relative to the control group or to '
                    'baseline. This is a small pilot trial, and what was '
                    'tested is not the peel itself but a fermented '
                    'product. There are a few small human studies carried '
                    'out with the juice. In Clinical Pharmacology & '
                    'Therapeutics in 2000, Backman and colleagues reported '
                    'that in eight healthy volunteers tangerine juice '
                    'slightly delayed the absorption of the drug midazolam '
                    'but did not change total drug exposure, and concluded '
                    'that tangerine juice is unlikely to have any '
                    'appreciable effect on the enzyme CYP3A4 in humans. In '
                    'Transplantation Proceedings in 2007, Sorkhi and '
                    'colleagues reported that in ten kidney transplant '
                    'recipients tangerine juice (the Unshiu variety; '
                    'satsuma) did not change the blood level of '
                    'cyclosporine compared with water. In the study '
                    'Codoñer-Franch and colleagues published in Acta '
                    'Paediatrica in 2010, markers of oxidative stress '
                    'improved in severely obese children whose low-calorie '
                    'diet was supplemented with mandarin juice for four '
                    'weeks (40 children were enrolled in the study); this '
                    'is a blood-marker result, not a disease outcome (the '
                    'abstracts of these four studies were read for this '
                    'record). According to the 2015 measurement by '
                    'Dugrand-Judek and colleagues, mandarins, unlike '
                    'pummelos and citrons, are practically devoid of '
                    'coumarins and furanocoumarins.',
            safety='The fruit is a common food. It should not be confused '
                   'with grapefruit: according to the measurement by '
                   'Dugrand-Judek and colleagues mandarins are practically '
                   'devoid of furanocoumarins; the study Backman and '
                   'colleagues carried out with eight volunteers reports '
                   'that tangerine juice did not change the total blood '
                   'level of midazolam, and the study Sorkhi and '
                   'colleagues carried out with ten kidney transplant '
                   'recipients that it did not change the cyclosporine '
                   'level. **These findings rest on two drugs and two '
                   'small studies; they do not mean that “mandarin '
                   'interacts with no drug”.** For the aged peel (chenpi) '
                   'the Chinese Pharmacopoeia sets an aflatoxin limit; '
                   'peel of uncertain origin or stored at home for a long '
                   'time has no such control. Since no monograph for '
                   'medicinal use of the peel appears in the EMA table of '
                   'herbal medicines or in the TİTCK list of monographs, '
                   'there is neither a restriction nor a reassurance that '
                   'can be read from a monograph for pregnancy, '
                   'breastfeeding and children; in these periods culinary '
                   'amounts should not be exceeded. People on regular '
                   'medication should consult their doctor or pharmacist '
                   'before using peel extract or ready-made combinations '
                   'containing chenpi.',
            fact='Langgut’s 2017 study describes the mandarin as the last '
                 'major citrus fruit to travel west: the first cultivar '
                 'reached England from China in 1805, then Italy, where it '
                 'was established before 1850. The genome study Wu and '
                 'colleagues published in Nature in 2018 finds widespread '
                 'pummelo admixture among mandarins and, looking at its '
                 'correlation with fruit size and acidity, suggests that '
                 'genes passed from the pummelo may have played a role in '
                 'the selection of palatable mandarins.',
            season='The sources relied on here give no harvest calendar '
                   'for Türkiye.',
            habitat='Kew’s World Checklist of Vascular Plants (WCVP) gives '
                    'the native range of the species as south-eastern '
                    'China only; Türkiye is not in the native range. This '
                    'does not mean it is not cultivated there. According '
                    'to Yu and colleagues chenpi is produced mainly in the '
                    'provinces of Guangdong, Guangxi, Sichuan, Fujian and '
                    'Zhejiang.',
            local='No Turkish local name appears in the sources relied on '
                  'here.',
            confusion='The naming is tangled. Kew’s checklist treats '
                      'Citrus reticulata as an accepted species; but it '
                      'assigns the satsuma, clementine and tangerine known '
                      'as table mandarins (Citrus × unshiu, Citrus × '
                      'clementina, Citrus × tangerina) not to this species '
                      'but to a form (f. deliciosa) of the hybrid name '
                      'Citrus × aurantium. The reviews reporting the '
                      'Chinese Pharmacopoeia and the medical publications, '
                      'however, refer to these varieties under the name '
                      'Citrus reticulata; this record follows the name the '
                      'publications use and states, where known, which '
                      'variety a study was carried out with. Kew also '
                      'places the sweet orange and the grapefruit under '
                      'the same hybrid name as the sour orange; even so, '
                      'grapefruit’s drug interaction warnings cannot be '
                      'transferred to the mandarin, nor the mandarin’s '
                      'measured picture to the grapefruit.',
        ),
    ),

    dict(
        yayin='2026-12-29',
        arsiv=True,
        id='pamuk',
        foto='',
        tr='Pamuk',
        la='Gossypium herbaceum L.',
        taxon='Gossypium herbaceum',
        fam='Malvaceae (ebegümecigiller)',
        diger='Cotton (İngilizce); eski tıp yazılarında cotton root (pamuk '
              'kökü)',
        bolge=['afrika', 'asya', 'kamerika'],
        kat=['sifa', 'zehir'],
        kisim='Kök kabuğu ve tohumu',
        kul=[
            ['Amerika Birleşik Devletleri — Güney’de pamuk kökü',
             'Atlanta Medical and Surgical Journal’da 1861’de yayımlanan '
             '“Gossypium Herbaceum (Cotton)” başlıklı yazı, pamuk kökünü '
             'dönemin hekimlerinin gözünden anlatır: bir hekim kökü çok '
             'iyi bir âdet söktürücü sayar ve rahim kasılmalarını '
             'artırmada çavdar mahmuzundan aşağı görmez; aynı hekim kökün '
             'Güney’de köleleştirilmiş insanlar arasında **düşük yapmak '
             'için** alışkanlıkla kullanıldığını aktarır. Yazıda '
             'Tennessee’den yazan ve kökü sancılı âdet için kullandığını '
             'anlatan bir başka gözlemcinin mektubu da aktarılır. Bunlar '
             '19. yüzyıla ait gözlemlerdir, sınanmış bulgular değil. Yazı '
             'bitkiyi Gossypium herbaceum adıyla anar; bu, dönemin '
             'adlandırmasıdır ve o tarlalardaki pamuğun bugünkü '
             'sınıflandırmada hangi tür olduğunu yazının kendisi göstermez.'],
            ['Afrika, Levant ve Hindistan — binlerce yıllık lif bitkisi',
             'Renny-Byfield ve arkadaşlarının 2016’da Genome Biology and '
             'Evolution’da yayımladığı çalışmaya göre Gossypium herbaceum '
             've yakın akrabası Gossypium arboreum, binlerce yıldır '
             'yetiştirilen iki pamuk türüdür; tarımları belki beş bin yıl '
             'ya da daha eskiye uzanır ve insan eliyle Afrika’dan Levant '
             've Hint alt kıtası üzerinden Uzak Doğu’ya taşınmışlardır. '
             'Çalışma, genom verisine dayanarak bu iki türün birbirinden '
             'bağımsız evcilleştirildiği sonucuna varır.'],
        ],
        haz='Hazırlanması ve kullanılması önerilmez; bu sayfa bilerek '
            'tarif vermiyor. 1861 tarihli yazı kök için bir kaynatma '
            'tarifi içerir; düşük amacıyla kullanıldığı bildirilen bir '
            'bitkide o tarif buraya alınmadı. Kabul edilmiş bir doz '
            'yoktur: EMA’nın bitkisel ilaç tablosunda ve TİTCK’in monograf '
            'listesinde Gossypium adıyla bir monograf geçmiyor.',
        bilim='ABD Ulusal Sağlık Enstitüleri’nin emzirme veri tabanı '
              'LactMed, Gossypium herbaceum’un tohumlarında pektin, kök '
              'kabuğunda ve tohumlarında gossipol bulunduğunu yazar. Aynı '
              'kayıt bitkinin süt artırıcı olarak anıldığını, anne '
              'sütündeki C3 ve C4 kompleman miktarını artırabileceğinin '
              'bildirildiğini, ama bu kullanımları destekleyen klinik '
              'çalışmaların **küçük ve etkinliği doğrulamaya yetersiz** '
              'olduğunu belirtir. PubMed’de tür adı ve klinik çalışma '
              'süzgeciyle yapılan taramada bu türle yapılmış tek bir insan '
              'çalışması çıkıyor: Sepehri ve arkadaşları 1998’de '
              'Reproduction, Nutrition, Development’ta, doğumdan iki gün '
              'sonra kadınlara ağızdan verilen Gossypium herbaceum '
              'özütünün ilk sütteki (kolostrum) C3 ve C4 miktarını '
              'artırdığını, plasebonun ise sütün bileşimini '
              'değiştirmediğini bildirmiştir. Çalışmanın özeti kaç kadının '
              'katıldığını vermez ve ölçülen şey bir süt bileşenidir; süt '
              'miktarının arttığını ya da bebeğin bundan yarar gördüğünü '
              'göstermez. Pamuğun en çok araştırılan bileşiği gossipoldür. '
              'Coutinho’nun 2002’de Contraception’da yayımlanan '
              'derlemesinin özetine göre gossipol pamuğun (Gossypium sp.) '
              'tohumundan, kökünden ve gövdesinden elde edilen bir '
              'polifenoldür ve erkekte görece düşük dozlarda sperm '
              'üretimini durdurur; Çin, Afrika ve Brezilya’da yürütülen '
              'çalışmalar erkekler için bir doğum kontrol yöntemi olarak '
              'sınamıştır. Aynı özete göre asıl kaygı, kullananların '
              '%20’sinden fazlasında etkinin geri dönmemesidir; yazar bu '
              'yüzden maddenin tercihen çocuk sahibi olmayı tamamlamış ya '
              'da birkaç yıllık kullanımdan sonra kalıcı kısırlığı kabul '
              'eden erkeklere verilmesini önerir. Gossipol çalışmaları '
              'saflaştırılmış maddeyle yapılmıştır ve türü ayırmaz. Kökün '
              'âdet söktürücü ya da düşük yaptırıcı kullanımını insanda '
              'sınayan bir çalışma ise bu kayıt için okunan kaynaklarda '
              'yoktur.',
        kanit='sinirli',
        guv='yuksek',
        guvNot='⚠️ **Gebelikte kullanılmamalıdır.** Kök, 19. yüzyıl tıp '
               'yazısında âdet söktürücü ve düşük yaptırıcı olarak anılır. '
               'LactMed’e göre gossipol kanda potasyum düşüklüğüne '
               '(hipokalemi), hafif akyuvar ve trombosit düşüklüğüne, '
               'yorgunluğa, ağız ve cilt kuruluğuna ve mide-bağırsak '
               'şikâyetlerine yol açmıştır. Coutinho’nun derlemesinin '
               'özetine göre gossipol erkekte sperm üretimini durdurur ve '
               'kullananların **%20’sinden fazlasında bu etki geri '
               'dönmemiştir**; aynı özet erken çalışmalarda bildirilen '
               'potasyum düşüklüğünün son çalışmalarda doğrulanmadığını da '
               'yazar — yani iki kaynak bu yan etkide aynı şeyi '
               'söylemiyor. Çocuk sahibi olmak isteyen erkekler kök ya da '
               'tohum preparatlarından uzak durmalıdır. Emzirmede süt '
               'artırıcı olarak kullanımını LactMed yeterli kanıta '
               'dayanmayan bir kullanım sayar. Çocuklarda kullanımına '
               'ilişkin veri yoktur. EMA’nın bitkisel ilaç tablosunda ve '
               'TİTCK’in monograf listesinde monograf geçmediği için '
               'güvenli bir kullanım çerçevesi çizilemiyor. Kök ya da '
               'tohum preparatı alındıktan sonra bir şikâyet ortaya '
               'çıkarsa 114 (Ulusal Zehir Danışma Merkezi) ya da 112 '
               'aranmalıdır. Güvenlik düzeyi "yüksek": kalıcı kısırlık '
               'bildirimi ve düşük yaptırıcı kullanım nedeniyle.',
        etk=[
            ['Bilinen ilaç etkileşimi verisi yok',
             'Bu tür için EMA’nın bitkisel ilaç tablosunda ve TİTCK’in '
             'monograf listesinde monograf geçmiyor; PubMed’de tür adı ve '
             '“drug interaction” terimiyle yapılan taramada da çalışma '
             'çıkmıyor. LactMed’in gossipol için saydığı yan etkilerden '
             'biri potasyum düşüklüğüdür; potasyum düzeyini etkileyen ilaç '
             'kullananlar bunu hekimine ya da eczacısına danışmalıdır. Bu, '
             'ölçülmüş bir etkileşime değil, bildirilen bir yan etkiye '
             'dayanan ihtiyat notudur.'],
        ],
        ilginc='1861 tarihli yazıya göre pamuk kökü o yıllarda tarlada '
               'çiftçinin işine yaramayan, hatta toprağın sürülmesine '
               'engel sayılan bir artıktı; yazı tam da bu artığın büyük '
               'bir tıbbi değer taşıdığını öne sürer.',
        ek=dict(
            mevsim='Dayanak alınan kaynaklarda Türkiye için bir toplama '
                   'takvimi yoktur.',
            yetisme='Kew’in dünya damarlı bitkiler listesi (WCVP) doğal '
                    'yayılışını iki ayrı alanda verir: Afganistan, İran, '
                    'Irak ve Lübnan-Suriye ile Afrika’nın güneyi (Angola, '
                    'Botsvana, Caprivi Şeridi, Esvatini, Mozambik, '
                    'Namibya, Zimbabve ve Güney Afrika’nın Kuzey '
                    'Eyaletleri ile KwaZulu-Natal bölgeleri). Türkiye '
                    'doğal yayılış alanında değildir; bu, tarımının '
                    'olmadığı anlamına gelmez.',
            yoresel='Dayanak alınan kaynaklarda Türkçe bir yöresel ad '
                    'geçmiyor.',
            karisma='Lif için yetiştirilen pamuklar aynı cinstendir ama '
                    'ayrı türlerdir: Gossypium arboreum, Gossypium '
                    'hirsutum ve Gossypium barbadense. Gossipol üzerine '
                    'yayınlar çoğu zaman türü ayırmadan “Gossypium sp.” '
                    'der; bir türle yapılmış gözlem ötekine kendiliğinden '
                    'aktarılamaz.',
        ),
        kaynak=[
            ['Gossypium herbaceum L., Plants of the World Online / World '
             'Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/'
             'urn:lsid:ipni.org:names:559730-1'],
            ['“Gossypium Herbaceum (Cotton)”, Atlanta Medical and Surgical '
             'Journal 6(8), 1861, s. 479–485 (kayıtta yazar adı yok)',
             'https://pubmed.ncbi.nlm.nih.gov/35826480/'],
            ['“Gossypium”, Drugs and Lactation Database (LactMed®), '
             'National Institute of Child Health and Human Development, '
             'güncelleme: 16 Ağustos 2021',
             'https://pubmed.ncbi.nlm.nih.gov/29999788/'],
            ['H. Sepehri, M. Roghani ve M. L. Houdebine, “Oral '
             'administration of pectin-rich plant extract enhances C3 and '
             'C4 complement concentration in woman colostrum”, '
             'Reproduction, Nutrition, Development 38(3), 1998, s. 255–260',
             'https://pubmed.ncbi.nlm.nih.gov/9698276/'],
            ['E. M. Coutinho, “Gossypol: a contraceptive for men”, '
             'Contraception 65(4), 2002, s. 259–263 (derleme)',
             'https://pubmed.ncbi.nlm.nih.gov/12020773/'],
            ['S. Renny-Byfield, J. T. Page, J. A. Udall ve ark., '
             '“Independent Domestication of Two Old World Cotton Species”, '
             'Genome Biology and Evolution 8(6), 2016, s. 1940–1947',
             'https://pubmed.ncbi.nlm.nih.gov/27289095/'],
        ],
        rel=['hibiskus'],
        etk_en=[
            ['No known drug interaction data',
             'For this species no monograph appears in the EMA table of '
             'herbal medicines or in the TİTCK list of monographs, and a '
             'PubMed search under the species name with the term “drug '
             'interaction” returns no study. One of the side effects '
             'LactMed lists for gossypol is low potassium; people taking '
             'medicines that affect potassium levels should consult their '
             'doctor or pharmacist. This is a precautionary note based on '
             'a reported side effect, not on a measured interaction.'],
        ],
        en=dict(
            name='Cotton',
            other='Cotton (English); cotton root in older medical writing',
            part='Root bark and seed',
            uses=[
                ['United States — cotton root in the South',
                 'The article “Gossypium Herbaceum (Cotton)”, published in '
                 'the Atlanta Medical and Surgical Journal in 1861, '
                 'describes cotton root through the eyes of the physicians '
                 'of the time: one physician regards the root as an '
                 'excellent emmenagogue and not inferior to ergot in '
                 'promoting uterine contraction; the same physician '
                 'reports that the root was habitually used among enslaved '
                 'people in the South **to produce abortion**. The article '
                 'also quotes a letter from another observer, writing from '
                 'Tennessee, who describes using the root for painful '
                 'menstruation. These are 19th-century observations, not '
                 'tested findings. The article names the plant Gossypium '
                 'herbaceum; that is the naming of the period, and the '
                 'article itself does not show which species the cotton in '
                 'those fields was in today’s classification.'],
                ['Africa, the Levant and India — a fibre crop for millennia',
                 'According to the study Renny-Byfield and colleagues '
                 'published in Genome Biology and Evolution in 2016, '
                 'Gossypium herbaceum and its close relative Gossypium '
                 'arboreum are two cotton species cultivated for several '
                 'millennia; their cultivation goes back perhaps five '
                 'thousand years or more, and they were carried by human '
                 'hands from Africa through the Levant and the Indian '
                 'subcontinent into the Far East. On the basis of genome '
                 'data the study concludes that these two species were '
                 'domesticated independently of each other.'],
            ],
            prep='Its preparation and use are not recommended; this page '
                 'deliberately gives no recipe. The 1861 article contains '
                 'a decoction recipe for the root; for a plant reported to '
                 'have been used to produce abortion, that recipe has not '
                 'been reproduced here. There is no accepted dose: no '
                 'monograph under the name Gossypium appears in the EMA '
                 'table of herbal medicines or in the TİTCK list of '
                 'monographs.',
            science='LactMed, the lactation database of the US National '
                    'Institutes of Health, writes that the seeds of '
                    'Gossypium herbaceum contain pectin and that the root '
                    'bark and seeds contain gossypol. The same entry '
                    'states that the plant is a purported galactogogue and '
                    'that it is reported to possibly increase the '
                    'complement C3 and C4 content of breastmilk, but that '
                    'the clinical trials supporting these uses are **small '
                    'and inadequate to validate its efficacy**. A PubMed '
                    'search under the species name with the clinical trial '
                    'filter returns a single human study carried out with '
                    'this species: in Reproduction, Nutrition, Development '
                    'in 1998, Sepehri and colleagues reported that a '
                    'Gossypium herbaceum extract given by mouth to women '
                    'two days after delivery increased the amount of C3 '
                    'and C4 in the first milk (colostrum), whereas placebo '
                    'did not change the composition of the milk. The '
                    'abstract of the study does not give the number of '
                    'women who took part, and what was measured is a milk '
                    'component; it does not show that the amount of milk '
                    'increased or that the baby benefited. The most '
                    'studied compound of cotton is gossypol. According to '
                    'the abstract of Coutinho’s review published in '
                    'Contraception in 2002, gossypol is a polyphenol '
                    'obtained from the seed, roots and stem of the cotton '
                    'plant (Gossypium sp.) and in men it arrests sperm '
                    'production at relatively low doses; studies carried '
                    'out in China, Africa and Brazil tested it as a '
                    'contraceptive method for men. According to the same '
                    'abstract the main concern is that the effect did not '
                    'reverse in over 20% of users; for that reason the '
                    'author recommends that the substance be given '
                    'preferably to men who have completed their families '
                    'or who would accept permanent infertility after a few '
                    'years of use. The gossypol studies were carried out '
                    'with the purified substance and do not distinguish '
                    'the species. No study testing the emmenagogue or '
                    'abortifacient use of the root in humans, on the other '
                    'hand, is among the sources read for this record.',
            safety='⚠️ **It must not be used in pregnancy.** The root is '
                   'named as an emmenagogue and abortifacient in the '
                   '19th-century medical article. According to LactMed, '
                   'gossypol has caused low blood potassium '
                   '(hypokalaemia), mild leukopenia and thrombocytopenia, '
                   'fatigue, dry mouth and dry skin, and gastrointestinal '
                   'upset. According to the abstract of Coutinho’s review '
                   'gossypol arrests sperm production in men and **in over '
                   '20% of users this effect did not reverse**; the same '
                   'abstract also writes that the low potassium reported '
                   'in early studies was not confirmed in the latest '
                   'trials — so the two sources do not say the same thing '
                   'about this side effect. Men who wish to have children '
                   'should stay away from root or seed preparations. '
                   'LactMed regards its use as a galactogogue while '
                   'breastfeeding as a use not resting on adequate '
                   'evidence. There are no data on use in children. Since '
                   'no monograph appears in the EMA table of herbal '
                   'medicines or in the TİTCK list of monographs, no '
                   'framework for safe use can be drawn. If a complaint '
                   'appears after taking a root or seed preparation, call '
                   '114 (the Turkish National Poison Advice Centre) or '
                   '112. Safety level "high": because of the report of '
                   'permanent infertility and the abortifacient use.',
            fact='According to the 1861 article, in those years cotton '
                 'root was a leftover in the field that was of no use to '
                 'the planter and was even regarded as an obstacle to '
                 'tilling the soil; the article argues that this very '
                 'leftover has great medicinal value.',
            season='The sources relied on here give no collection calendar '
                   'for Türkiye.',
            habitat='Kew’s World Checklist of Vascular Plants (WCVP) gives '
                    'its native range in two separate areas: Afghanistan, '
                    'Iran, Iraq and Lebanon-Syria, and southern Africa '
                    '(Angola, Botswana, the Caprivi Strip, Eswatini, '
                    'Mozambique, Namibia, Zimbabwe, and the Northern '
                    'Provinces and KwaZulu-Natal regions of South Africa). '
                    'Türkiye is not in the native range; this does not '
                    'mean it is not cultivated there.',
            local='No Turkish local name appears in the sources relied on '
                  'here.',
            confusion='The cottons grown for fibre are in the same genus '
                      'but are separate species: Gossypium arboreum, '
                      'Gossypium hirsutum and Gossypium barbadense. '
                      'Publications on gossypol mostly say “Gossypium sp.” '
                      'without distinguishing the species; an observation '
                      'made with one species cannot be transferred to '
                      'another as a matter of course.',
        ),
    ),

    dict(
        yayin='2026-12-29',
        arsiv=True,
        id='dagkimyonu',
        foto='',
        tr='Dağ kimyonu',
        la='Elwendia persica (Boiss.) Pimenov & Kljuykov',
        taxon='Elwendia persica',
        fam='Apiaceae (maydanozgiller)',
        diger='Bunium persicum (Boiss.) B.Fedtsch. (eş ad; tıp '
              'yayınlarında hâlâ bu adla geçer), black caraway (İngilizce)',
        bolge=['asya'],
        kat=['besin', 'sifa'],
        kisim='Meyvesi (tohumu)',
        kul=[
            ['İran — geleneksel tıpta gaz söktürücü',
             'Yousefi ve arkadaşlarının 2019’da Journal of Family & '
             'Reproductive Health’te yayımladığı klinik çalışma bitkiyi '
             'Geleneksel İran Tıbbı çerçevesinde bir “gaz çözücü” olarak '
             'tanıtır ve bu kullanımı sezaryen sonrası bağırsak '
             'hareketlerinin geri dönmesinde sınar. Sonucu “Bilim ne '
             'diyor” bölümünde.'],
            ['İran — zayıflatıcı sayılan maydanozgiller arasında',
             'Rameshk ve Kalantari-Khandani’nin 2021 tarihli derlemesi, '
             'Geleneksel İran Tıbbı kaynaklarında kilo vermekle '
             'ilişkilendirilen altı maydanozgil bitkisini tarar; dağ '
             'kimyonu bunlardan biridir, ötekiler frenk kimyonu, kimyon, '
             'dereotu, rezene ve ajvandır. Derleme eski kaynakları '
             '“mohazzel” gibi terimlerle taramıştır.'],
        ],
        haz='Kabul edilmiş bir doz yoktur: EMA’nın bitkisel ilaç '
            'tablosunda ve TİTCK’in monograf listesinde ne Elwendia '
            'persica ne de eş adı Bunium persicum adıyla bir monograf '
            'geçmiyor. Klinik çalışmalarda kapsül ve şurup biçiminde '
            'verilmiştir; birkaç küçük çalışmanın kullandığı miktarlar bir '
            'doz önerisi olmadığı için buraya alınmadı.',
        bilim='Dağ kimyonu üzerine insan çalışmaları azdır, küçüktür ve '
              'hepsi İran’da yapılmıştır. Jafari-Maskouni ve '
              'arkadaşlarının 2020’de Nutrition & Metabolism’de '
              'yayımladığı randomize, çift kör çalışmaya fazla kilolu ya '
              'da obez 60 tip 2 diyabet hastası alınmış, 52’sinin verisi '
              'çözümlenmiştir; **hastaların hepsi ağızdan şeker ilacı '
              'kullanıyordu**. Sekiz haftanın sonunda plaseboya göre açlık '
              'kan şekeri, insülin direnci göstergesi (HOMA-IR) ve beden '
              'kitle indeksi anlamlı biçimde düşmüş, **açlık insülini, kan '
              'yağları, bel çevresi ve nesfatin-1 düzeyinde ise anlamlı '
              'bir fark bulunmamıştır**. Yousefi ve arkadaşlarının 2019 '
              'tarihli çalışmasında genel anestezi altında planlı sezaryen '
              'olan 98 kadın şurup (48 kişi) ya da plasebo (50 kişi) '
              'almış; ameliyattan 6–7 saat sonra verilen şurupla ilk '
              'bağırsak seslerinin, ilk gaz çıkışının ve ilk dışkılamanın '
              'daha erken geldiği, hastanede kalış süresinin kısaldığı '
              'bildirilmiştir (ilk gaz çıkışı ortalama 13,91 saate karşı '
              '24,82 saat). Makalenin özeti kontrol grubunu 10 hasta diye '
              'verir; tam metindeki tablolar 50 hasta gösterir, özetteki '
              'sayı bir yazım hatasıdır. Azimi ve arkadaşlarının 2024’te '
              'Complementary Medicine Research’te yayımladığı çalışmada 90 '
              'fonksiyonel hazımsızlık hastası dört hafta boyunca dağ '
              'kimyonu ve **kişniş** içeren bir karışım ya da plasebo '
              'almış, her koldan 40 kişinin verisi çözümlenmiş ve bütün '
              'ölçütlerde plaseboya göre iyileşme bildirilmiştir (özetine '
              'göre); karışım olduğu için etki dağ kimyonuna tek başına '
              'bağlanamaz. Rameshk ve Kalantari-Khandani’nin derlemesi '
              'altı bitkinin insan çalışmalarının neredeyse hepsinde kilo '
              've iştahta azalma bildirildiğini yazar; bu genel yargı altı '
              'ayrı türü birlikte kapsar.',
        kanit='sinirli',
        guv='orta',
        guvNot='Baharat olarak yemeklik miktarda kullanımına ilişkin bir '
               'zarar bildirimi bu kayıt için okunan kaynaklarda yoktur. '
               'Klinik çalışmalarda bildirilen yan etkiler azdır: '
               'Jafari-Maskouni ve arkadaşlarının sekiz haftalık '
               'çalışmasında dağ kimyonu grubunda yalnız bir kişi kusma '
               'bildirmiş, Yousefi ve arkadaşlarının tek doz şurup verdiği '
               'çalışmada ve Azimi ve arkadaşlarının dört haftalık karışım '
               'çalışmasında ciddi yan etki görülmediği yazılmıştır. '
               'Bunlar küçük ve kısa çalışmalardır; uzun süreli kullanımın '
               'güvenliğini göstermez. Tıbbi amaçlı kullanım için resmî '
               'bir değerlendirme yoktur: EMA’nın bitkisel ilaç tablosunda '
               've TİTCK’in monograf listesinde bu tür geçmiyor. **Şeker '
               'hastalığı ilacı kullananlar** dikkat etmelidir: '
               'Jafari-Maskouni ve arkadaşlarının çalışmasında hastaların '
               'hepsi ağızdan şeker ilacı kullanıyordu ve açlık kan şekeri '
               'bu ilaçların üstüne düşmüştür; çalışma kan şekerinin aşırı '
               'düşmesini (hipoglisemi) ayrıca bildirmez, ama kapsül ya da '
               'özüt biçiminde kullanım hekime ya da eczacıya danışılarak '
               'yapılmalıdır. Gebelikte veri yoktur — Azimi ve '
               'arkadaşlarının çalışması gebe ve emziren kadınları '
               'dışarıda bırakmıştır. Emzirme için tek veri Yousefi ve '
               'arkadaşlarının çalışmasıdır: kadınlar şurubu doğumdan '
               'saatler sonra almış, bebeğe ilişkin bir sonuç '
               'ölçülmemiştir. Bu dönemlerde yemeklik miktarın ötesine '
               'geçilmemelidir. Çocuklarda tıbbi amaçlı kullanımına '
               'ilişkin veri yoktur. Güvenlik düzeyi "orta".',
        etk=[
            ['Ağızdan alınan şeker hastalığı ilaçları',
             'Jafari-Maskouni ve arkadaşlarının çalışmasında, hepsi '
             'ağızdan şeker ilacı kullanan tip 2 diyabet hastalarında dağ '
             'kimyonu kapsülü açlık kan şekerini plaseboya göre daha da '
             'düşürmüştür. Çalışma aşırı düşüş (hipoglisemi) bildirmez; '
             'yine de ilaçla birlikte kullanımda kan şekeri izlenmeli, '
             'hekime ya da eczacıya danışılmalıdır. Bunun dışında bu tür '
             'için EMA’nın bitkisel ilaç tablosunda ve TİTCK’in monograf '
             'listesinde monograf geçmiyor; PubMed’de tür adı ve “drug '
             'interaction” terimiyle yapılan taramada da çalışma çıkmıyor.'],
        ],
        ilginc='Bitkinin adı kaynaktan kaynağa değişir. Yousefi ve '
               'arkadaşlarının makalesi başlığında bitkiyi “Carum carvi '
               '(Bunium Persicum Boiss)” diye, yani frenk kimyonuyla tek '
               'bir bitkiymiş gibi anar. Kew’in listesinde ise ikisi ayrı '
               'türlerdir ve dağ kimyonu 2013’te Bunium cinsinden Elwendia '
               'cinsine aktarılmıştır.',
        ek=dict(
            mevsim='Dayanak alınan kaynaklarda Türkiye için bir toplama '
                   'takvimi yoktur; bitki Türkiye’de doğal olarak yetişmez.',
            yetisme='Kew’in dünya damarlı bitkiler listesi (WCVP) doğal '
                    'yayılışını Afganistan, İran, Kırgızistan, Pakistan, '
                    'Tacikistan, Türkmenistan, Özbekistan ve Batı Himalaya '
                    'olarak verir; Türkiye doğal yayılış alanında değildir.',
            yoresel='Dayanak alınan kaynaklarda Türkçe bir yöresel ad '
                    'geçmiyor.',
            karisma='Frenk kimyonu (Carum carvi) ve kimyon (Cuminum '
                    'cyminum) ile karıştırılır; üçü de '
                    'maydanozgillerdendir ama ayrı cinslerdendir. '
                    'Yayınlarda dağ kimyonunun frenk kimyonunun adıyla '
                    'anıldığı olur; bir çalışmanın hangi türle yapıldığına '
                    'Latince adından bakılmalıdır.',
        ),
        kaynak=[
            ['Elwendia persica (Boiss.) Pimenov & Kljuykov, Plants of the '
             'World Online / World Checklist of Vascular Plants, Royal '
             'Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/'
             'urn:lsid:ipni.org:names:77128917-1'],
            ['S. Jafari-Maskouni, M. Shahraki, M. Daneshi-Maskooni ve '
             'ark., “Metabolic and clinical responses to Bunium Persicum '
             '(black caraway) supplementation in overweight and obese '
             'patients with type 2 diabetes: a double-blind, randomized '
             'placebo-controlled clinical trial”, Nutrition & Metabolism '
             '(London) 17, 2020, 74',
             'https://pubmed.ncbi.nlm.nih.gov/32863846/'],
            ['S. S. Yousefi, O. Sadeghpour, Z. Hamzehgardeshi ve ark., '
             '“The Effects of Carum Carvi (Bunium Persicum Boiss) on Early '
             'Return of Bowel Motility After Caesarean Section: '
             'Double-Blind, Randomized, Placebo-Controlled Trial”, Journal '
             'of Family & Reproductive Health 13(1), 2019, s. 35–41',
             'https://pubmed.ncbi.nlm.nih.gov/31850096/'],
            ['M. Azimi, M. Esfandiarpour, M. Raeiszadeh ve ark., “The '
             'Efficacy of the Herbal Formula of Bunium persicum and '
             'Coriandrum sativum on Clinical Symptoms of Patients with '
             'Functional Dyspepsia: A Double-Blind Randomized Controlled '
             'Trial”, Complementary Medicine Research 31(5), 2024, s. '
             '416–426',
             'https://pubmed.ncbi.nlm.nih.gov/38981452/'],
            ['M. Rameshk ve S. Kalantari-Khandani, “Efficacy of Six Plants '
             'of Apiaceae Family for Body Weight Management: A Review from '
             'the Perspective of Modern and Traditional Persian Medicine”, '
             'Current Drug Discovery Technologies 18(6), 2021, '
             'e040921186676 (derleme)',
             'https://pubmed.ncbi.nlm.nih.gov/33023434/'],
        ],
        rel=['frenkkimyonu', 'kimyon', 'rezene', 'dereotu'],
        etk_en=[
            ['Oral diabetes medicines',
             'In the trial by Jafari-Maskouni and colleagues, in patients '
             'with type 2 diabetes who were all taking oral diabetes '
             'medication, black caraway capsules lowered fasting blood '
             'glucose further than placebo. The trial reports no excessive '
             'fall (hypoglycaemia); even so, when it is used together with '
             'medication blood glucose should be monitored and a doctor or '
             'pharmacist consulted. Apart from this, no monograph for this '
             'species appears in the EMA table of herbal medicines or in '
             'the TİTCK list of monographs, and a PubMed search under the '
             'species name with the term “drug interaction” returns no '
             'study.'],
        ],
        en=dict(
            name='Black caraway',
            other='Bunium persicum (Boiss.) B.Fedtsch. (synonym; it still '
                  'appears under this name in medical publications), black '
                  'caraway (English)',
            part='Fruit (seed)',
            uses=[
                ['Iran — a carminative in traditional medicine',
                 'The clinical trial Yousefi and colleagues published in '
                 'the Journal of Family & Reproductive Health in 2019 '
                 'presents the plant, within the framework of Traditional '
                 'Persian Medicine, as a “gas solvent” and tests this use '
                 'in the return of bowel motility after caesarean section. '
                 'The result is in the “What the science says” section.'],
                ['Iran — among the Apiaceae counted as slimming',
                 'The 2021 review by Rameshk and Kalantari-Khandani '
                 'surveys six plants of the Apiaceae family associated '
                 'with weight loss in the sources of Traditional Persian '
                 'Medicine; black caraway is one of them, the others being '
                 'caraway, cumin, dill, fennel and ajwain. The review '
                 'searched the old sources with terms such as “mohazzel”.'],
            ],
            prep='There is no accepted dose: neither under the name '
                 'Elwendia persica nor under its synonym Bunium persicum '
                 'does a monograph appear in the EMA table of herbal '
                 'medicines or in the TİTCK list of monographs. In the '
                 'clinical trials it was given as capsules and as a syrup; '
                 'the amounts used by a few small trials are not given '
                 'here because they are not a dose recommendation.',
            science='Human studies of black caraway are few and small, and '
                    'all were carried out in Iran. The randomized, '
                    'double-blind trial Jafari-Maskouni and colleagues '
                    'published in Nutrition & Metabolism in 2020 enrolled '
                    '60 overweight or obese patients with type 2 diabetes, '
                    'and the data of 52 were analysed; **all the patients '
                    'were taking oral diabetes medication**. At the end of '
                    'eight weeks, compared with placebo, fasting blood '
                    'glucose, the insulin resistance index (HOMA-IR) and '
                    'body mass index had decreased significantly, '
                    '**whereas no significant difference was found in '
                    'fasting insulin, blood lipids, waist circumference or '
                    'nesfatin-1 level**. In the 2019 trial by Yousefi and '
                    'colleagues, 98 women undergoing elective caesarean '
                    'section under general anaesthesia received the syrup '
                    '(48 women) or placebo (50 women); with the syrup '
                    'given 6–7 hours after surgery the first bowel sounds, '
                    'the first passage of flatus and the first bowel '
                    'movement were reported to come earlier and the '
                    'hospital stay to be shorter (first flatus at a mean '
                    'of 13.91 hours versus 24.82 hours). The abstract of '
                    'the article gives the control group as 10 patients; '
                    'the tables in the full text show 50 patients, and the '
                    'number in the abstract is a misprint. In the trial '
                    'Azimi and colleagues published in Complementary '
                    'Medicine Research in 2024, 90 patients with '
                    'functional dyspepsia received a combination '
                    'containing black caraway and **coriander** or placebo '
                    'for four weeks, the data of 40 people from each arm '
                    'were analysed, and improvement compared with placebo '
                    'was reported on all outcomes (according to its '
                    'abstract); because it is a combination, the effect '
                    'cannot be attributed to black caraway alone. The '
                    'review by Rameshk and Kalantari-Khandani writes that '
                    'a reduction in weight and appetite was reported in '
                    'almost all human studies of the six plants; this '
                    'general verdict covers six separate species together.',
            safety='No report of harm from culinary amounts used as a '
                   'spice is among the sources read for this record. The '
                   'side effects reported in the clinical trials are few: '
                   'in the eight-week trial by Jafari-Maskouni and '
                   'colleagues only one person in the black caraway group '
                   'reported vomiting, and the trial by Yousefi and '
                   'colleagues, which gave a single dose of syrup, and the '
                   'four-week combination trial by Azimi and colleagues '
                   'write that no serious side effect was seen. These are '
                   'small and short trials; they do not show the safety of '
                   'long-term use. There is no official assessment for '
                   'medicinal use: this species does not appear in the EMA '
                   'table of herbal medicines or in the TİTCK list of '
                   'monographs. **People taking diabetes medication** '
                   'should be careful: in the trial by Jafari-Maskouni and '
                   'colleagues all the patients were taking oral diabetes '
                   'medication and fasting blood glucose fell on top of '
                   'these medicines; the trial does not separately report '
                   'excessive falls in blood glucose (hypoglycaemia), but '
                   'use in capsule or extract form should be undertaken in '
                   'consultation with a doctor or pharmacist. There are no '
                   'data in pregnancy — the trial by Azimi and colleagues '
                   'excluded pregnant and breastfeeding women. The only '
                   'data for breastfeeding come from the trial by Yousefi '
                   'and colleagues: the women took the syrup hours after '
                   'delivery, and no outcome concerning the baby was '
                   'measured. In these periods culinary amounts should not '
                   'be exceeded. There are no data on medicinal use in '
                   'children. Safety level "medium".',
            fact='The name of the plant changes from source to source. The '
                 'article by Yousefi and colleagues names the plant in its '
                 'title as “Carum carvi (Bunium Persicum Boiss)”, that is, '
                 'as if it were one and the same plant as caraway. In '
                 'Kew’s checklist, however, the two are separate species, '
                 'and black caraway was transferred from the genus Bunium '
                 'to the genus Elwendia in 2013.',
            season='The sources relied on here give no collection calendar '
                   'for Türkiye; the plant does not grow there naturally.',
            habitat='Kew’s World Checklist of Vascular Plants (WCVP) gives '
                    'its native range as Afghanistan, Iran, Kyrgyzstan, '
                    'Pakistan, Tajikistan, Turkmenistan, Uzbekistan and '
                    'the West Himalaya; Türkiye is not in the native range.',
            local='No Turkish local name appears in the sources relied on '
                  'here.',
            confusion='It is confused with caraway (Carum carvi) and cumin '
                      '(Cuminum cyminum); all three belong to the Apiaceae '
                      'but to separate genera. In publications black '
                      'caraway is sometimes referred to by the name of '
                      'caraway; which species a study was carried out with '
                      'should be checked from its Latin name.',
        ),
    ),

    dict(
        yayin='2026-12-29',
        arsiv=True,
        id='yasemin',
        foto='',
        tr='Yasemin',
        la='Jasminum officinale L.',
        taxon='Jasminum officinale',
        fam='Oleaceae (zeytingiller)',
        diger='Jasmine, common jasmine (İngilizce)',
        bolge=['asya', 'anadolu'],
        kat=['tutsu', 'sifa'],
        kisim='Çiçeği (kokusu için); yaprağı',
        kul=[
            ['Ürdün — halk hekimliğinde kullanılan bitkiler arasında',
             'Atta ve Alkofahi’nin 1998’de Journal of Ethnopharmacology’de '
             'yayımladığı çalışma, Ürdün’de geleneksel olarak kullanılan '
             '11 bitkinin özütünü ağrı ve iltihap modellerinde sınar; '
             'yasemin bu on bir bitkiden biridir. Yazarlar bulguların, bu '
             'bitkilerin bir kısmının ağrılı ve iltihaplı durumlardaki '
             'geleneksel kullanımını desteklediği sonucuna varır. '
             'Çalışmanın özeti yaseminin Ürdün’de tam olarak hangi şikâyet '
             'için kullanıldığını ayrıca belirtmez.'],
            ['Sri Lanka — Ayurveda uygulamasında körpe yaprak',
             'Gunasekara ve arkadaşlarının 2017’de Ancient Science of '
             'Life’ta yayımladığı Sri Lanka çalışması, Ayurveda '
             'uygulamasında kullanılan beş bitkiyi mikroplara karşı sınar; '
             'bunlardan biri yaseminin körpe yapraklarıdır. Yaprağın '
             'etanol özütü tüp içinde dirençli bir bakteriye (MRSA) karşı '
             'etkinlik göstermiştir. Çalışma yaprağın Ayurveda’da '
             'kullanıldığını kayda geçirir ama hangi şikâyet için '
             'kullanıldığını belirtmez; etkisini insanda da göstermez.'],
        ],
        haz='Kabul edilmiş bir doz yoktur: EMA’nın bitkisel ilaç '
            'tablosunda ve TİTCK’in monograf listesinde Jasminum adıyla '
            'bir monograf geçmiyor. İnsanda sınanan tek kullanım koku '
            'yoluyladır (aromaterapi); içilerek kullanımına ilişkin bir '
            'insan çalışması bu kayıt için okunan kaynaklarda yoktur.',
        bilim='Yaseminin bu türü üzerine yayın azdır: PubMed’de tür adıyla '
              'yapılan taramada 31 kayıt çıkıyor ve çoğu bileşik '
              'ölçümüdür. İnsanda yapılmış bir çalışma vardır ve sonucu '
              'yasemin lehine değildir: Kaviani ve arkadaşlarının 2014’te '
              'Iranian Journal of Nursing and Midwifery Research’te '
              'yayımladığı randomize çalışmada ilk doğumunu yapan 156 '
              'kadın üç gruba ayrılmış (tıbbi adaçayı kokusu, yasemin '
              'kokusu ve damıtık su; her grupta 52 kişi) ve 15 dakika koku '
              'uygulanmıştır. Otuzuncu dakikada ağrı şiddeti ve doğum '
              'evrelerinin süresi **tıbbi adaçayı (Salvia officinalis) '
              'grubunda** öteki gruplardan düşük bulunmuş; 60. dakikada üç '
              'grup arasında ağrı bakımından fark kalmamıştır. Yani bu '
              'çalışma yasemin kokusunun doğum ağrısını azalttığını '
              'göstermez. Çalışma körlenmemiştir; üç uygulama ayrı günlere '
              'dağıtılmıştır. Atta ve Alkofahi’nin çalışmasında yasemin '
              'özütü farelerde ve sıçanlarda akut ve kronik iltihap '
              'modellerinde iltihabı azaltmıştır; bu bir hayvan '
              'çalışmasıdır. Thakur ve arkadaşlarının 2024’te Heliyon’da '
              'yayımladığı çalışma, Hindistan’ın Himachal Pradesh '
              'eyaletinden toplanan yaprakların özütünde şeker '
              'metabolizmasıyla ilgili tüp içi ölçümlerde ve antioksidan '
              'deneylerinde etkinlik bildirir; bu yalnız bir tüp içi '
              'çalışmadır, hayvanda ya da insanda sınanmamıştır.',
        kanit='sinirli',
        guv='orta',
        guvNot='Süs bitkisi olarak yetiştirilmesine ilişkin bildirilmiş '
               'bir zarar bu kayıt için okunan kaynaklarda yoktur. Koku '
               'olarak kullanımı için durum ayrıdır: Kaviani ve '
               'arkadaşlarının makalesi, yasemin kokusunun **emziren '
               'kadınlarda ve astım ya da solunum yolu alerjisi öyküsü '
               'olanlarda sakıncalı (kontrendike)** sayıldığını aktarır; '
               'çalışmanın kendisine de astımı, alerji öyküsü ya da '
               'nezlesi olan kadınlar alınmamıştır. Bu, makalenin başka '
               'bir kaynaktan aktardığı bir kısıtlamadır ve o kaynak bu '
               'kayıt için okunamamıştır; kısıtlama yine de olduğu gibi '
               'aktarılıyor. Cilde sürülen yoğun koku özütü için: de Groot '
               've Schmidt’in 2017’de Dermatitis’te yayımlanan derlemesi '
               'yasemin absolüsüne karşı **temas alerjisini ve alerjik '
               'temas dermatitini** ele alır; derlemenin özeti absolünün '
               'hangi yasemin türünden elde edildiğini belirtmez, bu '
               'yüzden uyarı tür düzeyinde değil ürün düzeyindedir. Kokulu '
               'ürünlere duyarlılığı olanlar yasemin özütü içeren ürünleri '
               'cilde sürmeden önce bunu göz önünde tutmalıdır. İçilerek '
               'kullanımı için EMA’nın bitkisel ilaç tablosunda ve '
               'TİTCK’in monograf listesinde monograf geçmediğinden '
               'gebelik ve çocuklar için bir monograftan okunabilecek '
               'kısıtlama da güvence de yoktur; yaprak ya da çiçekten '
               'hazırlanmış özütlere ilişkin veri bulunmadığı '
               'bilinmelidir. Doğumda koku uygulamasını sınayan çalışma '
               'bebeklerin APGAR puanlarında gruplar arasında fark '
               'bulmamıştır. Güvenlik düzeyi "orta".',
        etk=[
            ['Bilinen ilaç etkileşimi verisi yok',
             'Bu tür için EMA’nın bitkisel ilaç tablosunda ve TİTCK’in '
             'monograf listesinde monograf geçmiyor; PubMed’de tür adı ve '
             '“drug interaction” terimiyle yapılan taramada da çalışma '
             'çıkmıyor. Yani aktarılacak bir etkileşim verisi yoktur; bu, '
             'etkileşim olmadığı anlamına gelmez.'],
        ],
        ilginc='Kew’in listesine göre yaseminin doğal yayılışı Türkiye ve '
               'Transkafkasya’dan İran, Afganistan ve Himalaya üzerinden '
               'Çin’in güney-orta kesimine uzanır; yani bahçelerde süs '
               'bitkisi diye bilinen bu tür Türkiye’de yabani olarak da '
               'kayıtlıdır.',
        ek=dict(
            mevsim='Dayanak alınan kaynaklarda Türkiye için bir toplama '
                   'takvimi yoktur.',
            yetisme='Kew’in dünya damarlı bitkiler listesi (WCVP) doğal '
                    'yayılışını Türkiye, Transkafkasya, İran, Afganistan, '
                    'Tacikistan, Pakistan, Batı ve Doğu Himalaya, Nepal, '
                    'Tibet, Bangladeş, Myanmar ve Çin’in güney-orta kesimi '
                    'olarak verir; ayrıca 16 bölgede sonradan getirilmiş '
                    'olarak kayıtlıdır.',
            yoresel='Dayanak alınan kaynaklarda Türkçe bir yöresel ad '
                    'geçmiyor.',
            karisma='Yasemin adı birden çok Jasminum türü için kullanılır; '
                    'yayınlarda Jasminum sambac gibi başka türler de '
                    '“jasmine” diye geçer. PubMed’de Jasminum officinale '
                    'adıyla çıkan kayıtların bir bölümü “var. '
                    'grandiflorum” içindir; Kew onu ayrı bir tür (Jasminum '
                    'grandiflorum) sayar. Bu kaydın “Bilim ne diyor” '
                    'bölümü yalnız Jasminum officinale adıyla yapılmış '
                    'çalışmaları kullanır; güvenlik notundaki temas '
                    'alerjisi uyarısı ise tür ayırmayan bir kaynağa '
                    'dayanır. Başka bir yasemin türüyle elde edilmiş bulgu '
                    'bu türe aktarılamaz.',
        ),
        kaynak=[
            ['Jasminum officinale L., Plants of the World Online / World '
             'Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/'
             'urn:lsid:ipni.org:names:609672-1'],
            ['M. Kaviani, S. Maghbool, S. Azima ve ark., “Comparison of '
             'the effect of aromatherapy with Jasminum officinale and '
             'Salvia officinale on pain severity and labor outcome in '
             'nulliparous women”, Iranian Journal of Nursing and Midwifery '
             'Research 19(6), 2014, s. 666–672',
             'https://pubmed.ncbi.nlm.nih.gov/25558267/'],
            ['A. H. Atta ve A. Alkofahi, “Anti-nociceptive and '
             'anti-inflammatory effects of some Jordanian medicinal plant '
             'extracts”, Journal of Ethnopharmacology 60(2), 1998, s. '
             '117–124',
             'https://pubmed.ncbi.nlm.nih.gov/9582001/'],
            ['T. Gunasekara, N. Radhika, K. K. Ragunathan ve ark., '
             '“Determination of Antimicrobial Potential of Five Herbs used '
             'in Ayurveda Practices against Candida albicans, Candida '
             'parapsilosis and Methicillin Resistant Staphylococcus '
             'aureus”, Ancient Science of Life 36(4), 2017, s. 187–190',
             'https://pubmed.ncbi.nlm.nih.gov/29269969/'],
            ['M. Thakur, R. Verma, D. Kumar ve ark., “Hypoglycemic and '
             'antioxidant activities of Jasminum officinale L. with '
             'identification and characterization of phytocompounds”, '
             'Heliyon 10(21), 2024, e39165',
             'https://pubmed.ncbi.nlm.nih.gov/39524716/'],
            ['A. C. de Groot ve E. Schmidt, “Essential Oils, Part VI: '
             'Sandalwood Oil, Ylang-Ylang Oil, and Jasmine Absolute”, '
             'Dermatitis 28(1), 2017, s. 14–21 (derleme)',
             'https://pubmed.ncbi.nlm.nih.gov/28002230/'],
        ],
        rel=[],
        etk_en=[
            ['No known drug interaction data',
             'For this species no monograph appears in the EMA table of '
             'herbal medicines or in the TİTCK list of monographs, and a '
             'PubMed search under the species name with the term “drug '
             'interaction” returns no study. So there is no interaction '
             'data to report; this does not mean that there is no '
             'interaction.'],
        ],
        en=dict(
            name='Common jasmine',
            other='Jasmine, common jasmine (English)',
            part='Flower (for its scent); leaf',
            uses=[
                ['Jordan — among the plants used in folk medicine',
                 'The study Atta and Alkofahi published in the Journal of '
                 'Ethnopharmacology in 1998 tests the extracts of 11 '
                 'plants traditionally used in Jordan in models of pain '
                 'and inflammation; jasmine is one of these eleven plants. '
                 'The authors conclude that the findings support the '
                 'traditional use of some of these plants in painful and '
                 'inflammatory conditions. The abstract of the study does '
                 'not separately state for exactly which complaint jasmine '
                 'is used in Jordan.'],
                ['Sri Lanka — the tender leaf in Ayurveda practice',
                 'The Sri Lankan study Gunasekara and colleagues published '
                 'in Ancient Science of Life in 2017 tests five plants '
                 'used in Ayurveda practice against microbes; one of them '
                 'is the tender leaves of jasmine. The ethanolic extract '
                 'of the leaf showed activity in the test tube against a '
                 'resistant bacterium (MRSA). The study records that the '
                 'leaf is used in Ayurveda but does not state for which '
                 'complaint; nor does it show its effect in humans.'],
            ],
            prep='There is no accepted dose: no monograph under the name '
                 'Jasminum appears in the EMA table of herbal medicines or '
                 'in the TİTCK list of monographs. The only use tested in '
                 'humans is by way of scent (aromatherapy); no human study '
                 'of its use by mouth is among the sources read for this '
                 'record.',
            science='Publications on this species of jasmine are few: a '
                    'PubMed search under the species name returns 31 '
                    'records, and most are compound measurements. There is '
                    'one study in humans, and its result is not in '
                    'jasmine’s favour: in the randomized trial Kaviani and '
                    'colleagues published in the Iranian Journal of '
                    'Nursing and Midwifery Research in 2014, 156 women '
                    'giving birth for the first time were divided into '
                    'three groups (common sage scent, jasmine scent and '
                    'distilled water; 52 in each group) and scent was '
                    'applied for 15 minutes. At the thirtieth minute pain '
                    'severity and the duration of the stages of labour '
                    'were found lower **in the common sage (Salvia '
                    'officinalis) group** than in the other groups; at the '
                    '60th minute no difference in pain remained among the '
                    'three groups. So this study does not show that '
                    'jasmine scent reduces labour pain. The study was not '
                    'blinded; the three interventions were allocated to '
                    'separate days. In the study by Atta and Alkofahi '
                    'jasmine extract reduced inflammation in models of '
                    'acute and chronic inflammation in mice and rats; this '
                    'is an animal study. The study Thakur and colleagues '
                    'published in Heliyon in 2024 reports activity in '
                    'test-tube measurements related to sugar metabolism '
                    'and in antioxidant assays for the extract of leaves '
                    'collected in the Indian state of Himachal Pradesh; '
                    'this is a test-tube study only, and it has not been '
                    'tested in animals or in humans.',
            safety='No harm reported from growing it as an ornamental is '
                   'among the sources read for this record. The situation '
                   'is different for its use as a scent: the article by '
                   'Kaviani and colleagues reports that jasmine scent is '
                   'considered **contraindicated in breastfeeding women '
                   'and in people with a history of asthma or respiratory '
                   'allergy**; women with asthma, a history of allergy or '
                   'a cold were not admitted to the study itself either. '
                   'This is a restriction the article reports from another '
                   'source, and that source could not be read for this '
                   'record; the restriction is nevertheless passed on as '
                   'it stands. For the concentrated scent extract applied '
                   'to the skin: the review by de Groot and Schmidt '
                   'published in Dermatitis in 2017 deals with **contact '
                   'allergy and allergic contact dermatitis** to jasmine '
                   'absolute; the abstract of the review does not state '
                   'from which jasmine species the absolute is obtained, '
                   'so the warning is at the level of the product, not of '
                   'the species. People sensitive to fragranced products '
                   'should keep this in mind before applying products '
                   'containing jasmine extract to the skin. For use by '
                   'mouth, since no monograph appears in the EMA table of '
                   'herbal medicines or in the TİTCK list of monographs, '
                   'there is neither a restriction nor a reassurance that '
                   'can be read from a monograph for pregnancy and '
                   'children; it should be known that there are no data on '
                   'extracts prepared from the leaf or flower. The study '
                   'testing scent application in labour found no '
                   'difference between the groups in the babies’ APGAR '
                   'scores. Safety level "medium".',
            fact='According to Kew’s checklist the native range of jasmine '
                 'stretches from Türkiye and Transcaucasia through Iran, '
                 'Afghanistan and the Himalaya to south-central China; so '
                 'this species, known in gardens as an ornamental, is also '
                 'recorded as wild in Türkiye.',
            season='The sources relied on here give no collection calendar '
                   'for Türkiye.',
            habitat='Kew’s World Checklist of Vascular Plants (WCVP) gives '
                    'its native range as Türkiye, Transcaucasia, Iran, '
                    'Afghanistan, Tajikistan, Pakistan, the West and East '
                    'Himalaya, Nepal, Tibet, Bangladesh, Myanmar and '
                    'south-central China; it is also recorded as '
                    'introduced in 16 regions.',
            local='No Turkish local name appears in the sources relied on '
                  'here.',
            confusion='The name jasmine is used for more than one Jasminum '
                      'species; in publications other species such as '
                      'Jasminum sambac also appear as “jasmine”. Some of '
                      'the records that PubMed returns under the name '
                      'Jasminum officinale are for “var. grandiflorum”; '
                      'Kew treats it as a separate species (Jasminum '
                      'grandiflorum). The “What the science says” section '
                      'of this record uses only studies carried out under '
                      'the name Jasminum officinale; the contact allergy '
                      'warning in the safety note, however, rests on a '
                      'source that does not distinguish the species. A '
                      'finding obtained with another jasmine species '
                      'cannot be transferred to this species.',
        ),
    ),

    dict(
        yayin='2026-12-29',
        arsiv=True,
        id='hinttatulasi',
        foto='',
        tr='Hint tatulası',
        la='Datura metel L.',
        taxon='Datura metel',
        fam='Solanaceae (patlıcangiller)',
        diger='Yangjinhua (Çince; kurutulmuş çiçeğin adı), devil’s '
              'trumpet, Indian apple (İngilizce)',
        bolge=['asya', 'kamerika'],
        kat=['zehir', 'sifa'],
        kisim='Çin tıbbında kurutulmuş çiçeği; bitkinin tümü zehirlidir',
        kul=[
            ['Çin — yangjinhua: astım, bronşit ve ağrı',
             'Hint tatulasının kurutulmuş çiçeği Çin tıbbında yangjinhua '
             'adıyla bilinir. Sang ve arkadaşlarının 2023’te BMC '
             'Complementary Medicine and Therapies’te yayımladığı '
             'çalışmaya göre drog ilk kez MS 992 tarihli resmî derleme '
             'Taiping Shenghui Fang’da kaydedilmiştir ve Çin '
             'Farmakopesi’nin 2020 baskısında yer alır. Chan’in 1995 '
             'tarihli yazısına göre yangjinhua bronşiyal astım, kronik '
             'bronşit, ağrılar ve grip belirtileri için kullanılır — ve '
             'Çin bitkisel ilaçlarıyla görülen ciddi antikolinerjik '
             'zehirlenmelerin büyük çoğunluğu büyük olasılıkla bu drogla '
             'ilişkilidir.'],
            ['Çin — uyuşturma ve cilt hastalığı',
             'Sang ve arkadaşlarına göre bitki Çin tıbbında en az bin '
             'yıldır hastaları uyuşturmak için kullanılmıştır; 1970’ten '
             'sonra alkaloitlerinden enjeksiyonlar yapılmış ve bunlar '
             'genel anestezide yaygın biçimde kullanılmıştır. Cilt '
             'hastalığındaki etkisi 1909 tarihli bir tıp kitabında anılır; '
             '1980–1988 arasında enjeksiyon biçimi sedef hastalığında '
             'uygulanmıştır. Bu kullanımın insanda nasıl sınandığı “Bilim '
             'ne diyor” bölümünde.'],
        ],
        haz='Hazırlanması ve kullanılması önerilmez; bu sayfa bilerek '
            'tarif vermiyor. Sang ve arkadaşlarına göre bitkinin alkaloit '
            'içeriği %0,43’e kadar çıkar ve başlıca alkaloitleri atropin '
            'ile skopolamindir; bu maddelerin miktarı bitkiden bitkiye '
            'değiştiği için evde “az miktar” diye güvenli bir aralık '
            'yoktur. Aynı çalışma kısıtın kendi ülkesindeki tarihini de '
            'verir: Çin’de 1980–1988 arasında sedef hastalığında '
            'enjeksiyon olarak kullanılmış, **1988’in sonunda hükümetçe '
            'zehirli ilaç sayılarak sınırlandırılmış**, farmakope '
            'ölçünleri geliştikçe denetimli kullanımı yeniden başlamıştır. '
            'EMA’nın bitkisel ilaç tablosunda ve TİTCK’in monograf '
            'listesinde Datura adıyla bir monograf geçmiyor.',
        bilim='Hint tatulasının insanda sınandığı alan sedef hastalığıdır '
              've kanıt zayıftır. Sang ve arkadaşlarının 2023 tarihli '
              'meta-analizi dokuz çalışmayı ve 1.778 hastayı bir araya '
              'getirir; bunlar **olgu serileri ve tek kollu '
              'çalışmalardır**, yani karşılaştırma grubu yoktur. Damar '
              'yoluyla verilen özütlerde tam iyileşme oranı 0,48 (%95 '
              'güven aralığı 0,33–0,62), ağızdan verilenlerde 0,42 '
              '(0,17–0,68) bulunmuştur; daha geniş bir ölçüt olan “etkili” '
              'sayılma oranı sırasıyla 0,91 ve 0,94’tür. Yazarların kendi '
              'sonucu, bulgunun büyük olasılıkla seçim ve yayın '
              'yanlılığından etkilendiği ve daha nitelikli klinik '
              'çalışmaların gerektiğidir. Yan etki sayısını yalnız üç '
              'çalışma bildirmiştir ve oranlar birbirinden çok farklıdır: '
              '%74,57, %6,9 ve %0. Meta-analiz bu etkileri genel '
              'anesteziye bağlı etkiler olarak anar — göz bebeklerinde '
              'genişleme, bulanık görme ve huzursuzluk — ve bazı '
              'çalışmalarda kalp hızında, tansiyonda ve vücut ısısında '
              'birkaç saat içinde kendiliğinden düzelen artışlar '
              'görüldüğünü ekler. Bu çalışmalarda kullanılan şey hastanede '
              'hekim eliyle verilen özütlerdir; bitkinin kendisi değil. '
              'Alam ve arkadaşlarının 2021’de Current Pharmaceutical '
              'Design’da yayımlanan derlemesi bitkide tropan alkaloitleri, '
              'flavonoitler ve vitanolitler bulunduğunu, bildirilen '
              'etkilerin klinik kullanıma temel olabilmesi için ileri '
              'çalışmaların gerektiğini yazar (özetine göre). Zehirliliği '
              'ise iyi belgelenmiştir: Oshiro ve arkadaşlarının 2008’de '
              'bildirdiği olguda Okinawa’da bir çift, Hint tatulası '
              'anacına aşılanmış patlıcandan yapılan yemeği yedikten üç '
              'saat sonra acil servise başvurmuş, yemekten artanlarda ve '
              'hastaların kanında skopolamin ve atropin saptanmıştır.',
        kanit='sinirli',
        guv='yuksek',
        guvNot='⚠️ **Bitkinin tümü zehirlidir; hiçbir biçimde yenmemeli, '
               'içilmemeli, tütsü ya da sigara olarak kullanılmamalıdır.** '
               'Atropin ve skopolamin taşır. Oshiro ve arkadaşlarının '
               'bildirdiği olguda belirtiler sendeleme, konuşmanın '
               'bozulması, göz bebeklerinin genişlemesi ve uyuklamaydı; '
               'hastalar yemekten üç saat sonra acil servise başvurdu. '
               'Chan’in yazısına göre Çin bitkisel ilaçlarıyla görülen '
               'ciddi antikolinerjik zehirlenmelerin büyük çoğunluğu büyük '
               'olasılıkla bu bitkinin kurutulmuş çiçeğiyle (yangjinhua) '
               'ilişkilidir; **içeriği belirsiz Çin bitkisel karışımları** '
               'bu yüzden ayrıca risk taşır. Gebelikte, emzirmede ve '
               'çocuklarda kesinlikle kullanılmaz; süs bitkisi olarak '
               'yetiştirildiği bahçelerde çocukların çiçek ve tohuma '
               'ulaşamaması gerekir. Okinawa olgusu ayrıca şunu gösterir: '
               'bu bitkiye aşılanmış sebze de zehirleyebilir. Zehirlenme '
               'şüphesinde 114 (Ulusal Zehir Danışma Merkezi) ya da 112 '
               'hemen aranmalıdır. Güvenlik düzeyi "yüksek".',
        etk=[
            ['Atropin, skopolamin ve benzer etkili ilaçlar',
             'Bu tür için EMA’nın bitkisel ilaç tablosunda ve TİTCK’in '
             'monograf listesinde monograf geçmiyor; PubMed’de tür adı ve '
             '“drug interaction” terimiyle yapılan taramada da çalışma '
             'çıkmıyor. Bitki atropin ve skopolamin taşıdığı için, bu '
             'maddeleri ya da benzer (antikolinerjik) etkili ilaçları '
             'kullananlarda etkinin üst üste binmesi beklenir. Bu, '
             'ölçülmüş bir etkileşime değil, bitkinin bileşimine dayanan '
             'bir ihtiyat notudur.'],
        ],
        ilginc='Kew’in listesine göre türün doğal yayılışı yalnız '
               'Meksika’dır; Hindistan ve Çin dahil 135 bölgede sonradan '
               'getirilmiş olarak kayıtlıdır. Oysa bitki Çin tıbbında bin '
               'yılı aşkın süredir kayıtlıdır. Geeta ve Gharaibeh’in '
               '2007’de Journal of Biosciences’ta yayımladığı çalışma bu '
               'çelişkiyi ele alır: eski Arapça ve Hint metinlerine ve '
               'Güney Hindistan’daki ikonografik betimlemelere dayanarak '
               'en az bir Datura türünün, Datura metel’in, Kolomb’dan önce '
               'Eski Dünya’da bulunduğunu savunur ve en akla yakın '
               'açıklamanın, bitkinin büyük olasılıkla MS birinci '
               'binyılda, tatlı patates örneğindeki gibi insan eliyle '
               'taşınması olduğunu yazar.',
        ek=dict(
            mevsim='Toplanmamalıdır.',
            yetisme='Kew’in dünya damarlı bitkiler listesi (WCVP) doğal '
                    'yayılışını Meksika’nın orta, güneydoğu ve güneybatı '
                    'kesimleri olarak verir; Türkiye dahil 135 bölgede '
                    'sonradan getirilmiş olarak kayıtlıdır.',
            yoresel='Dayanak alınan kaynaklarda Türkçe bir yöresel ad '
                    'geçmiyor.',
            karisma='Tatula (Datura stramonium) aynı cinstendir ve o da '
                    'zehirlidir; iki tür ayrı kayıtlardır. Kırmızı melek '
                    'borazanı (Brugmansia sanguinea) yakın bir cinstendir. '
                    'Hiçbiri güvenli bir seçenek değildir.',
        ),
        kaynak=[
            ['Datura metel L., Plants of the World Online / World '
             'Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/'
             'urn:lsid:ipni.org:names:314739-2'],
            ['X. Sang, H. Bi, X. Si ve ark., “Efficacy of extracts from '
             'Datura Metel L. for Psoriasis: a meta-analysis of case '
             'series and single-arm studies”, BMC Complementary Medicine '
             'and Therapies 23(1), 2023, 320',
             'https://pubmed.ncbi.nlm.nih.gov/37710189/'],
            ['R. Geeta ve W. Gharaibeh, “Historical evidence for a '
             'pre-Columbian presence of Datura in the Old World and '
             'implications for a first millennium transfer from the New '
             'World”, Journal of Biosciences 32(7), 2007, s. 1227–1244',
             'https://pubmed.ncbi.nlm.nih.gov/18202447/'],
            ['T. Y. Chan, “Anticholinergic poisoning due to Chinese herbal '
             'medicines”, Veterinary and Human Toxicology 37(2), 1995, s. '
             '156–157',
             'https://pubmed.ncbi.nlm.nih.gov/7631497/'],
            ['N. Oshiro, K. Kuniyoshi, A. Nakamura ve ark., “A case of '
             'food poisoning due to ingestion of eggplant, Solanum '
             'melongena, grafted on Devil’s trumpet, Datura metel”, '
             'Shokuhin Eiseigaku Zasshi 49(5), 2008, s. 376–379 (Japonca; '
             'İngilizce özet)',
             'https://pubmed.ncbi.nlm.nih.gov/19029791/'],
            ['W. Alam, H. Khan, S. A. Khan ve ark., “Datura metel: A '
             'Review on Chemical Constituents, Traditional Uses and '
             'Pharmacological Activities”, Current Pharmaceutical Design '
             '27(22), 2021, s. 2545–2557 (derleme)',
             'https://pubmed.ncbi.nlm.nih.gov/32427078/'],
        ],
        rel=['tatula', 'kirmizimelekborazani', 'banotu', 'guzelavratotu'],
        etk_en=[
            ['Atropine, scopolamine and medicines with a similar effect',
             'For this species no monograph appears in the EMA table of '
             'herbal medicines or in the TİTCK list of monographs, and a '
             'PubMed search under the species name with the term “drug '
             'interaction” returns no study. Because the plant carries '
             'atropine and scopolamine, the effect is expected to add up '
             'in people using these substances or medicines with a similar '
             '(anticholinergic) effect. This is a precautionary note based '
             'on the composition of the plant, not on a measured '
             'interaction.'],
        ],
        en=dict(
            name='Devil’s trumpet',
            other='Yangjinhua (Chinese; the name of the dried flower), '
                  'devil’s trumpet, Indian apple (English)',
            part='In Chinese medicine the dried flower; the whole plant is '
                 'poisonous',
            uses=[
                ['China — yangjinhua: asthma, bronchitis and pain',
                 'The dried flower of the devil’s trumpet is known in '
                 'Chinese medicine as yangjinhua. According to the study '
                 'Sang and colleagues published in BMC Complementary '
                 'Medicine and Therapies in 2023, the drug was first '
                 'recorded in the official compilation Taiping Shenghui '
                 'Fang of AD 992 and is included in the 2020 edition of '
                 'the Chinese Pharmacopoeia. According to Chan’s 1995 '
                 'article, yangjinhua is used for bronchial asthma, '
                 'chronic bronchitis, pains and flu symptoms — and the '
                 'great majority of the serious anticholinergic poisonings '
                 'seen with Chinese herbal medicines are probably related '
                 'to this drug.'],
                ['China — anaesthesia and skin disease',
                 'According to Sang and colleagues the plant has been used '
                 'in Chinese medicine to anaesthetize patients for at '
                 'least a thousand years; after 1970 injections were made '
                 'from its alkaloids and these were widely used in general '
                 'anaesthesia. Its effect in skin disease is mentioned in '
                 'a medical book of 1909; between 1980 and 1988 the '
                 'injection form was applied in psoriasis. How this use '
                 'has been tested in humans is in the “What the science '
                 'says” section.'],
            ],
            prep='Its preparation and use are not recommended; this page '
                 'deliberately gives no recipe. According to Sang and '
                 'colleagues the alkaloid content of the plant reaches up '
                 'to 0.43% and its main alkaloids are atropine and '
                 'scopolamine; because the amount of these substances '
                 'varies from plant to plant there is no safe range of “a '
                 'small amount” at home. The same study also gives the '
                 'history of the restriction in its own country: in China '
                 'it was used as an injection in psoriasis between 1980 '
                 'and 1988, **at the end of 1988 it was limited by the '
                 'government as a toxic drug**, and as the pharmacopoeial '
                 'standards developed its controlled use began again. No '
                 'monograph under the name Datura appears in the EMA table '
                 'of herbal medicines or in the TİTCK list of monographs.',
            science='The area in which the devil’s trumpet has been tested '
                    'in humans is psoriasis, and the evidence is weak. The '
                    '2023 meta-analysis by Sang and colleagues brings '
                    'together nine studies and 1,778 patients; these are '
                    '**case series and single-arm studies**, that is, '
                    'there is no comparison group. The complete cure rate '
                    'was found to be 0.48 (95% confidence interval '
                    '0.33–0.62) with extracts given intravenously and 0.42 '
                    '(0.17–0.68) with those given by mouth; the rate '
                    'counted as “effective”, a broader criterion, is 0.91 '
                    'and 0.94 respectively. The authors’ own conclusion is '
                    'that the finding is likely affected by selection and '
                    'publication bias and that more high-quality clinical '
                    'studies are needed. Only three studies reported the '
                    'number of adverse events, and the rates differ '
                    'widely: 74.57%, 6.9% and 0%. The meta-analysis '
                    'describes these as effects of general anaesthesia — '
                    'dilated pupils, blurred vision and restlessness — and '
                    'adds that in some studies increases in heart rate, '
                    'blood pressure and body temperature were seen that '
                    'resolved on their own within a few hours. What was '
                    'used in these studies was extracts given in hospital '
                    'by a physician; not the plant itself. The review by '
                    'Alam and colleagues published in Current '
                    'Pharmaceutical Design in 2021 writes that the plant '
                    'contains tropane alkaloids, flavonoids and '
                    'withanolides, and that further studies are required '
                    'before the reported effects can serve as a basis for '
                    'clinical use (according to its abstract). Its '
                    'toxicity, on the other hand, is well documented: in '
                    'the case Oshiro and colleagues reported in 2008, a '
                    'couple in Okinawa visited the emergency room three '
                    'hours after eating a dish made with eggplant grafted '
                    'onto devil’s trumpet rootstock, and scopolamine and '
                    'atropine were detected in the leftovers of the dish '
                    'and in the patients’ blood.',
            safety='⚠️ **The whole plant is poisonous; it must not be '
                   'eaten, drunk, or used as incense or smoked in any '
                   'form.** It carries atropine and scopolamine. In the '
                   'case reported by Oshiro and colleagues the symptoms '
                   'were staggering, slurred speech, dilated pupils and '
                   'drowsiness; the patients visited the emergency room '
                   'three hours after the meal. According to Chan’s '
                   'article the great majority of the serious '
                   'anticholinergic poisonings seen with Chinese herbal '
                   'medicines are probably related to the dried flower of '
                   'this plant (yangjinhua); **Chinese herbal mixtures of '
                   'uncertain content** therefore carry a separate risk. '
                   'It is never used in pregnancy, while breastfeeding or '
                   'in children; in gardens where it is grown as an '
                   'ornamental, children must not be able to reach the '
                   'flowers and seeds. The Okinawa case also shows this: a '
                   'vegetable grafted onto this plant can poison as well. '
                   'If poisoning is suspected, call 114 (the Turkish '
                   'National Poison Advice Centre) or 112 at once. Safety '
                   'level "high".',
            fact='According to Kew’s checklist the native range of the '
                 'species is Mexico alone; it is recorded as introduced in '
                 '135 regions, including India and China. Yet the plant '
                 'has been on record in Chinese medicine for more than a '
                 'thousand years. The study Geeta and Gharaibeh published '
                 'in the Journal of Biosciences in 2007 addresses this '
                 'contradiction: on the basis of old Arabic and Indic '
                 'texts and iconographic representations in southern India '
                 'it argues that at least one species of Datura, Datura '
                 'metel, was present in the Old World before Columbus, and '
                 'writes that the most plausible explanation is that the '
                 'plant was transported by human hands, as in the case of '
                 'the sweet potato, probably in the first millennium AD.',
            season='It should not be collected.',
            habitat='Kew’s World Checklist of Vascular Plants (WCVP) gives '
                    'its native range as the central, south-eastern and '
                    'south-western parts of Mexico; it is recorded as '
                    'introduced in 135 regions, including Türkiye.',
            local='No Turkish local name appears in the sources relied on '
                  'here.',
            confusion='The thorn apple (Datura stramonium) is in the same '
                      'genus and is also poisonous; the two species are '
                      'separate records. The red angel’s trumpet '
                      '(Brugmansia sanguinea) belongs to a closely related '
                      'genus. None of them is a safe alternative.',
        ),
    ),

    dict(
        yayin='2026-12-29',
        arsiv=True,
        id='dari',
        foto='',
        tr='Darı',
        la='Panicum miliaceum L.',
        taxon='Panicum miliaceum',
        fam='Poaceae (buğdaygiller)',
        diger='Proso millet, common millet (İngilizce)',
        bolge=['asya'],
        kat=['besin'],
        kisim='Tanesi',
        kul=[
            ['Çin — Cishan’ın depolama çukurları',
             'Lu ve arkadaşlarının 2009’da PNAS’ta yayımladığı çalışma, '
             'Kuzey Çin’deki Neolitik Cishan yerleşiminin depolama '
             'çukurlarında yalnız bu türe ait olabilecek kavuz fitolitleri '
             've biyomoleküller bulduğunu bildirir; çukurlar günümüzden '
             'yaklaşık 10.300–8.700 yıl öncesine tarihlenir. Aynı '
             'çalışmaya göre çukurlarda ancak 8.700 yıl öncesinden sonra '
             'az miktarda Setaria italica (İngilizce foxtail millet) '
             'görülmeye başlar. Yazarlar darıyı Doğu Asya’nın en eski kuru '
             'tarım ürünü sayar ve bunu büyük olasılıkla kuraklığa '
             'dayanıklılığına bağlar.'],
            ['Amerika Birleşik Devletleri — kuş yemi ve besi yemi',
             'Habiyaremye ve arkadaşlarının 2016’da Frontiers in Plant '
             'Science’ta yayımladığı derlemeye göre ABD’de darı ürününün '
             'çoğu kuş yemi olarak ve sığır besi rasyonlarında kullanılır. '
             'Derleme darıyı 60–100 günlük yetişme süresi olan bir sıcak '
             'mevsim otu olarak tanıtır ve kuraklığa ve sıcağa '
             'dayanıklılığını öne çıkarır.'],
            ['Afrika ve Asya — fermente içecek',
             'Aynı derlemeye göre darı, damıtık içkilerde ve biralarda '
             'hammadde olabilir ve Afrika ile Asya’da fermente içecek '
             'yapımında kullanılır. Derleme darıların Afrika ve Asya '
             'ülkeleri için başlıca enerji ve protein kaynaklarından biri '
             'olduğunu da yazar; bu ikinci cümle tek bir türü değil, '
             'darıların genelini anlatır.'],
        ],
        haz='Darı bir tahıldır; tanesi pişirilerek yenir. Habiyaremye ve '
            'arkadaşlarının derlemesine göre darılar glüten içermez, bu '
            'yüzden darı unu kabaran ekmek yapımında tek başına '
            'kullanılamaz. Tıbbi bir kullanım ve doz söz konusu değildir: '
            'EMA’nın bitkisel ilaç tablosunda ve TİTCK’in monograf '
            'listesinde Panicum adıyla bir monograf geçmiyor.',
        bilim='Darı üzerine insan çalışması azdır. PubMed’de tür adı ve '
              'randomize kontrollü çalışma süzgeciyle yapılan taramada tek '
              'bir çalışma çıkıyor: McSweeney ve arkadaşları 2017’de '
              'International Journal of Food Sciences and Nutrition’da, 12 '
              'sağlıklı erkekte kabuğu soyulmuş darıdan yapılan dört '
              'ürünün (bisküvi, kuskus, lapa ve ekstrüde çerez) yemek '
              'sonrası kan şekerine etkisini aynı ürünlerin mısırdan '
              'yapılmışlarıyla karşılaştırmıştır. Çalışmanın özetine göre '
              'darı ürünleri bütün olarak mısır ürünlerinden farklı '
              'bulunmuş, ama **tek tek ürünlerde kan şekeri yanıtı anlamlı '
              'biçimde daha düşük çıkmamıştır**; yazarların sonucu, '
              'yanıtın tahılın türüne değil ürünün yapısına bağlı '
              'olduğudur. Yani “darı kan şekerini daha az yükseltir” '
              'genellemesini bu çalışma desteklemez. Habiyaremye ve '
              'arkadaşlarının derlemesi darıların genelini mineral, lif ve '
              'protein bakımından zengin sayar; aynı derlemenin besin '
              'tablosu bu tür için 100 gramda 12,5 g protein, 14,2 g lif '
              've 10 mg demir verir. Bunlar besin bileşimi bilgisidir, bir '
              'sağlık etkisi kanıtı değil.',
        kanit='sinirli',
        guv='dusuk',
        guvNot='Darı yaygın bir tahıldır; pişirilerek yenmesine ilişkin '
               'bir zarar bildirimi bu kayıt için okunan kaynaklarda '
               'yoktur. Habiyaremye ve arkadaşlarının derlemesi darıları '
               'glütensiz sayar; ancak **çölyak hastaları** için önemli '
               'olan, ürünün işlenirken başka tahıllarla karışıp '
               'karışmadığıdır ve bu kaynaklar o konuyu ele almaz — '
               'paketli üründe etiket okunmalıdır. Şeker hastaları için: '
               'McSweeney ve arkadaşlarının çalışmasında darı ürünlerinin '
               'kan şekeri yanıtı mısır ürünlerinden anlamlı biçimde düşük '
               'çıkmamıştır; darı “şekeri yükseltmeyen tahıl” diye '
               'görülmemelidir. Gebelik, emzirme ve çocuklar için besin '
               'olarak özel bir kısıtlama bu kaynaklarda yoktur.',
        ilginc='Darının kökeni iki tür kaynakta iki ayrı yere düşer. '
               'Kew’in listesi doğal yayılışını Hint alt kıtası ve Myanmar '
               'olarak verir; arkeolojik kayıt ise en eski evcilleştirmeyi '
               'Kuzey Çin’e yerleştirir. Habiyaremye ve arkadaşlarının '
               'aktardığı genetik çalışmaya göre bugünkü darılar bir doğu '
               've bir batı kümesine ayrılır; batı kümesi Ukrayna, '
               'Kafkasya ve Orta Asya örneklerini içerir ve bitkinin '
               'Avrasya bozkırı boyunca izlediği yolu gösterir.',
        ek=dict(
            mevsim='Habiyaremye ve arkadaşlarına göre sıcak mevsimde '
                   'yetişir ve ekimden hasada 60–100 gün geçer; dayanak '
                   'alınan kaynaklarda Türkiye için bir takvim yoktur.',
            yetisme='Kew’in dünya damarlı bitkiler listesi (WCVP) doğal '
                    'yayılışını Hindistan, Pakistan, Nepal, Bangladeş, Sri '
                    'Lanka, Maldivler, Myanmar ile Batı ve Doğu Himalaya '
                    'olarak verir; Türkiye dahil 163 bölgede sonradan '
                    'getirilmiş olarak kayıtlıdır.',
            yoresel='Dayanak alınan kaynaklarda Türkçe bir yöresel ad '
                    'geçmiyor.',
            karisma='“Darı” adı Türkçede birden çok tahıl için kullanılır. '
                    'Setaria italica (İngilizce foxtail millet) ve süpürge '
                    'darısı (Sorghum bicolor) ayrı cinslerdendir; bir darı '
                    'türüyle yapılmış çalışma ötekine aktarılamaz.',
        ),
        kaynak=[
            ['Panicum miliaceum L., Plants of the World Online / World '
             'Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/'
             'urn:lsid:ipni.org:names:412217-1'],
            ['H. Lu, J. Zhang, K. B. Liu ve ark., “Earliest domestication '
             'of common millet (Panicum miliaceum) in East Asia extended '
             'to 10,000 years ago”, Proceedings of the National Academy of '
             'Sciences of the USA 106(18), 2009, s. 7367–7372',
             'https://pubmed.ncbi.nlm.nih.gov/19383791/'],
            ['C. Habiyaremye, J. B. Matanguihan, J. D’Alpoim Guedes ve '
             'ark., “Proso Millet (Panicum miliaceum L.) and Its Potential '
             'for Cultivation in the Pacific Northwest, U.S.: A Review”, '
             'Frontiers in Plant Science 7, 2016, 1961 (derleme)',
             'https://pubmed.ncbi.nlm.nih.gov/28119699/'],
            ['M. B. McSweeney, A. Ferenc, K. Smolkova ve ark., “Glycaemic '
             'response of proso millet-based (Panicum miliaceum) '
             'products”, International Journal of Food Sciences and '
             'Nutrition 68(7), 2017, s. 873–880',
             'https://pubmed.ncbi.nlm.nih.gov/28292202/'],
        ],
        rel=['supurgedarisi'],
        en=dict(
            name='Proso millet',
            other='Proso millet, common millet (English)',
            part='Grain',
            uses=[
                ['China — the storage pits of Cishan',
                 'The study Lu and colleagues published in PNAS in 2009 '
                 'reports finding, in the storage pits of the Neolithic '
                 'Cishan site in northern China, husk phytoliths and '
                 'biomolecules that can belong only to this species; the '
                 'pits are dated to approximately 10,300–8,700 years '
                 'before present. According to the same study a small '
                 'quantity of foxtail millet (Setaria italica) begins to '
                 'appear in the pits only after 8,700 years before '
                 'present. The authors regard proso millet as the earliest '
                 'dry farming crop in East Asia and attribute this '
                 'probably to its resistance to drought.'],
                ['United States — bird feed and cattle feed',
                 'According to the review Habiyaremye and colleagues '
                 'published in Frontiers in Plant Science in 2016, in the '
                 'United States most of the proso millet crop is used as '
                 'bird feed and in cattle-fattening rations. The review '
                 'presents proso millet as a warm-season grass with a '
                 'growing season of 60–100 days and highlights its '
                 'tolerance of drought and heat.'],
                ['Africa and Asia — fermented beverages',
                 'According to the same review proso millet can be a '
                 'substrate in distilled liquors and beers and is used to '
                 'make fermented beverages in Africa and Asia. The review '
                 'also writes that millets are a major source of energy '
                 'and protein for African and Asian countries; this second '
                 'sentence describes millets in general, not a single '
                 'species.'],
            ],
            prep='Proso millet is a cereal; its grain is eaten cooked. '
                 'According to the review by Habiyaremye and colleagues '
                 'millets contain no gluten, and for that reason millet '
                 'flour cannot be used on its own for making raised bread. '
                 'There is no medicinal use or dose in question: no '
                 'monograph under the name Panicum appears in the EMA '
                 'table of herbal medicines or in the TİTCK list of '
                 'monographs.',
            science='There are few human studies of proso millet. A PubMed '
                    'search under the species name with the randomized '
                    'controlled trial filter returns a single study: in '
                    'the International Journal of Food Sciences and '
                    'Nutrition in 2017, McSweeney and colleagues compared, '
                    'in 12 healthy men, the effect on blood glucose after '
                    'eating of four products made from decorticated proso '
                    'millet (biscuit, couscous, porridge and an extruded '
                    'snack) with the same products made from corn. '
                    'According to the abstract of the study the proso '
                    'millet products as a whole were found different from '
                    'the corn products, but **in the individual products '
                    'the blood glucose response did not come out '
                    'significantly lower**; the authors’ conclusion is '
                    'that the response depends not on the type of grain '
                    'but on the structure of the product. So this study '
                    'does not support the generalization that “millet '
                    'raises blood glucose less”. The review by Habiyaremye '
                    'and colleagues counts millets in general as rich in '
                    'minerals, fibre and protein; the nutrient table of '
                    'the same review gives, for this species, 12.5 g of '
                    'protein, 14.2 g of fibre and 10 mg of iron per 100 g. '
                    'This is information on nutrient composition, not '
                    'evidence of a health effect.',
            safety='Proso millet is a common cereal; no report of harm '
                   'from eating it cooked is among the sources read for '
                   'this record. The review by Habiyaremye and colleagues '
                   'counts millets as gluten-free; but what matters for '
                   '**people with coeliac disease** is whether the product '
                   'has been mixed with other cereals during processing, '
                   'and these sources do not deal with that question — on '
                   'a packaged product the label should be read. For '
                   'people with diabetes: in the study by McSweeney and '
                   'colleagues the blood glucose response of the proso '
                   'millet products did not come out significantly lower '
                   'than that of the corn products; millet should not be '
                   'seen as “the cereal that does not raise blood sugar”. '
                   'For pregnancy, breastfeeding and children there is no '
                   'special restriction as a food in these sources.',
            fact='The origin of proso millet falls in two different places '
                 'in two kinds of source. Kew’s checklist gives its native '
                 'range as the Indian subcontinent and Myanmar; the '
                 'archaeological record, however, places the earliest '
                 'domestication in northern China. According to the '
                 'genetic study reported by Habiyaremye and colleagues, '
                 'today’s proso millets divide into an eastern and a '
                 'western cluster; the western cluster includes samples '
                 'from Ukraine, the Caucasus and Central Asia and shows '
                 'the route the plant followed across the Eurasian steppe.',
            season='According to Habiyaremye and colleagues it grows in '
                   'the warm season and 60–100 days pass from sowing to '
                   'harvest; the sources relied on here give no calendar '
                   'for Türkiye.',
            habitat='Kew’s World Checklist of Vascular Plants (WCVP) gives '
                    'its native range as India, Pakistan, Nepal, '
                    'Bangladesh, Sri Lanka, the Maldives, Myanmar and the '
                    'West and East Himalaya; it is recorded as introduced '
                    'in 163 regions, including Türkiye.',
            local='No Turkish local name appears in the sources relied on '
                  'here.',
            confusion='In Turkish the name “darı” is used for more than '
                      'one cereal. Foxtail millet (Setaria italica) and '
                      'sorghum (Sorghum bicolor) belong to separate '
                      'genera; a study carried out with one millet species '
                      'cannot be transferred to another.',
        ),
    ),

]
