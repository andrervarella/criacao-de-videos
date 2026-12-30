# Mil abdominais secam a barriga? Projeto verão (protagonista) e a Blogueira
from comum import *
BAR=D('e'); BLO=D('a',D('aí')); SER=D('será'); BOR=D('bora'); TRE=D('o',BOR); SOQ=D('só',TRE); EMB=D('embaixo'); GOR=D('a',EMB); COB=D('igual'); FOR=D('você',COB); MAS=D('mas',FOR); BER=D('o',D('lá')); EAG=D('e',BER); PQ=D('e',D('gordura',EAG)); NPU=D('porque'); SAI=D('ela',D('direto')); CAI=D('cai',SAI); ENE=D('e',CAI); ORD=D('e',D('energia')); ISS=D('isso',ORD); CAD=D('cada'); ROS=D('um',CAD); PER=D('outro',ROS); BA2=D('outro',PER); ENT=D('então'); GAS=D('gastar'); MUS=D('musculação'); CAM=D('caminhada'); PRO=D('e',CAM+1.); INU=D('abdominal',PRO); NAD=D('nada'); DEI=D('ele',NAD); AFI=D('e',DEI); APA=D('é',AFI); MAN=D('manda'); PIZ=D('e',MAN)
ida=lambda t,v=1.: (lambda q:q if q<3.9 else 7.8-q)((t*v)%7.8)   # vai e volta no clipe, sem salto
def abdo(t): return c('dupla',.55+t*1.25,1.02+.10*seg(t,0,BAR),.5,.42)
def balanca(t): return c('barriga',.15+(t-BAR)*1.1,1.75,.5,.33)
def blogueira(t): return c('dupla',.2+(t-BLO)*1.,2.25+.12*seg(t,BLO,SER),.76,.13)
def sera(t): return c('barriga',np.interp(t,(SER,BOR),(3.1,3.9)),2.3,.5,.10)
def entra(t): return tela(IMG['barriga'],1.7*np.exp(2.3*seg(t,BOR,TRE)**2.2),.5,.375)
def musculo(t): return c('corte',ida(t-TRE,1.15),1.42-.08*seg(t,TRE,SOQ),.5,.86)
def embaixo(t): return c('corte',ida(t-TRE,1.15),1.34-.32*sm(seg(t,SOQ,EMB)),.5,.86-.36*sm(seg(t,SOQ,EMB)))
def porcima(t): return c('corte',ida(t-TRE),1.02+.38*sm(seg(t,GOR,GOR+.4)),.5,.5-.30*sm(seg(t,GOR,GOR+.4)))
def cobertor(t): return c('corte',ida(t-TRE),1.4-.38*sm(seg(t,COB,COB+.4)),.5,.2+.3*sm(seg(t,COB,COB+.4)))
def forte(t): k=.03*np.sin((t-FOR)*16); return c('corte',ida(t-TRE,1.3),1.3+k,.5,.88)
def continua(t): return c('corte',ida(t-TRE),1.3,.5,.18)
def berra(t): return c('corte',ida(t-BER+.7,1.3),1.35+.45*seg(t,BER,EAG)+.02*np.sin(t*60),.5,.86,8*np.sin(t*71),8*np.sin(t*83))
def nemai(t): return c('corte',np.interp(t,(EAG,PQ),(0,2.2)),1.75+.1*seg(t,EAG,PQ),.27,.36)
def lado(t): return c('corte',ida(t-PQ),1.05,.5,.52)
def naopula(t):
    f=c('corte',ida(t-PQ),1.05,.5,.52); r=np.random.default_rng(8)   # gotas tentam descer e voltam na membrana
    for i in range(12): p=((t-NPU)*1.0+r.random())%1; x=r.uniform(120,960); y=1070-300*abs(2*p-1)**1.; gota(f,x+(p-.5)*70,y,20)
    return f
def sai(t): return c('acorda',.1+(t-SAI)*1.6,1.03+.10*sm(seg(t,SAI,CAI)),.5,.45)
def sangue(t): return c('carona',.2+(t-CAI)*1.3,1.04,.5,.5)
def usa(t): return c('espalha',np.interp(t,(ENE,ORD),(.1,3.8)),1.03+.05*seg(t,ENE,ORD),.5,.5)
def onde(t): return c('barriga',ida(t-ORD,1.),1.02)
def escolhe(t): return c('barriga',ida(t-ORD,1.),1.02+.12*seg(t,ISS,CAD),.5,.4)
_z=[0,0]
def cada(t): return c('barriga',np.interp(t,(CAD,ROS),(3.0,3.9)),1.14,.5,.4)
def rosto(t): return tela(fino(IMG['barriga'],.485,.09,.11,.075,.32*eo(seg(t,ROS+.25,PER-.35))),2.35,.49,.11)
def perna(t): q=fino(IMG['barriga'],.31,.80,.115,.11,.42*eo(seg(t,PER+.2,BA2-.35))); q=fino(q,.70,.80,.115,.11,.42*eo(seg(t,PER+.2,BA2-.35))); return tela(q,1.55,.5,.82)
def barri(t): return tela(fino(IMG['barriga'],.505,.37,.27,.12,.30*eo(seg(t,BA2+.3,ENT-.25))),1.45,.5,.33)
def oque(t): return c('barriga',np.interp(t,(ENT,GAS),(2.9,3.9)),2.0,.5,.12)
def gasta(t): return c('esteira',ida(t-GAS+.2,1.1),1.05,.5,.42)
def musc(t): return c('agacha',np.interp(t,(MUS,MUS+.8),(3.05,3.95)) if t<MUS+.8 else np.interp(t,(MUS+.8,CAM),(0,.95)),1.0,.5,.5)
def anda(t): return c('esteira',ida(t-CAM+.3,1.35),1.25,.5,.30)
def prot(t): return c('proteina',np.interp(t,(PRO,INU),(0,3.9)),1.02,.5,.5,0,70)
def inutil(t): return c('dupla',.5+(t-INU)*1.2,1.3,.42,.36)
def nada(t): return c('dupla',2.4+(t-NAD)*1.2,1.3,.42,.36)
def deixa(t): return c('corte',ida(t-DEI,1.2),1.38+.03*np.sin(t*16),.5,.88)
def cobafina(t): return tela(afina(clipe('corte',ida(t-DEI,1.)),1-.68*sm(seg(t,AFI+.25,APA+.1))),1.02)
def aparece(t): return tela(afina(clipe('corte',ida(t-DEI,1.2)),.32),1.04+.10*back(seg(t,APA,APA+.4))+.012*np.sin(t*50),.5,.62)
def manda(t): return c('dupla',.55+(t-MAN)*1.35,1.06,.5,.42)
def pizza(t): return c('pizza',np.interp(t,(PIZ,PIZ+1.0,T),(0,1.9,3.9)),1.04+.25*sm(seg(t,PIZ+1.1,T)),.52,.26)
ROT=[(0,abdo),(BAR,balanca),(BLO,blogueira),(SER,sera),(BOR,entra),(TRE,musculo),(SOQ,embaixo),(GOR,porcima),(COB,cobertor),(FOR,forte),(MAS,continua),(BER,berra),(EAG,nemai),(PQ,lado),(NPU,naopula),(SAI,sai),(CAI,sangue),(ENE,usa),(ORD,onde),(ISS,escolhe),(CAD,cada),(ROS,rosto),(PER,perna),(BA2,barri),(ENT,oque),(GAS,gasta),(MUS,musc),(CAM,anda),(PRO,prot),(INU,inutil),(NAD,nada),(DEI,deixa),(AFI,cobafina),(APA,aparece),(MAN,manda),(PIZ,pizza)]
PAL_={}
TEC=[(TRE+.8,SOQ,'RETO ABDOMINAL','o músculo do tanquinho'),(GOR+.35,FOR,'GORDURA SUBCUTÂNEA','fica entre a pele e o músculo'),(SAI+.35,CAI,'LIPÓLISE','a gordura sai da célula'),(CAI+.05,ENE,'ALBUMINA','dá carona pra gordura'),(ENE+.3,ORD,'COXA, CORAÇÃO, BRAÇO...','quem precisa, usa'),(PRO+.2,INU,'AMINOÁCIDOS','os pedacinhos da proteína')]
def extra(f,nome,t):
    if nome=='abdo': chip(f,'ABDOMINAL %d'%int(np.interp(t,(0,BAR-.2),(994,999.99))),540,1590,VM,t,0,9)
    if nome=='blogueira': chip(f,'1000 POR DIA',540,1330,RX_,t,D('mil')-.1,10); chip(f,'E SECA!',540,1590,RX_,t,D('secava')-.05,12)
    if nome=='forte': barra(f,.45+.5*sm(seg(t,FOR+.2,MAS-.1)),'FORÇA',560,(70,210,120))
    if nome=='continua': barra(f,.95,'GORDURA',1590,AMAR)
    if nome=='nemai': chip(f,'ZZZ...',760,560,ESC,t,EAG+.25,12)
    if nome=='naopula': chip(f,'DIRETO? NÃO!',540,1590,VM,t,D('não',NPU)-.05,10)
    if nome=='gasta': barra(f,.35+.6*sm(seg(t,GAS+.2,D('você',GAS))),'GASTA',1400,(70,210,120)); (barra(f,.45,'COME',1630,(240,60,50)) if t>=D('que',GAS)-.05 else None)
    if nome=='aparece': chip(f,'OLHA ELE AÍ!',540,1640,VD,t,D('ele',APA)-.05,10)
    if nome=='manda': chip(f,'ABDOMINAL 1000',540,1590,VD,t,D('mil',MAN)-.1,8)
def leg(nome,t):
    if nome in('sai','sangue'): return 300
    if nome=='musc': return 1430
    if nome=='prot': return 190
    if nome=='blogueira': return 1090
    if nome in('musculo','forte','berra','deixa','aparece'): return 300
    if nome in('embaixo','porcima','cobertor','continua','lado','naopula','cobafina'): return 1330
    if nome=='gasta': return 1080
    if nome=='rosto': return 1450
    return 1290
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg)
