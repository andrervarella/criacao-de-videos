# Dá vida a uma imagem parada: cada bichinho balança e respira no próprio lugar, sem recorte nem buraco no fundo
import cv2,numpy as np
class Viva:
    def __init__(s,arq,pts):   # pts: (cx,cy,rx,ry,vai-e-vem x,y,achatar,ritmo,fase)
        s.f=cv2.imread(arq)[:,:,::-1].copy(); h,w=s.f.shape[:2]; s.gy,s.gx=np.mgrid[0:h,0:w].astype(np.float32); s.p=[]
        for cx,cy,rx,ry,ax,ay,q,v,fa in pts:
            x0,x1,y0,y1=max(0,int(cx-rx*1.5)),min(w,int(cx+rx*1.5)),max(0,int(cy-ry*1.5)),min(h,int(cy+ry*1.5)); d=np.hypot((s.gx[y0:y1,x0:x1]-cx)/rx,(s.gy[y0:y1,x0:x1]-cy)/ry); k=np.clip((1.45-d)/.45,0,1); s.p.append((slice(y0,y1),slice(x0,x1),k*k*(3-2*k),cy,ax,ay,q,v,fa))
    def __call__(s,t,forca=1.):
        mx,my=s.gx.copy(),s.gy.copy()
        for Y,X,k,cy,ax,ay,q,v,fa in s.p:
            a=np.sin(t*v+fa); b=abs(np.sin(t*v*.5+fa)) if ay>0 else np.sin(t*v*.9+fa+1)
            mx[Y,X]-=k*ax*a*forca; my[Y,X]-=k*(-abs(ay)*b+(s.gy[Y,X]-cy)*q*np.sin(t*v+fa*1.3))*forca
        return cv2.remap(s.f,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
