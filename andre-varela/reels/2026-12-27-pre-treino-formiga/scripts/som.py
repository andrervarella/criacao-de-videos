# efeitos sintetizados + trilha + narração
import numpy as np,subprocess,json,os,wave
import cena as C; from cena import T,tw,dep; from base import CFG
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','audio'); SR=48000; n=int(T*SR); fx=np.zeros(n); rg=np.random.default_rng(7)
def le(f,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def poe(x,t,g=1.):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,n-i)]; fx[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*SR))/SR
def tom(f0,f1,d,q=6,sq=0): t=tt(d); p=2*np.pi*np.cumsum(np.geomspace(f0,f1,len(t)))/SR; w=np.sin(p); w=np.sign(w)*.5+w*.5 if sq else w; return w*np.exp(-q*t/d)*np.minimum(1,t*300)
def ruido(d,q=6,s=8): x=np.convolve(rg.standard_normal(int(d*SR)),np.ones(s)/s,'same'); return x*np.exp(-q*tt(d)/d)*np.minimum(1,tt(d)*300)
def sopro(d): x=np.convolve(rg.standard_normal(int(d*SR)),np.ones(24)/24,'same'); return x*np.sin(np.pi*tt(d)/d)**2
pop=lambda t,g=.32: poe(tom(500,980,.09,4),t,g)
bolha=lambda t,g=.22: poe(tom(300,760,.10,4),t,g)
formiga=lambda a,b: [poe(tom(1500+(q*317)%900,2300,.035,5),a+q*.055,.13) for q in range(int((b-a)/.055))]
zap=lambda t: (poe(tom(900,240,.18,4,1),t,.2),poe(ruido(.1,6,3),t,.4))
risco=lambda t: (poe(ruido(.13,6,3),t,.7),poe(ruido(.13,6,3),t+.12,.7))
poe(sopro(.4),C.A1-.1,1.6); formiga(C.A1+.35,C.B0); [poe(tom(q,q,.3,5),C.B0+i*.06,.2) for i,q in enumerate((660,880,1320))]
bolha(C.C0); [bolha(C.Cb+i*.09,.2) for i in range(5)]; poe(sopro(.5),C.D0,1.8); poe(tom(90,60,.4,4),C.D1+.05,.5)
poe(sopro(.6),C.E0-.2,1.8); pop(C.NV); [bolha(C.EN-.4+i*.1,.18) for i in range(6)]; zap(C.EN+.45); [poe(tom(420+q*50,900+q*50,.09,4),C.MA+q*.2,.2) for q in range(8)]
zap(C.SE+.1); formiga(C.SE+.1,C.F0-.1); risco(C.CI+.35); risco(C.AC+.2); poe(tom(700,220,.9,1.2),C.DQ+.05,.16)
[poe(ruido(.12),C.G0+.5+i*.92,.4) for i in range(2)]; poe(sopro(.6),C.SG-.1,1.6); [bolha(C.ET+i*.16,.2) for i in range(4)]; pop(C.HI-.1); [poe(tom(q,q,.35,5),C.VC+i*.07,.24) for i,q in enumerate((523,784,1047))]; [bolha(C.GU-.2+i*.13,.13) for i in range(18)]; [poe(ruido(.12),C.AJ+.6+i*.92,.4) for i in range(3)]
[pop(x) for x in(tw('formigar',2),C.H1-.1,tw('formigou',2)-.2,C.FR-.15)]; [poe(tom(330,300,.18,4,1),tw(x),.25) for x in('falta','inchaço','placas')]; [poe(tom(880,880,.14,3,1),tw('busca')+i*.2,.2) for i in range(2)]
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=CFG.get('bpm',108); cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.026/rms(mus); mix=voz+mus*duck+fx*.13
with wave.open('/tmp/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
