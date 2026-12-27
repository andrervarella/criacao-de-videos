# som dos clipes (grito, água, coração) + efeitos por código + trilha + narração
import numpy as np,subprocess,wave; from cena import *
A=R+'/audio'; SR=48000; n=int(T*SR); fx=np.zeros(n); rg=np.random.default_rng(7); tt=lambda d:np.arange(int(d*SR))/SR
def le(f,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def poe(x,t,g=1.): i=max(0,int(t*SR)); x=x[:max(0,n-i)]; fx[i:i+len(x)]+=x*g
def tom(f0,f1,d,q=6,sq=0): t=tt(d); w=np.sin(2*np.pi*np.cumsum(np.geomspace(f0,f1,len(t)))/SR); w=np.sign(w)*.5+w*.5 if sq else w; return w*np.exp(-q*t/d)*np.minimum(1,t*300)
def ruido(d,q=6,s=8): return np.convolve(rg.standard_normal(int(d*SR)),np.ones(s)/s,'same')*np.exp(-q*tt(d)/d)*np.minimum(1,tt(d)*300)
def sopro(d): return np.convolve(rg.standard_normal(int(d*SR)),np.ones(24)/24,'same')*np.sin(np.pi*tt(d)/d)**2
def nativo(v,a,b,t,g):
    x=le(f'{R}/clipes/{v}.mp4')[int(a*SR):int(b*SR)].copy(); f=int(.03*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); poe(x/abs(x).max(),t,g)
nativo('c1',C1-TR,6.5,0,.95); nativo('raiox',.05,S4-S3,S3,.30); nativo('raiox',4.7,7.8,EC-.35,.30); nativo('agua',.45,5.1,S6,.85)
poe(tom(90,38,.5),TR,1.); poe(ruido(.18),TR,.7)
zap=lambda t,g=.16: (poe(tom(900,240,.16,4,1),t,g),poe(ruido(.08,6,3),t,g*2))
for q in (S2+.2,S2+1.6,dep('contrai',S2),dep('contrai',S2+3.5)): zap(q)
[zap(S5+q*.085,.09) for q in range(int((MU-S5)/.085))]; [zap(FV+.2+q*.6,.08) for q in range(3)]
for q in (S2,S3,EC-.35,S5,MU,S6,S7,FV,MS,S8,S9): poe(sopro(.45),q-.2,1.3)
[poe(tom(420+q*70,460+q*70,.09,4,1),AC-.1+q*.09,.10) for q in range(7)]; [poe(tom(760-q*70,700-q*70,.09,4,1),FR-.1+q*.08,.10) for q in range(6)]; poe(tom(500,140,.4,4,1),FF,.13)
[poe(tom(140,60,.18),MU+.12+q*.28,.8) for q in range(4)]; poe(ruido(.14,7,3),SO,.7); poe(tom(240,90,.3,4,1),SO,.2)
[poe(tom(360+q*80,400+q*80,.09,4,1),FV+.1+q*.1,.10) for q in range(7)]; [poe(tom(q,q,.35,5),MS+.5+i*.08,.24) for i,q in enumerate((523,659,784))]
[poe(tom(330,300,.2,4,1),dep(q,S8),.18) for q in('tontura','vômito','urina')]; poe(tom(620,620,.3,4),dep('para',S8),.25)
fx/=max(1,abs(fx).max())
voz=le(A+'/'+CFG['narr']); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
m0=le(A+'/musica.mp3'); BPM=108; cp=int(int((len(m0)/SR-.1)/(240/BPM))*240/BPM*SR); cf=int(.05*SR); m0=m0[:cp+cf]; mus=np.zeros(n+cp+2*cf); g=np.ones(len(m0)); g[:cf]=np.linspace(0,1,cf); g[-cf:]=np.linspace(1,0,cf)
for q in range(0,n,cp): L=min(len(m0),len(mus)-q); mus[q:q+L]+=(m0*g)[:L]
mus=mus[:n]; rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.024/rms(mus); mix=voz+mus*duck+fx*.17
with wave.open('/tmp/mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
