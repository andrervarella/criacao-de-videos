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
nativo('c1',4.3,6.4,PD-.1,.9); nativo('pedal',.15,3.2,CR,.45); nativo('pedal',4.2,6.4,FR0,.35); nativo('carro',.3,3.2,S7,.8); nativo('agua',.25,5.1,S9,.75)
poe(tom(90,38,.5,6,0),PD,1.); poe(ruido(.18),PD,.7)
for a in [r[0] for r in ROT[1:]]: poe(sopro(.35),a-.15,1.1)
blip=lambda t,f,g=.12: poe(tom(f,f*1.05,.07,4),t,g)
for a in (IN+.1,AP,FR0+.1,TE+.2): blip(a,660); blip(a+.08,990)
[poe(tom(300,620,.35,3),SU,.14),poe(tom(620,300,.35,3),DE,.14)]
[blip(S4+.5+i*.33,240+i*30) for i in range(8)]; [blip(AC+i*.13,880,.07) for i in range(int((FP-AC)/.13))]; poe(tom(520,110,.9,3),FP+.1,.16)
[blip(PX+i*.1,520+i*90) for i in range(5)]; poe(tom(480,200,.3,4),EN,.14); poe(tom(420,90,1.,3),AF+.1,.16)
[blip(S8+i*.14,760,.07) for i in range(int((EX-S8)/.14))]; [poe(tom(150,60,.2,6,0),GR+i*.28,.9) for i in range(3)]
[blip(AR+i*.1,520+i*90) for i in range(5)]; [poe(tom(q,q,.35,5,0),BS+.65+i*.08,.24) for i,q in enumerate((523,659,784,1047))]
[poe(tom(330,300,.2,4),dep(q,S12),.18) for q in('tontura','vômito','xixi')]; poe(tom(620,620,.3,4),PA,.2)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.16
with wave.open('/tmp/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
