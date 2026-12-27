# Cenários do pré-treino em 16 bits: copo, sangue, pele, cérebro e músculo. Limpos: um assunto por vez.
from corpo16 import *
import bits16 as B
R['beta']=hx('04302c 0a5c50 109080 24bca0 5ce0c0 a8f8e0'); R['pele']=hx('4a1c14 a05038 c87050 e49070 f4b090 fcd0b4 ffe8d8'); R['derme']=hx('3a1218 7a2e34 9c4448 b85c5c cc7870 dc948a'); R['cereb']=hx('4a1428 9a3c58 c05c74 dc8090 f0a4ac fcc8cc'); R['plast']=hx('1a0a0e 4a1018 7c1a24 a82a32 c84448 e47070'); R['liq']=hx('4a0a20 8a1838 b82848 dc4464 f07890')
def liso(T,cor=('140a12','1c0e18')):   # fundo calmo
    r=hx(' '.join(cor)); T.c[:]=r[np.clip(np.floor(GY/GH*1.5+B.BAY*.8+.2),0,1).astype(int)]
def mol(T,x,y,s=1.,a=0.,luz=0.):       # beta-alanina: três bolinhas
    c,k=np.cos(a),np.sin(a)
    for q in(-1,1,0): T.elip((x+q*6.5*s*c,y+q*6.5*s*k+(0 if q else -2*s)),4.6*s,4.6*s,'beta',0,.05+luz)
def hist(T,x,y,s=1.,a=0.,luz=0.):      # histidina: anel de cinco (roxa)
    for q in range(5): b=a+q*1.2566; T.elip((x+7.5*s*np.cos(b),y+7.5*s*np.sin(b)),4.3*s,4.3*s,'ngf',0,.05+luz)
def carno(T,x,y,s=1.,a=0.,luz=0.):     # carnosina: beta-alanina + histidina ligadas
    c,k=np.cos(a),np.sin(a); T.cap((x-6*s*c,y-6*s*k),(x+8*s*c,y+8*s*k),2.2*s,None,'actina',.1); mol(T,x-12*s*c,y-12*s*k,s,a,luz); hist(T,x+13*s*c,y+13*s*k,s,a+.6,luz)
def copo(t,k):
    T=Tela((180,330,1.)); liso(T); cx=180
    T.cap((cx,236),(cx,440),88,76,'plast',-.12); q=np.clip(GY,236,436); d=np.hypot(GX-cx,GY-q); w=76-(q-236)/200*12
    m=(d<w)&(GY>222); r=R['liq']; on=252+3*np.sin(GX*.06+t*3); l=m&(GY>on); T.c[m]=hx('2a0e18')[0]; T.c[l]=r[np.clip(np.floor(3.2-(GY-250)/130+B.BAY),1,4).astype(int)][l]; T.c[l&(GY<on+4)]=r[4]
    T.cap((cx-74,206),(cx+74,206),22,None,'ferro',-.2); T.cap((cx-30,176),(cx+34,176),13,None,'ferro',-.1)
    for q in range(9): a=q*1.9; mol(T,cx+52*np.sin(a+t*.8)*(1-.1*(q%3)),300+(q*47)%180+7*np.sin(t*2+q),.6+1.1*eo(k),a+t)
    return T
def sangue(t,cam=(180,320,1.),alvo=0.):
    T=Tela(cam); liso(T,('180610','20090f')); T.cap((-200,320),(700,320),150,None,'vaso',-.02); T.cap((-200,320),(700,320),124,None,np.array([hx('25040e')[0]]+list(hx('3a0814 44101a 4e1420 581824')),np.uint8),-.1,contorno=False)
    for q in range(12): x=(q*61+t*120)%640-130; y=320+88*np.sin(q*2.4); T.elip((x,y),30,21,'sangue',.3*np.sin(q+t),0,.30)
    for q in range(9): x=(q*83+40+t*150)%640-130; mol(T,x,320+76*np.sin(q*1.7+1.2)+6*np.sin(t*3+q),1.5,q+t)
    if alvo: mol(T,180,318+5*np.sin(t*2.2),3.4,.25*np.sin(t*1.7)); etiqueta(T,'BETA-ALANINA',180,432,(180,340+5*np.sin(t*2.2)),alvo,(168,248,224))
    return T
_pc=[(i*38-30+(l%2)*19,214+l*27) for l in range(5) for i in range(13)]
def pele(t,E,cam):
    """E: chega (moléculas subindo), dor (nervo disparando), calma"""
    T=Tela(cam); g=lambda k:E.get(k,0.); z=cam[2]; liso(T,('10131e','161a28')); ys=T.p(0,196)[1]
    m=GY>ys; h=.42+.10*RUI[:GH,:GW]+.05*np.sin(GY*.12+np.sin(GX*.05)*2); r=R['derme']; T.c[m]=r[np.clip(np.floor(h*4+B.BAY*.6),1,4).astype(int)][m]
    for i in range(7): y=380+i*42; T.poli([(x,y+7*np.sin(x*.035+i*1.9)) for x in range(-40,420,14)],r[4],2)
    for x,y in _pc: q=(x*7+y)%5; T.elip((x,y),20,14.5,'pele',0,-.10+.02*q); T.elip((x+2,y+1),5,4,'derme',0,-.05)
    for i in range(12): T.elip((i*36-20,190+2*np.sin(i)),25,7,'pele',0,.16); T.elip((i*36-2,180+2*np.cos(i)),25,6,'pele',0,.24)
    # vasinho
    V=[(-60,520),(40,512),(96,470),(140,452),(226,454),(266,476),(330,512),(430,520)]; cobra(T,curva4(V),19,19,'vaso',.02)
    P=curva4(V); n=len(P)
    for q in range(9): k=((q/9+t*.12)%1)*(n-1.01); i=int(k); f=k-i; T.elip((P[i][0]+(P[i+1][0]-P[i][0])*f,P[i][1]+(P[i+1][1]-P[i][1])*f),9,6.5,'sangue',0,.12,.25)
    # nervo
    dor=g('dor'); rp='nervodor' if dor>.5 else 'nervo'; base=(180,392); cobra(T,[(180+10*np.sin(i*.5),920-i*22) for i in range(25)],8,7,rp)
    PT=[(62,262),(124,240),(180,232),(238,242),(300,264)]
    for x,y in PT: Q=[base,(base[0]+(x-180)*.45,350),(x,308),(x,y+12)]; cobra(T,curva(Q,12),5.5,4,rp); T.elip((x,y+4),10+1.2*dor*np.sin(t*22+x),10+1.2*dor*np.sin(t*22+x),rp,0,.06+.1*dor)
    c=g('chega')
    if c>0:
        for q in range(15):
            x1,y1=PT[q%5]; at=q//5; k=ss(np.clip(c*1.6-q*.04,0,1)); sx=70+(q*53)%220; sy=470; fx,fy=x1+(-15,15,0)[at],y1+(-2,-2,-15)[at]; mol(T,sx+(fx-sx)*k+7*np.sin(k*8+q)*(1-k),sy+(fy-sy)*k,.85,q+t*.8)
    if dor>.5:
        for q in range(4): k=(t*1.7+q/4)%1; T.elip((180+10*np.sin((1-k)*7),392+300*k),9,12,'actina',0,.38)
        gg=np.random.default_rng(int(t*12))
        for x,y in PT:
            for s in(-1,0,1): a=-1.57+s*.9; Q=[(x,y-6)]; [Q.append((Q[-1][0]+9*np.cos(a+gg.uniform(-.6,.6)),Q[-1][1]+9*np.sin(a+gg.uniform(-.6,.6)))) for _ in range(3)]; T.poli(Q,(255,232,140),2)
    return T
def sintese(t,E,cam):
    """do sangue para dentro da fibra: entra (0-1), junta (0-1), vira (0-1)"""
    T=Tela(cam); liso(T,('180610','20090f')); g=lambda k:E.get(k,0.)
    ye=T.p(0,318)[1]; m=GY>ye; h=.30+.35*RUI[:GH,:GW]; rr=hx('2b0a14 3a101c 4a1624 581c2a'); T.c[m]=rr[np.clip(np.floor(h*3+B.BAY),0,3).astype(int)][m]   # interior da fibra
    for i,y in enumerate((520,560,600,640,680)): fibra(T,y,18.5,t,i)
    T.cap((-60,212),(420,212),50,None,'vaso',-.02); T.cap((-60,212),(420,212),39,None,np.array([hx('25040e')[0]]+list(hx('3a0814 44101a 4e1420 581824')),np.uint8),-.1,contorno=False)
    for q in range(8): x=(q*61+t*70)%480-60; y=212+22*np.sin(q*2.4); T.elip((x,y),14,10,'sangue',.3*np.sin(q+t),0,.30)
    for q in range(6): x=(q*83+40+t*82)%480-60; mol(T,x,212+24*np.sin(q*1.7+1.2),.9,q+t)
    for x0,x1 in((-60,140),(220,420)): T.cap((x0,312),(x1,312),9,None,'fibra',.16,22,3)         # membrana com a porta aberta
    for sx in(-1,1): T.cap((180+sx*34,292),(180+sx*34,334),9,None,'mito',.05)
    e=ss(g('entra')); j=ss(g('junta')); v=g('vira'); hx0=262+3*np.sin(t*2)
    for q in range(1,4):                                                                          # outras seguem pela porta
        k=ss(np.clip(g('segue')*1.5-q*.17,0,1)); 
        if 0<k<1: mol(T,180+(-1)**q*150*max(0,k-.42)**1.2,225+(345-225)*min(1,k/.42)+(480-345)*max(0,(k-.42)/.58),1.0,q+t*2)
    if v<.02:
        x=180-(70*np.clip((e-.62)/.38,0,1))+34*j; y=228+(410-228)*e+3*np.sin(t*2.4)*(1-j); mol(T,x,y,1.3+1.3*e,.25*np.sin(t*2)*(1-j))
        if g('hist')>0: k=back_(g('hist')); hist(T,hx0-46*j,410-3*np.sin(t*2.1)*(1-j),2.4*k,.6+t*.3*(1-j))
    else:
        s=2.6+.35*np.sin(np.pi*min(1,v*1.4)); carno(T,180,410+3*np.sin(t*2),s,0,.22*(1-v))
        if v<1:
            for q in range(14): a=q*.449; rr=40+80*eo(v); T.elip((180+rr*np.cos(a),410+rr*.8*np.sin(a)),4*(1-v)+.5,4*(1-v)+.5,'actina',0,.4)
    return T
back_=lambda k:max(.05,1+2.9*(k-1)**3+1.9*(k-1)**2)
def curva4(P,n=8):   # curva suave passando pelos pontos
    P=[np.array(p,float) for p in P]; P=[P[0]]+P+[P[-1]]; o=[]
    for i in range(1,len(P)-2):
        for k in np.arange(n)/n: a,b,c,d=P[i-1:i+3]; o.append(tuple(.5*((2*b)+(-a+c)*k+(2*a-5*b+4*c-d)*k*k+(-a+3*b-3*c+d)*k**3)))
    return o+[tuple(P[-2])]
def cerebro(t,k,on):
    T=Tela((180,330,1.+.03*on*np.sin(t*18))); liso(T); r='nervodor' if on else 'nervo'
    cobra(T,[(214+6*np.sin(i*.6),720-i*20) for i in range(17)],10,12,'cereb',-.1)
    for q in range(4): z=(t*1.5+q/4)%1; T.elip((214+6*np.sin((1-z)*9),700-300*z),9,13,'actina',0,.38)
    T.elip((258,398),46,32,'cereb',0,-.10); X,Y=T.p(172,300); A=(GX-X)/128; Bb=(GY-Y)/(96-14*np.clip(A,-1,1)); u=np.hypot(A,Bb); m=u<=1; gx,gy=(GX-X),(GY-Y)
    f=np.sin(gx*.085+2.1*np.sin(gy*.055+1))+np.sin(gy*.10+2.2*np.sin(gx*.05+.5)); s=np.clip(np.abs(f)/.75,0,1); h=.10+.42*s*np.sqrt(np.clip(1-u*u*.8,0,1))+.22*(-Bb*.8-A*.3)+.10+.14*on*(.5+.5*np.sin(t*20-u*6)); bd=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)&~m; T._pinta(0,0,h,m,'cereb',bd); T.c[m&(s<.13)]=R['cereb'][0]
    if on:
        for q in range(12): a=q*.5236+.2; rr=136+10*np.sin(t*16+q); T.linha((172+rr*np.cos(a),296+rr*.78*np.sin(a)),(172+(rr+22)*np.cos(a),296+(rr+22)*.78*np.sin(a)),(255,226,120),3)
    return T
def reserva(t,k):
    """músculo guardando a reserva: enche aos poucos"""
    T=Tela((180,330,1.)); liso(T); n=int(round(k*42)); P=[(180,150),(120,250),(120,420),(180,520)]
    w=lambda q:100*np.sin(np.pi*np.clip(q,.02,.98))**.75+8; ventre(T,[(180+.01*i,170+i*18) for i in range(20)],w,8,'fibra',est=8,tend=(.10,.90))
    for q in range(n):
        l,c=divmod(q,6); y=428-l*31; x=180+(c-2.5)*27+(l%2)*8; e=min(1,(k*42-q)); carno(T,x,y-(1-e)*60,.62,q*.9+.15*np.sin(t*2+q),.05)
    return T
if __name__=='__main__':
    c=[copo(1,1),sangue(1),pele(1,{},(180,350,1)),pele(1.4,{'chega':1},(180,300,1.3)),pele(2,{'chega':1,'dor':1},(180,300,1.3)),cerebro(1,1,0),cerebro(1.3,1,1),reserva(1,.7)]
    cv2.imwrite('/tmp/i.png',np.hstack([x.c for x in c])[:,:,::-1])
