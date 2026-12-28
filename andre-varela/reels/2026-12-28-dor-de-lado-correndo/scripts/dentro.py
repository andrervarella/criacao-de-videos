# Barriga por dentro e as duas camadas, animadas por código para a fisiologia sair certa
from base import *
le=lambda n:cv2.resize(cv2.imread(R+'/arte/'+n)[:,:,::-1],(1080,1920),interpolation=cv2.INTER_AREA).copy()
TO,ME,INC=le('torso.jpg'),le('membrana.jpg'),le('inclina-ftw.jpg'); K=1.875; YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32)
BAR=(np.array([(290,424),(345,432),(400,456),(440,520),(461,600),(465,690),(457,780),(410,850),(345,890),(288,912),(230,890),(165,850),(122,780),(114,690),(117,600),(138,512),(180,452),(235,430)])*K).astype(np.int32)
_m=np.zeros((1920,1080),np.uint8); cv2.fillPoly(_m,[BAR],255); MB=cv2.GaussianBlur(cv2.erode(_m,np.ones((31,31),np.uint8)),(0,0),16).astype(np.float32)/255
def luz(f,x,y,r,cor,a):
    x0,x1,y0,y1=max(0,int(x-r*2)),min(1080,int(x+r*2)),max(0,int(y-r*2)),min(1920,int(y+r*2))
    if x1<=x0 or y1<=y0: return
    d=np.exp(-((XX[y0:y1,x0:x1]-x)**2+(YY[y0:y1,x0:x1]-y)**2)/(r*r))[:,:,None]*a; q=f[y0:y1,x0:x1]; q[:]=np.clip(q*(1-d*.5)+d*np.array(cor),0,255).astype(np.uint8)
def torso(t,pulo=0.,cheio=0.):   # pulo: os órgãos sobem e descem a cada passada; cheio: o estômago cresce
    if pulo<=0 and cheio<=0: return TO.copy()
    s=np.sin(t*2*np.pi*2.6); mx=XX-MB*np.sin(t*2*np.pi*1.3)*10*pulo; my=YY-MB*s*26*pulo
    if cheio>0:
        cx,cy=372*K,(508+s*10*pulo)*K; g=np.exp(-(((XX-cx)/210)**2+((YY-cy)/190)**2))*.42*cheio*MB; mx=mx-(XX-cx)*g; my=my-(YY-cy)*g
    return cv2.remap(TO,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def forro(f,k,cor=(255,226,90)):   # acende a pele que forra a barriga
    P=np.vstack([BAR,BAR[:1]]).astype(float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for p in np.arange(0,L[-1]*k,9): x,y=np.interp(p,L,P[:,0]),np.interp(p,L,P[:,1]); bloco(f,x-12,y-12,x+12,y+12,cor)
NV=[(x*K,y*K) for x,y in((23,373),(54,345),(106,408),(95,380),(167,382),(244,393),(307,410),(416,400),(512,387),(562,380))]; B1,B2=468*K,565*K
def camadas(t,desliza=0.,aperta=0.,calor=0.):   # em cima a pele da barriga, no meio o líquido, embaixo a capa do órgão
    g=70*aperta; d=np.sin(t*2*np.pi*1.3)*70*desliza; a,b=B1+g,B2-g; my=np.where(YY<a,YY-g,np.where(YY>b,YY+g,B1+(YY-a)*(B2-B1)/(b-a))); w=np.clip((YY-a)/(b-a),0,1); mx=XX+d*(2*w-1)
    f=cv2.remap(ME,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if calor>0:
        m=(np.exp(-((YY-a)/110)**2)*calor*(.55+.2*np.sin(t*16)))[:,:,None]; f=np.clip(f*(1-m*.6)+m*np.array((255,40,30)),0,255).astype(np.uint8)
        for i,(x,y) in enumerate(NV): luz(f,x+d,y+g,46,(255,235,90),calor*(.65+.35*np.sin(t*15+i)))
    return f
def nervos(f,t,a,g=0):
    for i,(x,y) in enumerate(NV): luz(f,x,y+g,40,(255,240,130),a*(.6+.4*np.sin(t*9+i)))
FR=np.array([(205,428),(250,392),(262,300),(262,190),(258,110),(262,66)])*K; OMB=np.array([(262,66),(215,92),(150,112),(92,132),(52,176)])*K
def trilha(f,P,k,cor,passo=9,r=6):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for p in np.arange(0,L[-1]*k,passo): x,y=np.interp(p,L,P[:,0]),np.interp(p,L,P[:,1]); bloco(f,x-r-6,y-r-6,x+r+6,y+r+6,(40,24,10)); 
    for p in np.arange(0,L[-1]*k,passo): x,y=np.interp(p,L,P[:,0]),np.interp(p,L,P[:,1]); bloco(f,x-r,y-r,x+r,y+r,cor)
def pulso(f,P,p):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; luz(f,np.interp(p*L[-1],L,P[:,0]),np.interp(p*L[-1],L,P[:,1]),46,(255,250,170),1.)
def alvo(f,x,y,t):   # lugar da dor: quadradinho vermelho com anel pulsando
    r=30+int((t*2.4%1)*9)*6
    for a in np.arange(0,6.283,.16): bloco(f,x+np.cos(a)*r-6,y+np.sin(a)*r-6,x+np.cos(a)*r+6,y+np.sin(a)*r+6,(235,30,36))
    bloco(f,x-18,y-18,x+18,y+18,(255,240,120)); bloco(f,x-12,y-12,x+12,y+12,(235,30,36))
def faisca(f,t,a):   # irritação no encontro das duas camadas
    r=np.random.default_rng(int(t*12)); y0=(B1+B2)/2
    for i in range(int(26*a)):
        x=r.integers(20,1060); h=int(r.integers(3,13)); 
        for j in range(h): s=1 if i%2 else -1; bloco(f,x+(j%2)*12,y0+s*j*9,x+(j%2)*12+12,y0+s*j*9+12,((255,240,120),(255,120,30),(235,30,36))[min(2,j//3)])
AMO=np.zeros((1920,1080,3),np.uint8); AMO[:640]=(235,30,36); AMO[640:1280]=(255,214,60); AMO[1280:]=(255,120,30)
