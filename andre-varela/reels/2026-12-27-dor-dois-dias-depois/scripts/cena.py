# Reel "dor dois dias depois": desenha qualquer quadro a partir do tempo (determinístico)
import cv2, numpy as np, json, os
from PIL import Image, ImageDraw, ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'..'); PER=os.path.join(R,'..','..','personagem-2d','originais')
W,H=1080,1920; FPS=30; DUR=52.13; N=int(DUR*FPS); T=N/FPS
MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
RED=(161,17,24); BR=(214,30,40)
cl=lambda v,a=0.,b=1.:max(a,min(b,v)); seg=lambda t,a,b:cl((t-a)/(b-a)); sm=lambda k:k*k*(3-2*k); eo=lambda k:1-(1-k)**3
def back(k): c=1.9; return 1+(c+1)*(k-1)**3+c*(k-1)**2
def rgba(p): 
    a=cv2.imread(p,-1)
    if a.shape[2]==3: a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    return a[:,:,[2,1,0,3]].copy()
def arte(n): return rgba(os.path.join(R,'arte',n+'.png'))
def recorta(a):
    h,w=a.shape[:2]; c=a[:,:,:3].astype(int); bg=c[3,3]; m=(np.abs(c-bg).max(2)<16).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(m,connectivity=4); k=np.zeros((h,w),bool)
    for i in range(1,n):
        x,y,ww,hh,ar=s[i]
        if x==0 or y==0 or x+ww==w or y+hh==h or (ar>900 and y+hh<1340 and y>300): k|=l==i
    a[:,:,3]=np.where(k,0,255); a[:,:,3]=cv2.GaussianBlur(cv2.erode(a[:,:,3],np.ones((3,3),np.uint8)),(3,3),0); return a
def av(n): return recorta(rgba(os.path.join(PER,f'av-{n}-1024x1536.png')))
S={n:av(n) for n in('frente','triste','joinha')}
def rosto(base,img,org,cx,cy,rx,ry):   # cola só a região indicada: o resto do rosto continua o original
    b=S[base].copy(); m=np.zeros((256,256),np.float32); cv2.ellipse(m,(cx,cy),(rx,ry),0,0,360,1,-1); m=cv2.GaussianBlur(m,(9,9),0)[:,:,None]
    x,y=org; q=b[y:y+256,x:x+256,:3]; q[:]=(arte(img)[:,:,:3]*m+q*(1-m)).astype(np.uint8); return b
FALA=[S['frente'],rosto('frente','boca-o',(380,60),130,174,42,30),rosto('frente','boca-a',(380,60),130,174,44,32)]
DOR=rosto('triste','dor',(290,80),150,140,86,78)
def cola(f,s,x,y,esc=1.,ang=0.,al=1.,interp=None):   # x,y = centro
    h,w=s.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),ang,esc); M[0,2]+=x-w/2; M[1,2]+=y-h/2
    c=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]])@M.T; x0,y0=np.floor(c.min(0)).astype(int)-1; x1,y1=np.ceil(c.max(0)).astype(int)+1
    x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0 or al<=0: return
    M[0,2]-=x0; M[1,2]-=y0
    interp=interp if interp is not None else (cv2.INTER_NEAREST if esc>=2 else cv2.INTER_AREA if False else cv2.INTER_LINEAR)
    r=cv2.warpAffine(s,M,(x1-x0,y1-y0),flags=interp); a=(r[:,:,3:].astype(np.uint16)*int(al*256))>>8
    d=f[y0:y1,x0:x1]; d[:]=((r[:,:,:3]*a+d*(255-a))//255).astype(np.uint8)
def up(p): return cv2.resize(p,(W,H),interpolation=cv2.INTER_NEAREST)
def fundo(n): return arte(n)[:480,1:271,:3].copy()
BE,BG=fundo('fundo-escada'),fundo('fundo-academia')
YY,XX=np.mgrid[0:480,0:270].astype(np.float32)
def luz(p,cx,cy,rx,ry,cor,k):
    g=np.clip(1-((XX-cx)/rx)**2-((YY-cy)/ry)**2,0,1); g=np.floor(g*7)/7; return np.clip(p+g[:,:,None]*np.array(cor)*k,0,255).astype(np.uint8)
BE=luz(BE,135,270,130,190,(190,170,165),.42); BG=luz(BG,135,250,130,210,(180,180,195),.42)
ANI={n:[arte(f'{n}{i}') for i in range(9)] for n in('dorme','grita','acido')}
def anim(n,t,fps=9): q=[0,1,2,3,4,5,6,7,8]; return ANI[n][q[int(t*fps)%9]]
# ---------- texto
_c={}
def fonte(t,p=900): 
    f=ImageFont.truetype(MONT,t); f.set_variation_by_axes([p]); return f
def texto(s,tam,cor=(255,255,255),caixa=None,peso=900,borda=9):
    k=(s,tam,cor,caixa,peso,borda)
    if k not in _c:
        f=fonte(tam,peso); b=f.getbbox(s,stroke_width=borda); px,py=(26,14) if caixa else (4,4); asc=f.getbbox('ÁÇ',stroke_width=borda); w,h=b[2]-b[0]+2*px,asc[3]-asc[1]+2*py; b=(b[0],asc[1])
        im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
        if caixa: d.rectangle([0,0,w-1,h-1],fill=caixa+(255,))
        d.text((px-b[0],py-b[1]),s,font=f,fill=cor+(255,),stroke_width=0 if caixa else borda,stroke_fill=(8,8,10,255)); _c[k]=np.array(im)
    return _c[k]
# ---------- legenda (tempo de cada palavra vem da gravação)
PAL=json.load(open(os.path.join(R,'audio','palavras.json')))
FORTE='perna segunda quarta lado ácido plano descida segredo agachamento segura estica dentro fibra pecinhas esticam lugar quase conserto substância nervos sensíveis volume alarme dias dói aprende menos dor melhor nota treino manda'.split()
import re
LEG=[];i=0
G=[]
for j,w in enumerate(PAL):          # até 3 palavras por vez, quebrando na pontuação
    G.append(w); fim=w['text'][-1] in '.,:!?…'; curta=len(w['text'])<3 and not fim
    if fim or j==len(PAL)-1 or (not curta and (len(G)>=3 or sum(len(q['text']) for q in G)>=11)): LEG.append([G[0]['start'],0,[q['text'] for q in G]]); G=[]
for a,b in zip(LEG,LEG[1:]): a[1]=b[0]
LEG[-1][1]=T; LEG[0][0]=0
def legenda(f,t,y=345):
    for a,b,ws in LEG:
        if a<=t<b:
            k=back(seg(t,a,a+.12))*.25+.75; L=[]
            for w in ws:
                l=re.sub(r'[.,:!?…]','',w).lower(); fo=l in FORTE
                L.append(texto(w.rstrip('.,').upper() if w!='quem...' else 'QUEM...',84,caixa=RED if fo else None))
            linhas=[[]]; larg=0
            for s in L:
                if larg+s.shape[1]>900 and linhas[-1]: linhas.append([]); larg=0
                linhas[-1].append(s); larg+=s.shape[1]+18
            yy=y-(len(linhas)-1)*56
            for li in linhas:
                w=sum(s.shape[1] for s in li)+18*(len(li)-1); x=W/2-w*k/2
                for s in li: cola(f,s,x+s.shape[1]*k/2,yy,k); x+=(s.shape[1]+18)*k
                yy+=112
            return
def rotulo(f,s,x,y,t,a,b,tam=50,cor=(255,255,255),caixa=(20,20,26)):
    if a<=t<b: cola(f,texto(s,tam,cor,caixa,800),x,y,back(seg(t,a,a+.2))*1.)
# ---------- tempo de cada palavra
_n=lambda x:re.sub(r'[.,:!?…]','',x).lower()
def tw(p,k=1,fim=False):
    L=[w for w in PAL if _n(w['text'])==p]; return L[k-1]['end' if fim else 'start']
import pernas, corpo16 as C16, bits16 as B16
from functools import lru_cache
_g=np.zeros((420,520,4),np.uint8); _g[:]=(255,40,30,0); _m=np.zeros((420,520),np.float32); cv2.ellipse(_m,(175,210),(62,120),6,0,360,1,-1); cv2.ellipse(_m,(345,210),(62,120),-6,0,360,1,-1); _g[:,:,3]=(cv2.GaussianBlur(_m,(0,0),30)*190).astype(np.uint8); BRILHO=_g
# ---------- escada: passo de verdade (um pé desce, apoia, dói; o outro acompanha)
PASSO=1.3; FASE=.46; ESC=.70; DX,DY=232,104; SX,SY=DX/ESC,DY/ESC; CHAO=1590
@lru_cache(96)
def _pose(q,dor):
    k=q/48; a=sm(seg(k,.10,.46)); b=sm(seg(k,.58,.92))
    pd=(SX*a,SY*sm(seg(k,.26,.46))-62*np.sin(np.pi*seg(k,.10,.44))**.8); pe=(SX*b,SY*sm(seg(k,.72,.92))-46*np.sin(np.pi*seg(k,.58,.90))**.8)
    af=26*np.exp(-seg(k,.46,1)*9)*(k>=.46); px=SX*(.55*sm(seg(k,.12,.48))+.45*sm(seg(k,.54,.90))); py=SY*sm(seg(k,.18,.50))+af
    le=-.07*np.sin(np.pi*seg(k,.08,.46))+.05*np.sin(np.pi*seg(k,.46,.62))+.04*np.sin(np.pi*seg(k,.58,.92))
    return pernas.pose(DOR if dor else S['triste'],np.array([px,py]),le,[pe,pd]),px/SX
def escada(t):
    u=t/PASSO+FASE; n=np.floor(u+1e-6); k=max(0,u-n); q=int(k*48)%48; h=(k-.46) if k>=.46 else None; bate=np.exp(-h*7) if h is not None else 0
    s,cam=_pose(q,h is not None and h<.34); f=up(BE); by=CHAO; tr=np.sin(t*60)*6*bate; oy=14*bate*np.cos(h*40) if h else 0
    for j in range(-6,8):
        x0=int(540-DX/2+(j-cam)*DX); y0=int(by+(j-cam)*DY+oy); a,b=max(0,x0),min(W,x0+DX)
        if a>=b or y0>=H: continue
        y=max(0,y0); f[y:,a:b]=(46,46,54)
        for g0,g1,c in((0,12,(178,180,190)),(12,24,(98,100,110))): f[max(0,y0+g0):max(0,y0+g1),a:b]=c
        if x0>=0: f[y:,x0:x0+8]=(24,24,30)
        for l in range(y0+56,H,44): f[max(0,l):l+4,a:b]=(38,38,45)
    cx,cy=pernas.CW/2-pernas.MX,pernas.CH/2-pernas.MT
    x,y=540+(cx-475)*ESC-cam*DX+tr,by+(cy-1512)*ESC-cam*DY+oy; cola(f,s,x,y,ESC)
    if bate>.12: cola(f,BRILHO,540+tr,by-430*ESC*1.0-90+oy,1.05+.1*np.sin(t*30),0,min(1,bate*.9))
    if h is not None and h<.42: cola(f,texto('AI!',120,(255,255,255),BR),850,850-30*eo(cl(h*3)),back(cl(h*9)),9,1-seg(h,.32,.42))
    return f
def chip(f,s,x,y,t,a):
    k=back(seg(t,a,a+.2))
    c=np.zeros((210,230,4),np.uint8); c[:]=(236,236,240,255); c[:62]=RED+(255,); c[:5]=c[-5:]=c[:,:5]=c[:,-5:]=(12,12,16,255)
    q=c[:,:,:3].copy(); cola2(q,texto(s,78,(16,16,20),(236,236,240)),115,136); c[:,:,:3]=q; cola(f,c,x,y,k,-5)
def cola2(d,s,x,y):
    h,w=s.shape[:2]; x0,y0=x-w//2,y-h//2; a,b=max(0,-x0),max(0,-y0); s=s[b:b+d.shape[0]-max(0,y0),a:a+d.shape[1]-max(0,x0)]; x0,y0=max(0,x0),max(0,y0)
    h,w=s.shape[:2]; al=s[:,:,3:]/255.; q=d[y0:y0+h,x0:x0+w]; q[:]=(s[:,:,:3]*al+q*(1-al)).astype(np.uint8)
# ---------- ácido lático e o teste da esteira (Schwane et al., 1983)
T1,T2,T3=tw('e',2)-.05,tw('num')-.05,tw('o',3)-.06
def acido(t):
    g=np.zeros((480,270,3),np.uint8); g[:]=(20,24,22); g[(YY+XX+t*22).astype(int)%40<20]=(24,30,26); f=up(luz(g,135,250,130,170,(120,190,60),.32))
    cola(f,anim('acido',t),540,1060,5.2*back(seg(t,T1,T1+.25)),5*np.sin(t*9)); a=tw('lático')
    if t>=a: rotulo(f,'NÃO FUI EU!',540,690,t,a,99,64,(16,16,20),(214,240,120))
    return f
def quadros(p,n): return [arte(f'{p}{i:02d}') for i in range(n)]
CORRE=quadros('corre',14); AGACHA=quadros('agacha',13)
TS=[tw('subiu',1),tw('veio',1),tw('subiu',2),tw('veio',2),tw('correndo',2)]
def barra(f,x,y,w,v,cor,nome,t,viva):
    tx=texto(nome,40,(255,255,255),None,800,6); cola(f,tx,x+tx.shape[1]/2-10,y-40); cv2.rectangle(f,(x-6,y-6),(x+w+6,y+62),(8,8,12),-1); cv2.rectangle(f,(x,y),(x+w,y+56),(52,54,64),-1)
    if v>0: cv2.rectangle(f,(x,y),(x+int(w*v),y+56),cor,-1); cv2.rectangle(f,(x,y+6),(x+int(w*v),y+14),tuple(min(255,c+60) for c in cor),-1)
def esteira(t):
    f=np.zeros((H,W,3),np.uint8); f[:]=(18,18,24)
    for p,(y0,y1,nome,inc) in enumerate(((455,985,'NO PLANO',0),(1005,1535,'NA DESCIDA',11))):
        viva=(t<TS[4]) if p==0 else (t>=TS[4]); q=f[y0:y1]; q[:]=(44,48,62) if p==0 else (62,34,40); q[::44]=(q[::44]*1.15).astype(np.uint8)
        pq=parque(t,inc,177); q[:530,:520]=pq[:530,:520]
        cv2.rectangle(q,(520,0),(W,q.shape[0]),(28,28,36),-1)
        i=int(t*17)%len(CORRE); s=CORRE[i]; e=1.72; full=f; cola(full,s,262,y0+q.shape[0]-70-128*e+8,e,-inc*.35)
        cola(f,texto(nome,46,(16,16,20),(236,236,240),800),760,y0+62)
        lv=(eo(seg(t,TS[0],TS[0]+.7))*.92) if p==0 else .05*seg(t,TS[2],TS[2]+.5); dv=.0 if p==0 else eo(seg(t,TS[3],TS[3]+.5))*.95
        barra(f,570,y0+215,390,lv,(150,205,50),'LÁTICO',t,viva); barra(f,570,y0+370,390,dv,BR,'DOR',t,viva)
        a=TS[1] if p==0 else TS[2]; yy=y0+(398 if p==0 else 243)
        if t>=a: cola(f,texto('ZERO' if p==0 else 'NÃO SUBIU',36,(255,255,255),None,800,5),765,yy,back(seg(t,a,a+.2)))
        if not viva and (p==1 or t>=TS[4]): f[y0:y1]=(f[y0:y1]*(.40 if p else .60)).astype(np.uint8)
        cv2.rectangle(f,(0,y0),(W-1,y1),(8,8,12),6)
    return f
# ---------- agachamento e mergulho no músculo

TA=tw('desce'); TM=tw('músculo',1)-.1
def agacha(t):
    f=up(BG); k=sm(seg(t,TA-.05,TM-.1)); i=int(round(k*(len(AGACHA)-1))); e=4.15; cola(f,AGACHA[i],560,1600-128*e+10,e)
    if t>=tw('descida',2):
        z=np.sin(t*12)*16; c=np.zeros((240,150,4),np.uint8); p=np.array([[75,232],[142,140],[100,140],[100,8],[50,8],[50,140],[8,140]]); cv2.fillPoly(c,[p],BR+(255,)); cv2.polylines(c,[p],True,(10,10,14,255),10); cola(f,c,170,1000+z,back(seg(t,tw('descida',2),tw('descida',2)+.2)))
    m=seg(t,TM-.22,TM+.12)
    if m>0:
        r=int(1250*m**1.6); cx,cy=int(540*m+520*(1-m)),int(960*m+1230*(1-m)); mk=np.zeros((480,270),np.uint8); cv2.circle(mk,(cx//4,cy//4),r//4,1,-1); f=np.where(up(mk)[:,:,None],perna(t),f); cv2.circle(f,(cx,cy),r,(255,170,150),10)
    return f
# ---------- dentro da fibra: sarcômeros em fila (Proske e Morgan, 2001). A fibra NÃO se rompe.
TF=tw('cada')-.05; TP=tw('puxão'); TX=tw('esticam'); TL=tw('lugar'); RUINS={(0,2),(1,5),(1,1),(2,3)}
TN=tw('na',tuple(_n(w['text']) for w in PAL if _n(w['text'])=='na').__len__()-1)-.05 # "Na hora"
TC=tw('começa'); TG=tw('substância'); TS2=tw('sensíveis'); TV=tw('volume'); TFIM=tw('por')-.06
_h=np.hypot(*(np.mgrid[0:400,0:400]-200.)); HALO=(np.clip(1-_h/198,0,1)**1.1*190).astype(np.uint8)
# ---------- gráfico ilustrativo
_dd=np.linspace(0,7,281); _q=np.interp(np.linspace(-2,9,441),[-2,0,.4,1,1.6,2,2.6,3.2,4,5,6,7,9],[0,.0,.05,.42,.88,1.04,.97,.70,.40,.17,.05,.0,0]); _k=np.exp(-np.linspace(-2.5,2.5,41)**2); _cv=np.convolve(_q,_k/_k.sum(),'same')[80:361]
curva=lambda d,a=1.:a*np.interp(d,_dd,_cv)
TD=tw('dias'); TE=tw('até')-.06; TB=tw('a',4 if False else 1); TB=tw('parte')-.17; TAP=tw('o',[_n(w['text']) for w in PAL if w['start']<tw('aprende')].count('o'))-.05; TPR=tw('próxima')-.2; TME=tw('melhor'); TSE=tw('sentir')-.2; TNO=tw('nota')
def grafico(t):
    g=np.zeros((480,270,3),np.uint8); g[:]=(22,22,28); g[::16]=(30,30,37); g[:,::16]=(30,30,37); f=up(g); X=lambda d:150+d*112; Y=lambda v:1290-v*560
    fx=seg(t,tw('um'),tw('três')+.2)
    if fx>0: f[690:1290,int(X(1)):int(X(1)+(X(3)-X(1))*eo(fx))]=(74,18,26)
    cv2.line(f,(150,1294),(950,1294),(200,202,212),8); cv2.line(f,(150,690),(150,1294),(200,202,212),8)
    for d in range(1,8): cola(f,texto(str(d),50,(255,255,255),None,800,5),X(d),1345)
    cola(f,texto('DIAS DEPOIS DO TREINO (DESENHO ILUSTRATIVO)',30,(200,202,212),None,700,4),550,1415); cola(f,texto('DOR',42,(255,255,255),RED,800),225,630)
    D=float(np.interp(t,[TFIM,TE,TB,TB+.9],[0,2.3,2.3,7])) if t<TAP else 7; pts=np.array([[X(d),Y(curva(d))] for d in np.linspace(0,D,200)],int); cv2.polylines(f,[pts],False,(255,255,255),20); cv2.polylines(f,[pts],False,BR,12); v=curva(D); nx,ny=X(D),Y(v)
    if t>=TPR:
        D=7*sm(seg(t,TPR,tw('menos',1))); pts=np.array([[X(d),Y(curva(d,.42))] for d in np.linspace(0,D,200)],int)
        for a in range(0,199,8): cv2.polylines(f,[pts[a:a+5]],False,(214,218,230),12)
        rotulo(f,'PRÓXIMA VEZ',700,935,t,TPR+.3,99,48,(16,16,20),(214,218,230)); v=.2; nx,ny=X(D),Y(curva(D,.42))
    cola(f,anim('grita',t,14) if v>.5 else anim('dorme',t,7),min(930,nx+30),ny-110+(np.sin(t*60)*8 if v>.5 else 0),2.2); return f
def nota(t):
    f=up(BG); joia=t>=tw('tá',3)-.05; sp=S['joinha'] if joia else FALA[boca(t)]; e=.86*(1+.03*np.sin(np.pi*seg(t,tw('tá',3)-.05,tw('tá',3)+.2))); cola(f,sp,385,640+768*.86,e)
    a=tw('mais',3) if len([1 for w in PAL if _n(w['text'])=='mais'])>2 else tw('dor',3); k=back(seg(t,a,a+.25))
    if t>=a:
        c=np.zeros((470,430,4),np.uint8); c[:]=(240,238,228,255); c[:86]=(40,40,50,255); c[:7]=c[-7:]=c[:,:7]=c[:,-7:]=(12,12,16,255); q=c[:,:,:3].copy()
        for yy in range(130,440,52): q[yy:yy+3,24:-24]=(198,204,214)
        cola2(q,texto('BOLETIM',50,(255,255,255),(40,40,50),800),215,46); cola2(q,texto('DOR',96,(24,24,30),(240,238,228)),215,190); cola2(q,texto('10',120,BR,(240,238,228)),215,340); c[:,:,:3]=q; b=TNO-.15
        if t>=b:
            s=seg(t,b,b+.26); cv2.line(c,(60,120),(int(60+310*min(1,s*2)),int(120+300*min(1,s*2))),BR+(255,),30)
            if s>.5: cv2.line(c,(370,120),(int(370-310*(s*2-1)),int(120+300*(s*2-1))),BR+(255,),30)
        cola(f,c,800,860,k,6)
    cola(f,texto('Proske 2001 · Nosaka 2002 · Koeda 2023',30,(236,236,240),(14,14,18),600),540,1500); cola(f,texto('Todas as fontes na legenda',30,(236,236,240),(14,14,18),600),540,1552); return f
def boca(t):
    for w in PAL:
        if w['start']<=t<w['end']: return [1,2,1,0][int((t-w['start'])*11)%4]
    return 0
TZ=tw('agora')-.06
# ---------- versão 16 bits das cenas de dentro
def mist(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def camera(t,K):
    for (t0,a),(t1,b) in zip(K,K[1:]):
        if t<t1: return mist(a,b,sm(seg(t,t0,t1)))
    return K[-1][1]
TOL=tw('olha')
def perna(t):
    d=sm(seg(t,TM+.15,tw('tempo',fim=True)-.05)); base=(180,330,1.); T,q,_,_=C16.perna16(t,d,base,0,0)
    z=seg(t,TOL+.05,TF+.02)
    if z>0: q=tuple(q); T,_,_,_=C16.perna16(t,d,mist(base,(q[0],q[1],9.),z**2.2),0,0)
    else:
        es=t>=tw('estica'); a=tw('segura'); T,_,_,_=C16.perna16(t,d,base,1,es,1 if es else .4)
        C16.seta(T,52,300,-1,'ferro',seg(t,a,a+.25),t); C16.seta(T,310,300,1,'verm',seg(t,tw('peso'),tw('peso')+.25),t)
        if t>=a: C16.etiqueta(T,'SEGURA',66,352,None,seg(t,a,a+.2))
        if t>=tw('peso'): C16.etiqueta(T,'PESO',312,240,None,seg(t,tw('peso'),tw('peso')+.2))
        if es: C16.etiqueta(T,'ESTICANDO',112,200,tuple(T.p(*q)),seg(t,tw('estica'),tw('estica')+.35),(255,226,120))
    return T.up()
TAPR=tw('aprende'); TT=tw('tipo')-.1
CAM=[(TF,(180,290,.80)),(TF+.6,(180,290,1.)),(tw('pecinhas'),(180,290,1.05)),(tw('pecinhas')+.5,(180,290,1.42)),(TP,(180,290,1.42)),(TX+.4,(180,290,1.22)),(TL,(180,292,1.28)),(TN,(180,290,1.2)),(TN+.5,(214,232,1.12)),(TC,(190,290,1.06)),(TG,(180,300,1.1)),(TG+.8,(196,278,1.2)),(TS2+.1,(214,236,1.24)),(TS2+.3,(226,214,1.5)),(TT,(222,226,1.34)),(TFIM,(222,226,1.42))]
def dentro(t):
    ac=t>=TS2+.12; E=dict(tensao=sm(seg(t,TP,TP+.35))*(1-sm(seg(t,TL+.2,TL+.6))),dano=eo(seg(t,TX,TX+.75)),tomb=back(seg(t,TL-.3,TL+.15))*(t>TL-.3),forca=float(t<TX),defesa=seg(t,TC-.15,TC+1.7),ngf=seg(t,TG-.15,TG+1.3) if t>=TG-.15 else 0,vida=seg(t,TG+.9,TS2),dor=eo(seg(t,TS2+.12,TS2+.4)),pulso=float(ac))
    T=C16.interior(t,E,camera(t,CAM)); P=T.p
    def et(s,a,b,x,y,alvo,cor=(255,255,255)):
        if a<=t<b: C16.etiqueta(T,s,x,y,alvo and P(*alvo),seg(t,a,a+.3),cor)
    a=tw('pecinhas'); et('SARCÔMERO',a+.1,TP+.1,180,480,(180,353)); et('ESTICOU DEMAIS',TX+.25,TL-.25,180,480,(150,322),(255,226,120)); et('FORA DO LUGAR',TL,TN,180,480,(176,350),(255,226,120))
    et('NERVO CALMO',TN+.35,TC-.1,120,470,(262,172)); et('CÉLULAS DE DEFESA',TC+.45,TG-.15,180,540,(178,372)); et('NGF',TG+.15,TS2-.1,80,470,(150,300),(222,170,255)); et('NERVO SENSÍVEL',TS2+.3,TT,170,470,(262,172),(255,170,120))
    if TC<=t: C16.tempo(T,'HORAS DEPOIS',seg(t,TC,TC+.1))
    if t>=TT:
        n=int(np.interp(t,[TT,TV-.1,tw('alarme',fim=True)],[2,3,10])); c=T.c; cv2.rectangle(c,(62,470),(298,524),(10,4,8),-1); cv2.rectangle(c,(64,472),(296,522),(60,30,44),1)
        for q in range(10): h=8+3*q; cor=((90,210,110) if q<4 else (250,196,40) if q<7 else (230,40,46)) if q<n else (52,40,52); cv2.rectangle(c,(112+q*18,514-h),(112+q*18+12,514),cor,-1); cv2.rectangle(c,(112+q*18,514-h),(112+q*18+12,514-h+2),tuple(min(255,v+50) for v in cor),-1)
        cv2.fillPoly(c,[np.array([[72,490],[82,490],[96,478],[96,512],[82,500],[72,500]])],(240,240,244))
    f=T.up()
    if TS2+.12<=t<TS2+.25: f=cv2.addWeighted(f,.45,np.full_like(f,(255,90,70)),.55,0)
    return f
def aprende(t):
    k=eo(seg(t,TAP+.1,TAP+.7)); T=C16.interior(t,dict(dano=1-k,tomb=1-k,forca=1.,grosso=k,brilho=float(t>TAPR-.1)),(180,290,1.2+.12*seg(t,TAP,TPR)))
    C16.tempo(T,'DIAS DEPOIS',1)
    if t>=TAPR: C16.etiqueta(T,'MAIS PROTEGIDO',180,480,T.p(180+56,340),seg(t,TAPR,TAPR+.3),(170,255,190))
    return T.up()
B16.R['mato']=B16.hx('10301c 1c4a28 2c6a34 46903e 72b44c a4d468'); B16.R['nuvem']=B16.hx('6a90a8 9cc0d0 c4dfe4 e4f2f0 ffffff')
_ceu=B16.hx('3c6c9c 5288b0 70a8c4 94c4d2 bcdeda'); _asf=B16.hx('24242c 32323c 42424e 565664'); _ra=np.random.default_rng(2).uniform(0,1,(640,1400)).astype(np.float32)
def parque(t,inc,h,w=174):
    T=B16.Tela(); q=T.c; y=B16.GY; q[:]=_ceu[np.clip(np.floor(y/110*5+B16.BAY),0,4).astype(int)]; o=t*110
    for i in range(3): T.elip(((i*90-o*.08)%260-30,24+i*13),17,6,'nuvem',0,.1); T.elip(((i*90-o*.08)%260-20,20+i*13),10,6,'nuvem',0,.15)
    ta=np.tan(np.radians(inc)); hz=h-24+(87-B16.GX)*ta
    for c,am,dy,l in((.25,30,34,-.15),(.6,22,16,.05)):
        for i in range(8): x=(i*38+o*c)%304-50; T.elip((x,h-24+(87-x)*ta-dy+am*.7),am,am*.8,'mato',0,l)
    m=y>=hz; n=_ra[:640,(np.arange(360)-int(o))%1400]; q[m]=_asf[np.clip(np.floor(n*2.2+1.2+B16.BAY),0,3).astype(int)][m]; q[(y>=hz)&(y<hz+3)]=(214,216,222); f=((B16.GX-o)%60<26)&(y>=hz+12)&(y<hz+15); q[f]=(240,206,90)
    return cv2.resize(q[:h,:w],None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST)
ROT=[(0,escada),(T1,acido),(T2,esteira),(T3,agacha),(TM+.12,perna),(TF,dentro),(TFIM,grafico),(TE,lambda t:escada(t-TE)),(TB,grafico),(TAP,aprende),(TPR,grafico),(TSE,nota),(TZ,lambda t:escada(t-T))]
SEMFLASH=(0,TM+.12,TF)
def quadro(n):
    t=n/FPS; a,fn=[r for r in ROT if r[0]<=t+1e-9][-1]; f=fn(t)
    if t<T1: chip(f,'SEG' if t<tw('quarta') else 'QUA',225,760,t,tw('segunda') if t<tw('quarta') else tw('quarta')) if t>=tw('segunda') else None
    if a not in SEMFLASH and t-a<.07: f=(f*.55+np.array([255,255,255])*.45).astype(np.uint8)
    legenda(f,t); return f
