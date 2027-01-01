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
lata=lambda t,g=.9:(poe(ruido(.05,4,2),t,g),poe(ruido(.5,3,1)*.25,t+.04,g),poe(tom(1500,900,.05,5),t,.12))
ronco=lambda t,g=.3:(poe(tom(70,110,.55,1.5)*(.6+.4*np.sin(2*np.pi*24*tt(.55))),t,g),poe(sopro(.5)*1.5,t+.6,g*2))
fogo=lambda t,g=.5:(poe(tom(300,1500,.35,1.5,0),t,.07),poe(ruido(.5,5,10),t+.35,g*1.6),poe(tom(90,40,.35,5,0),t+.35,g))
fogo(0,.5); fogo(.8,.4); gole_(.3,.3); gole_(1.1,.3); lata(.05,.6)
[bate(q,.5) for q in np.arange(CB+.1,OL,.668)]; poe(tom(110,45,.5,4,0),D('explodindo'),1.); poe(ruido(.35,5,8),D('explodindo'),1.); desce(D('virada'),.5,.2); sobe(OL+.3,2.,.14)
bolhas(ES,RI,360,.13,.14); [poe(tom(260,520,.14,3,0),q,.16) for q in np.arange(ES+.3,D('daí'),.3)]; poe(tom(240,90,.8,1.5,0),D('enjoo')-.05,.3)
grilo(RI+.3); [poe(tom(900,1300,.06,4,0),q,.1) for q in np.arange(RI+.6,D('água',RI),.2)]; agua(D('xixi')-.2,DS,.10); cai(D('xixi'),DS,.13,.1); poe(tom(520,120,1.1,1.4,0),DS+.3,.18); poe(sopro(1.4),DS+.1,1.4)
bolhas(AC,FI,300,.13,.13); poe(tom(200,90,.6,2.5),D('tóxica')-.05,.3); [poe(tom(150+i*20,130+i*15,.15,3),D('acetaldeído')+i*.18,.16) for i in range(4)]; sobe(FI+.1,.5,.15); [poe(tom(500+(i%3)*120,900+(i%3)*120,.07,4,0),q,.15) for i,q in enumerate(np.arange(FI+.5,AT-.1,.17))]
[poe(tom(620 if i%2 else 820,620 if i%2 else 820,.2,1.5),q,.11) for i,q in enumerate(np.arange(AT+.2,GR-.1,.24))]; [bate(q,.4) for q in np.arange(GR+.1,AG-.3,.668)]
gole_(AG+.3,.3); gole_(AG+.8,.3); poe(tom(260,180,.25,2.5),D('não',AG),.25); plim(D('mata')); [clica(q) for q in (TE+.5,TE+1.)]; acorde(D('tempo'),(659,880,1175),.14)
acorde(DE+.1,(523,659,784,1047),.14); cai(D('proteína',DE),RF-.1,.13,.2); [plim(q) for q in(D('turma'),D('inteira',DE))]
poe(tom(440,160,1.1,1.6,0),D('desacelera'),.28); desce(D('rendeu'),1.2,.2); poe(tom(200,120,.4,3),D('menos',RF),.2)
[poe(tom(300,240,.16,3),q,.16) for q in(D('fim'),D('fila',QG))]; poe(tom(500,350,.7,2,0),MD+.1,.14); desce(D('despenca'),.9,.3); poe(ruido(.7,3,3),D('despenca')+.3,.25)
ronco(SO+.3); ronco(SO+1.4,.22); poe(tom(500,120,.7,2,0),MA+.3,.2)
poe(tom(440,330,.3,3,0),D('perdi'),.18); poe(tom(330,220,.5,3,0),D('tudo'),.2); acorde(CL,(659,880,1175),.16)
[blip(q,500+i*12,.06) for i,q in enumerate(np.linspace(UN,UN+.5,24))]; poe(tom(300,150,.25,3),D('noite',UN),.2); plim(D('ano')); [poe(tom(260-i*9,200-i*7,.1,4),q,.16) for i,q in enumerate(np.linspace(D('festa')-.3,VB-.5,12))]
[poe(tom(420+i*70,840+i*90,.13,3,0),D(p,VB)-.05,.26) for i,p in enumerate(('água','comida','descanso'))]; gole_(D('água',VB)+.1,.25); ferro(TP+.3,.6); [poe(tom(300,240,.2,3),D('só',TP)+i*.16,.2) for i in range(2)]
lata(MN+.1); fogo(MN+.4,.4); gole_(MN+.9,.3); poe(tom(700,200,.6,2,0),D('sumiu'),.2); acorde(D('grupo'),(784,1047,1319),.14)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=112; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
