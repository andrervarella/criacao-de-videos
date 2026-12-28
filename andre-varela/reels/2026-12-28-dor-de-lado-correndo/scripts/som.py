# som dos clipes + efeitos de videogame por código + trilha + narração
import numpy as np,subprocess,wave; from cena import *
A=R+'/audio'; SR=48000; n=int(T*SR); fx=np.zeros(n); rg=np.random.default_rng(7); tt=lambda d:np.arange(int(d*SR))/SR
def le(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def poe(x,t,g=1.): i=max(0,int(t*SR)); x=x[:max(0,n-i)]; fx[i:i+len(x)]+=x*g
def tom(f0,f1,d,q=6,sq=1): t=tt(d); w=np.sin(2*np.pi*np.cumsum(np.geomspace(f0,f1,len(t)))/SR); w=np.sign(w)*.5+w*.5 if sq else w; return w*np.exp(-q*t/d)*np.minimum(1,t*300)
def ruido(d,q=6,s=8): return np.convolve(rg.standard_normal(int(d*SR)),np.ones(s)/s,'same')*np.exp(-q*tt(d)/d)*np.minimum(1,tt(d)*300)
def sopro(d): return np.convolve(rg.standard_normal(int(d*SR)),np.ones(24)/24,'same')*np.sin(np.pi*tt(d)/d)**2
def nativo(v,a,b,t,g):
    x=le(f'{R}/clipes/{v}.mp4')[int(a*SR):int(b*SR)].copy(); f=int(.04*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); poe(x/max(.05,abs(x).max()),t,g)
pisa=lambda t,g=.4: (poe(tom(120,55,.13,6,0),t,g),poe(ruido(.07,7,6),t,g*.45))
def corrida(a,b,g=.4,v=2.9): [pisa(t,g) for t in np.arange(a,b,1/v)]
def arrasta(d): t=tt(d); return np.convolve(rg.standard_normal(len(t)),np.ones(30)/30,'same')*(1+.6*np.sin(2*np.pi*3*t))*np.sin(np.pi*t/d)**.5*2.2
for a in [r[0] for r in ROT[1:]]: poe(sopro(.35),a-.15,1.1)
blip=lambda t,f,g=.12: poe(tom(f,f*1.05,.07,4),t,g)
poe(tom(1500,180,.22,4),.02,.3); poe(ruido(.16,6,2),.02,.7); [pisa(.25+i*.5,.3) for i in range(int(FA/.5))]; corrida(FA+.3,HX-.2,.36,2.2); poe(arrasta(VO-HX+.2),HX-.2,.55); corrida(HX,VO,.3,2.2); corrida(VO,QE,.36,2.2); corrida(BT,T-.1,.42); corrida(TI,DT,.22)
poe(tom(1500,180,.22,4),FA,.34); poe(ruido(.16,6,2),FA,.9); poe(tom(330,180,.4,3),FA+.05,.16); poe(tom(300,520,.3,3),QE,.12)
[blip(CB-.3+i*.08,500+i*90) for i in range(3)]; [blip(MD+i*.3,980,.07) for i in range(6)]; poe(tom(260,120,.3,4),NT,.2)
[blip(FO+i*.07,420+i*55,.09) for i in range(10)]; [blip(D('cheia',FI)+i*.13,900+(i%3)*150,.08) for i in range(5)]; [poe(tom(500+i*120,380+i*120,.2,3,0),ES+i*.28,.16) for i in range(3)]
[poe(tom(170,90,.16,5,0),t,.5) for t in np.arange(QU+.2,SE,1/2.6)]; [poe(tom(190,85,.18,5,0),t,.6) for t in np.arange(BC,TI,1/2.6)]; poe(tom(140,300,.7,2),BC,.1)
[poe(ruido(.13,3,2),RA+i*.17,.4) for i in range(9)]; [poe(ruido(.16,3,3),DT+i*.2,.4+i*.05) for i in range(7)]; [poe(tom(1300 if i%2 else 1600,1300 if i%2 else 1600,.09,2),IR+i*.09,.14) for i in range(8)]
poe(tom(700,1000,.16,3),AP+.3,.16); [blip(q,560+i*110,.14) for i,q in enumerate((PV+.3,EXI,CO-.2))]; poe(tom(130,60,.22,5,0),D('provado',PV),.8); poe(ruido(.1,6,4),D('provado',PV),.5); [poe(tom(q,q,.2,4),EA+i*.1,.12) for i,q in enumerate((660,880))]
[blip(OM+i*.4,1000+(i%2)*200,.1) for i in range(8)]; poe(tom(400,220,.6,2),NH+.6,.1); poe(sopro(1.3),NH+.4,1.6); poe(sopro(.6),EP,1.4); poe(sopro(1.7),D('soltar',EP),2.4); poe(sopro(1.4),IN+.6,2.)
[poe(ruido(.08,6,5),t,.3) for t in list(np.arange(SE,BC,.3))+list(np.arange(AN,BE-.2,.34))+list(np.arange(FM,BT,.3))]; [blip(D('deixa',AN)+i*.15,700,.07) for i in range(10)]; poe(tom(880,880,.4,4),DH+.05,.18)
[poe(tom(260+i*18,330+i*18,.07,3,0),BE+.5+i*.09,.14) for i in range(16)]; [poe(tom(330,300,.2,4),q,.18) for q in(NP,PE-.2,FL)]; poe(tom(620,620,.3,4),PC,.2); [poe(tom(q,q,.3,5,0),BT+i*.08,.22) for i,q in enumerate((523,659,784,1047))]
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
