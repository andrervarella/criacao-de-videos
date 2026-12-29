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
clica(CL1); ferro(.02,.5); acorde(D('sumiu')-.1,(523,659),.14); [poe(tom(120,132,.24,1.5),SOQ+i*.26,.1) for i in range(12)]; acorde(D('quê'),(392,466,554),.17,.1); poe(tom(200,900,1.2,1.2,0),BO+.1,.22)
bolhas(TZ+.4,CAI); [bate(q,.6) for q in np.arange(CAI,IM,.5)]; poe(tom(900,300,.4,2,0),IM+.15,.2); acorde(IM+1.05,(523,784),.18); bolhas(QI,TP,360); poe(ruido(.35,3,14),TP+.2,.8); poe(tom(300,220,.2,4),D('cheia',TP),.16)
bip(RC,D('volume',RC)); desce(D('volume',RC),.9); acorde(D('abaixa',RC)+.1,(523,659,784),.16); [poe(tom(130+(i%3)*20,95,.22,3,0),q,.4) for i,q in enumerate(np.arange(EST+.2,AIC,.55))]; poe(tom(300,220,.2,4),AIC+.6,.15)
poe(tom(420,200,.4,3,0),D('menos',MG),.22); poe(tom(260,520,.35,3,0),D('gasta',MG)-.2,.2); acorde(D('déficit'),(440,554,659),.16); ferro(D('que',EL),.5); acorde(D('emagrece'),(523,659,784),.16); clica(CAF+.4)
desce(FAL+.1,.5,.2); poe(ruido(.3,4,10),D('abre',FAL),.8); bolhas(D('solta',FAL),PEG,500,.18,.12); [bate(q,.6) for q in np.arange(PEG,VIR,.45)]; [blip(D('energia',VIR)+i*.07,900+i*110,.12) for i in range(7)]; acorde(D('onde',DP_),(392,466,554),.15,.1)
[poe(sopro(.9),q,2.4) for q in np.arange(PRO+.1,RES-.5,1.)]; blip(D('mais',PRO),700,.2); [poe(tom(900+(i*217)%500,1500+(i*217)%500,.07,4,0),q,.22) for i,q in enumerate(np.arange(RES,SOM,.14))]
desce(SOM+1.4,1.2,.24); poe(tom(200,520,1.2,1.6,0),D('encher',ENC)-.3,.26); desce(D('rápido',ROS),.9,.2); acorde(D('junto',ROS),(392,370),.14); bolhas(NAO,OUT,500,.14,.16)
poe(tom(90,70,2.6,1.2,0),OUT,.5); [bate(q,.7) for q in np.arange(OUT+.3,QUE-.2,.8)]; poe(tom(300,120,.7,2),D('falta',OUT)-.1,.2); acorde(QUE+.05,(523,659,784),.17); acorde(D('segue',QUE),(659,784,988),.18); sobe(D('mostro')-.2,.5)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
