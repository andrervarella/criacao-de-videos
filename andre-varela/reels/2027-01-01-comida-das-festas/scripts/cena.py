# Comida das festas: a da balança (10) e o do bochechão (7)
from comum import *
from viva import Viva
VE=(214,24,36); AZ=(28,96,190); LAR=(214,104,20); BR=(255,255,255); RX=(96,40,160)
PE=D('foi')-.05; PL=D('o',D('peru'))-.05; PN=D('o',D('pernil'))-.05; CL=D('calma')-.05; KC=D('pra')-.05; RB=D('isso')-.05; QE=D('então')-.05; AG=D('muita')-.05; SL=D('fora')-.05; PS=D('e',SL)-.05; MA=D('mas')-.05; IN=D('a',D('caminho'))-.05; CE=D('e',D('sangue'))-.05; DO=D('e',D('incha'))-.05; GU=D('a',D('rabanada',DO))-.05; SA=D('e',D('guardada',GU))-.05; AR=D('e',D('dias'))-.05; FO=D('só',AR)-.05; QM=D('quem')-.05; CV=D('é',D('ceia',QM))-.05; MN=D('manda')-.05
ida=lambda t,v=1.,a=0.,b=4.9:a+(lambda q:q if q<b-a else 2*(b-a)-q)((t*v)%(2*(b-a)))
p_=lambda x,y,rx,ry,ax,ay,q,v,f=0:(x*2.4,y*2.4,rx*2.4,ry*2.4,ax,ay,q,v,f)
L_=lambda L,r,ax,ay,q,v:[p_(x,y,r,r,ax*(1 if i%2 else -1),ay,q,v+.35*(i%4),i*1.37) for i,(x,y) in enumerate(L)]
CEI=Viva(R+'/arte/ceia.jpg',[p_(240,230,150,120,5,0,.05,8),p_(190,520,130,70,0,0,.02,3)])
RAB=Viva(R+'/arte/rabanada.jpg',[p_(240,300,110,330,22,0,0,2.4),p_(95,350,70,90,8,0,.05,10),p_(390,390,90,90,6,0,.05,5,1)])
TRE=Viva(R+'/arte/treino.jpg',[p_(130,210,120,150,8,0,.03,4),p_(80,480,90,80,0,-22,0,4),p_(345,235,130,110,5,0,.04,6,1)])
CAR=Viva(R+'/arte/carnaval.jpg',[p_(240,310,160,110,6,0,.05,8),p_(200,120,190,130,20,0,.02,3),p_(345,500,110,110,0,0,.03,8,1)])
BAL=Viva(R+'/arte/balanca.jpg',[p_(250,130,120,140,8,0,.05,13),p_(160,420,90,160,6,0,0,11,1)])
AGU=Viva(R+'/arte/agua.jpg',L_([(110,112),(373,122),(150,300),(362,380),(125,540),(358,635)],46,7,14,.06,6)+L_([(45,118),(148,55),(125,160),(182,120),(305,145),(368,185),(438,135),(90,325),(165,360),(222,305),(300,405),(375,435),(438,390),(60,545),(150,595),(210,540),(280,645),(380,690),(440,635)],27,9,17,.05,8))
INT=Viva(R+'/arte/intestino.jpg',L_([(55,105),(110,145),(190,208),(245,325)],48,12,24,.06,9)+[p_(355,520,66,66,16,-16,.03,3),p_(380,690,100,100,20,-16,.03,2.6,1),p_(422,410,45,45,12,-12,.03,3.4,2)]+L_([(280,580),(225,735),(330,800),(440,560)],40,12,8,.03,2))
ENG=Viva(R+'/arte/engole.jpg',L_([(75,65),(120,110),(180,170),(245,252),(195,320)],42,10,26,.06,10)+L_([(50,400),(55,550),(455,420),(415,605)],62,8,18,.05,7))
ESP=Viva(R+'/arte/espera.jpg',[p_(300,160,120,110,7,0,.05,11),p_(340,290,110,110,0,0,.03,11,1)]+L_([(20,245),(98,255),(172,238)],38,12,18,.05,9)+L_([(55,555),(142,545),(238,560),(342,555),(430,565)],50,5,0,.04,2.3))
MUR=Viva(R+'/arte/murcha.jpg',L_([(85,215),(55,265),(112,320),(198,390),(258,480),(340,560),(402,635)],42,10,26,.06,9))
PUL=Viva(R+'/arte/pulmao.jpg',L_([(255,50),(140,95),(330,130),(212,135),(260,180),(115,25),(368,25)],44,16,-26,.05,4)+L_([(128,705),(195,760),(228,655),(290,700),(370,742)],42,12,24,.06,8))
def infla(f,cx,cy,rx,ry,g):   # aumenta (g>0) ou murcha (g<0) só um bichinho
    cx,cy,rx,ry=cx*2.4,cy*2.4,rx*2.4,ry*2.4; h,w=f.shape[:2]; gy,gx=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot((gx-cx)/rx,(gy-cy)/ry); k=np.clip((1.55-d)/.6,0,1); k=k*k*(3-2*k)*g/(1+g)
    return cv2.remap(f,(gx-(gx-cx)*k).astype(np.float32),(gy-(gy-cy)*k).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def gancho(t): k=sm(seg(t,D('deu')-.1,D('três')+.3)); return c('balanca',ida(t),1.5-.45*k,.45-.05*k,.16+.3*k)
def peru(t): return tela(CEI(t-PE),1.9+.1*seg(t,PE,PL),.42,.62)
def pernil(t): return tela(CEI(t-PE),2.1+.1*seg(t,PL,PN),.24,.75)
def panetone(t): k=sm(seg(t,D('café')-.1,D('almoço'))); return tela(CEI(t-PE),2.1,.86,.55) if t<D('café')-.1 else c('ceia',ida(t-D('café')),1.35-.3*k,.5,.25)
def calma(t): return tela(TRE(t-CL),1.95-.2*seg(t,CL,KC),.3,.24)
def conta(t): k=sm(seg(t,KC,RB)); return tela(CEI(t-KC),1.55-.1*k,.35+.25*k,.72)
def torre(t): k=sm(seg(t,RB,D('por',RB)+.3)); j=sm(seg(t,D('por',RB)+.3,QE)); return tela(RAB(t-RB),1.75-.72*j,.5,.78-.55*k+.27*j)
def duvida(t): k=sm(seg(t,QE,AG)); return c('balanca',ida(t-QE,1.,1.,4.9),1.1+1.1*k,.45,.5+.42*k)
def agua(t): k=sm(seg(t,AG,AG+1)); j=sm(seg(t,D('cada')-.2,D('cada')+.5)); return tela(AGU(t-AG),1.7-.66*k+.85*j,.3+.2*k-.2*j,.3+.1*k+.22*j)
def sal(t): return tela(CEI(t-SL),2.0+.15*seg(t,SL,PS),.25,.75)
def passando(t): return c('ceia',ida(t-PS,1.,1.,4.9),1.05+.08*seg(t,PS,MA),.5,.3)
def mergulho(t): k=sm(seg(t,D('olha')-.05,IN)); return c('balanca',ida(t-MA,1.,.5,4.9),1.7-.3*(1-k)+2.6*k,.42-.07*k,.18+.16*k)
def intestino(t): k=sm(seg(t,IN+.3,D('sangue')+.1)); return tela(INT(t-IN),1.75-.15*k,.3+.5*k,.15+.58*k)
def engole(t):
    u=t-CE; f=ENG(u); g=.05*np.sin(u*9)*(t>D('engole')-.1)+.36*back(seg(t,D('incha')-.1,D('incha')+.35)) if t>D('incha')-.1 else .04*np.sin(u*9)*(t>D('engole')-.1)
    if abs(g)>.004: f=infla(f,250,475,190,170,g)
    k=sm(seg(t,D('célula')-.3,D('engole'))); j=sm(seg(t,D('incha')-.1,D('incha')+.4)); return tela(f,1.7-.35*k-.08*j,.3+.2*k,.2+.28*k)
def doce(t): return tela(ESP(t-DO),1.5-.15*seg(t,DO,GU),.45,.2)
def guardada(t): k=sm(seg(t,GU,GU+.5)); return tela(ESP(t-DO),1.35+.25*k,.45+.05*k,.2+.48*k)
def murcha(t):
    u=t-SA; g=-.24*sm(seg(t,D('gastando'),D('conta'))); f=MUR(u); f=infla(f,315,180,150,125,g+.02*np.sin(u*6)); k=sm(seg(t,SA+.2,D('quinhentas'))); return tela(f,1.6-.55*k,.55-.05*k,.18+.25*k)
def pulmao(t):
    u=t-AR; g=.055*np.sin(u*2.9); f=infla(infla(PUL(u),110,470,95,190,g),365,470,95,190,g); k=sm(seg(t,D('pelo',AR)-.2,D('solta'))); return tela(f,1.05+.35*k,.5,.5-.32*k)
def fome(t):
    a=sm(seg(t,D('come',FO)-.15,D('come',FO)+.3)); b=sm(seg(t,D('volta')-.1,D('treino',FO))); return tela(TRE(t-FO),1.04+.95*a-.55*b,.5+.32*a-.62*b,.4+.15*a-.05*b)
def ceia(t): return c('ceia',ida(t-QM,1.,0,4.9),1.25-.18*seg(t,QM,CV),.5,.25)
def carnaval(t): k=eo(seg(t,CV,CV+.35)); return brilho(tela(CAR(t-CV),1.5-.45*k,.5,.3),t,40)
def manda(t): k=sm(seg(t,MN,T)); return brilho(tela(CAR(t-CV),1.1+.5*k,.5+.1*k,.35+.1*k),t,40)
rg_=np.random.default_rng(4).uniform(size=(70,4)); CF=[(255,90,120),(90,220,140),(255,214,80),(120,150,255),(230,120,255)]
def brilho(f,t,n):   # confete caindo
    for i,(a,b,d,e) in enumerate(rg_[:n]):
        k=(t*(.18+.12*e)+a)%1; x=int(b*1080+40*np.sin(t*2+d*9)); y=int(k*2000)-40; s=int(7+7*e); w=max(2,int(s*abs(np.sin(t*6+a*9)))); q=f[max(0,y-s):max(0,y+s),max(0,x-w):max(0,x+w)]; q[:]=CF[i%5]
    return f
ROT=[(0,gancho),(PE,peru),(PL,pernil),(PN,panetone),(CL,calma),(KC,conta),(RB,torre),(QE,duvida),(AG,agua),(SL,sal),(PS,passando),(MA,mergulho),(IN,intestino),(CE,engole),(DO,doce),(GU,guardada),(SA,murcha),(AR,pulmao),(FO,fome),(QM,ceia),(CV,carnaval),(MN,manda)]
PAL_={}
TEC=[(KC+.9,RB,'EXCEDENTE CALÓRICO','comer mais do que gasta'),(D('enchem'),D('cada'),'GLICOGÊNIO','o carboidrato guardado'),(D('intestino'),CE,'QUILOMÍCRON','o barquinho da gordura'),(CE+.5,DO,'ADIPÓCITO','a célula de gordura'),(DO+.9,GU,'MITOCÔNDRIA','queima o doce primeiro'),(D('gastando')-.05,D('quinhentas')-.05,'DÉFICIT CALÓRICO','gastar mais do que come'),(AR+.4,FO,'GÁS CARBÔNICO','a gordura queimada sai no ar')]
def extra(f,nome,t):
    if nome=='gancho' and t>=D('três')-.05: chip(f,f"+{min(3,1+int(3*seg(t,D('três')-.05,D('quilos')+.1)))} KG",540,1480,VE,t,D('três')-.05,12)
    for n,s,t0 in(('peru','PERU?',PE),('pernil','PERNIL?',PL)):
        if nome==n: chip(f,s,540,260,LAR,t,t0,12)
    if nome=='panetone':
        i=sum(t>=D(p,PN)-.05 for p in('café','almoço','janta')); chip(f,['PANETONE?','NO CAFÉ','NO ALMOÇO','E NA JANTA'][i],540,140,LAR if i<3 else VE,t,PN if i==0 else D(('café','almoço','janta')[i-1],PN)-.05,10)
    if nome=='conta':
        v=int(7700*sm(seg(t,D('sobrar'),D('calorias')+.3))); 
        if t>=D('sobrar'): chip(f,f'{v:,}'.replace(',','.')+' KCAL',540,300,VE if v>=7700 else RX,t,D('sobrar'),12)
        if t>=D('calorias')+.3: cola(f,texto('= 1 KG DE GORDURA',6,BR,ESC),540,470)
    if nome=='torre' and t>=D('dois')-.05: chip(f,'2,6 KG DE RABANADA',540,1640,LAR,t,D('dois')-.05,8)
    if nome=='agua':
        if t>=D('cada')-.05: cola(f,texto('1 G GUARDADO',6,AMAR,ESC),540,1572)
        if t>=D('três',AG)-.05: chip(f,'+ 3 G DE ÁGUA',540,1745,AZ,t,D('três',AG)-.05,8)
    if nome=='sal': chip(f,'SAL SEGURA ÁGUA',540,1600,AZ,t,D('sal')-.05,8)
    if nome=='passando': chip(f,'AINDA TÁ PASSANDO',540,1640,LAR,t,D('ainda')-.05,7)
    if nome=='murcha':
        if t>=D('quinhentas')-.05: chip(f,'-500 KCAL POR DIA',540,1560,VD,t,D('quinhentas')-.05,8)
        if t>=D('um',D('conta'))-.05: chip(f,'1 KG EM UNS 15 DIAS',540,1690,AZ,t,D('um',D('conta'))-.05,7)
    if nome=='carnaval': chip(f,'RESTO DA CEIA',540,1640,VE,t,D('resto')-.05,9)
def leg(nome,t):
    return dict(gancho=1290,peru=1330,pernil=1330,panetone=1330,calma=1400,conta=1330,torre=1440,duvida=420,agua=1350,sal=1400,passando=1440,mergulho=1400,intestino=1400,engole=1340,doce=1400,guardada=1480,murcha=1380,pulmao=1330,fome=1480,ceia=1400,carnaval=1440,manda=1480)[nome]
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg)
assert all(a[0]<b[0] for a,b in zip(ROT,ROT[1:])),[(round(r[0],2),r[1].__name__) for r in ROT]
