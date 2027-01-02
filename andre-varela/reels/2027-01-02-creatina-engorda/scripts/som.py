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
morde=lambda t,g=.8:(poe(ruido(.07,6,3),t,g),poe(ruido(.06,6,4),t+.11,g*.7)); popi=lambda t,i=0:poe(tom(420+i*70,840+i*90,.13,3,0),t,.26)
sino=lambda t,g=.05:[poe(tom(3100+k*400,3100+k*400,.12,4,0),t+k*.05,g) for k in range(3)]
cristal=lambda t,i=0,g=.1:poe(tom(1300+i*210,1500+i*210,.16,3,0),t,g)
poe(tom(120,60,.25,4,0),.1,.7); [cristal(.2+i*.13,i%4,.06) for i in range(7)]; sobe(D('balança')-.3,.6,.18); poe(tom(600,160,.7,1.6,0),D('subiu'),.25); popi(CL+.1,0); acorde(CL+.1,(659,880,1175),.13); poe(tom(900,1200,.3,2,0),D('gordura')+.1,.12)
gole_(D('toma'),.3); gole_(D('toma')+.35,.3); cai(SA+.2,PO-.3,.13,.16); [cristal(q,i%4) for i,q in enumerate(np.arange(SA+.3,PO-.2,.22))]
[poe(tom(260+(i%2)*60,420,.11,4,0),q,.18) for i,q in enumerate(np.arange(PO+.1,D('leva')-.1,.19))]; agua(D('água')-.1,BI,.1); popi(D('água')-.05,2)
poe(tom(130,430,.6,1.2),D('fica')-.05,.3); acorde(D('cheio'),(523,659,784),.12); ferro(BS+.1,.4); sobe(BS+.1,.7,.18); popi(D('um',BS)-.05,1)
poe(tom(330,480,.35,3,0),GO+.2,.2); acorde(D('não',GO),(659,880,1175),.15); ferro(EN+.1,.6); poe(tom(150,210,1.2,1.2),EN+.3,.16)
desce(GA+.3,1.6,.2); [poe(tom(240-i*30,170-i*20,.25,2.5),GA+.4+i*.45,.2) for i in range(4)]; sobe(RC+.1,1.2,.2); [cristal(q,i%4,.12) for i,q in enumerate(np.arange(RC+.3,RE,.16))]; poe(ruido(.35,5,8),D('recarrega'),.5)
ferro(RE+.1,.7); popi(D('repetição')-.05,2); ferro(D('mais',RE),.8); poe(tom(130,460,.7,1.2),D('músculo',CR),.3); acorde(D('cresce'),(523,659,784,1047),.16)
popi(D('três',CO)-.05,0); popi(D('até')-.05,1); popi(D('o',D('treino',D('até')))-.05,2); gole_(D('horário'),.25); [blip(q,500+i*14,.08) for i,q in enumerate(np.linspace(SG+.1,ES-.15,28))]
[cristal(q,i%4,.09) for i,q in enumerate(np.arange(ES+.2,D('encher'),.14))]; [popi(ES+.2+i*(D('encher')-ES-.1)/4,i) for i in range(4)]; acorde(D('encher')+.1,(659,880,1175,1319),.14)
bolhas(AG+.3,D('aí')-.1,300,.13,.13); gole_(D('leite'),.35); gole_(D('condensado'),.35); [poe(tom(300,240,.2,3),D('não',D('aí'))+i*.16,.22) for i in range(2)]
[popi(D(p)-.05,i) for i,p in enumerate(('rim','grávida','remédio'))]; acorde(D('fala'),(523,659,784),.12); sobe(MN+.1,.9,.14); poe(tom(600,160,.6,1.6,0),D('medo'),.2); acorde(D('balança',MN)+.3,(784,1047,1319,1568),.14)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=112; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/r-'+CFG['saida']+'/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
