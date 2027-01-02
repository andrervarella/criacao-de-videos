# 1) afina a perna da cena da balança (a perspectiva tinha engrossado)  2) tira "quase tudo" da narração (não era exato)
import cv2,numpy as np,json,subprocess,sys
i=cv2.imread('arte/balanca.jpg'); h,w=i.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32)
sm=lambda a,b,v:(lambda k:k*k*(3-2*k))(np.clip((v-a)/(b-a),0,1))
Y=y/2.4; X=x/2.4; f=sm(305,390,Y)*(1-sm(530,600,Y)); cx=235.
# encolhe a faixa das pernas até 74% e devolve suave até a borda
d=X-cx; r=np.abs(d); L=150.; lim=240.; s=1-.27*f
novo=L*s; src=np.where(r<=novo,r/s,L+(r-novo)*(lim-L)/np.maximum(lim-novo,1)); src=np.where(r>lim,r,src)
out=cv2.remap(i,((cx+np.sign(d)*src)*2.4).astype(np.float32),y,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite('arte/balanca-original.jpg',i,[1,93]); cv2.imwrite('arte/balanca.jpg',out,[1,93])
sr=44100; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','audio/narracao-original.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
e=lambda t:np.sqrt(np.mean(a[int((t-.01)*sr):int((t+.01)*sr)]**2))
t0=min(np.arange(8.28,8.50,.005),key=e); t1=min(np.arange(9.08,9.24,.005),key=e); print('corte',t0,t1,e(t0),e(t1)); n=int(.015*sr); p,q=int(t0*sr),int(t1*sr); k=np.linspace(0,1,n)
b=np.concatenate([a[:p-n],a[p-n:p]*(1-k)+a[q-n:q]*k,a[q:]]); D=t1-t0
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-b:a','192k','audio/narracao.mp3'],input=b.astype(np.float32).tobytes(),check=True)
o=[]
for v in json.load(open('audio/palavras-bruto.json')):
    if t0-.1<v['start']<t1-.05 and v['text'] in('quase','tudo'): continue
    k=D if v['start']>t0 else 0; o.append({'text':v['text'],'start':round(v['start']-k,3),'end':round(v['end']-k,3)})
json.dump(o,open('audio/palavras.json','w'),ensure_ascii=False); print(len(o),o[18:26])
