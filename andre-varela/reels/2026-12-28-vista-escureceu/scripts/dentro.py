# Corpo com os vasos, olho por dentro e a vista apagando: tudo por código para a fisiologia sair certa
from base import *
le=lambda n:cv2.resize(cv2.imread(R+'/arte/'+n)[:,:,::-1],(1080,1920),interpolation=cv2.INTER_AREA).copy()
FU=(4,11,39); S=.78; OY=392; PX=lambda P:np.array([(540+(x-540)*S,OY+y*S) for x,y in P])
CO=cv2.warpAffine(le('corpo.jpg'),np.float32([[S,0,540*(1-S)],[0,S,OY]]),(1080,1920),flags=cv2.INTER_AREA,borderValue=FU)
OL=cv2.warpAffine(le('olho.jpg'),np.float32([[1,0,0],[0,1,130]]),(1080,1920),borderMode=cv2.BORDER_REPLICATE)
YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32)
CE,CD=PX([(517,470),(519,390),(519,270),(517,160)]),PX([(568,470),(567,390),(568,270),(568,160)])   # carótidas
AO=PX([(585,540),(545,600),(550,690),(546,780)])
LE,LD=PX([(546,780),(524,810),(472,870),(445,930),(434,1000),(436,1080),(446,1170),(442,1230),(423,1290),(405,1350),(399,1440),(402,1560),(399,1650),(387,1715)]),PX([(546,780),(566,810),(614,870),(641,930),(650,1000),(648,1080),(636,1170),(641,1230),(659,1290),(677,1350),(683,1440),(680,1560),(683,1650),(696,1715)])
HRT=PX([(620,535)])[0]; SEIO=PX([(519,350),(567,350)])
MC=cv2.erode(cv2.morphologyEx((np.abs(CO.astype(int)-FU).sum(2)>60).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),np.ones((9,9),np.uint8)); MO=((XX-545)**2+(YY-1095)**2<540**2)
def anda(P,p): L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=p*L[-1]; return np.interp(q,L,P[:,0]),np.interp(q,L,P[:,1])
def luz(f,x,y,r,cor,a,ry=None):
    ry=ry or r; x0,x1,y0,y1=max(0,int(x-r*2)),min(1080,int(x+r*2)),max(0,int(y-ry*2)),min(1920,int(y+ry*2))
    if x1<=x0 or y1<=y0 or a<=0: return
    d=np.exp(-((XX[y0:y1,x0:x1]-x)/r)**2-((YY[y0:y1,x0:x1]-y)/ry)**2)[:,:,None]*a; q=f[y0:y1,x0:x1]; q[:]=np.clip(q*(1-d*.6)+d*np.array(cor),0,255).astype(np.uint8)
def tubo(f,P,w):
    Q=[P.round().astype(np.int32).reshape(-1,1,2)]
    for c,e,dx in(((74,8,22),w+12,0),((222,30,40),w,0),((255,120,104),max(3,w//4),-w//5)): cv2.polylines(f,[Q[0]+np.array([[[dx,0]]],np.int32)],False,c,int(e))
def ramos(f,P,k):
    o=f.copy(); _ramos(f,P,k); f[MC==0]=o[MC==0]
def _ramos(f,P,k):   # vasinhos do músculo se abrindo
    for i,p in enumerate((.2,.27,.34,.41,.5,.62,.69,.76)):
        x,y=anda(P,p)
        for s in(-1,1):
            n=(np.array([(0,0),(18,-6),(30,-26),(34,-52)])*np.array([s,1])*(.35+.65*k)+[x,y]).round().astype(np.int32); cv2.polylines(f,[n],False,(74,8,22),int(6+12*k)); cv2.polylines(f,[n],False,(222,30,40),int(3+9*k))
def corpo(t,abre=0.,press=1.,musc=0.,bate=1.2,gluteo=0.):
    f=CO.copy()
    if musc>0:
        for P in(LE,LD):
            for p,r,ry in((.33,46,110),(.7,34,80)): x,y=anda(P,p); luz(f,x,y,r,(255,140,40),musc*(.95+.25*np.sin(t*9)),ry)
    if gluteo>0: [luz(f,x,OY+790*S,52,(255,140,40),gluteo*(.6+.3*np.sin(t*9)),50) for x in(500,592)]
    if abre>.02: [ramos(f,P,abre) for P in(LE,LD)]
    for P in(LE,LD): tubo(f,P,19+20*abre)
    if press<1:   # cabeça com menos sangue: carótida e cérebro perdem a cor
        k=(1-press)*.86; g=f[OY+90:OY+330,400:680]; c=(g.mean(2,keepdims=True)*.45+np.array((22,26,62))); m=np.clip((330-np.arange(90,330))/60.,0,1)[:,None,None]*k*(np.abs(g.astype(int)-FU).sum(2,keepdims=True)>46); g[:]=(g*(1-m)+c*m).astype(np.uint8)
    b=np.sin(t*2*np.pi*bate)**12; x,y=HRT; r=80; q=f[int(y-r):int(y+r),int(x-r):int(x+r)].copy(); e=1+.16*b; z=cv2.resize(q,None,fx=e,fy=e,interpolation=cv2.INTER_LINEAR); o=(z.shape[0]-2*r)//2; z=z[o:o+2*r,o:o+2*r]
    mm=(((XX[:2*r,:2*r]-r)**2+(YY[:2*r,:2*r]-r)**2)<(r-8)**2)[:,:,None]; u=f[int(y-r):int(y+r),int(x-r):int(x+r)]; u[:]=np.where(mm,z,u)
    v=.35+.5*bate/1.2
    def gotas(P,n,vel,d=0): [bloco(f,X-6,Y-9,X+6,Y+9,(255,214,190)) for i in range(n) for X,Y in[anda(P,(i/n+t*vel+d)%1)]]
    nh=int(round(6*press)); [gotas(P,nh,v*(.35+.65*press)) for P in(CE,CD) if nh]; gotas(AO,4,v); [gotas(P,int(9+9*abre),v*.42) for P in(LE,LD)]
    return f
def medidor(f,k,t,x=930,y0=620,y1=1400,forte=False):   # coluna de pressão; k de 0 a 1.25
    d=int(np.sin(t*60)*1.5)*6 if forte else 0; x+=d; bloco(f,x-54,y0-12,x+54,y1+12,(20,12,30)); bloco(f,x-42,y0,x+42,y1,(52,44,78)); h=(y1-y0)*min(1,k/1.25); cor=(70,210,120) if .55<k<=.95 else (240,60,50) if k>.95 else (255,190,60)
    bloco(f,x-42,y1-h,x+42,y1,cor); bloco(f,x-42,y1-h,x-24,y1,tuple(min(255,c+50) for c in cor)); [bloco(f,x-54,y0+(y1-y0)*i/8,x-30,y0+(y1-y0)*i/8+6,(255,255,255)) for i in range(1,8)]; cola(f,texto('PRESSÃO',5,(255,255,255),(20,12,30)),x-10-d,y0-70)
def apaga(f,cor=0.,tunel=0.,cx=540,cy=900):   # como a vista some: perde a cor, fecha dos lados, escurece
    if cor>0: g=f.mean(2,keepdims=True)*(1-.25*cor); f=(f*(1-cor)+g*cor).astype(np.uint8)
    if tunel>0:
        r=1500*(1-tunel)**1.15; d=np.sqrt(((XX-cx)*1.25)**2+((YY-cy)*.92)**2); m=np.clip((r+130-d)/260,0,1)*(1 if tunel<.8 else max(0,(1-tunel)/.2)); f=(f*m[:,:,None]).astype(np.uint8)
    return f
AR=np.array([(1079,1107),(960,1107),(905,1104)],float); RE=[np.array(P,float)*[2.571,2.571]+[0,130] for P in([(352,380),(330,372),(300,372),(262,380)],[(352,380),(322,330),(290,300),(262,285)],[(352,380),(345,300),(300,230),(285,180)],[(352,380),(322,425),(295,450),(270,490)],[(352,380),(345,460),(330,520),(290,560)])]
def olho(t,empurra=0.,fluxo=1.,sombra=0.):
    f=OL.copy()
    if sombra>0:   # a retina apaga de fora para o centro
        d=np.abs(YY-1107); m=(np.clip((d-(420*(1-sombra)))/90,0,1)*.8*np.clip((XX-520)/140,0,1)*MO)[:,:,None]; f=(f*(1-m)+np.array((26,18,48))*m).astype(np.uint8)
    n=6 if fluxo>.5 else 2
    for P in[AR]+RE:
        if P is not AR and fluxo<.3: continue
        for i in range(n): x,y=anda(P,(i/n+t*(.9 if fluxo>.5 else .25))%1); a=11 if P is AR else 8; bloco(f,x-a-3,y-a-3,x+a+3,y+a+3,(90,8,20)); bloco(f,x-a,y-a,x+a,y+a,(255,70,60) if P is not AR else (255,200,180))
    if empurra>0:   # a pressão de dentro empurra a parede
        for i in range(12):
            a=i*np.pi/6; u=np.array((np.cos(a),np.sin(a))); r0=90+((t*1.4)%1)*70
            for q in range(5): p=np.array((600,1095))+u*(r0+q*16)*empurra; bloco(f,p[0]-9,p[1]-9,p[0]+9,p[1]+9,(255,255,255) if q<4 else AMAR)
            for s in(-1,1): p=np.array((600,1095))+u*(r0+46)*empurra+np.array((-u[1],u[0]))*s*20; bloco(f,p[0]-8,p[1]-8,p[0]+8,p[1]+8,AMAR)
    return f
def alvo(f,x,y,t,cor=(255,214,60)):
    r=26+int((t*2.4%1)*8)*6
    for a in np.arange(0,6.283,.2): bloco(f,x+np.cos(a)*r-6,y+np.sin(a)*r-6,x+np.cos(a)*r+6,y+np.sin(a)*r+6,cor)
    bloco(f,x-15,y-15,x+15,y+15,(255,255,255)); bloco(f,x-9,y-9,x+9,y+9,cor)
def sopro_(f,x,y,t,t0,n=7,dx=1.):   # nuvenzinhas de ar saindo da boca
    for i in range(n):
        k=((t-t0)*1.3+i/n)%1; r=12+k*34; X,Y=x+dx*(40+k*260),y+np.sin(i*2.4)*46*k-24*k
        if t-t0>i/n/1.3 and k<.92:
            for q,c in((r+7,(20,12,30)),(r,(200,230,250)),(r*.6,(255,255,255))):
                for yy in range(-int(q)//6*6,int(q)+1,6): w=np.sqrt(max(0,q*q-yy*yy)); bloco(f,X-w,Y+yy,X+w,Y+yy+6,c)
AMC=np.zeros((1920,1080,3),np.uint8); [AMC.__setitem__(slice(i*320,(i+1)*320),k) for i,k in enumerate(((255,140,40),(200,110,70),(150,84,90),(255,190,60),(222,30,40),(255,214,190)))]
