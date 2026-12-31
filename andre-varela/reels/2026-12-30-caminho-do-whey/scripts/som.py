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
[poe(ruido(.07,5,3),q,.8) for q in np.arange(.1,1.3,.16)]; plim(D('vinte')); poe(tom(420,170,.4,3,0),D('duas'),.26); poe(tom(300,420,.3,3,0),UE+.05,.24); [poe(tom(900,700,.08,4,0),UE+.75+i*.12,.16) for i in range(2)]
acorde(JA+.1,(659,880),.13); [poe(tom(420+i*70,840+i*90,.13,3,0),q,.26) for i,q in enumerate((EX,D('queijo',EX)-.08,D('sobra',EX)+.2,D('pronto',EX)-.05))]; agua(D('sobra',EX)+.2,D('filtra',EX),.4); bolhas(D('filtra',EX),D('seca',EX),420,.13); agua(D('seca',EX),D('pronto',EX),.3); plim(D('whey',D('pronto',EX))); [blip(q,700+i*120,.16) for i,q in enumerate((CEM,D('leite',CEM),D('leite',CEM)+.25))]; desce(D('setecentos'),.5,.22); [poe(tom(300+i*28,340+i*28,.06,4),q,.14) for i,q in enumerate(np.arange(D('quilo'),D('litros',LT)+.1,.09))]; acorde(D('litros',LT)+.1,(784,1047,1319,1568),.16); agua(LX,PO,.6); bolhas(LX+.2,PO,260,.12); desce(D('lixo'),.5,.24); [(poe(tom(150,95,.16,3),q,.3),poe(ruido(.1,5,6),q,.6)) for q in(D('porco')+.05,D('porco')+.3)]; sobe(BO+.1,1.2,.16); gole_(ES-.35,.3)
[poe(tom(500+(i%3)*90,900+(i%3)*90,.06,4,0),q,.2) for i,q in enumerate(np.arange(ES+.2,IN-.1,.24))]; [poe(ruido(.05,6,4),q,.6) for q in np.arange(ES+.32,IN-.1,.48)]; cai(D('cortada'),IN,.16,.2)
cai(IN+.1,LI,.13,.26); acorde(D('aminoácidos'),(784,988,1175,1568),.13); agua(LI+.4,PE,.35); sobe(LI+.7,2.0,.12); plim(D('hora'))
poe(tom(240,240,.16,3),PE+.45,.2); poe(tom(200,200,.24,3),PE+.66,.2); bolhas(PE+1.2,QU,420,.11,.2); desce(QU,.8,.2); [poe(ruido(.04,6,3),q,.7) for q in np.arange(RE+.1,MU,.14)]; sobe(RE+.4,1.3,.12)
poe(tom(330,480,.35,3,0),D('músculo',MU)+.2,.2); poe(tom(900,300,.35,2,0),D('aperta'),.2); clica(D('botão')); acorde(D('botão')+.12,(523,659,784,1047,1319),.17); cai(D('construir'),TR,.12); bolhas(TR+.2,D('fome'),500,.12,.16); plim(D('fome'))
acorde(AG+.1,(392,494,587),.14); [poe(tom(420,300,.3,3,0),q,.12) for q in(D('surdo'),)]; [poe(tom(1000+i*90,1300+i*90,.07,4,0),q,.13) for i,q in enumerate(np.arange(D('chega',ID),D('responde'),.22))]; poe(tom(300,150,.5,3,0),D('responde'),.2); acorde(D('acordar'),(659,880,1175),.16)
plim(D('dezessete')); acorde(D('vinte',EL),(523,659,784,1047),.16)
poe(tom(260,180,.5,3,0),D('velha'),.16); poe(ruido(.09,7,4),D('pão'),.6); bolhas(D('sopinha'),AI-.1,300,.12); acorde(D('whey',AI),(659,784,988,1319),.15); plim(D('completa'))
poe(tom(500,700,.12,3),CO,.14); [(poe(tom(420+i*70,840+i*90,.13,3,0),D(n,CO)-.06,.26),poe(ruido(.04,7,3),D(n,CO)-.06,.5)) for i,n in enumerate('ovo frango peixe leite feijão'.split())]; poe(tom(150,70,.25,4,0),SU+.15,.6); [poe(tom(300,240,.2,3),D(q,SU),.18) for q in('suplemento','substitui')]; sobe(BA+.05,.6,.13); acorde(D('equilibrada'),(523,659,784,1047,1319),.16); poe(tom(330,200,.5,3,0),D('milagre'),.22); [ferro(q,.4) for q in(FO+.25,D('treino',FO))]; sobe(D('levantar'),1.0,.18); acorde(D('escada'),(523,659,784),.13); acorde(D('independente'),(784,988,1175,1568),.15)
poe(tom(440,330,.3,3,0),D('rim'),.18); plim(D('médico')); [poe(tom(900,700,.08,4,0),FI+.6+i*.14,.14) for i in range(3)]; poe(tom(400,160,.5,3),D('falta'),.2); acorde(D('pai'),(523,659,784),.14); acorde(D('mãe'),(784,1047,1319,1568),.16)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=112; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
