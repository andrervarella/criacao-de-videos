# A bebida e o treino: bigodudo da festa (6) e queixudo de ressaca (1)
from comum import *
from viva import Viva
VE=(214,24,36); AZ=(28,96,190); LAR=(232,120,30); BR=(255,255,255); ROXO=(96,40,160)
CB=D('hoje')-.1; OL=D('olha')-.05; ES=D('no',OL)-.05; RI=D('no',ES+.2)-.05; DS=D('e',D('inteira'))-.02; AC=D('no',DS)-.05; FI=D('e',AC)-.05; AT=D('e',FI+.2)-.05; GR=D('por',AT)-.05; AG=D('então')-.05; TE=D('mas',AG)-.05; DE=D('e',TE)-.05; RF=D('com',DE)-.05; QG=D('e',D('proteína',RF))-.05; MD=D('com',D('fila',QG))-.05; SO=D('e',D('horas'))-.05; MA=D('mas',SO)-.05; PT=D('aí',MA)-.05; CL=D('calma')-.03; UN=D('uma',CL)-.03; VB=D('hoje',UN)-.05; TP=D('treino',VB)-.05; MN=D('manda')-.05
ida=lambda t,v=1.,a=0.,b=3.9:a+(lambda q:q if q<b-a else 2*(b-a)-q)((t*v)%(2*(b-a)))
_r=[(775,180),(950,122),(228,748),(405,680),(550,592),(692,518),(718,978),(893,974),(1065,915),(137,1234),(224,1370),(338,1496),(644,1723),(838,1648),(1025,1575)]
REF=Viva(R+'/arte/reforma.jpg',[(x,y,72,72,7,15,.05,6.5,i*1.1) for i,(x,y) in enumerate(_r)])
FIL=Viva(R+'/arte/fila.jpg',[(330,470,330,330,0,-7,.02,2.6,0),(490,800,150,110,8,-12,0,4,1),(742,690,118,125,14,34,.05,9,0),(965,560,92,105,12,30,.05,10,1.4),(1040,785,84,95,10,26,.05,9.5,2.6)]+[(x,y,r,r,4,7,.035,4+i*.3,i*1.3) for i,(x,y,r) in enumerate([(160,1040,62),(235,1155,82),(355,1290,92),(490,1445,112),(668,1580,122),(866,1765,158)])])
RED=Viva(R+'/arte/rede.jpg',[(585,830,330,230,34,-10,.012,2.1,0),(250,1240,190,135,0,-3,.05,2.2,.6),(880,1345,190,140,0,-3,.05,2.0,2.2),(840,1690,110,120,6,-6,.05,3.2,1)])
e_=lambda L,r,ax,ay,q,v:[(x*2.4,y*2.4,(r if not isinstance(r,tuple) else r[i%len(r)]),(r if not isinstance(r,tuple) else r[i%len(r)]),ax*(1 if i%2 else -1),ay,q,v+.35*(i%4),i*1.37) for i,(x,y) in enumerate(L)]
EST=Viva(R+'/arte/estomago.jpg',[(840,456,290,270,10,0,.035,3.2,0)]+e_([(280,350),(180,420),(420,370),(310,455),(400,505)],100,10,44,.06,8))
RIM=Viva(R+'/arte/rim.jpg',[(290,480,290,350,9,0,.03,7,0),(936,500,290,350,9,0,.03,7,1.5)]+e_([(145,262),(190,300),(235,360),(265,432),(320,535),(340,635),(360,265),(340,330),(340,405),(385,480),(430,590)],62,9,17,.07,9)+e_([(295,725),(455,705),(395,820)],120,13,26,.05,8)+[(257,1390,130,95,0,0,.07,2.4,0),(108,1236,105,120,9,-16,.05,10,0),(427,1308,105,120,9,-16,.05,10,1)])
DES=Viva(R+'/arte/deserto.jpg',[(528,1008,170,190,20,12,.04,5,0),(833,715,120,120,0,0,.06,4,0),(576,250,700,260,0,0,.03,2.2,1)])
ACE=Viva(R+'/arte/acetaldeido.jpg',[(600,340,440,330,12,0,.03,8,0)]+e_([(25,205),(80,230),(38,290),(95,365)],95,12,26,.06,8)+e_([(212,335),(225,440)],125,22,22,.07,7)+e_([(325,405),(350,500),(290,575)],100,12,13,.05,8)+e_([(410,380),(435,310),(440,455),(425,545)],85,7,20,.03,2.6))
ALE=Viva(R+'/arte/alerta.jpg',[(600,1030,330,330,16,46,.05,9,0)]+e_([(72,290),(170,250),(235,200),(305,240),(355,290),(400,370)],105,13,26,.05,10)+e_([(45,125),(400,205),(65,500),(385,610)],130,16,14,.04,6))
CAB=Viva(R+'/arte/cabeca.jpg',[(564,470,420,380,0,0,.05,9.4,0),(566,690,330,150,7,0,.03,4,1),(600,1150,420,260,0,0,.03,2.4,0)])
AGU=Viva(R+'/arte/agua.jpg',[(540,470,370,330,9,0,.02,2.6,0),(620,1300,420,320,0,0,.02,2.2,1)])
rg_=np.random.default_rng(4).uniform(size=(70,4))
def brilho(f,t,cor=(255,214,110),n=46,v=1.):   # faíscas quadradas subindo
    for a,b,d,e in rg_[:n]:
        k=(t*.28*v+a)%1; x=int(b*1080+18*np.sin(t*2+d*9)); y=int(1920-k*2000); s=int(3+5*e); m=.75*np.sin(np.pi*k); q=f[max(0,y-s):y+s,max(0,x-s):x+s]; q[:]=(q*(1-m)+np.array(cor)*m).astype(np.uint8)
    return f
puls=lambda t:max(0.,np.sin(t*9.4))**6   # latejada da dor de cabeça
def cab_(t,u,z,cx,cy): p=puls(u); f=tela(CAB(u),z+.025*p,cx,cy); return cv2.addWeighted(f,1,np.full_like(f,(255,40,30)),.14*p,0)
def gancho(t): return c('reveillon',ida(t+.3),1.02+.03*t/2,.5,.2)
def cabeca(t): k=eo(seg(t,CB,CB+.25)); return cab_(t,t-CB,1.35-.3*k,.5,.25)
def entra(t): k=sm(seg(t,OL+.25,ES)); return cab_(t,t-CB,1.05+2.3*k,.5,.25+.31*k)
def estomago(t): u=t-ES; k=sm(seg(t,ES+.2,ES+1)); j=sm(seg(t,D('daí')-.2,D('enjoo'))); return tela(EST(u),1.75-.7*k+.45*j,.6-.1*k+.2*j,.5-.08*k-.2*j)
def rim(t): u=t-RI; k=sm(seg(t,D('água',RI)-.05,D('xixi')+.15)); return tela(RIM(u),2.0-.97*k,.2+.3*k,.66-.2*k)
def deserto(t): k=sm(seg(t,DS,D('deserto')+.1)); return tela(DES(t-DS),1.05+.65*k,.5-.04*k,.4+.08*k)
def acetal(t): k=sm(seg(t,D('coisa')-.3,D('tóxica'))); j=sm(seg(t,D('acetaldeído')-.1,FI)); return tela(ACE(t-AC),1.06+.75*k-.35*j,.42+.02*k+.16*j,.22+.22*k)
def corre(t): k=sm(seg(t,FI+.2,AT-.3)); return tela(FIL(t-FI),1.5-.45*k,.45+.05*k,.2+.25*k)
def alerta(t):
    u=t-AT; k=sm(seg(t,AT,GR)); z=1.05+.4*k; q=3.5*np.sin(u*41); f=tela(ALE(u),z,.5+q/1000,.42+.06*k+.7*q/1000); return brilho(cv2.addWeighted(f,1,np.full_like(f,(255,30,20)),.10*(1+np.sin(u*8)),0),u,(255,170,60),60,1.6)
def gripe(t): return cab_(t,t-GR,1.3+.12*seg(t,GR,AG),.5,.2)
def agua_(t): return tela(AGU(t-AG),1.03+.08*seg(t,AG,TE),.55,.35)
def tempo(t): k=sm(seg(t,TE,TE+.7)); return tela(AGU(t-AG),1.1+1.0*k,.55+.27*k,.35-.22*k)
def reforma(t): u=t-DE; return brilho(tela(REF(u),1.05+.25*sm(seg(t,DE,RF)),.35,.38+.12*seg(t,DE,RF)),u)
def lenta(t):
    k=sm(seg(t,RF+.5,D('desacelera')+.5)); u=(t-RF)*(1-.75*k)+.75*k*.9; f=tela(REF(u,1-.65*k),1.3+.05*seg(t,RF,QG),.45,.30).astype(np.float32); g=f.mean(2,keepdims=True)
    return np.clip(f*(1-.45*k)+g*np.float32([.55,.62,.85])*.5*k,0,255).astype(np.uint8)
def fim_fila(t): k=sm(seg(t,QG+.9,D('fila',QG)+.2)); return tela(FIL(t-QG),1.03+1.1*k,.5+.28*k,.5+.42*k)
def rede(t): return tela(RED(t-MD),1.04+.06*seg(t,MD,SO),.5,.4)
def sono(t): return c('sono',ida(t-SO),1.04,.45,.4)
def pior(t): k=sm(seg(t,MA-.1,MA+.6)); return c('sono',ida(t-SO),1.04+.95*k,.45-.13*k,.4-.13*k)
def perdi(t): k=sm(seg(t,PT,PT+.9)); return c('ressaca',ida(t-PT,.8,1.5,3.9),1.2+.45*k,.52,.18)
def calma(t): return c('dupla',ida(t-CL),1.25,.2,.1)
def ano(t): return escuro(cv2.GaussianBlur(tela(REF(t-UN),1.3,.45,.3),(0,0),10),.45)
def dica(t): return c('dupla',ida(t-VB,1.,.5,3.9),1.02+.10*seg(t,VB,TP),.3,.25)
def espera(t): return c('ressaca',ida(t-TP,1.,.3,3.9),1.04+.12*seg(t,TP,MN),.5,.3)
def manda(t): return c('reveillon',ida(t-MN,1.,.4,3.9),1.22-.2*sm(seg(t,MN,T)),.5,.2)
ROT=[(0,gancho),(CB,cabeca),(OL,entra),(ES,estomago),(RI,rim),(DS,deserto),(AC,acetal),(FI,corre),(AT,alerta),(GR,gripe),(AG,agua_),(TE,tempo),(DE,reforma),(RF,lenta),(QG,fim_fila),(MD,rede),(SO,sono),(MA,pior),(PT,perdi),(CL,calma),(UN,ano),(VB,dica),(TP,espera),(MN,manda)]
PAL_={}
TEC=[(ES+.9,D('daí')+.1,'MUCOSA DO ESTÔMAGO','a parede fica irritada'),(RI+.3,D('xixi')-.05,'HORMÔNIO ANTIDIURÉTICO','manda o rim segurar água'),(D('acetaldeído')-.15,FI,'ACETALDEÍDO','mais tóxico que o álcool'),(FI+.3,AT,'METABOLISMO DO ÁLCOOL','ele passa na frente'),(AT+.5,GR,'INFLAMAÇÃO','as defesas soltam sinais'),(D('depois',DE),RF,'SÍNTESE PROTEICA','o corpo construindo músculo'),(SO+.3,MA,'SONO','apaga mais rápido'),(MA+.2,PT,'SONO REM','a fase dos sonhos encolhe')]
def zzz(f,t,x,y,p=0.,k0=7):
    for i in range(3):
        k=(t*.45+p+i/3)%1; cola(f,texto('Z',int(k0+7*k),(190,215,255)),x+60*k+14*np.sin(t*3+i),y-230*k,1,float(np.sin(np.pi*k)))
def extra(f,nome,t):
    if nome=='gancho': cola(f,texto('SKOLAPSO: A QUE DERRUBA!',5,AMAR,(70,30,110)),540,1560)
    if nome=='cabeca' and t>=D('ressaca')-.05: chip(f,'RESSACA DA VIRADA',540,190,VE,t,D('ressaca')-.05,7)
    if nome=='agua_': chip(f,'ÁGUA MATA A SEDE' if t>=D('mata') else 'NÃO CURA!',540,1700,AZ if t>=D('mata') else VE,t,D('mata') if t>=D('mata') else D('não',AG)-.05,8)
    if nome=='tempo': chip(f,'SÓ O TEMPO',540,1560,VD,t,D('resolve')-.05,11)
    if nome=='lenta':
        k=1-.24*sm(seg(t,D('rendeu')-.1,D('menos',RF))); barra(f,k,'MÚSCULO NOVO',1390,(70,210,120) if k>.9 else (255,150,70)); chip(f,'-24%',540,1590,VE,t,D('menos',RF)-.05,10); cola(f,texto('DEPOIS DE BEBER PESADO',4,BR,ESC),540,1715)
        if t>D('desacelera')+.3: zzz(f,t,300,760); zzz(f,t,830,560,.4)
    if nome=='rede':
        barra(f,1-.73*sm(seg(t,D('despenca')-.25,D('despenca')+.5)),'QUEIMA DE GORDURA',1560,(255,120,50)); zzz(f,t,330,1060); zzz(f,t,930,1130,.5)
        if t<D('algumas')-.05: cola(f,texto('POR ALGUMAS HORAS',5,BR,ESC),540,1712)
    if nome in('sono','pior'): zzz(f,t,800 if nome=='sono' else 900,620 if nome=='sono' else 900,0,9)
    if nome=='ano':
        ver=int(1+30*sm(seg(t,D('festa')-.3,VB-.4))) if t>=D('festa')-.3 else 1; ap=seg(t,UN,UN+.5)
        rui=set([180]+[int(q) for q in np.linspace(3,362,30)][:ver-1])
        for i in range(365):
            if i/365>ap: break
            x,y=104+(i%19)*46,560+(i//19)*46; bloco(f,x-3,y-3,x+41,y+41,ESC); bloco(f,x,y,x+38,y+38,VE if i in rui and t>=D('noite',UN)-.05 else (70,200,110)); bloco(f,x,y,x+38,y+8,(255,120,120) if i in rui and t>=D('noite',UN)-.05 else (150,240,170))
        cola(f,texto('SEU ANO DE TREINO' if ver==1 else 'A FESTA VIROU ROTINA',6,BR,VD if ver==1 else VE),540,1570)
    if nome=='dica':
        for p,q,y,cor in(('água','ÁGUA',1390,AZ),('comida','COMIDA LEVE',1525,VD),('descanso','DESCANSO',1660,RX_)): chip(f,q,540,y,cor,t,D(p,VB)-.05,8)
    if nome=='espera' and t>=D('só',TP): chip(f,'HOJE NÃO!',540,1590,VE,t,D('só',TP),12)
    if nome=='manda' and t>=D('sumiu')-.05: chip(f,'SUMIU DO GRUPO',540,1570,VE,t,D('sumiu')-.05,9)
def leg(nome,t):
    return dict(gancho=1400,cabeca=1150,entra=1330,estomago=1440,rim=1400,deserto=1470,acetal=1440,corre=1360,alerta=1400,gripe=1330,agua_=1540,tempo=1330,reforma=1400,lenta=330,fim_fila=420,rede=330,sono=1330,pior=1400,perdi=1330,calma=1330,ano=400,dica=1130,espera=1290,manda=1400)[nome]
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg)
assert all(a[0]<b[0] for a,b in zip(ROT,ROT[1:])),[(r[0],r[1].__name__) for r in ROT]
