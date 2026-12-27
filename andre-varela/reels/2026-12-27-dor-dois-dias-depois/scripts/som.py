# efeitos sintetizados + trilha + narração
import numpy as np,subprocess,json,os,wave
from cena import T,PASSO
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','audio'); SR=48000; n=int(T*SR); fx=np.zeros(n); rg=np.random.default_rng(7)
def le(f,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def poe(x,t,g=1.):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,n-i)]; fx[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*SR))/SR
def tom(f0,f1,d,q=6,sq=0): t=tt(d); p=2*np.pi*np.cumsum(np.geomspace(f0,f1,len(t)))/SR; w=np.sin(p); w=np.sign(w)*.5+w*.5 if sq else w; return w*np.exp(-q*t/d)*np.minimum(1,t*300)
def ruido(d,q=6,s=8): x=np.convolve(rg.standard_normal(int(d*SR)),np.ones(s)/s,'same'); return x*np.exp(-q*tt(d)/d)*np.minimum(1,tt(d)*300)
def sopro(d): x=np.convolve(rg.standard_normal(int(d*SR)),np.ones(24)/24,'same'); return x*np.sin(np.pi*tt(d)/d)**2
def passos(a,b,base):   # batida do pé em cada degrau
    k=np.ceil((a-base)/PASSO+.72)
    for j in range(-3,60):
        t=base+(j+.0-.72+.72)*PASSO-0  # batida em u inteiro + .72 -> t=(j)*PASSO
        if a-.02<=t<b: poe(tom(150,48,.22),t,.8); poe(ruido(.09),t,.7); poe(tom(520,300,.16,5,1),t+.05,.16)
passos(0,3.95,0); passos(29.9,31.18,29.9); passos(38.8,T,T)
for t in(.88,1.95,5.42,5.84): poe(tom(500,980,.09,4),t,.35)
for q in range(8): poe(tom(260,180,.07,4,1),6.2+q*.19,.18)
for q in range(8): poe(tom(1500,1400,.03,5),6.0+q*.21,.22)
poe(tom(1250,1240,.5,5),7.72,.4)
poe(tom(880,1320,.12,4),8.45,.35); poe(sopro(1.1),8.95,2.4); poe(tom(70,45,.7,4),9.8,.6)
x=tom(80,150,3.4,.6,1); poe(x*(1+.5*np.sin(2*np.pi*11*tt(3.4))),10.7,.10)
for t in(17.2,17.45,17.7): poe(ruido(.12,7,3),t,.9); poe(tom(900,300,.1,5,1),t,.18)
for q in range(2): poe(tom(150,95,.7,1.5)*np.sin(np.pi*tt(.7)/.7),19.4+q*1.15,.28)
for t in(21.9,23.4,24.9): poe(tom(700,1050,.1,4),t,.35)
for q in range(20): poe(tom(500+(q*137)%500,1100,.05,4),22+q*.17,.13)
z=tom(620,560,1.0,1.2,1)*(1+np.sin(2*np.pi*28*tt(1.0))); poe(z,25.67,.20); poe(ruido(.35,5,3),25.67,.8); poe(tom(110,40,.5),25.67,.8)
poe(tom(240,900,1.6,1),27.5,.13); poe(tom(900,220,1.7,1.2),31.3,.13); poe(tom(300,520,1.0,1.5),34,.12)
poe(sopro(.3),36.7,1.8); poe(ruido(.16,6,3),37.14,.9); poe(ruido(.16,6,3),37.29,.9)
for i,q in enumerate((660,880,1320)): poe(tom(q,q,.35,5),38.15+i*.06,.25)
for t in(3.95,14.6,26.86,36.05): poe(sopro(.28),t-.14,1.6)
fx/=max(1,abs(fx).max()); 
voz=le(A+'/narracao-voz-andre.mp3'); voz=np.pad(voz,(0,max(0,n-len(voz))))[:n]
mus=le(A+'/musica.mp3',f'atempo={38.04/T:.5f}'); mus=np.pad(mus,(0,max(0,n-len(mus))))[:n]
rms=lambda x:np.sqrt(np.mean(x[abs(x)>1e-3]**2)); env=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); duck=1-.35*np.clip(env/.05,0,1)
voz*=.13/rms(voz); mus*=.030/rms(mus); mix=voz+mus*duck+fx*.17
def salva(x,f):
    with wave.open(f,'wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
salva(mix,'/tmp/mix.wav')
