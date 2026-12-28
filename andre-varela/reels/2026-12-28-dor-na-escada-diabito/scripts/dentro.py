# Raio-X da perna e fibra, animados por código para a fisiologia sair certa
from base import *
le=lambda n:cv2.resize(cv2.imread(R+'/arte/'+n)[:,:,::-1],(1080,1920),interpolation=cv2.INTER_AREA).copy()
RX,MU=le('raio-x-perna.jpg'),le('fibra.jpg'); E=1080/1152
q=RX.astype(int); MM=((q[:,:,0]>120)&(q[:,:,1]<115)&(q[:,:,2]<90)); MM[1000:]=False
def perna(t,brilho=0.,z=1.,cx=.5,cy=.5):
    f=RX.copy(); v=brilho*(.65+.35*np.sin(t*18)); f[MM]=np.clip(f[MM]*(1+.25*v)+np.array([40,45,15])*v,0,255).astype(np.uint8); return tela(f,z,cx,cy)
CAM=np.array([(860,640),(640,480),(420,340),(215,235),(250,120),(290,-60)])*E
def lactato(f,t,quanto,seed=3):   # bolinhas laranja saindo do músculo e indo embora
    r=np.random.default_rng(seed); L=np.r_[0,np.cumsum(np.hypot(*np.diff(CAM,axis=0).T))]
    for i in range(26):
        if i/26>quanto: continue
        p=((t*.22+r.random())%1)*L[-1]; j=r.normal(0,1,2)*np.array([20,34]); k=min(1,(L[-1]-p)/500); x=np.interp(p,L,CAM[:,0])+j[0]*k; y=np.interp(p,L,CAM[:,1])+j[1]*k
        bloco(f,x-15,y-15,x+15,y+15,(90,30,10)); bloco(f,x-9,y-9,x+9,y+9,(255,170,40)); bloco(f,x-9,y-9,x-3,y-3,(255,240,190))
LIN=[int(v*E) for v in(738,834,930,1026,1122,1218,1314,1414)]; ZX=567*E
OFF=np.zeros((1920,1),np.float32)
for i,o in enumerate((-78,84,-92,74,-88,92,-70)): OFF[LIN[i]:LIN[i+1]]=o
YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32); JAN=np.exp(-((XX-ZX)/175)**2); DENTRO=np.clip(1-np.abs(YY-1010)/470,0,1)**.3
PONTA=[(x*E,y*E) for x,y in((485,592),(550,615),(618,628),(690,620),(755,630),(815,630),(903,630),(960,630),(1010,618),(1070,603))]
NERVO=np.array([(700,480),(820,400),(890,350),(990,240),(1040,130),(1060,0)])*E
def luz(f,x,y,r,cor,a):
    x0,x1,y0,y1=max(0,int(x-r*2)),min(1080,int(x+r*2)),max(0,int(y-r*2)),min(1920,int(y+r*2))
    if x1<=x0 or y1<=y0: return
    d=np.exp(-((XX[y0:y1,x0:x1]-x)**2+(YY[y0:y1,x0:x1]-y)**2)/(r*r))[:,:,None]*a; q=f[y0:y1,x0:x1]; q[:]=np.clip(q*(1-d*.5)+d*np.array(cor),0,255).astype(np.uint8)
def fibra(t,estica=0.,sai=0.,novo=0.):   # sai: a linha Z do meio perde o alinhamento, miofibrila por miofibrila; novo: proteína nova acendendo na horizontal
    mx=(XX-540)/(1+.10*estica)+540+OFF*JAN*sai+np.sin(t*40)*4*estica*DENTRO; my=YY+(YY-1010)*.06*estica*DENTRO; f=cv2.remap(MU,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if sai>.05: m=(JAN*DENTRO*(YY>LIN[0])*(YY<LIN[-1])*.30*sai)[:,:,None]; f=(f*(1-m)).astype(np.uint8)
    if novo>0:
        for i in range(7):
            k=max(0,min(1,novo*2.2-i*.17)); g=k*(1-max(0,min(1,novo*2.2-i*.17-1.1)))
            for j in range(3): y=LIN[i]+18+j*26; w=int(150*k)//6*6; bloco(f,ZX-w,y,ZX+w,y+6,(255,214,96) if g>.5 else (240,130,110)) if g>.05 else None
    return f
def solta(f,t,quanto,ativa):   # substâncias saem da fibra e encostam nas pontas do nervo
    r=np.random.default_rng(5)
    for i in range(30):
        if i/30>quanto: continue
        x1,y1=PONTA[i%10]; x0=x1+r.normal(0,110); p=(t*.55+r.random())%1; x=x0+(x1-x0)*p+np.sin(t*4+i)*10*(1-p); y=700+(y1+6-700)*p
        bloco(f,x-9,y-9,x+9,y+9,(30,60,70)); bloco(f,x-6,y-6,x+6,y+6,(110,240,220))
    for i,(x,y) in enumerate(PONTA): luz(f,x,y,34,(255,70,60),ativa*(.6+.4*np.sin(t*13+i)))
def dor(f,t,v,n):   # sinal de dor subindo pelo nervo
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(NERVO,axis=0).T))]
    for i in range(n): p=((t*v+i/n)%1)*L[-1]; luz(f,np.interp(p,L,NERVO[:,0]),np.interp(p,L,NERVO[:,1]),40,(255,240,120),1.)
def pedido(f,t):   # a fibra machucada solta sinais que chamam as células
    r=np.random.default_rng(9)
    for i in range(28):
        a=r.random()*6.283; p=(t*.5+r.random())%1; x,y=ZX+np.cos(a)*560*p,1010+np.sin(a)*560*p*.8; bloco(f,x-9,y-9,x+9,y+9,(60,30,10)); bloco(f,x-6,y-6,x+6,y+6,(255,226,120))
