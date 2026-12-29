# Motor do vídeo: personagem em qualidade cheia (24 quadros), corpo por dentro em pixel grande (12 quadros)
from base import *; from dentro import *
def D(p,a=0): return dep(p,a)
c=lambda n,t,*a,**k:tela(clipe(n,t),*a,**k)
IMG={n:cv2.imread(R+'/arte/'+n+'.jpg')[:,:,::-1].copy() for n in('treinado','parado','praia','rosca')}
VM=(196,30,44); RX_=(120,60,200); VD=(40,130,70); ESC=(20,12,30)
def chip(f,s,x,y,cor,t,t0,k=9):
    if t>=t0: cola(f,texto(s,k,(255,255,255) if cor!=AMAR else ESC,cor),x,y+(-12 if t-t0<.06 else 0))
def barra(f,k,nome,y,cor):
    bloco(f,150,y,930,y+90,ESC); w=756*k; bloco(f,162,y+12,162+w,y+78,cor); bloco(f,162,y+12,162+w,y+30,tuple(min(255,q+70) for q in cor)); cola(f,texto(nome,7,(255,255,255),ESC),540,y-70)
def nitido(f): return cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),1.6),-.45,0)
_y,_x=np.mgrid[0:2048,0:1152].astype(np.float32)
def palito(img,k,bamba=0.):   # afina as duas pernas da arte; k: 0 normal, 1 palito
    y=_y; m=np.clip((y-1262)/36,0,1)*np.clip((1712-y)/60,0,1); m=m*m*(3-2*m); s=1-.60*k*m; mx=_x.copy(); h,Hh=94.,148.
    for ce in(np.interp(y[:,0],(1262,1480,1700),(450,428,421)),np.interp(y[:,0],(1262,1480,1700),(733,745,751))):
        ce=ce[:,None].astype(np.float32); d=_x-ce-bamba*m*np.sin(np.pi*np.clip((y-1262)/450,0,1)); a=np.abs(d); hs=h*s
        novo=np.where(a<hs,a/s,h+(a-hs)*(Hh-h)/np.maximum(1,Hh-hs)); q=(a<Hh)&(m>0); mx=np.where(q,ce+np.sign(d)*novo,mx)
    return cv2.remap(img,mx.astype(np.float32),_y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
AM={'r':lambda:[rec(1,1),rec(1,.3),AMC],'f':lambda:[fibra(1),fibra(1,.73),AMC],'m':lambda:[energia(1,1)],'n':lambda:[nucleos(1,1,8,1,1),nucleos(1,.73,8,1,0,0,1),AMC]}
def quadro_de(n,ROT,PAL,TEC,extra,leg):
    n0=n; n=n//2*2; t=n/FPS; j=[i for i,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; g=ROT[j][1]; nome=g.__name__; p=PAL.get(nome,'g'); t=n0/FPS if p=='g' else t; f=g(t)
    if j and t-ROT[j][0]<.08: f=cv2.addWeighted(f,1,np.full_like(f,255),.25,0)
    f=nitido(f) if p=='g' else pixel(f,p,AM[p]).copy(); t=n0/FPS; extra(f,nome,t); tecnico(f,t,TEC,1580); y=leg(nome,t)
    if y: legenda(f,t,y)
    return f
