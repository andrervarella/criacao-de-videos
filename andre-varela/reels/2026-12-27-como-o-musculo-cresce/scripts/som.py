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
bate=lambda t,g=.3: (poe(tom(1250,820,.07,6),t,g*.7),poe(ruido(.05,7,3),t,g))
ferro=lambda t,g=.5: (poe(tom(150,60,.3,5),t,g*1.3),poe(tom(620,560,.35,5,1),t,g*.22),poe(ruido(.1,6),t,g))
def martelos(a,b,p=.31): [bate(a+q*p,.13+.05*(q%2)) for q in range(max(0,int((b-a)/p)))]
poe(ruido(.35,3,3),C.RA,.8); risco(C.B0+.35); poe(tom(120,70,.5,3),C.C0+.1,.4); poe(sopro(.5),C.D0-.15,1.6); poe(tom(110,190,1.1,.8,1),C.PX-.1,.13); [bolha(C.SE+q*.1,.14) for q in range(5)]
poe(tom(900,260,.4,2),C.E0+.1,.12); ferro(C.AP+.12); [poe(tom(q,q,.3,5),C.AP+.18+i*.07,.2) for i,q in enumerate((660,880,1320))]; pop(C.PE); martelos(C.PE+.2,C.F0)
poe(sopro(.4),C.G0-.1,1.4); martelos(C.G0+.2,C.H0); pop(C.G1-.05); pop(C.G2-.05); pop(C.H0); [bolha(C.CO+i*.09,.2) for i in range(7)]; poe(sopro(.5),C.I0,1.6); poe(tom(90,60,.4,4),C.I0+.4,.45); poe(tom(90,60,.4,4),C.I0+1.2,.45)
martelos(C.J0,C.K0-.2); [bolha(C.J0+.3+i*.16,.12) for i in range(17)]; [poe(tom(q,q,.35,4),C.GR+i*.06,.2) for i,q in enumerate((523,784,1046))]
[poe(tom(480+q*50,520+q*50,.1,4),tw('cada')+q*(C.SEM+.1-tw('cada'))/8,.24) for q in range(8)]
poe(tom(420,190,.9,1.4),C.L0+.1,.16); poe(tom(380,170,1.,1.4),C.L0+1.3,.16); martelos(C.L0+.4,C.M0,.95); ferro(C.QA,.18)
ferro(C.P2+.02); [ferro(C.R2-.15+(q+1)*np.pi/9,.38) for q in range(int((C.V0-C.R2)/(np.pi/9)))]; [ferro(x,.34) for x in [C.VL-.1+q*(tw('semana')-C.VL)/3 for q in range(3)]+[C.UM+.1]]; [ferro(C.EX+.55+q*.42,.16) for q in range(4)]; poe(tom(420,260,.5,2),dep('quase',C.EX),.14); risco(C.SO+.3); [pop(tw(x)-.05) for x in('puxar','comer','dormir','repetir')]
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=CFG.get('bpm',108); cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.026/rms(mus); mix=voz+mus*duck+fx*.13
with wave.open('/tmp/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
