from base import *; from dentro import *
def D(p,a=0): return dep(p,a)
UM=D('uma'); OUT=D('a',UM+.6); QM=D('o',D('rosinha',OUT)); CAN=D('a',D('mudou',QM)); TZ=D('a',D('sozinha',CAN)); DOH=D('do',TZ); INT=D('intestino',DOH); AVI=D('e',INT); TO_=D('tô',AVI); FO=D('a',D('satisfeita',TO_)); ME=D('menos',FO); AI=D('aí',ME); GUA=D('gordura',AI); VI=D('ela',GUA); PAR=D('e',VI); RES=D('respiração',PAR)
SOQ=D('só',RES); PR1=D('proteína',D('treinava',SOQ)); FAL=D('se',PR1); FC=D('e',D('prato',FAL)); OS=D('o',D('cai',FC)); TB=D('aí',D('enfraquecer',OS)); FRA=D('pode',TB); JA=D('já',FRA); CAP=D('e',D('musculação',JA)); REC=D('o',D('feijão',CAP)); FIC=D('fica',REC); LEV=D('e',D('usando',FIC)); FS=D('e',D('reconstruir',LEV)); RM=D('caneta',FS); TR=D('e',D('médico',RM)); MD=D('manda',TR); PQ=D('porque',MD)
c=lambda n,t,*a,**k:tela(clipe(n,t),*a,**k)
CL1=.38; CNT=D('com')-.02; CL2=D('caneta')+.1
def clique(t): q=aplica(t,CL1); return tela(q,1.+.10*eo(seg(t,CL1-.05,CL1+.12))+.05*seg(t,CL1,1),.45,.62)
def de_novo(t): return tela(clipe('balanca',(t-ROT[1][0])*1.5),1.05+.05*seg(t,ROT[1][0],CNT),.5,.45,0,50,True)
def caneta(t): return tela(aplica(t,CL2,sm(seg(t,CL2+.05,CL2+.95))),1.45+.12*seg(t,CNT,UM),.43,.745)
vai=lambda u:.5+.78*(1-abs((u/.8)%2-1))   # sobe e desce sem o halter sair da tela
def forte(t): return c('forte',vai(t-UM+.15))
def fraca(t): return c('fraca',np.interp(t,(OUT,QM-.55,QM),(.2,3.9,4.9)),1.02+.05*sm(seg(t,OUT,QM)),.45,.3)
def mudou(t):
    a=c('forte',.5+(t-QM)*.7,1.25,.42,.0)[0:954]; b=c('fraca',.6+(t-QM),1.55,.36,.1)[60:1014]; return np.vstack([a,np.full((12,1080,3),(20,12,30),np.uint8),b])
def soz(t): return sozinha(t,seg(t,CAN,CAN+1.6))
def chave(t): return receptor(t,seg(t,TZ-.35,TZ+.15),max(0,(t-(TZ+.45))/1.35))
def intest(t): return intestino(t+4,1)
def cerebro(t): return cabeca(t,sm(seg(t,TO_-.05,TO_+.7)))
def prato(t): return c('prato',np.interp(t,(FO,AI),(.0,3.6)),1.02)
def desp(t): return despensa(t+2,sm(seg(t,AI+.2,GUA+.3)))
def ener(t): return energia(t,seg(t,VI,VI+.5))
def pulm(t): return pulmao(t,1)
def mal(t): return c('fraca',.3+(t-SOQ)*1.1,1.5,.42,.12)
def pecas(t): return aminos(t,1,0,1,.75*sm(seg(t,PR1+.5,FAL)))
def atrofia(t): k=sm(seg(t,FAL+.5,FC)); return aminos(t,0,seg(t,FAL+.3,FAL+1.2),1-.27*k)
def comida(t):
    for w,a in(('ovo','ovo'),('frango','frango'),('peixe','peixe'),('feijão','feijao'))[::-1]:
        if t>=D(w,CAP)-.06: u=t-D(w,CAP); return mesa(t,a,1.9+.12*min(1,u))
    return mesa(t,'tudo',1.+.05*seg(t,CAP,CAP+1.6))
def leva(t): return aminos(t,1,0,1,sm(seg(t,LEV+.4,FS-.2)),1)
def solta(t): return c('fraca',np.interp(t,(FC,D('força',FC)+.1,OS),(3.9,4.75,5.1)),1.05,.45,.4)
def osseo(t): return osso(t,sm(seg(t,OS+.3,TB-.4)))
def tombo(t): return c('tropeca',np.interp(t,(TB,FRA),(1.55,2.9)),1.02)
def quebra(t): return osso(t,1,eo(seg(t,D('virar',FRA)-.05,D('virar',FRA)+.25)))
def treina(t): return c('agacha',np.interp(t,(JA,CAP+.6),(.55,3.9)),1.0)
def recado(t): return fibra(t,1.,1.,0,seg(t,FIC,FIC+.2))
def subiu(t): return c('forte',vai(t-FS+.1))
def remedio(t): return escuro(tela(aplica(9,0),1.3+.04*seg(t,RM,TR),.4,.7),.45)
def junto(t): return c('agacha',np.interp(t,(TR,MD),(.6,3.8)),1.12,.5,.5)
def final(t): u=T-t; return c('balanca',np.interp(t,(MD,PQ+.3,T-.35,T),(2.2,4.2,.45,0)),1.,.5,.5,0,40,True)
ROT=[(0,clique),(D('perderam')-.03,de_novo),(CNT,caneta),(UM,forte),(OUT,fraca),(QM,mudou),(CAN,soz),(TZ-.35,chave),(DOH,intest),(AVI,cerebro),(FO,prato),(AI,desp),(VI,ener),(PAR,pulm),(SOQ,mal),(PR1,pecas),(FAL,atrofia),(FC,solta),(OS,osseo),(TB,tombo),(FRA,quebra),(JA,treina),(CAP,comida),(REC,recado),(LEV,leva),(FS,subiu),(RM,remedio),(TR,junto),(MD,final)]
PALETA=dict(clique='k',caneta='k',de_novo='g',forte='g',fraca='g',mudou='g',mal='g',solta='g',tombo='g',treina='g',subiu='g',junto='g',final='g',prato='p',soz='a',pecas='f',leva='f',comida='g',desp='a',chave='r',remedio='e',intest='i',pulm='i',cerebro='c',ener='m',atrofia='f',recado='f',osseo='o',quebra='o')
AM={'k':lambda:[aplica(0,9),aplica(2,1,1)],'g':lambda:[c('balanca',1),c('forte',1),c('fraca',1)],'p':lambda:[c('prato',1)],'a':lambda:[sozinha(1,1),despensa(1,1),AMC],'r':lambda:[receptor(1,1,0),receptor(1,1,1.2),AMC],'e':lambda:[remedio(0)],'i':lambda:[intestino(1,1),pulmao(1,1),AMC],'c':lambda:[cabeca(1,0),cabeca(1,1)],'m':lambda:[energia(1,1)],'f':lambda:[fibra(1),fibra(1,.73),fibra(1,1,1,1),aminos(1,1,0,1,1),AMC],'o':lambda:[osso(1,1),osso(1,1,1)]}
TEC=[(D('dois',TZ)-.1,AVI,'GIP E GLP-1','hormônios do intestino'),(TO_,FO,'HIPOTÁLAMO','aqui o cérebro regula a fome'),(ME,AI,'DÉFICIT CALÓRICO','comer menos do que gasta'),(GUA-.3,VI,'LIPÓLISE','a célula solta a gordura'),(VI+.15,PAR,'MITOCÔNDRIA','a usina de energia'),(PR1+.5,FAL,'AMINOÁCIDOS','as peças da proteína'),(FAL+.3,FC,'MASSA MAGRA','aqui entra o músculo'),(OS+.35,TB,'DENSIDADE ÓSSEA','o quanto o osso é cheio')]
VM=(196,30,44); RX_=(120,60,200); VD=(40,130,70); ESC=(20,12,30)
def chip(f,s,x,y,cor,t,t0,k=9):
    if t>=t0: cola(f,texto(s,k,(255,255,255) if cor!=AMAR else ESC,cor),x,y+(-12 if t-t0<.06 else 0))
def forca(f,k,t,nome='FORÇA'): # barra deitada
    bloco(f,150,1590,930,1680,ESC); w=756*k; bloco(f,162,1602,162+w,1668,(70,210,120) if k>.5 else (240,60,50)); bloco(f,162,1602,162+w,1620,(150,240,180) if k>.5 else (255,130,110)); cola(f,texto(nome,7,(255,255,255),ESC),540,1510)
CAIXA=('duas','forte','fraca','mal','solta','tombo','treina','subiu','junto','final')
def nitido(f): return cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),1.6),-.45,0)
def quadro(n):
    n0=n; n=n//2*2; t=n/FPS; j=[i for i,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; g=ROT[j][1]; nome=g.__name__; p=PALETA[nome]; nitida=p in 'gpke'; t=n0/FPS if nitida else t; f=g(t)   # a mulher em qualidade cheia e 24 quadros; o corpo por dentro em pixel grande e 12 quadros
    if j and t-ROT[j][0]<.08: f=cv2.addWeighted(f,1,np.full_like(f,255),.25,0)
    if nome=='tombo' and t>FRA-.28: f=np.roll(f,int(np.sin(t*70)*2)*6,0)
    f=nitido(f) if nitida else pixel(f,p,AM[p]).copy(); t=n0/FPS
    if nome=='de_novo': [chip(f,'-20 kg',x,1330,VM if x<540 else VD,t,0,10) for x in(300,800)]
    if nome=='mudou': cola(f,texto('O QUE MUDOU?',11 if t-QM>.06 else 12,AMAR,ESC),540,960)
    if nome=='soz': chip(f,'CÉLULA DE GORDURA',540,560,RX_,t,CAN+.2,7); chip(f,'NÃO DERRETE SOZINHA',540,1420,VM,t,D('sozinha')-.75,7)
    if nome=='chave':
        q=seg(t,TZ+.45,TZ+.5)
        if q<=0: chip(f,'HORMÔNIOS',540,700,ESC,t,0,9)
        else: chip(f,'TIRZEPATIDA',540,640,RX_,t,TZ+.45,11)
        if t>D('dois',TZ): chip(f,'ENCAIXA NOS DOIS',540,1420,VD,t,D('dois',TZ),7)
    if nome=='cerebro':
        k=1-.86*sm(seg(t,TO_,D('satisfeita')+.4)); barra(f,k,'FOME',t)
    if nome=='pulm': chip(f,'SAI NO AR',540,1250,RX_,t,PAR+.1,9); chip(f,'MAIS DE 8 A CADA 10 kg',540,1440,VD,t,D('maior'),6)
    if nome=='solta': forca(f,.85-.6*sm(seg(t,D('força',FC)-.05,OS-.1)),t)
    if nome=='mal': forca(f,.9-.76*sm(seg(t,D('comia')-.2,D('proteína',SOQ)+.4)),t,'PROTEÍNA NO PRATO')
    if nome=='recado':
        if t<FIC: chip(f,'RECADO DO TREINO',540,1450,RX_,t,REC+.15,7)
        else: chip(f,'FICA!',540,1450,VD,t,FIC,14)
    if nome=='subiu': forca(f,.3+.7*eo(seg(t,D('força',FS)-.1,D('subiu')+.4)),t)
    if nome=='remedio': chip(f,'É REMÉDIO',540,560,VM,t,RM+.35,12); chip(f,'SÓ COM MÉDICO',540,800,VD,t,D('só',RM),9); chip(f,'E RECEITA',540,1000,VD,t,D('médico'),9)
    if nome=='junto': chip(f,'TREINO + COMIDA',540,1560,VD,t,D('treino',TR)-.1,8)
    if nome=='final':
        if t<PQ: chip(f,'MANDA PRA ELA!',540,1560,RX_,t,MD+.15,9)
        elif t<T-.3: [chip(f,'?',x,1570,VM if x<540 else VD,t,PQ+.25,14) for x in(300,800)]
    tecnico(f,t,TEC,1640 if nome in('pecas','atrofia','osseo','intest','chave','desp') else 1560)
    if nome=='clique': cola(f,texto('A CANETA TIRA',9),540,660); cola(f,texto('SÓ GORDURA?',12,AMAR),540,790)
    elif nome=='de_novo': cola(f,texto('AS DUAS PERDERAM',8),540,190); cola(f,texto('20 QUILOS',12,AMAR),540,325)
    elif nome not in('mudou','remedio'): legenda(f,t,1130 if nome=='comida' and t<D('ovo',CAP)-.06 else 1300 if nome in('forte','subiu','fraca','solta','treina','junto','tombo','final','mal') else 1330 if nome in('prato',) else 300 if nome not in('cerebro','remedio') else 260 if nome=='cerebro' else 520)
    return f
_q=cv2.imread(R+'/arte/prato.png',cv2.IMREAD_UNCHANGED); _q=_q[:,:,[2,1,0,3]]; _y,_x=np.where(_q[:,:,3]>9); _q=_q[_y.min():_y.max()+1,_x.min():_x.max()+1]; PRATO=cv2.resize(_q,(420,int(420*_q.shape[0]/_q.shape[1])),interpolation=cv2.INTER_NEAREST).copy()
