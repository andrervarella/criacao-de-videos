# Põe a foto oficial do pote (site da FTW, sabor Energético) na mão do personagem, com os dedos por cima
import cv2,numpy as np,os,sys
A=os.path.dirname(os.path.abspath(__file__))+'/../arte/'
def recorta():
    p=cv2.imread('/tmp/pote.jpg')[:,195:1110]; m=np.zeros((p.shape[0]+2,p.shape[1]+2),np.uint8); q=p.copy()
    for s in((3,3),(900,3),(3,910),(900,910)): cv2.floodFill(q,m,s,(0,0,255),(6,)*3,(6,)*3,4|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    a=255-m[1:-1,1:-1]; n,l,st,_=cv2.connectedComponentsWithStats(a); k=1+st[1:,4].argmax(); a=((l==k)*255).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); a=cv2.erode(a,np.ones((5,5),np.uint8))
    p=p.astype(np.float32); d=np.zeros(a.shape,np.uint8); cv2.ellipse(d,((609-195.,766.),(432.,152.),4.),255,-1); d=cv2.GaussianBlur(d,(0,0),2)[:,:,None]/255.; p=p*(1-d*.86); return np.dstack([p.astype(np.uint8),a])
def mao(c):   # máscara da pele (dedos) dentro do recorte
    h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); m=((h[:,:,0]<18)&(h[:,:,1]>75)&(h[:,:,2]>95)).astype(np.uint8)*255; m[:400]=0; m[:,:285]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[i for i in range(1,n) if st[i,4]>900]).astype(np.uint8)*255; return cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
def aplica(f,esc=.74,ang=-7.,cx=345.,cy=368.):
    X,Y=600,1300; c=f[Y:,X:].copy(); o=recorta(); a=o[:,:,3]; ys,xs=np.where(a>0); M=cv2.getRotationMatrix2D(((xs.min()+xs.max())/2,(ys.min()+ys.max())/2),ang,esc); M[0,2]+=cx-(xs.min()+xs.max())/2; M[1,2]+=cy-(ys.min()+ys.max())/2
    w=cv2.warpAffine(o,M,(c.shape[1],c.shape[0]),flags=cv2.INTER_AREA); al=(w[:,:,3]>127).astype(np.uint8)*255; H=mao(c)
    g=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); velho=np.zeros(al.shape,np.uint8); cv2.fillPoly(velho,[np.int32([(300,88),(345,84),(552,170),(552,490),(300,665),(95,560),(92,500),(205,190),(290,150)])],255); r=cv2.inpaint(c,cv2.dilate(cv2.bitwise_and(velho,255-H),np.ones((7,7),np.uint8)),7,cv2.INPAINT_TELEA)
    bor=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); r[bor>0]=(14,12,16); r[al>0]=w[:,:,:3][al>0]; r[H>0]=c[H>0]; f=f.copy(); f[Y:,X:]=r; return f
if __name__=='__main__':
    f=aplica(cv2.imread(A+'homem.jpg')); cv2.imwrite(A+'homem-pote.jpg',f,[1,95]); cv2.imwrite('/tmp/hp.png',np.hstack([f[1200:,500:],cv2.resize(f,(477,848),interpolation=cv2.INTER_AREA)]))
