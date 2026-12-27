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
def passos(a,b,base):
    for j in range(-60,60):
        t=base+j*C.PASSO
        if a-.02<=t<b: poe(tom(150,48,.22),t,.8); poe(ruido(.09),t,.7); poe(tom(520,300,.16,5,1),t+.05,.16)
        t+=(.92-C.FASE)*C.PASSO
        if a<=t<b: poe(tom(120,55,.14),t,.4); poe(ruido(.06),t,.35)
passos(0,C.B0,0); passos(C.K0,C.L0,C.K0); passos(C.Z0,T,T)
[pop(x) for x in(tw('segunda'),tw('quarta'),C.SG,C.ES,C.LU)]; risco(C.NA+.1); [poe(tom(260,180,.07,4,1),C.VAI+q*.17,.16) for q in range(9)]
poe(sopro(.5),C.D1-.15,2.); x=tom(80,150,1.6,.6,1); poe(x*(1+.5*np.sin(2*np.pi*11*tt(1.6))),C.ES,.10)
poe(tom(95,70,2.6,.5,1),C.CA,.12); poe(tom(1700,1250,1.1,1.2),C.FR,.10); poe(ruido(.9,2.5,4),C.FR,.35)
poe(sopro(.8),C.E0-.35,2.2); [poe(tom(180,420,.16,3,1),C.PE+q*.13,.13) for q in range(4)]; poe(ruido(.12,7,3),C.LU,.7); poe(tom(300,110,.2,5,1),C.LU,.25)
[poe(tom(1900,1500,.06,6),C.AR+.6+q*.25,.24) for q in range(6)]; zap(C.SN+.1); [poe(tom(440+q*90,440+q*90,.12,4,1),C.VO-.1+q*.11,.10+.012*q) for q in range(8)]
poe(tom(240,900,2.2,1),C.CH,.12); poe(tom(900,220,1.6,1.2),C.L0+.1,.12); [poe(tom(q,q,.3,5),C.AP+i*.07,.24) for i,q in enumerate((523,659,784,1046))]; poe(tom(300,520,1.0,1.5),C.N0+.1,.12); pop(C.O0+.1); pop(C.ME-.1)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=CFG.get('bpm',108); cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.026/rms(mus); mix=voz+mus*duck+fx*.13
with wave.open('/tmp/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
