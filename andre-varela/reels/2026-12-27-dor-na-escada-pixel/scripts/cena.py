from base import *; from dentro import *
d=dep; Q=d('na',1.5); DS=d('descendo',Q); L0=d('primeiro',Q); AC=d('ácido',L0); O1=d('o',AC); LA=d('lactato',O1); VE=d('ele',LA); FT=d('treino',VE); A2=d('o',FT); DE=d('descida',A2); G=d('pensa',A2); SG=d('segura',G); MU0=d('o',SG); S2=d('segura',MU0); ES=d('estica',S2); FI=d('se',ES); PA=d('partes',FI); SA=d('saem',PA); NH=d('na',SA); OB=d('só',NH); CO=d('corpo',OB); NE=d('nervos',CO); AL=d('alarme',NE); VO=d('volume',AL); UM=d('um',VO); DI=d('já',UM); PI=d('por',DI); PR=d('pior',PI); TD=d('três',PR); SE=d('semana',TD); FE=d('a',SE); AP=d('aprende',FE); PV=d('na',AP); MD=d('e',PV+1); TM=d('treino',MD); AG=d('agora',TM); PO=d('piora',AG); IN=d('incha',PO); XI=d('xixi',IN); PC=d('procura',XI); FM=d('e',PC)
c=lambda n,t,*a,**k:tela(clipe(n,t),*a,**k)
def segunda(t): return c('agacha',.3+t*1.7,dy=192)
def quarta(t): return c('escada',.1+(t-Q)*1.02,1+.1*sm(seg(t,L0-1.4,L0)),.5,.45)
def lact(t): f=perna(t,.5*(t<O1),1.); lactato(f,t,1-.97*sm(seg(t,VE,FT+.3))); return f
def desce(t): return c('agacha',.9+(t-A2)*2.1)
def gela(t): return c('gela',.1+(t-G)*1.55)
def coxa(t): return perna(t,.4+.6*seg(t,S2,S2+.3),1.25+.1*seg(t,MU0,FI),.52,.2)
def muro(t): return fibra(t,sm(seg(t,FI,SA)),seg(t,SA,SA+.35))
def nahora(t): return c('agacha',.0+(t-NH)*.5,1.0,.5,.5,0,192)
def obra(t):
    if t<NE: return c('obra',(t-OB)*.72)
    if t<AL: return c('obra',(NE-OB)*.72+(t-NE)*.9)
    return c('obra',5.1+((t-AL)%1.5)*1.)
def degrau(t): return c('escada',1.55+(t-UM)*1.3,1.5,.55,.72)
def dispara(t): k=t-DI; return c('obra',5.3+k*1.2,1.25,.72,.42,round(np.sin(k*60)*2)*6,round(np.cos(k*47)*2)*6)
def dias(t): return escuro(c('escada',4.6+(t-PI)*.45,1.05),.34)
def feliz(t): return c('feliz',(t-FE)*1.0,dy=234,ceu=True)
def melhor(t): return c('agacha',5.+(t-MD)*.5,1.1,.55,.5)
def alerta(t): return escuro(c('escada',5.6+(t-AG)*.35,1.1),.32)
def fim(t): return c('escada',5.5+(t-FM)*.95,1.12,.5,.45)
ROT=[(0,segunda),(Q,quarta),(L0,lact),(A2,desce),(G,gela),(MU0,coxa),(FI,muro),(NH,nahora),(OB,obra),(UM,degrau),(DI,dispara),(PI,dias),(FE,feliz),(MD,melhor),(AG,alerta),(FM,fim)]
PALETA={'segunda':'g','desce':'g','nahora':'g','melhor':'g','quarta':'e','gela':'e','degrau':'e','fim':'e','feliz':'e','lact':'x','coxa':'x','muro':'o','obra':'o','dispara':'o','dias':'d','alerta':'d'}
AM={'g':lambda:[c('agacha',x) for x in(0,3,6)],'e':lambda:[c('escada',0),c('escada',6),c('gela',2),c('feliz',2)],'x':lambda:[perna(0,0),perna(0,1),lact(L0+1)],'o':lambda:[c('obra',1),c('obra',5.6),fibra(0,1,1)],'d':lambda:[dias(PI+1),alerta(AG+2)]}
TEC=[(DS,L0,'DOR MUSCULAR TARDIA','a dor que chega depois'),(LA,A2,'LACTATO','o nome certo é esse'),(DE,G,'FASE EXCÊNTRICA','a descida, segurando o peso'),(MU0+.2,FI,'QUADRÍCEPS','o músculo da frente da coxa'),(PA,NH,'SARCÔMEROS','as pecinhas da fibra'),(CO,NE,'REPARO','o corpo arruma a fibra'),(NE,AL,'SENSIBILIZAÇÃO','o nervo avisa por pouco'),(AL,UM,'A MAIS ACEITA HOJE','mas ainda em estudo'),(AP,MD,'EFEITO PROTETOR','a próxima costuma doer menos')]
def chip(f,s,x,y,cor,t,t0,k=9):
    if t>=t0: cola(f,texto(s,k,(255,255,255) if cor!=AMAR else (20,12,30),cor),x,y+(-12 if t-t0<.06 else 0))
VM=(196,30,44)
def quadro(n):
    n0=n; n=n//2*2; t=n/FPS; j=[i for i,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; g=ROT[j][1]; nome=g.__name__; f=g(t); p=PALETA[nome]
    if j and t-ROT[j][0]<.08: f=cv2.addWeighted(f,1,np.full_like(f,255),.25,0)
    f=pixel(f,p,AM[p]).copy(); t=n0/FPS
    if t<Q: chip(f,'SEGUNDA',540,1500,(120,60,200),t,0,10)
    if nome=='quarta' and t<DS: chip(f,'QUARTA',540,1500,VM,t,Q,10)
    if nome=='lact':
        if t<O1:
            chip(f,'ÁCIDO LÁTICO',540,1130,(70,50,90),t,AC-.5,9)
            if t>AC: cv2.line(f,(180,1130),(180+int(720*eo(seg(t,AC,AC+.25)))//6*6,1130),VERM,24)
        else:
            q=1-.97*sm(seg(t,VE,FT+.3)); x0=60; bloco(f,x0,1290,x0+960,1398,(20,12,30)); L=texto('LACTATO',5,(255,170,40),(20,12,30)); cola(f,L,x0+20+L.shape[1]/2,1344)
            for b in range(12): bloco(f,x0+390+b*46,1314,x0+426+b*46,1374,(255,170,40) if b<round(q*12) else (62,46,80))
            if t>VE: cola(f,texto(f'{int(60*seg(t,VE,FT+.2))} MIN',10,(255,255,255)),540,1180)
    if nome=='desce':
        for i in range(3): y=700+((t*420+i*150)%450); [bloco(f,960-w,y+q*6,960+w,y+q*6+6,(255,255,255)) for q,w in enumerate((54,48,42,36,30,24,18,12,6))]
    if nome=='gela': chip(f,'SEGURA!',540,1560,VM,t,SG,11)
    if nome=='coxa' and t>=S2:
        a=round(eo(seg(t,ES-.2,ES+.3))*13)*6
        for (x,y),(ux,uy) in(((740,640),(.75,.66)),):
            for i in range(9): r=(8-i)*6+6; cx,cy=x+ux*(a+i*7),y+uy*(a+i*7); [bloco(f,cx-uy*w-6,cy+ux*w-6,cx-uy*w+6,cy+ux*w+6,(255,255,255)) for w in range(-r//2,r//2+1,6)]
        chip(f,'SEGURA' if t<ES-.1 else 'SEGURA E ESTICA',540,1330,(120,60,200),t,S2,8)
    if nome=='muro' and t>=SA: aponta(f,540,1100,'FORA DO LUGAR',AMAR,540,1366,seg(t,SA+.25,SA+.6))
    if nome=='nahora': cola(f,texto('TÁ TRANQUILO...',9,(255,255,255)),540,1530)
    if nome=='obra' and t>=NE:
        v=.3+.7*sm(seg(t,NE,VO+.5)); bloco(f,60,650,474,758,(20,12,30)); L=texto('ALARME',5,VERM,(20,12,30)); cola(f,L,266,600)
        for b in range(8): h=18+b*9; bloco(f,84+b*46,746-h,120+b*46,746,VERM if b<round(v*8) else (62,46,80))
    if nome=='dispara': cola(f,texto('TRIIIM!',13,AMAR if int(t*14)%2 else (255,255,255)),500,1250)
    if nome=='dias':
        H=(.16,.72,1,.86,.5,.28,.14,.05); x0=96
        for i,h in enumerate(H):
            k=eo(seg(t,PI+.3+i*.42,PI+.7+i*.42)) if i<4 else eo(seg(t,d('em',TD)+(i-4)*.32,d('em',TD)+.35+(i-4)*.32)); pico=i in(1,2,3) and t>PR; cor=VERM if pico else (150,120,190)
            bloco(f,x0+i*114,1290-round(620*h*k/6)*6,x0+i*114+90,1290,cor if not(pico and int(t*6)%2 and t<TD+1) else (255,150,120)); cola(f,texto('0' if i==0 else str(i),7,(255,255,255)),x0+i*114+45,1360)
        cola(f,texto('DIAS DEPOIS DO TREINO',5,AMAR),540,1470)
        if t>PR: cola(f,texto('PIOR FASE',7,VERM),x0+2*114+45,590)
        if t>d('passa',SE): cola(f,texto('PASSOU!',7,(130,230,140)),846,1110)
    if nome=='melhor': chip(f,'MAIS DOR',540,1330,VM,t,MD,9); chip(f,'NÃO É TREINO MELHOR',540,1540,(20,12,30),t,d('não',MD),6)
    if nome=='alerta':
        chip(f,'DOR SÓ PIORA',540,680,VM,t,PO,8); chip(f,'INCHAÇO GRANDE',540,884,VM,t,IN,8); chip(f,'XIXI ESCURO',540,1088,VM,t,XI,8)
        if t>=PC: cola(f,texto('PROCURE ATENDIMENTO',7,(20,12,30),AMAR),540,1290)
    tecnico(f,t,TEC)
    if t<Q+1.4: cola(f,texto('POR QUE A DOR',9),540,280); cola(f,texto('SÓ VEM DEPOIS?',10,AMAR),540,416)
    else: legenda(f,t)
    return f
