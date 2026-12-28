import json,subprocess,numpy as np,wave
SR=48000; V=1.06
le=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
a,b,g=le('n.mp3'),le('b.mp3'),le('g.mp3'); A,B,G=[json.load(open(q+'.json')) for q in 'nbg'];   # g: gancho novo, começa pela dor
rms=lambda x:np.sqrt(np.mean(x[abs(x)>.01]**2)); b*=rms(a)/rms(b); g*=rms(a)/rms(g)
def corte(x,t,j=.35):   # ponto mais quieto perto do instante t
    h=240; i0=int((t-j)*SR); e=[np.mean(x[i:i+960]**2) for i in range(i0,int((t+.02)*SR),h)]; return i0+int(np.argmin(e))*h+480
ini=lambda L,p,n=0:[k for k,w in enumerate(L) if w['text'].lower().strip('.,!?')==p][n]
t1=ini(A,'tem',3) if False else next(k for k,w in enumerate(A) if w['text']=='Tem'); r0=ini(A,'respirar'); r1=ini(A,'antes'); e=ini(B,'encher')
ca,cr0,cr1=[corte(a,A[k]['start']) for k in(t1,r0,r1)]; cb=corte(b,B[e]['start'])
m0=ini(A,'muita'); cm=corte(a,A[m0]['start']); P=[(g,G,0),(a[cm:ca],A[m0:t1],cm),(b[:cb],B[:e],0),(a[ca:cr0],A[t1:r0],ca),(b[cb:],B[e:],cb),(a[cr1:],A[r1:],cr1)]
y=[];W=[];n=0;f=int(.012*SR)
for x,w,o in P:
    x=x.copy(); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    W+=[dict(text='Hyrox' if 'irox' in q['text'].lower() else q['text'],start=round((q['start']+(n-o)/SR)/V,3),end=round((q['end']+(n-o)/SR)/V,3)) for q in w]; y.append(x); n+=len(x)
y=np.concatenate(y)
with wave.open('/tmp/j.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/j.wav','-af',f'atempo={V}','-b:a','192k','final.mp3']); json.dump(W,open('final.json','w'),ensure_ascii=False); print(len(y)/SR/V,[len(p[0])/SR for p in P]); print(' '.join(f"{w['text']}@{w['start']:.2f}" for w in W))
