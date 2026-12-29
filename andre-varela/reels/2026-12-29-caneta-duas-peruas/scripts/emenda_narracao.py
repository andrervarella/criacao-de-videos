# Troca um trecho da narração do vídeo curto pelo trecho novo da proteína, sem mexer no resto da voz aprovada
import json,subprocess,numpy as np,wave
SR=48000; le=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
O,N=le('n.mp3'),le('prot/n.mp3'); JO,JN=json.load(open('n.json')),json.load(open('prot/n.json')); rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); N=N*rms(O)/rms(N)
ja=next(w['start'] for w in JN if w['text']=='Já'); g=.05
P=[(O,JO,0,25.76-g),(N,JN,0,ja-g),(O,JO,31.20-g,35.54-g),(N,JN,ja-g,len(N)/SR),(O,JO,41.22-g,len(O)/SR)]
y=[];W=[];t=0
for x,J,a,b in P:
    s=x[int(a*SR):int(b*SR)].copy(); f=int(.008*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); y.append(s); W+=[dict(text=w['text'],start=round(w['start']-a+t,3),end=round(w['end']-a+t,3)) for w in J if a<=w['start']<b]; t+=len(s)/SR
y=np.concatenate(y)
with wave.open('/tmp/e.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/e.wav','-b:a','192k','curto-v4.mp3']); json.dump(W,open('curto-v4.json','w'),ensure_ascii=False); print(len(y)/SR); print(' '.join(f"{w['text']}@{w['start']:.2f}" for w in W if w['start']>24))
