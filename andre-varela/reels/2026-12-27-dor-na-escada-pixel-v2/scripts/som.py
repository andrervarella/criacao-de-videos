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
nativo('agacha',2.5,5.6,0,.5); nativo('escada',.1,5.5,Q,.85); nativo('gela',.1,6.,G,.8); nativo('limpa',.1,4.8,LP,.8); nativo('satelite',0,2.4,SC,.5); nativo('escada',2.5,3.3,UM,.8); nativo('feliz',.1,4.6,FE,.6); nativo('escada',5.5,7.9,FM,.7)
for a in [r[0] for r in ROT[1:]]: poe(sopro(.35),a-.15,1.1)
blip=lambda t,f,g=.12: poe(tom(f,f*1.05,.07,4),t,g)
poe(tom(220,220,.18,4),0.02,.16); poe(tom(110,80,.35,4),Q,.2); poe(ruido(.2,5,3),AC,.6); poe(tom(500,150,.25,4),AC,.16)
[blip(VE+i*.18,900-i*50) for i in range(12)]; [poe(tom(500-i*60,420-i*60,.15,3),DE+i*.22,.11) for i in range(5)]
poe(tom(130,50,.3,6,0),SG,1.); poe(tom(200,420,.7,2),S2,.1); poe(tom(420,760,.45,3),ES,.12); poe(tom(180,520,1.6,2),FI+1.4,.09)
[poe(tom(170-i*20,60,.16,6,0),SA+i*.11,.9) for i in range(3)]; poe(ruido(.18,6,3),SA,.7); [poe(tom(f,f,.18,4),NH+i*.12,.1) for i,f in enumerate((523,659))]
[blip(OB+.3+i*.2,700+(i%3)*160,.08) for i in range(9)]; [blip(PN-.6+i*.18,520+i*80,.09) for i in range(8)]; [blip(NE+i*.42,420+i*60) for i in range(10)]
for i in range(9): poe(tom(1180 if i%2 else 1480,1180 if i%2 else 1480,.11,2),DI+i*.095,.2)
[blip(PI+.3+i*.42,(260,520,700,620)[i],.14) for i in range(4)]; [blip(d('em',TD)+i*.32,480-i*70,.12) for i in range(4)]; [poe(tom(q,q,.35,5,0),FE+.3+i*.08,.24) for i,q in enumerate((523,659,784,1047))]
poe(tom(130,60,.2,6,0),MD,.8); poe(tom(330,220,.25,4),d('não',MD),.16)
[poe(tom(330,300,.2,4),q,.18) for q in(PO,IN,XI)]; poe(tom(620,620,.3,4),PC,.2)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
