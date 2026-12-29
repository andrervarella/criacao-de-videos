# Dentro do músculo: fibra, glicogênio, água, núcleos e mitocôndria (tudo por código, para a fisiologia sair certa)
from base import *
le=lambda n:cv2.resize(cv2.imread(R+'/arte/'+n)[:,:,::-1],(1080,1920),interpolation=cv2.INTER_AREA).copy()
MU=le('fibra.jpg')
YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32)
ROXO=(186,96,255); AZ=(70,150,255); VE=(70,214,120); OURO=(255,206,84)
def luz(f,x,y,r,cor,a,ry=None):
    ry=ry or r; x0,x1,y0,y1=max(0,int(x-r*2)),min(1080,int(x+r*2)),max(0,int(y-ry*2)),min(1920,int(y+ry*2))
    if x1<=x0 or y1<=y0 or a<=0: return
    d=np.exp(-((XX[y0:y1,x0:x1]-x)/r)**2-((YY[y0:y1,x0:x1]-y)/ry)**2)[:,:,None]*a; q=f[y0:y1,x0:x1]; q[:]=np.clip(q*(1-d*.6)+d*np.array(cor),0,255).astype(np.uint8)
C=lambda f,x,y,r,c:cv2.circle(f,(int(x),int(y)),max(1,int(r)),c,-1)
def gota(f,x,y,r=16): C(f,x,y,r+6,(80,34,10)); C(f,x,y,r,OURO); C(f,x-r*.3,y-r*.3,r*.35,(255,250,214))
E=1080/1152; LIN=[int(v*E) for v in(738,834,930,1026,1122,1218,1314,1414)]; NERVO=np.array([(700,480),(820,400),(890,350),(990,240),(1040,130),(1060,0)])*E
PONTA=[(x*E,y*E) for x,y in((485,592),(550,615),(618,628),(690,620),(755,630),(815,630),(903,630),(960,630),(1010,618),(1070,603))]
def fibra(t,grossa=1.,sinal=0.,novo=0.,pisca=0.):   # grossa: espessura da fibra
    c=1010; s=grossa*(1+.03*pisca*np.sin(t*20)); my=np.where(YY<590,YY+(590-c)*(1/s-1)*0+0,YY); my=c+(YY-c)/s; my=np.where(YY<c-420*s,YY+(c-420)-(c-420*s),my); my=np.where(YY>c+470*s,YY+(c+470)-(c+470*s),my)
    f=cv2.remap(MU,XX,my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); d=(c-420*s)-(c-420)
    if grossa<.98: m=((YY>c-330*s)&(YY<c+410*s))[:,:,None]*min(1,(1-grossa)*2.2); g=f.mean(2,keepdims=True)*np.array((.9,.72,.8)); f=(f*(1-m*.55)+g*m*.55).astype(np.uint8)
    if sinal>0:
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(NERVO,axis=0).T))]
        for i in range(4): p=(1-(t*1.3+i/4)%1)*L[-1]; luz(f,np.interp(p,L,NERVO[:,0]),np.interp(p,L,NERVO[:,1])+d,44,(255,240,120),1.)
        [luz(f,x,y+d,36,(255,240,120),sinal*(.6+.4*np.sin(t*13+i))) for i,(x,y) in enumerate(PONTA)]
    if novo>0:
        for i in range(7):
            k=max(0,min(1,novo*2-i*.14)); y=c+(LIN[i]+44-c)*s; w=int(540*k)//6*6
            if k>0: [bloco(f,540-w,y+j*26,540+w,y+j*26+6,(255,226,120)) for j in range(2)]
    return f
MIT=[(250,860),(620,1060),(900,840),(330,1230),(860,1270)]
def energia(t,p):   # a gordura entra na mitocôndria do músculo e vira energia; sai gás carbônico
    f=(MU*.8).astype(np.uint8); r=np.random.default_rng(6)
    for i,(x,y) in enumerate(MIT):
        luz(f,x,y,150,(255,170,60),.5*p+.2*np.sin(t*10+i),90); w=1+.04*np.sin(t*12+i)
        for a,b,c in((250,130,(50,12,30)),(228,108,(236,112,40)),(196,80,(255,176,84))): cv2.ellipse(f,((float(x),float(y)),(a*w,b*w),-8.),c,-1)
        for j in range(5): X=x-72+j*36; bloco(f,X-6,y-34+(j%2)*14,X+6,y+26+(j%2)*14,(196,70,30))
    for i in range(24):
        x,y=MIT[i%5]; q=(t*.9+r.random())%1; x0,y0=r.uniform(0,1080),1680
        if i<12: gota(f,x0+(x-x0)*q,y0+(y-y0)*q,14)
        else: a=r.random()*6.28; d=70+q*190; X,Y=x+np.cos(a)*d,y+np.sin(a)*d*.7; bloco(f,X-9,Y-3,X+9,Y+3,(255,250,170)); bloco(f,X-3,Y-9,X+3,Y+9,(255,250,170))
    return f
AMC=np.zeros((1920,1080,3),np.uint8); [AMC.__setitem__(slice(i*213,(i+1)*213),k) for i,k in enumerate((ROXO,AZ,(226,176,255),OURO,(255,250,214),(108,52,160),(90,30,130),(196,234,255),(255,255,255),(20,12,30)))]
YF=1010
ry=lambda y,s:YF+(y-YF)*s                       # onde um ponto da fibra vai parar quando ela afina
def rec(t,k):                                   # recheio: grãos de glicogênio (açúcar) com água em volta. k: 1 cheio, 0 baixo
    s=.84+.16*k; f=fibra(t,s); r=np.random.default_rng(31)
    for i in range(54):
        x=r.uniform(50,1030); y=ry(LIN[i%7]+(LIN[i%7+1]-LIN[i%7])*r.uniform(.3,.7),s)+np.sin(t*3+i)*4; x+=np.cos(t*2+i)*4
        fora=max(0,min(1,(1-k)*2.4-i/54))       # os que saem: descem e somem
        if fora>0 and i>=14: y+=fora*900; 
        if y>1880 or fora>=1 and i>=14: continue
        if i%5<3:
            for a in range(6): C(f,x+np.cos(a*1.05)*15,y+np.sin(a*1.05)*15,12,(110,60,10))
            for a in range(6): C(f,x+np.cos(a*1.05)*15,y+np.sin(a*1.05)*15,8,OURO)
            C(f,x,y,9,(255,250,214))
        else:
            for q,c in((21,(10,24,60)),(15,(84,180,255))): C(f,x,y,q,c); cv2.fillPoly(f,[np.array([(x-q*.86,y-q*.4),(x+q*.86,y-q*.4),(x,y-q*2.1)]).astype(np.int32)],c)
            C(f,x-5,y-2,4,(236,250,255))
    return f
NUC=[(182,642),(894,1382),(520,662),(230,1366),(790,664),(610,1384),(360,652),(420,1370)]   # os 2 primeiros já são da arte
def nucleos(t,s=1.,n=2.,brilha=0.,manda=0.,novo=0.,apaga=0.):   # n: quantos núcleos; os novos vêm de células vizinhas que se juntam à fibra
    f=fibra(t,s,0,novo)
    if apaga>0: f=(f*(1-.5*apaga)).astype(np.uint8)
    for i,(x,y) in enumerate(NUC):
        k=min(1,max(0,n-i)); 
        if k<=0: continue
        y1=ry(y,s); lado=-1 if y<YF else 1; y1+=(1-eo(k))*lado*420; p=.6+.4*np.sin(t*7+i)
        if i>=2 and k<1: cv2.ellipse(f,((float(x),float(y1)),(170.,92.),0.),(255,150,170),-1); cv2.ellipse(f,((float(x),float(y1)),(150.,74.),0.),(214,70,100),-1)
        if brilha>0: luz(f,x,y1,120,ROXO,.95*brilha*p,70)
        for w,h,c in((104,40,(40,10,60)),(92,30,(122,62,176)),(60,14,(176,112,226))): cv2.ellipse(f,((float(x),float(y1)),(float(w*1.12),float(h*1.5)),0.),c,-1)
        if brilha>0: cv2.ellipse(f,((float(x),float(y1)),(70.,22.),0.),(236,200,255),-1)
        if manda>0:                              # o recado do núcleo entra na fibra
            for j in range(5):
                q=(t*1.1+j/5+i*.13)%1; yy=y1-lado*(30+q*330*s); xx=x+np.sin(q*6+i+j)*46
                if q<manda: bloco(f,xx-12,yy-12,xx+12,yy+12,(40,10,60)); bloco(f,xx-6,yy-6,xx+6,yy+6,(255,230,140))
    return f
