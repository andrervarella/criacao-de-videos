# efeitos sintetizados + trilha + narração
import numpy as np,subprocess,json,os,wave
import cena as C; from cena import T,PASSO,FASE,tw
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
def passos(a,b,base):   # pé que apoia (forte) e o que acompanha (leve)
    for j in range(-60,60):
        t=base+j*PASSO
        if a-.02<=t<b: poe(tom(150,48,.22),t,.8); poe(ruido(.09),t,.7); poe(tom(520,300,.16,5,1),t+.05,.16)
        t+=(.92-FASE)*PASSO
        if a<=t<b: poe(tom(120,55,.14),t,.4); poe(ruido(.06),t,.35)
passos(0,C.T1,0); passos(C.TE,C.TB,C.TE); passos(C.TZ,T,T)
for t in(tw('segunda'),tw('quarta'),tw('lático'),C.TS[1],C.TS[2],tw('pecinhas'),C.TN+.3,C.TC,C.TG,tw('segura'),tw('estica')): poe(tom(500,980,.09,4),t,.32)
t=C.T2
while t<C.T3: poe(ruido(.05,8,12),t,.42); t+=7/17
poe(tom(300,900,.6,1),C.TS[0],.18); poe(tom(200,700,.45,1,1),C.TS[3],.16); poe(tom(110,60,.3),C.TS[3]+.3,.5)
poe(sopro(.5),C.TM-.3,2.2); poe(tom(70,45,.6,4),C.TM+.1,.5); d=tw('tempo')-tw('estica'); x=tom(80,150,d+.6,.6,1); poe(x*(1+.5*np.sin(2*np.pi*11*tt(d+.6))),tw('estica'),.10); poe(sopro(.8),tw('dentro')-.1,2.4)
for q in range(8): poe(tom(700+q*60,760+q*60,.05,4),C.TF+.05+q*.06,.2)
for q in range(4): poe(tom(180,420,.16,3,1),C.TX+q*.13,.14)
poe(ruido(.12,7,3),C.TL,.7); poe(tom(300,110,.2,5,1),C.TL,.25)
for q in range(2): poe(tom(150,95,.7,1.5)*np.sin(np.pi*tt(.7)/.7),C.TN+.5+q*1.1,.26)
for q in range(5): poe(tom(1900,1500,.06,6),C.TC+.45+q*.23,.28)
for q in range(14): poe(tom(500+(q*137)%500,1100,.05,4),C.TG+q*.13,.13)
z=tom(620,560,.7,1.2,1)*(1+np.sin(2*np.pi*28*tt(.7))); poe(z,C.TS2+.15,.18); poe(ruido(.3,5,3),C.TS2+.15,.7)
for q in range(7): poe(tom(440+q*90,440+q*90,.12,4,1),C.TV-.1+q*(tw('alarme',fim=True)-C.TV+.1)/7,.10+.012*q)
poe(tom(240,900,1.4,1),C.TFIM+.1,.13); poe(tom(900,220,.9,1.2),C.TB,.13); poe(tom(300,520,1.0,1.5),C.TPR+.1,.12)
for i,q in enumerate((523,659,784,1046)): poe(tom(q,q,.3,5),tw('aprende')+i*.07,.24)
b=C.TNO-.15; poe(sopro(.3),tw('dor',3)-.1,1.6); poe(ruido(.16,6,3),b,.9); poe(ruido(.16,6,3),b+.14,.9)
for i,q in enumerate((660,880,1320)): poe(tom(q,q,.35,5),tw('tá',3)+i*.06,.22)
for t in(C.T1,C.T2,C.T3,C.TFIM,C.TB,C.TPR,C.TSE): poe(sopro(.28),t-.14,1.5)
fx/=max(1,abs(fx).max()); 
voz=le(A+'/narracao-v2.mp3'); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); cp=int(17*4*60/108*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): mus[q:q+len(m0)]+=m0*g
mus=mus[:n]
rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.030/rms(mus); mix=voz+mus*duck+fx*.17
def salva(x,f):
    with wave.open(f,'wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
salva(mix,'/tmp/mix.wav')
