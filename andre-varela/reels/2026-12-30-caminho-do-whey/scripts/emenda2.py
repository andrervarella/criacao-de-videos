# v3: encaixa o trecho do leite entre "E o resto?" e "Bora seguir esse shake!"
import numpy as np,subprocess,json
S=44100
le=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
a=le('/tmp/narr-v2.mp3'); b=le('/tmp/leite.mp3'); rms=lambda x:np.sqrt(np.mean(x[abs(x)>.005]**2)); b=b*rms(a)/rms(b)
e=np.convolve(a**2,np.ones(int(.02*S))/int(.02*S),'same'); i,j=int(6.66*S),int(6.88*S); c=i+e[i:j].argmin(); print('corte',c/S,'rms',e[c]**.5,'fim do trecho',len(b)/S)
f=int(.012*S); b[:f]*=np.linspace(0,1,f); b[-f:]*=np.linspace(1,0,f); p=np.zeros(int(.08*S)); y=np.concatenate([a[:c],p,b,p,a[c:]]); N=c/S+.08; Q=len(b)/S+.16
X='''Já .16 .32|te .4 .56|conto! .84 1.24|Mas 1.36 1.6|antes: 1.68 2.16|whey 2.32 2.72|é 2.76 2.8|o 2.92 3.04|soro 3.08 3.36|que 3.48 3.6|sobra 3.64 3.92|do 4.0 4.08|queijo! 4.2 4.68|Pra 4.857 4.88|fazer 4.96 5.2|um 5.28 5.36|quilo, 5.4 5.72|vai 5.76 5.92|mais 5.96 6.08|de 6.16 6.4|cem 6.52 6.64|litros 6.72 7.04|de 7.08 7.12|leite! 7.2 7.64|E 7.824 7.84|antigamente, 7.92 8.68|muito 8.72 9.04|desse 9.08 9.28|soro 9.36 9.52|ia 9.6 9.68|pro 9.76 9.84|lixo... 9.92 10.493|ou 10.96 11.12|pro 11.24 11.36|porco! 11.48 12.08'''
W=json.load(open('/tmp/pal-v2.json')); n=[dict(text=w,start=float(s)+N,end=float(g)+N) for w,s,g in(q.split() for q in X.split('|'))]
o=[w for w in W if w['start']<6.7]+n+[dict(text=w['text'],start=w['start']+Q,end=w['end']+Q) for w in W if w['start']>6.7]
json.dump(o,open('audio/palavras.json','w'),ensure_ascii=False); print('dur',len(y)/S,o[-1]['end'],[w['text'] for w in o[18:24]])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(S),'-ac','1','-i','-','-b:a','192k','audio/narracao.mp3'],input=y.astype(np.float32).tobytes(),check=True)
