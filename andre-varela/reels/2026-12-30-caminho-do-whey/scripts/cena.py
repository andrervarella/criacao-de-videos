# O caminho do café e do pré-treino: a mulher do cafezinho (2) e o homem do pré-treino (6)
from comum import *
QV=D('quer'); XIC=D('uma'); DES=D('ela',XIC); PAS=D('passa'); SAN=D('e',PAS); CER=D('e',D('sangue')); LA=D('lá'); SOQ=D('só',LA); CON=D('o',D('encaixe')); AGO=D('agora'); MES=D('a',D('pré-treino')); ANI=D('a',D('café',MES)); MIC=D('já'); COM=D('a',D('poucos')); FOC=D('aí'); TRE=D('e',D('atenção')); DEM=D('só',D('leve')); FIG=D('o',D('embora')); RIM=D('o',FIG+.1); XIX=D('e',RIM); MET=D('em',XIX); SET=D('tomou'); MEI=D('à',SET); QUA=D('e',D('festa')); ADU=D('adulto'); SOM=D('somando'); GRA=D('tá',SOM); MAN=D('e',D('médico')); REC=D('e',MAN+1)
ida=lambda t,v=1.: (lambda q:q if q<3.9 else 7.8-q)((t*v)%7.8)
P=cv2.imread(R+'/arte/homem-pote.jpg')[:,:,::-1].copy(); _q=clipe('homem',0); _h,_w=_q.shape[:2]; P=cv2.resize(P,(_w,_h),interpolation=cv2.INTER_AREA).astype(np.float32); _k=_w/1152
_m=np.zeros((_h,_w),np.uint8); cv2.fillPoly(_m,[(np.array([(905,1400),(975,1385),(1152,1440),(1152,1700),(1075,1730),(1010,1880),(800,1880),(712,1790),(790,1540)])*_k).astype(np.int32)],255); _m=cv2.GaussianBlur(_m,(0,0),2.5)[:,:,None]/255.
def homem(t,*a): q=clipe('homem',t); return tela((q*(1-_m)+P*_m).astype(np.uint8),*a)   # rótulo sempre igual ao da foto oficial
def gole(t): return c('mulher',np.interp(t,(0,D('ele')),(.0,1.6)),1.05+.10*seg(t,0,D('ele')),.55,.25)
def acorda(t): return c('mulher',np.interp(t,(D('ele'),QV-.35,QV),(2.2,3.75,3.96)),1.35+.12*seg(t,D('ele'),QV),.6,.20)
def segue(t): k=sm(seg(t,QV+.2,XIC)); return c('desce',np.interp(t,(QV,XIC),(0,1.6)),1.15+1.0*k,.55,.22+.26*k)
def xicara(t): return c('tipos',.1+ida(t-XIC),1.42+.06*seg(t,XIC,DES),.5,.17)
def estomago(t): return c('desce',.4+(t-DES)*1.0,1.75,.62,.60)
def intestino(t): k=sm(seg(t,SAN,SAN+.6)); return c('desce',1.7+(t-PAS)*.85,1.8-.1*k,.55+.15*k,.80-.22*k)
def cerebro(t): k=sm(seg(t,CER,CER+1.0)); return c('desce',ida(t-CER+.3),1.6+.5*k,.66-.18*k,.55-.42*k)
def recado(t): return c('neuronio',ida(t-LA+.0,.9),1.35-.05*seg(t,LA,SOQ),.5,.16)
def tampa(t): k=sm(seg(t,SOQ,SOQ+.45)); return c('neuronio',ida(t-LA,.9),1.35+.35*k,.5-.12*k,.16+.32*k)
def naochega(t): return c('neuronio',ida(t-LA,.9),1.03+.05*seg(t,CON,AGO),.5,.5)
def pre(t): return homem(ida(t-AGO,1.2),1.03+.05*seg(t,AGO,MES),.6,.6)
def mesma(t): return homem(ida(t-AGO,1.2),1.55,.52,.24)
def anidra(t): return c('tipos',ida(t-ANI,1.1),1.45+.05*seg(t,ANI,MIC),.5,.5)
def micro(t): return c('tipos',np.interp(t,(MIC,COM),(.2,3.9)),1.45+.06*seg(t,MIC,COM),.55,.86)
def pico(t): return c('treino',ida(t-COM),1.02+.04*seg(t,COM,FOC),.5,.45)
def foco(t): return c('treino',1.2+ida(t-FOC,.9)*.65,2.0+.12*seg(t,FOC,TRE),.51,.10)
def leve(t): return c('treino',ida(t-TRE),1.22,.5,.22)
def demora(t): return c('figado',np.interp(t,(DEM,FIG),(.45,1.3)),1.75,.62,.10)
def figado(t): return c('figado',np.interp(t,(FIG,RIM),(1.3,2.8)),1.35,.5,.10)
def rim(t): return c('figado',.3+(t-RIM)*1.2,1.5,.5,.64)
def xixi(t): return c('figado',.9+(t-XIX)*1.2,1.7,.5,.95)
def metade(t): return c('figado',ida(t-MET+.2),1.3,.5,.10)
def sete(t): return homem(ida(t-SET,1.3),1.12,.6,.75)
def meianoite(t): z=sm(seg(t,D('festa')-.2,D('festa')+.2)); return c('cama',ida(t-MEI,1.1),1.03+.35*z,.5-.0*z,.2+.12*z)
def quanto(t): return c('mulher',np.interp(t,(QUA,ADU),(3.6,3.96)),1.5,.62,.18)
def pode(t): return c('mulher',.6+ida(t-ADU,.55)*.6,1.03,.5,.2)
def medico(t): return c('treino',ida(t-GRA,1.),2.1+.1*seg(t,GRA,MAN),.55,.33)
def manda(t): return homem(ida(t-MAN,1.3),1.2,.6,.8)
def reclama(t): return c('cama',np.interp(t,(REC,T),(2.0,3.95)),1.15+.40*sm(seg(t,REC,T)),.5,.50)
ROT=[(0,gole),(D('ele'),acorda),(QV,segue),(XIC,xicara),(DES,estomago),(PAS,intestino),(CER,cerebro),(LA,recado),(SOQ,tampa),(CON,naochega),(AGO,pre),(MES,mesma),(ANI,anidra),(MIC,micro),(COM,pico),(FOC,foco),(TRE,leve),(DEM,demora),(FIG,figado),(RIM,rim),(XIX,xixi),(MET,metade),(SET,sete),(MEI,meianoite),(QUA,quanto),(ADU,pode),(GRA,medico),(MAN,manda),(REC,reclama)]
PAL_={}
TEC=[(XIC+1.3,DES,'XÍCARA DE 150 ML','varia de 80 a 150 mg'),(PAS+.1,CER,'ABSORÇÃO','quase tudo em uns 45 min'),(LA+.6,SOQ,'ADENOSINA','o recado de sono'),(SOQ+.5,CON,'RECEPTOR','o encaixe do recado'),(ANI+.4,MIC,'CAFEÍNA ANIDRA','a mesma, só que sem água'),(MIC+.9,COM,'MICROENCAPSULADA','libera mais devagar'),(FOC+.3,TRE,'ATENÇÃO E VIGILÂNCIA','o cérebro fica mais ligado'),(TRE+.3,DEM,'PERCEPÇÃO DE ESFORÇO','o mesmo treino pesa menos'),(FIG+.2,RIM,'METABOLISMO','a enzima CYP1A2 quebra')]
MR=(120,66,34); LAR=(232,120,30)
def extra(f,nome,t):
    if nome=='gole': chip(f,'ENERGIA?',540,1590,MR,t,D('energia')-.05,13)
    if nome=='xicara': chip(f,'100 MG',540,735,LAR,t,D('cem')-.05,12)
    if nome=='mesma': chip(f,'MESMA CAFEÍNA',540,1600,LAR,t,D('mesma')-.05,10)
    if nome=='pico': barra(f,.15+.8*sm(seg(t,COM+.3,D('hora'))),'PICO: 30 A 60 MIN',1640,(255,170,60))
    if nome=='metade': barra(f,1-.5*sm(seg(t,MET+.5,D('metade')+.1)),'5 HORAS DEPOIS',1650,(255,170,60))
    if nome=='sete': chip(f,'19:00',300,1440,LAR,t,D('sete')-.1,16)
    if nome=='meianoite': chip(f,'METADE AINDA TÁ AÍ',540,1690,LAR,t,D('metade',MEI)-.05,8)
    if nome=='pode':
        if t>=D('duzentos')-.15: barra(f,.5*sm(seg(t,D('duzentos')-.15,D('duzentos')+.4)),'DE UMA VEZ: 200 MG',1330,(70,210,120))
        if t>=D('quatrocentos')-.15: barra(f,sm(seg(t,D('quatrocentos')-.15,D('quatrocentos')+.4)),'NO DIA: 400 MG',1590,(255,170,60))
    if nome=='medico': chip(f,'MÉDICO ANTES!',540,1600,VD,t,D('médico')-.05,10)
def leg(nome,t):
    if nome=='xicara': return 1290
    if nome in('recado',): return 1330
    if nome in('estomago','intestino','rim','xixi'): return 330
    if nome=='metade': return 1420
    if nome in('pre','manda'): return 1060
    if nome=='sete': return 1010
    if nome=='pode': return 1030
    if nome in('meianoite','reclama'): return 1500
    if nome=='tampa': return 1360
    if nome=='naochega': return 1570
    if nome=='micro': return 850
    if nome=='medico': return 1400
    if nome in('figado','demora'): return 1330
    return 1310
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg)
assert all(a[0]<b[0] for a,b in zip(ROT,ROT[1:])),[(r[0],r[1].__name__) for r in ROT]
