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
ferro(.02,.5); desce(.35,1.7,.3); [poe(ruido(.05,5,3)*.6,q,.5) for q in np.arange(.5,CAD,.12)]; acorde(CAD,(392,466),.16); [poe(tom(300,210,.12,4,0),q,.4) for q in(CAD+1.05,CAD+1.4)]; poe(tom(280,150,.5,3),D('sumiu'),.2); poe(tom(160,900,1.05,.6,0),BOR,.3); poe(sopro(1.),BOR+.05,2.)
bolhas(NOC+.1,PAR); acorde(D('açúcar'),(659,784),.13); acorde(D('água'),(784,988),.13); desce(PAR+.5,1.3,.3); cai(PAR+.6,PNE); desce(ELM,.7,.26); agua(ELM,PNE,.5); poe(tom(200,120,.4,3),PNE+.35,.2); acorde(MAS+.2,(523,659,784),.18)
[blip(q,520,.16) for q in np.linspace(SEM+.5,CUS-.3,7)]; poe(tom(110,60,.5,3,0),D('chega'),.8); bip(CUS+.1,BAN); poe(tom(260,170,.4,3),D('ninguém'),.2); desce(AFI+.3,1.2,.28); poe(tom(500,700,.12,3),D('não',NSO),.2); desce(D('encolhe',NSO),.5,.3); desce(D('aguentar'),1.2,.14)
acorde(AGO,(523,659,784),.18); ferro(AGO+1.,.4); ferro(TRE+.5,.4); [(poe(sopro(.3),q,1.4),acorde(q+.2,(523+i*60,659+i*70),.14)) for i,q in enumerate(np.linspace(GAN+.15,MAN-.45,6))]; bip(MAN,PA2,.09); acorde(D('construir'),(523,659,784,1047),.17); poe(tom(220,90,.4,4),PA2+.05,.3); desce(ENC,.7,.24); [poe(tom(330,340,.5,2,0),q,.2) for q in np.arange(FIC,DEZ,.55)]; acorde(ESP,(659,784,988),.17)
[ferro(q,.4) for q in(DEZ+.6,)]; acorde(DEZ+.1,(523,659),.14); poe(tom(220,90,.4,4),PD+.05,.28); sobe(DA+.1,1.3,.2); acorde(D('cinco',DA),(523,659,784,1047),.18); bip(MEM+.2,VIA,.08); acorde(D('memória',MEM),(659,784,988),.17)
agua(VIA,UM,.5); acorde(VIA+.1,(587,740,880),.15); poe(tom(500,900,.14,3,0),VIA+.5,.3); poe(tom(500,900,.14,3,0),VIA+1.5,.3); ferro(UM+.6,.5); blip(D('mesmo',VIA),620,.2); bip(SEG,SES,.08); acorde(D('segura'),(523,659,784),.17); ferro(SES+.5,.4); [blip(D('dois',SES)-.2+k*.18,700+k*120,.2) for k in(0,1)]
poe(tom(280,120,.45,3),D('não',ENT),.22); sobe(VOL+.2,1.4,.2); acorde(D('memória',VOL),(523,659,784,1047),.18); poe(tom(900,200,1.2,1.2,0),SO2+.25,.2); poe(tom(700,120,.35,2,0),QUE+.1,.4); [poe(ruido(.03,6,2),q,.5) for q in np.arange(QUE+.45,MAR-.3,.09)]; grilo(D('nunca')+.1); grilo(MAR-.45); acorde(D('amigo'),(659,784,988),.18); sobe(T-.8,.55,.14)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
