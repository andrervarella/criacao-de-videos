import numpy as np,subprocess,json,re
S=44100
le=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
a=le('/tmp/narr-v1.mp3'); b=le('/tmp/novo.mp3')
def quieto(x,t0,t1):
    e=np.convolve(x**2,np.ones(int(.02*S))/int(.02*S),'same'); i,j=int(t0*S),int(t1*S); k=i+e[i:j].argmin(); print(t0,t1,'corte',round(k/S,3),'rms',round(float(e[k]**.5),5)); return k
rms=lambda x:np.sqrt(np.mean(x[abs(x)>.005]**2)); print('volume',rms(a),rms(b)); b=b*rms(a)/rms(b)
c1=quieto(a,54.1,54.45); c2=quieto(a,56.05,56.35); d1=int(.0*S); d2=min(len(b),int(13.0*S))
f=int(.012*S)
def bor(x,i=1,o=1):
    x=x.copy()
    if i:x[:f]*=np.linspace(0,1,f)
    if o:x[-f:]*=np.linspace(1,0,f)
    return x
p=np.zeros(int(.06*S)); y=np.concatenate([bor(a[:c1],0),p,bor(b[d1:d2]),p,bor(a[c2:],1,0)])
N=c1/S+.06; Q=N+(d2-d1)/S+.06-c2/S
W=json.load(open('/tmp/pal-v1.json')); X='''E .069 .08|a .12 .16|proteína .24 .72|pode .8 .96|vir 1.04 1.2|do 1.24 1.28|whey 1.36 1.68|ou 1.76 1.84|da 1.88 1.92|comida: 2.0 2.64|ovo, 2.72 3.12|frango, 3.2 3.68|peixe, 3.8 4.24|leite, 4.32 4.76|feijão! 4.8 5.52|Só 5.744 5.8|que 5.84 5.92|suplemento 6.0 6.72|não 6.8 6.96|substitui 7.04 7.44|comida, 7.52 7.88|viu? 7.92 8.36|A 8.4 8.48|base 8.56 8.8|é 8.84 8.88|uma 8.92 8.96|alimentação 9.0 9.52|equilibrada. 9.68 10.489|E 10.56 10.64|whey 10.72 10.96|sozinho 11.08 11.52|também 11.6 11.84|não 11.893 12.0|faz 12.04 12.16|milagre! 12.24 12.88'''
n=[dict(text=w,start=float(s)+N,end=float(e)+N) for w,s,e in (q.split() for q in X.split('|'))]
o=[w for w in W if w['start']<54.3]+n+[dict(text=w['text'],start=w['start']+Q,end=w['end']+Q) for w in W if w['start']>56.2]
json.dump(o,open('audio/palavras.json','w'),ensure_ascii=False); print('dur',len(y)/S,'Q',Q,len(o),o[-1])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(S),'-ac','1','-i','-','-b:a','192k','audio/narracao.mp3'],input=y.astype(np.float32).tobytes(),check=True)
