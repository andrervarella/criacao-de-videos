# Episódio 1: o que a caneta faz dentro do corpo
from comum import *
FO=D('e'); SOQ=D('só',FO); ENT=D('então',SOQ); BO=D('bora',ENT); TZ=D('a',BO); CAI=D('e',TZ); IM=D('ela',CAI); QI=D('que',IM); TP=D('é',QI); RC=D('o',TP); EST=D('no',D('abaixa',RC)); AIC=D('aí',EST); MG=D('ela',D('cheia',AIC)); EL=D('e',D('calórico',MG)); CAF=D('a',D('emagrece',EL)); FAL=D('faltou',CAF); PEG=D('ela',FAL); VIR=D('o',PEG); DP_=D('e',D('energia',VIR)); PRO=D('pro',DP_); RES=D('o',D('respiração',PRO)); SOM=D('e',RES); ENC=D('por',SOM); ROS=D('no',ENC); NAO=D('só',ROS); OUT=D('tem',NAO); QUE=D('quer',OUT); CL1=.42
def clique(t): return tela(aplica(t,CL1),1.+.10*eo(seg(t,CL1-.05,CL1+.12))+.06*seg(t,CL1,FO),.45,.62)
def prato1(t): return c('prato',(t-FO)*1.2,1.02+.05*seg(t,FO,SOQ))
def nao_para(t): return energia(t,.5)
def oque(t): return c('prato',2.2+(t-ENT)*.8,1.55+.1*seg(t,ENT,BO),.5,.12)
def mergulha(t): return tela(aplica(t+3,0,.0),1.25+2.6*seg(t,BO,TZ)**2,.446,.77)
def pele(t): return tela(aplica(t+5,5,sm(seg(t,TZ+.2,CAI-.3))),1.5+.08*seg(t,TZ,CAI),.43,.745)
def sangue(t): return vaso(t,1,0)
def chave(t): return receptor(t,1,max(0,(t-IM-.05)/1.1))
def intest(t): return intestino(t+4,1)
def recado(t): return c('prato',np.interp(t,(TP,RC),(1.4,4.2)),1.05)
def cerebro(t): return cabeca(t,sm(seg(t,D('volume')-.1,D('abaixa')+.2)))
def estom(t): return estomago(t)
def cheia(t): return c('prato',np.interp(t,(AIC,MG),(0,2.4)),1.12,.5,.6)
def conta(t): return c('prato',np.interp(t,(MG,EL),(2.,4.2)),1.3,.5,.1)
def antes(t): return tela(ANT,1.04+.08*(t-EL),.5,.3)
def magra(t): return c('forte',vai(t-D('que',EL)),1.02)
def facilita(t): return tela(aplica(9,0),1.5+.06*(t-CAF),.43,.7)
def desp(t): return despensa(t+2,sm(seg(t,D('abre',FAL),D('solta',FAL)+.4)))
def carona(t): return vaso(t,0,1)
def ener(t): return energia(t,seg(t,D('vira',VIR),D('vira',VIR)+.5))
def onde(t): return c('forte',vai(t-DP_),1.5,.42,.05)
def pulm(t): return pulmao(t,1)
def agu(t): return agua(t)
def murcha(t): return uma(t,sm(seg(t,SOM+.6,D('murcha',SOM)+.4)))
def volta(t): return enche(t,sm(seg(t,D('encher',ENC)-.4,ROS)))
def rosto(t):
    a=c('prato',1+(t-ROS)*.7,1.35,.48,.08)[60:1014]; b=c('fraca',.6+(t-ROS)*.8,1.6,.42,.1)[60:1014]; return np.vstack([a,np.full((12,1080,3),(20,12,30),np.uint8),b])
def naoso(t): return despensa(t+2,1,seg(t,NAO,OUT))
def misterio(t): return escuro(aminos(t,0,1,.9),.2)
def final(t): return c('balanca',.3+(t-QUE)*.9,1.04,.5,.45,0,40,True)
ROT=[(0,clique),(FO,prato1),(SOQ,nao_para),(ENT,oque),(BO,mergulha),(TZ,pele),(CAI,sangue),(IM,chave),(QI,intest),(TP,recado),(RC,cerebro),(EST,estom),(AIC,cheia),(MG,conta),(EL,antes),(D('que',EL),magra),(CAF,facilita),(FAL,desp),(PEG,carona),(VIR,ener),(DP_,onde),(PRO,pulm),(RES,agu),(SOM,murcha),(ENC,volta),(ROS,rosto),(NAO,naoso),(OUT,misterio),(QUE,final)]
PAL_=dict(nao_para='m',sangue='v',chave='r',intest='i',cerebro='c',estom='i',desp='a',carona='v',ener='m',pulm='i',agu='w',murcha='a',volta='a',naoso='a',misterio='f')
TEC=[(TZ+.9,CAI,'SUBCUTÂNEO','a camada embaixo da pele'),(D('dois',IM)-.1,TP,'GIP E GLP-1','hormônios do intestino'),(D('volume',RC)-.2,EST,'HIPOTÁLAMO','aqui o cérebro regula a fome'),(EST+.5,AIC,'ESVAZIAMENTO GÁSTRICO','a comida sai mais devagar'),(D('solta',FAL),PEG,'LIPÓLISE','a célula solta a gordura'),(PEG+.05,VIR,'ÁCIDOS GRAXOS','a gordura que viaja no sangue'),(VIR+.3,DP_,'MITOCÔNDRIA','a usina de energia'),(SOM+.3,ENC,'ADIPÓCITO','a célula de gordura')]
def extra(f,nome,t):
    if nome=='clique': cola(f,texto('A FOME SUMIU',9),540,660); cola(f,texto('E AGORA?',14,AMAR),540,810); chip(f,'PARTE 1',540,1660,VM,t,0,8)
    if nome=='nao_para': chip(f,'O CORPO NÃO PARA',540,1540,RX_,t,D('continua'),8)
    if nome=='oque': chip(f,'?',540,1560,VM,t,D('comer')-.1,18)
    if nome=='sangue': chip(f,'NO SANGUE',540,1520,VM,t,CAI+.1,10)
    if nome=='chave':
        if t<IM+.3: chip(f,'HORMÔNIOS',540,700,ESC,t,0,9)
        else: chip(f,'TIRZEPATIDA',540,640,RX_,t,IM+.3,11)
    if nome=='recado': chip(f,'RECADO: BARRIGA CHEIA!',540,1560,VD,t,TP+.3,6)
    if nome=='cerebro': barra(f,1-.86*sm(seg(t,D('volume')-.1,D('abaixa')+.2)),'FOME',t)
    if nome=='conta':
        k=eo(seg(t,D('menos',MG)-.1,D('menos',MG)+.3)); forca(f,.95*eo(seg(t,MG,MG+.3))-.45*k,t,'COME',1080,(255,176,60)); forca(f,.95*eo(seg(t,D('gasta',MG)-.3,D('gasta',MG)+.1)),t,'GASTA',1370,(70,210,120)); chip(f,'DÉFICIT CALÓRICO',540,1610,RX_,t,D('déficit')-.1,8)
    if nome=='antes': chip(f,'ANTES',540,1560,RX_,t,EL,11)
    if nome=='pulm': chip(f,'SAI NO AR',540,1250,RX_,t,PRO+.1,9); chip(f,'MAIS DE 8 A CADA 10 kg',540,1440,VD,t,D('mais',PRO),6)
    if nome=='agu': chip(f,'ÁGUA',540,1500,RX_,t,D('água'),13)
    if nome=='volta': chip(f,'PODE ENCHER DE NOVO',540,1520,VM,t,D('encher',ENC)-.2,7)
    if nome=='misterio': cola(f,texto('?',30,AMAR),540,960)
    if nome=='final':
        chip(f,'PARTE 2',540,1330,VM,t,QUE,14); chip(f,'ME SEGUE!',540,1600,VD,t,D('me',QUE)-.05,11)
BAIXO=('prato1','recado','cheia','antes','magra')
def leg(nome,t): return None if nome=='clique' else 1330 if nome in BAIXO else 960 if nome=='rosto' else 1330 if nome in('oque','onde') else 260 if nome in('cerebro','final') else 200 if nome=='conta' else 300
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg,('intest','chave','desp','estom','murcha'))
