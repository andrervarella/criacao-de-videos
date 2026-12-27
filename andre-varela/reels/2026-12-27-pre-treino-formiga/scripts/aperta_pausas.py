# Encurta os silêncios da narração e recalcula o tempo de cada palavra
import json,sys,subprocess,numpy as np,wave
ent,jin,said,jout=sys.argv[1:]; SR=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',ent,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
W=[w for w in json.load(open(jin)) if w['type']=='word']; h=int(.01*SR)
db=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+h]**2))+1e-9) for i in range(0,len(x)-h,h)]); q=db<np.percentile(db,95)-34
cortes=[]; i=0   # (início, fim) do trecho retirado
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        a,b=i*.01,j*.01; ant=[w for w in W if w['start']<(a+b)/2]; lim=.30 if ant and ant[-1]['text'][-1] in '.!?' else .14
        if i==0: cortes.append((0,max(0,b-.02)))
        elif j>=len(q)-1: cortes.append((a+.22,len(x)/SR))
        elif b-a>lim+.04: cortes.append((a+lim*.6,b-lim*.4))
        i=j
    else: i+=1
r=[]; f=int(.006*SR); a=0
for c,d in cortes+[(len(x)/SR,0)]:
    s=x[int(a*SR):int(c*SR)].copy(); a=d
    if len(s)>2*f: s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); r.append(s)
y=np.concatenate(r)
def novo_t(t): return t-sum(min(max(t-c,0),d-c) for c,d in cortes)
novo=[{'text':w['text'],'start':round(novo_t(w['start']),3),'end':round(novo_t(w['end']),3)} for w in W]
with wave.open('/tmp/n.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/n.wav','-b:a','192k',said]); json.dump(novo,open(jout,'w'),ensure_ascii=False); print(len(y)/SR); print(' '.join(f"{w['text']}@{w['start']:.2f}" for w in novo))
