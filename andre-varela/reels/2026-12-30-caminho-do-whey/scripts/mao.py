# Apaga a terceira mão da loira (a que ficava no balcão, à esquerda do pote). Rodar uma vez, depois do rotulo.py.
# Conserta arte/loira-pote.jpg (capa) e gera arte/loira-mao.png (remendo com transparência para o clipe, onde a mão fica 13 pontos mais baixa)
import cv2,numpy as np,os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','arte/')
def apaga(f,Y,L=None):   # L = quadros do clipe, para a máscara cobrir a mão em todos eles
    o=f.copy(); B=Y+590; s=np.zeros((270,512),np.uint8)
    for q in (L or [f]):
        r=q[Y+400:Y+670,100:612].astype(int); s|=((r[:,:,2]-r[:,:,0]>45)&(r[:,:,2]>95)).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))); k=1+st[1:,4].argmax()
    m=np.zeros(f.shape[:2],np.uint8); m[Y+400:Y+670,100:612]=(l==k)*255; m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(33,33))); m[:,609:]=0
    y,x=np.mgrid[0:f.shape[0],0:f.shape[1]].astype(np.float32)
    dx=95*np.clip((450-x)/150,0,1)-150*np.clip((x-430)/175,0,1); calca=cv2.remap(o,x+dx,Y+372+(y-Y-410)*.58,cv2.INTER_NEAREST)
    sy=Y+663+np.clip(Y+663-y,0,99)*.5; tampo=cv2.remap(o,x,sy.astype(np.float32),cv2.INTER_NEAREST)
    novo=np.where((y<B)[:,:,None],calca,tampo); novo[B-5:B+3,146:612]=(12,8,8)
    return novo,cv2.GaussianBlur(m,(0,0),2)
f=cv2.imread(A+'loira-pote.jpg'); n,m=apaga(f,1228); a=m[:,:,None]/255.; cv2.imwrite(A+'loira-pote.jpg',(f*(1-a)+n*a).astype(np.uint8),[1,95])
c=cv2.VideoCapture(A+'../clipes/loira.mp4'); L=[]
while True:
    ok,q=c.read()
    if not ok: break
    L.append(cv2.resize(q,(1152,2048),interpolation=cv2.INTER_CUBIC))
n,m=apaga(np.median(np.stack(L[::9]),0).astype(np.uint8),1241,L[::6]); cv2.imwrite(A+'loira-mao.png',np.dstack([n,m]))
