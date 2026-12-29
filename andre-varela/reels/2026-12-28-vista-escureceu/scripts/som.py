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
ferro(.03,.8); apagao(PT-.2,OU+.05); poe(tom(300,620,.18,3),OU+.15,.16); apagao(ESC_-.3,NM); poe(tom(200,520,.7,2,0),NM+.35,.2); poe(tom(880,880,.3,4),MT,.12); poe(tom(300,520,.3,3),MA,.12)
[bate(q) for q in np.arange(EH,TP,.55)]; agua(TP,PF+.05,.16); poe(tom(420,90,.55,2,0),PF,.35); [poe(tom(900+i*130,1500+i*130,.07,4,0),PF+.45+i*.23,.25) for i in range(4)]
[poe(tom(170+(i%2)*40,110,.12,5),MU+i*.22,.14) for i in range(7)]; [poe(tom(260+i*45,330+i*60,.16,3,0),VA+i*.12,.2) for i in range(8)]
poe(tom(620,150,CA-SO+.4,1.2,0),SO,.24); [blip(PI+i*(DZ-PI)/10,700+i*30,.1) for i in range(10)]; poe(tom(150,70,.4,4,0),DZ+.05,.7)
[bate(q,.45) for q in np.arange(SO,PQ,.7)]; poe(tom(300,520,.3,3),PQ,.12); [poe(tom(200,300,.22,3,0),CH+i*.45,.2) for i in range(6)]; poe(tom(240,480,.25,3,0),BO,.3)
[poe(tom(140,90,.15,5,0),VN+i*.3,.5) for i in range(5)]; poe(tom(260,110,.35,4),D('fraco',SF),.2); apagao(COR,AP+.35,.24)
[blip(AI+.15+i*.2,1150 if i%2 else 900,.12) for i in range(7)]; [bate(q,.7) for q in np.arange(CR,PV,.36)]; poe(tom(520,260,.4,3,0),VS+.1,.2); poe(tom(220,660,.6,2,0),PV-.1,.26); [poe(tom(q,q,.25,4),PV+.45+i*.08,.12) for i,q in enumerate((523,659,784))]
x=tt(ST-.1-PD); poe(np.sin(2*np.pi*np.cumsum(np.geomspace(150,900,len(x)))/SR)*np.linspace(.2,1,len(x))*(1+.4*np.sin(2*np.pi*14*x)),PD,.2); ferro(ST+.05); poe(sopro(1.),ST+.2,2.2); poe(tom(900,70,.9,1.6,0),DP-.3,.34); [bate(q,.5) for q in np.arange(EM,NH,.45)]
ferro(SN-.55,1.); poe(tom(130,70,.18,5,0),SN+.1,.6); poe(tom(330,300,.2,4),MP,.16); poe(tom(500,120,.35,3,0),CAI,.25)
[poe(ruido(.07,6,7),q,.5) for q in np.arange(MX,LE_,.36)]; poe(tom(880,880,.4,4),TR+.6,.14); poe(tom(260,620,.2,3),LE_,.18); [poe(tom(150,260,.2,3),q,.2) for q in(D('coxa',CT),BB)]
ferro(NT+.05,.5); poe(sopro(1.7),SAR+.1,2.4); [poe(sopro(.2),q,2.) for q in np.arange(EN+.1,AG-.2,.26)]; poe(tom(260,120,.3,4),BF+.35,.22)
[poe(tom(330,300,.2,4),q,.18) for q in(DM,PE-.3,FA,DI)]; poe(tom(620,620,.3,4),PC,.2); poe(tom(400,120,.3,3,0),D('olho',SE2),.3); [poe(tom(q,q,.3,5,0),FM+i*.08,.22) for i,q in enumerate((523,659,784,1047))]; apagao(T-1.3,T-.05,.16)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
