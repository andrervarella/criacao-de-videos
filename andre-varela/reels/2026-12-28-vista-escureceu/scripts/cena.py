from base import *; from dentro import *
def D(p,a=0): return dep(p,a)
PT=D('preto'); OU=D('ou',PT); LV=D('levantou',OU); ESC_=D('escureceu',LV); NM=D('na',ESC_); MT=D('minuto',NM); MA=D('mas',MT); EH=D('é',MA); TP=D('tipo',EH)-.15; DE=D('descarga',TP); PF=D('perde',DE); QL=D('quando',PF); MU=D('músculos',QL); VA=D('vasos',MU); AB=D('abrem',VA); SO=D('sobra',AB); CA=D('cabeça',SO); PI=D('pior',CA)-.13; DZ=D('dez',PI); PQ=D('e',DZ); OL_=D('olho',PQ)-.2; CH=D('cheio',OL_); BO=D('bola',CH); SG=D('o',BO); VN=D('vencer',SG); SF=D('se',VN); IM=D('a',SF); COR=D('cor',IM); LA=D('lados',COR); AP=D('apaga',LA); AI=D('aí',AP); PB=D('percebe',AI); CR=D('o',PB); AC=D('acelera',CR); VS=D('os',AC); AT=D('apertam',VS); PV=D('pressão',AT); EP=D('e',PV); PD=D('prende',EP); FZ=D('faz',PD); PR=D('pressão',FZ); CI=D('cima',PR); ST=D('solta',CI); DP=D('despenca',ST); EM=D('em',DP); NH=D('na',EM); LG=D('larga',NH); SN=D('senta',LG); MP=D('o',SN); CAI=D('cair',MP); AN=D('antes',CAI); MX=D('mexe',AN); TR=D('trinta',MX); LE_=D('levantou',TR); CT=D('contrai',LE_); BB=D('bumbum',CT); NT=D('no',BB); SAR=D('solta',NT); SB=D('sobe',SAR); EN=D('e',SB); BF=D('bufando',EN); AG=D('agora',BF); DM=D('desmaiou',AG); ES=D('esforço',DM); PE=D('peito',ES); FA=D('falta',PE); DI=D('coração',FA); PC=D('procura',DI); SE2=D('se',PC); SÓ=D('só',SE2); FM=D('e',SÓ)
c=lambda n,t,*a,**k:tela(clipe(n,t),*a,**k)
def tonto(t): return c('tonto',.3+t*1.05,1.+.05*sm(seg(t,0,OU)),.5,.45,0,180,True)
def cama(t): return c('cama',3.75+(t-OU)*.75,1.03,.5,.5)
def calma(t): return c('cama',5.8+(t-NM)*.7,1.12,.5,.35)
def perto(t): return c('tonto',2.5+(t-MA),1.9+.15*sm(seg(t,MA,EH)),.5,.24,0,-60)
def pressao(t): return corpo(t)
def ducha(t): k=t-TP; return c('chuveiro',np.interp(t,(TP,PF-.1,PF+.6,QL),(0,1.45,2.6,4.6)),1.02,.5,.4)
def pernas(t): k=sm(seg(t,MU,VA)); return tela(corpo(t,eo(seg(t,VA,AB+.4)),1,sm(seg(t,MU-.1,MU+.4)),1.2),1.+.75*k*(1-sm(seg(t,SO-.35,SO))),.5,1.-.13*k)
def cai(t): return corpo(t,1,nivel(t),.3,1.2)
def porque(t): return olho(t)
def bola(t): return olho(t,eo(seg(t,CH-.1,CH+.3)),1)
def vence(t): return olho(t,1,1)
def fraco(t): return olho(t,1,0,sm(seg(t,SF+.3,IM+.1))*.62)
def pov(t): return c('terra',.4+(t-IM)*.3,3.3,0.,.24)
def sensor(t): return tela(corpo(t,1,.25,0,1.2),1.55,.5,.3)
def volta(t): return corpo(t,1-sm(seg(t,VS,AT+.3)),nivel(t),0,2.6 if t>CR else 1.2)
def forca(t): return c('terra',np.interp(t,(EP,ST-.1),(0,2.1)),1.35+.1*sm(seg(t,PD,CI)),.42,.26)
def solta(t): return c('terra',np.interp(t,(ST-.1,DP+.3,EM),(3.7,5.6,7.1)),1.12,.45,.3)
def empe(t): return corpo(t,1,.12,0,1.6)
def larga(t): return c('terra',np.interp(t,(NH,LG,SN),(1.6,2.1,4.4)),1.04)
def senta(t): return c('banco',.2+(t-SN)*1.05,1.05)
def mexe(t): return c('cama',.35+((t-AN)*1.1)%3.4,1.04,.5,.6)
def ergue(t): return c('cama',3.8+(t-LE_)*1.2,1.04)
def contrai(t): return corpo(t,.25,1,1,1.4,1)
def sobe(t): return c('terra',np.interp(t,(NT,SAR,EN),(3.95,3.7,1.75)),1.08,.45,.4)
def bufa(t): return c('terra',.5+((t-EN)*2.2%1.),1.5,.44,.22,int(np.sin(t*26)*1.5)*6)
def alerta(t): return escuro(c('banco',.3,1.1),.3)
def umolho(t): return c('terra',7.+(t-SE2)*.45,2.3,.5,.2,0,120,True)
def fim(t): return c('tonto',.4+(t-FM)*1.5,1.05,.5,.45,0,180,True)
def nivel(t):   # pressão do sangue ao longo do vídeo (0 a 1.25; .8 é o normal)
    P=[(0,.8),(SO,.8),(CA,.34),(DZ,.22),(PQ,.22),(PQ+.1,.8),(AI-.1,.8),(AI,.25),(VS,.3),(PV+.3,.8),(EP+.01,.8),(PD,.85),(CI,1.22),(ST,1.22),(DP+.1,.3),(EM,.24),(NH,.1),(NH+.1,.8),(99,.8)]; return float(np.interp(t,*zip(*P)))
ROT=[(0,tonto),(OU,cama),(NM,calma),(MA,perto),(EH,pressao),(TP,ducha),(QL,pernas),(SO,cai),(PQ,porque),(OL_,bola),(SG,vence),(SF,fraco),(IM,pov),(AI,sensor),(CR,volta),(EP,forca),(ST-.1,solta),(EM,empe),(NH,larga),(SN,senta),(AN,mexe),(LE_,ergue),(CT,contrai),(NT,sobe),(EN,bufa),(AG,alerta),(SE2,umolho),(FM,fim)]
PALETA=dict(tonto='g',perto='g',fim='g',pov='g',forca='g',solta='g',larga='g',senta='g',sobe='g',bufa='g',umolho='g',cama='q',calma='q',mexe='q',ergue='q',ducha='d',pressao='c',pernas='c',cai='c',sensor='c',volta='c',empe='c',contrai='c',porque='o',bola='o',vence='o',fraco='o',alerta='a')
AM={'g':lambda:[c('tonto',1),c('terra',1),c('banco',2)],'q':lambda:[c('cama',1),c('cama',6)],'d':lambda:[c('chuveiro',.5),c('chuveiro',3)],'c':lambda:[corpo(0),corpo(.4,1,.2,1),AMC],'o':lambda:[olho(.3,1),olho(.3,1,0,.6)],'a':lambda:[alerta(0)]}
TEC=[(VA,SO,'VASODILATAÇÃO','os vasos se abrem'),(PI+.1,PQ,'HIPOTENSÃO ORTOSTÁTICA','inicial: a queda ao levantar'),(OL_,SG,'PRESSÃO INTRAOCULAR','a pressão dentro do olho'),(SG+.1,SF,'RETINA','a parte que enxerga'),(AI+.1,CR,'BARORREFLEXO','sensor de pressão no pescoço'),(PD,ST-.1,'MANOBRA DE VALSALVA','fazer força com o ar preso')]
def chip(f,s,x,y,cor,t,t0,k=9):
    if t>=t0: cola(f,texto(s,k,(255,255,255) if cor!=AMAR else (20,12,30),cor),x,y+(-12 if t-t0<.06 else 0))
VM=(196,30,44); RX=(120,60,200); VD=(40,130,70); ESC=(20,12,30); _gx,_gy=np.meshgrid(np.arange(180),np.arange(320))
def vista(f,cor,tun,cx=90,cy=150):   # a vista some na grade do pixel: cinza, túnel, preto
    if cor>0: g=f.mean(2,keepdims=True)*(1-.3*cor); f=(f*(1-cor)+g*cor).astype(np.uint8)
    if tun>0:
        r=235*(1-tun)**1.2-4; d=np.sqrt(((_gx-cx)*1.2)**2+((_gy-cy)*.85)**2); m=np.clip((r+18-d)/36,0,1)*(1 if tun<.85 else (1-tun)/.15); m=(np.round(m*6)/6).astype(np.float32); f=(f*np.repeat(np.repeat(m,6,0),6,1)[:,:,None]).astype(np.uint8)
    return f
def quadro(n):
    n0=n; n=n//2*2; t=n/FPS; j=[i for i,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; g=ROT[j][1]; nome=g.__name__; f=g(t); p=PALETA[nome]
    if j and t-ROT[j][0]<.08: f=cv2.addWeighted(f,1,np.full_like(f,255),.25,0)
    f=pixel(f,p,AM[p]).copy()
    if nome=='tonto': f=vista(f,.35+.65*seg(t,0,PT),.42+.16*np.sin(t*5)*.3+.5*sm(seg(t,PT-.1,OU-.1)),86,122)
    if nome=='cama': f=vista(f,sm(seg(t,ESC_-.7,ESC_)),.97*sm(seg(t,ESC_-.5,NM-.2)),90,90)
    if nome=='calma': k=1-sm(seg(t,NM+.3,MT)); f=vista(f,k,.8*k,90,110)
    if nome=='perto': f=vista(f,.2,.25,90,150)
    if nome=='pov': f=vista(f,sm(seg(t,IM+.2,COR+.3)),.6*sm(seg(t,COR+.4,LA+.2))+.4*sm(seg(t,AP-.1,AP+.3)),90,170)
    if nome=='empe': f=vista(f,0,.18,90,190)
    if nome=='fim': f=vista(f,.5*seg(t,FM,T),.42*sm(seg(t,FM+.4,T)),86,122)
    t=n0/FPS
    if nome=='calma': chip(f,'MENOS DE 30 SEGUNDOS',540,1500,VD,t,MT-.5,6)
    if nome in('pressao','cai','volta','forca','solta','empe'): medidor(f,nivel(t),t,forte=nome=='forca' and t>PR)
    if nome=='pressao': chip(f,'PRESSÃO!',440,1560,VM,t,D('pressão',EH)-.1,11)
    if nome=='ducha' and t>PF: chip(f,'CADÊ A FORÇA?',540,1540,VM,t,PF+.1,9)
    if nome=='pernas' and t<VA: chip(f,'MÚSCULOS TRABALHANDO',540,1640,RX,t,MU,6)
    if nome=='cai':
        if t<PI: chip(f,'MENOS SANGUE',400,1700,VM,t,SO+.3,8)
        s=min(10,int(np.interp(t,(PI,DZ+.1),(0,10.5)))); 
        if t>=PI: cola(f,texto(f'{s} s',13,AMAR if s<10 else (255,255,255),ESC if s<10 else VM),200,640)
        for q in range(3): y=1180-((t*260+q*130)%390); a=t>SO+.2 and t<PI; [bloco(f,390-w,y+i*6,390+w,y+i*6+6,(255,190,60)) for i,w in enumerate((6,12,18,24)) if a and y>820]
    if nome=='bola' and t>BO-.1: chip(f,'CHEIO COMO UMA BOLA',540,1770,RX,t,BO-.1,6)
    if nome=='vence': chip(f,'O SANGUE TEM QUE EMPURRAR',540,1770,RX,t,VN,5)
    if nome=='fraco': chip(f,'NÃO CONSEGUE ENTRAR',540,1560,VM,t,D('fraco',SF)-.1,7)
    if nome=='pov':
        for s,a,b in(('PERDE A COR',COR-.4,LA-.4),('FECHA DOS LADOS',LA-.4,AP-.05),('APAGA',AP-.05,AI)):
            if a<=t<b: chip(f,s,540,1500,ESC,t,a,8)
    if nome=='sensor': [alvo(f,X,Y,t) for X,Y in[(540+(x-540)*1.55,(y*1.55)-max(0,.3*1920*1.55-960)) for x,y in SEIO]]; chip(f,'PRESSÃO BAIXA!',540,1330,VM,t,PB-.1,9)
    if nome=='volta': chip(f,'ACELERA!',300,700,VM,t,AC-.3,7); chip(f,'VASOS APERTAM',430,1700,RX,t,AT-.2,7)
    if nome=='forca' and t>PR and t<CI+.4: chip(f,'SOBE!',930,540,VM,t,PR,8)
    if nome=='solta': 
        if t>ST: sopro_(f,520,float(np.interp(t,(ST,44.7,45.1,45.4,45.6),(1170,1160,980,730,500))),t,ST+.25,7,-1.)
        chip(f,'DESPENCA!',540,1560,VM,t,DP-.1,10)
    if nome=='empe': chip(f,'EM PÉ CAI MAIS',400,1740,VM,t,EM,7)
    if nome=='larga': chip(f,'LARGA O PESO',540,1560,RX,t,LG,9)
    if nome=='senta': chip(f,'SENTA OU DEITA' if t<MP else 'O PERIGO É CAIR',540,1560,VD if t<MP else VM,t,SN if t<MP else MP,9)
    if nome=='mexe':
        k=sm(seg(t,D('pernas',MX),TR+.6)); chip(f,f'MEXE AS PERNAS: {int(30*k)} s',540,1560,RX if k<1 else VD,t,MX,6)
    if nome=='contrai': chip(f,'COXA',260,1280,RX,t,D('coxa',CT)-.1,8); chip(f,'BUMBUM',850,1060,RX,t,BB-.1,8)
    if nome=='sobe':
        if t>SAR: sopro_(f,570,float(np.interp(t,(SAR,59.2,59.6,59.8,60.,60.4),(990,950,740,650,590,500))),t,SAR,7,1.)
        chip(f,'SOBE SOLTANDO O AR',540,1560,VD,t,SAR,7)
    if nome=='bufa':
        r=np.random.default_rng(int(t*16)); [sopro_(f,540+s*50,625,t*1.8,EN,4,s) for s in(-1,1)]
        chip(f,'BUFAR RÁPIDO ANTES',540,1500,VM,t,BF-.1,7)
        if t>BF+.35: k=eo(seg(t,BF+.35,BF+.6)); cv2.line(f,(150,1500),(150+int(780*k)//6*6,1500),AMAR,12)
    if nome=='alerta':
        chip(f,'DESMAIOU',540,660,VM,t,DM-.1,9); chip(f,'AINDA MAIS NO ESFORÇO',540,780,RX,t,DM+.65,5); chip(f,'DOR NO PEITO',540,930,VM,t,PE-.3,8); chip(f,'FALTA DE AR',540,1090,VM,t,FA,8); chip(f,'CORAÇÃO DISPARADO',540,1250,VM,t,DI,7)
        if t>=PC: cola(f,texto('PROCURE ATENDIMENTO',7,ESC,AMAR),540,1430)
    if nome=='umolho':
        k=eo(seg(t,D('olho',SE2)-.2,D('olho',SE2)+.2)); 
        if k>0: X,Y=OLHO; rr=int(114*k)//6*6; [bloco(f,X-np.sqrt(max(0,rr*rr-yy*yy)),Y+yy,X+np.sqrt(max(0,rr*rr-yy*yy)),Y+yy+6,(8,6,14)) for yy in range(-rr,rr,6)]
        chip(f,'UM OLHO SÓ: TAMBÉM!',540,1500,VM,t,SÓ-.2,7)
    if nome=='fim': chip(f,'MANDA PRA ELE!',540,1560,RX,t,FM+.1,9)
    tecnico(f,t,TEC,1680 if nome in('pernas','cai','volta') else 1560)
    if t<OU: cola(f,texto('POR QUE A VISTA',8),540,210); cola(f,texto('ESCURECE?',11,AMAR),540,346)
    else: legenda(f,t,1290 if nome in('cama','calma','ergue','solta','larga','sobe') else 300)
    return f
OLHO=(806,872)
