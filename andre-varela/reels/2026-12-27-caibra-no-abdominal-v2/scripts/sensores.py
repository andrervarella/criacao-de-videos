# Sensores por código (a cena gerada mostrava o freio mandando sinal com o tendão frouxo, o que ensina errado)
from base import *
I=cv2.imread(R+'/arte/sensores-1152x2048.jpg')[:,:,::-1]; I=cv2.resize(I[::1],(1080,1920),interpolation=cv2.INTER_AREA).copy(); E=1080/1152
AM=[(0,410),(40,434),(120,444),(200,448),(280,434),(360,408),(440,378),(520,368),(600,390),(680,436),(760,448),(800,432),(850,405)]
AZ=[(0,962),(80,971),(160,985),(240,999),(320,1003),(400,988),(480,958),(560,918),(640,909),(720,930),(800,944),(850,935)]
XX,YY=np.meshgrid(np.arange(1080,dtype=np.float32),np.arange(1920,dtype=np.float32)); CA,CB=(405*E,935*E),(925*E,940*E)
def brilho(f,x,y,r,cor,a):
    x0,x1,y0,y1=max(0,int(x-r*2)),min(1080,int(x+r*2)),max(0,int(y-r*2)),min(1920,int(y+r*2)); d=np.exp(-((XX[y0:y1,x0:x1]-x)**2+(YY[y0:y1,x0:x1]-y)**2)/(r*r))[:,:,None]*a
    if d.size: q=f[y0:y1,x0:x1]; q[:]=np.clip(q*(1-d*.55)+d*np.array(cor),0,255).astype(np.uint8)
def sinal(f,P,k,cor):   # k: 0 no sensor, 1 no topo
    y=850*(1-k); x=np.interp(y,[p[0] for p in P],[p[1] for p in P]); brilho(f,x*E,y*E,34,cor,1.)
def sensores(t,puxa,am,az,na,nb,z=1.,cx=.5):   # puxa -1 frouxo, +1 esticado; am/az brilho; na/nb fase dos sinais (lista)
    yy=(YY-1000)/1000; lado=1/(1+np.exp(-(XX-690)/60)); X=XX-lado*0+(-puxa*34)*np.clip((XX-200)/880,0,1); mola=max(0,-puxa)
    Y=YY+lado*mola*26*np.sin(XX/46+t*5)*np.clip((YY-520)/160,0,1)*np.clip((1560-YY)/160,0,1)+(1-lado)*yy*70*mola*np.clip((YY-520)/160,0,1)*(-1)
    f=cv2.remap(I,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if az<.3:   # freio apagado
        x,y=CB; r=np.exp(-((XX-x)**2+(YY-y)**2)/(150**2))[:,:,None]*(1-az/.3)*.55; f=(f*(1-r)).astype(np.uint8)
    brilho(f,*CA,105,(255,226,60),am); brilho(f,*CB,120,(70,200,255),az)
    for k in na: sinal(f,AM,k,(255,240,120))
    for k in nb: sinal(f,AZ,k,(140,230,255))
    return f
