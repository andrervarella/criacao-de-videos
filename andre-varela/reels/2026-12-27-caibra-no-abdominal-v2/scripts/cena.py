from base import *; from sensores import sensores
d=dep; PD=d('pedra',3); IN=d('o',PD); S2=d('quem',IN); CR=d('e',S2+1.5); AP=d('acelerador',CR); FR0=d('e',AP+1); S3=d('com',FR0); SU=d('aperta',S3); DE=d('alivia',S3); S4=d('só',DE); AC=d('aí',S4); FP=d('e',AC); S5=d('e',FP+1); TE=d('tendão',S5); OS=d('osso',TE); AL=d('ele',TE); PX=d('puxado',AL); S6=d('no',PX); EN=d('encolhida',S6); AF=d('o',EN); NA=d('quase',AF); S7=d('pronto',AF); S8=d('o',d('freio',S7)); GR=d('aperta',S8); EX=d('essa',GR); S9=d('e',EX+1); SZ=d('sozinha',S9); S10=d('o',SZ); DB=d('deita',S10); S11=d('esticou',DB); AR=d('o',d('tendão',S11)); BS=d('e',AR); S12=d('se',BS); PA=d('para',S12); S13=d('e',d('atendimento',S12)); FIM=T
ROSA=(255,96,150)
def c1(t,z=1.,cx=.5,cy=.5,dx=0,dy=0): return tela(clipe('c1',t),z,cx,cy,dx,dy)
def abre(t):
    if t<PD: return c1(1.75+t*(4.5-1.75)/PD)
    k=t-PD; a=max(0,1-k/.6); m=sm(seg(t,IN,S2)); return c1(min(6.5,4.5+min(k,.3)*1.3+max(0,k-.3)*.34),1+.08*eo(seg(k,0,.1))+.9*m,.5,.6+.05*m,round(np.sin(k*90)*3*a)*6,round(np.cos(k*77)*2*a)*6)
def barra(f,n,v,cor,y,k=1,pisca=0):   # medidor de jogo
    if k<=0: return
    x0=60-int((1-eo(min(1,k)))*150)*6; bloco(f,x0,y-48,x0+888,y+48,(20,12,30)); L=texto(n,5,cor,(20,12,30)); cola(f,L,x0+18+L.shape[1]/2,y)
    for b in range(10): c=cor if b<round(v*10) else (62,46,80); bloco(f,x0+444+b*42,y-30,x0+474+b*42,y+30,(255,255,255) if pisca and b<round(v*10) else c)
def rx(t): return tela(clipe('rx',t),1.02)
def realce(f,t,g):   # músculo do raio-X travado: pisca e treme
    q=f.astype(np.int16); m=(q[:,:,0]>150)&(q[:,:,1]<110)&(q[:,:,2]<90); v=int(70*g*(.6+.4*np.sin(t*26))); f[m]=np.clip(q[m]+np.array([v,v*.7,v*.2]),0,255).astype(np.uint8); return f
def nervo(t): return rx((t-S2)*1.15)
def pedal(t):
    if t<FR0: return tela(clipe('pedal',min(3.4,.15+(t-CR)*1.)))
    return tela(clipe('pedal',min(6.5,4.15+(t-FR0)*1.5)))
def junto(t):
    if t<SU: return c1(0,1.)if t<S3+.2 else c1(min(1.05,.38+(t-S3-.2)*.5)) if t<S3+1.4 else c1(1.05+min(.7,(t-S3-1.4)*.75))
    if t<DE: return c1(1.75+min(1,(t-SU)/(DE-SU)*1.15)*.9)
    return c1(1.04+min(1,(t-DE)/(S4-DE)*1.2)*.71)
def cansa(t): k=t-S4; return c1(1.75+k*.86,1+.12*k/3,.45,.6)
def fase(t,v,n=3): return [((t*v)+i/n)%1 for i in range(n)]
def sens(t):   # cansado: acelerador dispara, freio vai apagando
    p=sm(seg(t,FP,FP+.8)); a=seg(t,AC,AC+.4); am=.35+.65*a*(.55+.45*np.sign(np.sin(t*24))); return sensores(t,.1*(1-p),am,.55*(1-p),fase(t,.6+1.*a,2+int(3*a)),fase(t,.55,2) if t<FP+.3 else [])
def tendao(t): k=sm(seg(t,TE-.3,TE+.5)); return tela(clipe('rx',.05+(t-S5)*.35),1+1.1*k,.5+.3*k,.5+.22*k)
def acorda(t):
    p=sm(seg(t,PX-.35,PX+.3)); return sensores(t,p,.12,.15+.85*p*(.75+.25*np.sin(t*16)),[],fase(t,.9,3) if t>PX else [])
def alto(t):
    if t<S6+1.15: return c1(1.8+min(1,(t-S6)/1.05)*.85)
    return realce(rx(5.2+(t-S6)*.2),t,.5)
def frouxo(t):
    p=sm(seg(t,AF,AF+.7)); return sensores(t,-p,.5+.4*np.sign(np.sin(t*20)),.4*(1-p),fase(t,1.3,4),[(NA-t)*-.25+.1] if NA<t<NA+.5 else [])
def carro(t): k=t-S7; return tela(clipe('carro',.3+k*1.05),1.02,dx=round(np.sin(k*50)*1.2)*6,dy=round(np.cos(k*61)*1.4)*6)
def grita(t):
    f=rx(.3+((t-S8)*2.6)%4.2); return realce(f,t,seg(t,GR,GR+.2))
def aceita(t): return c1(4.75+(t-EX)*.6,1.25,.5,.5)
def agua(t): return tela(clipe('agua',.25+(t-S9)*1.06),1+.12*sm(seg(t,SZ,S10)),.4,.6)
def along(t): return tela(clipe('along',(t-S10)*.98),1.25+.05*seg(t,S10,S11),.62,.56)
def puxa(t):
    p=sm(seg(t,S11,S11+1.)); a=seg(t,AR,AR+.4); return sensores(t,-.6+1.6*p,.8*(1-a),.1+.9*a*(.75+.25*np.sin(t*16)),fase(t,1.1,3) if t<AR else [],fase(t,.9,3) if t>AR else [])
def solta(t): return tela(clipe('along',3.+(t-BS)*.9),1.6,.66,.58)
def alerta(t): return escuro(tela(clipe('along',4.2+(t-S12)*.4),1.3,.62,.56),.34)
def volta(t): return c1(1.74*seg(t,S13,T-1/24))
ROT=[(0,abre),(S2,nervo),(CR,pedal),(S3,junto),(S4,cansa),(AC,sens),(S5,tendao),(AL,acorda),(S6,alto),(AF,frouxo),(S7,carro),(S8,grita),(EX,aceita),(S9,agua),(S10,along),(S11,puxa),(BS,solta),(S12,alerta),(S13,volta)]
PALETA={'abre':'v','junto':'v','cansa':'v','aceita':'v','agua':'v','volta':'v','nervo':'r','tendao':'r','grita':'r','sens':'s','acorda':'s','frouxo':'s','puxa':'s','pedal':'p','carro':'c','along':'l','solta':'l','alerta':'e'}
AM={'v':lambda:[c1(0),c1(2.6),c1(6),tela(clipe('agua',2.5))],'r':lambda:[rx(0),rx(3),realce(rx(6),0,1)],'s':lambda:[sensores(0,0,1,1,[.3],[.6]),sensores(0,-1,.2,0,[.5],[])],'p':lambda:[tela(clipe('pedal',x)) for x in(0,3,6)],'c':lambda:[tela(clipe('carro',x)) for x in(0,3,5)],'l':lambda:[tela(clipe('along',x),1.3,.62,.56) for x in(0,3,6)],'e':lambda:[alerta(S12+x) for x in(0,3)]}
TEC=[(PD,S2,'CÃIBRA','o músculo trava e dói'),(S2+.3,CR,'NEURÔNIO MOTOR','o nervo que dá a ordem'),(AC+.1,FP,'FUSO MUSCULAR','sensor que ajuda a contrair'),(FP,S5,'ÓRGÃO DE GOLGI','sensor que ajuda a relaxar'),(TE,AL,'TENDÃO','prende o músculo no osso'),(PX-.2,S6,'ÓRGÃO DE GOLGI','puxou, ele avisa'),(S6+1.15,AF,'RETO ABDOMINAL','o músculo da barriga'),(EX,S9,'A MAIS ACEITA HOJE','mas ainda em estudo'),(DB,S11,'ALONGAMENTO LEVE','segure até a cãibra passar'),(AR,S12,'INIBIÇÃO REFLEXA','o provável efeito de esticar')]
def quadro(n):
    n0=n; n=n//2*2; t=n/FPS; j=[i for i,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; g=ROT[j][1]; f=g(t); p=('v' if t<S6+1.15 else 'r') if g is alto else PALETA[g.__name__]
    if j and t-ROT[j][0]<.08: f=cv2.addWeighted(f,1,np.full_like(f,255),.25,0)
    f=pixel(f,p,AM[p]).copy(); t=n0/FPS; nome=g.__name__
    if nome=='abre' and t>IN: aponta(f,570,960,'AQUI DENTRO',AMAR,570,1300,seg(t,IN+.1,IN+.6))
    if nome=='pedal':
        if t>=AP: aponta(f,696,900,'APERTA',VERM,760,1260,seg(t,AP,AP+.4))
        if t>=FR0+.1: aponta(f,330,800,'ALIVIA',AZUL,250,1260,seg(t,FR0+.1,FR0+.5))
    if nome=='junto': barra(f,'ACELERA',.7 if SU<=t<DE else .3,VERM,1330,seg(t,S3+.2,S3+.5)); barra(f,'FREIA',.7 if t>=DE else .3,AZUL,1444,seg(t,S3+.3,S3+.6))
    if nome=='cansa': barra(f,'CANSAÇO',.3+.7*seg(t,S4+.4,AC-.3),AMAR,1444,seg(t,S4+.1,S4+.4),t>AC-.5 and int(t*10)%2)
    if nome in('sens','frouxo','acorda','puxa'):
        v=nome!='acorda'; ca=VERM if v else (150,120,130)
        aponta(f,380,890,'ACELERADOR',ca,320,1290,1); aponta(f,866,890,'FREIO',AZUL if nome in('acorda','puxa') and t>(PX if nome=='acorda' else AR) or nome=='sens' and t<FP+.4 else (130,130,160),830,1290,1)
    if nome=='tendao' and t>TE: aponta(f,582,900,'TENDÃO',AMAR,582,1290,seg(t,TE+.2,TE+.6))
    if nome=='alto' and t>S6+1.15:
        a=eo(seg(t,EN-.3,EN+.1)); 
        for y0,s in((650,1),(1330,-1)):
            y=y0+s*round((60*a+8*np.sin(t*9))/6)*6; [bloco(f,840-w,y+s*q-3,840+w,y+s*q+3,(255,255,255)) for q,w in [(66-6*i,6+6*i) for i in range(8)]+[(-6*i+18,12) for i in range(12)]]
    if nome=='carro' and t>d('sem',S7): cola(f,texto('SEM FREIO!',11,ROSA),540,1440+(6 if int(t*12)%2 else 0))
    if nome=='grita' and t>=GR:
        for i in range(3):
            if t>GR+i*.28: cola(f,texto('APERTA!',8+i,(255,255,255) if (int(t*14)+i)%2 else VERM),(330,600,430)[i],(1180,1320,1480)[i])
    if nome=='alerta':
        for i,(s,q) in enumerate((('TONTURA',d('tontura',S12)),('VÔMITO',d('vômito',S12)),('XIXI ESCURO',d('xixi',S12)))):
            if t>=q: cola(f,texto(s,8,(255,255,255),(176,24,40)),540,680+i*204+(-12 if t-q<.06 else 0))
        if t>=PA: cola(f,texto('PROCURE ATENDIMENTO',7,(20,12,30),AMAR),540,1290)
    tecnico(f,t,TEC)
    if t<PD+.9: cola(f,texto('POR QUE DÁ CÃIBRA',8),540,290); cola(f,texto('NO ABDOMINAL?',10,AMAR),540,420)
    else: legenda(f,t)
    return f
