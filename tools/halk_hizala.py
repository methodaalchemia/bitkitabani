import sys,json,re,difflib,glob
from faster_whisper import WhisperModel
ad=sys.argv[1]; mp3=sys.argv[2]
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
sat=[l.strip() for l in open(f'tools/halk-ses/{ad}.txt') if l.strip()]
import subprocess,numpy as np
ses=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',mp3,'-f','f32le','-ac','1','-ar','16000','-']),np.float32)
seg,_=m.transcribe(ses,language='tr',word_timestamps=True,initial_prompt=' '.join(sat)[:400])
d=[(w.word.strip(),w.start,w.end) for s in seg for w in s.words]
n=lambda s:re.sub(r'[^a-zçğıöşü0-9]','',s.replace('İ','i').replace('I','ı').lower())
kel=[dict(c=i,w=w) for i,s in enumerate(sat) for w in s.split()]
A=[n(k['w']) for k in kel];B=[n(x[0]) for x in d]
print(ad,' '.join(x[0] for x in d))
for t,a0,a1,b0,b1 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if t=='equal' or (b1>b0 and a1>a0):
        s,e=d[b0][1],d[b1-1][2]
        if a1-a0==b1-b0:
            for q in range(a1-a0): kel[a0+q].update(b=d[b0+q][1],s=d[b0+q][2])
        else:
            L=sum(len(A[q])+1 for q in range(a0,a1));p=0
            for q in range(a0,a1):
                l=len(A[q])+1; kel[q].update(b=s+(e-s)*p/L,s=s+(e-s)*(p+l)/L); p+=l
for i,k in enumerate(kel):
    if 'b' not in k:
        o=kel[i-1]['s'] if i else 0; k.update(b=o,s=o+.2)
        print('TAHMIN',k)
json.dump(kel,open(f'tools/halk-ses/{ad}.json','w'),ensure_ascii=False)
for i in range(len(sat)):
    q=[k for k in kel if k['c']==i]; print(i,round(q[0]['b'],2),round(q[-1]['s'],2),sat[i][:40])
