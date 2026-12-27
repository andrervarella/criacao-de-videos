# Reel "dor dois dias depois", versão 4: limpo, simples, personagem só como figura.
from base import *
import corpo16 as C16, bits16 as B16
ANI={n:[arte(f'{n}{i}') for i in range(9)] for n in('acido','dorme','grita')}; AG=[arte(f'agacha{i}') for i in range(8)]; PA=[arte(f'panico{i}') for i in range(8)]; ED=1.85   # Diabito: sprites oficiais do Diabito Fit Arcade
B16.R['mato']=B16.hx('10301c 1c4a28 2c6a34 46903e 72b44c a4d468'); B16.R['nuvem']=B16.hx('6a90a8 9cc0d0 c4dfe4 e4f2f0 ffffff'); B16.R['lata']=B16.hx('0c1838 1c3a7c 2858b0 3c7cd8 6ca8f0 b0d4ff')
_g=np.zeros((420,520,4),np.uint8); _g[:]=(255,40,30,0); _m=np.zeros((420,520),np.float32); cv2.ellipse(_m,(175,210),(62,120),6,0,360,1,-1); cv2.ellipse(_m,(345,210),(62,120),-6,0,360,1,-1); _g[:,:,3]=(cv2.GaussianBlur(_m,(0,0),30)*190).astype(np.uint8); BR1=np.zeros((420,300,4),np.uint8); BR1[:]=(255,40,30,0); _m=np.zeros((420,300),np.float32); cv2.ellipse(_m,(150,210),(52,105),0,0,360,1,-1); BR1[:,:,3]=(cv2.GaussianBlur(_m,(0,0),28)*190).astype(np.uint8)
# ---------- escada: passo de verdade (um pé desce, apoia, dói; o outro acompanha)
PASSO=1.3; FASE=.46; ESC=.70; DX,DY=232,104; SX,SY=DX/ESC,DY/ESC; CHAO=1590
PE_E={0:302,2:227,4:239,6:273}   # x do pé que apoia em cada quadro
def escada(t):   # Diabito desce em passos: levanta a perna, apoia no degrau de baixo, dói
    u=t/PASSO+FASE; n=int(np.floor(u+1e-6)); k=max(0,u-n); cam=sm(seg(k,.10,.46)); dy=sm(seg(k,.24,.46)); h=(k-.46) if k>=.46 else None; bate=np.exp(-h*7) if h is not None else 0
    a,b,ar=(0,4,2) if n%2==0 else (4,0,6); q=b if k>=.46 else a if k<.12 else ar; q=q+1 if q in(0,4) and h is not None and int(h*12)%2 and h>.3 else q
    ox=lambda i:-(PE_E[i-i%2]-256)*ED; kk=sm(seg(k,.12,.46)); f=up(BE); by=CHAO; tr=np.sin(t*60)*6*bate; oy=14*bate*np.cos(h*40) if h else 0
    for j in range(-6,8):
        x0=int(540-DX/2+(j-cam)*DX); y0=int(by+(j-cam)*DY+oy); a_,b_=max(0,x0),min(W,x0+DX)
        if a_>=b_ or y0>=H: continue
        y=max(0,y0); f[y:,a_:b_]=(46,46,54)
        for g0,g1,c in((0,12,(178,180,190)),(12,24,(98,100,110))): f[max(0,y0+g0):max(0,y0+g1),a_:b_]=c
        if x0>=0: f[y:,x0:x0+8]=(24,24,30)
        for l in range(y0+56,H,44): f[max(0,l):l+4,a_:b_]=(38,38,45)
    pe=by+(dy-cam)*DY-70*np.sin(np.pi*seg(k,.12,.46))**.8+oy; x=540+ox(a)*(1-kk)+ox(b)*kk+tr; am=1-.05*bate
    s=PA[q]; hh=int(512*ED*am); sp=cv2.resize(s,(int(512*ED),hh),interpolation=cv2.INTER_NEAREST); cola(f,sp,x,pe+6-478*ED*am+hh/2,1)
    if bate>.12: cola(f,BR1,540+tr,pe-150*ED,.8+.08*np.sin(t*30),0,min(1,bate*.8))
    if h is not None and h<.42: cola(f,texto('AI!',120,(255,255,255),BR),860,790-30*eo(cl(h*3)),back(cl(h*9)),9,1-seg(h,.32,.42))
    return f
def chip(f,s,x,y,t,a):
    k=back(seg(t,a,a+.2))
    c=np.zeros((210,230,4),np.uint8); c[:]=(236,236,240,255); c[:62]=RED+(255,); c[:5]=c[-5:]=c[:,:5]=c[:,-5:]=(12,12,16,255)
    q=c[:,:,:3].copy(); cola2(q,texto(s,78,(16,16,20),(236,236,240)),115,136); c[:,:,:3]=q; cola(f,c,x,y,k,-5)
_ceu=B16.hx('3c6c9c 5288b0 70a8c4 94c4d2 bcdeda'); _asf=B16.hx('24242c 32323c 42424e 565664'); _ra=np.random.default_rng(2).uniform(0,1,(640,1400)).astype(np.float32)
def parque(t,inc,h,w=174):
    T=B16.Tela(); q=T.c; y=B16.GY; q[:]=_ceu[np.clip(np.floor(y/110*5+B16.BAY),0,4).astype(int)]; o=t*110
    for i in range(3): T.elip(((i*90-o*.08)%260-30,24+i*13),17,6,'nuvem',0,.1); T.elip(((i*90-o*.08)%260-20,20+i*13),10,6,'nuvem',0,.15)
    ta=np.tan(np.radians(inc)); hz=h-24+(87-B16.GX)*ta
    for c,am,dy,l in((.25,30,34,-.15),(.6,22,16,.05)):
        for i in range(8): x=(i*38+o*c)%304-50; T.elip((x,h-24+(87-x)*ta-dy+am*.7),am,am*.8,'mato',0,l)
    m=y>=hz; n=_ra[:640,(np.arange(360)-int(o))%1400]; q[m]=_asf[np.clip(np.floor(n*2.2+1.2+B16.BAY),0,3).astype(int)][m]; q[(y>=hz)&(y<hz+3)]=(214,216,222); f=((B16.GX-o)%60<26)&(y>=hz+12)&(y<hz+15); q[f]=(240,206,90)
    return cv2.resize(q[:h,:w],None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST)

# ---------- marcos
B0=tw('muita')-.06; NA=dep('não',B0); VAI=dep('vai',B0); HO=dep('hora',B0); C0=dep('que',HO)-.18; D0=tw('quando')-.05; D1=dep('músculo',D0)-.12; SG=tw('segura'); ES=tw('estica'); CA=tw('tipo')-.2; FR=tw('freio'); E0=tw('nessa')-.05; PE=tw('pequenas'); LU=tw('lugar'); QN=dep('quase',LU)
AR=tw('arrumar'); G0=dep('depois',QN)-.35; NE=tw('nervos'); SN=tw('sensíveis'); VO=tw('volume'); H0=dep('por',VO)-.05; CH=tw('chegando')-.5; PI=tw('pior'); K0=dep('até',PI)-.05; L0=dep('depois',K0)-.05; M0=dep('músculo',L0)-.2; AP=tw('aprende'); N0=dep('na',M0)-.05; O0=dep('e',N0)-.05; ME=tw('melhor'); Z0=tw('agora')-.06
def acido(t):
    T=B16.Tela(); r=B16.hx('0e1a12 142418'); T.c[:]=r[np.clip(np.floor(B16.GY/640*1.5+B16.BAY*.8+.2),0,1).astype(int)]; f=T.up()
    k=back(seg(t,B0,B0+.25)); s=seg(t,VAI,HO+.2); cola(f,ANI['acido'][int(t*9)%9],540+950*s**1.7,1040-abs(np.sin(s*22))*46*(s>0),5.4*k*(1-.35*s),-8*np.sin(s*22)*(s>0))
    if t<dep('o',NA)-.05: xis(f,540,1040,t,NA+.05,250)
    a=dep('uma',B0)-.05
    if t>=a:
        c=np.zeros((400,400,4),np.uint8); cv2.circle(c,(200,200),190,(12,12,16,255),-1); cv2.circle(c,(200,200),170,(236,236,240,255),-1); an=360*sm(seg(t,a,C0-.2)); cv2.ellipse(c,(200,200),(150,150),-90,0,an,BR+(255,),-1); q=np.radians(an); cv2.line(c,(200,200),(int(200+132*np.sin(q)),int(200-132*np.cos(q))),(12,12,16,255),18); cola(f,c,540,1040,back(seg(t,a,a+.2)))
    return f
def agacha(t):
    f=academia(.75); k=sm(seg(t,D0+.45,D1-.05)); cola(f,AG[int(round(k*7))],540,1490-222*1.95,1.95); return f
def perna(t):
    d=sm(seg(t,D1+.1,CA-.35)); T,_,_,_=C16.perna16(t,d,(180,353,.72),1,t>=ES,.6); P16liso(T)
    if t>=SG: C16.seta(T,52,300,-1,'ferro',seg(t,SG,SG+.25),t)
    if t>=dep('peso',D1): C16.seta(T,312,300,1,'verm',seg(t,dep('peso',D1),dep('peso',D1)+.25),t)
    return T.up()
def P16liso(T): pass
def carro(t):
    """carro descendo a ladeira e segurando no freio"""
    T=B16.Tela(); q=T.c; y=B16.GY; inc=14; ta=np.tan(np.radians(inc)); fr=seg(t,FR-.1,FR+.6); v=1-.75*fr; o=(t-CA)*170*(1-.35*fr); q[:]=_ceu[np.clip(np.floor(y/420*5+B16.BAY),0,4).astype(int)]
    for i in range(3): T.elip(((i*150-o*.1)%480-60,190+i*26),30,10,'nuvem',0,.1); T.elip(((i*150-o*.1)%480-44,182+i*26),17,10,'nuvem',0,.15)
    hz=440+(B16.GX-180)*-ta*-1; 
    for i in range(7): x=(i*80-o*.4)%560-100; T.elip((x,440+(x-180)*ta+14),46,34,'mato',0,-.05)
    m=y>=hz; n=_ra[:640,(np.arange(360)+int(o))%1400]; q[m]=_asf[np.clip(np.floor(n*2.2+1.2+B16.BAY),0,3).astype(int)][m]; q[(y>=hz)&(y<hz+4)]=(214,216,222); q[((B16.GX+o)%90<40)&(y>=hz+34)&(y<hz+40)]=(240,206,90)
    tr=np.sin(t*60)*1.6*fr; a=np.radians(inc); ca,sa=np.cos(a),np.sin(a); g=lambda u,w:(170+u*ca-w*sa+tr,440-10*ta+u*sa+w*ca)
    T.cap(g(-34,-62),g(22,-62),22,20,'lata',-.05); T.cap(g(-30,-63),g(16,-63),14,13,B16.hx('0c1838 20304c 38507a 6088b0 98c0dc d8f0ff'),0.,contorno=False); T.cap(g(-6,-82),g(-6,-46),2.5,None,'lata',-.1,contorno=False)
    T.cap(g(-74,-34),g(74,-34),20,18,'lata',.04); T.elip(g(88,-36),6,6,'actina',0,.3); T.elip(g(-90,-38),7,8,'verm',0,.1+.5*fr)
    for u in(-50,48):
        T.elip(g(u,-15),19,19,'ferro',0,-.25); T.elip(g(u,-15),9,9,'verm' if fr>.3 else 'ferro',0,.3*(fr>.3)+.05); w=t*14*v
        for s in(0,1.57): c=g(u,-15); T.linha((c[0]-8*np.cos(w+s),c[1]-8*np.sin(w+s)),(c[0]+8*np.cos(w+s),c[1]+8*np.sin(w+s)),(30,30,38),2)
        if fr>.3:
            for z in range(4): k=(t*1.6+z/4)%1; c=g(u-14-40*k,-8-26*k); T.elip(c,4+9*k,4+7*k,'nuvem',0,.1*(1-k))
    return T.up()
CAM=[(E0,(180,290,2.2)),(E0+.7,(180,290,1.12)),(PE,(180,290,1.12)),(PE+.7,(180,290,1.30)),(QN,(180,290,1.30)),(QN+.6,(210,236,1.12)),(G0+.3,(180,300,1.08)),(NE,(180,300,1.12)),(SN+.1,(226,214,1.38)),(H0,(226,214,1.46))]
def dentro(t):
    ac=t>=SN+.1; E=dict(limpo=.75 if not (QN<t<G0+.3 or t>NE-.2) else .35,tensao=sm(seg(t,E0+.8,E0+1.2))*(1-sm(seg(t,LU+.2,LU+.6))),dano=eo(seg(t,PE-.1,PE+.7)),tomb=back(seg(t,LU-.3,LU+.15))*(t>LU-.3),forca=float(t<PE),defesa=seg(t,AR-.3,AR+1.9),vida=seg(t,NE-.1,NE+.3),dor=eo(seg(t,SN+.1,SN+.4)),pulso=float(ac))
    T=C16.interior(t,E,camera(t,CAM))
    a=tw('alguém')-.1
    if t>=a:
        n=int(np.interp(t,[a,VO-.1,tw('alarme',fim=True)],[2,3,10])); c=T.c; cv2.rectangle(c,(62,424),(298,478),(14,6,12),-1)
        for q in range(10): h=8+3*q; cor=((90,210,110) if q<4 else (250,196,40) if q<7 else (230,40,46)) if q<n else (52,40,52); cv2.rectangle(c,(112+q*18,468-h),(112+q*18+12,468),cor,-1)
        cv2.fillPoly(c,[np.array([[72,444],[82,444],[96,432],[96,466],[82,454],[72,454]])],(240,240,244))
    return T.up()
_dd=np.linspace(0,7,281); _q=np.interp(np.linspace(-2,9,441),[-2,0,.4,1,1.6,2,2.6,3.2,4,5,6,7,9],[0,.0,.05,.42,.88,1.04,.97,.70,.40,.17,.05,.0,0]); _k=np.exp(-np.linspace(-2.5,2.5,41)**2); _cv=np.convolve(_q,_k/_k.sum(),'same')[80:361]
curva=lambda d,a=1.:a*np.interp(d,_dd,_cv)
def grafico(t):
    f=np.zeros((H,W,3),np.uint8); f[:]=(22,20,28); X=lambda d:150+d*112; Y=lambda v:1290-v*560; fx=seg(t,dep('um',CH),dep('três',CH)+.2)
    if fx>0: f[690:1290,int(X(1)):int(X(1)+(X(3)-X(1))*eo(fx))]=(74,18,26)
    cv2.line(f,(150,1294),(950,1294),(200,202,212),8)
    for d in range(1,8): cola(f,texto(str(d),54,(255,255,255),None,800,5),X(d),1350)
    cola(f,texto('DIAS DEPOIS DO TREINO',40,(200,202,212),None,700,4),550,1428); cola(f,texto('DOR',50,BR,None,900,6),200,640)
    D=float(np.interp(t,[H0,CH,K0,L0,L0+2.6],[.15,.45,2.2,2.2,7])) if t<M0 else 7; pts=np.array([[X(d),Y(curva(d))] for d in np.linspace(0,D,200)],int); cv2.polylines(f,[pts],False,BR,16); nx,ny=X(D),Y(curva(D))
    if t>=N0:
        D=7*sm(seg(t,N0+.1,tw('menos',3) if len([1 for w in PAL if norm(w['text'])=='menos'])>2 else tw('menos'))); pts=np.array([[X(d),Y(curva(d,.42))] for d in np.linspace(0,D,200)],int); cv2.polylines(f,[pts],False,AMAR,16); nx,ny=X(D),Y(curva(D,.42)); cola(f,texto('PRÓXIMA VEZ',50,AMAR,None,900,6),790,740,back(seg(t,N0+.3,N0+.5)))
    cv2.circle(f,(int(nx),int(ny)),24,(255,255,255),-1); g=(1290-ny)/560>.5   # o nervo acompanha a dor: dorme quando ela é baixa, grita no pico
    cola(f,ANI['grita' if g else 'dorme'][int(t*(14 if g else 7))%9],min(930,nx+30),ny-130+(np.sin(t*60)*8 if g else 0),2.2); return f
def aprende(t):
    k=eo(seg(t,M0+.15,M0+.8)); return C16.interior(t,dict(limpo=.75,dano=1-k,tomb=1-k,forca=1.,grosso=k,brilho=float(t>AP-.1)),(180,290,1.2+.10*seg(t,M0,N0))).up()
def fecho(t): f=academia(.42); diferente(f,'MAIS DOR','TREINO MELHOR',760,t,O0+.1,ME-.45); return f
ROT=[(0,escada),(B0,acido),(C0,lambda t:agacha(D0)),(D0,agacha),(D1,perna),(CA,carro),(E0,dentro),(H0,grafico),(K0,lambda t:escada(t-K0)),(L0,grafico),(M0,aprende),(N0,grafico),(O0,fecho),(Z0,lambda t:escada(t-T))]
EN=dep('entre',CH)-.1
TEC=[(tw('lactato')-.1,C0,'LACTATO','volta ao repouso em cerca de 1 hora'),(D1,E0,'CONTRAÇÃO EXCÊNTRICA','gera força enquanto alonga'),(PE-.1,AR-.35,'MICROLESÃO MUSCULAR','desorganização dos sarcômeros'),(AR-.35,NE-.1,'RESPOSTA INFLAMATÓRIA','células de defesa e reparo'),(NE-.1,H0,'SENSIBILIZAÇÃO PERIFÉRICA','nervos da dor ficam mais reativos'),
 (H0+.1,EN,'DMIT','dor muscular de início tardio'),(EN,K0,'PICO DA DOR','24 a 72 horas depois'),(M0,O0,'EFEITO DA CARGA REPETIDA','o músculo se adapta e se protege'),(O0+.1,Z0,'HIPERTROFIA','a dor não serve de medida')]
def quadro(n):
    t=n/FPS; f=[r for r in ROT if r[0]<=t+1e-9][-1][1](t)
    if t<B0 and t>=tw('segunda'): q=t<tw('quarta'); chip(f,'SEG' if q else 'QUA',225,760,t,tw('segunda') if q else tw('quarta'))
    tecnico(f,t,TEC)
    if not O0<=t<Z0: legenda(f,t)
    return f
