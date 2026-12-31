# v4: troca o trecho do leite pela explicação passo a passo (leite, queijo, soro, whey); fala acelerada 1,08x
import numpy as np,subprocess,json
S=44100
le=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
a=le('/tmp/narr-v2.mp3'); b=le('/tmp/leite4.mp3'); rms=lambda x:np.sqrt(np.mean(x[abs(x)>.005]**2)); b=b*rms(a)/rms(b)
e=np.convolve(a**2,np.ones(int(.02*S))/int(.02*S),'same'); i,j=int(6.66*S),int(6.88*S); c=i+e[i:j].argmin(); print('corte',c/S,'rms',e[c]**.5,'fim do trecho',len(b)/S)
f=int(.012*S); b[:f]*=np.linspace(0,1,f); b[-f:]*=np.linspace(1,0,f); p=np.zeros(int(.08*S)); y=np.concatenate([a[:c],p,b,p,a[c:]]); N=c/S+.08; Q=len(b)/S+.16
X='''Já .08 .24|te .32 .48|conto! .72 1.08|Mas 1.392 1.44|antes: 1.52 2.0|sabe 2.16 2.32|de 2.4 2.44|onde 2.48 2.64|vem 2.72 2.8|o 2.88 2.92|whey? 2.96 3.36|O 3.589 3.6|leite 3.68 4.0|vira 4.04 4.24|queijo... 4.32 4.933|e 4.987 5.04|sobra 5.08 5.28|um 5.32 5.36|líquido: 5.44 6.0|o 6.08 6.16|soro! 6.24 6.88|Filtra, 7.04 7.52|seca... 7.6 8.213|e 8.267 8.32|pronto: 8.4 8.96|whey! 9.0 9.6|Só 9.67 9.72|que 9.76 10.0|cem 10.08 10.16|litros 10.24 10.56|de 10.64 10.68|leite 10.72 11.04|dão 11.16 11.28|só 11.307 11.36|uns 11.44 11.52|setecentos 11.6 12.12|gramas! 12.16 12.8|Por 12.937 12.96|isso, 13.04 13.28|pra 13.36 13.44|fazer 13.52 13.84|um 13.88 13.92|quilo, 14.08 14.4|vai 14.48 14.64|mais 14.72 14.88|de 14.96 15.2|cem 15.28 15.36|litros 15.52 15.84|de 15.92 15.96|leite! 16.0 16.72'''
W=json.load(open('/tmp/pal-v2.json')); n=[dict(text=w,start=float(s)/1.08+N,end=float(g)/1.08+N) for w,s,g in(q.split() for q in X.split('|'))]
o=[w for w in W if w['start']<6.7]+n+[dict(text=w['text'],start=w['start']+Q,end=w['end']+Q) for w in W if w['start']>6.7]
json.dump(o,open('audio/palavras.json','w'),ensure_ascii=False); print('dur',len(y)/S,o[-1]['end'],[w['text'] for w in o[18:24]])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(S),'-ac','1','-i','-','-b:a','192k','audio/narracao.mp3'],input=y.astype(np.float32).tobytes(),check=True)
