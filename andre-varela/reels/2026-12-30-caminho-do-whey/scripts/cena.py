# O caminho do whey, do copo ao músculo: loira forte (principal), magrelo, senhor das sobrancelhas e senhora elegante
from comum import *
DU=D('só'); UE=D('ué'); JA=D('já'); EX=D('o',D('whey',JA)); CEM=D('cem',EX); LT=D('pra',JA); LX=D('e',D('leite',LT)); PO=D('ou',LX)-.32; BO=D('bora'); ES=D('no',BO); IN=D('no',ES); LI=D('e',D('aminoácidos')); PE=D('só',LI); QU=D('quase'); RE=D('o',D('renovar')); MU=D('e',D('inteiro')); LE=D('a',D('no',MU)); TR=D('e',D('construir')); AG=D('agora'); ID=D('com',AG); AC=D('pra',D('menos',ID)); NO=D('se',AC); EL=D('pra',NO); CA=D('só',EL); CF=D('café'); AI=D('aí'); NV=D('e',D('prato')); CO=D('ou',NV); SU=D('só',CO); BA=D('a',D('viu')); MA=D('e',D('equilibrada')); FO=D('é',MA); RI=D('tem',FO); FI=D('manda'); PM=D('ou',FI)
ida=lambda t,v=1.,a=0.,b=4.4:a+(lambda q:q if q<b-a else 2*(b-a)-q)((t*v)%(2*(b-a)))
POT=[(135,75),(160,58),(300,52),(440,60),(470,80),(468,155),(462,160),(462,178),(500,215),(518,260),(518,740),(500,785),(460,805),(300,812),(120,800),(85,775),(68,735),(68,260),(90,210),(130,180),(142,165),(133,150)]
def _fixa(n,arte,masc):   # o pote fica parado: usa sempre o desenho nítido, com as letras certas
    q=clipe(n,0); h,w=q.shape[:2]; A=cv2.resize(arte,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); m=np.zeros(arte.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(masc)],255); m=cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA),(0,0),1.2)[:,:,None]/255.; return A,m
_L=cv2.imread(R+'/arte/loira-pote.jpg')[:,:,::-1]; _pl=np.float32(POT)+(540,1100)
_e=474/757; _pt=(_pl-_pl.min(0))*_e+(861,1280); _M=np.float32([[_e,0,861-_pl[:,0].min()*_e],[0,_e,1280-_pl[:,1].min()*_e]]); _T=cv2.warpAffine(_L,_M,(1152,2048),flags=cv2.INTER_AREA)
_me=cv2.imread(R+'/arte/mesa.jpg')[:,:,::-1]; FX={'loira':_fixa('loira',_L,_pl),'trio':_fixa('trio',_T,_pt)}
def cf(n,t,*a): A,m=FX[n]; return tela((clipe(n,t)*(1-m)+A*m).astype(np.uint8),*a)
def gancho(t): return cf('loira',np.interp(t,(0,DU),(.35,1.9)),1.03+.02*t,.5,.3)
def duas(t): return cf('loira',np.interp(t,(DU,UE),(2.0,4.4)),1.06+.04*seg(t,DU,UE),.38,.35)
def ue(t): return c('magrelo',np.interp(t,(UE,BO),(2.9,4.4)),1.12,.55,.25)
def queijo(t): k=sm(seg(t,JA+.6,EX)); return c('queijo',ida(t-JA,1.,0,2.2),1.03+.13*k,.5+.25*k,.35+.10*k)
def passos(t): return escuro(cv2.GaussianBlur(c('queijo',ida(t-JA,1.,0,2.2),1.25,.5,.4),(0,0),11),.45)
def litros(t): return c('fazenda',ida(t-LT,1.),1.52-.10*sm(seg(t,LT,D('litros',LT)+.2)),.42,.17)
_lx=cv2.imread(R+'/arte/lixo.jpg')[:,:,::-1].copy(); _hl,_wl=_lx.shape[:2]; _gy,_gx=np.mgrid[0:_hl,0:_wl].astype(np.float32)
_b=lambda x,a,b,s:np.clip((x-a)/s,0,1)*np.clip((b-x)/s,0,1)
_mj=(_b(_gx,708,852,10)*_b(_gy,640,1600,60))[:,:,None]   # jato
_ma=np.clip(1.25-(((_gx-700)/470)**2+((_gy-1650)/85)**2),0,1)**.5   # soro dentro da lata
_go=np.random.default_rng(5).uniform(size=(46,5))
def lixo(t):
    u=t-LX; pe=430.; q=np.abs((_gy-1080-u*1500)%(4*pe)-2*pe)-pe   # o desenho do jato desce em vaivém, sem emenda
    j=cv2.remap(_lx,_gx+2*np.sin(_gy/60-u*22),(1080+q).astype(np.float32),cv2.INTER_LINEAR)
    f=cv2.remap(_lx,_gx+_ma*7*np.sin(_gy/9+u*13).astype(np.float32),_gy+_ma*6*np.sin(_gx/38-u*15).astype(np.float32)+(5*np.sin(u*5)*np.clip((1500-_gy)/900,0,1)*(1-_mj[:,:,0])).astype(np.float32),cv2.INTER_LINEAR)
    f=(f*(1-_mj)+j*_mj).astype(np.uint8).copy()
    for a,b,d,e,g in _go:   # respingos
        k=(u*1.7+a)%1; x=780+(b-.5)*(180+620*k); y=1610-(260+320*d)*k*1.5+760*k*k; l=int(4+6*e)
        cv2.rectangle(f,(int(x)-l-3,int(y)-l-3),(int(x)+l+3,int(y)+l+3),(150,156,60),-1); cv2.rectangle(f,(int(x)-l,int(y)-l),(int(x)+l,int(y)+l),(232,232,150) if g>.4 else (250,250,215),-1)
    k=sm(seg(t,D('soro',LX)-.1,D('lixo')+.3)); return tela(f,1.03+.16*k,.5+.12*k,.35+.45*k)
def porco(t):   # o soro do cocho fica amarelado, igual ao do latão
    f=c('fazenda',ida(t-LT,1.),1.75+.28*sm(seg(t,PO,D('porco')+.2)),.8,.86).copy(); g=f[1440:].astype(np.float32); a=g[:,:,0]; b=g[:,:,1]; d=g[:,:,2]; y=np.arange(len(g),dtype=np.float32)[:,None]
    m=np.clip((d-112)/25,0,1)*np.clip((b-150)/20,0,1)*np.clip((66-(a-b))/12,0,1)*np.clip((y-30)/50,0,1); m=cv2.GaussianBlur(m,(0,0),1.5)[:,:,None]
    l=(g.mean(2,keepdims=True)/215.); f[1440:]=np.clip(g*(1-m)+l*np.float32([226,228,138])*m,0,255).astype(np.uint8); return f
def segue(t): k=sm(seg(t,BO+.1,ES)); return cf('loira',ida(t-BO,1.,0,1.6),1.1+2.4*k,.5-.32*k,.3-.02*k)
def colar(t): return c('colar',np.interp(t,(ES,IN),(.1,3.9)),1.12-.10*sm(seg(t,ES,IN)),.5,.42)
def jardim(t): return c('jardim',(t-IN)*1.,1.03+.10*seg(t,IN,LI),.4,.4)
def vaso(t): k=sm(seg(t,LI,LI+.7)); return c('jardim',ida(t-LI+3.3),1.15+.55*k,.4+.25*k,.4+.55*k)
def pedagio(t): return c('pedagio',ida(t-PE),1.42+.05*seg(t,PE,QU),.42,.04)
def metade(t): return c('pedagio',ida(t-PE),1.75,.52,.16)
def roda(t): k=sm(seg(t,RE+.4,MU)); return c('pedagio',ida(t-RE),1.35+.35*k,.5+.32*k,.80-.02*k)
def pergunta(t): return c('botao',.0+.12*seg(t,MU,LE),1.05,.5,.4)
def leucina(t): return c('botao',np.interp(t,(LE,D('botão'),TR),(.12,.62,2.4)),1.25+.25*sm(seg(t,LE,D('botão')))-.3*sm(seg(t,D('bora',LE),TR)),.46,.46)
def fome(t): return c('botao',ida(t-TR,1.,2.2,4.4),1.45,.3+.35*seg(t,TR,AG),.58-.1*seg(t,TR,AG))
def senhor(t): return c('senhor',ida(t-AG),1.03,.5,.3)
def surdo(t): k=sm(seg(t,ID+.1,ID+.9)); return c('senhor',ida(t-ID,1.,.1,2.3),1.05+1.25*k,.5-.27*k,.3+.27*k)
def acorda(t): return c('senhor',np.interp(t,(AC,D('acordar')+.2,NO),(2.5,3.4,4.4)),2.5,.23,.57)
def novinho(t): return c('magrelo',ida(t-NO,.8,3.5,4.4),1.15,.55,.25)
def dele(t): return c('senhor',ida(t-EL),1.18,.6,.2)
def mesa(t): return c('mesa',np.interp(t,(CA,CF),(.1,1.9)),1.04,.4,.3)
def cafe(t): return c('mesa',ida(t-CF),2.0,.18,.98)
def ajuda(t): return c('mesa',np.interp(t,(AI,AI+1.9,NV),(2.2,4.1,4.4)),1.03+.12*sm(seg(t,AI+1.2,NV)),.75,.75)
def pote(t): return cf('loira',ida(t-NV,1.,0,1.6),1.04+.30*sm(seg(t,NV+.2,CO)),.75,.75)
def comidas(t): return cf('loira',ida(t-CO,.8,2.4,4.4),1.03,.5,.5)
def prato(t): return c('mesa',ida(t-SU,.9,2.4,4.4),1.04+.04*seg(t,SU,BA),.4,.3)
def base(t): return escuro(cv2.GaussianBlur(c('mesa',ida(t-BA,.9,2.4,4.4),1.25,.5,.4),(0,0),9),.55)
_co=cv2.imread(R+'/arte/comidas.png',-1)[:,:,[2,1,0,3]]
_n,_l,_st,_ce=cv2.connectedComponentsWithStats((_co[:,:,3]>150).astype(np.uint8))
def _sp(i):   # recorta uma comida inteira da folha, sem a sujeira do fundo
    g=[k for k in range(1,_n) if _st[k,4]>40000 and int(_ce[k][0]//683)==i%3 and int(_ce[k][1]//576)==i//3]; assert len(g)==1,(i,g); x,y,w,h=_st[g[0]][:4]; q=_co[y:y+h,x:x+w].copy(); q[:,:,3]=np.where(_l[y:y+h,x:x+w]==g[0],q[:,:,3],0); return q
SP=dict(zip('ovo frango peixe leite feijão prato'.split(),map(_sp,range(6))))
_lp=cv2.imread(R+'/arte/leite-passos.png',-1)[:,:,[2,1,0,3]]
def _lq(i):
    h=_lp.shape[0]//2; q=_lp[i//2*h:(i//2+1)*h,i%2*h:(i%2+1)*h].copy(); q[:,:,3]=np.where(q[:,:,3]>60,q[:,:,3],0); n,l,st,_=cv2.connectedComponentsWithStats((q[:,:,3]>0).astype(np.uint8)); ok=np.isin(l,[k for k in range(1,n) if st[k,4]>150]); q[:,:,3]*=ok; ys,xs=np.where(ok); return q[ys.min():ys.max()+1,xs.min():xs.max()+1]
SP.update(zip('lata roda balde po'.split(),map(_lq,range(4))))
def seta(f,x0,y0,x1,y1,k,cor=AMAR):   # seta em pontinhos quadrados que cresce de um desenho para o outro
    m=9
    for i in range(m):
        if k*m<=i: return
        x,y=x0+(x1-x0)*i/(m-1),y0+(y1-y0)*i/(m-1); s=12 if i<m-1 else 24; bloco(f,x-s-6,y-s-6,x+s+6,y+s+6,ESC); bloco(f,x-s,y-s,x+s,y+s,cor)
def comida(f,n,x,y,larg,t,t0,fase=0.):   # entra pulando e fica balançando
    if t<t0: return
    k=seg(t,t0,t0+.3); s=SP[n]; e=larg/max(s.shape[:2])*max(.05,back(k)); s=cv2.resize(s,None,fx=e,fy=e*(1+.03*np.sin(t*7+fase)),interpolation=cv2.INTER_AREA); cola(f,s,x,y-abs(np.sin(t*3.5+fase))*16*k)
def milagre(t): return cf('loira',ida(t-MA,.9,2.6,4.4),1.3,.62,.2)
def treino(t): return cf('trio',np.interp(t,(FO,D('ajuda',FO),D('cadeira'),RI),(0,1.05,2.0,4.4)),1.02,.5,.5)
def rim(t): return cf('loira',ida(t-RI,.9,2.6,4.4),1.05,.5,.3)
def falta(t): return c('magrelo',np.interp(t,(FI,PM),(.2,2.6)),1.05,.5,.3)
def familia(t): return cf('trio',ida(t-PM,1.,2.7,4.4),1.02,.5,.5)
ROT=[(0,gancho),(DU,duas),(UE,ue),(JA,queijo),(EX,passos),(LT,litros),(LX,lixo),(PO,porco),(BO,segue),(ES,colar),(IN,jardim),(LI,vaso),(PE,pedagio),(QU,metade),(RE,roda),(MU,pergunta),(LE,leucina),(TR,fome),(AG,senhor),(ID,surdo),(AC,acorda),(NO,novinho),(EL,dele),(CA,mesa),(CF,cafe),(AI,ajuda),(NV,pote),(CO,comidas),(SU,prato),(BA,base),(MA,milagre),(FO,treino),(RI,rim),(FI,falta),(PM,familia)]
PAL_={}
TEC=[(ES+.4,IN,'ENZIMAS','cortam a proteína'),(D('aminoácidos')-.1,LI,'AMINOÁCIDOS','os pedacinhos da proteína'),(PE+.9,QU,'PRIMEIRA PASSAGEM','intestino e fígado pegam antes'),(LE+.2,TR,'LEUCINA','o aminoácido que dá a largada'),(TR+.4,AG,'SÍNTESE PROTEICA','treinou, ela sobe mais'),(ID+.9,AC,'RESISTÊNCIA ANABÓLICA','com a idade, responde menos'),(BA+.5,MA,'ALIMENTAÇÃO EQUILIBRADA','vem antes do suplemento'),(FO+.3,D('levantar')-.1,'TREINO DE FORÇA','junto com a proteína')]
VE=(214,24,36); AZ=(28,96,190); LAR=(232,120,30)
def extra(f,nome,t):
    if nome=='gancho': chip(f,'20 G',270,1480,ESC,t,D('vinte')-.05,14)
    if nome=='duas': chip(f,'2 G',270,1480,VE,t,D('duas')-.05,16); (t>D('nas')) and cola(f,texto('PROTEÍNA DO LEITE',4,(255,255,255),ESC),285,1700)
    if nome=='passos':
        QJ=D('queijo',EX)-.08; SO=D('sobra',EX)-.05; LQ=D('soro',EX)-.05; FT=D('filtra',EX); PR=D('pronto',EX); n=t>=CEM-.05
        seta(f,430,800,300,930,seg(t,QJ-.35,QJ)); seta(f,650,800,770,930,seg(t,SO,SO+.4)); seta(f,800,1350,650,1530,seg(t,FT,PR))
        def nota(s,x,y,cor,a,k=6): (t>=a) and cola(f,texto(s,k,(255,255,255),cor),x,y+(-10 if t-a<.06 else 0))
        comida(f,'lata',540,615,360,t,EX,0); comida(f,'roda',280,1090,330,t,QJ,1); comida(f,'balde',790,1090,330,t,SO+.25,2); comida(f,'po',430,1530,380,t,PR-.05,3)
        nota('100 L DE LEITE' if n else 'LEITE',540,810,AZ,D('leite',EX)-.05); D10=D('leite',CEM)
        nota('10 KG QUEIJO' if t>=D10 else 'QUEIJO',275,1280,LAR,QJ+.1,5 if t>=D10 else 6); nota('90 L DE SORO' if t>=D10+.25 else 'SORO',790,1280,VD,LQ,5 if t>=D10+.25 else 6)
        if FT<=t<PR: chip(f,'SECA' if t>=D('seca',EX)-.04 else 'FILTRA',400,1530,ESC,t,FT,10)
        nota('700 G DE WHEY' if t>=D('setecentos')-.05 else 'WHEY',430,1700,VE,D('whey',PR)-.05)
    if nome=='litros':
        k=seg(t,D('quilo'),D('litros',LT)+.1); chip(f,('+DE ' if k>=1 else '')+str(int(100*k))+' L',540,1480,AZ,t,D('quilo'),13); cola(f,texto('PRA 1 KG DE WHEY CONCENTRADO',4,(255,255,255),ESC),540,1690)
    if nome=='vaso': barra(f,.08+.87*sm(seg(t,LI+.7,D('hora')+.3)),'1 HORA DEPOIS',1300,(70,210,120))
    if nome=='metade': barra(f,.45*sm(seg(t,QU,D('metade')+.1)),'QUASE METADE',1500,(255,150,70))
    if nome=='novinho': chip(f,'17 G',540,1490,LAR,t,D('dezessete')-.05,13)
    if nome=='dele': chip(f,'28 G',540,1490,VD,t,D('vinte',EL)-.05,13)
    if nome in('novinho','dele'): cola(f,texto('PESSOA DE 70 KG, POR REFEIÇÃO',4,(255,255,255),ESC),540,1700)
    if nome=='comidas':
        for n,x,y,l,p in(('ovo',165,1190,250,0),('frango',430,1240,270,1),('peixe',170,1470,270,2),('leite',420,1500,250,3),('feijão',270,1730,260,4)): comida(f,n,x,y,l,t,D(n,CO)-.08,p)
    if nome=='prato':
        comida(f,'prato',310,1625,580,t,SU+.1); cola(f,texto('SUPLEMENTO NÃO',8,(255,255,255),VE),540,800) if t>=D('suplemento')-.05 else None; cola(f,texto('SUBSTITUI COMIDA!',8,(255,255,255),VE),540,944) if t>=D('substitui')-.05 else None
    if nome=='base':
        for n,x,y,l,p in(('ovo',210,640,290,0),('frango',545,600,300,1),('peixe',860,650,300,2),('feijão',210,1375,260,4),('leite',890,1345,270,3)): comida(f,n,x,y,l,t,BA-1,p)
        comida(f,'prato',540,1020,800,t,BA+.05)
    if nome=='rim': chip(f,'MÉDICO',285,1420,VD,t,D('médico')-.05,10); chip(f,'ANTES!',285,1640,VD,t,D('antes',RI)-.05,10)
def leg(nome,t):
    if nome in('gancho','duas','rim'): return 1010
    if nome=='segue': return 1560
    if nome in('pote','comidas'): return 1010
    if nome=='prato': return None if t>=D('suplemento')-.05 else 860
    if nome=='base': return 330
    if nome=='milagre': return 1130
    if nome=='queijo': return 1290
    if nome=='litros': return 1200
    if nome=='lixo': return 1010
    if nome=='porco': return 480 if t>=D('ou',LX)-.02 else None
    if nome=='passos': return 300
    if nome=='pergunta': return 1400
    if nome in('ue','novinho','falta','dele'): return 1190
    if nome in('colar',): return 1330
    if nome=='jardim': return 330
    if nome=='vaso': return 420
    if nome in('pedagio',): return 1330
    if nome=='metade': return 1250
    if nome=='roda': return 330
    if nome in('leucina','fome'): return 1330
    if nome=='surdo': return 1380
    if nome in('acorda','senhor'): return 1500
    if nome in('mesa','ajuda'): return 900
    if nome=='cafe': return 700
    if nome in('treino','familia'): return 1180 if nome=='familia' else 1130
    return 1310
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg)
assert all(a[0]<b[0] for a,b in zip(ROT,ROT[1:])),[(r[0],r[1].__name__) for r in ROT]
