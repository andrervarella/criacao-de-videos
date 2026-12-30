# efeitos de videogame por código + trilha + narração
import numpy as np,subprocess,wave; from cena import *
A=R+'/audio'; SR=48000; n=int(T*SR); fx=np.zeros(n); rg=np.random.default_rng(7); tt=lambda d:np.arange(int(d*SR))/SR
def le(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def poe(x,t,g=1.): i=max(0,int(t*SR)); x=x[:max(0,n-i)]; fx[i:i+len(x)]+=x*g
def tom(f0,f1,d,q=6,sq=1): t=tt(d); w=np.sin(2*np.pi*np.cumsum(np.geomspace(f0,f1,len(t)))/SR); w=np.sign(w)*.5+w*.5 if sq else w; return w*np.exp(-q*t/d)*np.minimum(1,t*300)
def ruido(d,q=6,s=8): return np.convolve(rg.standard_normal(int(d*SR)),np.ones(s)/s,'same')*np.exp(-q*tt(d)/d)*np.minimum(1,tt(d)*300)
def sopro(d): return np.convolve(rg.standard_normal(int(d*SR)),np.ones(24)/24,'same')*np.sin(np.pi*tt(d)/d)**2
blip=lambda t,f,g=.12: poe(tom(f,f*1.05,.07,4),t,g)
bate=lambda t,g=.6:(poe(tom(95,48,.13,5,0),t,g),poe(tom(80,42,.12,5,0),t+.16,g*.7))
def apagao(a,b,g=.3): d=b-a; t=tt(d); poe(np.sin(2*np.pi*np.cumsum(np.geomspace(700,60,len(t)))/SR)*np.sin(np.pi*np.minimum(1,t/d*.98))**.5*(1+.3*np.sin(2*np.pi*7*t)),a,g)
def ferro(t,g=.9): poe(tom(120,45,.3,6,0),t,g); poe(ruido(.12,7,2),t,g*.7); [poe(tom(q,q*.99,.5,7,0),t,g*.13) for q in(830,1270,1910)]
def agua(a,b,g): d=b-a; x=rg.standard_normal(int(d*SR)); x=x-np.convolve(x,np.ones(6)/6,'same'); r=np.minimum(1,np.minimum(tt(d)*12,(d-tt(d))*5)); poe(x*r,a,g)
for a in [r[0] for r in ROT[1:]]: poe(sopro(.35),a-.15,1.)
acorde=lambda t,L,g=.16,d=.08,q=.28:[poe(tom(x,x,q,4),t+i*d,g) for i,x in enumerate(L)]
clica=lambda q:(poe(ruido(.03,5,2),q,1.3),poe(tom(1900,1200,.05,4),q,.3),poe(tom(150,60,.22,5,0),q+.02,.9),poe(tom(300,190,.35,3,0),q+.06,.25))
bolhas=lambda a,b,f=420,g=.17,p=.13:[poe(tom(f+(i*137)%300,f+140+(i*137)%300,.09,4,0),q,g) for i,q in enumerate(np.arange(a,b,p))]
cai=lambda a,b,g=.16,p=.16:[poe(tom(640-(i%8)*40,430-(i%8)*30,.09,4,0),q,g) for i,q in enumerate(np.arange(a,b,p))]
bip=lambda a,b,g=.11,p=.11:[blip(q,880+(i%3)*180,g) for i,q in enumerate(np.arange(a,b,p))]
desce=lambda t,d=.8,g=.26:poe(tom(620,140,d,1.5,0),t,g)
sobe=lambda t,d=.7,g=.18:poe(tom(220,880,d,1.6),t,g)
def tombo_(a,b,v): poe(tom(900,140,.55,1.6,0),a+.35,.3); poe(tom(110,40,.4,5,0),b-.3,1.); poe(ruido(.2,6,6),b-.3,.9); [poe(ruido(.07,9,1),v+i*.05,1.) for i in range(3)]; poe(tom(90,40,.6,4,0),v+.05,.9)
grilo=lambda t,g=.12:[poe(tom(4200,4300,.035,3,0),t+k*.05,g) for k in range(4)]
gole_=lambda t,g=.3:[poe(tom(180+i*50,330+i*60,.09,3,0),t+i*.11,g) for i in range(3)]
plim=lambda t,g=.13:acorde(t,(1047,1319,1568),g,.05,.2)
gole_(.25); poe(tom(300,150,.4,3),D('energia')+.2,.2); acorde(QV-.7,(659,880,1175,1568),.14); gole_(QV+.1,.28); poe(tom(700,200,1.1,1.,0),QV+.4,.2)
plim(D('cem')-.05); bolhas(XIC+.2,DES-.3,380,.1,.2); cai(DES+.2,PAS,.15); bolhas(PAS+.1,SAN,300,.15); agua(SAN,CER,.4); sobe(CER+.1,.9,.15)
[poe(tom(420,300,.3,3,0),q,.15) for q in np.arange(LA+.3,SOQ-.2,.75)]; [clica(q) for q in(D('tampa'),)]; plim(D('encaixe',SOQ)); [poe(tom(260,170,.16,4,0),q,.24) for q in(D('recado',CON),D('não',CON),D('chega',CON))]
[poe(ruido(.07,5,3),q,.8) for q in np.arange(AGO+.1,MES,.16)]; acorde(D('pré-treino'),(523,659,784,1047),.15); plim(D('mesma'))
[poe(tom(320,620,.14,3,0),q,.2) for q in np.arange(ANI+.3,MIC,.62)]; [poe(tom(700,420,.12,4,0),q,.15) for q in np.arange(MIC+1.2,COM,.4)]; sobe(COM+.3,2.2,.13); plim(D('hora'))
plim(D('foco')); plim(D('atenção')); [ferro(q,.45) for q in(TRE+.3,TRE+1.4)]; acorde(D('leve'),(523,659,784),.14)
poe(tom(330,210,.5,3,0),D('demora'),.2); poe(ruido(.1,6,2),D('quebra'),1.); plim(D('quebra')+.05); bolhas(RIM,XIX,500,.15); cai(XIX,MET,.17,.1); desce(MET+.5,1.2,.2); acorde(D('metade'),(392,494,587),.14)
blip(D('sete'),880,.18); blip(D('sete')+.15,880,.18); [grilo(q,.07) for q in(MEI+.1,MEI+1.)]; acorde(D('festa'),(784,988,1175,1568,1175,1568),.15,.09); poe(tom(330,440,.3,3,0),D('pode')-.05,.2)
plim(D('duzentos')); acorde(D('quatrocentos'),(523,659,784,1047),.15); [poe(tom(70,45,.16,5,0),q,.7) for q in np.arange(GRA+.1,MAN,.55)]; plim(D('médico'))
[poe(ruido(.07,5,3),q,.7) for q in np.arange(MAN+.2,REC-.1,.16)]; [grilo(q,.08) for q in(REC+.1,REC+.8)]; poe(tom(300,120,.6,3),D('dorme')+.2,.22); acorde(T-.7,(784,1047,1319),.12)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=118; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
