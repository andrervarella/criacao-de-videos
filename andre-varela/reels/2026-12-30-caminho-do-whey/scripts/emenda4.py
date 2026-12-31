# v5: devolve "E antigamente, muito desse soro ia pro lixo... ou pro porco!" (gravação da v3) antes de "Bora seguir esse shake!"
import numpy as np,subprocess,json
S=44100
le=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
W=json.load(open('/tmp/pal-v4.json')); bo=next(w['start'] for w in W if w['text']=='Bora'); ant=[w for w in W if w['start']<bo][-1]['end']
a=le('/tmp/narr-v4.mp3'); b=le('/tmp/porco.mp3'); rms=lambda x:np.sqrt(np.mean(x[abs(x)>.005]**2)); b=b*rms(a)/rms(b)
e=np.convolve(a**2,np.ones(int(.02*S))/int(.02*S),'same'); i,j=int((ant-.08)*S),int((bo+.02)*S); c=i+e[i:j].argmin(); print('fim',ant,'bora',bo,'corte',c/S,'rms',e[c]**.5,'trecho',len(b)/S)
f=int(.012*S); b[:f]*=np.linspace(0,1,f); b[-f:]*=np.linspace(1,0,f); p=np.zeros(int(.08*S)); y=np.concatenate([a[:c],p,b,p,a[c:]]); N=c/S+.08; Q=len(b)/S+.16
X='''E 7.824 7.84|antigamente, 7.92 8.68|muito 8.72 9.04|desse 9.08 9.28|soro 9.36 9.52|ia 9.6 9.68|pro 9.76 9.84|lixo... 9.92 10.493|ou 10.96 11.12|pro 11.24 11.36|porco! 11.48 12.08'''
n=[dict(text=w,start=(float(s)-7.72)/1.08+N,end=(float(g)-7.72)/1.08+N) for w,s,g in(q.split() for q in X.split('|'))]
o=[w for w in W if w['start']<bo]+n+[dict(text=w['text'],start=w['start']+Q,end=w['end']+Q) for w in W if w['start']>=bo]
json.dump(o,open('audio/palavras.json','w'),ensure_ascii=False); print('dur',len(y)/S)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(S),'-ac','1','-i','-','-b:a','192k','audio/narracao.mp3'],input=y.astype(np.float32).tobytes(),check=True)
