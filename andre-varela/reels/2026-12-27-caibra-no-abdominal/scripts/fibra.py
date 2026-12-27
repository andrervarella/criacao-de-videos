# Fibra por código: peças recortadas da imagem, com os fios finos deslizando ENTRE os grossos (a imagem gerada errava isso)
import cv2,numpy as np
from base import *
A=cv2.imread(R+'/arte/fibra-1152x2048.jpg')[:,:,::-1].copy()
def peca(x0,x1,y0,y1,lim):
    p=A[y0:y1,x0:x1]; m=(p.max(2)>lim).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5),np.uint8))
    return np.dstack([p,cv2.GaussianBlur(m*255,(3,3),0)])
def ouro():
    p=A[728:898,226:922]; q=p.astype(int); m=((q[:,:,0]>105)&(q[:,:,1]>55)&(q[:,:,0]-q[:,:,2]>55)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m)
    for i in range(1,n):
        if s[i,4]>500: k|=(l==i).astype(np.uint8)
    k[:,:8]=0; k[:,-8:]=0; return np.dstack([p,cv2.GaussianBlur(cv2.dilate(k,np.ones((5,5),np.uint8))*255,(3,3),0)])
OURO=ouro(); _f=A[1121:1165,92:292]; m=np.zeros(_f.shape[:2],np.uint8); m[4:-4]=255; FIO=np.dstack([_f,m]); FIO=np.hstack([FIO,FIO[:,::-1],FIO,FIO[:,::-1]])
def disco():
    p=A[560:1500,0:92]; q=p.astype(int); m=((q[:,:,2]>105)&(q[:,:,0]>62)&(q[:,:,2]-q[:,:,1]>45)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    return np.dstack([p,cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8))*255,(3,3),0)])
ZE=disco(); FD=cv2.GaussianBlur(cv2.resize(np.vstack([A[:540],A[1540:]]),(W,H)),(0,0),40)
Y=lambda y:(y-1024)*1.12+960
def fibra(t,k,brilho=0.,treme=0.):   # k: 0 solta, 1 travada
    f=cv2.convertScaleAbs(FD,alpha=.9); f=f.copy(); j=np.sin(t*70)*5*treme; e=1.0; za=70+92*k+j; zb=W-za
    for y in(700,922,1143,1364):
        yy=Y(y)
        for lado in(0,1):
            q=FIO[:,:330] if not lado else FIO[:,:330][:,::-1]; z=za if not lado else zb; s=1 if not lado else -1
            cola(f,q,z+s*(20+165),yy); 
            for g in(0,1): cola(f,q[:,::-1],z-s*(20+165+g*330),yy)   # fibra vizinha
    for i,y in enumerate((811,1032.5,1253.5)):
        cola(f,OURO,540,Y(y)); 
        for h,x in enumerate((292,350,424,656,730,788)):      # cabeças puxando
            p=(np.sin(t*(13 if treme else 9)+h*1.7+i*2.1)+1)/2*brilho
            if p>.35:
                for yo in(-72,72): c=(int(x),int(Y(y)+yo*.86)); ov=f[c[1]-34:c[1]+34,c[0]-34:c[0]+34]; g=np.exp(-(np.add.outer(np.arange(-34,34)**2,np.arange(-34,34)**2))/210.)[:,:,None]; ov[:]=np.clip(ov+g*np.array((255,215,120))*p,0,255).astype(np.uint8)
    for x,s in((za,ZE),(zb,ZE[:,::-1])): cola(f,cv2.resize(s,(92,1060)),x-16 if s is ZE else x+16,960)
    if treme: v=.10*treme*(1+np.sin(t*22)); f=cv2.addWeighted(f,1,np.full_like(f,(255,40,20)),v,0)
    return f
