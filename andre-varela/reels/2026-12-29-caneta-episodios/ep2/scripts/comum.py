# Motor comum dos dois episódios da caneta: cenas da mulher, etiquetas e montagem do quadro
from base import *; from dentro import *
def D(p,a=0): return dep(p,a)
c=lambda n,t,*a,**k:tela(clipe(n,t),*a,**k)
ANT=cv2.imread(R+'/arte/antes.jpg')[:,:,::-1].copy()
vai=lambda u:.5+.78*(1-abs((u/.8)%2-1))   # sobe e desce sem o halter sair da tela
VM=(196,30,44); RX_=(120,60,200); VD=(40,130,70); ESC=(20,12,30)
def chip(f,s,x,y,cor,t,t0,k=9):
    if t>=t0: cola(f,texto(s,k,(255,255,255) if cor!=AMAR else ESC,cor),x,y+(-12 if t-t0<.06 else 0))
def forca(f,k,t,nome='FORÇA',y=1590,cor=None):
    v=(70,210,120) if k>.5 else (240,60,50); v=cor or v; bloco(f,150,y,930,y+90,ESC); w=756*k; bloco(f,162,y+12,162+w,y+78,v); bloco(f,162,y+12,162+w,y+30,tuple(min(255,q+70) for q in v)); cola(f,texto(nome,7,(255,255,255),ESC),540,y-80)
def nitido(f): return cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),1.6),-.45,0)
AM={'a':lambda:[sozinha(1,1),despensa(1,1),dez(1,1),AMC],'v':lambda:[vaso(1,1,1),AMC],'r':lambda:[receptor(1,1,0),receptor(1,1,1.2),AMC],'i':lambda:[intestino(1,1),pulmao(1,1),estomago(1),AMC],'c':lambda:[cabeca(1,0),cabeca(1,1)],'m':lambda:[energia(1,1)],'f':lambda:[fibra(1),fibra(1,.73),aminos(1,1,0,1,1,1),AMC],'o':lambda:[osso(1,1),osso(1,1,1),osso_bem(1,.5)],'w':lambda:[agua(1)]}
DOIS=(300,800)
def quadro_de(n,ROT,PAL,TEC,extra,leg,ybaixo=()):   # letra 'g' = mulher, em qualidade cheia e 24 quadros; as outras = corpo por dentro, em pixel grande e 12 quadros
    n0=n; n=n//2*2; t=n/FPS; j=[i for i,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; g=ROT[j][1]; nome=g.__name__; p=PAL.get(nome,'g'); t=n0/FPS if p=='g' else t; f=g(t)
    if j and t-ROT[j][0]<.08: f=cv2.addWeighted(f,1,np.full_like(f,255),.25,0)
    f=nitido(f) if p=='g' else pixel(f,p,AM[p]).copy(); t=n0/FPS; extra(f,nome,t); tecnico(f,t,TEC,1640 if nome in ybaixo else 1560); y=leg(nome,t)
    if y: legenda(f,t,y)
    return f
