# A bebida e o treino: bigodudo da festa (6) e queixudo de ressaca (1)
from comum import *
from viva import Viva
VE=(214,24,36); AZ=(28,96,190); LAR=(232,120,30); BR=(255,255,255); ROXO=(96,40,160)
OL=D('olha'); DE=D('depois'); AL=D('aí')-.05; EN=D('então')-.05; RF=D('e',D('logo')); QG=D('e',D('proteína',RF)); MD=D('com',D('também')); SO=D('e',D('horas')); MA=D('mas',SO); ND=D('no',MA); PT=D('aí',ND); CL=D('calma'); UN=D('uma',CL); PR=D('o',D('treino',UN)); VB=D('vai',PR); MN=D('manda'); SX=D('e',D('segunda'))
ida=lambda t,v=1.,a=0.,b=3.9:a+(lambda q:q if q<b-a else 2*(b-a)-q)((t*v)%(2*(b-a)))
_r=[(775,180),(950,122),(228,748),(405,680),(550,592),(692,518),(718,978),(893,974),(1065,915),(137,1234),(224,1370),(338,1496),(644,1723),(838,1648),(1025,1575)]
REF=Viva(R+'/arte/reforma.jpg',[(x,y,72,72,7,15,.05,6.5,i*1.1) for i,(x,y) in enumerate(_r)])
FIL=Viva(R+'/arte/fila.jpg',[(330,470,330,330,0,-7,.02,2.6,0),(490,800,150,110,8,-12,0,4,1),(742,690,118,125,14,34,.05,9,0),(965,560,92,105,12,30,.05,10,1.4),(1040,785,84,95,10,26,.05,9.5,2.6)]+[(x,y,r,r,4,7,.035,4+i*.3,i*1.3) for i,(x,y,r) in enumerate([(160,1040,62),(235,1155,82),(355,1290,92),(490,1445,112),(668,1580,122),(866,1765,158)])])
RED=Viva(R+'/arte/rede.jpg',[(585,830,330,230,34,-10,.012,2.1,0),(250,1240,190,135,0,-3,.05,2.2,.6),(880,1345,190,140,0,-3,.05,2.0,2.2),(840,1690,110,120,6,-6,.05,3.2,1)])
rg_=np.random.default_rng(4).uniform(size=(70,4))
def brilho(f,t,cor=(255,214,110),n=46,v=1.):   # faíscas quadradas subindo
    for a,b,d,e in rg_[:n]:
        k=(t*.28*v+a)%1; x=int(b*1080+18*np.sin(t*2+d*9)); y=int(1920-k*2000); s=int(3+5*e); m=.75*np.sin(np.pi*k); q=f[max(0,y-s):y+s,max(0,x-s):x+s]; q[:]=(q*(1-m)+np.array(cor)*m).astype(np.uint8)
    return f
def gancho(t): return c('bigode',ida(t),1.03+.03*t/4,.5,.25)
def olha(t): k=sm(seg(t,OL+.7,DE)); return c('ressaca',ida(t-OL,1.,.1,3.9),1.05+1.5*k,.5-.27*k,.3+.12*k)
def reforma(t): u=t-DE; return brilho(tela(REF(u),1.05+.25*sm(seg(t,DE,AL)),.35,.38+.12*seg(t,DE,AL)),u)
def alcool(t): k=sm(seg(t,EN-.3,EN+.5)); return tela(FIL(t-AL),2.0-.97*k,.78-.28*k,.28+.12*k)
def lenta(t):
    k=sm(seg(t,RF+.5,D('desacelera')+.5)); u=(t-RF)*(1-.75*k)+.75*k*.9; f=tela(REF(u,1-.65*k),1.3+.05*seg(t,RF,QG),.45,.30).astype(np.float32); g=f.mean(2,keepdims=True)
    return np.clip(f*(1-.45*k)+g*np.float32([.55,.62,.85])*.5*k,0,255).astype(np.uint8)
def fim_fila(t): k=sm(seg(t,QG+.9,D('fila',QG)+.2)); return tela(FIL(t-AL),1.03+1.1*k,.5+.28*k,.5+.42*k)
def rede(t): return tela(RED(t-MD),1.04+.06*seg(t,MD,SO),.5,.4)
def sono(t): return c('sono',ida(t-SO),1.04,.45,.4)
def pior(t): k=sm(seg(t,MA-.1,MA+.6)); return c('sono',ida(t-SO),1.04+.95*k,.45-.13*k,.4-.13*k)
def barra_v(t): return c('ressaca',ida(t-ND,1.,.3,3.9),1.04,.5,.4)
def perdi(t): k=sm(seg(t,PT,PT+.9)); return c('ressaca',ida(t-PT,.8,1.5,3.9),1.2+.45*k,.52,.18)
def calma(t): return c('dupla',ida(t-CL),1.25,.2,.1)
def ano(t): return escuro(cv2.GaussianBlur(tela(REF(t-UN),1.3,.45,.3),(0,0),10),.45)
def dica(t): return c('dupla',ida(t-VB,1.,.5,3.9),1.02+.10*seg(t,VB,MN),.3,.25)
def manda(t): k=sm(seg(t,MN+.3,D('amigo')+.3)); return c('dupla',ida(t-MN,1.,1.2,3.9),1.05+.5*k,.5+.3*k,.3+.02*k)
def some(t): return c('bigode',ida(t-SX,1.,1.,3.9),1.18-.12*seg(t,SX,T),.55,.2)
ROT=[(0,gancho),(OL,olha),(DE,reforma),(AL,alcool),(RF,lenta),(QG,fim_fila),(MD,rede),(SO,sono),(MA,pior),(ND,barra_v),(PT,perdi),(CL,calma),(UN,ano),(VB,dica),(MN,manda),(SX,some)]
PAL_={}
TEC=[(DE+1.2,AL,'SÍNTESE PROTEICA','o corpo construindo músculo'),(D('tem',AL),EN,'ÁLCOOL','não tem onde guardar'),(EN+.5,RF,'METABOLISMO DO ÁLCOOL','ele passa na frente'),(SO+.3,MA,'SONO','apaga mais rápido'),(MA+.2,ND,'SONO REM','a fase dos sonhos encolhe')]
def zzz(f,t,x,y,p=0.,k0=7):
    for i in range(3):
        k=(t*.45+p+i/3)%1; cola(f,texto('Z',int(k0+7*k),(190,215,255)),x+60*k+14*np.sin(t*3+i),y-230*k,1,float(np.sin(np.pi*k)))
def extra(f,nome,t):
    if nome=='gancho' and t>=D('virou'):
        n=min(8,1+int(8*seg(t,D('virou'),D('latinhas')))); chip(f,f'{n} '+('LATA' if n==1 else 'LATAS'),540,1560,VE,t,D('virou'),13)
    if nome=='lenta':
        k=1-.24*sm(seg(t,D('rendeu')-.1,D('menos',RF))); barra(f,k,'MÚSCULO NOVO',1390,(70,210,120) if k>.9 else (255,150,70)); chip(f,'-24%',540,1590,VE,t,D('menos',RF)-.05,10); cola(f,texto('DEPOIS DE BEBER PESADO',4,BR,ESC),540,1715)
        if t>D('desacelera')+.3: zzz(f,t,300,760); zzz(f,t,830,560,.4)
    if nome=='rede':
        barra(f,1-.73*sm(seg(t,D('despenca')-.25,D('despenca')+.5)),'QUEIMA DE GORDURA',1560,(255,120,50)); zzz(f,t,330,1060); zzz(f,t,930,1130,.5)
        if t<D('algumas')-.05: cola(f,texto('POR ALGUMAS HORAS',5,BR,ESC),540,1712)
    if nome in('sono','pior'): zzz(f,t,800 if nome=='sono' else 900,620 if nome=='sono' else 900,0,9)
    if nome=='barra_v': chip(f,'100 KG?' if t>=D('cem')-.05 else '0 KG DE PESO',540,1560,VE if t>=D('cem')-.05 else ESC,t,D('barra')-.05,11)
    if nome=='ano':
        ver=int(1+30*sm(seg(t,D('festa')-.3,VB-.4))) if t>=D('festa')-.3 else 1; ap=seg(t,UN,UN+.5)
        rui=set([180]+[int(q) for q in np.linspace(3,362,30)][:ver-1])
        for i in range(365):
            if i/365>ap: break
            x,y=104+(i%19)*46,560+(i//19)*46; bloco(f,x-3,y-3,x+41,y+41,ESC); bloco(f,x,y,x+38,y+38,VE if i in rui and t>=D('noite',UN)-.05 else (70,200,110)); bloco(f,x,y,x+38,y+8,(255,120,120) if i in rui and t>=D('noite',UN)-.05 else (150,240,170))
        cola(f,texto('SEU ANO DE TREINO' if ver==1 else 'A FESTA VIROU ROTINA',6,BR,VD if ver==1 else VE),540,1570)
    if nome=='dica':
        for p,s,y,cor in(('menos','MENOS BEBIDA',1330,AZ),('come','COMIDA ANTES',1465,VD),('água','ÁGUA',1600,AZ),('dirige','NÃO DIRIGE!',1735,VE)): chip(f,s,540,y,cor,t,D(p,VB)-.05,7)
def leg(nome,t):
    return dict(gancho=1290,olha=1330,reforma=1400,alcool=1330,lenta=330,fim_fila=420,rede=330,sono=1330,pior=1400,barra_v=1330,perdi=1330,calma=1330,ano=400,dica=1130,manda=1330,some=1330)[nome]
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg)
assert all(a[0]<b[0] for a,b in zip(ROT,ROT[1:])),[(r[0],r[1].__name__) for r in ROT]
