# Recoloca a logo FTW inteira nos quadros em que o braço a cobria. Uso: python3 logo_coca.py (roda uma vez, sobre os originais)
import cv2,numpy as np,os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','arte')
F=[cv2.imread(f'{A}/coca{i:02d}.png',-1) for i in range(21)]
def claro(a,x0=126,x1=164,y0=92,y1=113):
    m=np.zeros(a.shape[:2],bool); s=a[y0:y1,x0:x1,:3].astype(int); b,g,r=s[...,0],s[...,1],s[...,2]
    m[y0:y1,x0:x1]=((s.min(2)>95)&(s.max(2)-s.min(2)<70))|((r>120)&(g<75)&(b<75)); return m
L=cv2.imread(f'{A}/copo.png',-1); ml=claro(L); ys,xs=np.where(ml); print('logo',xs.min(),xs.max(),ys.min(),ys.max())
bx=slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1); lo,lm=L[bx],ml[bx]; h,w=lm.shape
Y0,Y1,X0,X1=93,110,131,152
for i,a in enumerate(F):
    if i<1: continue
    o=a.copy(); cor=a[100,128,:3].copy(); r=o[Y0:Y1,X0:X1]
    c=r[...,:3].astype(int); r[(c.min(2)>70)&(c[...,2]-c[...,0]<95)]=(*cor,255)       # branco da logo antiga
    n,lb,st,_=cv2.connectedComponentsWithStats((o[...,:3].max(2)>62).astype(np.uint8)*(o[...,3]>0),connectivity=4)
    k=lb[Y0:Y1,X0:X1]; r[(k>0)&(st[k,4]<60)]=(*cor,255)                                # restos soltos
    x,y=122,112; q=o[y:y+h,x:x+w]; q[lm]=lo[lm]; F[i]=o
    if __import__('sys').argv[1:]==['grava']: cv2.imwrite(f'{A}/coca{i:02d}.png',o)
v=[cv2.resize(np.where(f[60:150,70:190,3:]>0,f[60:150,70:190,:3],90).astype(np.uint8),(480,360),interpolation=0) for f in F[1:21:2]+F[2:6:2]]
cv2.imwrite('/tmp/c.png',np.vstack([np.hstack(v[k:k+4]) for k in (0,4,8)]))
