import subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8')
for a,b,e in(('ocak',28.1,30.9),('ocak',25.3,30.9),('ocak',0,3.4),('mus',0,2.7)):
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(b),'-t',str(e-b),'-i',f'tools/halk-ses/{a}.mp3','-f','f32le','-ac','1','-ar','16000','-']),np.float32)
    s,_=m.transcribe(x,language='tr',word_timestamps=True)
    print(a,b,' '.join(f'{w.word.strip()}[{w.start+b:.2f}-{w.end+b:.2f}]' for q in s for w in q.words))
