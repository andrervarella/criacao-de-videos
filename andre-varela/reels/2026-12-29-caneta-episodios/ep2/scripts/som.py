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
ferro(.02,.7); acorde(D('vinte')-.1,(392,466),.16); clica(D('caneta')+.1); bolhas(D('caneta')+.3,MAS); desce(MAS+.3,1.,.2); desce(GAS+.3,1.4,.28); cai(GAS+.6,PQ); acorde(D('isso',PQ)-.2,(392,466,554),.17,.1)
bolhas(PR+.3,TD); cai(TD+.6,D('monta',TD)-.1); bolhas(D('monta',TD),SOQ); acorde(D('novo',TD),(523,659),.13); desce(D('comia')-.1,.8,.24); cai(D('tira',FAL)-.2,STR,.18,.13); poe(tom(110,60,.5,3,0),D('músculo',FAL),.7)
[poe(tom(190+(i%2)*30,150,.1,4),STR+i*.16,.12) for i in range(6)]; poe(tom(260,170,.4,3),AVI+.2,.2); [blip(q,500+i*50,.13) for i,q in enumerate(np.linspace(DEZ,D('dois',DEZ)-.25,10))]; poe(tom(300,120,.5,3),D('dois',DEZ)-.1,.24); poe(tom(700,90,.8,1.6,0),FC+.1,.3); ferro(D('cai',FC)+.1,.5)
[poe(ruido(.04,8,3),q,.35) for q in np.arange(OS+.9,TB,.17)]; tombo_(TB,FRA,D('virar',FRA)); acorde(AG,(523,659,784),.17); ferro(MES,.4); acorde(DIF,(392,466,554),.16)
poe(sopro(.6),MUS+.4,1.4); ferro(REC-.4,.5); bip(REC,FIC); poe(tom(150,90,.25,4,0),FIC,.8); acorde(FIC,(659,784,988),.18); [(poe(sopro(.2),q-.1,1.6),poe(tom(500+i*90,760+i*90,.13,3,0),q,.24)) for i,q in enumerate(D(w,COM) for w in('proteína','ovo','frango','peixe','feijão','iogurte'))]
acorde(D('começa',POU),(523,659),.15); bip(JUN,PEC); bolhas(PEC+.3,OSB,420,.18,.12); acorde(D('peças',PEC),(523,659,784),.16); [poe(tom(900+(i%4)*120,1100+(i%4)*120,.06,4,0),q,.16) for i,q in enumerate(np.arange(OSB+.3,QT,.13))]; blip(D('certa',QT),620,.2); acorde(D('nutricionista')-.1,(523,659,784),.15)
poe(tom(280,120,.45,3),D('não',ZE),.22); sobe(SUB+.1); acorde(D('subiu'),(523,659,784,1047),.18); ferro(SUB+.8,.4); poe(tom(200,200,.35,4),RM+.35,.2); [blip(q,620,.2) for q in(D('só',RM),D('médico'))]; poe(sopro(.6),TR+.3,1.4); ferro(D('começo'),.5); acorde(FI,(659,784,988),.17); acorde(MD+.1,(659,880),.17); sobe(T-.9,.6,.14)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
