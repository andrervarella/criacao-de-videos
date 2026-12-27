# Reel "o pré-treino que formiga". Personagem só como figura; a voz é do narrador.
from base import *
import pele16 as P16, corpo16 as C16
from pele16 import Tela
COPO=arte('copo'); COCA=[arte(f'coca{i:02d}') for i in range(21)]; AG=[arte(f'agacha{i:02d}') for i in range(13)]
def frac(img,al): return img
tT=T
A1=tw('rosto')-.05; B0=tw('calma')-.06; C0=tw('quem')-.08; Cb=tw('beta-alanina'); D0=tw('você')-.05; D1=tw('cai')-.1; E0=tw('chega')-.05; NV=tw('nervinhos'); EN=tw('encosta'); MA=tw('mandam'); CE=tw('cérebro')-.15; SE=tw('sente'); F0=tw('ou')-.05; CI=tw('circulação'); F1=dep('e',CI)-.05; AC=tw('acordando'); F2=dep('é',AC)-.05; DQ=tw('daqui'); G0=tw('efeito')-.18; TO=tw('tomando')-.08; GU=tw('guardando'); SM=tw('semanas'); AJ=tw('te')-.05; H0=tw('então')-.06; H1=tw('funcionou'); H2=tw('se')-.12; FR=tw('fraco'); I0=tw('falta')-.42; Z0=tw('agora')-.06
def brilhinhos(f,t,cx,cy,rx,ry,n=16):
    g=np.random.default_rng(3)
    for q in range(n):
        a,b=g.uniform(-1,1,2); k=(t*2.2+q*.37)%1; s=int(5+9*np.sin(np.pi*k)); x,y=int(cx+a*rx),int(cy+b*ry-14*k); cv2.rectangle(f,(x-s//2-3,y-s//2-3),(x+s//2+3,y+s//2+3),(60,20,10),-1); cv2.rectangle(f,(x-s//2,y-s//2),(x+s//2,y+s//2),(255,226,110),-1)
def gancho(t):
    f=academia(); 
    if t<A1: e=4.0+.10*sm(seg(t,0,A1)); cola(f,COPO,540,1920-128*e+30,e,1.2*np.sin(t*2.6))
    else:
        k=sm(seg(t,A1,A1+.5)); e=4.1+2.3*k; i=min(20,int((t-A1)*13)); i=i if i<4 else 4+(i-4)%15; tr=np.sin(t*50)*5*(i>2); cola(f,COCA[i],540+tr,1920-128*e+30+620*k,e)
        if t>A1+.35: brilhinhos(f,t,540,1920-128*e+30+620*k-82*e,24*e,20*e)
    return f
def calma(t): f=academia(); e=.86+.02*sm(seg(t,B0,C0)); cola(f,S['joinha'],540,1010+768*(e-.42),e); return f
def copo(t):
    T=P16.copo(t,seg(t,Cb-.1,Cb+.5))
    if t>=D0: k=sm(seg(t,D0,D1)); T2=T.c.copy(); T.c[:]=0; P16.liso(T); M=np.float32([[1,0,0],[0,1,-520*k]]); T.c[:]=np.maximum(cv2.warpAffine(T2,M,(360,640),borderValue=(20,10,18)),0)
    return encolhe(T.up(),.88,470)
def sangue(t):
    T=P16.sangue(t,(180,320,1.)); a=tw('quinze')
    return T.up()
CAMP=[(E0,(180,240,2.0)),(NV-.4,(180,300,1.12)),(EN-.1,(180,300,1.12)),(EN+.7,(180,272,1.42)),(MA+.1,(180,272,1.42)),(CE,(180,520,1.6))]
def pele(t):
    if t<F0:
        T=P16.pele(t,dict(chega=seg(t,tw('beta-alanina',2)-.1,EN+.35),dor=float(t>=EN+.45)),camera(t,CAMP))
    else:
        k=seg(t,DQ+.05,DQ+.75); T=P16.pele(t,dict(chega=1-k,dor=float(k<.25)),(180,300,1.12+.10*seg(t,F2,G0)))
    return T.up()
def cerebro(t): return P16.cerebro(t,1,float(t>=SE+.1)).up()
def nao_sangue(t): f=P16.sangue(t).up(); xis(f,540,1000,t,CI+.35); return f
def nao_musculo(t): f=P16.reserva(t,0).up(); xis(f,540,990,t,AC+.2); return f
def treino(t):
    f=academia(.75); a=t-(G0 if t<TO else AJ); i=int(round((.5-.5*np.cos(a*3.4))*12)); e=4.15; cola(f,AG[i],560,1455-128*e+10,e); return f
def reserva(t):
    T=P16.reserva(t,.12+.88*sm(seg(t,GU-.2,AJ-.1))); a=tw('semanas')-.45
    return encolhe(T.up(),.86,430)
def fecho(t):
    f=academia(.42)
    if t<H2: diferente(f,'FORMIGOU','FUNCIONOU',760,t,tw('formigar',2),H1-.1)
    else: diferente(f,'NÃO FORMIGOU','FRACO',760,t,tw('formigou',2)-.2,FR-.15)
    return f
def alerta(t):
    f=np.zeros((H,W,3),np.uint8); f[:]=(58,10,16); f[::12]=(50,8,14)
    for i,(s,a) in enumerate((('FALTA DE AR',tw('falta')),('INCHAÇO',tw('inchaço')),('PLACAS NA PELE',tw('placas')))):
        if t>=a: cola(f,texto(s,96),540,780+i*170,back(seg(t,a,a+.2)))
    a=tw('busca')
    if t>=a: cola(f,texto('BUSCA AJUDA',84,(20,12,14),AMAR),540,1340,back(seg(t,a,a+.2)))
    return f
ROT=[(0,gancho),(B0,calma),(C0,copo),(D1,sangue),(E0,pele),(CE,cerebro),(F0,nao_sangue),(F1,nao_musculo),(F2,pele),(G0,treino),(TO,reserva),(AJ,treino),(H0,fecho),(I0,alerta),(Z0,lambda t:gancho(t-T))]
NS=dep('só',E0)-.05
TEC=[(B0+.1,C0,'PARESTESIA','formigamento passageiro na pele'),(Cb,D1,'BETA-ALANINA','aminoácido que forma a carnosina'),(D1+.1,NS,'ABSORÇÃO','pico do formigamento em ~15 min'),(NS,EN-.05,'NEURÔNIOS SENSITIVOS','terminações nervosas da pele'),(EN-.05,CE,'RECEPTOR MrgprD','ativado pela beta-alanina'),(CE,F0,'VIA SENSITIVA','nervo, medula e cérebro'),
 (F2,G0,'EFEITO TRANSITÓRIO','passa sem tratamento'),(TO,AJ,'CARNOSINA MUSCULAR','sobe com semanas de uso'),(AJ,H0,'EFEITO TAMPÃO','segura a acidez no esforço intenso'),(tw('placas')+.2,Z0,'POSSÍVEL REAÇÃO ALÉRGICA','atendimento imediato')]
def quadro(n):
    t=n/FPS; f=[r for r in ROT if r[0]<=t+1e-9][-1][1](t)
    tecnico(f,t,TEC)
    if not H0<=t<Z0: legenda(f,t)      # nessas cenas o texto grande já é a legenda
    return f
