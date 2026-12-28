# Raio-X da perna e fibra, animados por código para a fisiologia sair certa
from base import *
le=lambda n:cv2.resize(cv2.imread(R+'/arte/'+n)[:,:,::-1],(1080,1920),interpolation=cv2.INTER_AREA).copy()
RX,MU=le('raio-x-perna.jpg'),le('fibra-muro.jpg'); E=1080/1152
q=RX.astype(int); MM=((q[:,:,0]>120)&(q[:,:,1]<115)&(q[:,:,2]<90)); MM[1000:]=False
def perna(t,brilho=0.,z=1.,cx=.5,cy=.5):
    f=RX.copy(); v=brilho*(.65+.35*np.sin(t*18)); f[MM]=np.clip(f[MM]*(1+.25*v)+np.array([40,45,15])*v,0,255).astype(np.uint8); return tela(f,z,cx,cy)
CAM=np.array([(860,640),(640,480),(420,340),(215,235),(250,120),(290,-60)])*E
def lactato(f,t,quanto,seed=3):   # bolinhas laranja saindo do músculo e indo embora
    r=np.random.default_rng(seed); L=np.r_[0,np.cumsum(np.hypot(*np.diff(CAM,axis=0).T))]
    for i in range(26):
        if i/26>quanto: continue
        p=((t*.22+r.random())%1)*L[-1]; j=r.normal(0,1,2)*np.array([20,34]); k=min(1,(L[-1]-p)/500); x=np.interp(p,L,CAM[:,0])+j[0]*k; y=np.interp(p,L,CAM[:,1])+j[1]*k
        bloco(f,x-15,y-15,x+15,y+15,(90,30,10)); bloco(f,x-9,y-9,x+9,y+9,(255,170,40)); bloco(f,x-9,y-9,x-3,y-3,(255,240,190))
BX=[int(v*E) for v in(66,155,247,336,425,516,603,688,773,855,936,1016,1100)]
def fibra(t,estica,sai):   # estica 0..1: a fibra é puxada; sai 0..1: três pecinhas saem do lugar
    f=MU.copy(); y0,y1=int(958*E),int(1402*E); base=MU[y0:y1].copy(); f[y0:y1,BX[3]:BX[9]]=(70,6,24)
    for i,(a,b) in enumerate(zip(BX[3:9],BX[4:10])):
        d=[0,60,-54,84,-36,0][i]*back(sai) if sai>0 else 0; g=[0,5,-7,8,-4,0][i]*sai; q=base[:,a:b]; h,w=q.shape[:2]; m=cv2.getRotationMatrix2D((w/2,h/2),g,1-.08*sai*(i in(1,2,3,4))); m[1,2]+=d
        al=np.full((h,w),255,np.uint8); q2=cv2.warpAffine(q,m,(w,h),borderValue=(0,0,0)); al=cv2.warpAffine(al,m,(w,h)); s=f[y0:y1,a:b]; s[al>200]=q2[al>200]
    X=(np.arange(1080)-540)/(1+.10*estica)+540; YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32); m=np.clip(1-np.abs(YY-1130)/520,0,1)**.3; mx=XX*(1-m)+X[None,:].astype(np.float32)*m; my=YY+(YY-1130)*.07*estica*m
    sh=np.sin(t*40)*4*estica; return cv2.remap(f,(mx+sh).astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
