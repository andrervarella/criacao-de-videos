from base import *; from dentro import *
def D(p,a=0): return dep(p,a)
FA=D('facada'); PG=D('pega',FA); HX=D('hyrox',PG); VO=D('volta',HX); QE=D('que',VO); MU=D('muita',QE); CB=D('cãibra',MU); MD=D('mediram',CB); NT=D('não',MD); EX=D('a',NT+.5); FO=D('forrada',EX); FI=D('fininha',FO); OR=D('os',FI); EN=D('e',OR); LI=D('líquido',EN); ES=D('escorregar',LI); QU=D('quando',ES); BA=D('balança',QU); SE=D('se',BA); BC=D('barriga',SE); TI=D('é',BC); RA=D('ralando',TI); DT=D('de',RA); IR=D('irrita',DT); AP=D('dá',IR); PV=D('só',AP); EXI=D('existem',PV); CO=D('coluna',EXI); EA=D('essa',CO); TG=D('tem',EA); OM=D('ombro',TG); PQ=D('porque',OM); NH=D('na',PQ+1); PR=D('para',NH); EP=D('encher',PR); BI=D('biquinho',EP); IN=D('inclinar',BI); CT=D('contraída',IN); AN=D('antes',CT); DH=D('duas',AN); BE=D('bebida',DH); PI=D('piorar',BE); AG=D('agora',PI); PA=D('parou',AG); NP=D('não',PA); PE=D('peito',NP); FL=D('falta',PE); PC=D('procura',FL); FM=D('e',PC); BT=D('ainda',FM)
c=lambda n,t,*a,**k:tela(clipe(n,t),*a,**k)
def lado(t): return c('corre',5.35+t*.62,1.62-.1*sm(seg(t,0,.3)),.46,.3,0,270,True)   # abre já na dor: mão na barriga e careta
def dorr(t): return c('corre',5.3+(t-FA)*.9,1.+.05*sm(seg(t,FA,FA+.2)),.5,.5,0,210,True)
def pista(t): return c('treno',.2+(t-HX)*1.1,1.05,.5,.5,0,120,True)
def volta(t): return c('corre',5.6+(t-VO)*1.,1.05,.5,.5,0,120,True)
def quedor(t): return c('corre',6.6+(t-QE)*1.1,1.6+.1*sm(seg(t,QE,MU)),.5,.3,0,230,True)
def caibra(t): return escuro(torso(t),.42)
def forra(t):
    f=torso(t)
    if t>FO-.1: forro(f,eo(seg(t,FO-.1,FO+.6)))
    return tela(f,1.+.14*sm(seg(t,EX,FI)),.5,.62)
def pele(t): f=camadas(t); nervos(f,t,sm(seg(t,D('cheia',FI)-.1,D('cheia',FI)+.4))); return tela(f,1.12,.5,.42,0,150)
def duas(t): return tela(camadas(t,.9*sm(seg(t,ES-.1,ES+.4))),1.,.5,.5,0,120)
def balanca(t): return tela(torso(t,sm(seg(t,QU,BA))),1.08,.5,.62)
def cheia(t):
    if t<BC: return c('prato',.2+(t-SE)*1.4,1.05,.5,.6,0,90,True)
    f=torso(t,1,eo(seg(t,BC,BC+.8))); alvo(f,150*K,520*K,t) if t>D('esfregar',BC) else 0; return tela(f,1.35,.5,.5)
def camisa(t): return c('corre',.3+(t-TI)*1.1,2.5,.47,.43,round(np.sin(t*21)*2)*6*(t>RA),0)
def irrita(t):
    f=camadas(t,1.3,sm(seg(t,DT,IR)),sm(seg(t,DT+.3,IR+.2))); faisca(f,t,seg(t,DT+.3,IR+.2)); return tela(f,1.12,.5,.45,0,120)
def dedo(t): return c('corre',7.+(t-AP)*.6,1.9,.42,.5)
def prova(t): return escuro(torso(t),.34)
def ombro(t):
    f=torso(t,.3); trilha(f,FR,1 if t>PQ else eo(seg(t,PQ-.2,PQ+.3)) if t>PQ-.2 else 0,(255,214,60),6,9)
    if t>PQ: pulso(f,FR,(t*1.2)%1)
    if t>OM-.3: trilha(f,OMB,1,(255,120,30),30,9); alvo(f,52*K,186*K,t)
    alvo(f,150*K,512*K,t); return f
def parar(t): return c('respira',.1+(t-NH)*.8,1.05,.5,.5,0,130,True)
def sopra(t): return c('respira',2.6+(t-EP)*.95,1.9+.1*sm(seg(t,EP,BI)),.5,.2,0,150,True)
def inclina(t): k=np.sin((t-IN)*3.); return tela(INC,1.06+.015*k,.5,.6,0,60,True)
def prato(t): return c('prato',.3+(t-AN)*.85,1.05,.5,.6,0,110,True)
def bebida(t): return c('prato',4.3+(t-BE)*.75,1.55,.72,.45,0,200,True)
def alerta(t): return escuro(c('respira',.5+(t-AG)*.4,1.1),.3)
def dupla(t): return c('prato',2.2+(t-FM)*1.2,1.1,.5,.55)
def fim(t): return c('corre',.1+(t-BT)*.95,1.,.5,.5,0,210,True)
ROT=[(0,lado),(FA-.35,dorr),(HX-.2,pista),(VO,volta),(QE,quedor),(MU,caibra),(EX,forra),(FI-.55,pele),(OR,duas),(QU,balanca),(SE-.07,cheia),(TI,camisa),(DT,irrita),(AP,dedo),(PV,prova),(TG,ombro),(NH,parar),(EP,sopra),(IN,inclina),(AN,prato),(BE-.15,bebida),(AG,alerta),(FM,dupla),(BT,fim)]
PALETA=dict(lado='o',volta='o',dorr='o',quedor='o',camisa='o',dedo='o',fim='o',parar='o',sopra='o',inclina='o',pista='p',prato='c',bebida='c',dupla='c',forra='t',balanca='t',cheia='t',ombro='t',pele='m',duas='m',irrita='m',caibra='d',prova='d',alerta='d')
AM={'o':lambda:[c('corre',0),c('corre',7),c('respira',2),INC],'p':lambda:[c('treno',1),c('treno',4)],'c':lambda:[c('prato',1),c('prato',5)],'t':lambda:[torso(0),ombro(PQ+1),cheia(TI-.1),AMO[:,:270].repeat(2,1)],'m':lambda:[camadas(0),irrita(IR+.3),AMO[:,:270].repeat(2,1)],'d':lambda:[caibra(0),alerta(AG+1)]}
TEC=[(VO+.2,MU,'DOR ABDOMINAL','TRANSITÓRIA DO EXERCÍCIO'),(MD,EX,'ELETROMIOGRAFIA','mede o sinal do músculo'),(FI+.1,OR,'PERITÔNIO PARIETAL','a pele que forra a barriga'),(OR+.6,EN,'PERITÔNIO VISCERAL','a capa dos órgãos'),(LI,QU,'LÍQUIDO PERITONEAL','deixa tudo escorregar'),(PQ,NH,'NERVO FRÊNICO','do pescoço ao diafragma')]
def chip(f,s,x,y,cor,t,t0,k=9):
    if t>=t0: cola(f,texto(s,k,(255,255,255) if cor!=AMAR else (20,12,30),cor),x,y+(-12 if t-t0<.06 else 0))
VM=(196,30,44); RX=(120,60,200); ESC=(20,12,30)
def quadro(n):
    n0=n; n=n//2*2; t=n/FPS; j=[i for i,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; g=ROT[j][1]; nome=g.__name__; f=g(t); p=PALETA[nome]
    if nome=='cheia' and t<BC: p='c'
    if j and t-ROT[j][0]<.08: f=cv2.addWeighted(f,1,np.full_like(f,255),.25,0)
    f=pixel(f,p,AM[p]).copy(); t=n0/FPS
    if nome=='pista': chip(f,'NO HYROX',540,1560,VM,t,HX-.2,10)
    if nome=='dorr' and t>=PG: chip(f,'NA RUA',540,1560,RX,t,PG,10)
    if nome=='dorr' and t>=FA: [cola(f,texto('AI!',12,AMAR if int(t*14)%2 else (255,255,255)),820,760)] if t<FA+.6 else 0
    if nome=='caibra':
        chip(f,'CÃIBRA?',540,700,RX,t,CB-.3,12)
        if t>NT: cv2.line(f,(230,700),(230+int(620*eo(seg(t,NT,NT+.25)))//6*6,700),VERM,28)
        if t>MD-.2:
            bloco(f,90,900,990,1290,(10,26,30)); bloco(f,102,912,978,1278,(16,52,56)); cola(f,texto('SINAL DO MÚSCULO',5,(150,240,220)),540,962)
            w=int(840*seg(t,MD,NT+.4))//12*12
            for i in range(0,w,12): y=1130+(int((i*7919)%5)-2)*3; bloco(f,120+i,y-6,132+i,y+6,(110,255,190))
            if t>NT: cola(f,texto('QUIETO',7,(110,255,190)),540,1228)
    if nome=='pele' and t>D('cheia',FI)-.1: chip(f,'NERVO',820,1290,ESC,t,D('cheia',FI),8)
    if nome=='duas':
        chip(f,'PELE DA BARRIGA',540,640,RX,t,OR,7); chip(f,'CAPA DO ÓRGÃO',540,1310,VM,t,OR+.55,7); 
        if t>LI-.2: cola(f,texto('LÍQUIDO',8,(255,255,255),(20,90,150)),540,1088)
    if nome=='balanca' and t>BA-.1: [bloco(f,x-w,y+q*6*s,x+w,y+q*6*s+6,(255,255,255)) for x in(120,960) for s,y in((1,1180),(-1,1020)) for q,w in enumerate((42,36,30,24,18,12,6))]
    if nome=='cheia' and t>=BC: chip(f,'BARRIGA CHEIA',540,1420,VM,t,BC,8)
    if nome=='camisa' and t>=RA:
        r=np.random.default_rng(int(t*12)); [bloco(f,x,y,x+int(r.integers(5,14))*6,y+6,(255,70,50)) for x,y in zip(r.integers(330,780,16),r.integers(620,1180,16))]; chip(f,'RALA, RALA, RALA',540,1450,VM,t,RA,8)
    if nome=='irrita': chip(f,'IRRITOU!',540,1530,VM,t,IR,11)
    if nome=='dedo': aponta(f,470,1010,'DÓI AQUI!',AMAR,540,1480,seg(t,AP+.3,AP+.7))
    if nome=='prova':
        for i,(a,b,t0,cor) in enumerate((('CAMADAS ESFREGANDO','a que mais encaixa hoje',PV+.3,(40,110,60)),('LIGAMENTOS PUXANDO','dos órgãos no diafragma',EXI,(60,46,90)),('NERVOS DA COLUNA','na altura das costelas',CO-.2,(60,46,90)))):
            if t<t0: continue
            y=640+i*250; ok=i==0 and t>EA; bloco(f,80,y-100,1000,y+100,(110,255,170) if ok else (150,130,190)); bloco(f,92,y-88,988,y+88,cor); cola(f,texto(a,6,(255,255,255)),540,y-36); cola(f,texto(b,5,AMAR if ok else (215,205,235)),540,y+42)
        if t>D('provado',PV)-.1: chip(f,'AINDA NÃO PROVADO',540,1440,VM,t,D('provado',PV)-.1,8)
    if nome=='parar': chip(f,'BAIXA O RITMO OU PARA',540,1560,RX,t,NH+.5,6)
    if nome=='sopra': chip(f,'SOLTA COM BIQUINHO' if t>D('soltar',EP) else 'ENCHE O PEITO',540,1500,RX,t,EP,7)
    if nome=='inclina': chip(f,'INCLINA E CONTRAI',540,1600,RX,t,IN,8)
    if nome=='prato' and t>=D('deixa',AN)-.1:
        k=eo(seg(t,D('deixa',AN),DH+.05)); chip(f,f'ESPERA {int(120*k)//60}H{int(120*k)%60:02d}',540,1500,VM if k<1 else (40,130,70),t,D('deixa',AN)-.1,11)
    if nome=='bebida': chip(f,'MUITO DOCE',540,1650,VM,t,D('muito',BE),10)
    if nome=='alerta':
        chip(f,'PAROU E NÃO PASSA',540,680,VM,t,NP,7); chip(f,'DOR NO PEITO',540,884,VM,t,PE-.2,8); chip(f,'FALTA DE AR FORTE',540,1088,VM,t,FL,8)
        if t>=PC: cola(f,texto('PROCURE ATENDIMENTO',7,ESC,AMAR),540,1290)
    if nome=='dupla': chip(f,'MARCA A DUPLA',540,1500,RX,t,FM+.2,9)
    if nome=='fim': chip(f,'QUER BATER TEMPO',540,1540,VM,t,BT+.2,8)
    tecnico(f,t,TEC)
    if t<PG: cola(f,texto('POR QUE DÓI',9),540,230); cola(f,texto('DO LADO CORRENDO?',8,AMAR),540,362)
    else: legenda(f,t,1290 if nome=='ombro' else 330)
    return f
