# Barriga por dentro: corte animado (arte) e o caminho da gordura (código)
from base import *
le=lambda n:cv2.resize(cv2.imread(R+'/arte/'+n)[:,:,::-1],(1080,1920),interpolation=cv2.INTER_AREA).copy()
MU=le('fibra.jpg'); CT=cv2.imread(R+'/arte/corte.jpg')[:,:,::-1].copy()
YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32)
ROXO=(186,96,255); AZ=(70,150,255); VE=(70,214,120); OURO=(255,206,84)
def luz(f,x,y,r,cor,a,ry=None):
    ry=ry or r; x0,x1,y0,y1=max(0,int(x-r*2)),min(1080,int(x+r*2)),max(0,int(y-ry*2)),min(1920,int(y+ry*2))
    if x1<=x0 or y1<=y0 or a<=0: return
    d=np.exp(-((XX[y0:y1,x0:x1]-x)/r)**2-((YY[y0:y1,x0:x1]-y)/ry)**2)[:,:,None]*a; q=f[y0:y1,x0:x1]; q[:]=np.clip(q*(1-d*.6)+d*np.array(cor),0,255).astype(np.uint8)
def fundo(a,b):
    k=np.linspace(0,1,1920)[:,None,None]; return np.broadcast_to((np.array(a)*(1-k)+np.array(b)*k),(1920,1080,3)).astype(np.uint8).copy()
FG=fundo((64,22,44),(96,34,40)); FR=fundo((14,24,60),(28,16,58))
C=lambda f,x,y,r,c:cv2.circle(f,(int(x),int(y)),max(1,int(r)),c,-1)
def molecula(f,x,y,k=1.,cor=ROXO):   # tirzepatida: cadeia curtinha, a mesma peça com as duas pontas
    for i in range(5): C(f,x+(i-2)*24*k,y+np.sin(i*1.7)*12*k,17*k,(36,10,60))
    for i in range(5): C(f,x+(i-2)*24*k,y+np.sin(i*1.7)*12*k,12*k,cor if i%2 else (226,176,255))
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
AMI=[(255,96,130),(90,200,255),(255,222,90),(130,235,150)]
def peca(f,x,y,i,r=19): C(f,x,y,r+6,(30,10,34)); C(f,x,y,r,AMI[i%4]); C(f,x-r*.3,y-r*.35,r*.3,(255,255,255))
def corrente(f,x,y,s,n=3):   # aminoácidos: as peças da proteína
    for j in range(n): peca(f,x+(j-(n-1)/2)*38,y+np.sin(j*1.9+s)*11,j+s)
def aminos(t,entra=0.,sai=0.,grossa=1.,monta=0.,sinal=0.):   # peças chegando à fibra (entra) ou indo embora (sai)
    f=fibra(t,grossa,sinal,monta); r=np.random.default_rng(21)
    for i in range(16):
        x0=r.uniform(70,1010); y1=r.uniform(760,1300); q=(t*(.5+.2*r.random())+r.random())%1
        if i/16<entra: corrente(f,x0+(r.uniform(-90,90))*(1-q),1960-(1960-y1)*q,i)
        if i/16<sai: corrente(f,x0+90*np.sin(i)*q,y1+(1960-y1)*q,i,2)
    return f
def vaso(t,mol=0.,gor=0.):   # dentro do vaso de sangue
    f=FG.copy(); cv2.rectangle(f,(0,560),(1080,1380),(60,8,22),-1); cv2.rectangle(f,(0,590),(1080,1350),(150,20,36),-1); cv2.rectangle(f,(0,590),(1080,640),(214,64,70),-1); r=np.random.default_rng(3)
    for i in range(15):
        x=(r.uniform(0,1500)+t*(300+60*r.random()))%1500-200; y=r.uniform(700,1270); a=(110,8,24)
        for w,h,c in((104,66,(96,6,20)),(86,50,(232,58,56)),(44,20,(170,24,34))): cv2.ellipse(f,((float(x),float(y)),(float(w*1.5),float(h*1.5)),float(12*np.sin(t*2+i))),c,-1)
    for i in range(12):
        x=(r.uniform(0,1500)+t*380)%1500-200; y=r.uniform(690,1280)+np.sin(t*4+i)*14
        if i/12<mol: molecula(f,x,y,1.5)
        if i/12<gor: gota(f,x,y,30)
    return f
AMC=np.zeros((1920,1080,3),np.uint8); [AMC.__setitem__(slice(i*213,(i+1)*213),k) for i,k in enumerate((ROXO,AZ,VE,OURO,(255,250,214),(226,176,255),(240,60,50),(196,234,255),(255,255,255),(20,12,30)))]
def recorte(x,y,a,b):   # célula de gordura tirada da arte, com borda macia
    q=CT[y-b-10:y+b+10,max(0,x-a-10):x+a+10]; m=np.zeros(q.shape[:2],np.uint8); cv2.ellipse(m,((float(min(x,a+10)),float(b+10)),(float(2*a),float(2*b)),0.),255,-1); return np.dstack([q,cv2.GaussianBlur(m,(0,0),1.5)])
CELS=[recorte(290,755,272,214),recorte(890,290,226,176),recorte(605,505,194,156)]
def saida(t,k):   # a gordura sai da célula em gotinhas e cai no vaso de sangue
    f=FG.copy(); cv2.rectangle(f,(0,1290),(1080,1560),(60,8,22),-1); cv2.rectangle(f,(0,1308),(1080,1542),(176,24,40),-1); cv2.rectangle(f,(0,1308),(1080,1336),(226,66,70),-1)
    for i in range(8): x=(i*170+t*300)%1360-130; y=1430+np.sin(i*2.1)*58; [cv2.ellipse(f,((float(x),float(y)),(w,h),0.),c_,-1) for w,h,c_ in((104.,66.,(110,8,24)),(84.,48.,(236,64,60)),(40.,18.,(170,24,34)))]
    for (x,y,z),q in zip(((300,800,1.),(800,690,1.08),(690,1050,.95)),CELS): cola(f,q,x+np.sin(t*2+x)*5,y+np.cos(t*2.4+x)*7,z*(1-.16*k))
    r=np.random.default_rng(4); P=((330,960),(800,860),(690,1160))
    for i in range(30):
        if i/30>k*1.2: continue
        q=P[i%3]; p=(t*.55+r.random())%1; b=r.normal(0,70)
        if p<.5: j=p/.5; x,y=q[0]+b*j,q[1]+(1420-q[1])*j*j
        else: j=(p-.5)/.5; x,y=q[0]+b+j*800,1420+np.sin(j*9+i)*40
        gota(f,x,y,18)
    return f
_y,_x=np.mgrid[0:1344,0:768].astype(np.float32); C0,C1=85.,735.
def afina(q,g):   # a camada de gordura fica mais fina (g de 1 a .3) e o músculo sobe e cresce na tela
    h=(C1-C0)*g; b=C0+h; m=(1344-b)/(1344-C1); k=np.clip((_y-b+40)/80,0,1); my=np.where(_y<C0,_y,np.where(_y<b,C0+(_y-C0)/g,C1+(_y-b)/m)); return cv2.remap(q,(384+(_x-384)/(1+(m-1)*k)).astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def fino(q,cx,cy,rx,ry,k):   # afina um pedaço do corpo, com transição macia
    h,w=q.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); d=np.exp(-((x/w-cx)/rx)**4-((y/h-cy)/ry)**4)*k; return cv2.remap(q,cx*w+(x-cx*w)*(1+d),y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
