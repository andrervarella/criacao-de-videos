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
gemido=lambda t,g=.3:(poe(tom(170,95,.38,2.2),t,g),poe(ruido(.25,4,5),t,g*.8))
urro=lambda t,d,g=.4:poe(tom(150,105,d,.8)*(1+.45*np.sin(2*np.pi*31*tt(d))),t,g)
[gemido(q) for q in(.15,1.5)]; [blip(q,600+i*40,.16) for i,q in enumerate(np.linspace(0,BAR-.2,6))]; [poe(tom(150,90,.18,3,0),q,.6) for q in(BAR+.2,BAR+.75,BAR+1.3)]
acorde(BLO+.1,(988,1175,1480),.12); clica(BLO+.9); acorde(D('mil'),(659,784,988),.15); acorde(D('secava'),(784,988,1175,1568),.15); poe(tom(280,150,.5,3),SER,.22); poe(tom(160,900,1.,.6,0),BOR,.3); poe(sopro(1.),BOR+.05,2.)
[urro(q,.55,.32) for q in(TRE+.1,TRE+.9,FOR+.2,FOR+.95)]; poe(tom(200,120,.4,3,0),EMB,.7); bolhas(GOR+.1,COB,300); acorde(D('cobertor'),(392,494,587),.16); sobe(FOR+.2,1.1,.13); poe(tom(260,170,.4,3),MAS+.1,.2)
urro(BER+.05,EAG-BER-.1,.5); agua(BER,EAG,.25); poe(tom(900,900,.02,1,0),EAG,.0); poe(tom(420,210,.8,1.4,0),EAG+.15,.24); poe(tom(250,200,.3,3),D('nem',EAG),.28)
poe(tom(330,440,.3,3,0),D('lado')-.1,.25); [poe(tom(300,520,.12,4,0),q,.22) for q in np.arange(NPU+.2,SAI,.27)]; poe(tom(220,90,.4,4),D('não',NPU),.28); cai(SAI+.2,CAI+.2); agua(CAI,ENE,.6); [poe(tom(70,45,.16,5,0),q,.7) for q in np.arange(CAI,ORD,.5)]; bip(ENE+.2,ORD)
poe(tom(330,440,.4,3,0),D('primeiro')-.1,.25); poe(tom(260,140,.45,3),D('não',ISS),.24); [desce(q+.25,.5,.26) for q in(ROS,PER,BA2)]; [acorde(q,(523+i*80,659+i*80),.13) for i,q in enumerate((ROS,PER,BA2))]
acorde(ENT+.6,(392,494,587),.15); [poe(tom(120,60,.12,5,0),q,.7) for q in np.arange(GAS+.1,MUS,.32)]; sobe(GAS+.2,.9,.14); acorde(D('semanas'),(523,659,784),.15); ferro(MUS+.25,.8); ferro(MUS+.95,.6); [poe(tom(120,60,.12,5,0),q,.7) for q in np.arange(CAM+.05,PRO,.26)]; bolhas(PRO+.1,INU,520); acorde(D('segurar'),(523,659,784),.15)
poe(tom(280,120,.45,3),D('inútil'),.24); acorde(NAD,(523,659,784),.18); [urro(q,.5,.3) for q in(DEI+.1,DEI+.85)]; desce(AFI+.25,1.2,.28); urro(APA+.05,.85,.45); acorde(APA+.1,(523,659,784,1047),.2)
[gemido(q) for q in(MAN+.2,MAN+1.3)]; acorde(D('mil',MAN),(784,988,1175),.15); [poe(ruido(.06,5,3),q,.9) for q in np.arange(PIZ+.35,PIZ+1.4,.21)]; poe(tom(240,120,.5,3),D('pizza')+.25,.24)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
