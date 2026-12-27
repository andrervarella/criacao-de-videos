# Reel "como o músculo cresce". A voz é do narrador; o personagem é só figura.
from base import *
import obra as O, corpo16 as C16, pele16 as P16
import sys; sys.path.insert(0,os.path.join(PER,'..','em-alta')); import rosca_barra
RO=[q[:,:,[2,1,0,3]].copy() for q in rosca_barra.quadros(15)]; EB=1.12   # rosca com barra: personagem-2d/em-alta/rosca_barra.py
d=dep
RA=tw('rasga'); B0=tw('não')-.06; C0=tw('assim',fim=True)+.12; D0=dep('a',tw('difícil'))-.08; PX=tw('puxada'); SE=tw('sente'); E0=tw('tipo')-.18; AP=tw('apertar'); BO=tw('botão'); PE=tw('pesado'); RE=tw('reforçar')
F0=tw('só')-.05; G0=tw('obra')-.16; G1=tw('um',3) if False else dep('um',G0); G2=tw('dois'); H0=tw('corpo')-.18; CO=tw('comeu'); I0=tw('chega')-.18; J0=tw('montando')-.15; GR=tw('grossa'); K0=tw('só',2)-.05; ESP=tw('espelho'); SEM=tw('semanas')
L0=tw('comeu',2)-.06; M0=tw('devagar',fim=True)+.12; QA=tw('quase'); SU=tw('subir'); P2=dep('peso',SU); R2=tw('repetição'); N0=tw('então')-.06; V0=dep('e',R2)-.06; VL=tw('volume'); UM=dep('uma',VL); EX=dep('só',UM)-.05; SO=tw('sofrer'); Z0=tw('agora')-.06
def frase(t):   # fase da rosca: sobe e desce com calma
    k=.5-.5*np.cos(t*2.5); return min(14,int(round(k*14)))
def rosca(t,treme=0.,k=1.):   # de lado, cotovelo parado, punho sempre supinado
    f=academia(.6*k+.1); cola(f,RO[frase(t)],499+treme*3*np.sin(t*60),1925-550*EB,EB); return f
def raio(f,P,k,g=1.):
    P=np.array(P,int); n=max(2,int(len(P)*k)); cv2.polylines(f,[P[:n]],False,(20,4,8),int(34*g)); cv2.polylines(f,[P[:n]],False,(226,34,44),int(18*g)); cv2.polylines(f,[P[:n]],False,(255,190,170),int(5*g))
def gancho(t): return rosca(t+.2)
def mito(t):
    f=encolhe(O.musculo(t,.35).up(),.92,480); k=seg(t,B0-.0,B0+.22); raio(f,[(430,700),(520,770),(470,830),(590,890),(520,950),(640,1010),(590,1080)],k); xis(f,540,900,t,B0+.35); return f
def forca(t): return rosca(t,treme=1.*(t>tw('peso')-.1))
def fibra(t): return O.puxada(t,eo(seg(t,PX-.15,PX+.5)),seg(t,SE-.1,SE+.2)).up()
def pedreiros(T,t,L,sono=False,k=1.):
    for i,(x,y,v) in enumerate(L):
        s=O.SONO[4+int(t*4+i*2)%9] if sono else O.BATE[int(t*13+i*3)%8]; O.poe(T,s,x,y,1.02*k,v)
def botao(t):
    q=seg(t,E0+.1,AP+.1); peso=230*(1-q*q); ap=eo(seg(t,AP+.1,AP+.25)); on=float(t>AP+.15)*(.6+.4*np.sin(t*12)); T=O.botao(t,ap,peso,on,1.25)
    k=back(seg(t,PE,PE+.25))
    if t>=PE: O.poe(T,O.BATE[int(t*12)%8],58,236,1.15*k,True); O.poe(T,O.BATE[int(t*12+4)%8],304,236,1.15*k)
    return T.up()
def chip(f,s,x,y,t,a,cor=RED):
    c=texto(s,62,(255,255,255),cor,900); cola(f,c,x,y,back(seg(t,a,a+.2)))
def treino(t): return rosca(t,treme=1.)
L3=[(52,196,True),(314,196,False),(52,424,True),(314,424,False)]
def obra(t):
    T,r=O.corte(t,19); pedreiros(T,t,L3[:2+2*(t>G1)],k=back(seg(t,G0,G0+.25))); f=T.up()
    if t>=G1-.05: chip(f,'+1 DIA' if t<G2-.05 else '+2 DIAS',540,1380,t,G1-.05 if t<G2-.05 else G2-.05)
    return f
def prato(t):
    T=O.Tela((180,320,1.)); O.liso(T); O.poe(T,O.PRATO,180,270+3*np.sin(t*4),2.25*back(seg(t,H0,H0+.25)))
    if t>=CO:
        for q in range(12): k=(t-CO)*1.5-q*.09; k=max(0,min(1,k)); a=q*.55+3.4; O.amino(T,180+(60+78*(q%3)/2)*np.cos(q*2.4)*k,300+k*(120+16*(q%4)),1.5*min(1,k*3),q+t,q) if k>0 else None
    return T.up()
def sangue(t):
    o=P16.mol; P16.mol=lambda T,x,y,s=1.,a=0.,luz=0.: O.amino(T,x,y,s,a,int(abs(a-t)+.5))
    try: return P16.sangue(t).up()
    finally: P16.mol=o
def monta(t):
    n=19+18*sm(seg(t,J0+.2,GR+.1)); T,r=O.corte(t,n,esc=.98)
    for q in range(8):
        k=(t*.9+q/8)%1; a=q*2.4; R0=215; rr=R0+(r-6-R0)*k
        if t<GR and 300+rr*np.sin(a)>158: O.amino(T,180+rr*np.cos(a),300+rr*np.sin(a),1.15,q+t,q)
    pedreiros(T,t,[(44,150,True),(318,150,False),(44,446,True),(318,446,False)]); return T.up()
def semanas(t):
    k=seg(t,tw('cada'),SEM+.1); f=encolhe(O.musculo(t,.35+.45*np.floor(k*8)/8).up(),.90,450); n=1+min(7,int(k*8)); chip(f,f'SEMANA {n}',540,1385,t,K0); return f
def cansado(t):
    T,r=O.corte(t,19); T.c[:]=(T.c*.62).astype(np.uint8); pedreiros(T,t,L3,True)
    c=T.c[150,60].copy(); T.elip((180,176),20,20,'osso',0,.2); yy,xx=np.mgrid[140:210,145:225]; T.c[140:210,145:225][(xx-190)**2+(yy-169)**2<18.5**2]=c
    return T.up()
def facil(t):
    if t<SU-.1: q=seg(t,M0+.2,QA); return O.botao(t,.18*eo(seg(t,QA,QA+.2)),200*(1-q*q),0,.62).up()
    g=t>=P2-.25; q=seg(t,P2-.25,P2+.02); pulo=0.
    if t>=R2-.15: pulo=46*abs(np.sin((t-R2+.15)*9))
    pz=230*(1-q*q)*g+pulo; ap=.18*(not g)+eo(seg(t,P2,P2+.15)); ap*=1-.35*(pulo>18); on=float(t>P2+.02)*(.6+.4*np.sin(t*12)); return O.botao(t,ap,pz,on,1.25 if g else .62).up()
def volume(t):
    """cada série soma fios; as primeiras rendem mais, as extras quase nada"""
    ts=[VL-.1+q*(tw('semana')-VL)/3 for q in range(3)]+[UM+.1]+[EX+.55+q*.42 for q in range(4)]; g=[5,4,3,2.4,.5,.3,.2,.1]
    n=13+sum(v*eo(seg(t,a,a+.5)) for a,v in zip(ts,g)); T,r=O.corte(t,n,180,268)
    for q,a in enumerate(ts):
        k=back(seg(t,a,a+.22)); x=180+(q-3.5)*39
        T.elip((x,424),5,5,'ferro',0,-.2)
        if k>.05: T.elip((x,424),16*k,16*k,'ferro',0,-.15); T.elip((x,424),12*k,12*k,'verm' if q<3 else 'actina' if q==3 else 'ferro',0,.08); T.elip((x,424),4*k,4*k,'ferro',0,.3)
    f=T.up(); chip(f,'SÉRIES NA SEMANA' if t<UM else '+1 SÉRIE' if t<EX else 'QUASE NÃO SOMA',540,1392,t,V0+.1 if t<UM else UM+.1 if t<EX else dep('quase',EX)-.1 ,RED) if not EX<=t<dep('quase',EX)-.1 else None; return f
def fecho(t):
    f=academia(.42)
    if t<tw('puxar')-.1:
        cola(f,texto('SOFRER MAIS',104),540,860,back(seg(t,SO-.1,SO+.1)))
        if t>=SO+.3: k=eo(seg(t,SO+.3,SO+.5)); cv2.line(f,(150,875),(int(150+780*k),845),(8,8,10),34); cv2.line(f,(150,875),(int(150+780*k),845),BR,20)
        return f
    for i,(s,a) in enumerate((('PUXAR FIRME',tw('puxar')),('COMER',tw('comer')),('DORMIR',tw('dormir')),('REPETIR',tw('repetir')))):
        if t>=a-.05: cola(f,texto(s,104,AMAR if i==3 else (255,255,255)),540,690+i*175,back(seg(t,a-.05,a+.15)))
    return f
ROT=[(0,gancho),(B0,mito),(C0,forca),(D0,fibra),(E0,botao),(F0,treino),(G0,obra),(H0,prato),(I0,sangue),(J0,monta),(K0,semanas),(L0,cansado),(M0,facil),(V0,volume),(N0,fecho),(Z0,lambda t:gancho(t-T))]
TEC=[(B0+.05,C0+1.3,'MICROLESÃO MUSCULAR','não é o motor do crescimento'),(D0+.1,E0,'TENSÃO MECÂNICA','principal estímulo para crescer'),(BO,F0,'VIA mTORC1','liga a produção de proteína'),(G0+.1,H0,'SÍNTESE PROTEICA','no músculo, alta por 24 a 48 horas'),(H0+.15,I0+.05,'PROTEÍNA','a digestão quebra em aminoácidos'),(I0+.05,J0,'AMINOÁCIDOS','as peças para montar proteína nova'),
 (J0,K0,'HIPERTROFIA MIOFIBRILAR','mais miofibrilas dentro da fibra'),(K0+.2,L0,'HIPERTROFIA','visível após semanas de treino'),(L0+.1,M0,'RECUPERAÇÃO','proteína e sono sustentam a síntese'),(SU-.1,V0,'SOBRECARGA PROGRESSIVA','mais peso ou mais repetições'),(V0+.1,EX,'VOLUME DE TREINO','séries por semana em cada músculo'),(EX,N0,'RETORNO DECRESCENTE','cada série extra soma menos')]
def quadro(n):
    t=n/FPS; f=[r for r in ROT if r[0]<=t+1e-9][-1][1](t)
    if RA-.05<=t<B0:   # o "rasgo" do mito, em cima do braço
        X=lambda x,y:(int(499+(x-130-285)*EB),int(1925-550*EB+(y-550)*EB)); raio(f,[X(520,500),X(560,528),X(528,552),X(566,578),X(534,608)],seg(t,RA-.05,RA+.15),.8)
    tecnico(f,t,TEC)
    if not N0<=t<Z0: legenda(f,t)
    return f
