WIKI = {
 'uzerlik':'Peganum_harmala','sedef':'Ruta_graveolens','sigla':'Liquidambar_orientalis','isirgan':'Urtica_dioica',
 'salep':'Salep','kekik':'Origanum_vulgare','adacayi':'Salvia_fruticosa','ihlamur':'Tilia_tomentosa',
 'papatya':'Matricaria_chamomilla','kantaron':'Hypericum_perforatum','ebegumeci':'Malva_sylvestris',
 'melisa':'Melissa_officinalis','biberiye':'Salvia_rosmarinus','lavanta':'Lavandula_angustifolia',
 'corekotu':'Nigella_sativa','kusburnu':'Rosa_canina','alic':'Crataegus_monogyna','meyan':'Glycyrrhiza_glabra',
 'rezene':'Fennel','defne':'Laurus_nobilis','murver':'Sambucus_nigra','karahindiba':'Taraxacum_officinale',
 'hayit':'Vitex_agnus-castus','sakiz':'Pistacia_lentiscus','ardic':'Juniperus_excelsa','pelin':'Artemisia_absinthium',
 'hashas':'Papaver_somniferum','banotu':'Hyoscyamus_niger','adamotu':'Mandragora_officinarum','safran':'Crocus_sativus',
 'ayahuasca':'Banisteriopsis_caapi','chacruna':'Psychotria_viridis','sanpedro':'Echinopsis_pachanoi',
 'koka':'Erythroxylum_coca','maca':'Lepidium_meyenii','muna':'Minthostachys_mollis','palosanto':'Bursera_graveolens',
 'mapacho':'Nicotiana_rustica','unadegato':'Uncaria_tomentosa','sangre':'Croton_lechleri',
 'chuchuhuasi':'Maytenus_macrocarpa','kinin':'Cinchona_officinalis','chanca':'Phyllanthus_niruri','toe':'Brugmansia',
 'guayusa':'Ilex_guayusa','achiote':'Bixa_orellana','kakao':'Theobroma_cacao','matico':'Piper_aduncum',
 'sinekmantari':'Amanita_muscaria','akadacayi':'Salvia_apiana'}

# POWO araması için tür adı
POWO = {
 'salep':'Anacamptis morio','kekik':'Origanum onites','ihlamur':'Tilia tomentosa','alic':'Crataegus monogyna',
 'ardic':'Juniperus excelsa','pelin':'Artemisia absinthium','adamotu':'Mandragora officinarum','toe':'Brugmansia suaveolens',
 'sanpedro':'Echinopsis pachanoi','biberiye':'Salvia rosmarinus','sinekmantari':None}

NCCIH = {'papatya':'chamomile','kantaron':'st-johns-wort','lavanta':'lavender','alic':'hawthorn','meyan':'licorice-root',
 'murver':'elderberry','karahindiba':'dandelion','hayit':'chasteberry','pelin':'mugwort','adacayi':'sage','unadegato':'cats-claw'}

E = 'https://www.ema.europa.eu/en/medicines/herbal/'
EMA = {'kekik':[('Thymi herba',E+'thymi-herba')],
 'papatya':[('Matricariae flos',E+'matricariae-flos')],
 'kantaron':[('Hyperici herba',E+'hyperici-herba-0')],
 'isirgan':[('Urticae folium',E+'urticae-folium'),('Urticae radix',E+'urticae-radix')],
 'adacayi':[('Salviae officinalis folium',E+'salviae-officinalis-folium')],
 'ihlamur':[('Tiliae flos',E+'tiliae-flos')],
 'ebegumeci':[('Malvae folium',E+'malvae-folium')],
 'melisa':[('Melissae folium',E+'melissae-folium')],
 'biberiye':[('Rosmarini folium',E+'rosmarini-folium'),('Biberiye (Rosemary) Uçucu Yağ Kalite Kontrol — Lokman Hekim Dergisi Cilt 15 Sayı 2, 2025', 'https://dergipark.org.tr/tr/pub/mutftd/article/1625732')],
 'lavanta':[('Lavandulae flos',E+'lavandulae-flos'),('Lavanta Yağı & Genetik Etkileşim: Epigenetik Perspektif — Lokman Hekim Dergisi Cilt 15 Sayı 1, 2025', 'https://dergipark.org.tr/tr/pub/mutftd/article/1587332')],
 'alic':[('Crataegi folium cum flore',E+'crataegi-folium-cum-flore')],
 'meyan':[('Liquiritiae radix',E+'liquiritiae-radix')],
 'rezene':[('Foeniculi amari fructus',E+'foeniculi-amari-fructus')],
 'murver':[('Sambuci flos',E+'sambuci-flos')],
 'karahindiba':[('Taraxaci radix cum herba',E+'taraxaci-radix-cum-herba')],
 'hayit':[('Agni casti fructus',E+'agni-casti-fructus')],
 'sakiz':[('Pistacia lentiscus resin (mastic), HMPC görüşü','https://www.ema.europa.eu/en/documents/herbal-opinion/final-opinion-hmpc-european-union-herbal-monograph-pistacia-lentiscus-l-resin-mastic_en.pdf')],
 'ardic':[('Juniperi galbulus (pseudo-fructus)',E+'juniperi-galbulus-pseudo-fructus'),('The Effectiveness of Juniper and Thyme Essential Oils in Reducing Test Anxiety — Lokman Hekim Dergisi Cilt 16 Sayı 1, 2026', 'https://dergipark.org.tr/tr/pub/mutftd/article/1797534')],
 'pelin':[('Absinthii herba',E+'absinthii-herba')]}

OTHER = {'uzerlik': [('Peganum harmala L.: A Review of Botany, Traditional Use, Phytochemistry, Pharmacology, Quality Marker, and Toxicity (Comb Chem High Throughput Screen 2024)', 'https://pubmed.ncbi.nlm.nih.gov/37350001/'), ('Peganum harmala intoxication, a case report', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4075715/')], 'sedef': [('Ruta Essential Oils: Composition and Bioactivities', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8400350/'), ('Seak ve ark., Ruta graveolens intoxication (Clin Toxicol 2007)', 'https://pubmed.ncbi.nlm.nih.gov/17364636/')], 'sigla': [('Ocsel ve ark., Effects of oriental sweet gum storax on porcine wound healing (J Invest Surg 2012)', 'https://pubmed.ncbi.nlm.nih.gov/22853813/'), ('Cengiz Baloglu ve ark., Evaluation of the Potential Therapeutic Properties of Liquidambar orientalis Oil (Chem Biodivers 2023)', 'https://pubmed.ncbi.nlm.nih.gov/37699128/')], 'salep': [('Molnár ve ark., Turkish graveyards as refuges for orchids against tuber harvest (Ecol Evol 2017)', 'https://pubmed.ncbi.nlm.nih.gov/29299298/'), ('DNA metabarcoding of orchid-derived products reveals widespread illegal orchid trade', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5627200/')], 'corekotu': [('Rounagh ve ark., Effects of Nigella sativa supplementation on lipid profiles in adults: an updated systematic review and meta-analysis (Clin Nutr ESPEN 2024)', 'https://pubmed.ncbi.nlm.nih.gov/38777430/'), ('Nigella sativa supplementation improves cardiometabolic indicators in prediabetes and type 2 diabetes: a meta-analysis', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9403837/'), ('Çörek Otu (Nigella sativa) Biyolojik ve Farmakolojik Özellikleri — Lokman Hekim Dergisi Cilt 13 Sayı 3, 2023', 'https://dergipark.org.tr/tr/pub/mutftd/article/1310960')], 'kusburnu': [('Christensen ve ark., Does the hip powder of Rosa canina (rosehip) reduce pain in osteoarthritis patients? A meta-analysis (Osteoarthritis Cartilage 2008)', 'https://pubmed.ncbi.nlm.nih.gov/18407528/')], 'defne': [('Dall’Acqua ve ark., Phytochemical composition and antioxidant activity of Laurus nobilis L. leaf infusion (J Med Food 2009)', 'https://pubmed.ncbi.nlm.nih.gov/19735189/'), ('Chemical Composition and Antimicrobial Activity of Laurus nobilis L. Essential Oils from Bulgaria', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6412751/')], 'safran': [('Hausenblas ve ark., Saffron (Crocus sativus L.) and major depressive disorder: a meta-analysis of randomized clinical trials (J Integr Med 2013)', 'https://pubmed.ncbi.nlm.nih.gov/24299602/'), ('Dai ve ark., Safety and Efficacy of Saffron for Treating Mild to Moderate Depression: A Systematic Review and Meta-analysis (J Nerv Ment Dis 2020)', 'https://pubmed.ncbi.nlm.nih.gov/32221179/')], 'banotu': [('Black henbane and its toxicity: a descriptive review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4224707/')], 'adamotu': [('Monadi ve ark., A Comprehensive Review on the Ethnopharmacology, Phytochemistry, Pharmacology, and Toxicology of the Mandragora Genus (Curr Pharm Des 2021)', 'https://pubmed.ncbi.nlm.nih.gov/33535944/'), ('In search of traces of the mandrake myth: the historical and ethnobotanical roots of its vernacular names', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8645077/')], 'hashas': [('Poppy Seed Tea: A Short Review and Case Study', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6513924/'), ('The origins and spread of the opium poppy revealed by genomics and seed morphometrics', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12079135/')], 'ayahuasca': [('Ayahuasca: A review of historical, pharmacological, and therapeutic aspects', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11114307/'), ('The pharmacological interaction of compounds in ayahuasca: a systematic review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7678905/'), ('A landscape analysis of psychedelic retreat organizations advertising online (PLOS ONE 2025)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12047835/')], 'chacruna': [('The pharmacological interaction of compounds in ayahuasca: a systematic review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7678905/'), ('Ayahuasca: A review of historical, pharmacological, and therapeutic aspects', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11114307/')], 'sanpedro': [('The Ethnopharmacological Use of Mescaline for Psychiatric Disorders: A Systematic Review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13072975/'), ('The Globalization of Traditional Medicine in Northern Peru: From Shamanism to Molecules', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3888705/'), ('Traditional medicinal plant use in Northern Peru: tracking two thousand years of healing culture', 'https://doi.org/10.1186/1746-4269-2-47'), ('Medicinal plants of the Andes and the Amazon - The magic and medicinal flora of Northern Peru', 'https://ethnobotanyjournal.org/index.php/era/article/view/1283')], 'koka': [('Coca: The History and Medical Significance of an Ancient Andean Tradition', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4838786/'), ('Travel medicine, coca and cocaine: demystifying and rehabilitating Erythroxylum', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6880514/'), ('UNODC: Bolivia to re-accede to UN drug convention, while making exception on coca leaf chewing (2013)', 'https://www.unodc.org/unodc/en/frontpage/2013/January/bolivia-to-re-accede-to-un-drug-convention-while-making-exception-on-coca-leaf-chewing.html')], 'maca': [('Ethnobiology and Ethnopharmacology of Lepidium meyenii (Maca), a Plant from the Peruvian Highlands', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3184420/'), ('Shin ve ark., Maca (L. meyenii) for improving sexual function: a systematic review (BMC Complement Altern Med 2010)', 'https://pubmed.ncbi.nlm.nih.gov/20691074/')], 'muna': [('Schmidt-Lebuhn, Ethnobotany, biochemistry and pharmacology of Minthostachys (Lamiaceae) (J Ethnopharmacol 2008)', 'https://pubmed.ncbi.nlm.nih.gov/18579110/'), ('Rojas-Armas ve ark., Potential Toxicity of the Essential Oil from Minthostachys mollis (J Toxicol 2019)', 'https://pubmed.ncbi.nlm.nih.gov/31929789/')], 'palosanto': [('Chemical Profiling, Sensory Qualities, and Bioactivities of Essential Oils from Aloysia citrodora and Bursera graveolens', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11857052/')], 'mapacho': [('Berlowitz ve ark., "Tobacco Is the Chief Medicinal Plant in My Work": Therapeutic Uses of Tobacco in Peruvian Amazonian Medicine (Front Pharmacol 2020)', 'https://pubmed.ncbi.nlm.nih.gov/33117182/'), ('Traditional Indigenous-Amazonian Therapy Involving Ceremonial Tobacco Drinking as Medicine', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11566090/')], 'sangre': [('ABD FDA: MYTESI (crofelemer) prescribing information, ilk onay 2012', 'https://www.accessdata.fda.gov/spl/data/bfd52d5f-2c7c-4bbe-8aed-b88d1f409907/bfd52d5f-2c7c-4bbe-8aed-b88d1f409907.xml'), ('de Albuquerque ve ark., A Review on Phytochemistry and Recent Pharmacology of Dragon’s Blood (Croton lechleri) (Planta Med 2025)', 'https://pubmed.ncbi.nlm.nih.gov/40043740/')], 'chuchuhuasi': [('Gonzalez ve ark., Chuchuhuasha, a drug used in folk medicine in the Amazonian and Andean areas (J Ethnopharmacol 1982)', 'https://pubmed.ncbi.nlm.nih.gov/7033668/')], 'kinin': [('Quinine, an old anti-malarial drug in a modern world: role in the treatment of malaria', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3121651/'), ('Discovery of Cinchona as Antimalarial, Viceroyalty of Peru, circa 1630', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13322439/')], 'chanca': [('Dhawan ve ark., Phyllanthus niruri (stone breaker) herbal therapy for kidney stones: a systematic review and meta-analysis (Can J Urol 2020)', 'https://pubmed.ncbi.nlm.nih.gov/32333735/')], 'toe': [('Chemical Compounds, Pharmacological and Toxicological Activity of Brugmansia suaveolens: A Review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7570077/')], 'guayusa': [('Health Benefits of Bioactive Compounds from the Genus Ilex, a Source of Traditional Caffeinated Beverages', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6265843/'), ('Kapp ve ark., General and Genetic Toxicology of Guayusa Concentrate (Ilex guayusa) (Int J Toxicol 2016)', 'https://pubmed.ncbi.nlm.nih.gov/26811391/')], 'achiote': [('Phytochemistry, biological activities and potential of annatto in natural colorant production', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4856788/'), ('Achiote (Bixa orellana L.): a natural source of pigment and vitamin E', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5430180/')], 'kakao': [('Zarrillo ve ark. 2018: The use and domestication of Theobroma cacao during the mid-Holocene in the upper Amazon', 'https://www.nature.com/articles/s41559-018-0697-x')], 'matico': [('Essential Oil from Piper aduncum: Chemical Analysis, Antimicrobial Assessment, and Literature Review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5622384/'), ('Piper aduncum essential oil: a promising insecticide, acaricide and antiparasitic. A review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8095093/')], 'sinekmantari': [('Amanita muscaria in the evolving novel psychoactive substances landscape: a narrative review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13246602/'), ('Reasons, Form of Ingestion and Side Effects Associated with Consumption of Amanita muscaria', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10142736/')], 'akadacayi': [('Krol ve ark., White Sage (Salvia apiana): a Ritual and Medicinal Plant of the Chaparral (Planta Med 2022)', 'https://pubmed.ncbi.nlm.nih.gov/33890254/')], 'kantaron': [('Linde ve ark. 2008, Cochrane: St John’s wort for major depression', 'https://pubmed.ncbi.nlm.nih.gov/18843608/'), ('Ng ve ark. 2017, Journal of Affective Disorders: Clinical use of Hypericum perforatum (St John’s wort) in depression, meta-analiz', 'https://pubmed.ncbi.nlm.nih.gov/28064110/')], 'pelin': [('Nobel Fizyoloji veya Tıp Ödülü 2015 (Tu Youyou, artemisinin)', 'https://www.nobelprize.org/prizes/medicine/2015/summary/')]}

# Elle seçilmiş Commons dosyaları (bitki id → dosya adı)
FILES = {'uzerlik': 'Peganum harmala Baikonur 04.jpg', 'sedef': 'Ruta graveolens RF.jpg', 'isirgan': 'Brännässla (Urtica Dioica).jpg', 'salep': '20260517 Anacamptis morio 02.jpg', 'kekik': '盆栽馬郁蘭 Origanum onites -香港公園 Hong Kong Park- (9237373187).jpg', 'adacayi': 'Salvia fruticosa kz07.jpg', 'papatya': 'Kamomillasaunio (Matricaria recutita).JPG', 'kantaron': '(MHNT) Hypericum perforatum flower and buttons.jpg', 'ebegumeci': 'Mallow January 2008-1.jpg', 'melisa': 'Mélisse Feuilles FR 2013b.jpg', 'biberiye': 'Rosmarinus officinalis in Vieussan.jpg', 'corekotu': 'Nigella sativa 003.JPG', 'kusburnu': 'Rosa canina focus stacked-20220522-RM-123334.jpg', 'alic': '20260508 Crataegus 04.jpg', 'meyan': 'Glycyrrhiza glabra Y01.jpg', 'defne': 'Laurus-nobilis-Sitia-Crete.jpg', 'murver': "Sambucus Nigra 'Guincho Purple'. Locatie, Tuinen Mien Ruys 02.jpg", 'karahindiba': 'Gewöhnlicher Löwenzahn.jpg', 'hayit': 'Vitex agnus-castus flowers.jpg', 'sakiz': 'Pistacia lentiscus flower.jpg', 'ardic': 'Караул-Оба, ветки, Крым, Karaul Oba, Crimea.jpg', 'pelin': 'Artemisia absinthium in Aveyron (2).jpg', 'hashas': 'Schlafmohn IMG 2141.jpg', 'banotu': 'Hyoscyamus niger Altaguardia 02.jpg', 'adamotu': 'Mandragora autumnalis1432.JPG', 'safran': 'Crocus sativus sahuran.jpg', 'chacruna': 'Feuilles de Psychotria viridis.jpg', 'sanpedro': 'Echinopsis pachanoi 2.jpg', 'koka': 'Coca (Erythroxylum coca) en Meta (Colombia) 2.jpg', 'maca': 'Lepidium meyenii.jpg', 'muna': 'Muña creciendo de manera silvestre en la quebrada de Aquilpo.jpg', 'palosanto': 'Bursera graveolens.jpg', 'mapacho': 'P1000513 Nicotiana rustica (Aztec tobacco, wild tobacco) (Solanaceae) Plant.JPG', 'kinin': 'Cinchona officinalis (DITSL).JPG', 'chanca': 'Quebra-Pedra. Phyllanthus niruri.JPG', 'toe': 'Brugmansia suaveolens 3.jpg', 'guayusa': 'View of Ilex guayusa from above.jpg', 'achiote': 'Bixa orellana fruit open.jpg', 'kakao': '20260317 Theobroma cacao 01.jpg', 'matico': 'Starr-021122-0064-Piper aduncum-stems-Nahiku-Maui (24257849110).jpg', 'sinekmantari': 'Fliegenpilz fly agaric Amanita muscaria.JPG', 'akadacayi': 'White sage.jpg', 'sigla': 'Liquidambar orientalis - Turkish sweetgum 02.jpg', 'lavanta': 'Lavande off FR 2012.jpg', 'ayahuasca': '3209-Banisteriopsis caapi-Teplice BZ.jpg', 'chuchuhuasi': 'Corteza de Chuchuhuasi (Maytenus macrocarpa) cortada en el Centro Takiwasi, 2010.jpg', 'unadegato': 'Corteza y espina curva de uña de gato (Uncaria tomentosa).jpg', 'ihlamur': 'Atlas roslin pl Lipa srebrzysta 7298 8090.jpg', 'rezene': 'Foeniculum vulgare flower.JPG', 'sangre': "Croton drago (or lechleri), the Dragon's Blood tree (11239908285).jpg"}

# ---- 51–100 ----
POWO.update({'nane': 'Mentha × piperita', 'zeytin': 'Olea europaea', 'sumak': 'Rhus coriaria', 'nar': 'Punica granatum', 'yarpuz': 'Mentha pulegium', 'civanpercemi': 'Achillea millefolium', 'okseotu': 'Viscum album', 'kapari': 'Capparis spinosa', 'hatmi': 'Althaea officinalis', 'kizilcik': 'Cornus mas', 'sarimsak': 'Allium sativum', 'cemen': 'Trigonella foenum-graecum', 'kimyon': 'Cuminum cyminum', 'keten': 'Linum usitatissimum', 'kudretnari': 'Momordica charantia', 'zakkum': 'Nerium oleander', 'sigirkuyrugu': 'Verbascum thapsus', 'kokboya': 'Rubia tinctorum', 'kina': 'Lawsonia inermis', 'gucigdemi': 'Colchicum autumnale', 'tatula': 'Datura stramonium', 'cehri': 'Rhamnus cathartica', 'altinkok': 'Rhodiola rosea', 'efedra': 'Ephedra sinica', 'kenevir': 'Cannabis sativa', 'cay': 'Camellia sinensis', 'isgin': 'Rheum ribes', 'zerdecal': 'Curcuma longa', 'yabaniigde': 'Hippophae rhamnoides', 'ginseng': 'Panax ginseng', 'huito': 'Genipa americana', 'guarana': 'Paullinia cupana', 'camucamu': 'Myrciaria dubia', 'acai': 'Euterpe oleracea', 'yopo': 'Anadenanthera peregrina', 'chiricsanango': 'Brunfelsia grandiflora', 'kinoa': 'Chenopodium quinoa', 'kantuta': 'Cantua buxifolia', 'yacon': 'Smallanthus sonchifolius', 'sachainchi': 'Plukenetia volubilis', 'molle': 'Schinus molle', 'copaiba': 'Copaifera langsdorffii', 'andiroba': 'Carapa guianensis', 'abuta': 'Cissampelos pareira', 'aguaymanto': 'Physalis peruviana', 'pauarco': 'Handroanthus impetiginosus', 'ekinezya': 'Echinacea purpurea', 'peyote': 'Lophophora williamsii', 'karayilan': 'Actaea racemosa', 'cucepalmiye': 'Serenoa repens'})
NCCIH.update({'nane': 'peppermint-oil', 'sarimsak': 'garlic', 'cemen': 'fenugreek', 'keten': 'flaxseed-and-flaxseed-oil', 'nar': 'pomegranate', 'okseotu': 'european-mistletoe', 'altinkok': 'rhodiola', 'efedra': 'ephedra', 'cay': 'green-tea', 'zerdecal': 'turmeric', 'ginseng': 'asian-ginseng', 'acai': 'acai', 'ekinezya': 'echinacea', 'karayilan': 'black-cohosh', 'cucepalmiye': 'saw-palmetto'})
EMA.update({'nane': [('Menthae piperitae folium', 'https://www.ema.europa.eu/en/medicines/herbal/menthae-piperitae-folium')], 'zeytin': [('Oleae folium', 'https://www.ema.europa.eu/en/medicines/herbal/oleae-folium')], 'civanpercemi': [('Millefolii herba', 'https://www.ema.europa.eu/en/medicines/herbal/millefolii-herba')], 'keten': [('Lini semen', 'https://www.ema.europa.eu/en/medicines/herbal/lini-semen')], 'cemen': [('Trigonellae foenugraeci semen', 'https://www.ema.europa.eu/en/medicines/herbal/trigonellae-foenugraeci-semen')], 'sarimsak': [('Allium sativum bulbus değerlendirme raporu', 'https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-allium-sativum-l-bulbus_en.pdf')], 'hatmi': [('Althaea officinalis radix değerlendirme raporu (taslak)', 'https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-althaea-officinalis-l-radix_en.pdf')], 'sigirkuyrugu': [('Verbascum flos değerlendirme raporu', 'https://www.ema.europa.eu/en/documents/herbal-report/superseded-assessment-report-verbascum-thapsus-l-v-densiflorum-bertol-v-phlomoides-l-flos-traditional-use_en.pdf')], 'ekinezya': [('Echinacea purpurea herba değerlendirme raporu', 'https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-echinacea-purpurea-l-moench-herba-recens_en.pdf')], 'karayilan': [('Cimicifugae rhizoma', 'https://www.ema.europa.eu/en/medicines/herbal/cimicifugae-rhizoma')], 'zerdecal': [('Curcumae longae rhizoma', 'https://www.ema.europa.eu/en/medicines/herbal/curcumae-longae-rhizoma')], 'altinkok': [('Rhodiolae roseae rhizoma et radix', 'https://www.ema.europa.eu/en/medicines/herbal/rhodiolae-roseae-rhizoma-et-radix')], 'cehri': [('Frangulae cortex (akraba tür)', 'https://www.ema.europa.eu/en/medicines/herbal/frangulae-cortex')]})
OTHER.update({'sumak': [('Sumac (Rhus coriaria L.) and Human Metabolic Health: A Systematic Review and Meta-Analysis', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12671535/'), ('Alsamri ve ark., Pharmacological and Antioxidant Activities of Rhus coriaria L. (Sumac) (Antioxidants 2021)', 'https://pubmed.ncbi.nlm.nih.gov/33430013/')], 'yarpuz': [('Anderson ve ark., Pennyroyal toxicity: measurement of toxic metabolite levels in two cases and review of the literature (Ann Intern Med 1996)', 'https://pubmed.ncbi.nlm.nih.gov/8633832/'), ('Toxicities of Herbal Abortifacients', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10192026/')], 'kapari': [('Caper (Capparis spinosa L.): An Updated Review on Its Phytochemistry, Nutritional Value, Traditional Uses, and Therapeutic Potential', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9353632/')], 'kizilcik': [('Hosseinpour-Jaghdani ve ark., Cornus mas: a review on traditional uses and pharmacological properties (J Complement Integr Med 2017)', 'https://pubmed.ncbi.nlm.nih.gov/28782352/'), ('Cornelian cherry, cardiometabolic health, and dietary intake: a GRADE-assessed systematic review and meta-analysis', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12326813/')], 'kimyon': [('Tavakoli-Rouzbehani ve ark., The effects of Cuminum cyminum on glycemic parameters: A systematic review and meta-analysis (J Ethnopharmacol 2021)', 'https://pubmed.ncbi.nlm.nih.gov/34371114/')], 'kudretnari': [('Laczkó-Zöld ve ark., The metabolic effect of Momordica charantia cannot be determined based on the available clinical evidence: a systematic review and meta-analysis (Front Nutr 2023)', 'https://pubmed.ncbi.nlm.nih.gov/38274207/')], 'zakkum': [('Human Deaths Related to Oleander Poisoning: A Review of the Literature', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11946565/'), ('Oleander and Datura Poisoning: An Update', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6996654/')], 'kokboya': [('Westendorf ve ark., The genotoxicity of lucidin, a natural component of Rubia tinctorum L. (Cell Biol Toxicol 1988)', 'https://pubmed.ncbi.nlm.nih.gov/3069188/')], 'kina': [('Hypersensitivity reactions due to black henna tattoos and their components', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5385600/'), ('The Henna pigment Lawsone activates the Aryl Hydrocarbon Receptor and impacts skin homeostasis', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6659674/')], 'gucigdemi': [('Colchicine: an ancient drug with novel applications', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5812812/'), ('Brvar ve ark., Acute poisoning with autumn crocus (Colchicum autumnale L.) (Wien Klin Wochenschr 2004)', 'https://pubmed.ncbi.nlm.nih.gov/15088997/')], 'tatula': [('Oleander and Datura Poisoning: An Update', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6996654/')], 'kenevir': [('Phytochemical and genetic analyses of ancient cannabis from Central Asia', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2639026/'), ('In the weeds: A comprehensive review of cannabis; its chemical complexity, biosynthesis, and healing abilities', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11269304/')], 'isgin': [('What we already know about rhubarb: a comprehensive review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7448319/'), ('Rheum ribes extracts on insulin resistance in type 2 diabetes: a randomized controlled trial', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9926739/')], 'yabaniigde': [('Phytochemistry, health benefits, and food applications of sea buckthorn (Hippophae rhamnoides L.): A comprehensive review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9763470/')], 'huito': [('Franco ve ark., Phytochemical constitution and pharmacological effects of Genipa americana L. (Rubiaceae): a review (Braz J Biol 2025)', 'https://pubmed.ncbi.nlm.nih.gov/40172451/'), ('Brauch ve ark., Jagua blue derived from Genipa americana L. fruit: A natural alternative to blue food colorants? (Food Res Int 2016)', 'https://pubmed.ncbi.nlm.nih.gov/28460930/')], 'guarana': [('Hack ve ark., Effect of Guarana (Paullinia cupana) on Cognitive Performance: A Systematic Review and Meta-Analysis (Nutrients 2023)', 'https://pubmed.ncbi.nlm.nih.gov/36678305/')], 'camucamu': [('Inoue ve ark., Tropical fruit camu-camu (Myrciaria dubia) has anti-oxidative and anti-inflammatory properties (J Cardiol 2008)', 'https://pubmed.ncbi.nlm.nih.gov/18922386/'), ('Antioxidant and Associated Capacities of Camu Camu (Myrciaria dubia): A Systematic Review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4296744/')], 'yopo': [('Contemporary Uses of Vilca (Anadenanthera colubrina var. cebil): A Major Ritual Plant in the Andes', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11397254/'), ('Chemical evidence for the use of multiple psychotropic plants in a 1,000-year-old ritual bundle from South America', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6561276/')], 'chiricsanango': [('Chiricaspi (Brunfelsia grandiflora, Solanaceae), a Pharmacologically Promising Plant', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6161290/'), ('Monteagudo-Romero ve ark., Traditional Knowledge and Therapeutic Application of Chiric Sanango in an Amazonian Rehabilitation Center (J Psychoactive Drugs 2026)', 'https://pubmed.ncbi.nlm.nih.gov/41543039/')], 'kinoa': [('Vega-Gálvez ve ark., Nutrition facts and functional potential of quinoa, an ancient Andean grain: a review (J Sci Food Agric 2010)', 'https://pubmed.ncbi.nlm.nih.gov/20814881/')], 'kantuta': [('Biogeographical Relationships and Diversity in the Peruvian Flora Reported by Hipólito Ruiz and José Pavón: Vegetation, Uses and Anthropology', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9953382/')], 'yacon': [('Impacts of Yacon Syrup (Smallanthus sonchifolius) on Human Health: A Systematic Review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11902191/')], 'sachainchi': [('Evaluating the Potential of Plukenetia volubilis (Sacha Inchi) in Alleviating Cardiovascular Disease Risk Factors: A Mini Review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10675584/'), ('Safety evaluation of Plukenetia volubilis seeds', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11403395/')], 'molle': [('Consuming Kero: Molle Beer and Wari social identity in Andean Peru (Journal of Anthropological Archaeology)', 'https://www.sciencedirect.com/science/article/abs/pii/S027841652100060X')], 'copaiba': [('da Trindade ve ark., Copaifera of the Neotropics: A Review of the Phytochemistry and Pharmacology (Int J Mol Sci 2018)', 'https://pubmed.ncbi.nlm.nih.gov/29783680/')], 'andiroba': [('Bioactive limonoids from Carapa guianensis seeds oil and the sustainable use of its by-products', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10068018/'), ('Miot ve ark., Comparative study of the topical effectiveness of Andiroba oil and DEET 50% as repellent for Aedes sp. (Rev Inst Med Trop Sao Paulo 2004)', 'https://pubmed.ncbi.nlm.nih.gov/15517027/')], 'abuta': [('Phytochemical and Pharmacological Investigation of Ethanol Extract of Cissampelos pareira', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4243265/')], 'aguaymanto': [('Physical and chemical characteristics of goldenberry fruit (Physalis peruviana L.)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4375240/')], 'pauarco': [('Tabebuia impetiginosa: A Comprehensive Review on Traditional Uses, Phytochemistry, and Immunopharmacological Properties', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7571111/'), ('Gómez Castellanos ve ark., Red Lapacho (Tabebuia impetiginosa): a global ethnopharmacological commodity? (J Ethnopharmacol 2009)', 'https://pubmed.ncbi.nlm.nih.gov/18992801/')], 'peyote': [('An Overview on the Hallucinogenic Peyote and Its Alkaloid Mescaline: The Importance of Context, Ceremony and Culture', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10746114/'), ('El-Seedi ve ark., Prehistoric peyote use: alkaloid analysis and radiocarbon dating of archaeological specimens of Lophophora from Texas (J Ethnopharmacol 2005)', 'https://pubmed.ncbi.nlm.nih.gov/15990261/')]})
FILES.update({'zeytin': 'Olive fruit on the branch (2007).jpg', 'sarimsak': 'Garlic bulbs and cloves.jpg', 'sigirkuyrugu': 'Mollein (Verbascum thapsus) yellow flowers.jpg', 'tatula': 'Datura stramonium white flower.jpg', 'altinkok': 'Rhodiola rosea flowers.JPG', 'efedra': 'Ephedra distachya berries 1.jpg'})

# Ek araştırma kaynakları (Ekim 2026): kaynağı zayıf kayıtlar için derleme ve klinik çalışmalar
_EK_KAYNAK = {
 'ebegumeci': [('Malva sylvestris: fitokimyasal profil, farmakolojik etkiler ve güvenlik (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9898411/')],
 'melisa': [('Melisanın psikolojik iyi oluş üzerindeki klinik etkinliği ve tolere edilebilirliği (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11510126/')],
 'biberiye': [('Rosmarinus officinalis: fitokimya ve biyolojik etkinlik üzerine güncel derleme', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5905578/')],
 'kusburnu': [('Christensen ve ark., Kuşburnu tozu kireçlenme ağrısını azaltır mı? Randomize çalışmaların meta-analizi (Osteoarthritis Cartilage 2008)', 'https://pubmed.ncbi.nlm.nih.gov/18407528/')],
 'rezene': [('Badgujar ve ark., Foeniculum vulgare: botanik, fitokimya, farmakoloji ve toksikoloji (derleme) (Biomed Res Int 2014)', 'https://pubmed.ncbi.nlm.nih.gov/25162032/')],
 'sakiz': [('Sakız (Pistacia lentiscus) reçinesinin insan sağlığı üzerindeki etkileri (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8838553/')],
 'ardic': [('Juniperus metabolitlerinin farmasötik potansiyeli (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6165314/'),
           ('Taşköprü’de (Kastamonu) tıbbi bitkiler üzerine etnobotanik çalışma', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9630845/')],
 'unadegato': [('Kedi tırnağı ekstrelerinin iltihap ve bağışıklık üzerine etkileri: sistematik derleme ve meta-analiz', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11176511/')],
 'chuchuhuasi': [('Gonzalez ve ark., Chuchuhuasha: Amazon ve And halk tıbbında kullanılan bir drog, kimyasal çalışma (J Ethnopharmacol 1982)', 'https://pubmed.ncbi.nlm.nih.gov/7033668/')],
 'chanca': [('Dhawan ve ark., Phyllanthus niruri ve böbrek taşı: klinik etkinlik üzerine sistematik derleme ve meta-analiz (Can J Urol 2020)', 'https://pubmed.ncbi.nlm.nih.gov/32333735/')],
 'toe': [('Brugmansia suaveolens: kimyasal bileşikler, farmakolojik ve toksikolojik etkiler (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7570077/')],
 'kakao': [('Kakaonun tansiyon üzerindeki etkisi (Cochrane derlemesi)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6478304/')],
 'sinekmantari': [('Amanita muscaria: toksikolojik riskler ve klinik sonuçlar (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13246602/')],
 'akadacayi': [('Krol ve ark., Ak adaçayı (Salvia apiana): chaparral’ın ritüel ve tıbbi bitkisi (Planta Med 2022)', 'https://pubmed.ncbi.nlm.nih.gov/33890254/')],
 'zeytin': [('Zeytin yaprağı ekstresinin kalp-damar risk etkenlerine etkisi: randomize çalışmaların meta-analizi', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9585795/')],
 'nar': [('Narın tedavi edici etkileri: klinik çalışmaların güncel derlemesi', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8595036/')],
 'civanpercemi': [('Ali ve ark., Achillea millefolium: farmakognozi, fitokimya ve farmakoloji (derleme) (Phytother Res 2017)', 'https://pubmed.ncbi.nlm.nih.gov/28618131/')],
 'okseotu': [('Kanser tedavisinde ökseotu ekstreleri (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9398055/')],
 'kapari': [('Kapari (Capparis spinosa): fitokimya, besin değeri, geleneksel kullanım (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9353632/')],
 'hatmi': [('Öksürükte iyi yerleşmiş ve geleneksel bitkisel ekstreler (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11120585/')],
 'kimyon': [('Tavakoli-Rouzbehani ve ark., Kimyonun kan şekeri üzerindeki etkileri: kontrollü çalışmaların meta-analizi (J Ethnopharmacol 2021)', 'https://pubmed.ncbi.nlm.nih.gov/34371114/')],
 'kudretnari': [('Kudret narının tip 2 diyabette kan şekeri ve kan yağları üzerine etkisi: meta-analiz', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11112315/')],
 'sigirkuyrugu': [('İspanyol halk tıbbında sığırkuyruğu kullanımının bilimsel açıklamaları (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8301161/')],
 'kokboya': [('Westendorf ve ark., Kök boya köküyle uzun süreli beslenen sıçanlarda kanserojenlik ve DNA hasarı (Carcinogenesis 1998)', 'https://pubmed.ncbi.nlm.nih.gov/9886573/')],
 'cehri': [('Hidroksiantrasen türevlerinin gıdada kullanım güvenliği (EFSA)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7009633/')],
 'efedra': [('Efedra ve efedrin: kalp-damar ve sinir sistemi etkileri', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC99410/')],
 'cay': [('Yeşil çay (Camellia sinensis): fitokimya, farmakoloji ve toksikoloji (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9231383/')],
 'yabaniigde': [('Yabani iğde (Hippophae rhamnoides): fitokimya, sağlık etkileri ve gıda kullanımı (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9763470/')],
 'ginseng': [('Coon ve ark., Panax ginseng: yan etkiler ve ilaç etkileşimleri üzerine sistematik derleme (Drug Saf 2002)', 'https://pubmed.ncbi.nlm.nih.gov/12020172/')],
 'guarana': [('Hack ve ark., Guaranın bilişsel performansa etkisi: sistematik derleme ve meta-analiz (Nutrients 2023)', 'https://pubmed.ncbi.nlm.nih.gov/36678305/')],
 'acai': [('Açaí sağlıkta ve hastalıkta: eleştirel derleme', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9965320/')],
 'kinoa': [('Kinoanın besin profili, biyoaktif bileşenleri ve sağlığa etkileri (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11273950/')],
 'yacon': [('Yakon şurubunun insan sağlığına etkileri: son on yılın sistematik derlemesi', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11902191/')],
 'molle': [('Schinus molle (pirul) ağacının şeker hastalığına karşı özellikleri (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12654967/')],
 'copaiba': [('Arruda ve ark., Copaifera cinsi: kimyasal yapı, biyolojik etkinlik ve analiz yöntemleri (derleme) (Biomed Pharmacother 2019)', 'https://pubmed.ncbi.nlm.nih.gov/30396065/')],
 'abuta': [('Cissampelos pareira etanol ekstresinin fitokimyasal ve farmakolojik incelemesi', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4243265/')],
 'aguaymanto': [('Aguaymanto (Physalis peruviana) meyveleri ve fonksiyonel gıda olarak önemi (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12026485/')],
 'cucepalmiye': [('Serenoa repens ve iyi huylu prostat büyümesine bağlı idrar şikâyetleri (güncel Cochrane derlemesi)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11216968/')],
}
for _k, _v in _EK_KAYNAK.items():
    OTHER.setdefault(_k, []).extend(_v)
BAYTOP = 'Baytop T. Türkiye’de Bitkiler ile Tedavi: Geçmişte ve Bugün. 3. baskı (yay. haz. F. Baytop Günergun). Ankara: Nobel Tıp Kitabevleri; 2021.'

# ---- 101–119 ----
POWO.update({'zencefil': 'Zingiber officinale', 'kediotu': 'Valeriana officinalis', 'ginkgo': 'Ginkgo biloba', 'aloe': 'Aloe vera', 'tarcin': 'Cinnamomum verum', 'karanfil': 'Syzygium aromaticum', 'okaliptus': 'Eucalyptus globulus', 'ashwagandha': 'Withania somnifera', 'keciboynuzu': 'Ceratonia siliqua', 'hibiskus': 'Hibiscus sabdariffa', 'sinameki': 'Senna alexandrina', 'mersin': 'Myrtus communis', 'enginar': 'Cynara cardunculus', 'devedikeni': 'Silybum marianum', 'altinmuhur': 'Hydrastis canadensis', 'tatliot': 'Anthoxanthum nitens', 'ayiuzumu': 'Arctostaphylos uva-ursi', 'kirmizikaraagac': 'Ulmus rubra', 'kankoku': 'Sanguinaria canadensis'})
NCCIH.update({'zencefil': 'ginger', 'kediotu': 'valerian', 'ginkgo': 'ginkgo', 'aloe': 'aloe-vera', 'tarcin': 'cinnamon', 'ashwagandha': 'ashwagandha', 'devedikeni': 'milk-thistle', 'altinmuhur': 'goldenseal'})
EMA.update({'zencefil': [('Zingiberis rhizoma', 'https://www.ema.europa.eu/en/medicines/herbal/zingiberis-rhizoma')], 'kediotu': [('Valerianae radix', 'https://www.ema.europa.eu/en/medicines/herbal/valerianae-radix')], 'ginkgo': [('Ginkgo folium', 'https://www.ema.europa.eu/en/medicines/herbal/ginkgo-folium')], 'tarcin': [('Cinnamomi cortex', 'https://www.ema.europa.eu/en/medicines/herbal/cinnamomi-cortex')], 'karanfil': [('Caryophylli floris aetheroleum', 'https://www.ema.europa.eu/en/medicines/herbal/caryophylli-floris-aetheroleum')], 'okaliptus': [('Eucalypti aetheroleum', 'https://www.ema.europa.eu/en/medicines/herbal/eucalypti-aetheroleum')], 'sinameki': [('Sennae folium', 'https://www.ema.europa.eu/en/medicines/herbal/sennae-folium')], 'enginar': [('Cynarae folium', 'https://www.ema.europa.eu/en/medicines/herbal/cynarae-folium')], 'devedikeni': [('Silybi mariani fructus', 'https://www.ema.europa.eu/en/medicines/herbal/silybi-mariani-fructus')], 'ayiuzumu': [('Uvae ursi folium', 'https://www.ema.europa.eu/en/medicines/herbal/uvae-ursi-folium')]})
for _k, _v in {'ashwagandha': [('Ashwagandha ile ilişkili karaciğer hasarı: Hindistan’dan vaka serisi ve literatür derlemesi', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10531359/')], 'keciboynuzu': [('Keçiboynuzunun besinsel, biyokimyasal ve klinik kullanımları (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10345664/')], 'hibiskus': [('Hibiscus sabdariffa’nın tansiyon ve kalp-damar belirteçlerine etkisi: sistematik derleme ve meta-analiz', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9086798/')], 'mersin': [('Myrtus communis’in tedavi edici değeri: güncel derleme', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11166855/')], 'altinmuhur': [('Altınmühür, kava, karayılan ve kediotunun insan CYP enzimlerine etkisi', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1894911/')], 'tatliot': [('Hierochloe odorata (tatlı ot): Kuzey Amerika Yerli Bitkiler Derneği', 'https://nanps.org/native_plants_know/hierochloe-odorata-sweetgrass-2-2/')], 'kirmizikaraagac': [('Slippery elm: ABD Ulusal Tıp Kütüphanesi MedlinePlus özeti', 'https://medlineplus.gov/druginfo/natural/978.html')], 'kankoku': [('Sanguinaria canadensis: geleneksel tıp, fitokimya ve güncel kullanımlar (derleme)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5037693/'), ('Lim, Siyah merhemle deri kanseri tedavisi (derleme) (J Dermatolog Treat 2018)', 'https://pubmed.ncbi.nlm.nih.gov/29098921/')]}.items():
    OTHER.setdefault(_k, []).extend(_v)

# ---- 101–119 fotoğrafları ----
FILES.update({'zencefil': 'Jahe (Ginger).jpg', 'tarcin': 'Cinnamon bark.jpg', 'karanfil': 'Syzygium aromaticum on tree.jpg', 'ashwagandha': 'Withania somnifera 1DS-II 3-7489.jpg', 'hibiskus': 'Arya - hibiscus sabdariffa in bulak Lor Jatibarang 2019.jpg', 'sinameki': 'Senna alexandrina kz01.jpg', 'mersin': 'Myrtenblüte (Myrtus communis).JPG', 'enginar': 'Cynara cardunculus var. scolymus in Jardin des Plante de Paris.jpg', 'devedikeni': 'Silybum marianum at Mount Burdell Open Space Preserve.jpg', 'altinmuhur': 'Hydrastis canadensis JRVdH 02.jpg', 'tatliot': 'Hierochloe odorata Turówka wonna 2021-04-24 01.jpg', 'ayiuzumu': 'Arctostaphylos uva-ursi 3 RF.jpg', 'kankoku': 'Sanguinaria canadensis Sangwinaria kanadyjska 2021-04-05 03.jpg', 'kediotu': 'Valeriana officinalis - Niitvälja.jpg', 'ginkgo': 'Ginkgo biloba.004 - Ponferrada.jpg', 'aloe': 'Starr-030523-0060-Aloe vera-leaves-State nursery Kahului-Maui (24266958239).jpg', 'keciboynuzu': 'Ceratonia siliqua - Carob 04.jpg', 'kirmizikaraagac': '2023-08-14 15 47 24 Leaves on a broken Slippery Elm branch from a severe thunderstorm the prior morning along Willis Drive in the Mountainview section of Ewing Township, Mercer County, New Jersey.jpg', 'okaliptus': 'Starr-090317-5073-Eucalyptus globulus-flowers and leaves-Haleakala Ranch Olinda-Maui (24830632722).jpg'})

OTHER.setdefault('banotu', []).append(('Müller, Love potions and the ointment of witches: historical aspects of the nightshade alkaloids (Clin Toxicol 1998)', 'https://doi.org/10.3109/15563659809028060'))
OTHER.setdefault('adamotu', []).append(('Müller, Love potions and the ointment of witches: historical aspects of the nightshade alkaloids (Clin Toxicol 1998)', 'https://doi.org/10.3109/15563659809028060'))
OTHER.setdefault('tatula', []).append(('Müller, Love potions and the ointment of witches: historical aspects of the nightshade alkaloids (Clin Toxicol 1998)', 'https://doi.org/10.3109/15563659809028060'))
OTHER.setdefault('sinekmantari', []).append(('Michelot & Melendez-Howell, Amanita muscaria: chemistry, biology, toxicology, and ethnomycology (Mycol Res 2003)', 'https://doi.org/10.1017/S0953756203007305'))
for _p in ('ayahuasca', 'mapacho', 'toe', 'chiricsanango', 'chuchuhuasi', 'abuta'):
    OTHER.setdefault(_p, []).append(('Luna, The concept of plants as teachers among four mestizo shamans of Iquitos, northeastern Peru (J Ethnopharmacol 1984)', 'https://doi.org/10.1016/0378-8741(84)90036-9'))
OTHER.setdefault('mapacho', []).append(('Luna, The healing practices of a Peruvian shaman (J Ethnopharmacol 1984)', 'https://doi.org/10.1016/0378-8741(84)90035-7'))
for _p in ('chiricsanango', 'mapacho'):
    OTHER.setdefault(_p, []).append(('Sanz-Biset & Cañigueral, Plant use in the medicinal practices known as “strict diets” in Chazuta valley (J Ethnopharmacol 2011)', 'https://doi.org/10.1016/j.jep.2011.05.021'))
for _p in ('ayahuasca', 'chacruna', 'unadegato', 'toe'):
    OTHER.setdefault(_p, []).append(('Sanz-Biset ve ark., A first survey on the medicinal plants of the Chazuta valley (Peruvian Amazon) (J Ethnopharmacol 2009)', 'https://doi.org/10.1016/j.jep.2008.12.009'))


# 7 Kasım 2026: kaynak derinligi taramasi. Amazon/And/Kuzey Amerika kayitlarinin
# yarisi 3 ve alti kaynakla duruyordu. Asagidaki PMID'lerin tamami NCBI
# E-utilities ile tek tek dogrulandi; yazar adlari yayinci ustverisinden alindi.
OTHER.setdefault('palosanto', []).extend([
    ('Espinoza ve ark., Development of a topical amphotericin B and Bursera graveolens essential oil-loaded gel for dermal candidiasis (Pharmaceuticals 2021)', 'https://pubmed.ncbi.nlm.nih.gov/34681257/'),
    ('Sosa ve ark., Therapeutic applications of essential oils from native and cultivated Ecuadorian plants (Molecules 2023)', 'https://pubmed.ncbi.nlm.nih.gov/37570874/'),
    ('Viteri ve ark., GABA and octopamine receptors as potential targets for fumigant actions of Bursera graveolens essential oil (Journal of Xenobiotics 2025)', 'https://pubmed.ncbi.nlm.nih.gov/40558874/')])
OTHER.setdefault('kirmizikaraagac', []).extend([
    ('LiverTox: Slippery Elm — ABD Ulusal Diyabet, Sindirim ve Böbrek Hastalıkları Enstitüsü', 'https://pubmed.ncbi.nlm.nih.gov/38289993/'),
    ('Ried, Travica, Dorairaj, Sali, Herbal formula improves upper and lower gastrointestinal symptoms and gut health (Nutrition Research 2020)', 'https://pubmed.ncbi.nlm.nih.gov/32151878/')])
OTHER.setdefault('tatliot', []).extend([
    ('Cantrell, Jones, Ali, Isolation and identification of mosquito biting-deterrent compounds from Hierochloë odorata (Journal of Agricultural and Food Chemistry 2016)', 'https://pubmed.ncbi.nlm.nih.gov/27744691/'),
    ('Brown, Towers, Wright, Biosynthesis of the coumarins: tracer studies on coumarin formation in Hierochloe odorata (Canadian Journal of Biochemistry and Physiology 1960)', 'https://pubmed.ncbi.nlm.nih.gov/13805037/'),
    ('Alm, Scented grasses in Norway: identity and uses (Journal of Ethnobiology and Ethnomedicine 2015)', 'https://pubmed.ncbi.nlm.nih.gov/26701261/')])
OTHER.setdefault('hibiskus', []).extend([
    ('Abdelmonem ve ark., Efficacy of Hibiscus sabdariffa on reducing blood pressure in mild-to-moderate hypertension: sistematik derleme ve meta-analiz (Journal of Cardiovascular Pharmacology 2022)', 'https://pubmed.ncbi.nlm.nih.gov/34694241/'),
    ('Dilokthornsakul ve ark., Clinical effects of Hibiscus sabdariffa on obesity treatment: sistematik derleme ve meta-analiz (Complementary Therapies in Medicine 2024)', 'https://pubmed.ncbi.nlm.nih.gov/38878905/')])
OTHER.setdefault('karanfil', []).extend([
    ('Markowitz, Moynihan, Liu, Kim, Biologic properties of eugenol and zinc oxide-eugenol: a clinically oriented review (Oral Surgery, Oral Medicine, Oral Pathology 1992)', 'https://pubmed.ncbi.nlm.nih.gov/1437045/'),
    ('Mohammadi Nejad, Özgüneş, Başaran, Pharmacological and toxicological properties of eugenol (Turkish Journal of Pharmaceutical Sciences 2017)', 'https://pubmed.ncbi.nlm.nih.gov/32454614/'),
    ('LiverTox: Eugenol (Clove Oil) — ABD Ulusal Diyabet, Sindirim ve Böbrek Hastalıkları Enstitüsü', 'https://pubmed.ncbi.nlm.nih.gov/31869191/')])

# C5: hazırlama bölümlerindeki doz bilgisinin dayandığı EMA belgeleri (20 Kasım 2026)
for _k, _v in {
 'rezene': ('Foeniculum vulgare var. dulce fructus monografisi (revizyon 1)',
            'https://www.ema.europa.eu/en/documents/herbal-monograph/european-union-herbal-monograph-foeniculum-vulgare-miller-subsp-vulgare-var-dulce-mill-batt-trab-fructus-revision-1_en.pdf'),
 'cucepalmiye': ('Serenoa repens fructus monografisi (taslak)',
            'https://www.ema.europa.eu/en/documents/herbal-monograph/draft-european-union-herbal-monograph-serenoa-repens-w-bartram-small-fructus_en.pdf'),
 'unadegato': ('Uncaria tomentosa cortex değerlendirme raporu (taslak)',
            'https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-uncaria-tomentosa-willd-ex-schult-dc-cortex_en.pdf'),
}.items():
    OTHER.setdefault(_k, []).append(_v)
# Elle seçildi (22 Kasım): otomatik seçici ürün/stüdyo fotoğrafı getiriyordu; canlı bitki
FILES.update({'kimyon': 'Cuminum cyminum.jpg', 'yildizanason': 'Illicium verum 0zz.jpg', 'fasulye': 'Strąki fasoli - 2023.08.08.jpg'})
# Elle seçildi (24 Kasım): otomatik seçici ıspanak için çarkıfelek çiçeği getirmişti,
# birkaç kayıtta da siyah-beyaz, bulanık ya da bitkiyi göstermeyen kare seçilmişti.
FILES.update({
    'ispanak': 'Not harvested Spinach in garden.jpg',
    'izlandalikeni': 'Cetraria islandica 300808.jpg',
    'zufaotu': 'Hyssopus officinalis 2 RF.jpg',        # Commons eski adla (Hyssopus) dosyalıyor
    'tasnanesi': 'Micromeria fruticosa Flores 2012-11-25 SierraMadrona.jpg',
    'yalanciakasya': 'Robinia pseudoacacia blossom.jpg',
})
# 24 Kasım, ikinci tur: ilk seçimler herbaryum levhası / beyaz zemin ürün karesi çıktı.
# Bu dördü küçük resimleri görülerek seçildi.
FILES.update({
    # 25 Kasım 2026: Eda görsel adayları sayfasından seçti (veri/gorsel_secimleri.json).
    'yabanihunnap': 'Ziziphus lotus sept.jpg',
    # Otomatik seçici Papilio machaon tırtılının fotoğrafını koymuştu (tırtıl
    # dereotuyla beslendiği için Commons kategorileri ikisini bağlıyor).
    'dereotu': 'Anethum graveolens - Dill 01.jpg',
    'firavuninciri': 'Ficus sycomorus fruits MHNT.jpg',
    'karasusam': 'Sesamum radiatum 2.jpg',
    'yerbademi': 'Cyperus esculentus.jpg',
    'mur': 'Myrrh.JPG',                                   # drog zaten reçine
    'greyfurt': 'Grapefruit from Diamniadio, Senegal 07.jpg',
    'yenidunya': 'Eriobotrya japonica, Salfit 01.jpg',
    'suriyekekigi': "Majorana syriaca - za'atar.jpg",
})

# 26 Kasım 2026: parti 007 — Eda görsel adayları sayfasından seçti.
FILES.update({
    'domates':      '2012 07 26 016 Cocktailtomaten.jpg',
    'balkabagi':    'Cucurbita maxima 2016 G1.jpg',
    'limafasulyesi': 'Phaseolus lunatus (gousse).jpg',
    'rocoto':       'Capsicum pubescens flower and stem.jpeg',
    'cerimoya':     'Starr 071024-0255 Annona cherimola.jpg',
    'kirmizimelekborazani': 'Brugmansia sanguinea flowers, Bogotá, Colombia.jpg',
})

# ── Commons dışı görseller ────────────────────────────────────────────────
# Bazı bitkilerin Wikimedia Commons'ta kullanılabilir fotoğrafı yok. iNaturalist'te
# CC0/CC BY lisanslı gözlem fotoğrafları var; onlar buraya elle yazılır.
# fetch_images.py bu id'lere dokunmaz, tools/dis_gorsel.py indirir.
# Kural: yalnız CC0, CC BY ve CC BY-SA. NC (ticari olmayan) lisans alınmaz —
# site ticari değil ama lisansı daraltmak ileride elimizi bağlar.
# 26 Kasım 2026 · parti 008 (Okyanusya): Eda görsel adayları sayfasından seçti.
FILES.update({
    # Commons dosyası kabul edilen ad (Corymbia) altında; kayıttaki eş ad değil.
    'limonokaliptusu': 'Corymbia citriodora (lemon-scented gum), flowers, view 2 (SaatPilot).jpg',
    'limonmersini':    'Backhousia citriodora flowers and foliage.jpg',
    'anasonmersini':   'Syzygium anisatum flowers 1259.jpg',
    'dagbiberi':       'Tasmannia lanceolata (12994683473).jpg',
    'kakaduerigi':     'Terminalia ferdinandiana fruit.jpg',
})

DIS = {
    # 25 Kasım 2026: Eda görsel adayları sayfasından seçti.
    'beyazpelin': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/632330549/original.jpg',
        'page':    'https://www.inaturalist.org/observations/346856123',
        'kaynak':  'iNaturalist', 'artist': 'Katrin Simon',
        'license': 'CC BY 4.0', 'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
        'not': 'Granada, İspanya', 'notEn': 'Granada, Spain',
    },
    'sukabagi': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/736963595/original.jpg',
        'page':    'https://www.inaturalist.org/observations/401520092',
        'kaynak':  'iNaturalist', 'artist': 'Yi CHEN',
        'license': 'CC BY 4.0', 'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
        'not': 'Dalian, Çin', 'notEn': 'Dalian, China',
    },
    'supurgedarisi': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/763261333/original.jpg',
        'page':    'https://www.inaturalist.org/observations/414594025',
        'kaynak':  'iNaturalist', 'artist': 'zx3lvta7us (iNaturalist)',
        'license': 'CC0 1.0', 'licenseUrl': 'https://creativecommons.org/publicdomain/zero/1.0/',
        'not': 'Chattanooga, ABD', 'notEn': 'Chattanooga, USA',
    },
    'huayruro': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/81573154/original.jpg',
        'page':    'https://www.inaturalist.org/observations/51349588',
        'kaynak':  'iNaturalist',
        'artist':  'William Stephens',
        'license': 'CC BY 4.0',
        'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
        # Kayıt cins düzeyinde (Ormosia spp.); fotoğraftaki tür yazılmalı.
        'not':     'Fotoğraftaki tür Ormosia macrocalyx (Kosta Rika)',
        'notEn':   'The species shown is Ormosia macrocalyx (Costa Rica)',
    },
    # 26 Kasım 2026: parti 007 — Eda seçti.
    'patates': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/762186294/original.jpg',
        'page':    'https://www.inaturalist.org/observations/414064060',
        'kaynak':  'iNaturalist', 'artist': 'Jacob Mullin',
        'license': 'CC0 1.0', 'licenseUrl': 'https://creativecommons.org/publicdomain/zero/1.0/',
        'not': 'Pepperell, Massachusetts, ABD', 'notEn': 'Pepperell, Massachusetts, USA',
    },
    'huacatay': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/765947064/original.jpg',
        'page':    'https://www.inaturalist.org/observations/415938539',
        'kaynak':  'iNaturalist', 'artist': 'rmjb (iNaturalist)',
        'license': 'CC BY 4.0', 'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
        # And kökenli bitki; fotoğraf doğallaşmış bir popülasyondan.
        'not': 'Sti Fadma, Marakeş, Fas', 'notEn': 'Sti Fadma, Marrakesh, Morocco',
    },
    # 26 Kasım 2026 · parti 008: Eda görsel adayları sayfasından seçti.
    'daryaprakliokaliptus': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/759625667/original.jpg',
        'page':    'https://www.inaturalist.org/observations/412795785',
        'kaynak':  'iNaturalist', 'artist': 'Tom Field',
        'license': 'CC BY 4.0', 'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
    },
    'niaouli': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/758807933/original.jpg',
        'page':    'https://www.inaturalist.org/observations/412386929',
        'kaynak':  'iNaturalist', 'artist': 'Mark Ooi',
        'license': 'CC BY 4.0', 'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
    },
    'limoncayagaci': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/654092871/original.jpg',
        'page':    'https://www.inaturalist.org/observations/358550475',
        'kaynak':  'iNaturalist', 'artist': 'unmotivated_frog (iNaturalist)',
        'license': 'CC BY 4.0', 'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
    },
}


# Parti 006 (25 Kasım 2026): Eda'nın karttan seçtiği görseller.
FILES.update({
    'yerfistigi': 'Arachis hypogaea 003.JPG',
    'habanero': 'Habanero chile - fruits (aka).jpg',
    'prontoalivio': 'Lippia alba (11627884485).jpg',
    'kuasya': 'Quassia amara11.JPG',
    'ananas': 'Im Palmengarten - Ananas (Ananas comosus) 02.jpg',
    'carkifelekmeyvesi': 'Passiflora edulis flower in Hong Kong Mar 9 2013.JPG',
    'chaliponga': 'Hojas del yagé (Diplopterys cabrerana).jpg',
})
DIS.update({'manyok': {'url': 'https://inaturalist-open-data.s3.amazonaws.com/photos/766001607/original.jpg',
                       'page': 'https://www.inaturalist.org/observations/415968329',
                       'kaynak': 'iNaturalist', 'artist': 'Bryce Watts-Parker',
                       'license': 'CC BY 4.0',
                       'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
                       'not': 'Vanuatu', 'notEn': 'Vanuatu'}})


# Parti 009 (28 Kasım 2026): Eda'nın karttan seçtiği görseller.
# Kartta bahçe nanesi ve büyük çiçekli adaçayı da vardı; o iki aday kardeş tür
# denetiminde partiden düştüğü için seçimleri kullanılmadı. Çalba, mayasıl otu
# ve dağ nanesi için seçim yok — bu üç kayıt fotoğrafsız yayımlanır.
FILES.update({
    'aciyavsan': 'Teucrium polium kz06.jpg',
    'kisamahmutotu': 'Teucrium chamaedrys kz07.jpg',
    'dagcayistachys': 'Stachys lavandulifolia, Nature of Iran.jpg',
    'miskadacayi': "Salvia sclarea 'Vatican White' (clary sage) (SaatPilot).jpg",
})
DIS.update({
    'kurtreyhani': {
        'url':     'https://inaturalist-open-data.s3.amazonaws.com/photos/443112044/original.jpg',
        'page':    'https://www.inaturalist.org/observations/248042509',
        'kaynak':  'iNaturalist', 'artist': 'Joey Bom',
        'license': 'CC BY 4.0', 'licenseUrl': 'https://creativecommons.org/licenses/by/4.0',
    },
})

# 15 Aralık 2026 · Köse değerlendirmesi, kaynak-anma listesi: hazırlama
# bölümünde dozu bu monograflara dayandırılan kayıtlarda monograf kaynakçada
# yoktu. Adresler ema_monograf.json (EMA listesi) ile, dozlar monografın 4.2
# bölümüyle karşılaştırıldı. DSÖ cilt 3'ün Uncaria dozunu EMA'nın Uncaria
# değerlendirme raporu da (Tablo 3, "WHO 2007") aynı rakamlarla aktarıyor.
for _k, _v in {
    'cay':     [('Camelliae sinensis non fermentatum folium', E + 'camelliae-sinensis-non-fermentatum-folium')],
    'ginseng': [('Ginseng radix', E + 'ginseng-radix')],
    'guarana': [('Paulliniae semen', E + 'paulliniae-semen')],
}.items():
    EMA.setdefault(_k, []).extend(_v)
OTHER.setdefault('unadegato', []).append(
    ('WHO monographs on selected medicinal plants, cilt 3: Cortex Uncariae (Dünya Sağlık Örgütü, 2007)',
     'https://iris.who.int/handle/10665/42052'))

# Köse değerlendirmesi, kaynak anmaları — 17 Aralık 2026.
# Metinde adıyla anılıp kaynakçada görünmeyen belgeler. Her monografın
# kapsadığı TÜR, kaydın türüyle karşılaştırıldı (yerel EMA önbelleğinden).
EMA.update({
    # Zea mays L. — kayıtla birebir. Kayıt "değerlendirme henüz taslak
    # aşamasında" diyor; sayfa o değerlendirmenin kendi sayfası.
    'misir': [('Maydis stigma',
               'https://www.ema.europa.eu/en/medicines/herbal/maydis-stigma')],
    # Paeonia lactiflora Pallas — kayıtla birebir. Kayıt "monograf yerine
    # kamu açıklaması yayımlandı" diyor; sayfa o açıklamanın sayfası.
    'sakayik': [('Paeoniae radix alba',
                 'https://www.ema.europa.eu/en/medicines/herbal/paeoniae-radix-alba')],
})
# ışgın = Rheum ribes. Kayıtta anılan EMA monografı AKRABA türün:
# Rhei radix, Rheum palmatum L. ve Rheum officinale Baillon. Bu yüzden
# `ema` alanına DEĞİL, kaynakçaya konuyor — yoksa monograf yanlış türe
# atfedilmiş olurdu (beyaz pelin dersi).
OTHER.setdefault('isgin', []).append(
    ('Rhei radix (Rheum palmatum L. ve Rheum officinale Baillon) EMA monografı '
     '— kayıttaki ışgının akrabası, ışgının kendisi değil',
     'https://www.ema.europa.eu/en/medicines/herbal/rhei-radix'))

# Köse değerlendirmesi, kaynak anmaları — 17 Aralık 2026, ikinci parti.
# data.json kayıtlarının kaynak alanı yok; metinde anılan belgeler buraya.
OTHER.setdefault('kirmizikaraagac', []).append(
    ("ABD Gıda ve İlaç Dairesi, reçetesiz ağız sağlığı ürünleri nihai idari emri "
     "OTC000028 (M022) — karaağaç kabuğu § M022.18(a) uyarınca yatıştırıcı (demulcent) "
     "etken madde; yalnız katı dozaj biçiminde, yüzde 10–15 oranında, endikasyonu "
     "\u201cağız ve boğaz yarasında hafif rahatsızlığın geçici olarak giderilmesi ve "
     "tahriş olmuş bölgenin korunması\u201d. Emir türü adlandırmıyor, yalnız "
     "\u201celm bark\u201d (karaağaç kabuğu) yazıyor",
     "https://www.accessdata.fda.gov/drugsatfda_docs/omuf/Order/Final%20Administrative%20"
     "Order%20OTC000028_M022-Oral%20Healthcare%20Products%20for%20OTC%20Human%20Use.pdf"))
OTHER.setdefault('kankoku', []).append(
    ("ABD Gıda ve İlaç Dairesi, \u201cFraudulent Drugs: You\u2019re Taking What?\u201d "
     "(FDA Drug Topics; Onaylanmamış İlaçlar ve Etiketleme Uyum Ofisi) — siyah merhemleri "
     "kanser, çıban, ben ve deri etiketini tedavi ya da şifa iddiasıyla satılan aşındırıcı "
     "ürünler olarak sayıyor; içerik olarak Sanguinaria canadensis, kan kökü ve çinko "
     "klorürü adıyla anıyor; deriyi tahrip ettiğini, kalıcı şekil bozukluğu, doku nekrozu "
     "ve enfeksiyona yol açtığını, deri kanseri gibi ciddi durumlarda tanıyı geciktirip "
     "kanserin ilerlemesine yol açabileceğini yazıyor",
     "https://www.fda.gov/media/178784/download"))
