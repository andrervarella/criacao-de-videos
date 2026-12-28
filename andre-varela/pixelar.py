# Pixel de verdade: grade única na tela toda + paleta curta fixa. Serve para imagem e para cada quadro de vídeo.
import cv2,numpy as np
def paleta(im,w,n=40):
    p=cv2.cvtColor(cv2.resize(im,(w,w*im.shape[0]//im.shape[1]),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32); cv2.setRNGSeed(3)
    return cv2.kmeans(p,n,None,(3,40,.5),2,cv2.KMEANS_PP_CENTERS)[2]
def pixelar(im,w,pal,saida=(1080,1920)):
    h=w*16//9; k=max(3,int(im.shape[1]/w*.9)|1)
    a=cv2.resize(cv2.bilateralFilter(im,7,40,5),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)
    e=cv2.resize(cv2.erode(im,np.ones((k,k),np.uint8)),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)   # segura o contorno escuro
    m=np.clip((70-e.max(2,keepdims=True))/45,0,1)*.75; q=cv2.cvtColor((a*(1-m)+e*m).astype(np.uint8),cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32)
    d=((q[:,None]-pal[None])**2).sum(2).argmin(1); s=cv2.cvtColor(pal[d].reshape(h,w,3).round().astype(np.uint8),cv2.COLOR_LAB2BGR)
    return cv2.resize(s,saida,interpolation=cv2.INTER_NEAREST)

_lut={}
def rapido(im,w,pal,saida=(1080,1920)):   # mesma ideia, para vídeo: tabela de cor pronta (32 níveis por canal)
    k=pal.tobytes()
    if k not in _lut:
        g=np.arange(32)*8+4; G=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1).reshape(-1,1,3).astype(np.uint8); L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32)
        d=((L[:,None]-pal[None])**2).sum(2).argmin(1); _lut[k]=cv2.cvtColor(pal[d].reshape(-1,1,3).round().astype(np.uint8),cv2.COLOR_LAB2BGR).reshape(32,32,32,3)
    h=w*16//9; a=cv2.resize(im,(w*3,h*3),interpolation=cv2.INTER_AREA); e=cv2.resize(cv2.erode(a,np.ones((3,3),np.uint8)),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)
    m=np.clip((70-e.max(2,keepdims=True))/45,0,1)*.75; q=(a*(1-m)+e*m).astype(np.uint8)>>3
    return cv2.resize(_lut[k][q[:,:,0],q[:,:,1],q[:,:,2]],saida,interpolation=cv2.INTER_NEAREST)
