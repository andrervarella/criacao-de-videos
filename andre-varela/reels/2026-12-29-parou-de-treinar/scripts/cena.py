# Parou de treinar: o músculo some? Personagem: o Cogumelo
from comum import *
CAD=D('cadê'); SUM=D('o',D('aqui')); BOR=D('bora'); NOC=D('no'); GUA=D('o',D('recheio')); PAR=D('parou'); ELM=D('ele',PAR); PNE=D('é',ELM); MAS=D('mas',PNE); SEM=D('só',MAS); CUS=D('músculo',SEM); BAN=D('o',D('energia')); AFI=D('a',D('usa')); NSO=D('ela',AFI); FOR=D('e',NSO); AGO=D('agora'); TRE=D('você',AGO); GAN=D('a',D('treina',TRE)); MAN=D('são'); PA2=D('você',MAN); ENC=D('a',PA2); FIC=D('mas',ENC); ESP=D('te',FIC); DEZ=D('treinou',ESP); PD=D('e',DEZ); DA=D('dá'); MEM=D('é',DA); VIA=D('vai',MEM); UM=D('com',VIA); SEG=D('já',UM); SES=D('passou'); ENT=D('então'); VOL=D('de',ENT)+.0; VOL=D('volta',D('zero')-.1); SO2=D('só',VOL); QUE=D('que',SO2); NUN=D('você',SO2)-.03; MAR=D('marca')
curva=lambda t:.95+1.9*(1-abs(((t)/.95)%2-1))*0+t   # tempo normal do clipe da rosca
def murcho(t): return c('murcha',np.interp(t,(0,.35,CAD),(0,.25,3.9)),1.02+.34*sm(seg(t,.5,CAD)),.44,.30)
def cade(t): return c('cutuca',np.interp(t,(CAD,SUM),(.55,2.1)),1.75,.36,.20)
def sumiu(t): return c('cutuca',np.interp(t,(SUM,BOR),(2.1,3.4)),1.9+.35*seg(t,SUM,BOR),.30,.21)
def entra(t): k=seg(t,BOR,NOC); return tela(IMG['parado'],1.7*np.exp(2.5*k**2.2),.245,.222)
def cheio(t): k=sm(seg(t,NOC+.1,GUA-.6)); return tela(rec(t,.05+.95*k),1.9-.88*k,.5,.53)
def guarda(t): k=sm(seg(t,GUA+.2,D('açúcar'))); return tela(rec(t*1.6,1.),1.02+.75*k,.5+.16*np.sin((t-GUA)*1.5)*k,.53)
def baixa(t): return rec(t,1-.95*sm(seg(t,PAR+.5,ELM+.1)))
def elemurcha(t): return c('murcha',np.interp(t,(ELM,PNE),(.4,3.9)),1.75,.32,.21)
def pneu(t): return rec(t,.05)
def semanas(t): return c('cutuca',np.interp(t,(SEM,CUS),(0,1.6)),1.02)
def custa(t): return energia(t,1)
def banca(t): return fibra(t,.95)
def afina(t): return fibra(t,.95-.25*sm(seg(t,AFI+.3,NSO)))
def encolhe(t): return fibra(t,(.70 if t>D('encolhe',NSO)-.05 else .76))
def forca(t): return c('cutuca',np.interp(t,(FOR,AGO),(1.2,3.6)),1.12,.42,.3)
def boa(t): return c('rosca',.1+(t-AGO)*1.15,1.02)
def treina(t): return c('rosca',1.75+(t-TRE)*1.2,1.7,.5,.27)
def ganha(t): return nucleos(t,1.,2+6*seg(t,GAN+.1,MAN-.1),.35)
def mandam(t): return nucleos(t,1+.06*sm(seg(t,MAN+.8,PA2)),8,.9,1,sm(seg(t,D('construir')-.2,PA2)))
def para(t): return tela(IMG['parado'],1.25+.03*seg(t,PA2,ENC),.45,.28)
def encolhe2(t): return nucleos(t,1.05-.33*sm(seg(t,ENC,FIC)),8,.1)
def ficam(t): return nucleos(t,.72,8,.7+.3*np.sin(t*6),0,0,sm(seg(t,FIC,FIC+.4)))
def dez1(t): return c('rosca',.1+(t-DEZ)*1.5,1.02)
def dez2(t): return tela(IMG['parado'],1.02+.03*seg(t,PD,DA),.5,.4)
def volta5(t): return c('murcha',np.interp(t,(DA,MEM-.15),(4.0,.05)),1.12,.44,.30)
def memoria(t): return nucleos(t,.72+.34*eo(seg(t,MEM+.2,VIA-.3)),8,.9,1,sm(seg(t,MEM+.3,VIA-.3)))
def viaja(t): return c('praia',.1+(t-VIA)*1.75,1.02+.2*sm(seg(t,VIA+.5,UM)),.45,.38)
def umtreino(t): return c('rosca',.1+(t-UM)*1.5,1.02)
def segura(t): return fibra(t,1.,1.,0,.6)
def sessenta(t): return c('rosca',1.0+(t-SES)*1.2,1.3,.5,.3)
def zero(t): return c('cutuca',np.interp(t,(ENT,VOL),(1.0,3.0)),1.12,.42,.3)
def parou(t): return c('murcha',np.interp(t,(VOL+.2,SO2-.25),(4.0,.05)),1.12,.44,.30)
def perna(t): k=sm(seg(t,SO2+.2,QUE-.1)); return tela(IMG['treinado'],1.15+.5*k,.5,.30+.46*k)
def nunca(t): k=eo(seg(t,QUE+.1,QUE+.45)); return tela(palito(IMG['treinado'],k,9*np.sin(t*26)*(seg(t,QUE+.4,QUE+.6)*(1-seg(t,MAR-.35,MAR)))),1.65,.5,.76)
def marca(t):   # só treina braço: rosca em cima das pernas de palito
    q=cv2.copyMakeBorder(cv2.resize(clipe('rosca-v2',.1+(t-MAR)*1.25),(1152,2016),interpolation=cv2.INTER_CUBIC),16,16,0,0,cv2.BORDER_REPLICATE); return tela(palito(q,1,10*np.sin(t*20)),1.02)
ROT=[(0,murcho),(CAD,cade),(SUM,sumiu),(BOR,entra),(NOC,cheio),(GUA,guarda),(PAR,baixa),(ELM,elemurcha),(PNE,pneu),(SEM,semanas),(CUS,custa),(BAN,banca),(AFI,afina),(NSO,encolhe),(FOR,forca),(AGO,boa),(TRE,treina),(GAN,ganha),(MAN,mandam),(PA2,para),(ENC,encolhe2),(FIC,ficam),(DEZ,dez1),(PD,dez2),(DA,volta5),(MEM,memoria),(VIA,viaja),(UM,umtreino),(SEG,segura),(SES,sessenta),(ENT,zero),(VOL,parou),(SO2,perna),(QUE,nunca),(MAR,marca)]
PAL_=dict(cheio='r',guarda='r',baixa='r',pneu='r',custa='m',banca='f',afina='f',encolhe='f',ganha='n',mandam='n',encolhe2='n',ficam='n',memoria='n',segura='f')
TEC=[(D('açúcar')-.1,PAR,'GLICOGÊNIO + ÁGUA','o recheio do músculo'),(CUS+.35,BAN,'MITOCÔNDRIA','onde o músculo gasta energia'),(AFI+.5,FOR,'ATROFIA','a fibra fica mais fina'),(GAN+.5,MAN,'CÉLULAS SATÉLITES','entram na fibra e viram núcleo'),(MAN+.3,PA2,'NÚCLEOS DA FIBRA','mandam construir músculo'),(SEG+.3,SES,'MANUTENÇÃO','o treino avisa: tá em uso'),(MEM+.3,VIA,'MEMÓRIA MUSCULAR','quem já treinou volta antes')]
def extra(f,nome,t):
    if nome=='murcho': chip(f,'2 MESES SEM TREINAR',540,1560,VM,t,0,6)
    if nome in('baixa','pneu') and t<MAS: k=1-.75*sm(seg(t,PAR+.5,ELM+.1)); barra(f,k,'RECHEIO',1590,(70,210,120) if k>.5 else (240,60,50))
    if nome=='pneu' and t>=MAS: chip(f,'TÁ LÁ!',540,1560,VD,t,MAS+.2,14)
    if nome=='semanas': chip(f,'SEMANA %d'%int(np.interp(t,(SEM+.5,CUS-.3),(2,8.99))),540,1560,ESC if t<D('conta',SEM)-.05 else VM,t,SEM+.35,11)
    if nome=='banca': chip(f,'SEM USO',540,1560,VM,t,D('ninguém')-.1,10)
    if nome=='forca': k=sm(seg(t,D('aguentar')-.3,AGO-.5)); barra(f,1-.12*k,'FORÇA',1420,(70,210,120)); barra(f,1-.42*k,'TAMANHO',1650,(240,60,50))
    if nome=='ficam': chip(f,'ELES PODEM FICAR',540,1560,RX_,t,D('núcleos',FIC)-.1,8)
    if nome=='dez1': chip(f,'10 SEMANAS TREINANDO',540,1560,VD,t,DEZ+.1,6)
    if nome=='dez2': chip(f,'10 SEMANAS PARADO',540,1560,VM,t,PD+.05,7)
    if nome=='volta5': chip(f,'VOLTA EM UMAS 5',540,1560,VD,t,D('umas')-.1,9)
    if nome=='umtreino': chip(f,'MESMO PESO',540,1560,VD,t,D('mesmo',VIA)-.1,10)
    if nome=='viaja': chip(f,'1x POR SEMANA',540,1600,VD,t,D('por',VIA)-.1,9)
    if nome=='sessenta': chip(f,'60+',540,1400,ESC,t,D('sessenta')-.1,11); chip(f,'2x POR SEMANA',540,1610,VD,t,D('dois',SES)-.2,9)
    if nome=='zero': barra(f,.58,'MÚSCULO',1590,AMAR); 
    if nome=='parou': barra(f,.58+.42*eo(seg(t,VOL+.2,SO2-.25)),'MÚSCULO',1590,(70,210,120))
    if nome=='nunca': chip(f,'0% MEMÓRIA',540,470,VM,t,D('nunca')-.1,11)
    if nome=='marca': chip(f,'MARCA ELE!',540,1670,RX_,t,D('amigo')-.1,9)
def leg(nome,t):
    if nome in PAL_: return 300
    if nome=='forca': return 1100
    if nome=='sessenta': return 1160
    if nome in('nunca',): return 250
    if nome=='marca': return 1130
    return 1260
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg)
