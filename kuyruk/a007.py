# Parti 007 (26 Kasım 2026): And kökenli sekiz bitki.
#
# Bu partide dört kayıtta EMA cins düzeyinde eşleşme verdi ve DÖRDÜ DE
# BAŞKA TÜRE aitti — monografın kendi başlığı okunarak kapatıldı:
#   patates/domates : Solani dulcamarae stipites  -> Solanum dulcamara
#                     (sitede ayrı kayıt: yabanyasemini)
#   bal kabağı      : Cucurbitae semen            -> Cucurbita pepo
#                     (sitede ayrı kayıt: kabakcekirdegi)
#   lima fasulyesi  : Phaseoli fructus sine semine-> Phaseolus vulgaris
#                     (sitede ayrı kayıt: fasulye)
#   rocoto          : Capsici fructus             -> C. annuum var. minimum
#                     ve C. frutescens'in küçük meyveli çeşitleri
#                     (sitede ayrı kayıt: acibiber)
# Sekiz kaydın hiçbirinde EMA ya da TİTCK monografı yoktur.
#
# POWO künyeleri tür sayfasına bağlanıyor; IPNI kimlikleri Kew WCVP yerel
# kopyasının `scientificnameid` sütunundan alındı (ipni:NNNNNN-N).
Q = [
    dict(
        yayin='2026-11-27',
        arsiv=True,
        id='patates',
        tr='Patates',
        la='Solanum tuberosum L.',
        taxon='Solanum tuberosum',
        fam='Solanaceae (patlıcangiller)',
        diger='Türkçede patates; yöresel olarak kumpir ve yer elması da '
              'denir. İngilizce potato, İspanyolca patata, Keçuva dilinde '
              'papa. Ne Avrupa İlaç Ajansı’nın ne de TİTCK’in bu tür için '
              'monografı vardır. EMA’nın *Solanum* cinsindeki tek monografı '
              '**Solanum dulcamara** gövdesine aittir — bu sitede ayrı bir '
              'kayıt olan yaban yasemini — ve patatese uygulanmaz.',
        bolge=['and'],
        kat=['besin'],
        kisim='Yumru',
        kul=[
            ['And’lar — chuño: donla kurutulan patates',
             'Economic Botany’de 2010’da yayımlanan alan çalışması, '
             'orta ve güney Peru ile Bolivya’nın yüksek And’larında '
             'patatesin donla kurutularak chuño’ya çevrildiğini yazar. '
             'İşlem 3.600–4.300 m arasında yapılıyor; güneşli gündüzlerle '
             'donan geceler hücre duvarlarını parçalıyor. Yazarlar '
             '"chuño tarihsel olarak 3.800 m üstünde insan yaşamını '
             'olanaklı kıldı" diyor. Aynı çalışma, yüksek glikoalkaloitli '
             '**acı** patates türlerinin taze yenmeye uygun olmadığını ve '
             'neredeyse yalnızca bu yolla kullanıldığını kaydeder. Beyaz '
             'chuño (tunta) üretimindeki uzun suda bekletmenin '
             'glikoalkaloitleri kısmen suya yıkadığı sık tekrarlanır, ama '
             '**bu kayıt için bir ölçüm olarak doğrulanamadı.** 2026’da '
             'Foods dergisinde yayımlanan chuño çalışması glikoalkaloit '
             'ölçmez: ölçtüğü şey nişastadır (amiloz, viskoamilografi, '
             'SEM, FT-IR, XRD) ve metninde "solanin" ile "chakonin" '
             'sözcükleri hiç geçmez. O çalışma yıkanmayı yalnızca '
             'Giriş’indeki tek bir cümlede anar, kaynak olarak '
             '**de Haan ve arkadaşlarını** gösterir ve cümleyi *acı ve '
             'yarı-evcil* türlere bağlar (*S. ajanhuiri*, '
             '*S. juzepczukii*, *S. curtilobum*) — bu ise bir '
             '*S. tuberosum* kaydıdır. de Haan ve arkadaşlarının kendi '
             'ölçtüğü şey de mineral içeriğiydi. Yani bu türde yıkanmayı '
             'gösteren bir glikoalkaloit ölçümü iki belgenin ikisinde de '
             'yoktur.'],
            ['Dünya geneli — temel gıda',
             'FAO’nun Uluslararası Patates Yılı yayını, orta boy bir '
             'patatesin yüksek potasyum ve yetişkinin günlük C vitamini '
             'gereksiniminin yaklaşık yarısını sağladığını yazar. Aynı '
             'yayın chuño’yu İnka devlet ambarlarının temel gıdalarından '
             'biri olarak anar.'],
        ],
        haz='Patates bir besindir; resmî bir monografta kabul edilmiş '
            '"şifa dozu" yoktur ve bu sayfa bir kullanım ölçüsü vermez. '
            'Almanya Federal Risk Değerlendirme Enstitüsü’nün (BfR) '
            'tüketici önerileri şunlar: **yeşil kısımlar ve "gözler" '
            'bolca kesilip atılır**, acı tadan yemek yenmez, patates '
            'serin, karanlık ve kuru yerde saklanır, **haşlama suyu '
            'yeniden kullanılmaz** (glikoalkaloitlerin bir kısmı suya '
            'geçer) ve küçük çocuklara yalnızca soyulmuş patates verilir. '
            'Yeşil ya da aşırı filizlenmiş yumru ve kabuk atıştırmalığı '
            'tüketilmez.',
        bilim='Patatesin bilimsel dosyası etkililik değil **güvenlik** '
              'dosyasıdır. Avrupa Gıda Güvenliği Otoritesi (EFSA) 2020’de '
              'patates glikoalkaloitleri (α-solanin ve α-chakonin) için '
              'resmî bir risk değerlendirmesi yayımladı. İnsanda akut '
              'etkiler bulantı, kusma ve ishaldir; EFSA bunlar için '
              '**kilogram başına günde 1 mg toplam glikoalkaloit** '
              'düzeyini en düşük gözlenen etkili düzey (LOAEL) olarak '
              'aldı. **EFSA için** sağlık temelli bir kılavuz değer '
              'belirlenemedi; bu bütün kurumlar için geçerli değildir — '
              'kaydın dayandığı BfR kendi **NOAEL**’ini (istenmeyen etki '
              'gözlenmeyen en yüksek düzey) **kilogram başına günde '
              '0,5 mg** olarak türetmiş ve sofra patatesinde 100 mg/kg '
              'önerisini bu NOAEL’in aşılmaması gerekçesine bağlamıştır; '
              'aynı belge bu önerilerin "eldeki eksik veri karşısında '
              'geçici sayılması gerektiğini" de yazar. '
              '**İnsanda tekrarlı ya da uzun süreli alımın bir sağlık '
              'sorunuyla ilişkilendirildiğine dair kanıt bulunamadı.** '
              'EFSA küçük yaş gruplarında, özellikle yüksek alım '
              'yüzdeliklerinde bir sağlık kaygısı saptadı. '
              'Yaygın kabul edilen güvenlik sınırı **soyulmamış ve çiğ** '
              'patateste kilogram başına 200 mg’dır, ama bu tavanın '
              'kendisi tartışmalıdır: kaydın dayandığı BfR, tüketime '
              'sunulan patateslerin glikoalkaloit içeriğinin **100 mg/kg’ın '
              'altında** olmasını öneriyor ve Macaristan bütün çiğ '
              'soyulmamış patates için 100 mg/kg’lık yasal bir üst sınır '
              'koymuş; Nordik kılavuz ve Danimarka 100 mg/kg’ı yeni '
              'çeşitlere ayırıyor. **AB düzeyinde yasal bir üst sınır '
              'yoktur.** Normal yumruda derişim 20–100 mg/kg dolayında, '
              'kabukta ise ette ölçülenin katları: 60 çeşitte ölçülen '
              'değerler ette 4–957, kabukta 150–8.133 mg/kg (kuru '
              'ağırlık). Filizlerde çok daha yüksektir. Işık '
              'glikoalkaloit sentezini uyarır; karanlıkta da artış olur '
              'ama hızı ışıktakinin yaklaşık beşte biridir. **Yeşil renk '
              'glikoalkaloidin kendisi değil, göstergesidir** — klorofil '
              've glikoalkaloit oluşumu ışıkla birlikte tetiklenen ama '
              'genetik olarak bağımsız iki süreçtir. Pişirme konusunda '
              'doğru ifade şu: glikoalkaloitler **150 °C altında ısıyla '
              'bozunmaz**, yani yeşil patates pişirilerek güvenli hâle '
              'getirilemez; buna karşılık soyma içeriği %25–75 azaltır, '
              've **soyulmuş** patateste haşlama %5–65, kızartma %20–90 '
              'azaltır. Artan dozlu bir çalışmada 14 gönüllü altı kola '
              'bölündü (kol başına 2–3 kişi); 200 mg/kg glikoalkaloit '
              'içeren püreyi alan kollarda 0,95–1,25 mg/kg dozlarında akut '
              'sistemik etki görülmedi; en yüksek dozda bir kişide bulantı ve kusma '
              'gelişti. Aynı çalışma klirensin 24 saati aştığını, yani '
              'günlük tüketimde birikim olabileceğini yazar. Tat bir '
              'uyarıdır: 100 mg/kg altı tatla ayırt edilmez, üstünde '
              'dilde ve ağzın arkasında 15–30 saniyede gelişen bir yanma, '
              '200 mg/kg üstünde ise anında yanma olur. '
              'Kanıt düzeyi "geleneksel" — bu bir besin kaydıdır, bir '
              'tedavi iddiası taşımaz.',
        kanit='geleneksel',
        guv='orta',
        etk=[
            ['Bilinen bir etkileşim kaydı yok',
             'Kaydın güvenlik konusu glikoalkaloit zehirlenmesidir, bir ilaç etkileşimi değil. Bu tür için ölçülmüş bir ilaç etkileşimi çalışması yoktur. Bu, etkileşim olmadığı değil, ölçülmediği anlamına gelir.'],
        ],
        etk_en=[
            ['No interaction on record',
             'The safety issue in this record is glycoalkaloid poisoning, not a drug interaction. No drug-interaction study has been carried out for this species. That means it has not been measured, not that none exists.'],
        ],
        guvNot='**Yeşil, filizlenmiş ya da acı tadan patates yenmez.** '
               'Glikoalkaloit zehirlenmesinde bulantı, kusma, ishal '
               'görülür; ağır olgulara uyuşukluk, huzursuzluk, titreme, '
               'bilinç bulanıklığı, güçsüzlük ve görme bozukluğu '
               'eşlik edebilir. 1979’da bir yatılı okulda öğle yemeğinde '
               'patates yiyen 78 çocuk hastalandı, 17’si hastaneye '
               'yatırıldı; kaynak depoda bekletilmiş bir çuvaldı. '
               'Patates glikoalkaloidine atfedilen ölümler bildirilmiştir '
               'ama **sayıları azdır ve kayıtlar eskidir** (en çok anılan '
               'olgu 1917 Glasgow’da beş yaşında bir çocuktur). O tek '
               'ölümün atfını zayıflatan bir ayrıntıyı da yazmak '
               'gerekiyor: **EFSA 2020 aynı olgu için otopside ölüm '
               'nedeninin bağırsak boğulması olduğunu** ve bunun aşırı '
               'kusma çabasının sonucu sayıldığını aktarır. İnsanda '
               'letal doz tahmini kilogram başına 3–6 mg’dır; kemirgen '
               'LD50’si bunun en az 300 katıdır, yani **insan '
               'kemirgenden çok daha duyarlıdır.** 1959’da İngiltere’de '
               'bildirilen bir olguda bir ailenin dört üyesi kabuklu fırın '
               'patatesi yedikten sonra hastalandı; **yalnız etini yiyen '
               'beşinci kişide hiç belirti çıkmadı** — kabuk ile et '
               'arasındaki fark budur (patateslerde 500 mg/kg ölçülmüştür). '
               '**Küçük çocuklara yalnızca soyulmuş patates verilir ve '
               'kabuk atıştırmalığı verilmez.** Gerekçe duyarlılık değil '
               'maruziyettir: EFSA, çocukların ya da başka alt grupların '
               'glikoalkaloide daha duyarlı olup olmadığı konusunda '
               '**eldeki insan verisinin sonuç çıkarmaya elvermediğini** '
               'açıkça yazar; saptadığı şey küçük yaş gruplarında kilogram '
               'başına alımın yüksek olmasıdır. Filizlenmiş patates ile nöral tüp defekti '
               'arasında kurulan 1972 tarihli bağ iki İngiliz prospektif '
               'çalışmasıyla desteklenmedi; iki Çin olgu-kontrol '
               'çalışmasında ilişki bulundu ama glikoalkaloit düzeyi '
               'ölçülmedi ve EFSA hipotezi doğrulanmamış sayıyor. '
               '"Patlıcangiller iltihap yapar" iddiasının patatesle '
               'ilgili kısmı hücre kültürü ve **fare** çalışmalarına '
               'dayanır; insanda böyle bir çalışma yoktur ve EFSA '
               'insanda uzun süreli alımla sağlık sorunu ilişkisi '
               'saptamamıştır. Güvenlik düzeyi "orta".',
        ilginc='Acı patates türleri, yani yüksek glikoalkaloitli olanlar, '
               'And’larda atılmaz: taze yenmeye uygun olmadıkları için '
               'neredeyse yalnızca chuño yapımına girerler. Beyaz chuño '
               'üretimindeki uzun suda bekletmenin, acı türlerde '
               'glikoalkaloitleri kısmen suya yıkadığı aktarılır; bunun '
               '*S. tuberosum* için yapılmış bir ölçümü bu kayıt için '
               'bulunamadı. İşlemin mantığı yine de buradadır: And '
               'çiftçiliği, bitkinin kendi savunma kimyasını suya '
               'bırakarak bir gıdayı kullanılabilir kılıyor.',
        ek=dict(
            mevsim='Türkiye’de ekim ilkbaharda, hasat yazdan sonbahara '
                   'uzanır. And’larda chuño yapımı don gecelerine bağlıdır '
                   've kış aylarında yapılır.',
            yetisme='Kew’in kayıtlarına göre kayıtlı yayılışı 34 bölgedir, '
                    'ama bunun yalnız **10’u doğal** yayılıştır: Arjantin’in '
                    'kuzeybatısı ve güneyi, Bolivya, Şili’nin üç bölgesi, '
                    'Kolombiya, Ekvador, Peru ve Venezuela — yani And kuşağı '
                    've Şili. Kalan 24 bölge sonradan girmiştir. Türkiye '
                    'doğal yayılışta yoktur — tarımı ayrıdır ve Türkiye’de '
                    'yaygın olarak yetiştirilir. '
                    'Chuño işlemi 3.600–4.300 m arasında yapılır.',
            yoresel='patates, kumpir, yer elması',
            karisma='Yeşillenmiş ya da filizlenmiş yumru, sağlam yumruyla '
                    'karıştırılmamalıdır: aynı bitkinin aynı kısmı olsa da '
                    'glikoalkaloit yükü farklıdır. Patatesin yaprağı ve '
                    'yeşil meyvesi yenmez. Ayrıca "yer elması" adı '
                    'Türkçede yer elması (Helianthus tuberosus) için de '
                    'kullanılır; o ayrı bir tür ve ayrı bir familyadandır.',
        ),
        kaynak=[
            ('Solanum tuberosum L., World Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:821337-1'),
            ('EFSA Gıda Zinciri Bulaşanları Paneli (CONTAM), “Risk assessment of glycoalkaloids in feed and food, in particular in potatoes and potato-derived products”, EFSA Journal 18(8):6222, 2020',
             'https://pubmed.ncbi.nlm.nih.gov/32788943/'),
            ('T. T. Mensinga ve ark., “Potato glycoalkaloids and adverse effects in humans: an ascending dose study”, Regulatory Toxicology and Pharmacology 41(1), 2005',
             'https://pubmed.ncbi.nlm.nih.gov/15649828/'),
            ('M. McMillan ve J. C. Thompson, “An outbreak of suspected solanine poisoning in schoolboys”, Quarterly Journal of Medicine 48(190), 1979',
             'https://pubmed.ncbi.nlm.nih.gov/504549/'),
            ('S. de Haan ve ark., “Traditional processing of black and white chuño in the Peruvian Andes”, Economic Botany 64(3), 2010',
             'https://doi.org/10.1007/s12231-010-9128-x'),
            ('C. U. Rumold ve M. S. Aldenderfer, “Late Archaic-Early Formative period microbotanical evidence for potato at Jiskairumoko in the Titicaca Basin of southern Peru”, PNAS 113(48), 2016',
             'https://pubmed.ncbi.nlm.nih.gov/27849582/'),
            ('BfR (Almanya Federal Risk Değerlendirme Enstitüsü), “Frequently asked questions about solanine (glycoalkaloids) in potatoes”, 2018',
             'https://www.bfr.bund.de/cm/349/frequently-asked-questions-about-solanine-glycoalkaloids-in-potatoes.pdf'),
            ('F. Valdivieso ve ark., “Structural and functional effects of traditional chuño processing on potato starch (Solanum spp.)”, Foods 15(12), 2026',
             'https://pubmed.ncbi.nlm.nih.gov/42354150/'),
            ('FAO, “International Year of the Potato 2008: potato and nutrition”, Gıda ve Tarım Örgütü, 2009',
             'https://www.fao.org/4/i0500e/i0500e02a.pdf'),
        ],
        rel=['kinoa', 'yabanyasemini'],
        en=dict(
            name='Potato',
            other='Known in Turkish as patates, and regionally as kumpir '
                  'or yer elması; potato in English, papa in Quechua. '
                  'Neither the European Medicines Agency nor Türkiye’s '
                  'TİTCK has a monograph for this species. EMA’s only '
                  '*Solanum* monograph covers **Solanum dulcamara** stem — '
                  'a separate record on this site — and does not apply to '
                  'the potato.',
            part='Tuber',
            uses=[
                ['The Andes — chuño, the freeze-dried potato',
                 'A 2010 field study in Economic Botany describes how '
                 'farmers in the high Andes of central and southern Peru '
                 'and Bolivia freeze-dry potatoes into chuño. The work is '
                 'done between 3,600 and 4,300 m, where sunny days and '
                 'freezing nights break down the cell walls; the authors '
                 'write that chuño "has made human life in the Andes above '
                 '3,800 m possible". The same study notes that **bitter** '
                 'potato species, high in glycoalkaloids, are unsuited to '
                 'fresh eating and are used almost only this way. That the '
                 'long soaking step in white chuño (tunta) partly leaches '
                 'glycoalkaloids into the water is often repeated, but '
                 '**it could not be confirmed as a measurement for this '
                 'record.** The 2026 chuño study in Foods measures no '
                 'glycoalkaloids at all: what it measures is starch '
                 '(amylose, viscoamylography, SEM, FT-IR, XRD), and the '
                 'words "solanine" and "chaconine" do not appear in its '
                 'text. It mentions the leaching in a single sentence of '
                 'its Introduction, cites **de Haan and colleagues** for '
                 'it, and ties it to *bitter and semi-domesticated* '
                 'species (*S. ajanhuiri*, *S. juzepczukii*, '
                 '*S. curtilobum*) — whereas this is a record for '
                 '*S. tuberosum*. What de Haan and colleagues themselves '
                 'measured was mineral content. So neither document '
                 'carries a glycoalkaloid measurement of leaching in this '
                 'species.'],
                ['Worldwide — a staple food',
                 'FAO’s International Year of the Potato report states '
                 'that a medium potato supplies a high amount of potassium '
                 'and roughly half an adult’s daily vitamin C requirement. '
                 'The same report lists chuño among the staples of the '
                 'Inca state storehouses.'],
            ],
            prep='The potato is a food; no official monograph sets an '
                 'accepted "therapeutic dose" and this page gives no '
                 'measure of use. The consumer advice of Germany’s Federal '
                 'Institute for Risk Assessment (BfR) is: **generously cut '
                 'away green parts and the "eyes"**, do not eat a dish '
                 'that tastes bitter, store potatoes in a cool, dark and '
                 'dry place, **do not reuse the water potatoes were boiled '
                 'in** (some of the alkaloids pass into it), and give '
                 'small children peeled potatoes only. Green or heavily '
                 'sprouted tubers and potato-peel snacks are not eaten.',
            science='The scientific file on the potato is a **safety** '
                    'file rather than an efficacy one. In 2020 the '
                    'European Food Safety Authority (EFSA) published a '
                    'formal risk assessment of potato glycoalkaloids '
                    '(α-solanine and α-chaconine). The acute effects in '
                    'humans are nausea, vomiting and diarrhoea, and for '
                    'these EFSA took **1 mg total glycoalkaloids per kg '
                    'body weight per day** as the lowest observed adverse '
                    'effect level. **For EFSA**, no health-based guidance '
                    'value could be set; that does not hold for every '
                    'body — BfR, on which this record relies, derived its '
                    'own **NOAEL** of **0.5 mg per kg body weight per '
                    'day** and tied its 100 mg/kg recommendation for '
                    'table potatoes to not exceeding that NOAEL, while '
                    'noting that in view of the incomplete data these '
                    'recommendations "should be regarded as provisional". '
                    '**No evidence was found linking repeated or '
                    'long-term intake in humans to health problems.** '
                    'EFSA did identify a health concern for the younger '
                    'age groups, particularly at the higher exposure '
                    'percentiles. The widely accepted safety limit is '
                    '200 mg/kg in **unpeeled, uncooked** potatoes, but that '
                    'ceiling is itself contested: BfR, which this record '
                    'relies on, recommends that the glycoalkaloid content '
                    'of potatoes intended for consumption lie **below '
                    '100 mg/kg**, and Hungary has set a legal maximum of '
                    '100 mg/kg for all raw unpeeled potatoes; the Nordic '
                    'guideline and Denmark reserve 100 mg/kg for new '
                    'varieties. **There is no legal maximum at EU level.** '
                    'A normal tuber holds around 20–100 mg/kg, while the '
                    'peel carries a multiple of the flesh: across 60 '
                    'cultivars, 4–957 mg/kg in the flesh against '
                    '150–8,133 mg/kg in the peel (dry weight). Sprouts are '
                    'far higher. Light '
                    'drives glycoalkaloid synthesis; the increase also '
                    'happens in the dark, but at roughly a fifth of the '
                    'rate. **Green colour is not the glycoalkaloid itself '
                    'but its indicator** — chlorophyll and glycoalkaloid '
                    'formation are triggered together by light yet are '
                    'genetically independent. On cooking, the accurate '
                    'statement is this: glycoalkaloids are **stable to '
                    'decomposition below 150 °C**, so a green potato '
                    'cannot be made safe by cooking it; peeling, however, '
                    'reduces the content by 25–75%, and in **peeled** '
                    'potatoes boiling reduces it by 5–65% and frying by '
                    '20–90%. In an ascending dose study, 14 volunteers were '
                    'split across six arms (2–3 per arm); in the arms given '
                    'mashed potato containing 200 mg/kg, no acute systemic '
                    'effects appeared at 0.95–1.25 mg/kg; one person at the highest dose '
                    'became nauseous and vomited. The same study notes '
                    'that clearance takes more than 24 h, so the compounds '
                    'may accumulate with daily consumption. Taste is a '
                    'warning: below 100 mg/kg it is not detectable, above '
                    'that a burning sensation develops on the tongue and '
                    'back of the mouth within 15–30 seconds, and above '
                    '200 mg/kg the burning is immediate. Evidence level '
                    '"traditional" — this is a food record and carries no '
                    'therapeutic claim.',
            safety='**Green, sprouted or bitter-tasting potatoes are not '
                   'eaten.** Glycoalkaloid poisoning brings nausea, '
                   'vomiting and diarrhoea; more severe cases may be '
                   'accompanied by drowsiness, restlessness, shaking, '
                   'confusion, weakness and disturbed vision. In 1979, 78 '
                   'children at a boarding school fell ill after eating '
                   'potatoes at lunch and 17 were admitted to hospital; '
                   'the source was a sack held in storage. Deaths '
                   'attributed to potato glycoalkaloids have been '
                   'reported, but **they are few and the records are old** '
                   '(the most cited is a five-year-old boy in Glasgow in '
                   '1917). One detail weakens even that single '
                   'attribution and belongs here: **EFSA 2020 records '
                   'that the post-mortem examination in that case gave '
                   'bowel strangulation as the cause of death**, read as '
                   'a consequence of extreme retching and vomiting. '
                   'The estimated lethal dose in humans is '
                   '3–6 mg/kg body weight, while the rodent LD50 is at '
                   'least 300-fold higher — **humans are considerably more '
                   'sensitive than rodents.** In a case reported in '
                   'England in 1959, four members of a family fell ill after '
                   'eating potatoes baked in their skins; **a fifth person '
                   'who ate only the flesh developed no symptoms at all** — '
                   'that is the difference between peel and flesh (the '
                   'potatoes measured 500 mg/kg). **Small children should be '
                   'given peeled potatoes only and no potato-peel snacks.** '
                   'The reason is exposure rather than susceptibility: EFSA '
                   'states plainly that the available human data **do not '
                   'allow a conclusion** as to whether children or other '
                   'subgroups are more susceptible to potato '
                   'glycoalkaloids; what it did identify is the higher '
                   'intake per kilogram in the younger age groups. The link proposed in 1972 between sprouted '
                   'potatoes and neural tube defects was not supported by '
                   'two British prospective studies; two Chinese '
                   'case-control studies did find an association, but '
                   'glycoalkaloid levels were not measured and EFSA treats '
                   'the hypothesis as unconfirmed. The potato part of the '
                   'claim that "nightshades cause inflammation" rests on '
                   'cell culture and **mouse** studies; there is no such '
                   'study in humans, and EFSA found no link between '
                   'long-term intake and health problems in people. Safety '
                   'level "moderate".',
            fact='Bitter potato species — the ones high in glycoalkaloids — '
                 'are not discarded in the Andes. Because they are '
                 'unsuited to fresh eating, they go almost exclusively '
                 'into chuño, and the long soaking step of white chuño is '
                 'reported to leach the glycoalkaloids of bitter species '
                 'partly away; no measurement of that in *S. tuberosum* '
                 'could be found for this record. The logic of the '
                 'process is still here: Andean farming turned the '
                 'plant’s own chemical defence into something that '
                 'could be washed out.',
            season='In Türkiye planting is in spring and harvest runs from '
                   'summer into autumn. In the Andes chuño making depends '
                   'on freezing nights and is done in the winter months.',
            habitat='Kew records 34 regions in all, but only **10 of them '
                    'are native**: north-western and southern Argentina, '
                    'Bolivia, three regions of Chile, Colombia, Ecuador, Peru '
                    'and Venezuela — that is, the Andean belt and Chile. The '
                    'remaining 24 are introduced. Türkiye is not in the '
                    'native range — cultivation is a separate matter and the '
                    'potato is widely grown there. '
                    'Chuño processing is carried out between 3,600 and '
                    '4,300 m.',
            local='patates, kumpir, yer elması',
            confusion='A greened or sprouted tuber should not be treated '
                      'as an intact one: it is the same part of the same '
                      'plant but carries a different glycoalkaloid load. '
                      'Potato leaves and green fruits are not eaten. The '
                      'Turkish name "yer elması" is also used for '
                      'Jerusalem artichoke (Helianthus tuberosus), a '
                      'different species in a different family.',
        ),
    ),
    dict(
        yayin='2026-11-27',
        arsiv=True,
        id='domates',
        tr='Domates',
        la='Solanum lycopersicum L.',
        taxon='Solanum lycopersicum',
        fam='Solanaceae (patlıcangiller)',
        diger='Türkçede domates; yöresel olarak kırmızı biber karşılığı '
              'değil, "firenk" ve "banadura" adları da kaydedilmiştir. '
              'İngilizce tomato. Ne Avrupa İlaç Ajansı’nın ne de TİTCK’in '
              'bu tür için monografı vardır; EMA’nın *Solanum* cinsindeki '
              'tek monografı **Solanum dulcamara** gövdesine aittir — bu '
              'sitede yaban yasemini adıyla ayrı bir kayıt — ve domatese '
              'uygulanmaz.',
        bolge=['and', 'kamerika'],
        kat=['besin'],
        kisim='Olgun meyve',
        kul=[
            ['And kıyısı — yabani atası ve ilk seçim',
             'BMC Genomics’te 2015’te yayımlanan çalışma 1.008 domates '
             'aksesyonunu inceledi ve meyve ağırlığının, **Mezoamerika’da '
             'evcilleştirmeden önce** Ekvador ile kuzey Peru’nun And '
             'bölgesinde yarı-evcil biçim üzerinde güçlü biçimde '
             'seçildiğini buldu. Yani bitkinin ilk insan eliyle '
             'değiştirilmesi And kıyı kuşağında olmuş.'],
            ['Mezoamerika — tam evcilleştirme',
             'Molecular Biology and Evolution’da 2020’de yayımlanan '
             'çalışma süreci iki aşamalı tarif eder: yabani '
             '*S. pimpinellifolium* → Güney Amerika’da yarı-evcil '
             '*var. cerasiforme* → **Mezoamerika’da** tam evcil domates. '
             'Yazarlar ayrıca birçok evcilleştirme özelliğinin Güney '
             'Amerika’da ortaya çıkıp kuzeye yayılırken kaybolduğunu, '
             'sonra Mezoamerika’da yeniden seçildiğini öne sürüyor.'],
        ],
        haz='Domates bir besindir; resmî bir monografta kabul edilmiş bir '
            'doz yoktur ve bu sayfa bir kullanım ölçüsü vermez. Likopen '
            'emilimi için insanda ölçülmüş olan şey şudur: **ısıl işlem '
            'emilimi artırır.** Yağın kendi payı dayanak çalışmalarda '
            'ayrıştırılmamıştır. İşlenmemiş domates suyu '
            'içildiğinde serum likopeni yükselmedi; bir saat mısır '
            'yağıyla kaynatılmış suda yükseldi. Salça, taze domatese göre '
            '2,5 kat yüksek doruk derişim ve 3,8 kat yüksek eğri altı '
            'alan verdi (iki kolda da aynı miktarda yağ verildiği için '
            'bu fark yağ değil **matris ve ısıl işlem** farkıdır). '
            'Olgunlaşmamış yeşil meyve bu sayfanın konusu değildir.',
        bilim='Domatesin iki ayrı bilimsel dosyası var ve ikisinin kanıt '
              'gücü aynı değil. **Likopen tarafı zayıftır:** 2011 '
              'Cochrane derlemesi prostat kanseri önlemesi için yalnız 3 '
              'randomize çalışma (toplam 154 kişi) bulabildi, ikisinin '
              'yanlılık riski yüksekti, PSA’da anlamlı fark çıkmadı ve '
              'derleme "kullanımı desteklemek ya da çürütmek için kanıt '
              'yetersiz" sonucuna vardı. 2021’de altı çalışmayı birleştiren '
              'bir meta-analiz de dolaşımdaki PSA üzerinde anlamlı etki '
              'bulamadı; yalnız başlangıç PSA’sı yüksek olan hastalarla '
              'sınırlı alt analizde bir düşüş gördü. **Emilim tarafı daha '
              'sağlamdır** ama kanıt sınıfını olduğu gibi yazmak gerekiyor: '
              'ısıl işlemin etkisi insanda ölçülmüştür, ancak dayanak '
              'çalışmalar küçük tek-doz biyoyararlanım çalışmalarıdır — '
              '1992 çalışması PubMed’de randomize çalışma olarak bile '
              'indekslenmemiştir, 1997 çalışması "klinik çalışma" olarak '
              'indekslidir, randomize kontrollü çalışma olarak değil. '
              '**Yağın payı ise hiçbir dayanak çalışmada ayrıştırılmış '
              'değildir:** 1997 çalışmasında iki kola da aynı miktarda '
              'yağ verilmiştir, 1992 çalışmasında ise yağ yalnız işlenmiş '
              'kola eklenmiştir, yani ısı ile yağ birbirine karışmıştır. '
              'Yani domatesin bir hastalığı iyileştirdiği sonucunu '
              'çıkaramıyoruz; "likopeni pişirince daha iyi emiyoruz" '
              'diyebiliyoruz. Olgunlaşmamış yeşil meyvede bulunan '
              'α-tomatin olgunlaştıkça düşer; EFSA 2020 değerlendirmesi, '
              'yeşil domates yemekten ötürü **insanda akut toksisite '
              'bildirimi olmadığını** aktarıyor — ama aynı kurum domates '
              'glikoalkaloitleri için veri yetersizliği nedeniyle bir '
              'risk nitelendirmesi **yapamamıştır**; bu "güvenli" demek '
              'değil, "değerlendirilemedi" demektir. Kanıt düzeyi '
              '"sınırlı".',
        kanit='sinirli',
        guv='dusuk',
        guvNot='Olgun domates yaygın ve iyi tolere edilen bir besindir. '
               'Yaprağı ve olgunlaşmamış yeşil meyvesi α-tomatin taşır ve '
               'bu sayfanın konusu değildir; yaprak yenmez. EFSA, yeşil '
               'domates yemekten ötürü insanda akut toksisite bildirimi '
               'bulunmadığını aktarır, ama domates glikoalkaloitleri için '
               'veri yetersizliğinden risk nitelendirmesi yapamamıştır — '
               '**yani bu bir "güvenli" beyanı değil, bir boşluk '
               'beyanıdır.** "Patlıcangiller romatizmal iltihabı artırır" '
               'iddiasının **insanda randomize kanıtı yoktur**: 2024’te '
               'ilk randomize çalışmanın yalnızca protokolü yayımlandı (40 '
               'kişi, 8 hafta) ve sonuç verisi henüz yok. Müdahale '
               'verisine bakıldığında 2017 tarihli bir meta-analiz domates '
               'takviyesinin IL-6’yı düşürdüğünü bulmuştu, ama **bu sonuç '
               'daha sonra aşıldı:** 2022’de yedi randomize çalışmayı '
               'birleştiren meta-analiz IL-6 üzerinde anlamlı etki '
               'bulamadı, 2023’te 34 çalışmayı değerlendiren derleme de '
               'IL-6 dâhil iltihap göstergelerinde anlamlı etki bulamadı. '
               '**Ama aynı 2022 meta-analizinin bir sonucu daha var ve o '
               'sonuç iddianın aleyhinedir:** aynı yedi çalışmada domates '
               'tüketimi **TNF-α’yı anlamlı biçimde düşürmüştür** '
               '(Hedges’ g = −0,45; %95 güven aralığı −0,76 ile −0,13; '
               'p = 0,005); CRP üzerinde ise anlamlı etki yoktur. Yani '
               'müdahale verisi "patlıcangiller iltihap yapar" iddiasının '
               'lehine değil, bir gösterge üzerinde aleyhine işaret '
               'ediyor. '
               'Domates alerjisi (çoğunlukla profilin ve lipid transfer '
               'proteini üzerinden) gerçektir ve ayrı bir konudur. '
               'Güvenlik düzeyi "düşük".',
        ilginc='Domates iki kıtada iki kez insan eliyle değişti: meyve '
               'ağırlığı And kıyısında, tam evcilleştirme Mezoamerika’da '
               'seçildi. 2020 çalışmasına göre bazı evcilleştirme '
               'özellikleri Güney Amerika’da ortaya çıkıp kuzeye yayılırken '
               'kayboldu ve sonra Mezoamerika’da **yeniden** seçildi — '
               'yani aynı özellik iki kez kazanıldı.',
        ek=dict(
            mevsim='Türkiye’de açıkta hasat yazdan sonbahara; örtü altı '
                   'üretimde yıl boyu.',
            yetisme='Kew’in kayıtlarına göre yayılışı 150 bölgeyi kapsar; '
                    'bu sayı doğallaşmayı da içerir, çünkü tür dünya '
                    'genelinde yetiştirilir. Yabani atası '
                    '*S. pimpinellifolium* Ekvador ile kuzey Peru’nun And '
                    'kıyı kuşağındadır.',
            yoresel='domates, firenk, banadura',
            karisma='Yaprağı ve olgunlaşmamış yeşil meyvesi olgun '
                    'meyveyle bir tutulmaz. Patlıcangiller familyasının '
                    'süs ve yabani türlerinin kırmızı meyveleri domatese '
                    'benzetilmemelidir; köpek üzümü ve yaban yasemini '
                    'aynı familyadan ama ayrı türlerdir.',
        ),
        kaynak=[
            ('Solanum lycopersicum L., World Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:316947-2'),
            ('D. Ilic ve ark., “Lycopene for the prevention of prostate cancer”, Cochrane Database of Systematic Reviews 2011(11):CD008007',
             'https://pubmed.ncbi.nlm.nih.gov/22071840/'),
            ('M. Sadeghian ve ark., “Lycopene does not affect prostate-specific antigen in men with non-metastatic prostate cancer: a systematic review and meta-analysis of randomized controlled trials”, Nutrition and Cancer 73(11–12), 2021',
             'https://pubmed.ncbi.nlm.nih.gov/33355018/'),
            ('W. Stahl ve H. Sies, “Uptake of lycopene and its geometrical isomers is greater from heat-processed than from unprocessed tomato juice in humans”, Journal of Nutrition 122(11), 1992',
             'https://pubmed.ncbi.nlm.nih.gov/1432255/'),
            ('C. Gärtner, W. Stahl ve H. Sies, “Lycopene is more bioavailable from tomato paste than from fresh tomatoes”, American Journal of Clinical Nutrition 66(1), 1997',
             'https://pubmed.ncbi.nlm.nih.gov/9209178/'),
            ('J. Blanca ve ark., “Genomic variation in tomato, from wild ancestors to contemporary breeding accessions”, BMC Genomics 16(1):257, 2015',
             'https://pubmed.ncbi.nlm.nih.gov/25880392/'),
            ('H. Razifard ve ark., “Genomic evidence for complex domestication history of the cultivated tomato in Latin America”, Molecular Biology and Evolution 37(4), 2020',
             'https://pubmed.ncbi.nlm.nih.gov/31912142/'),
            ('A. Golmohammadi ve ark., “The evaluation of nightshade elimination diet (NED) on inflammatory and rheumatologic markers of rheumatoid arthritis patients: study protocol for a randomized controlled trial”, Trials 25(1):531, 2024',
             'https://pubmed.ncbi.nlm.nih.gov/39127701/'),
            ('EFSA Gıda Zinciri Bulaşanları Paneli (CONTAM), “Risk assessment of glycoalkaloids in feed and food, in particular in potatoes and potato-derived products”, EFSA Journal 18(8):6222, 2020',
             'https://pubmed.ncbi.nlm.nih.gov/32788943/'),
            ('H. M. Cheng, G. Koutsidis ve J. K. Lodge, “Tomato and lycopene supplementation and cardiovascular risk factors: a systematic review and meta-analysis”, Atherosclerosis 257, 2017',
             'https://pubmed.ncbi.nlm.nih.gov/28129549/'),
            ('G. Widjaja ve ark., “Effect of tomato consumption on inflammatory markers in health and disease status: a systematic review and meta-analysis of randomized controlled trials”, Clinical Nutrition ESPEN 50, 2022',
             'https://pubmed.ncbi.nlm.nih.gov/35871957/'),
            ('M. Zamani ve ark., “The effects of lycopene and tomato consumption on cardiovascular risk factors in adults: a GRADE assessment systematic review”, Current Pharmaceutical Design 29(21), 2023',
             'https://pubmed.ncbi.nlm.nih.gov/37496241/'),
        ],
        rel=['patates', 'rocoto'],
        en=dict(
            name='Tomato',
            other='Known in Turkish as domates, and regionally also as '
                  '"firenk" and "banadura". Neither the European Medicines '
                  'Agency nor Türkiye’s TİTCK has a monograph for this '
                  'species; EMA’s only *Solanum* monograph covers '
                  '**Solanum dulcamara** stem — a separate record on this '
                  'site — and does not apply to the tomato.',
            part='Ripe fruit',
            uses=[
                ['The Andean coast — the wild ancestor and the first '
                 'selection',
                 'A 2015 study in BMC Genomics examined 1,008 tomato '
                 'accessions and found that fruit weight was strongly '
                 'selected in the semi-domesticated form in the Andean '
                 'region of Ecuador and northern Peru **before '
                 'domestication in Mesoamerica**. The plant’s first '
                 'reshaping by human hands happened on the Andean coastal '
                 'belt.'],
                ['Mesoamerica — full domestication',
                 'A 2020 study in Molecular Biology and Evolution '
                 'describes the process in two steps: wild '
                 '*S. pimpinellifolium* → semi-domesticated '
                 '*var. cerasiforme* in South America → the fully '
                 'domesticated tomato in **Mesoamerica**. The authors also '
                 'suggest that many domestication traits arose in South '
                 'America, were lost as these forms spread north, and were '
                 'then reselected in Mesoamerica.'],
            ],
            prep='The tomato is a food; no official monograph sets an '
                 'accepted dose and this page gives no measure of use. '
                 'What has been measured in humans is lycopene uptake: '
                 '**heat processing increases absorption.** The separate '
                 'contribution of fat has not been isolated in the '
                 'underlying studies. Serum '
                 'lycopene did not rise on unprocessed tomato juice, but '
                 'did on juice boiled for an hour with corn oil. Tomato '
                 'paste gave 2.5-fold higher peak concentrations and '
                 '3.8-fold higher area under the curve than fresh '
                 'tomatoes — and since both arms received the same amount '
                 'of oil, that difference is one of **matrix and heat '
                 'processing**, not fat. Unripe green fruit is not the '
                 'subject of this page.',
            science='The tomato has two separate scientific files, and '
                    'they do not carry equal weight. **The lycopene side '
                    'is weak:** a 2011 Cochrane review found only three '
                    'randomised trials (154 participants in total) for '
                    'prostate cancer prevention, judged two of them at '
                    'high risk of bias, found no significant difference in '
                    'PSA, and concluded there was insufficient evidence '
                    'either to support or to refute its use. A 2021 '
                    'meta-analysis of six trials likewise found no '
                    'significant effect on circulating PSA, with a '
                    'reduction only in the subgroup of patients with '
                    'higher baseline PSA. **The absorption side is '
                    'sounder**, but the class of evidence has to be stated '
                    'as it is: the effect of heat processing has been '
                    'measured in humans, yet the underlying studies are '
                    'small single-dose bioavailability studies — the 1992 '
                    'study is not even indexed in PubMed as a randomised '
                    'trial, and the 1997 one is indexed as a "clinical '
                    'trial", not as a randomised controlled trial. **The '
                    'contribution of fat has not been isolated in any of '
                    'the underlying studies:** in the 1997 study both arms '
                    'received the same amount of oil, while in the 1992 '
                    'study oil was added only to the processed arm, so heat '
                    'and fat are confounded. So we cannot conclude that '
                    'tomatoes cure a disease; we can say "we absorb '
                    'lycopene better when it is cooked". The α-tomatine of unripe green fruit '
                    'falls as the fruit ripens; EFSA’s 2020 assessment '
                    'reports **no accounts of acute toxicity in humans** '
                    'from eating green tomatoes — but the same body could '
                    '**not** carry out a risk characterisation for tomato '
                    'glycoalkaloids for lack of data, which means "not '
                    'assessed", not "safe". Evidence level "limited".',
            safety='The ripe tomato is a common and well-tolerated food. '
                   'Its leaves and unripe green fruit carry α-tomatine and '
                   'are not the subject of this page; the leaves are not '
                   'eaten. EFSA reports no accounts of acute toxicity in '
                   'humans from eating green tomatoes, but could not '
                   'characterise the risk of tomato glycoalkaloids for '
                   'lack of data — **that is a statement of a gap, not a '
                   'declaration of safety.** The claim that "nightshades '
                   'aggravate rheumatic inflammation" has **no randomised '
                   'evidence in humans**: only the protocol of the first '
                   'randomised trial was published in 2024 (40 '
                   'participants, 8 weeks) and no results exist yet. On '
                   'the interventional side, a 2017 meta-analysis had found '
                   'that tomato supplementation lowered IL-6, but **that '
                   'result was later superseded:** a 2022 meta-analysis '
                   'pooling seven randomised trials found no significant '
                   'effect on IL-6, and a 2023 review of 34 studies found '
                   'no significant effect on inflammatory markers '
                   'including IL-6. **But that same 2022 meta-analysis '
                   'carries one further result, and it runs against the '
                   'claim:** across the same seven trials tomato intake '
                   '**significantly reduced TNF-α** (Hedges’ g = −0.45; '
                   '95% CI −0.76 to −0.13; p = 0.005), while there was no '
                   'significant effect on CRP. The interventional data, '
                   'in other words, points not for but — on one marker — '
                   'against the claim that "nightshades cause '
                   'inflammation". '
                   'Tomato allergy, mostly via profilin and lipid transfer '
                   'protein, is real and is a separate matter. Safety '
                   'level "low".',
            fact='The tomato was reshaped by human hands twice, on two '
                 'continents: fruit weight was selected on the Andean '
                 'coast, full domestication in Mesoamerica. According to '
                 'the 2020 study, some domestication traits arose in South '
                 'America, were lost as the plant spread north, and were '
                 'then selected **again** in Mesoamerica — the same trait '
                 'acquired twice.',
            season='In Türkiye, open-field harvest runs from summer into '
                   'autumn; under cover, all year.',
            habitat='Kew records a range of 150 regions, a figure that '
                    'includes naturalisation, since the species is grown '
                    'worldwide. Its wild ancestor '
                    '*S. pimpinellifolium* belongs to the Andean coastal '
                    'belt of Ecuador and northern Peru.',
            local='domates, firenk, banadura',
            confusion='Leaves and unripe green fruit are not treated as '
                      'the ripe fruit. The red berries of ornamental and '
                      'wild nightshades should not be taken for tomatoes; '
                      'black nightshade and woody nightshade belong to the '
                      'same family but are different species.',
        ),
    ),
    dict(
        yayin='2026-11-27',
        arsiv=True,
        id='balkabagi',
        tr='Bal kabağı',
        la='Cucurbita maxima Duchesne',
        taxon='Cucurbita maxima',
        fam='Cucurbitaceae (kabakgiller)',
        diger='Türkçede bal kabağı ve kestane kabağı; İngilizce winter '
              'squash, Hubbard squash. Ne Avrupa İlaç Ajansı’nın ne de '
              'TİTCK’in bu tür için monografı vardır. **EMA’nın '
              '`Cucurbitae semen` (kabak çekirdeği) monografı '
              '*Cucurbita pepo*’ya aittir** — bu sitede ayrı bir kayıt '
              'olan kabak çekirdeği — ve *C. maxima*’ya uygulanmaz.',
        bolge=['and'],
        kat=['besin'],
        kisim='Meyve eti ve çekirdek',
        kul=[
            ['Güney Amerika ve dünya — kışlık sebze',
             'Tür, kabakgillerin üç büyük kültür türünden biridir; EMA’nın '
             '*C. pepo* değerlendirme raporu bile "Orta ve Kuzey '
             'Avrupa’da en yaygın olanlar *Cucurbita pepo*, *Cucurbita '
             'moschata* ve *Cucurbita maxima*’dır" diye yazar. Meyve eti '
             'pişirilerek, çekirdeği kavrularak yenir.'],
            ['Beslenme — türe özgü ölçüm',
             'Journal of Agricultural and Food Chemistry’de 2007’de '
             'yayımlanan karşılaştırma, üç kabak türünün karotenoit '
             'profillerinin **farklı** olduğunu gösterdi: '
             '*C. moschata*’da β- ve α-karoten baskınken, *C. maxima* ve '
             '*C. pepo*’da lutein ve β-karoten öne geçiyor; incelenen bir '
             '*C. maxima* çeşidinde violaksantin baskındı. 2012’de '
             'Nutrition Research and Practice’te yayımlanan çalışma ise '
             '*C. maxima*’nın etinde öteki iki türden anlamlı biçimde daha '
             'çok karbonhidrat, protein, yağ ve lif bulduğunu ve '
             'çekirdeğinde en yüksek β-karoteni ölçtüğünü yazar.'],
        ],
        haz='Bal kabağı bir besindir; resmî bir monografta kabul edilmiş '
            'bir doz yoktur ve bu sayfa bir kullanım ölçüsü vermez. '
            'Pişirilerek yenir. **Tek kural güvenlik kuralıdır: acı tadan '
            'kabak yenmez.** Fransız zehir danışma merkezlerinin 353 '
            'hastalık serisinin önerisi birebir şudur — "acı tadan '
            'herhangi bir kabağın atılmasını öneriyoruz". Çiğ kabaktan '
            'çok küçük bir parça tadıp acıysa tükürmek, acı kabağı '
            'pişirmeye kalkışmamak gerekir.',
        bilim='Bu kaydın bilimsel dosyası iki parçaya ayrılır ve '
              '**tür ayrımı kritiktir.** Kukurbitasin denen acı '
              'triterpenoitler kabakgillerde zehirlenme kaynağıdır: '
              'Fransız zehir danışma merkezlerinin 2012–2016 arasını '
              'kapsayan 353 hastalık serisinde tablo ağırlıkla ishal, '
              'kusma ve karın ağrısıydı; **ölüm ve ağır olgu yoktu**, 14 '
              'hasta orta şiddetteydi. Kukurbitasin zehirlenmesinden '
              'sonra **saç dökülmesi** iki yayında bildirilmiştir: biri '
              '2018’de JAMA Dermatology’de yayımlanmış kısa bir bildirim '
              '(yazarı Fransız), öteki 2023 tarihli bir Fransız kongre '
              'özeti. Tür atfı konusunda dikkatli olmak gerekiyor: '
              '**bu insan olgularının çoğu Latince ad vermez** — 353 '
              'hastalık seri "yenmez kabak" der, saç dökülmesi '
              'bildirimleri "acı kabak çorbası" ve "spagetti kabağı" der. '
              '**Bir olgu bunun dışındadır:** 2020 Alman olgusu özgün '
              'metninde "bittere Zucchini", yani **acı sakız kabağı** der; '
              'sakız kabağı tanımı gereği *Cucurbita pepo* olduğu için o '
              'olgunun türü belirsiz değildir — kayıt aşağıda Rymal’in '
              'Kaliforniya ve Alabama örnekleri için de aynı çıkarımı '
              'zaten böyle yazıyor. Geri kalanlarda türün *C. pepo* '
              'olduğu bir çıkarımdır, kaynakların yazdığı bir saptama '
              'değil. Latince binom veren tek olgu grubu su '
              'kabağı (*Lagenaria siceraria*) zehirlenmeleridir — bu '
              'sitede ayrı bir kayıt. **Bağımsız aramada *C. maxima* '
              'adıyla anılan bir insan kukurbitasin zehirlenmesi olgusu '
              'bulunamadı.** *C. maxima*’nın kukurbitasin '
              'taşıma yeteneği ise **tür düzeyinde gösterilmiştir**, ama '
              'insan verisiyle değil: kukurbitasin B Δ23-redüktaz enzimi '
              '1968’de doğrudan *C. maxima* meyvesinden izole edilmiştir '
              've aynı enzim 1986’da "Green Hubbard" çeşidinin meyvesinden '
              'ayrıca çalışılmıştır (iki ayrı çalışma). 2019’da PLoS '
              'ONE’da yayımlanan bir çalışma ise '
              '*C. maxima* anacına aşılanan bütün kavun bitkilerinin acı '
              'meyve verdiğini, aşısız olanların vermediğini buldu. '
              'Kültür kabakları kukurbitasinsiz olacak şekilde '
              'ıslah edilmiştir; EMA’nın kendi değerlendirme raporu '
              '"geri mutasyonlar rastgele olur ve bu, zehirli ve acı '
              'meyveli bitkilere yol açabilir" diye yazar. Kanıt düzeyi '
              '"geleneksel".',
        kanit='geleneksel',
        guv='orta',
        etk=[
            ['Bilinen bir etkileşim kaydı yok',
             'Resmî monograflar akraba türe aittir (Cucurbita pepo), bu türe (Cucurbita maxima) değil; oradaki etkileşim bölümü buraya taşınamaz. Bu tür için ölçülmüş bir ilaç etkileşimi çalışması yoktur. Bu, etkileşim olmadığı değil, ölçülmediği anlamına gelir.'],
        ],
        etk_en=[
            ['No interaction on record',
             'The official monographs cover a related species (Cucurbita pepo), not this one (Cucurbita maxima), so their interaction section does not transfer. No drug-interaction study has been carried out for this species. That means it has not been measured, not that none exists.'],
        ],
        guvNot='**Acı tadan kabak yenmez** — tek ve en önemli kural bu. '
               'Kukurbitasin zehirlenmesinde ishal, kusma ve karın ağrısı, '
               'bunlara bağlı sıvı kaybı, tansiyon düşmesi, kalp hızı '
               'artışı, baş ağrısı ve baş dönmesi görülür. 353 hastalık '
               'Fransız serisinde **ölüm ve ağır olgu bildirilmemiştir**, '
               'ama 14 hasta orta şiddetteydi. Kukurbitasin '
               'zehirlenmesinden sonra **saç dökülmesi** iki yayında '
               'bildirilmiştir. Burada dürüst olmak gerekiyor: bu insan '
               'olgularının çoğu Latince ad vermez, veren tek grup su '
               'kabağıdır; **bu olguları *C. maxima*’ya bağlayan bir insan '
               'verisi yoktur.** Buna karşılık '
               '*C. maxima*’nın kukurbitasin taşıma yeteneği enzim ve '
               'aşılama düzeyinde gösterilmiştir, bu yüzden kural türden '
               'bağımsız olarak geçerlidir. Riskin arttığı durumlar: '
               'kendi tohumundan yetiştirilen kabaklar, süs kabaklarıyla '
               'yan yana ekim ve çapraz tozlaşma, sıcak geçen mevsimler. '
               'Kukurbitasinin pişirmeyle bozulmadığını zehir danışma '
               'merkezleri bildirir; **kaynatma ya da fırınlama '
               'koşullarında yapılmış hakemli bir ısıl kararlılık ölçümü '
               'bulunamadı** (kurutma sıcaklığı üzerine ölçümler var). '
               'Dolaylı kanıt şu: kukurbitasin E bir kez '
               '**konservelenmiş** kabakta — Kaliforniya’da konserve '
               'sakız kabağında ve Alabama’da sarı kabakta, ikisi de '
               '*C. pepo* — saptanmıştır, yani ticari ısıl işlemi '
               'atlatmıştır. Güvenlik düzeyi "orta".',
        ilginc='Acılık bazen bitkinin kendisinden değil, altına '
               'aşılandığı kökten gelir: 2019’da yapılan bir çalışmada '
               '*Cucurbita maxima* anacına aşılanan bütün kavun bitkileri '
               'acı meyve verdi, aşısız olanlar vermedi. Yani acı bir '
               'kavun, kavunun değil anacın kimyasını taşıyor olabilir.',
        ek=dict(
            mevsim='Türkiye’de hasat sonbahardadır; meyve kışa dayanıklı '
                   'olduğu için "kışlık kabak" denir.',
            yetisme='Kew’in kayıtlarına göre yayılışı 70 bölgeyi kapsar; '
                    'bu sayı doğallaşmayı da içerir. Tür Güney Amerika '
                    'kökenlidir; Türkiye doğal yayılışta yoktur, tarımı '
                    'ayrıdır ve yaygındır.',
            yoresel='bal kabağı, kestane kabağı',
            karisma='**En önemli karışma süs kabaklarıyladır** — onlar '
                    'yüksek kukurbitasin taşır ve yenmek için '
                    'yetiştirilmez. Kendi tohumundan yetiştirilen '
                    'kabaklarda geri melezleme acılığı geri getirebilir. '
                    'Kabak çekirdeği monografı olan tür *Cucurbita pepo* '
                    'olup ayrı bir kayıttır; bu türün çekirdeği için '
                    'monograf dozu yoktur. Acı su kabağı '
                    '(*Lagenaria siceraria*) ayrı bir türdür ve suyu '
                    'ölümcül zehirlenmelere yol açmıştır.',
        ),
        kaynak=[
            ('Cucurbita maxima Duchesne, World Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:30006538-2'),
            ('G. Le Roux ve ark., “Poisoning by non-edible squash: retrospective series of 353 patients from French Poison Control Centers”, Clinical Toxicology 56(8), 2018',
             'https://pubmed.ncbi.nlm.nih.gov/29323540/'),
            ('P. Assouly, “Hair loss associated with cucurbit poisoning”, JAMA Dermatology 154(5), 2018',
             'https://pubmed.ncbi.nlm.nih.gov/29590275/'),
            ('C. Jung, B. Steuber ve H. Schwörer, “Lebensmittelvergiftung durch Cucurbitacine”, Deutsche Medizinische Wochenschrift 145(14), 2020',
             'https://pubmed.ncbi.nlm.nih.gov/32668470/'),
            ('K. S. Rymal ve ark., “Squash containing toxic cucurbitacin compounds occurring in California and Alabama”, Journal of Food Protection 47(4), 1984',
             'https://pubmed.ncbi.nlm.nih.gov/30921968/'),
            ('S. Zhang ve ark., “Metabolomic analysis of the occurrence of bitter fruits on grafted oriental melon plants”, PLoS ONE 14(10):e0223707, 2019',
             'https://pubmed.ncbi.nlm.nih.gov/31600335/'),
            ('C. H. Azevedo-Meleiro ve D. B. Rodriguez-Amaya, “Qualitative and quantitative differences in carotenoid composition among Cucurbita moschata, Cucurbita maxima, and Cucurbita pepo”, Journal of Agricultural and Food Chemistry 55(10), 2007',
             'https://pubmed.ncbi.nlm.nih.gov/17444652/'),
            ('M. Y. Kim ve ark., “Comparison of the chemical compositions and nutritive values of various pumpkin (Cucurbitaceae) species and parts”, Nutrition Research and Practice 6(1), 2012',
             'https://pubmed.ncbi.nlm.nih.gov/22413037/'),
            ('Avrupa İlaç Ajansı (EMA/HMPC), “Assessment report on Cucurbita pepo L., semen”',
             'https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-cucurbita-pepo-l-semen_en.pdf'),
            ('J. C. Schabort, D. J. Potgieter ve V. de Villiers, “Cucurbitacin B delta 23-reductase from Cucurbita maxima. I. Assay methods, isolation and purification”, Biochimica et Biophysica Acta 151(1), 1968',
             'https://pubmed.ncbi.nlm.nih.gov/5640163/'),
            ('H. W. Dirr, J. C. Schabort ve C. Weitz, “Cucurbitacin delta 23-reductase from the fruit of Cucurbita maxima var. Green Hubbard”, Biochemical Journal 233(3), 1986',
             'https://pubmed.ncbi.nlm.nih.gov/3707515/'),
        ],
        rel=['kabakcekirdegi', 'sukabagi'],
        en=dict(
            name='Winter squash',
            other='Known in Turkish as bal kabağı or kestane kabağı; '
                  'winter squash or Hubbard squash in English. Neither the '
                  'European Medicines Agency nor Türkiye’s TİTCK has a '
                  'monograph for this species. **EMA’s `Cucurbitae semen` '
                  '(pumpkin seed) monograph belongs to *Cucurbita '
                  'pepo*** — a separate record on this site — and does not '
                  'apply to *C. maxima*.',
            part='Fruit flesh and seeds',
            uses=[
                ['South America and worldwide — a winter vegetable',
                 'This is one of the three major cultivated species of the '
                 'gourd family; even EMA’s *C. pepo* assessment report '
                 'notes that "the most popular in Central and Northern '
                 'Europe are Cucurbita pepo L., Cucurbita moschata Duch. '
                 'and Cucurbita maxima Duch." The flesh is eaten cooked '
                 'and the seeds roasted.'],
                ['Nutrition — measured at species level',
                 'A 2007 comparison in the Journal of Agricultural and '
                 'Food Chemistry showed that the carotenoid profiles of '
                 'the three squash species **differ**: β- and α-carotene '
                 'dominate in *C. moschata*, while lutein and β-carotene '
                 'lead in *C. maxima* and *C. pepo*, and violaxanthin '
                 'predominated in one *C. maxima* cultivar examined. A '
                 '2012 study in Nutrition Research and Practice found '
                 'significantly more carbohydrate, protein, fat and fibre '
                 'in the flesh of *C. maxima* than in the other two '
                 'species, and the highest β-carotene content in its '
                 'seeds.'],
            ],
            prep='Winter squash is a food; no official monograph sets an '
                 'accepted dose and this page gives no measure of use. It '
                 'is eaten cooked. **The only rule is a safety rule: a '
                 'squash that tastes bitter is not eaten.** The '
                 'recommendation of the French poison centre series of 353 '
                 'patients is, verbatim, "we recommend disposing of any '
                 'squash with a bitter taste". Taste a very small piece of '
                 'the raw squash, spit it out if it is bitter, and do not '
                 'try to cook a bitter squash.',
            science='The scientific file here splits in two, and **the '
                    'distinction between species is critical.** The bitter '
                    'triterpenoids called cucurbitacins are the source of '
                    'poisoning in this family: in a French poison centre '
                    'series of 353 patients covering 2012–2016 the picture '
                    'was mostly diarrhoea, vomiting and abdominal pain, '
                    'with **no deaths and no severe cases**, and 14 '
                    'patients of moderate severity. **Hair loss** '
                    'following cucurbitacin poisoning is reported in two '
                    'publications: a 2018 short report in JAMA Dermatology '
                    '(by a French author) and a 2023 French conference '
                    'abstract. Care is needed over which species these '
                    'belong to: **most of these human cases give no Latin '
                    'name** — the series of 353 patients says "non-edible '
                    'squash", the hair-loss reports say "bitter-tasting '
                    'pumpkin soup" and "spaghetti squash". **One case is '
                    'an exception:** the 2020 German case says, in its own '
                    'words, "bittere Zucchini", and zucchini is by '
                    'definition *Cucurbita pepo*, so the species there is '
                    'not uncertain — the record draws that same inference '
                    'below for Rymal’s California and Alabama samples. '
                    'For the rest, that these are *C. pepo* is an '
                    'inference, not something the sources state. The only '
                    'group of cases giving a Latin binomial '
                    'is bottle gourd (*Lagenaria siceraria*) poisoning — a '
                    'separate record on this site. **An independent search '
                    'found no human cucurbitacin poisoning case naming '
                    '*C. maxima*.** The '
                    'capacity of *C. maxima* to carry cucurbitacins **has** '
                    'been shown at species level, though not with human '
                    'data: the enzyme cucurbitacin B Δ23-reductase was '
                    'isolated directly from *C. maxima* (Green Hubbard) '
                    'fruit, and a 2019 study in PLoS ONE found that all '
                    'melon plants grafted onto *C. maxima* rootstocks '
                    'produced bitter fruit while ungrafted plants did not. '
                    'Cultivated squashes have been bred to be free of '
                    'cucurbitacins; EMA’s own assessment report states '
                    'that "backmutations occur randomly which may lead to '
                    'plants with toxic and bitter fruits". Evidence level '
                    '"traditional".',
            safety='**A squash that tastes bitter is not eaten** — that is '
                   'the single most important rule. Cucurbitacin poisoning '
                   'brings diarrhoea, vomiting and abdominal pain, with '
                   'the dehydration, low blood pressure, raised heart '
                   'rate, headache and dizziness that follow. In the '
                   'French series of 353 patients **no deaths and no '
                   'severe cases were reported**, though 14 patients were '
                   'of moderate severity. **Hair loss** after cucurbitacin '
                   'poisoning is reported in two publications. Honesty is '
                   'required here: most of these human cases give no Latin '
                   'name, and the only group that does is bottle gourd; '
                   '**no human data ties these cases to *C. maxima*.** The capacity of *C. maxima* '
                   'to carry cucurbitacins has, however, been shown at the '
                   'enzyme and grafting level, so the rule holds '
                   'regardless of species. Risk rises with squashes grown '
                   'from saved seed, with planting beside ornamental '
                   'gourds and cross-pollination, and in hot seasons. '
                   'Poison centres state that cucurbitacin is not '
                   'destroyed by cooking; **no peer-reviewed measurement of '
                   'its heat stability under boiling or baking conditions '
                   'could be found** (measurements on drying temperature do '
                   'exist). The indirect evidence is this: cucurbitacin E '
                   'has once been detected in **canned** squash — in canned '
                   'zucchini in California and yellow squash in Alabama, '
                   'both *C. pepo* — meaning it survived commercial heat '
                   'processing. Safety level '
                   '"moderate".',
            fact='Bitterness sometimes comes not from the plant itself but '
                 'from the root it was grafted onto: in a 2019 study every '
                 'melon plant grafted onto *Cucurbita maxima* rootstock '
                 'produced bitter fruit, while ungrafted plants did not. A '
                 'bitter melon may be carrying the chemistry of the '
                 'rootstock rather than of the melon.',
            season='In Türkiye the harvest is in autumn; the fruit keeps '
                   'through winter, which is why it is called a winter '
                   'squash.',
            habitat='Kew records a range of 70 regions, a figure that '
                    'includes naturalisation. The species originates in '
                    'South America; Türkiye is not in the native range, '
                    'cultivation being a separate and widespread matter.',
            local='bal kabağı, kestane kabağı',
            confusion='**The most important confusion is with ornamental '
                      'gourds**, which carry high cucurbitacin levels and '
                      'are not grown to be eaten. In squashes grown from '
                      'saved seed, backcrossing can bring the bitterness '
                      'back. The species with a pumpkin seed monograph is '
                      '*Cucurbita pepo*, a separate record; there is no '
                      'monograph dose for the seeds of this species. '
                      'Bitter bottle gourd (*Lagenaria siceraria*) is a '
                      'different species whose juice has caused fatal '
                      'poisonings.',
        ),
    ),
    dict(
        yayin='2026-11-27',
        arsiv=True,
        id='limafasulyesi',
        tr='Lima fasulyesi',
        la='Phaseolus lunatus L.',
        taxon='Phaseolus lunatus',
        fam='Fabaceae (baklagiller)',
        diger='Türkçede yerleşik bir adı yoktur; "lima fasulyesi" '
              'buradaki tanımlayıcı addır. İngilizce lima bean ve butter '
              'bean, İspanyolca pallar ve frijol lima. Ne Avrupa İlaç '
              'Ajansı’nın ne de TİTCK’in bu tür için monografı vardır. '
              '**EMA’nın `Phaseoli fructus (sine semine)` monografı '
              '*Phaseolus vulgaris*’e aittir** — bu sitede fasulye adıyla '
              'ayrı bir kayıt — ve *P. lunatus*’a uygulanmaz.',
        bolge=['and', 'kamerika'],
        kat=['besin', 'zehir'],
        kisim='Olgun tane',
        kul=[
            ['And kıyısı — Kolomb öncesi tarım',
             'Phaseolus arkeobotaniğinin derlendiği 2014 tarihli '
             'kaynakta, Peru’nun Chilca yerleşiminden **evcil** '
             '*P. lunatus* baklası bildiriliyor: 5.600 radyokarbon yılı, '
             'yaklaşık 6.400 takvim yılı önce. Aynı kaynak türün **iki '
             'kez, birbirinden bağımsız olarak** evcilleştirildiğini '
             'yazar — biri Mezoamerika’da, biri And bölgesinde.'],
            ['Temel gıda ve protein kaynağı',
             'EFSA’nın 2019 değerlendirmesi lima fasulyesini "ılıman ve '
             'subtropik bölgelerin en yaygın yetiştirilen baklagil '
             'ürünlerinden biri" olarak tanımlar ve manyokla birlikte '
             '"dünyanın bazı bölgelerinde çok sayıda insan için temel '
             'gıda" sayar. Beş Brezilya çeşidinde ölçülen çiğ tane '
             'proteini yüz gramda 19,8–21,3 g aralığındadır.'],
        ],
        haz='**Çiğ tane yenmez.** Dürüst olmak gerekiyor: incelenen '
            'kurumların hiçbirinde (EFSA, FAO/WHO JECFA, Codex, FSANZ) '
            '*lima fasulyesine özgü* resmî bir pişirme talimatı '
            'bulunamadı; Codex’in siyanür azaltma uygulama kodu yalnız '
            'manyoka içindir. Elimizdeki tek ölçülmüş yöntem, beş çeşitle '
            'yapılan 2022 tarihli çalışmadan geliyor ve yöntemi burada '
            'olduğu gibi vermek gerekiyor, çünkü ayrıntısı önemli: '
            '**150 g tane 300 mL damıtık suda 12 saat bekletilir, '
            'bekletme suyuyla birlikte düdüklü tencereye alınır, '
            'ortalama 20 dakika pişirilir ve pişirme suyu taneden '
            'ayrılır.** Burada bir ayrım yapmak gerekiyor: '
            '**ıslatma suyunun dökülmesi bu çalışmanın yönteminde '
            'yoktur** — bekletme suyu tencereye birlikte gidiyor, '
            'dökülen yalnız pişirme suyudur. Islatma suyunu dökmek '
            'güvenliği artırır, ama o bu kaydın kendi ihtiyat kuralıdır, '
            'ölçülmüş yöntemin parçası değildir. Çalışmanın ölçtüğü '
            'azalma **basınç altında** elde edilmiştir; aynı sürenin açık '
            'kapta aynı sonucu vereceğini gösteren bir ölçüm yoktur. '
            'Yazarların kendi özeti azalmayı "yaklaşık iki kat" diye '
            'veriyor, ama tablolarındaki çeşit farkı büyüktür: iki çeşitte '
            'düşüş yalnızca yüzde 5 ile 28 arasındaydı, ve iki çeşitte '
            '**serbest** siyanür pişirmeden sonra bir miktar arttı. '
            'Yazarlar yine de pişirme sonrası serbest siyanürü bütün '
            'çeşitlerde güvenli düzeyde buldu. 2001 tarihli bir başka çalışma yalnız ıslatmanın '
            'yetersiz olduğunu gösteriyor: 9 saat sonunda düşüş yalnızca '
            '%30’du, oysa otoklav ya da kavurma 20 dakikada '
            'saptanamayacak düzeye indirdi. O çalışmanın ıslatması '
            'EFSA’nın aktardığı haliyle **2 °C’de** yapılmıştır '
            '(3, 6 ve 9 saat); oda sıcaklığında aynı sonucu verdiğini '
            'gösteren bir ölçüm bu kayıt için bulunamadı. '
            '**İhtiyat kuralı olarak ıslatma suyu da, pişirme suyu da '
            'dökülür.** Resmî bir monografta kabul edilmiş bir doz '
            'yoktur; bu bir besin kaydıdır.',
        bilim='Lima fasulyesi **siyanojeniktir**: başlıca siyanojenik '
              'glikoziti linamarin, yanında lotaustralindir. Bu, FAO/WHO '
              'ortak uzman komitesinin siyanojenik glikozit monografında '
              'tür düzeyinde tabloya geçmiştir ve EFSA’nın 2019 '
              'değerlendirmesi "bazı çeşitlerin yüksek düzeyde, özellikle '
              'linamarin taşıdığını" yazar. Aynı glikozidi manyokla '
              'paylaşır. **Kardeş tür *P. vulgaris* siyanojenik '
              'değildir** — 2024’te yayımlanan bir çalışma iki türü tam '
              'bu özellik üzerinden karşılaştırır. Derişim aralığı çok '
              'geniştir ve bu kaydın en önemli sayısal gerçeğidir: '
              'FAO/WHO’nun 74. toplantı raporu lima fasulyesini '
              '"saptanamayan düzeyden 3.120 mg HCN/kg’a kadar" diye '
              'verir; EFSA’nın tablosunda 144–167 ve 265–530 mg/kg '
              'değerleri, Avustralya-Yeni Zelanda sürveyinde ise üç '
              'örnekten birinde 32 mg/kg geçiyor. **Yaygın bir iddiayı '
              'burada düzeltmek gerekiyor:** "renkli çeşitler beyazlardan '
              'daha yüksek siyanür taşır" sözü, **Dünya Sağlık '
              'Örgütü’nün Gıda Katkı Maddeleri Dizisi 30**’undaki '
              'siyanojenik glikozitler monografının **Tablo 2**’sinden '
              'geliyor; o tablo Nartey’in 1980 derlemesine dayanır ve '
              'yalnız üç örnek içerir (Java renkli 3.120, Porto Riko '
              'siyah 3.000, Burma beyaz 2.100 mg HCN/kg). Beş Brezilya '
              'çeşidiyle yapılan 2022 '
              'ölçümü bunu desteklemiyor: en düşük değerler pembe '
              '(6,0 mg/kg) ve **beyaz** (7,8 mg/kg) çeşitlerdeydi, en '
              'yüksek değer çizgili bir çeşitteydi (62,8 mg/kg). Yani '
              'belirleyici olan **çeşit ve genotip, renk değil.** '
              'Lektin tarafında da tür ayrımı gerekir: 1983 tarihli '
              'baklagil taraması *P. vulgaris*, *P. coccineus* ve '
              '*P. acutifolius* tohumlarını "bütün hücre tipleriyle '
              'yüksek reaktif ve yüksek toksik" gruba koyarken, lima '
              'fasulyesini yalnız insan ve işlenmiş sıçan '
              'eritrositlerini kümeleyen **ayrı ve daha hafif** bir gruba '
              'koyuyor. Kanıt düzeyi "geleneksel".',
        kanit='geleneksel',
        guv='orta',
        etk=[
            ['Bilinen bir etkileşim kaydı yok',
             'Resmî monograflar akraba türe aittir (Phaseolus vulgaris), bu türe (Phaseolus lunatus) değil; oradaki etkileşim bölümü buraya taşınamaz. Bu tür için ölçülmüş bir ilaç etkileşimi çalışması yoktur. Bu, etkileşim olmadığı değil, ölçülmediği anlamına gelir.'],
        ],
        etk_en=[
            ['No interaction on record',
             'The official monographs cover a related species (Phaseolus vulgaris), not this one (Phaseolus lunatus), so their interaction section does not transfer. No drug-interaction study has been carried out for this species. That means it has not been measured, not that none exists.'],
        ],
        guvNot='**Çiğ tane yenmez; ıslatılır, pişirilir ve suyu '
               'dökülür.** Tane siyanojenik glikozit (linamarin) taşır ve '
               'çiğ halde hidrojen siyanür salar. EFSA insanda akut '
               'siyanür için öldürücü ağızdan dozu kilogram başına '
               '0,5–3,5 mg olarak bildirir ve akut referans dozu '
               'kilogram başına 20 mikrogramdır. Akut siyanür '
               'zehirlenmesinin belirtileri baş ağrısı, baş dönmesi, '
               'huzursuzluk, solunum baskılanması, metabolik asidoz, '
               'bilinç bulanıklığı, koma, havale ve ölümdür. '
               '**Yayımlanmış kaynaklarda lima fasulyesine bağlı, '
               'ayrıntısı verilmiş bir insan zehirlenmesi olgusu '
               'bulunamadı** — EFSA’nın 2019 değerlendirmesinin '
               'özetindeki cümle zehirlenme kaynağı olarak **amigdalin '
               'hazırlıkları, acı badem ve manyoku** sayar ve lima '
               'fasulyesini saymaz; aynı belgenin akut toksisite '
               'özetinde listeye kayısı çekirdeği de girer, ama lima '
               'fasulyesi orada da yoktur. **Ama bu '
               '"zehirlenme olmamış" demek değildir:** Dünya Sağlık '
               'Örgütü’nün **Gıda Katkı Maddeleri Dizisi 65**’inde '
               '(siyanojenik glikozitler, 74. JECFA toplantısının eki) '
               '**Tablo 6**’nın lima fasulyesi satırı iki bölümlüdür ve '
               'yüksek değerleri taşıyan bölüm '
               '**"zehirlenmelere karışmış örnekler"** diye etiketlenmiştir '
               '(2.100–3.120 mg/kg); aynı satırda normal aralık olarak '
               'verilen değerler 144–167 mg/kg’dır (ikisi de '
               'Gupta 1987’den). Yani kaydın yukarıda andığı üst '
               'değerler, kurumun kendi tablosunda zehirlenmeyle '
               'ilişkilendirilmiş örneklere aittir. Kural bu yüzden yalnız '
               'bir ihtiyat kuralı değildir. **Kaynaklarda lima fasulyesi için bir HCN üst '
               'sınırı yoktur**; AB’nin ve Avustralya-Yeni Zelanda’nın '
               'koyduğu sınırlar kayısı çekirdeği, badem ezmesi, '
               'konserve çekirdekli meyve, alkollü içecek ve manyok '
               'ürünleri içindir, lima fasulyesini kapsamaz. '
               '**Yavaş pişirici ve düdüklü tencere uyarısı bu türe ait '
               'değildir:** o uyarı fitohemaglutinin (lektin) '
               'zehirlenmesi için ve *Phaseolus vulgaris*, özellikle '
               'kırmızı barbunya için kurulmuştur; lima fasulyesinin '
               'linamarinine taşınamaz. **Çocuklar için ayrı bir '
               'değerlendirme vardır ve lima fasulyesini adıyla sayar:** '
               'aynı WHO Gıda Katkı Maddeleri Dizisi 65’in '
               '**Tablo 11**’i (s. 274) akut diyet maruziyetini yaşa '
               'göre ayırır ve "2–16 yaş çocuklarda en yüksek akut '
               'diyet maruziyetlerinin elma suyu, keten tohumlu ekmek, '
               'manyok ve lima fasulyesinden geldiğini" yazar. Verilen '
               'değerler 2–16 yaş için **günde 1.170 µg, yani kilogram '
               'başına 31 µg** (90. yüzdelik), 17 yaş ve üstü için günde '
               '4.500 µg, kilogram başına 60 µg’dır (97,5. yüzdelik). '
               'Çocuk değeri, yukarıda anılan **EFSA akut referans '
               'dozunun (kilogram başına 20 µg) üstündedir.** Dürüstlük '
               'payını da vermek gerekiyor: JECFA’nın aynı belgedeki '
               'kendi karşılaştırma ölçütü kilogram başına 90 µg siyanür '
               'eşdeğeri akut referans dozuydu ve ona göre lima '
               'fasulyesinde bir aşım yoktur — o belgede aşım saptananlar '
               'manyok, elma suyu ve acı kayısı çekirdeğidir. Güvenlik '
               'düzeyi "orta".',
        ilginc='Lima fasulyesi aynı bitkinin iki kez, iki ayrı yerde '
               'evcilleştirildiği birkaç üründen biridir: biri '
               'Mezoamerika gen havuzundan, biri And gen havuzundan. '
               '2023’te yayımlanan bir çalışma bunu "yakınsak evrimi '
               'anlamak için mükemmel bir model" diye niteliyor, çünkü '
               'iki evcilleştirmede seçime uğrayan genlerin yalnız küçük '
               'bir bölümü ortaktır — aynı sonuca iki ayrı genetik '
               'yoldan varılmış.',
        ek=dict(
            mevsim='Taneler olgunlaşıp bakla kuruduğunda toplanır; '
                   'Türkiye’de tarımı yaygın değildir.',
            yetisme='Kew’in kayıtlarına göre yayılışı 106 bölgeyi kapsar; '
                    'bunun 17’si doğal, 89’u sonradan girmiş yayılıştır. '
                    'Kew’in verdiği doğal dağılım **Meksika’dan Peru’ya** '
                    'uzanır (Belize, Kolombiya, Kosta Rika, Ekvador, El '
                    'Salvador, Guatemala, Honduras, Meksika’nın altı bölgesi, '
                    'Nikaragua, Panama, Peru); Bolivya, Brezilya ve Arjantin '
                    'doğal yayılışta yoktur. Türkiye de yoktur.',
            yoresel='Türkçede yerleşik bir yöresel adı yok.',
            karisma='**Kardeş tür fasulye (*Phaseolus vulgaris*) ile '
                    'karıştırılmamalıdır:** fasulye siyanojenik değildir, '
                    'lima fasulyesi siyanojeniktir; buna karşılık çiğ '
                    'fasulye zehirlenmesine yol açan fitohemaglutinin en '
                    'yoğun olarak fasulyede, özellikle kırmızı '
                    'barbunyadadır. İki türün pişirme gerekçesi bu yüzden '
                    'aynı değildir, ama ikisi de çiğ yenmez.',
        ),
        kaynak=[
            ('Phaseolus lunatus L., World Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:513918-1'),
            ('EFSA Gıda Zinciri Bulaşanları Paneli (CONTAM), “Evaluation of the health risks related to the presence of cyanogenic glycosides in foods other than raw apricot kernels”, EFSA Journal 17(4):5662, 2019',
             'https://doi.org/10.2903/j.efsa.2019.5662'),
            ('FAO/WHO Gıda Katkı Maddeleri Ortak Uzman Komitesi (JECFA), “Evaluation of certain food additives and contaminants: seventy-fourth report”, WHO Technical Report Series 966, 2011',
             'https://www.inchem.org/documents/jecfa/jecmono/v966je01.pdf'),
            ('FAO/WHO Gıda Katkı Maddeleri Ortak Uzman Komitesi (JECFA), “Cyanogenic glycosides (addendum)”, WHO Food Additives Series 65, 74. toplantı, Dünya Sağlık Örgütü, 2012 (Tablo 6, s. 255–256; Tablo 11, s. 274)',
             'https://www.inchem.org/documents/jecfa/jecmono/v65je01.pdf'),
            ('FAO/WHO Gıda Katkı Maddeleri Ortak Uzman Komitesi (JECFA), “Cyanogenic glycosides”, WHO Food Additives Series 30, Dünya Sağlık Örgütü (Tablo 2, Nartey 1980 derlemesinden)',
             'https://www.inchem.org/documents/jecfa/jecmono/v30je18.htm'),
            ('R. S. Nascimento ve ark., “Cyanide content, nutritional quality, and sensory acceptance of raw and cooked lima bean grain varieties”, Semina: Ciências Agrárias 43(3), 2022',
             'https://doi.org/10.5433/1679-0359.2022v43n3p1317'),
            ('E. O. Adeparusi, “Effect of processing on the nutrients and anti-nutrients of lima bean (Phaseolus lunatus L.) flour”, Nahrung/Food 45(2), 2001',
             'https://pubmed.ncbi.nlm.nih.gov/11379294/'),
            ('G. Grant ve ark., “A survey of the nutritional and haemagglutination properties of legume seeds generally available in the UK”, British Journal of Nutrition 50(2), 1983',
             'https://pubmed.ncbi.nlm.nih.gov/6615758/'),
            ('M. Boter ve I. Diaz, “Contrasting defence mechanisms against spider mite infestation in cyanogenic and non-cyanogenic legumes”, Plant Science 345:112118, 2024',
             'https://pubmed.ncbi.nlm.nih.gov/38776983/'),
            ('D. Lozano-Arce ve ark., “Selection signatures and population dynamics of transposable elements in lima bean”, Communications Biology 6(1):803, 2023',
             'https://pubmed.ncbi.nlm.nih.gov/37532823/'),
            ('P. Gepts, “Beans: origins and development”, Encyclopedia of Global Archaeology, Springer, 2014',
             'https://doi.org/10.1007/978-1-4419-0465-2_2169'),
        ],
        rel=['fasulye', 'manyok'],
        en=dict(
            name='Lima bean',
            other='It has no established Turkish name; "lima fasulyesi" '
                  'is the descriptive name used here. Lima bean or butter '
                  'bean in English, pallar or frijol lima in Spanish. '
                  'Neither the European Medicines Agency nor Türkiye’s '
                  'TİTCK has a monograph for this species. **EMA’s '
                  '`Phaseoli fructus (sine semine)` monograph belongs to '
                  '*Phaseolus vulgaris*** — a separate record on this '
                  'site — and does not apply to *P. lunatus*.',
            part='Mature seed',
            uses=[
                ['The Andean coast — pre-Columbian agriculture',
                 'A 2014 compilation of Phaseolus archaeobotany reports a '
                 '**domesticated** *P. lunatus* pod from the site of '
                 'Chilca in Peru: 5,600 radiocarbon years, roughly 6,400 '
                 'calendar years ago. The same source records that the '
                 'species was domesticated **twice, independently** — once '
                 'in Mesoamerica and once in the Andean region.'],
                ['A staple and a protein source',
                 'EFSA’s 2019 assessment describes the lima bean as "one '
                 'of the most widely cultivated pulse crops in temperate '
                 'and subtropic regions" and, together with cassava, as a '
                 'staple food "for large numbers of people in some regions '
                 'of the world". Raw-grain protein measured across five '
                 'Brazilian varieties ranges from 19.8 to 21.3 g per '
                 '100 g.'],
            ],
            prep='**Raw seeds are not eaten.** Honesty is required here: '
                 'no cooking instruction *specific to the lima bean* could '
                 'be found from any of the bodies examined (EFSA, FAO/WHO '
                 'JECFA, Codex, FSANZ); Codex’s code of practice for '
                 'reducing cyanide covers cassava only. The one measured '
                 'method available comes from a 2022 study of five '
                 'varieties, and its method has to be given as it stands, '
                 'because the detail matters: **150 g of grain is soaked '
                 'in 300 ml of distilled water for 12 hours, taken into a '
                 'pressure cooker together with the soaking water, cooked '
                 'for an average of 20 minutes, and the broth then '
                 'separated from the grains.** A distinction is needed '
                 'here: **discarding the soaking water is not part of '
                 'that study’s method** — the soaking water goes into '
                 'the pot with the grain, and only the cooking broth is '
                 'discarded. Discarding the soaking water does improve '
                 'safety, but it is this record’s own precaution, not '
                 'part of the measured method. The reduction that '
                 'study measured was obtained **under pressure**; there is '
                 'no measurement showing that the same time in an open pot '
                 'gives the same result. The authors’ own summary puts the '
                 'reduction at "approximately 2 times", but the variation '
                 'between varieties in their tables is large: in two '
                 'varieties the fall was only 5 to 28 per cent, and in two '
                 'varieties **free** cyanide rose somewhat after cooking. '
                 'The authors nonetheless found free cyanide at safe levels '
                 'in all varieties after cooking. A 2001 study '
                 'shows that soaking alone is not enough: after 9 hours '
                 'the reduction was only 30%, whereas autoclaving or '
                 'toasting brought levels below detection in 20 minutes. '
                 'The soaking in that study was done, as EFSA reports it, '
                 '**at 2 °C** (for 3, 6 and 9 hours); no measurement '
                 'showing the same result at room temperature could be '
                 'found for this record. **As a precaution, both the '
                 'soaking water and the cooking water are discarded.** No '
                 'official monograph sets an accepted dose; this is a '
                 'food record.',
            science='The lima bean is **cyanogenic**: its principal '
                    'cyanogenic glycoside is linamarin, alongside '
                    'lotaustralin. This is recorded at species level in '
                    'the FAO/WHO joint expert committee’s monograph on '
                    'cyanogenic glycosides, and EFSA’s 2019 assessment '
                    'notes that "some cultivars have high levels of CNGs, '
                    'in particular linamarin". It shares that glycoside '
                    'with cassava. **Its sister species *P. vulgaris* is '
                    'not cyanogenic** — a 2024 study compares the two on '
                    'exactly this trait. The concentration range is very '
                    'wide, and that is the most important number on this '
                    'page: the FAO/WHO 74th report gives lima beans as '
                    '"not detected to 3120 mg/kg" expressed as HCN; EFSA’s '
                    'table carries values of 144–167 and 265–530 mg/kg, '
                    'while an Australian-New Zealand survey found 32 mg/kg '
                    'in one of three samples. **A common claim needs '
                    'correcting here:** the idea that coloured varieties '
                    'carry more cyanide than white ones comes from '
                    '**Table 2 of the cyanogenic glycosides monograph in '
                    'WHO Food Additives Series 30**; that table rests on '
                    'Nartey’s 1980 compilation and holds only three '
                    'samples (Java coloured 3,120; Puerto Rico black '
                    '3,000; Burma white 2,100 mg HCN/kg). A 2022 '
                    'measurement of five Brazilian varieties does not '
                    'support it: the lowest values were in the pink '
                    '(6.0 mg/kg) and **white** (7.8 mg/kg) varieties, and '
                    'the highest in a striped one (62.8 mg/kg). What '
                    'decides is **variety and genotype, not colour.** The '
                    'lectin side also needs a species distinction: a 1983 '
                    'survey of legume seeds placed *P. vulgaris*, '
                    '*P. coccineus* and *P. acutifolius* in a group '
                    '"highly reactive with all cell types and also highly '
                    'toxic", while putting the lima bean in a **separate '
                    'and milder** group that agglutinated only human and '
                    'pronase-treated rat erythrocytes. Evidence level '
                    '"traditional".',
            safety='**Raw seeds are not eaten; they are soaked, cooked and '
                   'the water discarded.** The seed '
                   'carries the cyanogenic glycoside linamarin and '
                   'releases hydrogen cyanide when raw. EFSA reports the '
                   'acute lethal oral dose of cyanide in humans as '
                   '0.5–3.5 mg/kg body weight, with an acute reference '
                   'dose of 20 µg/kg bw. The signs of acute cyanide '
                   'poisoning are headache, vertigo, agitation, '
                   'respiratory depression, metabolic acidosis, confusion, '
                   'coma, convulsions and death. **No human poisoning '
                   'case from lima beans with published detail could be '
                   'found** — the summary sentence of EFSA’s 2019 '
                   'assessment lists **amygdalin preparations, bitter '
                   'almonds and cassava** as the sources of poisoning '
                   'cases and does not list the lima bean; the acute '
                   'toxicity summary in the same document adds apricot '
                   'kernels to that list, but the lima bean is absent '
                   'there too. **But that does not mean no '
                   'poisonings have occurred:** in **Table 6 of WHO Food '
                   'Additives Series 65** (cyanogenic glycosides, '
                   'addendum to the 74th JECFA meeting) the lima bean row '
                   'has two parts, and the part carrying the high values '
                   'is labelled **"samples incriminated in poisonings"** '
                   '(2,100–3,120 mg/kg), while the values given in the '
                   'same row as the normal range are 144–167 mg/kg (both '
                   'from Gupta 1987). The upper figures cited '
                   'above therefore belong, in that body’s own table, to '
                   'samples linked with poisonings. The rule is thus not '
                   'merely one of precaution. **The '
                   'sources set no maximum HCN level for lima beans**; the '
                   'limits set by the EU and by Australia-New Zealand '
                   'cover apricot kernels, marzipan, canned stone fruit, '
                   'alcoholic drinks and cassava products, and do not '
                   'include the lima bean. **The warning about cooking at '
                   'low temperature in a slow cooker does not belong to '
                   'this species:** that warning was framed for '
                   'phytohaemagglutinin (lectin) poisoning and for '
                   '*Phaseolus vulgaris*, especially red kidney beans, and '
                   'cannot be carried over to the lima bean’s linamarin. '
                   '(There is no such warning for the pressure cooker; on '
                   'the contrary, that is the method actually measured.) '
                   '**Children have been assessed separately, and the '
                   'lima bean is named:** **Table 11 of the same WHO Food '
                   'Additives Series 65** (p. 274) splits acute dietary '
                   'exposure by age and states that "the highest acute '
                   'dietary exposures for children 2–16 years of age '
                   'were from apple juice, bread containing linseed, '
                   'cassava and lima beans". The figures given are '
                   '**1,170 µg/day, or 31 µg/kg bw** for children 2–16 '
                   '(90th percentile), and 4,500 µg/day, or 60 µg/kg bw, '
                   'for adults 17 and over (97.5th percentile). The '
                   'figure for children is **above the EFSA acute '
                   'reference dose of 20 µg/kg bw cited above.** The fair '
                   'counterpoint belongs here too: JECFA’s own benchmark '
                   'in that same document was an acute reference dose of '
                   '90 µg/kg bw as cyanide equivalents, and against that '
                   'there is no exceedance for lima beans — the '
                   'exceedances identified in that document are for '
                   'cassava, apple juice and bitter apricot kernels. '
                   'Safety level "moderate".',
            fact='The lima bean is one of the few crops domesticated '
                 'twice in two different places: once from the '
                 'Mesoamerican gene pool and once from the Andean. A 2023 '
                 'study calls it "an excellent model to understand '
                 'convergent evolution", because only a small share of the '
                 'genes under selection is shared between the two gene '
                 'pools — the same outcome was reached by two separate '
                 'genetic routes.',
            season='The seeds are gathered when ripe and the pods have '
                   'dried; the crop is not widely grown in Türkiye.',
            habitat='Kew records a range of 106 regions, of which 17 are '
                    'native and 89 introduced. The native distribution Kew '
                    'gives runs **from Mexico to Peru** (Belize, Colombia, '
                    'Costa Rica, Ecuador, El Salvador, Guatemala, Honduras, '
                    'six regions of Mexico, Nicaragua, Panama, Peru); '
                    'Bolivia, Brazil and Argentina are not in the native '
                    'range, and neither is Türkiye.',
            local='No established local name in Turkish.',
            confusion='**It should not be confused with its sister '
                      'species, the common bean (*Phaseolus vulgaris*):** '
                      'the common bean is not cyanogenic and the lima bean '
                      'is, while the phytohaemagglutinin that causes raw '
                      'bean poisoning is most concentrated in the common '
                      'bean, especially red kidney beans. The two species '
                      'therefore have different reasons for being cooked, '
                      'but neither is eaten raw.',
        ),
    ),
    dict(
        yayin='2026-11-27',
        arsiv=True,
        id='rocoto',
        tr='Rocoto',
        la='Capsicum pubescens Ruiz & Pav.',
        taxon='Capsicum pubescens',
        fam='Solanaceae (patlıcangiller)',
        diger='Türkçede adı yoktur. And ülkelerinde rocoto ve locoto; '
              'Meksika’da manzano ve perón. Ne Avrupa İlaç Ajansı’nın ne '
              'de TİTCK’in bu tür için monografı vardır. **EMA’nın '
              '`Capsici fructus` monografı *Capsicum annuum* L. var. '
              '*minimum* ile *Capsicum frutescens*’in küçük meyveli '
              'çeşitlerine aittir** — bu sitede acı biber adıyla ayrı bir '
              'kayıt — ve *C. pubescens* o monografın kapsamı dışındadır.',
        bolge=['and'],
        kat=['besin'],
        kisim='Olgun meyve',
        kul=[
            ['And’lar — mutfak biberi',
             'Tür And ülkelerinde yüksek rakımda yetiştirilir ve kalın '
             'etli meyvesi doldurularak (rocoto relleno) ya da sos '
             'yapılarak kullanılır. Bolivya’da ve Peru’nun güneyinde '
             'locoto adıyla geçer.'],
            ['Öteki biberlerden ayrılığı',
             'Plants dergisinde 2022’de yayımlanan genomik çalışma türü '
             'şöyle tanımlar: "öteki kültür biberlerinin aksine bu tür '
             'yalnızca bir kültür bitkisi olarak bilinir ve bugüne dek '
             'yabanda bulunmamıştır". 2024’te yayımlanan devam çalışması '
             'da "yabandan bilinmiyor ve yalnızca kültür bitkisi olarak '
             'var" diyor; kökenini orta-batı Bolivya yükseklerine '
             'koyuyor ve olası yabani atalarını *C. eximium* ile '
             '*C. cardenasii* olarak sayıyor. Belirgin tüylülüğü, büyük '
             'kahverengi-siyah tohumları ve çoğunlukla mor çiçekleri onu '
             'öteki biberlerden ayırır.'],
        ],
        haz='Rocoto bir besindir; resmî bir monografta kabul edilmiş bir '
            'doz yoktur ve bu sayfa bir kullanım ölçüsü vermez. Meyve '
            'pişirilerek, doldurularak ya da sos olarak yenir. '
            'Hazırlarken deri teması tekrarlanıyorsa eldiven iyi olur: '
            'BfR, biber meyvesiyle yinelenen deri temasında kontakt '
            'dermatit bildirildiğini yazar. Acı biber sosları küçük '
            'çocukların ulaşamayacağı yerde tutulur.',
        bilim='**Bu tür için insanda yapılmış tek bir güvenlik çalışması, '
              'olgu sunumu ya da toksikoloji verisi yoktur**; aşağıdaki '
              'güvenlik bilgisinin tamamı kapsaisin bileşiği ya da '
              '*Capsicum* cinsi düzeyindedir. Türe özgü olan şey '
              'acılık ölçümüdür: 2026’da yayımlanan çalışma 78 Peru And '
              'aksesyonunda toplam kapsaisinoidi ortalama 2.161 µg/g '
              '(kuru ağırlık) ve Scoville değerini ortalama 34.509, '
              'aralığı **6.814–83.961 SHU** olarak ölçtü. Aynı çalışma '
              'türün biyokimyasal imzasını "dihidrokapsaisin baskın" '
              'olarak tanımlıyor ve bunu *C. chinense* ile '
              '*C. frutescens*’in kapsaisin baskın örüntüsünün karşısına '
              'koyuyor. 2011’de yayımlanan bir başka çalışma ají ve '
              'rocoto aksesyonlarını birlikte değerlendirip "*C. '
              'chinense* ile karşılaştırıldığında hafif acı" der; iki '
              'sayı doğrudan karşılaştırılamaz, çünkü ağırlık temelleri '
              'farklıdır ve o aralık iki türü birlikte kapsar. Aynı '
              'çalışmanın türe özgü ve ilginç bulgusu aromadadır: '
              'rocotonun kokusu ağırlıkla metoksipirazinlerden gelir ve '
              'meyve ayrıca belirgin bir **salatalık kokusu** taşır. '
              'Kanıt düzeyi "geleneksel" — bu bir besin kaydıdır, bir '
              'tedavi iddiası taşımaz.',
        kanit='geleneksel',
        guv='orta',
        etk=[
            ['Bilinen bir etkileşim kaydı yok',
             'Resmî monograflar akraba türe aittir (Capsicum annuum ve C. frutescens), bu türe (Capsicum pubescens) değil; oradaki etkileşim bölümü buraya taşınamaz. O monograf da kendi türü için "etkileşim çalışması yapılmamıştır" der. Bu tür için ölçülmüş bir ilaç etkileşimi çalışması yoktur. Bu, etkileşim olmadığı değil, ölçülmediği anlamına gelir.'],
        ],
        etk_en=[
            ['No interaction on record',
             'The official monographs cover a related species (Capsicum annuum and C. frutescens), not this one (Capsicum pubescens), so their interaction section does not transfer. That monograph itself states that no interaction studies have been performed for its own species. No drug-interaction study has been carried out for this species. That means it has not been measured, not that none exists.'],
        ],
        guvNot='Acılık bir güvenlik konusudur ve aşağıdaki veri '
               '**kapsaisin bileşiği ile *Capsicum* cinsi düzeyindedir; '
               'bu türe özgü insan verisi yoktur.** Almanya Federal Risk '
               'Değerlendirme Enstitüsü (BfR) 2024 görüşünde "çok acı '
               'yiyeceklerin geleneksel tüketimiyle ulaşılabilen alım '
               'düzeylerinde bile mide mukozası hasarı riskinin artmış '
               'sayılabileceği" sonucuna varıyor; belirtiler üst sindirim '
               'yolunda yanma, mide ekşimesi ve reflüden bulantı, kusma, '
               'karın ve göğüs ağrısına uzanıyor, yüksek alımda soğuk '
               'terleme, tansiyon değişiklikleri ve baş dönmesi gibi '
               'dolaşım yakınmaları da olabiliyor. Aynı kurum 0,5–1 mg '
               'kapsaisinoidin hafif istenmeyen etkilere, 170 mg '
               'dolayındaki alımların belirgin etkilere yol açmasının '
               'beklendiğini yazıyor ve **AB’de ve Almanya’da gıdadaki '
               'kapsaisinoitler için yasal bir üst sınır bulunmadığını** '
               'belirtiyor. Bu görüş kullanılan türler arasında '
               '*Capsicum pubescens*’i adıyla sayar. '
               '**Çocuklar en duyarlı gruptur:** BfR 2023 '
               'bilgilendirmesinde "çocuklar acı biber ürünlerine '
               'özellikle duyarlıdır" deniyor ve küçük çocuklarda biber '
               'hazırlıklarının yutulmasına bağlı ciddi zehirlenmelerin '
               'uluslararası literatürde tanımlandığı kaydediliyor; acı '
               'sosların küçük çocukların ulaşamayacağı yerde tutulması '
               'öneriliyor. **İki BfR sayısı bu sayfada yan yana durduğu '
               'için hangisinin hangi belgeden geldiğini yazmak '
               'gerekiyor.** Yukarıdaki 0,5–1 mg ve 170 mg değerleri '
               'BfR’nin **2024 tarihli 027/2024 sayılı görüşünden**dir; '
               'o görüş "anılan belirtilerin üstünde ortaya çıktığı '
               'belirli bir dozun türetilmesinin olanaklı olmadığını" '
               'açıkça yazar ve kilogram başına bir tolere edilen değer '
               'vermez. Yetişkinin bir yemekte geleneksel olarak tolere '
               'ettiği acılığı "en çok kilogram başına 5 mg kapsaisin, '
               'yani 60 kiloluk bir yetişkin için 300 mg" diye veren sayı '
               'başka ve daha eski bir belgedendir: BfR’nin **18 Ekim '
               '2011 tarihli 053/2011 sayılı görüşü** ("Too hot isn’t '
               'healthy"). İki sayı 13 yıl arayla iki ayrı belgeden '
               'geliyor ve kurum bunları birbiriyle uzlaştırmamıştır: '
               '2011 belgesi 300 mg’ı *geleneksel olarak kabul edilen* '
               'tüketimin tavanı sayar, 2024 belgesi 170 mg dolayında '
               '*belirgin etki* bekler. Bu sayfa ikisini de verir ve '
               'birini öteki yerine koymaz. Kore’de yapılan maruziyet '
               'değerlendirmesi günlük ortalama alımı 3,25 mg bulmuş ve '
               'uzun süreli yinelenen tüketim için 30 mg’ı üst tolere '
               'edilebilir doz olarak önermiş; aynı derleme düşük '
               'dozların bile (5 mg altı) sağlıklı kişilerde akut karın '
               'ağrısı yapabildiğini ve **reflü hastalarında yakınmaları '
               'artırdığını** aktarıyor. Göz ve mukoza temasından '
               'kaçınılır, hazırladıktan sonra eller yıkanır. Yinelenen '
               'deri temasında kontakt dermatit bildirilmiştir. '
               'Güvenlik düzeyi "orta".',
        ilginc='Rocoto, evcil biberler arasında garip bir yerde durur: '
               'yabanda hiç bulunmamıştır ve yalnızca bir kültür bitkisi '
               'olarak vardır — yani yabani atası hâlâ kesin olarak '
               'bilinmiyor. Bir de kokusu şaşırtır: aroma çalışması '
               'meyvede belirgin bir salatalık kokusu saptamıştır.',
        ek=dict(
            mevsim='Meyveler olgunlaşınca toplanır; Türkiye’de tarımı '
                   'yoktur.',
            yetisme='Kew’in kayıtlarına göre yayılışı 11 bölgeyi kapsar: '
                    'Bolivya, Kolombiya, Kosta Rika, Ekvador, Guatemala, '
                    'Honduras, Meksika’nın iki bölgesi, Peru, Venezuela '
                    've Java. Yerli alanı "Peru’dan Bolivya’ya" olarak '
                    'kaydedilmiştir; Türkiye’de yetişmez. Tür soğuğa '
                    'öteki biberlerden daha dayanıklıdır ve yüksek '
                    'rakımda yetiştirilir.',
            yoresel='Türkçe adı yok. Yerel adları: rocoto, locoto, '
                    'manzano, perón.',
            karisma='**Acı biberle (*Capsicum annuum* var. *minimum*) '
                    'karıştırılmamalıdır:** EMA monografı o **varyeteye** '
                    've ayrıca *Capsicum frutescens*’in küçük meyveli '
                    'çeşitlerine aittir, bu türe değil; monografın doz ve '
                    'kullanım bilgileri buraya uygulanmaz. Türkçe '
                    'sayfada da belirtmek gerekir: bu tür için ne EMA’nın '
                    'ne TİTCK’in monografı vardır. Rocotoyu ayırt eden '
                    'özellikler tüylü yaprak, mor çiçek ve büyük '
                    'kahverengi-siyah tohumdur; öteki biberlerin tohumu '
                    'açık sarıdır.',
        ),
        kaynak=[
            ('Capsicum pubescens Ruiz & Pav., World Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:814839-1'),
            ('N. E. Palombo ve C. Carrizo García, “Geographical patterns of genetic variation in locoto chile (Capsicum pubescens) in the Americas inferred by genome-wide data analysis”, Plants 11(21):2911, 2022',
             'https://pubmed.ncbi.nlm.nih.gov/36365364/'),
            ('N. E. Palombo, H. Weiss-Schneeweiss ve C. Carrizo García, “Evolutionary relationships, hybridization and diversification under domestication of the locoto chile (Capsicum pubescens) and its wild relatives”, Frontiers in Plant Science 15:1353991, 2024',
             'https://pubmed.ncbi.nlm.nih.gov/38463568/'),
            ('H. Kollmannsberger ve ark., “Volatile and capsaicinoid composition of ají (Capsicum baccatum) and rocoto (Capsicum pubescens), two Andean species of chile peppers”, Journal of the Science of Food and Agriculture 91(9), 2011',
             'https://pubmed.ncbi.nlm.nih.gov/21445890/'),
            ('BfR (Almanya Federal Risk Değerlendirme Enstitüsü), Görüş 027/2024, “High capsaicin levels can harbour health risks”, 2024',
             'https://www.bfr.bund.de/cm/349/high-capsaicin-levels-can-harbour-health-risks.pdf'),
            ('BfR (Almanya Federal Risk Değerlendirme Enstitüsü), Görüş 053/2011, “Too hot isn’t healthy — foods with very high capsaicin concentrations can damage health”, 18 Ekim 2011',
             'https://www.bfr.bund.de/cm/349/too-hot-isnt-healthy-foods-with-very-high-capsaicin-concentrations-can-damage-health.pdf'),
            ('BfR (Almanya Federal Risk Değerlendirme Enstitüsü), Bilgilendirme 39/2023, “Trial by fire: extremely spicy food can be particularly harmful to children’s health”, 2023',
             'https://www.bfr.bund.de/cm/349/trial-by-fire-extremely-spicy-food-can-be-particularly-harmful-to-children-s-health.pdf'),
            ('Y. Kwon, “Estimation of dietary capsaicinoid exposure in Korea and assessment of its health effects”, Nutrients 13(7):2461, 2021',
             'https://pubmed.ncbi.nlm.nih.gov/34371974/'),
            ('E. L. Salas-Zeta ve ark., “Comprehensive morpho-functional profiling of Peruvian Andean Capsicum pubescens germplasm”, Plants 15(2), 2026',
             'https://pubmed.ncbi.nlm.nih.gov/41600094/'),
        ],
        rel=['acibiber', 'domates'],
        en=dict(
            name='Rocoto',
            other='It has no Turkish name. Rocoto and locoto in the '
                  'Andean countries; manzano and perón in Mexico. Neither '
                  'the European Medicines Agency nor Türkiye’s TİTCK has a '
                  'monograph for this species. **EMA’s `Capsici fructus` '
                  'monograph belongs to *Capsicum annuum* L. var. '
                  '*minimum* and to small-fruited varieties of *Capsicum '
                  'frutescens*** — a separate record on this site — and '
                  '*C. pubescens* falls outside its scope.',
            part='Ripe fruit',
            uses=[
                ['The Andes — a kitchen pepper',
                 'The species is grown at high altitude across the Andean '
                 'countries, where its thick-fleshed fruit is stuffed '
                 '(rocoto relleno) or made into sauce. In Bolivia and '
                 'southern Peru it goes by the name locoto.'],
                ['What sets it apart from other peppers',
                 'A 2022 genomic study in Plants describes the species '
                 'this way: "unlike other cultivated chiles, this species '
                 'is known only as a cultigen and has not been found in '
                 'the wild so far". A 2024 follow-up likewise states that '
                 'it "is not known from the wild and exists only as a '
                 'cultigen", places its centre of origin in the '
                 'central-western Bolivian highlands and names '
                 '*C. eximium* and *C. cardenasii* as putative wild '
                 'ancestors. Its marked pubescence, large brown-black '
                 'seeds and mostly purple flowers distinguish it from '
                 'other peppers.'],
            ],
            prep='Rocoto is a food; no official monograph sets an accepted '
                 'dose and this page gives no measure of use. The fruit is '
                 'eaten cooked, stuffed or as a sauce. Gloves are wise if '
                 'skin contact is repeated: BfR notes that contact '
                 'dermatitis has been described with repeated skin contact '
                 'with chilli fruits. Hot chilli sauces are kept out of '
                 'reach of small children.',
            science='**There is not a single human safety study, case '
                    'report or toxicology dataset for this species**; all '
                    'the safety information below sits at the level of the '
                    'capsaicin compound or of the *Capsicum* genus. What '
                    'is species-specific is the measurement of pungency: a '
                    '2026 study of 78 Peruvian Andean accessions measured '
                    'total capsaicinoids at a mean of 2,161 µg/g (dry '
                    'weight) and Scoville values at a mean of 34,509, with '
                    'a range of **6,814–83,961 SHU**. The same work '
                    'describes the species’ biochemical signature as '
                    '"dihydrocapsaicin-dominant", setting it against the '
                    'capsaicin-predominant pattern of *C. chinense* and '
                    '*C. frutescens*. A 2011 study assessed ají and rocoto '
                    'accessions together and called them "mildly pungent '
                    'compared with *C. chinense*"; the two sets of figures '
                    'cannot be compared directly, because the weight bases '
                    'differ and that range covers both species together. '
                    'The same study’s species-specific and more curious '
                    'finding is in the aroma: the smell of rocoto comes '
                    'mainly from methoxypyrazines, and the fruit also '
                    'carries a distinct **cucumber odour**. Evidence level '
                    '"traditional" — this is a food record and carries no '
                    'therapeutic claim.',
            safety='Pungency is a safety matter, and the data below sits '
                   '**at the level of the capsaicin compound and the '
                   '*Capsicum* genus; there is no human data specific to '
                   'this species.** In its 2024 opinion, Germany’s Federal '
                   'Institute for Risk Assessment (BfR) concludes that "an '
                   'increased risk of gastric mucosal damage can be '
                   'assumed even with intake levels that can be achieved '
                   'through the traditional consumption of very spicy '
                   'foods"; the symptoms run from burning in the upper '
                   'gastrointestinal tract, heartburn and reflux to '
                   'nausea, vomiting and abdominal and chest pain, with '
                   'circulatory complaints such as cold sweats, blood '
                   'pressure changes and dizziness at high intakes. The '
                   'same body writes that 0.5–1 mg of capsaicinoids can '
                   'lead to mild undesired effects and that pronounced '
                   'adverse effects are to be expected around 170 mg, and '
                   'notes that **there are no legally established maximum '
                   'levels for capsaicinoids in food in the European Union '
                   'or Germany.** That opinion names *Capsicum pubescens* '
                   'among the species in use. **Children are the most '
                   'sensitive group:** a 2023 BfR communication states '
                   'that "children are particularly sensitive to hot '
                   'chilli products" and records that serious poisonings '
                   'in young children from ingesting chilli preparations '
                   'have been described in the international literature, '
                   'recommending that hot sauces be kept out of their '
                   'reach. **Two BfR figures stand side by side on this '
                   'page, so it has to be said which comes from which '
                   'document.** The 0.5–1 mg and 170 mg figures above are '
                   'from BfR **Opinion 027/2024**, which states plainly '
                   'that "it is not possible to derive a specific dose '
                   'above which the symptoms mentioned occur" and gives '
                   'no tolerated value per kilogram. The figure that puts '
                   'the spiciness an adult traditionally tolerates in a '
                   'meal at "a maximum of one 5 mg dose of capsaicin per '
                   'kg of body weight", corresponding to "an intake of '
                   '300 mg of capsaicin in one meal by an adult weighing '
                   '60 kg", comes from a different and older document: '
                   'BfR **Opinion 053/2011 of 18 October 2011** ("Too hot '
                   'isn’t healthy"). The two figures come from two '
                   'documents 13 years apart and the body has not '
                   'reconciled them: the 2011 opinion treats 300 mg as '
                   'the ceiling of *traditionally accepted* consumption, '
                   'while the 2024 opinion expects *pronounced effects* '
                   'around 170 mg. This page gives both and substitutes '
                   'neither for the other. An exposure '
                   'assessment in Korea found a mean daily intake of '
                   '3.25 mg and proposed 30 mg as the maximum tolerable '
                   'dose for long-term repeated consumption; the same '
                   'review reports that even low doses (under 5 mg) can '
                   'cause acute abdominal pain in healthy people and '
                   '**aggravate symptoms in those with reflux.** Contact '
                   'with the eyes and mucous membranes is avoided, and '
                   'hands are washed after preparation. Contact dermatitis '
                   'has been reported with repeated skin contact. Safety '
                   'level "moderate".',
            fact='Rocoto occupies an odd place among the domesticated '
                 'peppers: it has never been found in the wild and exists '
                 'only as a cultigen, so its wild ancestor is still not '
                 'firmly known. Its smell surprises too — an aroma study '
                 'found a distinct cucumber note in the fruit.',
            season='The fruits are picked as they ripen; the crop is not '
                   'grown in Türkiye.',
            habitat='Kew records a range of 11 regions: Bolivia, '
                    'Colombia, Costa Rica, Ecuador, Guatemala, Honduras, '
                    'two regions of Mexico, Peru, Venezuela and Java. Its '
                    'native range is recorded as "Peru to Bolivia"; it '
                    'does not grow in Türkiye. The species tolerates cold '
                    'better than other peppers and is grown at altitude.',
            local='No Turkish name. Local names: rocoto, locoto, manzano, '
                  'perón.',
            confusion='**It should not be confused with the chilli pepper '
                      '(*Capsicum annuum* var. *minimum*):** that species '
                      'has an EMA monograph and this one does not, and the '
                      'monograph’s dosage and usage information does not '
                      'apply here. The features that identify rocoto are '
                      'hairy leaves, purple flowers and large brown-black '
                      'seeds; the seeds of other peppers are pale yellow.',
        ),
    ),
    dict(
        yayin='2026-11-27',
        arsiv=True,
        id='huacatay',
        tr='Huacatay',
        la='Tagetes minuta L.',
        taxon='Tagetes minuta',
        fam='Asteraceae (papatyagiller)',
        diger='Türkçede yerleşik bir adı yoktur; And ülkelerinde '
              'huacatay, chinchilla ve suico, İngilizce southern '
              'marigold. Ne Avrupa İlaç Ajansı’nın ne de TİTCK’in bu tür '
              'için monografı vardır — **ama bu "hiçbir kurum belgesinde '
              'yok" demek değildir:** tür AB kozmetik mevzuatıyla '
              'düzenlenmiştir ve fototoksisite gerekçesiyle '
              'kısıtlanmıştır. Türkiye’de doğallaşmış yabancı bitki '
              'olarak kayıtlıdır.',
        bolge=['and'],
        kat=['besin', 'sifa'],
        kisim='Yapraklı dallar',
        kul=[
            ['And mutfağı — huacatay',
             'Journal of Ethnopharmacology’de 2021’de yayımlanan çalışma '
             'türü şöyle tanıtır: "*Tagetes minuta* ‘Huacatay’ Güney '
             'Amerika’ya özgü bir türdür ve geleneksel tıpta eski '
             'çağlardan beri mide ve bağırsak rahatsızlıklarına karşı '
             'kullanılmıştır". And mutfağında taze yaprak sos ve çorbaya '
             'girer.'],
            ['Güney Amerika — sindirim için demleme',
             '2018’de Molecules’da yayımlanan *Tagetes* derlemesi, '
             'Arjantin, Bolivya, Brezilya, Paraguay ve Peru’da '
             '*T. minuta* demleme ve kaynatmalarının sindirim kolaylaştırıcı, '
             'iştah açıcı, safra söktürücü, gaz giderici, mide '
             'yatıştırıcı, ishal kesici ve kurt düşürücü sayıldığını '
             'kaydeder.'],
        ],
        haz='Resmî bir tıbbi monografta kabul edilmiş bir doz yoktur. '
            'Mutfakta taze yaprak kullanılır. **Uçucu yağ deriye '
            'seyreltilmeden sürülmez ve güneşe çıkılacaksa hiç '
            'kullanılmaz** — gerekçesi aşağıdaki fototoksisite '
            'bölümüdür. AB kozmetik mevzuatının koyduğu sınırlar '
            'kozmetik ürünler içindir, bir kullanım önerisi değildir: '
            'deride kalan ürünlerde en çok %0,01, durulanan ürünlerde en '
            'çok %0,1, ve özütün alfa-tertiyenil içeriği %0,35’i '
            'aşmamak kaydıyla. **Organ ayrımını belirtmek gerekiyor:** '
            'mevzuatın adlandırdığı kalemler *Tagetes minuta* **çiçek** '
            'özütü ve **çiçek** yağıdır ("flower extract", "flower '
            'oil"); bu kaydın kullanılan kısmı ise yapraklı dallardır. '
            'Yüzdeler bu yüzden doğrudan yaprak hazırlıklarının yasal '
            'sınırı değildir — ama fototoksisitenin sorumlusu olan '
            'alfa-tertiyenil yaprakta da bulunur, 2022’de yapraktan '
            'izole edilmiştir, bu yüzden uyarı yaprak için de geçerlidir. '
            'Aynı mevzuat **güneş koruyucu ürünlerde '
            've UV’ye maruz kalmak için pazarlanan ürünlerde '
            'kullanılmasını yasaklar.**',
        bilim='**İnsanda etkililik gösteren hiçbir çalışma yoktur.** '
              '2017’de yayımlanan sistematik derleme türün antimikrobiyal '
              'etkinliğini inceledi ve bulguların "gelecekteki hayvan ve '
              'klinik çalışmalarda yinelenerek kanıtlanması gerektiğini" '
              'yazdı. 2021 tarihli çalışmada iltihap giderici etki '
              '**tüp içi** gösterilmiştir (hücre hatlarında, IC50 '
              '59,72–66,42 µg/mL); insanda gösterilmiş değildir. '
              'Böceklere ve kenelere karşı bulgular hayvan ve veteriner '
              'saha düzeyindedir. Uçucu yağ bileşimi **aşırı '
              'değişkendir** ve bu, türle yapılacak her çalışmanın önündeki '
              'asıl sorundur: en az iki büyük kemotip tanımlanmıştır, '
              'biri (E)-β-osimen ve limonen gibi terpenler bakımından '
              'zengin, biri **tageton türevleri** (dihidrotageton ile '
              '(E)- ve (Z)-tagetonların toplamı) bakımından zengin. '
              'Tür aynı zamanda **tiyofen** taşır; 2014’te '
              'Suudi Arabistan’da yetişen örneklerden yeni bir tiyofen '
              'bileşiği tanımlanmış, 2022’de yapraklarından izole edilen '
              'alfa-tertiyenilmetanolün tüp içi damar oluşumunu '
              'baskıladığı bildirilmiştir. Tiyofenler bu kaydın güvenlik '
              'tarafının merkezindedir. Kanıt düzeyi "geleneksel".',
        kanit='geleneksel',
        guv='orta',
        etk=[
            ['Bilinen bir etkileşim kaydı yok',
             'Kaydın güvenlik konusu fototoksisitedir — deriye sürüp güneşe çıkmak — ve bu bir ilaç etkileşimi değildir. Bu tür için ölçülmüş bir ilaç etkileşimi çalışması yoktur. Bu, etkileşim olmadığı değil, ölçülmediği anlamına gelir.'],
        ],
        etk_en=[
            ['No interaction on record',
             'The safety issue in this record is phototoxicity — applying it to skin and going out in the sun — which is not a drug interaction. No drug-interaction study has been carried out for this species. That means it has not been measured, not that none exists.'],
        ],
        guvNot='**Asıl risk fototoksisitedir: deriye sürüp güneşe '
               'çıkmak.** AB Tüketici Güvenliği Bilimsel Komitesi’nin '
               '(SCCS) 2015 görüşü şöyle der: "*Tagetes* türleri '
               'Compositae familyasındandır. Bu bitki familyasının birçok '
               'üyesinin fototoksik olduğu bilinir. *Tagetes*’in '
               'insanda fototoksisitesi açıkça gösterilmiş olan bileşeni '
               'alfa-tertiyenil, yani tertiyofendir." Aynı görüş iki '
               'önemli sınırı da kaydeder: "mevcut literatür tertiyofenin '
               'fototoksisitesi için bir doz-yanıt ilişkisi sunmuyor" ve '
               '"bu nedenle insan çalışmalarından *Tagetes* için güvenli '
               'bir düzeye dair kesin bir sonuç çıkarılamaz". '
               'Türe özgü insan verisi vardır ama azdır **ve temiz '
               'değildir.** Eski bir çalışmada 25 gönüllüyle yapılan '
               'kapalı yama denemesinde %0,01 ve %0,05’te tepki '
               'görülmedi, **%0,25’te 25 kişiden 2’sinde tepki çıktı** ve '
               'yazarlar bu derişimde malzemeyi fototoksik saydı; SCCS o '
               'çalışmanın özgün raporuna ulaşamadığını ve tertiyofen '
               'içeriğinin bilinmediğini not eder. Daha yeni, 27 '
               'kişinin tamamladığı bir denemede ise SCCS’in kendi '
               'yeniden sayımı **düzenlenen derişimde de tepki buluyor** '
               '(%0,01’de 27 kişiden 2’si; %0,05’te 4’ü). SCCS yine de '
               '%0,01’i güvenli sayar, ama gerekçesini "insanlarda hafif '
               've sonuçsuz tepkiler" diye kurar. Koku sektörü standardı '
               'insanda etkisizlik düzeyini %0,05 olarak verir ve '
               'kobaylarda %0,01’de 10 hayvandan 8’inde fototoksisite '
               'bildirir; **SCCS bu kobay çalışmasına güvenilemeyeceğini '
               'söyler**, çünkü ışınlanmamış malzemeye de çok sayıda '
               'tepki çıkmıştır, ve sayıyı 6/10–7/10 olarak yeniden '
               'sayar. **AB kozmetik mevzuatı bu türü '
               'kısıtlar:** deride kalan ürünlerde en çok %0,01, '
               'durulanan ürünlerde %0,1, alfa-tertiyenil içeriği '
               '%0,35’i aşmamak üzere; güneş koruyucu ürünlerde ve UV’ye '
               'maruz kalmak için pazarlanan ürünlerde **hiç '
               'kullanılamaz.** Kardeş tür *Tagetes erecta* için '
               'kısıtlama daha katıdır ve koku bileşeni olarak '
               'kullanılmaması istenir. '
               '**Fototoksisiteden ayrı, aile düzeyinde bir aşırı '
               'duyarlılık uyarısı da var:** TİTCK’in Asteraceae '
               'monografları *Tagetes* cinsini **aşırı duyarlılık** '
               'gerekçesiyle adıyla sayar. Dulavrat otu '
               '(*Arctium lappa*) monografı "aktif maddeye ve Asteraceae '
               'familyası bitkilerine (… *Chrysanthemum* L. ve '
               '*Tagetes* L. cinslerine ait türler) karşı aşırı '
               'duyarlılık görülebilir" der ve ayrıca **"anafilaktik şok '
               'görülebilir"** diye yazar; enginar '
               '(*Cynara cardunculus*) monografı da aynı listede '
               '*Tagetes*’i sayar ve bu kişilerin ürünü kullanmaması '
               'gerektiğini söyler. (Sık anılan aynısefa / *Calendula '
               'officinalis* monografı ise *Tagetes*’i yalnızca '
               '**karıştırmama** uyarısı olarak anar, duyarlılık '
               'gerekçesiyle değil.) Yani papatyagillere duyarlı biri '
               'için bu tür de o listeye girer. Gebelik, emzirme ve çocuklar için '
               'bir değerlendirme bulunamadı. Mutfakta taze yaprağın '
               'yemeğe katılması bu uyarıların kapsamında değildir; '
               'uyarılar özüt ve uçucu yağ derişimleri içindir. '
               'Güvenlik düzeyi "orta".',
        ilginc='Huacatay And mutfağının otu ama Türkiye’nin de yabancı '
               'bitkisi: Türkiye’nin yabancı flora kontrol listesinde '
               '"neofit, doğallaşmış, otsu, Amerika kökenli" olarak '
               'kayıtlıdır ve Kew de Türkiye’yi bu tür için "sonradan '
               'girmiş" diye işaretler. Yani And’larda çorbaya giren '
               'bitki, burada yol kenarında yabancı ot olarak duruyor.',
        ek=dict(
            mevsim='Yapraklı ve çiçekli dallar yazın toplanır; Türkiye’de doğallaşmış '
                   'olarak yaz sonunda bulunur.',
            yetisme='Kew’in kayıtlarına göre yayılışı 110 bölgeyi kapsar '
                    've yerli alanı "Brezilya’dan güney Güney Amerika’ya" '
                    'olarak kaydedilmiştir. **Türkiye’de bulunur**, ama '
                    'doğal olarak değil: Türkiye’nin yabancı flora '
                    'kontrol listesi türü doğallaşmış neofit olarak '
                    'kaydeder ve Kew Türkiye’yi "sonradan girmiş" diye '
                    'işaretler. Dünya genelinde yaygın bir yabancı ottur.',
            yoresel='Türkçede yerleşik bir adı yok. Yerel adları: '
                    'huacatay, chinchilla, suico.',
            karisma='**Aynı cinsin öteki türleriyle karıştırılmamalıdır:** '
                    '*Tagetes erecta* (kadife çiçeği) ve *Tagetes patula* '
                    'ayrı türlerdir. *T. patula* kozmetik mevzuatında '
                    '*T. minuta* ile **aynı** sınırlara tabidir ve ikisi '
                    'birlikte kullanıldığında toplam *Tagetes* içeriği de '
                    'aynı tavanı aşamaz. Ayrılan tür *T. erecta*’dır: '
                    'onun çiçek özütü ve çiçek yağı 2018 tüzüğüyle '
                    '**kozmetikte yasaklı maddeler listesine** alınmıştır, '
                    'yani kısıtlı değil yasaktır. *T. erecta* da '
                    'Türkiye’de doğallaşmıştır, yani ikisi birlikte '
                    'bulunabilir.',
        ),
        kaynak=[
            ('Tagetes minuta L., World Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:252132-1'),
            ('AB Tüketici Güvenliği Bilimsel Komitesi (SCCS), “Opinion on the fragrance ingredients Tagetes minuta and Tagetes patula extracts and essential oils (phototoxicity only)”, SCCS/1551/15, 2015',
             'https://ec.europa.eu/health/scientific_committees/consumer_safety/docs/sccs_o_172.pdf'),
            ('P. J. Coenraads, “Opinion of the Scientific Committee on Consumer Safety (SCCS) — Tagetes minuta and Tagetes patula extracts and essential oils (phototoxicity only) in cosmetic products”, Regulatory Toxicology and Pharmacology 76, 2016',
             'https://pubmed.ncbi.nlm.nih.gov/26721339/'),
            ('Komisyon Tüzüğü (AB) 2018/978, kozmetik ürünler hakkındaki 1223/2009 sayılı Tüzüğün II ve III sayılı eklerini değiştiren tüzük, 2018',
             'https://eur-lex.europa.eu/eli/reg/2018/978/oj/eng'),
            ('Arctium lappa L. (dulavrat otu) monografı, TİTCK Tıbbi Bitki Listesi',
             'https://titck.gov.tr/storage/Archive/2023/dynamicModulesAttachment/ArctiumlappaL._b3576af0-4bbf-4f6b-b241-57f4f5f604f6.pdf'),
            ('Cynara cardunculus L. (enginar) monografı, TİTCK Tıbbi Bitki Listesi',
             'https://titck.gov.tr/storage/Archive/2023/dynamicModulesAttachment/CynaracardunculusL_720c59a7-a1bb-4e8c-8eb9-3e34f0a8ee73.pdf'),
            ('L. Apaza Ticona ve ark., “Hydroalcoholic extract of Tagetes minuta L. inhibits inflammatory bowel disease through the activity of pheophytins on the NF-κB signalling pathway”, Journal of Ethnopharmacology 268:113603, 2021',
             'https://pubmed.ncbi.nlm.nih.gov/33242619/'),
            ('B. Salehi ve ark., “Tagetes spp. essential oils and other extracts: chemical characterization and biological activity”, Molecules 23(11):2847, 2018',
             'https://pubmed.ncbi.nlm.nih.gov/30388858/'),
            ('D. C. D. Santos ve ark., “Systematic review and technological overview of the antimicrobial activity of Tagetes minuta and future perspectives”, Journal of Ethnopharmacology 208, 2017',
             'https://pubmed.ncbi.nlm.nih.gov/28668646/'),
            ('A. Uludağ ve ark., “Alien flora of Turkey: checklist, taxonomic composition and ecological attributes”, NeoBiota 35, 2017',
             'https://doi.org/10.3897/neobiota.35.12460'),
            ('IFRA Standard 097 (Amendment 49), “Tagetes oil and absolute”, International Fragrance Association, 2020',
             'https://ifrafragrance.org/standards/IFRA_STD_097.pdf'),
            ('N. M. Al-Musayeib ve ark., “New thiophene and flavonoid from Tagetes minuta leaves growing in Saudi Arabia”, Molecules 19(3), 2014',
             'https://pubmed.ncbi.nlm.nih.gov/24599122/'),
            ('M. C. Llorens de Los Ríos ve ark., “The thiophene α-terthienylmethanol isolated from Tagetes minuta inhibits angiogenesis by targeting protein kinase C isozymes α and β2”, Frontiers in Pharmacology 13:1007790, 2022',
             'https://pubmed.ncbi.nlm.nih.gov/36313304/'),
        ],
        rel=['papatya', 'kinoa'],
        en=dict(
            name='Huacatay',
            other='It has no established Turkish name; huacatay, '
                  'chinchilla and suico in the Andean countries, southern '
                  'marigold in English. Neither the European Medicines '
                  'Agency nor Türkiye’s TİTCK has a monograph for this '
                  'species — **but that does not mean it appears in no '
                  'institutional document:** the species is regulated '
                  'under EU cosmetics law and restricted on grounds of '
                  'phototoxicity. In Türkiye it is recorded as a '
                  'naturalised alien plant.',
            part='Leafy shoots',
            uses=[
                ['Andean cooking — huacatay',
                 'A 2021 study in the Journal of Ethnopharmacology '
                 'introduces the species this way: "*Tagetes minuta* '
                 '‘Huacatay’ is an endemic species of South America that '
                 'has been used in traditional medicine since ancient '
                 'times as a remedy for stomach and intestinal '
                 'discomfort". In Andean cooking the fresh leaves go into '
                 'sauces and soups.'],
                ['South America — an infusion for digestion',
                 'A 2018 *Tagetes* review in Molecules records that in '
                 'Argentina, Bolivia, Brazil, Paraguay and Peru infusions '
                 'and decoctions of *T. minuta* are considered digestives, '
                 'appetizers, cholagogues, carminatives, gastric '
                 'sedatives, antidiarrheics and vermifuges.'],
            ],
            prep='No official medicinal monograph sets an accepted dose. '
                 'In the kitchen the fresh leaves are used. **The '
                 'essential oil is not applied to the skin undiluted, and '
                 'not at all if there will be sun exposure** — the reason '
                 'is the phototoxicity section below. The limits set by EU '
                 'cosmetics law are for cosmetic products and are not a '
                 'recommendation for use: at most 0.01% in leave-on '
                 'products, at most 0.1% in rinse-off products, and only '
                 'provided the alpha-terthienyl content of the extract '
                 'does not exceed 0.35%. **The organ distinction has to '
                 'be stated:** the items the legislation names are '
                 '*Tagetes minuta* **flower** extract and **flower** oil; '
                 'the part this record covers is the leafy shoots. Those '
                 'percentages are therefore not directly the legal limit '
                 'for leaf preparations — but alpha-terthienyl, which is '
                 'responsible for the phototoxicity, is present in the '
                 'leaf too and was isolated from it in 2022, so the '
                 'warning holds for the leaf as well. The same law '
                 '**prohibits its use '
                 'in sunscreen products and in products marketed for '
                 'exposure to UV light.**',
            science='**There is no study at all showing efficacy in '
                    'humans.** A 2017 systematic review examined the '
                    'species’ antimicrobial activity and wrote that the '
                    'findings "should be repeatedly proven in future '
                    'animal and clinical studies". In a 2021 study the '
                    'anti-inflammatory effect was shown **in vitro** (in '
                    'cell lines, IC50 59.72–66.42 µg/mL); it has not been '
                    'shown in humans. Findings against insects and ticks '
                    'sit at the animal and veterinary field level. The '
                    'essential oil composition is **extremely variable**, '
                    'and that is the central obstacle to any study of this '
                    'species: at least two major chemotypes have been '
                    'described, one rich in terpenes such as '
                    '(E)-β-ocimene and limonene, and one rich in '
                    '**tagetone derivatives** (the sum of dihydrotagetone '
                    'and (E)- and (Z)-tagetones). The species also carries '
                    '**thiophenes**; a new thiophene compound was '
                    'characterised in 2014 from material growing in Saudi '
                    'Arabia, and in 2022 alpha-terthienylmethanol isolated '
                    'from its leaves was reported to inhibit angiogenesis '
                    'in vitro. Thiophenes are at the centre of this '
                    'record’s safety side. Evidence level "traditional".',
            safety='**The real risk is phototoxicity: applying it to the '
                   'skin and going out in the sun.** The 2015 opinion of '
                   'the EU Scientific Committee on Consumer Safety (SCCS) '
                   'states: "*Tagetes* species belong to the family of '
                   'Compositae. Several members of this plant family are '
                   'known to be phototoxic. The component of *Tagetes* for '
                   'which phototoxicity in humans has clearly been '
                   'demonstrated is alpha-terthienyl, also called '
                   'terthiophene." The same opinion records two important '
                   'limits: "the available literature does not provide a '
                   'dose-response relationship for the phototoxicity of '
                   'TTP", and "therefore, no firm conclusion regarding a '
                   'safe level of *Tagetes* can be drawn from the human '
                   'studies". Species-specific human data exists but it is '
                   'thin **and not clean.** In an older study, an '
                   'occlusive patch trial in 25 volunteers produced no '
                   'reactions at 0.01% or 0.05%, while **2 of 25 reacted '
                   'at 0.25%** and the authors judged the material '
                   'phototoxic at that concentration; SCCS notes that it '
                   'could not obtain the original report and that the '
                   'terthiophene content is unknown. In a more recent '
                   'trial completed by 27 people, SCCS’s own recount '
                   '**finds reactions at the regulated concentration too** '
                   '(2 of 27 at 0.01%; 4 at 0.05%). SCCS still treats '
                   '0.01% as safe, but frames its reasoning as '
                   '"inconclusive, albeit mild, reactions in humans". The '
                   'fragrance industry standard gives a no-effect level in '
                   'humans of 0.05% and reports phototoxicity in 8 of 10 '
                   'guinea pigs at 0.01%; **SCCS says that guinea pig '
                   'study cannot be relied upon**, because many animals '
                   'also reacted to the non-irradiated material, and '
                   'recounts the figure as 6/10 to 7/10. **EU cosmetics '
                   'law restricts this species:** at most 0.01% in '
                   'leave-on products and 0.1% in rinse-off products, with '
                   'alpha-terthienyl not exceeding 0.35%, and it **cannot '
                   'be used at all** in sunscreen products or products '
                   'marketed for UV exposure. Its sister species *Tagetes '
                   'erecta* went further: its flower extract and flower '
                   'oil were placed on the **list of substances prohibited '
                   'in cosmetics** by the 2018 regulation — prohibited, '
                   'not merely restricted. '
                   '**Apart from phototoxicity there is also a '
                   'family-level hypersensitivity warning:** the '
                   'Asteraceae monographs of Türkiye’s TİTCK name the '
                   'genus *Tagetes* on grounds of **hypersensitivity**. '
                   'The burdock (*Arctium lappa*) monograph states that '
                   '"hypersensitivity to the active substance and to '
                   'plants of the Asteraceae family (… species of the '
                   'genera *Chrysanthemum* L. and *Tagetes* L.) may '
                   'occur" and adds that **"anaphylactic shock may '
                   'occur"**; the artichoke (*Cynara cardunculus*) '
                   'monograph names *Tagetes* in the same list and says '
                   'such people should not use the product. (The '
                   'often-cited calendula / *Calendula officinalis* '
                   'monograph, by contrast, names *Tagetes* only as a '
                   'warning against **confusing** the two, not on grounds '
                   'of sensitivity.) So for anyone sensitive to the daisy '
                   'family, this species belongs on that list as well. '
                   'No assessment for pregnancy, breastfeeding or children '
                   'could be found. Adding the fresh leaf to food in the '
                   'kitchen does not fall under these warnings, which are '
                   'for extract and essential oil concentrations. Safety '
                   'level "moderate".',
            fact='Huacatay is a herb of Andean cooking and also an alien '
                 'plant of Türkiye: it appears in the Turkish alien flora '
                 'checklist as "neophyte, naturalised, herb, of American '
                 'origin", and Kew likewise marks Türkiye as "introduced" '
                 'for this species. The plant that goes into soup in the '
                 'Andes stands by the roadside here as a weed.',
            season='Leafy and flowering shoots are gathered in summer; where '
                   'naturalised in Türkiye it is found in late summer.',
            habitat='Kew records a range of 110 regions, with a native '
                    'range given as "Brazil to S. South America". **It '
                    'occurs in Türkiye**, though not natively: the Turkish '
                    'alien flora checklist records it as a naturalised '
                    'neophyte and Kew marks Türkiye as "introduced". It is '
                    'a widespread weed worldwide.',
            local='No established name in Turkish. Local names: huacatay, '
                  'chinchilla, suico.',
            confusion='**It should not be confused with other species of '
                      'the same genus:** *Tagetes erecta* (African '
                      'marigold) and *Tagetes patula* are separate '
                      'species. *T. patula* is subject to the **same** '
                      'limits as *T. minuta* under cosmetics law, and when '
                      'the two are used together the combined *Tagetes* '
                      'content may not exceed that same ceiling. The one '
                      'that differs is *T. erecta*: its flower extract and '
                      'flower oil were added to the **list of substances '
                      'prohibited in cosmetics** by the 2018 regulation — '
                      'prohibited, not restricted. *T. erecta* is also '
                      'naturalised in Türkiye, so the two may be found '
                      'together.',
        ),
    ),
    dict(
        yayin='2026-11-27',
        arsiv=True,
        id='cerimoya',
        tr='Çerimoya',
        la='Annona cherimola Mill.',
        taxon='Annona cherimola',
        fam='Annonaceae',
        diger='Türkçede çerimoya; İngilizce cherimoya, İspanyolca '
              'chirimoya. Ne Avrupa İlaç Ajansı’nın ne de TİTCK’in bu tür '
              'için monografı vardır. Adın Keçuva kökenli olduğu sık '
              'aktarılır; bu sayfa için güvenilir bir dilbilim kaynağıyla '
              'doğrulanamadığından burada bir köken iddiası '
              'kurulmamıştır.',
        bolge=['and', 'kamerika'],
        kat=['besin'],
        kisim='Olgun meyve eti',
        kul=[
            ['And’lar ve Mezoamerika — Kolomb öncesi meyve',
             'Tür Kolomb öncesi kültürlerin gıda kaynağı olarak '
             'kullandığı bir meyve ağacıdır. 2012’de PLoS ONE’da '
             'yayımlanan çeşitlilik haritalaması, allel zenginliğinin '
             've beklenen heterozigotluğun en yüksek olduğu yeri '
             '**güney Ekvador ve kuzey Peru** olarak verir; Bolivya ve '
             'güney Peru’da çeşitlilik anlamlı biçimde düşüktür.'],
            ['Kökeni: And değil Mezoamerika',
             'Burada yaygın bir kabulü düzeltmek gerekiyor. Molecular '
             'Ecology’de 2017’de yayımlanan çalışma, altı ülkeden '
             'toplanan 1.765 aksesyonu dokuz mikrosatellitle inceleyip '
             '"önceki bildirimlerin tersine, ürünün **Mezoamerika '
             'kökenli** olduğunu" öne sürer. 2021’de New Phytologist’te '
             'yayımlanan çalışma yolu da anlatır: "insanlar çerimoyayı '
             'Mezoamerika’dan bugünkü Peru’ya, Pasifik Okyanusu üzerinden '
             'uzun mesafeli deniz ticaret yollarıyla, en az 4.700 yıl '
             'önce getirdi". Yazarlar bunu Mezoamerika ile And’lar '
             'arasında Kolomb öncesi ürün hareketinin **Pasifik '
             'üzerinden** ilk kanıtı sayıyor; mısır ve öteki ürünler daha '
             'önce kara ve kıyı yoluyla yayılmıştı. '
             'Yani çeşitliliğin merkezi And’lardadır, ama evcilleştirme '
             'orada olmamıştır.'],
        ],
        haz='Olgun meyvenin eti çiğ yenir. Resmî bir monografta kabul '
            'edilmiş bir doz yoktur ve hiçbir kurum çerimoya için bir '
            'tüketim sınırı koymamıştır. **Çekirdekler yenmez ve '
            'çiğnenmez; kabuk da yenmez.** Bu sayfa taze meyveyi '
            'anlatır: meyveden yapılmış bir ticari içecekte düşük '
            'düzeyde asetogenin saptanmış olduğu için, işlenmiş ve '
            'konsantre ürünler ile takviyeler bu kaydın kapsamı '
            'dışındadır. Çekirdek, kök, dökülen yaprak '
            've gövde bu kaydın konusu olan kısım değildir — '
            'asetogeninler türde o kısımlarda bildirilmiştir, meyve '
            'etinde değil.',
        bilim='Bu kaydın bütün ağırlığı tek bir soruda: **çerimoya, '
              'graviolanın (*Annona muricata*) nörotoksisite dosyasını '
              'paylaşıyor mu?** Cevap ayrıntıda ve bu sayfanın en '
              'önemli bölümü. Guadeloupe’ta atipik parkinsonizm kümesini '
              'bildiren 1999 tarihli olgu-kontrol çalışması yalnız '
              '*Annona muricata* ve *Annona squamosa*’yı adlandırır. '
              'Annonasinin ölçülmüş miktarı da, sıçanda beyin hasarı '
              'yapan saf annonasin de *A. muricata*’dan gelir. '
              '**Çerimoyaya gelince, hipotezi kuran laboratuvarın '
              'kendisi türün meyve etini taradı ve "bir maruziyet '
              'kaynağı olmadığını" bildirdi** (2011, MALDI-TOF kütle '
              'spektrometrisiyle); meyvede bol bulunan kaurenoik asit '
              'sıçan embriyonik striatal kültürlerinde 50 µM’a kadar '
              'nöron ölümü ya da astroglioz yapmadı. 2021’de yayımlanan '
              'fitokimyasal envanter de aynı yöne işaret eder: türde '
              'tanımlanmış 41 asetogeninin bildirildiği organlar '
              '**tohum, kök, dökülen yaprak ve gövdedir** — meyve eti '
              'hiçbir bileşik için organ olarak geçmez. **Ama dosya '
              'kapanmış değil:** 2014’te aynı laboratuvar daha duyarlı '
              'bir yöntemle (Orbitrap) çerimoya meyvesinden yapılmış '
              'ticari bir alkollü içecekte düşük düzeyde asetogenin '
              'saptadı, 80’den fazlasını gördü, en şiddetli 31’ini '
              'tanımladı ve "bu türün bir risk etmeni olarak '
              'değerlendirilmesi gerektiği" sonucuna vardı; o çalışmada '
              'nicel bir derişim verilmemiştir. İki bulgu birbiriyle '
              'çelişmiyor, farklı şeylere bakıyor: 2011 meyve etine, 2014 '
              'meyveden yapılmış işlenmiş bir ürüne. **Ama 2014 '
              'çalışmasının kendi cümlesini de olduğu gibi yazmak '
              'gerekiyor:** o çalışma asetogeninlerin "meyve etinde ve '
              'ondan türeyen gıda ürünlerinde bulunup bulunmadığının '
              '**belirsiz** olduğunu" söylüyor. Yani kaynak laboratuvar, '
              '2011’deki negatif taramadan üç yıl sonra soruyu kapanmış '
              'saymıyor. **Kurum tarafında güvenli alım düzeyi belirleyen '
              'bir değerlendirme yalnız graviola için vardır:** EFSA '
              'kapsamında yayımlanan 2020 tarihli değerlendirme '
              '*A. muricata* takviyeleri içindir, "belirli *A. muricata* '
              'hazırlıklarının nörotoksik potansiyeline dair güçlü '
              'göstergeler" bulur ve güvenli bir alım düzeyi '
              'belirlenemediğini söyler; o belgede çerimoya hiç geçmez. '
              'Buna karşılık EFSA’nın bitkiler külliyatında cins '
              'düzeyinde bir **"Annona spp."** girişi vardır ve çerimoyayı '
              'adıyla anar: tohumda asetogeninler, kabuk, yaprak, meyve ve '
              'gövdede izokinolin alkaloitleri kayıtlıdır. O giriş bir '
              'sınır koymaz, listeler. '
              'Kanıt düzeyi "geleneksel".',
        kanit='geleneksel',
        guv='dusuk',
        guvNot='Olgun meyve eti yaygın olarak yenen bir besindir ve '
               'bu kaydın güvenlik düzeyi onun için verilmiştir. '
               '**Çekirdekler yenmez.** Asetogeninler bu türde tohum, '
               'kök, dökülen yaprak ve gövdede bildirilmiştir; meyve '
               'etinde bildirilmemiştir. Tohum tozunun bit tedavisi için '
               'saça uygulanmasına bağlı **göz hasarı** olguları '
               'yayımlanmıştır — toksik keratit, epitel defekti, '
               'noktasal epitel erozyonları — ama bu olguların türü '
               '*Annona squamosa*’dır, çerimoya değil; yine de '
               'çekirdeklerin göze yaklaştırılmaması için yeterli bir '
               'uyarıdır. **Atipik parkinsonizm bağlantısı bu türe '
               'ait değildir:** Guadeloupe çalışması *A. muricata* ve '
               '*A. squamosa*’yı adlandırır, bu sitede graviola adıyla '
               'ayrı bir kayıt bulunan tür odur. Çerimoya meyve eti '
               'hipotezi kuran laboratuvar tarafından taranmış ve '
               '"maruziyet kaynağı değil" bulunmuştur. **Buna karşılık '
               'dosya açıktır:** aynı laboratuvar 2014’te çerimoya '
               'meyvesinden yapılmış ticari bir alkollü içecekte düşük '
               'düzeyde asetogenin saptamış ve türün bir risk etmeni '
               'sayılması gerektiğini yazmıştır; o çalışma bir derişim '
               'vermez ve kendisi meyve etindeki varlığı "belirsiz" '
               'sayar. Hiçbir kurum çerimoya için bir güvenli alım düzeyi '
               'ya da tüketim sınırı koymamıştır; güvenli alım düzeyi '
               'arayan tek Annonaceae değerlendirmesi graviola '
               'takviyeleri içindir ve orada bile belirlenememiştir. '
               'EFSA’nın bitkiler külliyatı ise cins düzeyinde bir '
               '"Annona spp." girişi taşır ve çerimoyayı adıyla anar. '
               'Gebelik, emzirme ve çocuklar için bu türe özgü bir '
               'değerlendirme bulunamadı. **Güvenlik düzeyi "düşük", ve '
               'bu etiket yalnızca taze olgun meyve etinin yenmesi '
               'içindir:** çekirdek, kabuk ve yaprağı kapsamaz, ve '
               'konsantre, fermente ya da başka biçimde işlenmiş '
               'ürünlerle takviyeleri de kapsamaz — türün yenebilir '
               'zincirinde yapılmış tek doğrudan ölçüm, meyveden yapılmış '
               'bir içecekte pozitif çıkmıştır.',
        ilginc='Çerimoya, Mezoamerika ile And’lar arasında Kolomb '
               'öncesi bir deniz yolculuğunun kanıtı sayılıyor: 2021 '
               'çalışmasına göre insanlar onu Mezoamerika’dan bugünkü '
               'Peru’ya Pasifik üzerinden, en az 4.700 yıl önce '
               'taşıdılar — mısır ve öteki ürünlerin kara ve kıyı '
               'yoluyla yayılmasından sonra. Yazarlar bunu iki bölge '
               'arasında okyanus üzerinden ürün hareketinin bilinen ilk '
               'kanıtı olarak sunuyor.',
        ek=dict(
            mevsim='Meyveler sonbahar ile kış arasında olgunlaşır; '
                   'Türkiye’de ticari tarımı yoktur.',
            yetisme='Kew’in kayıtlarına göre yayılışı 42 bölgeyi kapsar; '
                    'bunun yalnız dördü doğaldır: Bolivya, Kolombiya, '
                    'Ekvador ve Peru. Çeşitlilik merkezi güney Ekvador ve '
                    'kuzey Peru’dur. İspanya Kew’de sonradan girmiş olarak '
                    'kayıtlıdır; Portekiz’de de yetiştirildiğini Kew değil, '
                    '2014 tarihli çalışma söyler. Türkiye doğal yayılışta '
                    'yoktur.',
            yoresel='çerimoya; yerel adı chirimoya.',
            karisma='**Graviola (*Annona muricata*) ile '
                    'karıştırılmamalıdır** — nörotoksisite ve atipik '
                    'parkinsonizm literatürü o türe ve *A. squamosa*’ya '
                    'aittir, çerimoyaya değil; o tür bu sitede ayrı bir '
                    'kayıttır ve güvenlik düzeyi farklıdır. Atemoya, '
                    'çerimoya ile *A. squamosa*’nın melezidir ve ayrı bir '
                    'bitkidir.',
        ),
        kaynak=[
            ('Annona cherimola Mill., World Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:927235-1'),
            ('R. Guillopé ve ark., “Kaurenoic acid from pulp of Annona cherimolia in regard to Annonaceae-induced parkinsonism”, Phytotherapy Research 25(12), 2011',
             'https://pubmed.ncbi.nlm.nih.gov/21520310/'),
            ('A. G. Durán ve ark., “An overview of the chemical characteristics, bioactivity and achievements regarding the therapeutic usage of acetogenins from Annona cherimola Mill.”, Molecules 26(10):2926, 2021',
             'https://pubmed.ncbi.nlm.nih.gov/34069113/'),
            ('J. Le Ven ve ark., “Identification of the environmental neurotoxins annonaceous acetogenins in an Annona cherimolia Mill. alcoholic beverage using HPLC-ESI-LTQ-Orbitrap”, Journal of Agricultural and Food Chemistry 62(34), 2014',
             'https://pubmed.ncbi.nlm.nih.gov/25088119/'),
            ('D. Caparros-Lefebvre ve A. Elbaz, “Possible relation of atypical parkinsonism in the French West Indies with consumption of tropical plants: a case-control study”, The Lancet 354(9175), 1999',
             'https://pubmed.ncbi.nlm.nih.gov/10440304/'),
            ('German Federal Institute for Risk Assessment (BfR), A. C. Raclariu-Manolica ve ark., “Risk assessment regarding the use of Annona muricata in food supplements”, EFSA Journal 18(Suppl 1):e181112, 2020',
             'https://pubmed.ncbi.nlm.nih.gov/33294051/'),
            ('N. Larranaga ve ark., “A Mesoamerican origin of cherimoya (Annona cherimola Mill.): implications for the conservation of plant genetic resources”, Molecular Ecology 26(16), 2017',
             'https://pubmed.ncbi.nlm.nih.gov/28437594/'),
            ('N. Larranaga, M. van Zonneveld ve J. I. Hormaza, “Holocene land and sea-trade routes explain complex patterns of pre-Columbian crop dispersion”, New Phytologist 229(3), 2021',
             'https://pubmed.ncbi.nlm.nih.gov/33089900/'),
            ('M. van Zonneveld ve ark., “Mapping genetic diversity of cherimoya (Annona cherimola Mill.)”, PLoS ONE 7(1):e29845, 2012',
             'https://pubmed.ncbi.nlm.nih.gov/22253801/'),
            ('EFSA, “Compendium of botanicals reported to contain naturally occurring substances of possible concern for human health”, EFSA Journal 10(5):2663, 2012',
             'https://doi.org/10.2903/j.efsa.2012.2663'),
            ('H. Nagaraja ve ark., “Ocular toxicity by seeds of Annona squamosa (custard apple)”, Indian Journal of Ophthalmology 64(8), 2016',
             'https://pubmed.ncbi.nlm.nih.gov/27688289/'),
            ('P. Champy ve ark., “Quantification of acetogenins in Annona muricata linked to atypical parkinsonism in Guadeloupe”, Movement Disorders 20(12), 2005',
             'https://pubmed.ncbi.nlm.nih.gov/16078200/'),
        ],
        rel=['graviola', 'ananas'],
        en=dict(
            name='Cherimoya',
            other='Çerimoya in Turkish; cherimoya in English, chirimoya in '
                  'Spanish. Neither the European Medicines Agency nor '
                  'Türkiye’s TİTCK has a monograph for this species. The '
                  'name is often said to be of Quechua origin; as that '
                  'could not be confirmed against a reliable linguistic '
                  'source for this page, no claim about its etymology is '
                  'made here.',
            part='Ripe fruit flesh',
            uses=[
                ['The Andes and Mesoamerica — a pre-Columbian fruit',
                 'This is a fruit tree used as a food source by '
                 'pre-Columbian cultures. A 2012 diversity mapping in '
                 'PLoS ONE places the highest allelic richness and '
                 'expected heterozygosity in **southern Ecuador and '
                 'northern Peru**, with significantly lower diversity in '
                 'Bolivia and southern Peru.'],
                ['Its origin: Mesoamerica, not the Andes',
                 'A common assumption needs correcting here. A 2017 study '
                 'in Molecular Ecology examined 1,765 accessions collected '
                 'from six countries with nine microsatellite markers and '
                 'suggests "a Mesoamerican origin of the crop, contrary to '
                 'previous reports". A 2021 study in New Phytologist traces '
                 'the route: "humans brought cherimoya from Mesoamerica to '
                 'present Peru through long-distance sea-trade routes '
                 'across the Pacific Ocean at least 4700 yr bp". The '
                 'authors present this as the first evidence of '
                 'pre-Columbian crop movement between Mesoamerica and the '
                 'Andes. The centre of diversity lies in the Andes, but '
                 'domestication did not happen there.'],
            ],
            prep='The flesh of the ripe fruit is eaten raw. No official '
                 'monograph sets an accepted dose, and no body has set a '
                 'consumption limit for cherimoya. **The seeds are not '
                 'eaten or chewed, and the skin is not eaten.** Seeds, '
                 'roots, deciduous leaves and stems are not the part this '
                 'record covers — acetogenins have been reported in those '
                 'parts of this species, not in the fruit flesh. This page '
                 'describes the fresh fruit: because low levels of '
                 'acetogenins have been detected in a commercial beverage '
                 'made from the fruit, processed and concentrated products '
                 'and supplements fall outside the scope of this record.',
            science='The whole weight of this record rests on one '
                    'question: **does the cherimoya share the '
                    'neurotoxicity file of the soursop (*Annona '
                    'muricata*)?** The answer lies in the detail, and this '
                    'is the most important section on the page. The 1999 '
                    'case-control study reporting the cluster of atypical '
                    'parkinsonism in Guadeloupe names only *Annona '
                    'muricata* and *Annona squamosa*. The measured '
                    'quantity of annonacin, and the purified annonacin '
                    'that caused brain lesions in rats, both come from '
                    '*A. muricata*. **As for the cherimoya, the very '
                    'laboratory that framed the hypothesis screened the '
                    'fruit pulp of this species and reported it "not to be '
                    'a source of exposure"** (2011, by MALDI-TOF mass '
                    'spectrometry); the kaurenoic acid abundant in the '
                    'fruit caused neither neuronal death nor astrogliosis '
                    'in rat embryonic striatal cultures up to 50 µM. A '
                    '2021 phytochemical inventory points the same way: of '
                    'the 41 acetogenins described in the species, the '
                    'organs reported are **seeds, roots, deciduous leaves '
                    'and stems** — fruit pulp appears as the organ for no '
                    'compound. **But the file is not closed:** in 2014 the '
                    'same laboratory, using a more sensitive method '
                    '(Orbitrap), detected low levels of acetogenins in a '
                    'commercial alcoholic beverage made from cherimoya '
                    'fruit, saw more than 80 of them, identified the 31 '
                    'most intense and concluded that "this species should '
                    'be considered as a risk factor"; that study gives no '
                    'quantitative concentration. The two findings do not '
                    'contradict each other — they looked at different '
                    'things: the 2011 work at fruit pulp, the 2014 work at '
                    'a processed product made from the fruit. **But the '
                    '2014 study’s own sentence has to be given as it '
                    'stands:** it says the presence of these compounds "in '
                    'the pulp of its fruit and in derived food products is '
                    '**unclear**". The source laboratory, in other words, '
                    'did not treat the question as settled three years '
                    'after its own negative screen. **On the institutional '
                    'side, an assessment setting a safe intake level '
                    'exists only for the soursop:** the 2020 assessment published under EFSA '
                    'covers *A. muricata* supplements, finds "strong '
                    'indications of neurotoxic potential of certain '
                    'A. muricata preparations" and states that no safe '
                    'intake level could be established; the cherimoya does '
                    'not appear in that document at all. EFSA’s compendium '
                    'of botanicals does, however, carry a genus-level '
                    '**"Annona spp."** entry that names the cherimoya, '
                    'recording acetogenins in the seed and isoquinoline '
                    'alkaloids in the bark, leaf, fruit and stem. That '
                    'entry sets no limit; it lists. Evidence level '
                    '"traditional".',
            safety='The flesh of the ripe fruit is a widely eaten food, '
                   'and the safety level of this record is given for it. '
                   '**The seeds are not eaten.** Acetogenins have been '
                   'reported in this species in the seeds, roots, '
                   'deciduous leaves and stems; they have not been '
                   'reported in the fruit flesh. Cases of **eye injury** '
                   'have been published following the application of seed '
                   'powder to the hair as a treatment for lice — toxic '
                   'keratitis, epithelial defects, punctate epithelial '
                   'erosions — but the species in those cases is *Annona '
                   'squamosa*, not the cherimoya; it is nonetheless reason '
                   'enough to keep the seeds away from the eyes. **The '
                   'link with atypical parkinsonism does not belong to '
                   'this species:** the Guadeloupe study names '
                   '*A. muricata* and *A. squamosa*, and the former is a '
                   'separate record on this site. Cherimoya fruit pulp was '
                   'screened by the laboratory that framed the hypothesis '
                   'and found not to be a source of exposure. **The file '
                   'is nevertheless open:** in 2014 the same laboratory '
                   'detected low levels of acetogenins in a commercial '
                   'alcoholic beverage made from cherimoya fruit and wrote '
                   'that the species should be considered a risk factor; '
                   'that study gives no concentration, and itself calls '
                   'the presence of these compounds in the fruit pulp '
                   '"unclear". No body has set a safe intake level or '
                   'consumption limit for the cherimoya; the only '
                   'Annonaceae assessment that sought one covers soursop '
                   'supplements, and even there none could be established. '
                   'EFSA’s compendium of botanicals does carry a '
                   'genus-level "Annona spp." entry naming the cherimoya. '
                   'No assessment specific to this species for pregnancy, '
                   'breastfeeding or children could be found. **Safety '
                   'level "low", and that label is only for eating the '
                   'fresh ripe fruit flesh:** it does not cover the seeds, '
                   'skin or leaves, and it does not cover concentrated, '
                   'fermented or otherwise processed products or '
                   'supplements — the one direct measurement made in this '
                   'species’ edible chain came out positive, in a beverage '
                   'made from the fruit.',
            fact='The cherimoya is taken as evidence of a pre-Columbian '
                 'sea voyage between Mesoamerica and the Andes: according '
                 'to the 2021 study, people carried it from Mesoamerica to '
                 'present-day Peru across the Pacific at least 4,700 years '
                 'ago — after maize and other crops had spread by land and '
                 'along the coast. The authors present it as the first '
                 'known evidence of crop movement **across the Pacific** '
                 'between the two regions; maize and other crops had '
                 'spread earlier by land and along the coast.',
            season='The fruits ripen between autumn and winter; there is '
                   'no commercial cultivation in Türkiye.',
            habitat='Kew records a range of 42 regions, a figure that '
                    'of which only four are native: Bolivia, Colombia, '
                    'Ecuador and Peru. The centre of diversity is southern '
                    'Ecuador and northern Peru. Spain is recorded by Kew as '
                    'introduced; that it is also grown in Portugal comes not '
                    'from Kew but from the 2014 study. Türkiye is not in the '
                    'native range.',
            local='çerimoya; local name chirimoya.',
            confusion='**It should not be confused with the soursop '
                      '(*Annona muricata*)** — the neurotoxicity and '
                      'atypical parkinsonism literature belongs to that '
                      'species and to *A. squamosa*, not to the cherimoya; '
                      'that species is a separate record on this site with '
                      'a different safety level. The atemoya is a hybrid '
                      'of cherimoya and *A. squamosa* and is a different '
                      'plant again.',
        ),
    ),
    dict(
        yayin='2026-11-27',
        arsiv=True,
        id='kirmizimelekborazani',
        tr='Kırmızı melek borazanı',
        la='Brugmansia sanguinea (Ruiz & Pav.) D.Don',
        taxon='Brugmansia sanguinea',
        fam='Solanaceae (patlıcangiller)',
        diger='Türkçede yerleşik bir adı yoktur; "kırmızı melek '
              'borazanı" buradaki tanımlayıcı addır. And ülkelerinde '
              'kırmızı wandug, floripondio rojo ve guando rojo; eski '
              'botanik yazısında **Datura sanguinea** adıyla geçer, bu '
              'yüzden eski literatür o adla aranmak zorundadır. Ne '
              'Avrupa İlaç Ajansı’nın ne de TİTCK’in bu tür için '
              'monografı vardır. **Bu bir tedavi seçeneği değildir; '
              'bitki tropan alkaloit taşır ve zehirlidir.**',
        bolge=['and'],
        kat=['zehir', 'ritual'],
        kisim='Çiçek ve yapraklar',
        kul=[
            ['Güney Ekvador — töresel kullanım, dıştan',
             'Journal of Ethnobiology and Ethnomedicine’de 2014’te '
             'yayımlanan alan çalışması, güney Ekvador’da Saraguro '
             'şifacılarının *Brugmansia* türlerine wandug ya da '
               'floripondio dediğini ve bölgede dört türün bulunduğunu '
             'kaydeder: kırmızı çiçekli olan **kırmızı wandug** '
             '(*B. sanguinea*), sarı çiçekli *B. aurea*, beyaz çiçekli '
             '*B. candida* ve pembe çiçekli *B. suaveolens*. Aynı '
             'çalışmanın tablosunda *B. sanguinea* için kullanım biçimi '
             'şöyle yazılıdır: "insanlarda ve hayvanlarda kullanılır. Bu '
             'türler **dıştan** uygulanır." Karşılaştırma için: '
             '*B. suaveolens* banyoda kullanılır, *B. candida* romatizmal '
             'ağrı için.'],
            ['Tehlikeli sayılması',
             'Aynı çalışma bir Kiçva mitini aktarır: tanrıça, kendisini '
             'aşağılayan kibirli bir adama kırmızı wandug yaprak ve '
             'çiçeğinden yapılmış tozu içirir ve adam sesini sonsuza '
             'dek yitirir — "çünkü bu bitki çok tehlikeli sayılır ve '
             'uygunsuz kullanıldığında olumsuz etkileri olabilir". '
             'Yazarlar ayrıca San Pedro kaktüsü istenen etkiyi '
             'vermediğinde karışıma *Brugmansia* çiçeği eklendiğini '
             'kaydeder; bu kullanımın Saraguro şifacıları arasında '
             'yaygın olmadığını da belirtirler.'],
        ],
        haz='**Bu sayfada hazırlanışı anlatılmaz.** Bitki tropan alkaloit '
            'taşır, zehirlidir ve resmî bir monografta kabul edilmiş bir '
            'dozu yoktur. Bir hazırlama tarifi yazmak, dozu bilinmeyen '
            've ağır antikolinerjik zehirlenmeye yol açabilen bir '
            'maddenin hazırlanışını yazmak olurdu; bu yüzden yazılmaz. '
            'Töresel kullanım bu sayfada kültürel bir kayıt olarak '
            'anlatılır, bir öneri olarak değil. Bitkiyle çalışırken '
            'eller yıkanır ve gözle temastan kaçınılır.',
        bilim='Bu tür için **insanda yapılmış bir etkililik çalışması '
              'yoktur** ve dürüst olmak gerekiyor: **türe özgü modern '
               'fitokimyasal veri de neredeyse yoktur.** 2022’de Plants '
              'dergisinde yayımlanan Ekvador tıbbi bitkileri envanteri '
              '*B. sanguinea* için fitokimya satırına birebir '
              '"literatürde bilgi bildirilmemiş" yazar — oysa aynı '
              'tabloda akraba *B. candida* için alkaloit verisi '
              'bulunmaktadır. **"Modern" sözü burada önemli:** 1953 ile '
              '1965 arasında bu türün alkaloitleri *Datura sanguinea* '
              'adıyla ölçülmüştür; bu sayfa o ölçümlerin sayılarını '
              'yöntem eskiliği nedeniyle aktarmaz. Türün skopolamin ürettiği enzim düzeyinde '
              'gösterilmiştir: skopolamin biyosentezinin son iki adımını '
              'yürüten hiyosiyamin-6β-hidroksilaz geni 2018’de doğrudan '
              '*B. sanguinea*’dan izole edilmiştir. Ama bu bir **derişim '
              'ölçümü değildir** ve bu sayfa tür için sayısal bir '
              'alkaloit derişimi vermez. Büyüklük mertebesi için cins '
              'düzeyindeki bir ölçüm yol gösterir: 2022’de yapılan '
              'analizde akraba *B. versicolor*’un çiçeğinde kilogram '
              'başına 1.771 mg, yaprağında 297 mg skopolamin ölçülmüştür. '
              'Buna karşılık EFSA’nın belirlediği **grup akut referans '
              'dozu, hiyosiyamin ile skopolamin toplamı için kilogram '
              'vücut ağırlığı başına yalnızca 0,016 mikrogramdır** ve '
              'kalp hızındaki düşüşe dayanır. İki sayı yan yana '
              'konduğunda aradaki mertebe farkı görülür. Kanıt düzeyi '
              '"geleneksel".',
        kanit='geleneksel',
        guv='yuksek',
        guvNot='**Bu bitki zehirlidir ve bir tedavi seçeneği değildir.** '
               'Taşıdığı tropan alkaloitler (skopolamin, hiyosiyamin, '
               'atropin) **antikolinerjik zehirlenme** yapar. Yayımlanmış '
               'iki büyük seri tabloyu gösteriyor. Tayvan zehir danışma '
               'merkezinin 1986–2015 kayıtlarından derlenen 203 olguda '
               '(114 *Datura*, 89 *Brugmansia suaveolens*) en sık '
               'bulgular midriyazis (%53,2), bilinç bulanıklığı (%40), '
               'taşikardi (%35,5), ağız kuruluğu (%35,5), baş dönmesi '
               '(%34), deri kuruluğu (%32,5) ve deliryumdu (%31); 73 '
               'olgu (%36) ağır seyretti ve **hiçbiri ölmedi**. '
               'Avustralya’da 1990–2000 arasında bildirilen 33 '
               '*Brugmansia* olgusunda (bitki hastanın tarifine göre '
               '"olasılıkla *Brugmansia*" sayılmıştır) midriyazis '
               '%100’dü (ortalama 29 saat) ve deliryum %88 (ortalama 18 '
               'saat); **ölüm, nöbet ve taşikardi dışında aritmi '
               'görülmedi.** Yani **bu iki büyük seride ölüm '
               'bildirilmemiştir.** Ama bunu "ölüm olmaz" diye okumamak '
               'gerekiyor, iki nedenle. Birincisi, serilerin dışında '
               'ölüm bildirilmiştir: 2002 tarihli bir adli olguda melek '
               'borazanı çiçeği kaynatması içen kişi tropan alkaloit '
               'etkisi altında kazayla boğularak ölmüştür, ve 2017 '
               'tarihli bir derleme ağır olgularda "ölümler '
               'bildirilmiştir" diye yazar. İkincisi, bu serilerin '
               'ikisi de ölüm oranını ölçmek için tasarlanmamıştır — biri '
               'zehir danışma merkezine gelen çağrıların, öteki tek bir '
               'toksikoloji ünitesine yatanların serisidir; hastane '
               'öncesi ölümleri yakalamazlar. Buna karşılık '
               'ağır ve atipik seyirler vardır: iskemik inme ve nöbet, '
               'Türkiye’den bildirilen fulminan Guillain-Barré sendromu, '
               've kendine ağır zarar verme olguları. **Tohum en zehirli '
               'kısımdır**, ama yaprağın da belirgin zehirliliği vardır; '
               'bir olgu sunumunda 60 yaşında bir kadın bahçesindeki '
               'yapraklardan yaptığı 350 mL’lik bitkisel içeceği, '
               'bitkinin ne olduğunu bilmeden içmiş ve idrar '
               'retansiyonu, midriyazis ile sinüs taşikardisi '
               'gelişmiştir — yaprağı yemiş değil, **yapraklardan '
               'yapılmış bir içeceği içmiştir**; aynı içecekten 50 mL '
               'alan başka bir aile üyesinde hafif bilinç bulanıklığı '
               'olmuş ve kendiliğinden geçmiştir. '
               'Yayımlanmış serilerde fizostigmin merkezi sinir sistemi '
               'bulgularının daha erken geçmesini sağlamış ve istenmeyen '
               'etki bildirilmemiştir — bu bir tedavi bilgisidir, '
               'hekimin kararıdır. **Tür ayrımı önemlidir:** yukarıdaki '
               'olguların neredeyse tamamı *B. suaveolens*’e aittir; '
               '*B. sanguinea*’ya atfedilmiş bir insan zehirlenmesi '
               'olgusu bulunamadı. Bu, türün daha güvenli olduğu anlamına '
               'gelmez — türe özgü veri yokluğu anlamına gelir. '
               'Bitki birçok ülkede süs bitkisi olarak yetiştirilir ve '
               'tropan alkaloit taşıdığı halkça bilinmez; bir olguda taç '
               'yaprakları yemek süsü olarak yenmiştir. '
               'Gebelik, emzirme ve çocuklar için değerlendirme yoktur ve '
               'söz konusu olamaz. Çocukların ulaşamayacağı yerde '
               'tutulur. Güvenlik düzeyi "yüksek risk".',
        ilginc='Tür adı eski literatürde *Datura sanguinea* olarak '
               'geçer ve bu yalnız bir adlandırma ayrıntısı değil: '
               '1950’ler ve 60’larda bu türün alkaloitlerini ölçen '
               'çalışmalar o adla yayımlandığı için, bugün tür adıyla '
               'arama yapan biri onları bulamaz. Modern literatürde '
               '*B. sanguinea* için fitokimyasal veri "bildirilmemiş" '
               'diye geçiyor — boşluğun bir bölümü gerçek, bir bölümü '
               'adın değişmesinden.',
        ek=dict(
            mevsim='Türkiye’de doğal olarak yetişmez; toplama takvimi '
                   'yoktur ve toplanması söz konusu değildir.',
            yetisme='Kew’in kayıtlarına göre yayılışı 12 bölgedir ve '
                    'bunun beşi doğaldır: **Bolivya, Şili’nin kuzeyi, '
                    'Kolombiya, Ekvador ve Peru.** Kalan yedi bölge sonradan '
                    'girmiştir: Kosta Rika, Meksika’nın iki bölgesi, Yeni '
                    'Zelanda’nın iki bölgesi, Chatham Adaları ve Juan '
                    'Fernández Adaları. (Venezuela Kew’in listesinde '
                    'geçmez.) And’ların yüksek ve nemli kuşağında yetişir; '
                    'dünyanın başka yerlerinde süs bitkisi olarak '
                    'yetiştirilir.',
            yoresel='Türkçede yerleşik bir adı yok. Yerel adları: kırmızı '
                    'wandug, floripondio rojo, guando rojo.',
            karisma='**Aynı cinsin öteki türleriyle karıştırılması bu '
                    'kayıtta en önemli konudur ve ayırt edici özellik '
                    'çiçek rengidir:** *B. sanguinea* kırmızı, '
                    '*B. suaveolens* pembe, *B. candida* beyaz, '
                    '*B. aurea* sarı çiçeklidir. Bu sitede "toe" adıyla '
                    'bir *Brugmansia* kaydı daha vardır; o kayıt tür '
                    'düzeyinde değil, "*Brugmansia suaveolens*, '
                    '*B. arborea* ve diğerleri" diye cins düzeyinde '
                    'kurulmuştur ve güvenlik düzeyi de yüksek risktir. '
                    'Yayımlanmış insan zehirlenmesi olgularının neredeyse '
                    'tamamı *B. suaveolens*’e aittir. Cins ayrıca *Datura* ile karıştırılır; '
                    '*Datura* otsu ve çiçekleri yukarı bakar, '
                    '*Brugmansia* odunsu ve çiçekleri aşağı sarkar.',
        ),
        yasal='Bitkinin kendisi uluslararası bir denetim listesinde '
              'değildir ve taşıdığı skopolamin ile atropin ruhsatlı ilaç '
              'etken maddeleridir; bu ikisi ayrı konulardır. Ülke '
              'düzeyinde durum değişir. **Bu bir hukuk görüşü değildir; '
              'aşağıdaki yalnızca metnin ne saydığıdır.** ABD’nin '
              'Louisiana eyaletinde halüsinojen bitkileri sayan yasa, bu '
              'cinsten **Brugmansia arborea**’yı tek tek adlandırır; aynı '
              'listede **Datura spp.** cins düzeyinde ve '
              '**Methysticodendron amesianum** da sayılıdır — ikincisi '
              'Kew’e göre *Brugmansia × candida*’nın sinonimidir ve bu '
              'türün eski adı da *Datura sanguinea*’dır, yani '
              'adlandırmanın nasıl yorumlanacağı tartışmaya açıktır. Aynı '
              'yasa "salt estetik, peyzaj ya da dekoratif amaçlı" '
              'bulundurma, ekme, yetiştirme ve hasadı kapsam dışında '
              'bırakır. **Türkiye tarafında neyin arandığını yazmak '
              'gerekiyor,** çünkü "kısıtlama yok" demek ile "şu listede '
              'geçmiyor" demek aynı şey değildir. *Brugmansia* ne 1961 '
              'Uyuşturucu Maddeler Tek Sözleşmesi’nde, ne 1971 '
              'Psikotrop Maddeler Sözleşmesi’nde, ne de CITES '
              'eklerinde geçer. Türkiye’de üç resmî listeye bakıldı. '
              '(1) TİTCK’in **tıbbi bitki monograf listesi**: bu türün '
              'orada yer almadığı doğrulanmıştır. (2) TİTCK’in '
              '**eczane dışında satışı yasaklanan 38 kalemlik listesi**: '
              '38 kalemin dökümünde *Brugmansia* geçmez, buna karşılık '
              'aynı familyanın tropan alkaloitli droglarının çoğu adıyla '
              'sayılıdır — tatula yaprak ve çiçeği (*Folia Stramonii*, '
              '*Flores Stramonii*), güzel avrat otu (*Folia* ve '
              '*Herba Belladonnae*), banotu (*Folia Hyoscyami*) ve '
              'adamotu (*Radix Mandragorae*). (3) Tarım ve Orman '
              'Bakanlığı’nın **zehirli bitki listesi** (gıda amaçlı '
              'kullanımda zehirli sayılan bitkiler): bu listenin kendi '
              'dosyası bu sayfa için açılamadı, bu yüzden onun hakkında '
              'bir şey söylenmiyor. Yani cinsin yasak listelerinde '
              'görünmemesi, zararsız sayılmasından değil, bu listelerin '
              'drogları tek tek adlandırmasından geliyor.',
        etk=[
            ['Antikolinerjik ilaçlar (antihistaminikler, trisiklik '
             'antidepresanlar, bazı mesane ve mide-bağırsak ilaçları)',
             'Etki birikir; antikolinerjik zehirlenme ve deliryum riskini '
             'artırır.'],
            ['Dekstrometorfan, difenhidramin ve benzeri reçetesiz '
             'ilaçlar',
             'Aynı cinsle ilgili bildirilmiş olgularda bu birliktelik '
             'ağır seyirlere eşlik etmiştir.'],
        ],
        etk_en=[
            ['Anticholinergic medicines (antihistamines, tricyclic '
             'antidepressants, some bladder and gastrointestinal drugs)',
             'The effects add up, raising the risk of anticholinergic '
             'toxicity and delirium.'],
            ['Dextromethorphan, diphenhydramine and similar '
             'over-the-counter medicines',
             'In reported cases involving this genus such combinations '
             'have accompanied severe courses.'],
        ],
        kaynak=[
            ('Brugmansia sanguinea (Ruiz & Pav.) D.Don, World Checklist of Vascular Plants, Royal Botanic Gardens, Kew',
             'https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:814612-1'),
            ('C. Armijos, I. Cota ve S. González, “Traditional medicine applied by the Saraguro yachakkuna: a preliminary approach to the use of sacred and psychoactive plant species in the southern region of Ecuador”, Journal of Ethnobiology and Ethnomedicine 10:26, 2014',
             'https://pubmed.ncbi.nlm.nih.gov/24565054/'),
            ('C. Armijos, J. Ramírez ve G. Vidari, “Poorly investigated Ecuadorian medicinal plants”, Plants 11(12):1590, 2022',
             'https://doi.org/10.3390/plants11121590'),
            ('C. Fischer ve ark., “Isolation, expression and biochemical characterization of recombinant hyoscyamine-6β-hydroxylase from Brugmansia sanguinea — tuning the scopolamine production”, MedChemComm 9(5), 2018',
             'https://pubmed.ncbi.nlm.nih.gov/30108978/'),
            ('U. V. Doan ve ark., “Datura and Brugmansia plants related antimuscarinic toxicity: an analysis of poisoning cases reported to the Taiwan poison control center”, Clinical Toxicology 57(4), 2019',
             'https://pubmed.ncbi.nlm.nih.gov/30522351/'),
            ('G. K. Isbister ve ark., “Presumed Angel’s trumpet (Brugmansia) poisoning: clinical effects and epidemiology”, Emergency Medicine (Fremantle) 15(4), 2003',
             'https://pubmed.ncbi.nlm.nih.gov/14631706/'),
            ('K. P. Jayawickreme, K. V. C. Janaka ve S. A. S. P. Subasinghe, “Unknowing ingestion of Brugmansia suaveolens leaves presenting with signs of anticholinergic toxicity: a case report”, Journal of Medical Case Reports 13(1):322, 2019',
             'https://pubmed.ncbi.nlm.nih.gov/31665073/'),
            ('European Food Safety Authority (EFSA), M. Binaglia ve ark., “Assessment of the conclusions of the joint FAO/WHO expert meeting on tropane alkaloids”, EFSA Journal 20(4):e07229, 2022',
             'https://pubmed.ncbi.nlm.nih.gov/35386926/'),
            ('L. González-Gómez ve ark., “Improved analytical approach for determination of tropane alkaloids in leafy vegetables based on µ-QuEChERS combined with HPLC-MS/MS”, Toxins 14(10):650, 2022',
             'https://pubmed.ncbi.nlm.nih.gov/36287919/'),
            ('A. M. Algradi ve ark., “Review on the genus Brugmansia: traditional usage, phytochemistry, pharmacology, and toxicity”, Journal of Ethnopharmacology 279:113910, 2021',
             'https://pubmed.ncbi.nlm.nih.gov/33571613/'),
            ('U. Möbus, G. Demmler ve K. Schulz, “Tödlicher Badeunfall unter Tropanalkaloid-Einfluss”, Archiv für Kriminologie 210(1–2), 2002',
             'https://pubmed.ncbi.nlm.nih.gov/12365330/'),
            ('S. Takeshima ve ark., “Acute encephalopathy due to angel’s trumpet intoxication: a case report and literature review”, Rinsho Shinkeigaku 57(5), 2017',
             'https://pubmed.ncbi.nlm.nih.gov/28450691/'),
            ('E. Colosimo ve ark., “Ischemic stroke and provoked seizure as a manifestation of Brugmansia suaveolens acute intoxication”, Clinical Neuropharmacology 44(6), 2021',
             'https://pubmed.ncbi.nlm.nih.gov/34516441/'),
            ('E. Sevketoglu ve ark., “An unusual cause of fulminant Guillain-Barré syndrome: angel’s trumpet”, Pediatric Neurology 43(5), 2010',
             'https://pubmed.ncbi.nlm.nih.gov/20933184/'),
            ('A. Marneros, P. Gutmann ve F. Uhlmann, “Self-amputation of penis and tongue after use of Angel’s Trumpet”, European Archives of Psychiatry and Clinical Neuroscience 256(7), 2006',
             'https://pubmed.ncbi.nlm.nih.gov/16783491/'),
            ('Y. Kim ve ark., “Intoxication by angel’s trumpet: case report and literature review”, BMC Research Notes 7:553, 2014',
             'https://pubmed.ncbi.nlm.nih.gov/25138632/'),
            ('Louisiana Revised Statutes 40:989.1, “Unlawful production, manufacture, distribution, or possession of hallucinogenic plants; exceptions”',
             'https://www.legis.la.gov/legis/ViewDocument.aspx?d=318544'),
            ('TİTCK Tıbbi Bitki Listesi, Türkiye İlaç ve Tıbbî Cihaz Kurumu',
             'https://www.titck.gov.tr/dinamikmodul/112'),
            ('Tarım ve Orman Bakanlığı, “Zehirli Bitki Listesi”',
             'https://www.tarimorman.gov.tr/konu/956/zehirli-bitki-listesi'),
            ['Tropane alkaloids in food and feed, EFSA Journal 2013;11(10):3386 — grup ARfD değerini kuran birincil görüş; Gıda Zinciri Bulaşanları Paneli, (-)-hiyosiyamin ile (-)-skopolamin toplamı için kilogram vücut ağırlığı başına 0,016 µg grup akut referans dozu belirledi; dayanağı insan gönüllü çalışmasındaki kalp hızı düşüşü',
 'https://efsa.europa.eu/en/efsajournal/pub/3386'],
        ],
        rel=['toe', 'sanpedro'],
        en=dict(
            name='Red angel’s trumpet',
            other='It has no established Turkish name; "kırmızı melek '
                  'borazanı" is the descriptive name used here. Red '
                  'wandug, floripondio rojo and guando rojo in the Andean '
                  'countries; older botanical writing uses the name '
                  '**Datura sanguinea**, so the older literature has to be '
                  'searched under that name. Neither the European '
                  'Medicines Agency nor Türkiye’s TİTCK has a monograph '
                  'for this species. **This is not a treatment option; the '
                  'plant carries tropane alkaloids and is poisonous.**',
            part='Flowers and leaves',
            uses=[
                ['Southern Ecuador — ritual use, applied externally',
                 'A 2014 field study in the Journal of Ethnobiology and '
                 'Ethnomedicine records that healers among the Saraguro of '
                 'southern Ecuador call *Brugmansia* species wandug or '
                 'floripondios, and that four species are found in the '
                 'area: the red-flowered **red wandug** '
                 '(*B. sanguinea*), the yellow-flowered *B. aurea*, the '
                 'white-flowered *B. candida* and the pink-flowered '
                 '*B. suaveolens*. In the same study’s table, the entry '
                 'for *B. sanguinea* reads: "They are used on humans and '
                 'animals. These species are applied **externally**." For '
                 'comparison, *B. suaveolens* is "taken in baths" and '
                 '*B. candida* used "to treat rheumatic pain".'],
                ['Regarded as dangerous',
                 'The same study relays a Kichwa myth: a goddess, insulted '
                 'by a vain man, puts a powder made of red wandug leaves '
                 'and flowers into his drink, and he loses his voice '
                 'forever — "as this plant is considered very dangerous '
                 'and may have negative effects if used inappropriately". '
                 'The authors also record that the flower is added to the '
                 'San Pedro cactus when it does not produce the desired '
                 'effect, noting that this use is not general among the '
                 'Saraguro healers.'],
            ],
            prep='**This page does not describe how it is prepared.** The '
                 'plant carries tropane alkaloids, is poisonous, and has '
                 'no dose accepted in any official monograph. Writing a '
                 'preparation method would mean writing out the '
                 'preparation of a substance of unknown dose that can '
                 'cause severe anticholinergic poisoning, so it is not '
                 'written. Ritual use is described on this page as a '
                 'cultural record, not as a recommendation. When handling '
                 'the plant, wash the hands and avoid contact with the '
                 'eyes.',
            science='There is **no efficacy study in humans** for this '
                    'species, and honesty requires saying more: **there is '
                    'almost no species-specific **modern** phytochemical data '
                    'either.** A 2022 inventory of Ecuadorian medicinal '
                    'plants in Plants writes, verbatim, "No information is '
                    'reported in literature" in the phytochemistry row for '
                    '*B. sanguinea* — while the same table does carry '
                    'alkaloid data for its relative *B. candida*. That the '
                    'species produces scopolamine has been shown at the '
                    'enzyme level: the hyoscyamine-6β-hydroxylase gene '
                    'that catalyses the last two steps of scopolamine '
                    'biosynthesis was isolated directly from '
                    '*B. sanguinea* in 2018. But that is **not a '
                    'concentration measurement**, and this page gives no '
                    'numerical alkaloid concentration for the species. For '
                    'a sense of magnitude, a genus-level measurement '
                    'offers a guide: a 2022 analysis measured 1,771 mg/kg '
                    'of scopolamine in the flowers and 297 mg/kg in the '
                    'leaves of the related *B. versicolor*. Against that, '
                    'the **group acute reference dose set by EFSA for the '
                    'sum of hyoscyamine and scopolamine is only '
                    '0.016 µg/kg body weight**, based on a decrease in '
                    'heart rate. Setting the two figures side by side '
                    'shows the difference in order of magnitude. Evidence '
                    'level "traditional".',
            safety='**This plant is poisonous and is not a treatment '
                   'option.** The tropane alkaloids it carries '
                   '(scopolamine, hyoscyamine, atropine) cause '
                   '**anticholinergic poisoning**. Two large published '
                   'series show the picture. Among 203 cases compiled from '
                   'the 1986–2015 records of the Taiwan poison control '
                   'centre (114 *Datura*, 89 *Brugmansia suaveolens*), the '
                   'most frequent findings were mydriasis (53.2%), '
                   'confusion (40%), tachycardia (35.5%), dry mouth '
                   '(35.5%), dizziness (34%), dry skin (32.5%) and '
                   'delirium (31%); 73 cases (36%) were severe and **none '
                   'of them died**. Among 33 *Brugmansia* cases reported '
                   'in Australia between 1990 and 2000 (the plant was '
                   'taken to be "presumed *Brugmansia*" from the patient’s '
                   'own description), mydriasis occurred in 100% (mean 29 '
                   'hours) and delirium in 88% (mean 18 hours); **there '
                   'were no deaths, no seizures and no arrhythmias other '
                   'than tachycardia.** So **no deaths were reported in '
                   'these two large series.** That should not be read as '
                   '"deaths do not happen", for two reasons. First, deaths '
                   'have been reported outside those series: in a forensic '
                   'case from 2002 a person who drank a decoction of '
                   'angel’s trumpet flowers drowned accidentally while '
                   'under the influence of tropane alkaloids, and a 2017 '
                   'review states that in severe cases "deaths have been '
                   'reported". Second, neither series was designed to '
                   'measure mortality — one is a series of calls to a '
                   'poison centre, the other of admissions to a single '
                   'toxicology unit; they do not capture pre-hospital '
                   'deaths. Severe and atypical courses do exist, '
                   'however: ischaemic stroke with seizure, a fulminant '
                   'Guillain-Barré syndrome reported from Türkiye, and '
                   'cases of severe self-harm. **The seeds are the most '
                   'toxic part**, but the leaves carry significant '
                   'toxicity too; in one case report a 60-year-old woman '
                   'drank 350 ml of a herbal beverage she had made from '
                   'leaves in her garden, not knowing what the plant was, '
                   'and developed urinary retention, mydriasis and sinus '
                   'tachycardia — she did not eat the leaves, she '
                   '**drank a drink made from them**; another family '
                   'member who took 50 ml of the same drink had mild '
                   'confusion, which resolved on its own. In the '
                   'published series, '
                   'physostigmine brought an earlier resolution of central '
                   'nervous system effects with no adverse events reported '
                   '— that is treatment information and a physician’s '
                   'decision. **The distinction between species matters:** '
                   'almost all the cases above belong to *B. suaveolens*, '
                   'and no human poisoning case attributed to '
                   '*B. sanguinea* could be found. That does not mean this '
                   'species is safer — it means species-specific data is '
                   'absent. The plant is grown as an ornamental in many '
                   'countries and the public does not generally know it '
                   'carries tropane alkaloids; in one case the petals were '
                   'eaten as a garnish. There is no assessment for '
                   'pregnancy, breastfeeding or children, and none is '
                   'conceivable. Keep out of reach of children. Safety '
                   'level "high risk".',
            fact='The species appears in older literature as *Datura '
                 'sanguinea*, and that is not merely a naming detail: '
                 'because the studies that measured this species’ '
                 'alkaloids in the 1950s and 1960s were published under '
                 'that name, anyone searching under the current name will '
                 'not find them. Modern literature records phytochemical '
                 'data for *B. sanguinea* as "not reported" — part of that '
                 'gap is real, and part of it is the change of name.',
            legal='The plant itself is not on any international control '
                  'list, and the scopolamine and atropine it carries are '
                  'active substances of licensed medicines; those are two '
                  'separate matters. The position differs from country to '
                  'country. **This is not a legal opinion; what follows '
                  'is only what the texts list.** The Louisiana statute '
                  'in the United States that enumerates hallucinogenic '
                  'plants names **Brugmansia arborea** of this genus '
                  'individually; the same list carries **Datura spp.** at '
                  'genus level and **Methysticodendron amesianum** as '
                  'well — the latter being, according to Kew, a synonym '
                  'of *Brugmansia × candida*, while this species’ own '
                  'former name was *Datura sanguinea*, so how the naming '
                  'should be read is open to argument. The same statute '
                  'exempts possession, planting, cultivation and harvest '
                  '"strictly for aesthetic, landscaping, or decorative '
                  'purposes". **On the Turkish side it has to be said '
                  'what was searched,** because "there is no restriction" '
                  'and "it does not appear on this list" are not the same '
                  'statement. *Brugmansia* appears neither in the 1961 '
                  'Single Convention on Narcotic Drugs, nor in the 1971 '
                  'Convention on Psychotropic Substances, nor in the '
                  'CITES appendices. Three official Turkish lists were '
                  'checked. (1) TİTCK’s **list of medicinal plant '
                  'monographs**: this species is confirmed absent from '
                  'it. (2) TİTCK’s **list of 38 items banned from sale '
                  'outside pharmacies**: *Brugmansia* does not appear '
                  'among the 38, whereas most of the tropane-alkaloid '
                  'drugs of the same family are named — thorn apple leaf '
                  'and flower (*Folia Stramonii*, *Flores Stramonii*), '
                  'deadly nightshade (*Folia* and *Herba Belladonnae*), '
                  'henbane (*Folia Hyoscyami*) and mandrake '
                  '(*Radix Mandragorae*). (3) The Ministry of '
                  'Agriculture and Forestry’s **poisonous plant list** '
                  '(plants treated as poisonous for food use): the file '
                  'of that list could not be opened for this page, so '
                  'nothing is said about it. The genus’s absence from '
                  'the prohibition lists, in other words, comes not from '
                  'its being treated as harmless but from the way those '
                  'lists name drugs one by one.',
            season='It does not grow naturally in Türkiye; there is no '
                   'harvest calendar and gathering it does not arise.',
            habitat='Kew records a range of 12 regions, five of them '
                    'native: **Bolivia, northern Chile, Colombia, Ecuador '
                    'and Peru.** The other seven are introduced: Costa Rica, '
                    'two regions of Mexico, two regions of New Zealand, the '
                    'Chatham Islands and the Juan Fernández Islands. '
                    '(Venezuela does not appear in Kew’s list.) It grows in '
                    'the high, humid belt of the Andes, and is cultivated as '
                    'an ornamental elsewhere in the world.',
            local='No established name in Turkish. Local names: red '
                  'wandug, floripondio rojo, guando rojo.',
            confusion='**Confusion with other species of the same genus is '
                      'the most important matter on this record, and the '
                      'distinguishing feature is flower colour:** '
                      '*B. sanguinea* is red, *B. suaveolens* pink, '
                      '*B. candida* white and *B. aurea* yellow. '
                      'There is a second *Brugmansia* record on this site '
                      'under the name "toe"; it is framed not at species '
                      'level but at genus level, as "*Brugmansia '
                      'suaveolens*, *B. arborea* and others", and its '
                      'safety level is also high risk. Almost all '
                      'published human poisoning cases belong to '
                      '*B. suaveolens*. The genus is also confused with '
                      '*Datura*; *Datura* is herbaceous with upward-facing '
                      'flowers, while *Brugmansia* is woody with flowers '
                      'that hang down.',
        ),
    ),
]
