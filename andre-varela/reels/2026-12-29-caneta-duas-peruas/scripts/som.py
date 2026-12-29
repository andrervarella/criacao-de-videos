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
[(poe(ruido(.03,5,2),q,1.3),poe(tom(1900,1200,.05,4),q,.3),poe(tom(150,60,.22,5,0),q+.02,.9),poe(tom(300,190,.35,3,0),q+.06,.25)) for q in(CL1,CL2)]; [poe(tom(420+i*70,520+i*70,.09,4,0),CL2+.15+i*.08,.15) for i in range(9)]; ferro(ROT[1][0],.6); [poe(tom(260,620,.2,3),q,.18) for q in(UM+.1,UM+.9)]; ferro(D('pesadão'),.7)
[poe(tom(190+(i%2)*30,150,.1,4),OUT+i*.16,.14) for i in range(12)]; poe(tom(520,120,.45,2,0),QM-.6,.3); ferro(QM-.2,.35); acorde(QM,(392,466,554),.16)
poe(tom(180,120,.3,3,0),CAN+.4,.35); poe(tom(260,170,.35,4),D('derrete'),.18); [poe(tom(300+i*60,420+i*60,.09,4,0),CAN+.3+i*.12,.16) for i in range(7)]
poe(tom(700,980,.12,4),TZ+.1,.16); poe(tom(880,1180,.12,4),TZ+.16,.14); poe(tom(900,300,.4,2,0),TZ+.55,.2); poe(ruido(.08,7,3),TZ+1.4,.5); acorde(TZ+1.42,(523,784),.18)
[poe(tom(360+i*70,460+i*80,.1,3,0),INT-.1+i*.07,.17) for i in range(9)]; [blip(AVI+.05+i*.11,760+i*40,.1) for i in range(7)]; poe(tom(620,150,.9,1.4,0),TO_+.05,.26); acorde(D('satisfeita'),(523,659,784),.17)
poe(ruido(.35,3,14),FO+.25,.9); poe(tom(300,220,.2,4),FO+.3,.16); poe(tom(420,200,.4,3,0),D('gasta'),.2)
poe(ruido(.3,4,10),D('abre')-.05,.8); [poe(tom(500+(i*137)%260,300,.12,4,0),AI+.7+i*.14,.18) for i in range(19)]
[poe(tom(120,132,.24,1.5),VI+i*.24,.1) for i in range(5)]; [blip(D('energia')+i*.07,900+i*110,.12) for i in range(7)]
[poe(sopro(.9),q,2.4) for q in(PAR+.1,PAR+1.05)]; blip(D('maior'),700,.2)
poe(tom(520,130,.8,1.6,0),D('comia')-.1,.24); poe(tom(280,120,.45,3),D('treinava')-.05,.2); [poe(tom(420+(i%4)*90,560+(i%4)*90,.08,4,0),PR1+.3+i*.13,.17) for i in range(15)]; poe(tom(260,80,1.2,1.6),FAL+.5,.2); [poe(tom(620-i*40,420-i*30,.09,4,0),FAL+.6+i*.16,.16) for i in range(12)]; poe(tom(700,90,.8,1.6,0),FC+.1,.3); ferro(D('cai',FC)+.1,.5)
[poe(ruido(.04,8,3),OS+.5+i*.12,.35) for i in range(11)]; poe(tom(900,140,.55,1.6,0),TB+.35,.3); poe(tom(110,40,.4,5,0),FRA-.3,1.); poe(ruido(.2,6,6),FRA-.3,.9); [poe(ruido(.07,9,1),D('virar',FRA)+i*.05,1.) for i in range(3)]; poe(tom(90,40,.6,4,0),D('virar',FRA)+.05,.9)
acorde(JA,(523,659,784),.17); poe(sopro(.6),JA+.5,1.4); ferro(CAP-.3,.4); [(poe(sopro(.2),q-.1,1.6),poe(tom(500+i*110,760+i*110,.13,3,0),q,.24)) for i,q in enumerate(D(w,CAP) for w in('ovo','frango','peixe','feijão'))]; [poe(tom(420+(i%4)*90,560+(i%4)*90,.08,4,0),LEV+.4+i*.12,.17) for i in range(16)]
[blip(REC+.05+i*.1,880+(i%3)*180,.11) for i in range(14)]; poe(tom(150,90,.25,4,0),FIC,.8); acorde(FIC,(659,784,988),.18); [poe(tom(330+i*70,350+i*70,.12,4),FIC+.35+i*.12,.12) for i in range(8)]
poe(tom(220,880,.8,1.6),FS+.1,.18); acorde(D('subiu'),(523,659,784,1047),.18); poe(tom(200,200,.35,4),RM+.35,.2); [blip(q,620,.2) for q in(D('só',RM),D('médico'))]
poe(sopro(.6),TR+.3,1.4); ferro(D('começo'),.5); acorde(MD+.15,(659,880),.17); acorde(PQ+.25,(392,466,554),.15,.12); poe(tom(554,740,.5,2,0),T-.75,.16)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
