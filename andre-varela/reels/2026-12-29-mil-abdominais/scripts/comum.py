# Motor do vídeo: personagem em qualidade cheia (24 quadros), corpo por dentro em pixel grande (12 quadros)
from base import *; from dentro import *
def D(p,a=0): return dep(p,a)
c=lambda n,t,*a,**k:tela(clipe(n,t),*a,**k)
IMG={n:cv2.imread(R+'/arte/'+n+'.jpg')[:,:,::-1].copy() for n in('barriga','dupla')}
VM=(196,30,44); RX_=(120,60,200); VD=(40,130,70); ESC=(20,12,30)
def chip(f,s,x,y,cor,t,t0,k=9):
    if t>=t0: cola(f,texto(s,k,(255,255,255) if cor!=AMAR else ESC,cor),x,y+(-12 if t-t0<.06 else 0))
def barra(f,k,nome,y,cor):
    bloco(f,150,y,930,y+90,ESC); w=756*k; bloco(f,162,y+12,162+w,y+78,cor); bloco(f,162,y+12,162+w,y+30,tuple(min(255,q+70) for q in cor)); cola(f,texto(nome,7,(255,255,255),ESC),540,y-70)
def nitido(f): return cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),1.6),-.45,0)
AM={'f':lambda:[fibra(1,1,1,1),fibra(2),AMC],'m':lambda:[energia(1,1)],'s':lambda:[saida(1,1),saida(2,1)],'v':lambda:[vaso(1,0,1),vaso(2,0,1)],'a':lambda:[aminos(1,1,0,1,1,1),aminos(2,1,0,1,1,1),AMC]}
def quadro_de(n,ROT,PAL,TEC,extra,leg):
    n0=n; n=n//2*2; t=n/FPS; j=[i for i,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; g=ROT[j][1]; nome=g.__name__; p=PAL.get(nome,'g'); t=n0/FPS if p=='g' else t; f=g(t)
    if j and t-ROT[j][0]<.08: f=cv2.addWeighted(f,1,np.full_like(f,255),.25,0)
    f=nitido(f) if p=='g' else pixel(f,p,AM[p],270).copy(); t=n0/FPS; extra(f,nome,t); tecnico(f,t,TEC,1580); y=leg(nome,t)
    if y: legenda(f,t,y)
    return f
