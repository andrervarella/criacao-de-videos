# Célula de gordura, receptores, cérebro, fibra, pulmão e osso: tudo por código para a fisiologia sair certa
from base import *
le=lambda n:cv2.resize(cv2.imread(R+'/arte/'+n)[:,:,::-1],(1080,1920),interpolation=cv2.INTER_AREA).copy()
TO,MU,RX,CO=le('torso.jpg'),le('fibra.jpg'),le('raio-x-perna.jpg'),cv2.imread(R+'/arte/corpo.jpg')[:,:,::-1].copy()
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
def celula(f,x,y,r,t,s=0.):   # adipócito: uma gota grande de gordura e o núcleo espremido na borda; murcha, não some
    r=r*(1+.012*np.sin(t*3+s)); C(f,x,y,r+14,(56,16,24)); C(f,x,y,r+5,(226,140,60)); C(f,x,y,r-14,(255,196,70)); C(f,x-r*.1,y-r*.12,r*.78,(255,214,96)); C(f,x-r*.36,y-r*.4,r*.2,(255,246,196)); C(f,x-r*.1,y-r*.58,r*.07,(255,246,196))
    a=.75+s; nx,ny=x+np.cos(a)*(r-6),y+np.sin(a)*(r-6); g=min(r*.26,74)
    for e,c in((g+9,(56,16,24)),(g,(132,64,190)),(g*.5,(186,120,232))): cv2.ellipse(f,((float(nx),float(ny)),(float(e*2),float(e*1.05)),float(np.degrees(a)+90)),c,-1)
def molecula(f,x,y,k=1.,cor=ROXO):   # tirzepatida: cadeia curtinha, a mesma peça com as duas pontas
    for i in range(5): C(f,x+(i-2)*24*k,y+np.sin(i*1.7)*12*k,17*k,(36,10,60))
    for i in range(5): C(f,x+(i-2)*24*k,y+np.sin(i*1.7)*12*k,12*k,cor if i%2 else (226,176,255))
def gota(f,x,y,r=16): C(f,x,y,r+6,(80,34,10)); C(f,x,y,r,OURO); C(f,x-r*.3,y-r*.3,r*.35,(255,250,214))
def sozinha(t,p):   # a molécula chega na célula e nada derrete
    f=FG.copy(); celula(f,540,960,330,t)
    for i in range(7):
        a=i*.9+.3; d=430+(1-eo(min(1,max(0,p*1.4-i*.05))))*600+np.sin(t*5+i)*14; molecula(f,540+np.cos(a)*d,960+np.sin(a)*d*.95,1.5)
    return f
CEL=[(250,560,215),(690,470,235),(960,860,190),(470,900,205),(170,1020,170),(760,1080,170)]
def despensa(t,abre,murcha=0.):   # as células soltam gordura no vaso de sangue
    f=FG.copy(); [celula(f,x,y,r*(1-.30*murcha),t,i) for i,(x,y,r) in enumerate(CEL)]
    cv2.rectangle(f,(0,1310),(1080,1520),(60,8,22),-1); cv2.rectangle(f,(0,1326),(1080,1504),(176,24,40),-1); cv2.rectangle(f,(0,1326),(1080,1350),(226,66,70),-1)
    for i in range(7): x=(i*190+t*260)%1330-120; y=1420+np.sin(i*2.1)*42; cv2.ellipse(f,((float(x),float(y)),(92.,58.),0.),(110,8,24),-1); cv2.ellipse(f,((float(x),float(y)),(74.,42.),0.),(236,64,60),-1)
    r=np.random.default_rng(4)
    for i in range(34):
        q=CEL[i%6]; f0=r.random(); b=r.normal(0,60); 
        if i/34>abre: continue
        p=(t*.45+f0)%1; y0=q[1]+q[2]*.8
        if p<.55: k=p/.55; x,y=q[0]+b*k,y0+(1415-y0)*k*k
        else: k=(p-.55)/.45; x,y=q[0]+b+k*620,1415+np.sin(k*9+i)*28
        gota(f,x,y,15)
    return f
def uma(t,k):   # uma célula só, murchando
    f=FG.copy(); celula(f,540,960,370*(1-.36*k),t); r=np.random.default_rng(2)
    for i in range(16): a=r.random()*6.28; p=(t*.8+r.random())%1; gota(f,540+np.cos(a)*(330+420*p)*(1-.15*k),960+np.sin(a)*(330+420*p)*(1-.15*k),14)
    return f
def receptor(t,h,m):   # duas fechaduras diferentes: os dois hormônios encaixam; a tirzepatida encaixa nas duas. h e m de 0 a 1
    f=FR.copy(); y=1130
    for i in range(28): x=i*40+18+np.sin(t*2+i)*3; [ (C(f,x,y+d,17,(30,16,60)),C(f,x,y+d,13,(240,150,120))) for d in(120,250)]; cv2.line(f,(int(x),y+136),(int(x),y+234),(190,96,110),9)
    for x,cor,tri in((300,AZ,0),(780,VE,1)):
        on=max(h*(m<=0),seg(m,.75,1)); 
        if on>0: luz(f,x,y+20,190,cor,.75*on); luz(f,x,y+420,120,OURO,.8*on)
        cv2.rectangle(f,(x-104,y-40),(x+104,y+330),(18,8,40),-1); cv2.rectangle(f,(x-92,y-28),(x+92,y+318),tuple(int(c*.62) for c in cor),-1); cv2.rectangle(f,(x-92,y-28),(x-62,y+318),cor,-1)
        P=np.array([(x-66,y-44),(x+66,y-44),(x,y+72)]); (cv2.fillPoly(f,[P],(18,8,40)) if tri else C(f,x,y-28,62,(18,8,40)))
        def peca(yy,c,nome):
            q=np.array([(x-54,yy-44),(x+54,yy-44),(x,yy+52)])
            if tri: cv2.fillPoly(f,[(q-[x,yy])*1.2//1+[x,yy]] if 0 else [q.astype(np.int32)],c); cv2.polylines(f,[q.astype(np.int32)],True,(18,8,40),9)
            else: C(f,x,yy,58,(18,8,40)); C(f,x,yy,49,c)
            luz(f,x-14,yy-18,16,(255,255,255),.8)
        if m<=0: peca(int(y-28-(1-eo(h))*620),cor,'')
        else:
            peca(int(y-28-eo(seg(m,0,.3))*900),cor,'') if m<.3 else None
            yy=int(y-28-(1-eo(seg(m,.2,.8)))*760); 
            for j in range(4): C(f,x+(np.sin(j*1.6+t*3)*16),yy-84-j*36,20,(36,10,60)); C(f,x+(np.sin(j*1.6+t*3)*16),yy-84-j*36,14,(226,176,255) if j%2 else ROXO)
            peca(yy,ROXO,'')
    return f
K=1.875
def intestino(t,p):   # o intestino solta os dois hormônios, que sobem
    f=TO.copy(); luz(f,540,1290,250,(255,190,120),.5+.2*np.sin(t*8),190); r=np.random.default_rng(3)
    for i in range(30):
        q=(t*.75+r.random())%1; x0,y0=540+r.normal(0,120),1300+r.normal(0,90)
        if i/30>p*1.5: continue
        x=x0+(540-x0)*q; y=y0-q*1300; cor=AZ if i%2 else VE
        if i%2: C(f,x,y,20,(16,10,40)); C(f,x,y,14,cor)
        else: P=np.array([(x-20,y-16),(x+20,y-16),(x,y+20)]).astype(np.int32); cv2.fillPoly(f,[P],cor); cv2.polylines(f,[P],True,(16,10,40),6)
    return f
# cabelo de verdade da perua (recortado da arte dela) no corpo de raio X, medidas na arte original de 1152x2048
def _cabelo():
    f=CO.copy(); P=cv2.imread(R+'/arte/perua-forte.jpg')[:,:,::-1][:640,60:960]; h=cv2.cvtColor(P,cv2.COLOR_RGB2HSV); m=(((h[:,:,0]<9)|(h[:,:,0]>168))&(h[:,:,1]>190)&(h[:,:,2]>90)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); j=1+np.argmax(st[1:,4]); m=(l==j).astype(np.uint8); m=cv2.dilate(m,np.ones((7,7),np.uint8)); x,y,w,g,_=st[j]
    e=430/w; P=cv2.resize(P[y:y+g,x:x+w],None,fx=e,fy=e,interpolation=cv2.INTER_AREA); m=cv2.resize(m[y:y+g,x:x+w],(P.shape[1],P.shape[0]))>0; H_,W_=P.shape[:2]; X,Y=581-W_//2,int(28)
    yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]]; dentro=(((xx-581)/100.)**2+((yy-222)/122.)**2)<1
    q=f[Y:Y+H_,X:X+W_]; k=m&~dentro[Y:Y+H_,X:X+W_]; q[k]=P[k]
    pret=(CO.max(2)<60)&dentro&(yy<215)&(np.abs(CO.astype(int)-CO[5,5]).sum(2)>12); f[pret]=(150,14,60)
    return f
CB=_cabelo()
def cabeca(t,calma,sinal=1.):   # o recado sobe e a região da fome (hipotálamo) sossega
    f=CB.copy(); hx,hy=581,205
    q=f[0:900]; e=2.05; f=cv2.warpAffine(f,np.float32([[e,0,540-581*e],[0,e,760-205*e]]),(1080,1920),flags=cv2.INTER_CUBIC,borderValue=tuple(int(v) for v in CO[5,5]))
    X,Y=540,760+int((198-205)*e); p=.6+.4*np.sin(t*14); luz(f,X,Y,74,(255,60,40),(1-calma)*(1.2+.5*p)); luz(f,X,Y,90,(90,255,170),calma*1.1)
    if sinal>0:
        for i in range(12):
            for s in(-1,1): k=(t*.7+i/12)%1; x=540+s*(56-20*k); y=1500-k*690; (C(f,x,y,17,(16,10,40)),C(f,x,y,12,ROXO))
    return f
def barra(f,k,nome,t,x=930,y0=560,y1=1240,cor=None):   # coluna de nível, 0 a 1
    cor=cor or ((240,60,50) if k>.5 else (70,210,120)); bloco(f,x-54,y0-12,x+54,y1+12,(20,12,30)); bloco(f,x-42,y0,x+42,y1,(52,44,78)); h=(y1-y0)*max(.03,min(1,k)); bloco(f,x-42,y1-h,x+42,y1,cor); bloco(f,x-42,y1-h,x-24,y1,tuple(min(255,c+50) for c in cor)); [bloco(f,x-54,y0+(y1-y0)*i/8,x-30,y0+(y1-y0)*i/8+6,(255,255,255)) for i in range(1,8)]; cola(f,texto(nome,7,(255,255,255),(20,12,30)),x-10-(10 if len(nome)>4 else 0),y0-80)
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
def pulmao(t,p):   # o gás carbônico sai do sangue para o pulmão e sobe pela garganta
    s=np.sin(t*4.2)*.5+.5; g=1+.05*s; f=cv2.warpAffine(TO,np.float32([[1.18,0,540*(1-1.18)],[0,1.18,60]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for x in(372,708): luz(f,x,640,150*g,(130,210,255),.55+.3*s,250*g)
    r=np.random.default_rng(8); S=texto('CO2',5,(20,40,70),None)
    for i in range(18):
        q=(t*.55+r.random())%1; x0,y0=(372 if i%2 else 708)+r.normal(0,70),620+r.normal(0,130); k=min(1,q/.45); 
        if q<.45: x,y=x0+(540-x0)*k**2,y0+(400-y0)*k
        else: k=(q-.45)/.55; x,y=540+np.sin(k*7+i)*(20+60*k),400-k*520
        C(f,x,y,46,(20,40,90)); C(f,x,y,39,(196,234,255)); cola(f,texto('CO2',4,(20,50,100),(196,234,255)),x,y)
    return f
FE=(270,418),(866,752); _g=np.random.default_rng(12); FUR=[(_g.uniform(.1,.9),_g.uniform(-.62,.62),_g.uniform(5,11)) for _ in range(46)]
def osso(t,perde,trinca=0.,cai=0.):   # fêmur: o osso fica mais poroso; na queda, trinca
    f=RX.copy(); a,b=np.array(FE[0],float),np.array(FE[1],float); u=(b-a)/np.hypot(*(b-a)); n=np.array((-u[1],u[0])); L=np.hypot(*(b-a))
    for i,(p,o,r) in enumerate(FUR):
        k=max(0,min(1,perde*1.6-i/46*.6))
        if k>0: q=a+u*L*p+n*o*44; C(f,*q,r*k+4,(176,140,86)); C(f,*q,r*k,(120,84,56))
    if perde>0 and trinca<=0:
        r=np.random.default_rng(5)
        for i in range(16):
            q=(t*.7+r.random())%1; P=a+u*L*r.uniform(.15,.85)+n*(-40-q*230)
            if i/16<perde: bloco(f,P[0]-12,P[1]-12,P[0]+12,P[1]+12,(40,60,70)); bloco(f,P[0]-7,P[1]-7,P[0]+7,P[1]+7,(255,255,250))
    if trinca>0:
        m=a+u*L*.52; P=[m+n*(-66+i*132/7)+u*(26 if i%2 else -26) for i in range(8)]; P=P[:max(2,int(8*trinca))]; P=np.array(P).astype(np.int32)
        cv2.polylines(f,[P],False,(24,8,20),30); cv2.polylines(f,[P],False,(255,60,50),12); luz(f,*m,120,(255,50,40),.3+.15*np.sin(t*16))
    return tela(f,1.62,.52,.315)
AMC=np.zeros((1920,1080,3),np.uint8); [AMC.__setitem__(slice(i*213,(i+1)*213),k) for i,k in enumerate((ROXO,AZ,VE,OURO,(255,250,214),(226,176,255),(240,60,50),(196,234,255),(255,255,255),(20,12,30)))]

AP=le('aplica.jpg'); PX_,PY_=482.,1452.   # ponta da caneta
def aplica(t,t0,espalha=0.):   # t0: instante do clique. O dedo afunda o botão, a mão empurra e a barriga balança
    u=t-t0; k=eo(seg(u,-.12,0))*(1-.6*seg(u,.9,1.2)); treme=np.sin(t*46)*3*seg(u,-.6,-.12)*(1-seg(u,-.12,0)); g=np.exp(-((XX-470)/95)**2-((YY-945)/75)**2); mao=np.exp(-((XX-430)/210)**2-((YY-1210)/330)**2)
    r=np.sqrt((XX-PX_)**2+(YY-PY_)**2); b=np.clip((YY-1130)/160,0,1)*np.clip((1760-YY)/140,0,1); onda=0 if u<0 else 20*np.exp(-u*2.6)*np.sin(r/52-u*24)*np.exp(-r/430)*b
    dy=20*k*g+(10*k+treme)*mao+onda+np.sin(t*5)*3*b; dx=(0 if u<0 else 11*np.exp(-u*2.6)*np.sin(u*30))*b*(1-mao)
    f=cv2.remap(AP,(XX-dx).astype(np.float32),(YY-dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if espalha>0:
        luz(f,PX_,PY_+170,250*espalha,(186,96,255),.42,100*espalha); q=np.random.default_rng(11)
        for i in range(12):
            a=np.pi*(.04+.92*(i+.5)/12); d=(120,215,310)[i*2%3]*eo(min(1,espalha*1.15)); molecula(f,PX_+np.cos(a)*d*1.25,PY_+45+np.sin(a)*d*.75+np.sin(t*6+i)*6,.95)
    return f
# ---- cenas novas (proteína e episódios)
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
def estomago(t):   # a comida demora mais para sair
    f=TO.copy(); r=np.random.default_rng(9); cor=[(222,150,70),(196,70,50),(120,170,70),(240,206,130)]
    for i in range(44):
        a=r.random()*6.28; d=r.random()**.5; x=725+np.cos(a)*62*d+np.sin(t*3+i)*4; y=955+np.sin(a)*88*d+np.cos(t*2.6+i)*4; C(f,x,y,15,(70,20,20)); C(f,x,y,11,cor[i%4])
    q=(t*.22)%1; P=np.array([(690,1030),(610,1068),(520,1062),(462,1090),(455,1160)],float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; x,y=np.interp(q*L[-1],L,P[:,0]),np.interp(q*L[-1],L,P[:,1]); C(f,x,y,16,(70,20,20)); C(f,x,y,12,cor[0])
    return tela(f,1.95,.60,.515)
def agua(t):
    f=FR.copy(); r=np.random.default_rng(5)
    for i in range(26):
        x=r.uniform(60,1020); y=(r.uniform(0,2100)+t*620)%2100-90; s=r.uniform(20,46)
        for q,c in((s+8,(10,24,60)),(s,(84,180,255))): C(f,x,y,q,c); cv2.fillPoly(f,[np.array([(x-q*.86,y-q*.4),(x+q*.86,y-q*.4),(x,y-q*2.1)]).astype(np.int32)],c)
        C(f,x-s*.3,y-s*.1,s*.24,(236,250,255))
    return f
def enche(t,k):   # a célula murcha enche de novo se a pessoa para tudo
    f=FG.copy(); r=np.random.default_rng(2); R=370*(.64+.36*k)
    for i in range(18): a=r.random()*6.28; p=1-(t*.8+r.random())%1; gota(f,540+np.cos(a)*(R*.8+420*p),960+np.sin(a)*(R*.8+420*p),14)
    celula(f,540,960,R,t); return f
def dez(t,k):   # de cada 10 quilos: 7,5 de gordura e 2,5 de massa magra
    f=FG.copy()
    for i in range(10):
        if i/10>=k: continue
        x,y=540+(i%2*2-1)*150,1440-(i//2)*190; C(f,x,y,90,(40,12,24)); C(f,x,y,80,(255,200,74)); C(f,x-26,y-28,20,(255,244,196))
        if i>=8: C(f,x,y,80,(214,44,60)); C(f,x-26,y-28,20,(255,170,170))
        if i==7: cv2.ellipse(f,(x,y),(80,80),0,-90,90,(214,44,60),-1)
    return f
def osso_bem(t,k):   # cálcio chegando e o osso ficando mais cheio
    f=RX.copy(); a,b=np.array(FE[0],float),np.array(FE[1],float); u=(b-a)/np.hypot(*(b-a)); n=np.array((-u[1],u[0])); L=np.hypot(*(b-a)); r=np.random.default_rng(5)
    for i,(p,o,q) in enumerate(FUR):
        s=max(0,1-k*1.25*(1-i/70))*q; w=a+u*L*p+n*o*44
        if s>1.5 and i<30: C(f,*w,s+4,(176,140,86)); C(f,*w,s,(120,84,56))
    for i in range(16):
        q=1-(t*.7+r.random())%1; P=a+u*L*r.uniform(.15,.85)+n*(-30-q*240); bloco(f,P[0]-12,P[1]-12,P[0]+12,P[1]+12,(40,60,70)); bloco(f,P[0]-7,P[1]-7,P[0]+7,P[1]+7,(255,255,250))
    return tela(f,1.62,.52,.315)
ME_=le('mesa.jpg'); FOCO=dict(ovo=(469,1387),frango=(881,1490),peixe=(400,1690),feijao=(150,1350),tudo=(540,960))
def mesa(t,alvo='tudo',z=1.):   # ela leva o garfo e balança de leve; a câmera vai em cada comida
    g=np.exp(-((XX-240)/150)**2-((YY-790)/190)**2); c=np.exp(-((XX-560)/420)**2-((YY-420)/420)**2); dy=-(16*np.sin(t*4.2)*g)+5*np.sin(t*2.1)*c; dx=10*np.sin(t*4.2)*g+7*np.sin(t*2.1)*c
    f=cv2.remap(ME_,(XX-dx).astype(np.float32),(YY-dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); x,y=FOCO[alvo]; return tela(f,z,x/1080,y/1920)
