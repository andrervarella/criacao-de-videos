# Cenário de dentro do músculo em 16 bits. Desenho próprio, tudo calculado em código.
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont
from bits16 import *
ss=lambda k:k*k*(3-2*k); sg=lambda t,a,b:float(np.clip((t-a)/(b-a),0,1)); eo=lambda k:1-(1-k)**3
F16=ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','arte','Silkscreen-Bold.ttf'),16); F24=ImageFont.truetype(F16.path,24); _t={}
def letra(s,cor=(255,255,255),F=F16):
    if (s,cor,F.size) not in _t:
        b=F.getbbox(s); m=Image.new('L',(b[2]-b[0]+4,b[3]-b[1]+4),0); d=ImageDraw.Draw(m); d.fontmode='1'; d.text((2-b[0],2-b[1]),s,font=F,fill=255); a=np.array(m)>127
        _t[(s,cor,F.size)]=(a,cv2.dilate(a.astype(np.uint8),np.ones((3,3),np.uint8))>0,cor)
    return _t[(s,cor,F.size)]
def etiqueta(T,s,x,y,alvo=None,k=1.,cor=(255,255,255)):
    """texto em pixel com linha até o alvo (x,y em pixels da tela de 360x640)"""
    if k<=0: return
    a,o,c=letra(s,cor,F24); h,w=a.shape; x0=int(np.clip(x-w/2,12,GW-w-12)); y0=int(y-h/2)
    if alvo:
        ax,ay=alvo; bx=np.clip(ax,x0+4,x0+w-4); by=y0-5 if ay<y0 else y0+h+4; e=eo(k); px,py=bx+(ax-bx)*e,by+(ay-by)*e
        cv2.line(T.c,(int(bx),int(by)),(int(px),int(py)),(10,4,8),3); cv2.line(T.c,(int(bx),int(by)),(int(px),int(py)),(255,255,255),1)
        if k>=.9: cv2.rectangle(T.c,(int(ax)-2,int(ay)-2),(int(ax)+2,int(ay)+2),(10,4,8),-1); cv2.rectangle(T.c,(int(ax)-1,int(ay)-1),(int(ax)+1,int(ay)+1),(255,255,255),-1)
    n=int(w*min(1,k*1.6)); cv2.rectangle(T.c,(x0-5,y0-4),(x0+n+4,y0+h+3),(14,6,12),-1); cv2.rectangle(T.c,(x0-5,y0-4),(x0+n+4,y0+h+3),tuple(int(v*.55) for v in cor),1); q=T.c[y0:y0+h,x0:x0+w]; oo=o.copy(); aa=a.copy(); oo[:,n:]=False; aa[:,n:]=False; q[oo]=(10,4,8); q[aa]=c
def tempo(T,s,k):
    if k<=0: return
    a,o,c=letra(s,(255,226,120)); h,w=a.shape; y0,x0=164,30; cv2.rectangle(T.c,(4,y0-4),(x0+w+4,y0+h+3),(14,6,12),-1); q=T.c[y0:y0+h,x0:x0+w]; q[o]=(10,4,8); q[a]=c
    for d in(0,8): cv2.fillPoly(T.c,[np.array([[8+d,y0+2],[15+d,y0+h//2],[8+d,y0+h-3]])],(255,226,120))
def fibra(T,y,r,t,i,x0=-60,x1=420):
    o=3*np.sin(t*.7+i*1.7); T.cap((x0,y+o*.3),(x1,y-o*.3),r,None,'fibra',0,22,i*7.3); 
    for q in range(3): T.elip((40+q*130+(i*47)%90,y-r*.35),8,2.6,'zdisco',0,-.45)
def linhadist(T,P):
    Q=np.array([T.p(*p) for p in P]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; return Q,L
def cobra(T,P,ra,rb,rampa,luz=0.):
    """tubo liso ao longo da linha P"""
    z=T.cam[2]; Q,L=linhadist(T,P); rm=max(ra,rb)*z+3; x0,x1=int(max(0,Q[:,0].min()-rm)),int(min(GW,Q[:,0].max()+rm)); y0,y1=int(max(0,Q[:,1].min()-rm)),int(min(GH,Q[:,1].max()+rm))
    if x1<=x0 or y1<=y0: return
    X,Y=GX[y0:y1,x0:x1],GY[y0:y1,x0:x1]; b=np.full(X.shape,1e9,np.float32); ex=np.zeros_like(X); ey=np.zeros_like(X); tt=np.zeros_like(X)
    for k in range(len(Q)-1):
        d=Q[k+1]-Q[k]; l=np.hypot(*d)+1e-6; s=np.clip(((X-Q[k][0])*d[0]+(Y-Q[k][1])*d[1])/l,0,l); a=X-Q[k][0]-s*d[0]/l; c=Y-Q[k][1]-s*d[1]/l; D=np.hypot(a,c); m=D<b; b[m]=D[m]; ex[m]=a[m]; ey[m]=c[m]; tt[m]=((L[k]+s)/L[-1])[m]
    r=(ra+(rb-ra)*tt)*z; u=b/r; h=-.02+.60*np.sqrt(np.clip(1-u*u,0,1))+.46*(-ey*.7-ex*.5)/r+luz; T._pinta(x0,y0,h,b<=r,rampa,(b>r)&(b<=r+1.2))
def zlinha(T,x,y0,y1,amp,fase,g,luz=0.):
    n=18; P=[(x+amp*np.sin(i*.95+fase)+2.0*(1 if i%2 else -1),y0+(y1-y0)*i/n) for i in range(n+1)]; cobra(T,P,g,g,'zdisco',luz)
def sarcomero(T,xa,xb,t,dano,tomb,forca,y0=290):
    """entre duas linhas Z. dano: esticado demais; tomb: fora do lugar; forca: cabeças puxando"""
    cx=(xa+xb)/2; W=xb-xa; ya=(-94,-33,33,94); ym=(-63,0,63); act=50
    for j,y in enumerate(ya):
        for lado in(-1,1):
            x=xa if lado<0 else xb; d=-lado; cai=tomb*(9 if (j+lado)%2 else -8); n=9
            for q in range(n):
                k=q/(n-1); px=x+d*(5+act*k); py=y0+y+cai*k*k+1.6*np.sin(k*9+t*3+j); T.elip((px,py-2.2*(-1)**q),4.0,3.4,'actina',0,.05)
    for j,y in enumerate(ym):
        a=tomb*(.17 if j%2 else -.20); oy=tomb*(7 if j%2 else -9); ox=tomb*(6 if j==1 else -5); ca,sa=np.cos(a),np.sin(a); L=36
        f=lambda u,v:(cx+ox+u*ca-v*sa,y0+y+oy+u*sa+v*ca)
        for lado in(-1,1):   # titina: a mola
            p=f(lado*L,0); zx=xa+5 if lado<0 else xb-5; m=10; P=[(p[0]+(zx-p[0])*i/m,p[1]+(y0+y-p[1])*i/m+(3.2*(1-.55*dano))*(1 if i%2 else -1)*(0<i<m)) for i in range(m+1)]; T.poli(P,(214,150,170) if dano<.4 else (255,206,90))
        for u in(-30,-19,19,30):
            for v in(-1,1):
                solto=max(dano,tomb); s=np.sin(t*7+u*.3+j)*forca*4; b=f(u,v*4); alc=(25 if solto<.3 else 17); e=f(u+np.sign(u)*(8-10*solto)+s,v*alc); T.cap(b,e,2.7,2.3,'miosina',-.05); T.elip(e,4.8,4.2,'miosina',0,.12)
        T.cap(f(-L,0),f(L,0),6.2,None,'miosina',.05); T.cap(f(-6,0),f(6,0),6.4,None,'zdisco',.1,contorno=False)
def nervo(T,x,t,dor,vida,pulso=0.):
    r='nervodor' if dor>.55 else ('nervo' if vida>.4 else 'nervocalmo'); tr=dor*1.6*np.sin(t*60); inc=1+.10*dor*np.sin(t*20)
    P=[(x+14*np.sin(i*.42)+tr,-40+i*20) for i in range(9)]; cobra(T,P,7,6,r); b=P[-1]
    for dx,dy,s in((-34,40,11),(0,50,12.5),(34,38,11)):
        Q=[b,(b[0]+dx*.5,b[1]+dy*.35),(b[0]+dx*.95,b[1]+dy*.8)]; cobra(T,Q,5,4,r); T.elip((b[0]+dx,b[1]+dy),s*inc,s*1.05*inc,r,0,.05+.12*dor)
    if pulso>0:
        for q in range(3): k=(t*2.4+q/3)%1; i=(1-k)*8; j=int(min(7,i)); f=i-j; T.elip((P[j][0]+(P[j+1][0]-P[j][0])*f,P[j][1]+(P[j+1][1]-P[j][1])*f),7.5,10,'actina',0,.35)
    if dor>.55:
        g=np.random.default_rng(int(t*14))
        for q in range(7):
            a=q*.9+g.uniform(-.2,.2); c=(b[0]+g.uniform(-30,30),b[1]+36); Q=[c]
            for k in range(4): a2=a+g.uniform(-.6,.6); Q.append((Q[-1][0]+11*np.cos(a2),Q[-1][1]+11*np.sin(a2)))
            T.poli(Q,(120,20,10),3); T.poli(Q,(255,226,120))
    return b
def globulo(T,x,y,t,q,s=1.):   # célula de defesa (sem rosto): corpo mole e núcleo em lóbulos
    for i in range(6): a=i*1.047+t*.8+q; T.elip((x+10*s*np.cos(a),y+8*s*np.sin(a)),(6+1.6*np.sin(t*5+i*2+q))*s,6*s,'defesa',0,-.02)
    T.elip((x,y),13*s,11*s,'defesa',0,.04)
    for dx,dy in((-4,-1),(3,-3),(2,4)): T.elip((x+dx*s,y+dy*s),4.2*s,3.6*s,'ngf',0,-.12)
def vaso(T,y,t,sai=0.):
    T.cap((-60,y),(420,y),21,None,'vaso',.02,0); T.cap((-60,y),(420,y),14.5,None,np.array([hx('25040e')[0]]+[c for c in hx('3a0814 48101c 541420 601824 6c1c28')],np.uint8),-.1,contorno=False)
    for q in range(9): x=(q*52+t*46)%460-50; T.elip((x,y+3*np.sin(q*2.1+t*2)),10,7.2,'sangue',.25*np.sin(q+t),0,.30)
def interior(t,E,cam):
    """E: estado da cena (tudo de 0 a 1)"""
    T=Tela(cam); fundo(T,t); g=lambda k,d=0.:E.get(k,d)
    for i,y in enumerate((-22,20,62,104,146)): fibra(T,y,18.5,t,i)
    for i,y in enumerate((506,548)): fibra(T,y,18.5,t,i+5)
    gordura(T,580,t); T.cap((-60,577),(420,577),4,None,'osso',.0,0,contorno=True)
    if g('limpo'): T.c[:]=(T.c*(1-.55*g('limpo'))).astype(np.uint8)
    # janela aberta numa fibra
    a=T.p(-60,184); b=T.p(420,398); y0,y1=int(max(0,a[1])),int(min(GH,b[1]))
    if y1>y0: h=RUI[y0:y1,40:40+GW]*.35+.1; r=hx('19060f 220913 2b0c18 34101d'); T.c[y0:y1]=r[np.clip(np.floor(h*4+BAY[y0:y1]),0,3).astype(int)]
    T.cap((-60,180),(420,180),8,None,'fibra',.16,22,3); T.cap((-60,402),(420,402),8,None,'fibra',-.02,22,9)
    dano,tomb,ten=g('dano'),g('tomb'),g('tensao'); W=112*(1+.10*ten); M=W+66*dano; tr=ten*np.sin(t*55)*1.0
    for (mx,my) in((52,200),(308,384)): T.elip((mx,my),17,9,'mito',.05); T.poli([(mx-11+q*4.4,my+(3.5 if q%2 else -3.5)) for q in range(6)],(252,214,140))
    xs=[180-M/2-W+tr,180-M/2+tr,180+M/2+tr,180+M/2+W+tr]; xs=[xs[0]-W]+xs+[xs[-1]+W]
    for i in range(5): sarcomero(T,xs[i],xs[i+1],t,dano if i==2 else 0,tomb if i==2 else 0,g('forca'))
    for i,x in enumerate(xs): ruim=i in(2,3); zlinha(T,x,196,386,(5.5*dano+5*tomb)*ruim,i*1.3+tomb*2,3.0+1.8*g('grosso'),.12*ruim*(dano>.1)+.12*g('grosso'))
    if not g('limpo') or g('defesa'): vaso(T,452,t)
    if g('brilho')>0:
        for q in range(18): k=(q/18+t*.9)%1; ang=q*2.4; rr=20+110*k; x,y=180+rr*np.cos(ang),290+rr*.75*np.sin(ang); T.elip((x,y),2.4*(1-k)+.6,2.4*(1-k)+.6,'actina',0,.4)
    nx=262; dor=g('dor'); base=nervo(T,nx,t,dor,g('vida'),g('pulso'))
    if g('defesa')>0:
        for q,(x1,y1) in enumerate(((150,262),(214,318),(178,372),(120,340))):
            k=ss(sg(g('defesa'),q*.12,.62+q*.12)); x0=60+q*75; x=x0+(x1-x0)*k+3*np.sin(t*2+q); y=452+(y1-452)*k+3*np.cos(t*2.3+q); globulo(T,x,y,t,q,.95)
    if g('ngf')>0:
        for q in range(26):
            k=(t*.55+q/26)%1
            if g('ngf')<q/26*.8: continue
            x0,y0=120+(q*53)%130,232+(q*71)%130; x1,y1=base[0]+((q%3)-1)*32,base[1]+44; e=ss(k); x=x0+(x1-x0)*e+10*np.sin(k*9+q); y=y0+(y1-y0)*e; T.elip((x,y),4.6*(1-.35*k),4.6*(1-.35*k),'ngf',0,.12)
    return T
# ---- a perna no agachamento: o músculo da coxa segura o peso e estica
def ventre(T,P,larg,lob,rampa,est=5.6,luz=0.,tend=(.12,.88)):
    """músculo ao longo da linha P (mundo); larg(t) meia largura; feixes e tendões"""
    z=T.cam[2]; Q=np.array([T.p(*p) for p in P]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; mx=max(larg(k/20) for k in range(21))*z+3
    x0,x1=int(max(0,Q[:,0].min()-mx)),int(min(GW,Q[:,0].max()+mx)); y0,y1=int(max(0,Q[:,1].min()-mx)),int(min(GH,Q[:,1].max()+mx))
    if x1<=x0 or y1<=y0: return
    X,Y=GX[y0:y1,x0:x1],GY[y0:y1,x0:x1]; best=np.full(X.shape,1e9,np.float32); tt=np.zeros_like(X); sd=np.zeros_like(X)
    for k in range(len(Q)-1):
        a,d=Q[k],Q[k+1]-Q[k]; l=np.hypot(*d)+1e-6; s=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/l,0,l); ex,ey=X-a[0]-s*d[0]/l,Y-a[1]-s*d[1]/l; D=np.hypot(ex,ey); m=D<best; best[m]=D[m]; tt[m]=((L[k]+s)/L[-1])[m]; sg_=np.sign(ex*-d[1]+ey*d[0]); sg_[sg_==0]=1; sd[m]=(sg_*D)[m]
    ks=np.linspace(0,1,41); w=np.interp(tt,ks,[larg(k) for k in ks])*z; u=sd/np.maximum(w,.8); m=np.abs(u)<=1; bd=(np.abs(sd)<=w+1.2)&~m; q=(u+1)/2*lob; fr=q-np.floor(q); lb=np.sin(np.pi*fr); e=(tt*L[-1]/z/est+np.floor(q)*.37)%1
    h=.02+.52*lb*np.sqrt(np.clip(1-u*u*.7,0,1))+.30*u+.10-.10*(e<.24)+luz; c=np.abs(tt-.5)*2; bo=np.interp(tt,[0,tend[0],tend[0]+.05,tend[1]-.05,tend[1],1],[1,1,0,0,1,1])+(np.abs(u)*.4-.2); T._pinta(x0,y0,h,m&(bo<.5),rampa,bd); T._pinta(x0,y0,h+.25,m&(bo>=.5),'osso',np.zeros_like(m)); sp=m&(bo<.5)&(fr<.09); T.c[y0:y1,x0:x1][sp]=R[rampa][1]
def seta(T,x,y,dy,rp,k,t):
    if k<=0: return
    o=dy*4*np.sin(t*12); e=eo(k)*24; yt=y+dy*e+o; T.cap((x,y-dy*12+o),(x,yt-dy*6),5.5,None,rp,.3)
    for s in(-1,1): T.cap((x,yt+dy*9),(x+s*14,yt-dy*7),4.8,None,rp,.3)
def perna16(t,d,cam,seg_on,est_on,brilho=0.):
    T=Tela(cam); fundo(T,t); tr=(np.sin(t*60)*1.2 if est_on else 0); g=np.radians
    A=np.array([176.,566.]); a=g(4+30*d); K=A+182*np.array([-np.sin(a),-np.cos(a)]); b=g(4+78*d); Hh=K+196*np.array([np.sin(b),-np.cos(b)]); K=K+[tr,0]
    fd=(Hh-K)/196; n=np.array([fd[1],-fd[0]]); n=n if n[0]*1+(-n[1])*.2<0 else -n   # frente da coxa
    if d>.6 and n[1]>0: n=-n
    sd=(A-K)/182; ns=np.array([-1.,0.]) if d<.1 else np.array([-np.cos(a),np.sin(a)])
    # anilha (peso) atrás do quadril
    c=Hh+[6,-30]; T.elip(c,52,52,'ferro',0,-.22); T.elip(c,40,40,'verm',0,-.12); T.elip(c,27,27,'ferro',0,-.16); T.elip(c,8,8,'ferro',0,.3)
    # posterior da coxa e panturrilha, apagados
    B=[Hh-n*20,Hh-n*30-fd*60,K-n*24+fd*50,K-n*12-fd*4+sd*18]; ventre(T,curva(B),lambda k:17*np.sin(np.pi*np.clip(k,.02,.98))**.7+4,4,'fibra',luz=-.22)
    P=[K-ns*12+sd*4,K-ns*30+sd*46,A-ns*10-sd*40,A-ns*11]; ventre(T,curva(P),lambda k:20*np.sin(np.pi*np.clip(k**.75,.02,.98))**.9+3.5,4,'fibra',luz=-.22,tend=(.06,.70))
    # ossos
    T.cap(A,K+sd*8,8.5,11,'osso'); T.cap(K-fd*2,Hh,11.5,9,'osso'); T.elip(K-fd*2-n*7,13,12,'osso',0,-.05); T.elip(K-fd*2+n*4,13,12,'osso'); T.elip(Hh+[4,-3],19,17,'osso'); T.elip(Hh+[20,-20],24,17,'osso',-.5,-.06)
    T.cap(A+[4,6],A+[-46,16],9,6,'osso'); T.elip(A+[8,10],13,9,'osso')
    pat=K+n*(20-3*d)+fd*(4-10*d)+ns*3
    M=[Hh+n*13-fd*6,Hh+n*34-fd*62,K+n*36+fd*62,pat]; w=lambda k:(33-8*d)*np.sin(np.pi*np.clip(k,.02,.98))**.8+5
    ventre(T,curva(M),w,7,'fibra',est=5.6*(1+.45*d),luz=.06+.10*brilho*np.sin(t*14)); T.cap(pat,K+sd*34+ns*8,5,4.5,'osso',.1); T.elip(pat,11,13,'osso',0,.12)
    return T,(Hh+K)/2+n*32,Hh,K
def curva(P,n=22):
    P=np.array(P,float); k=np.linspace(0,1,n)[:,None]; return (1-k)**3*P[0]+3*(1-k)**2*k*P[1]+3*(1-k)*k*k*P[2]+k**3*P[3]
if __name__=='__main__':
    c=[interior(2,{'dano':.9,'tomb':1,'defesa':1},(180,310,1.1)),interior(3,{'dano':.9,'tomb':1,'defesa':1,'ngf':1,'dor':1,'vida':1,'pulso':1},(195,270,1.15))]
    c+=[perna16(1,d,(180,330,1),d>.2,d>.5)[0] for d in(0,.35,.7,1)]
    cv2.imwrite('/tmp/i.png',np.hstack([x.c for x in c])[:,:,::-1])
