"""GECICI: tools/halk-ses/*.txt metinlerini uretim sesiyle (Gemini) kesintisiz seslendirir.
Yalniz ses uretir, hicbir seyi yayimlamaz. Birlestirilmeyecek."""
import glob, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reel
os.makedirs('out', exist_ok=True)
for i, f in enumerate(sorted(glob.glob(os.path.join(HERE, 'halk-ses', '*.txt')))):
    ad = os.path.basename(f)[:-4]
    metin = open(f, encoding='utf-8').read().strip()
    for deneme in range(3):
        try:
            s = reel._gemini1(metin, 'out/%s.mp3' % ad); break
        except Exception as ex:
            print(ad, 'deneme', deneme, str(ex)[:300], flush=True); time.sleep(25)
    else: raise SystemExit('ses uretilemedi: ' + ad)
    print('%s %.2f sn ses=%s' % (ad, s, reel.GEMINI_VOICE), flush=True); time.sleep(8)
