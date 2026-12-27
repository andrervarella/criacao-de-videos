# Motor de pixel art "16 bits": grade 360x640 (1 pixel = 3 na tela), volume com 7 tons e pontilhado (Bayer 4x4)
import numpy as np, cv2
GW,GH=360,640
B4=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16-.5
BAY=np.tile(B4,(GH//4,GW//4)).astype(np.float32)
GY,GX=np.mgrid[0:GH,0:GW].astype(np.float32)
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],np.uint8)
R=dict( # do escuro ao claro; o 1º é o contorno
 fibra=hx('2a0812 5c1226 86202f ab3038 cc4a48 e36e62 f39a86 ffc4ae'), fundo=hx('16050e 1f0813 290b19 34101f 401526'),
 miosina=hx('2a0610 5a0c1e 861628 b0222f cf3a3c e65f54 f98f7c'), actina=hx('3a1c12 8a5a2a b98a3c dcb65a f2d885 fff3c0'), zdisco=hx('2c0f24 5b2748 86436a b0698c d596ae f3c6d2'),
 nervo=hx('2e1604 6b3a08 9c5c0c c98316 e8ab2c f9d060 fff0b0'), nervocalmo=hx('1e160e 453620 65502e 857043 a48f5e bfae80 d8cca4'), nervodor=hx('35060a 7a1010 b01e14 dc3a18 f8682a ffa04c ffe09a'),
 vaso=hx('25040e 560a1e 7e1228 a31c32 c4323f df5a5c f28c84'), sangue=hx('3a0410 7a0c1c ac1624 d42a30 ee5048 ff8a78'), gordura=hx('5a2a14 8f5a1e bb8428 dba63c eec25c f8dc8c fff0be'),
 defesa=hx('141c3a 33487a 5876b0 86a6da b4cef2 dcecff ffffff'), ngf=hx('260a40 551a88 7f30bc a854e0 cc88f4 eec8ff'), mito=hx('3a1206 7a2e0e a94c16 d07224 ec9a3e fcc878'), osso=hx('3a2a20 7a6450 a89274 cdb995 e6d8b6 f7efd6 ffffff'), ferro=hx('08080c 1c1c24 32323e 50505e 787888 a8a8b8 dcdce8'), verm=hx('200408 5a0a10 8c1218 b81c22 dc3a34'))
class Tela:
    def __init__(s,cam=(180,320,1.)): s.c=np.zeros((GH,GW,3),np.uint8); s.cam=cam
    def p(s,x,y): cx,cy,z=s.cam; return (x-cx)*z+GW/2,(y-cy)*z+GH/2
    def _pinta(s,x0,y0,h,m,rampa,borda,al=None):
        """h: 0..1 de luz; m: máscara; borda: máscara do contorno"""
        r=R[rampa] if isinstance(rampa,str) else rampa; hh,ww=h.shape; q=s.c[y0:y0+hh,x0:x0+ww]; b=BAY[y0:y0+hh,x0:x0+ww]
        i=np.clip(np.floor(h*(len(r)-1)+1+b*.62),1,len(r)-1).astype(int); q[m]=r[i][m]; q[borda]=r[0]
    def cap(s,a,b,ra,rb=None,rampa='fibra',luz=0.,estria=0,fase=0.,contorno=True,esc=True,ondula=0.):
        """cápsula com volume, de a até b"""
        z=s.cam[2]; ax,ay=s.p(*a); bx,by=s.p(*b); rb=ra if rb is None else rb; ra,rb=(ra*z,rb*z); rm=max(ra,rb)+2+ondula
        x0,x1=int(max(0,min(ax,bx)-rm)),int(min(GW,max(ax,bx)+rm+1)); y0,y1=int(max(0,min(ay,by)-rm)),int(min(GH,max(ay,by)+rm+1))
        if x1<=x0 or y1<=y0: return
        X,Y=GX[y0:y1,x0:x1],GY[y0:y1,x0:x1]; dx,dy=bx-ax,by-ay; L2=dx*dx+dy*dy+1e-6; t=np.clip(((X-ax)*dx+(Y-ay)*dy)/L2,0,1); ex,ey=X-ax-t*dx,Y-ay-t*dy
        r=ra+(rb-ra)*t
        if ondula: r=r+ondula*np.sin(t*np.sqrt(L2)/(7*z)+fase*3)
        d=np.hypot(ex,ey); u=d/np.maximum(r,.6); m=d<=r; nz=np.sqrt(np.clip(1-u*u,0,1)); h=-.02+.60*nz+.46*(-ey*.90-ex*.30)/np.maximum(r,.6)+luz
        if estria: k=((t*np.sqrt(L2)/z+fase)/estria)%1; h=h-.17*(k<.16)-.05*((k>.5)&(k<.6))
        s._pinta(x0,y0,h,m,rampa,(d>r)&(d<=r+1.15) if contorno else np.zeros_like(m))
    def elip(s,c,rx,ry,rampa,ang=0.,luz=0.,oco=0.):
        z=s.cam[2]; cx,cy=s.p(*c); rx,ry=rx*z,ry*z; rm=max(rx,ry)+2; x0,x1=int(max(0,cx-rm)),int(min(GW,cx+rm+1)); y0,y1=int(max(0,cy-rm)),int(min(GH,cy+rm+1))
        if x1<=x0 or y1<=y0: return
        X,Y=GX[y0:y1,x0:x1]-cx,GY[y0:y1,x0:x1]-cy; ca,sa=np.cos(ang),np.sin(ang); a=(X*ca+Y*sa)/rx; b=(-X*sa+Y*ca)/ry; u=np.hypot(a,b); h=.12+.62*np.sqrt(np.clip(1-u*u,0,1))+.34*(-Y/ry*.8-X/rx*.4)+luz
        if oco: h=h-oco*np.clip(1-u*2.0,0,1)
        g=1+1.15/min(rx,ry); s._pinta(x0,y0,h,u<=1,rampa,(u>1)&(u<=g))
    def linha(s,a,b,cor,g=1): ax,ay=s.p(*a); bx,by=s.p(*b); cv2.line(s.c,(int(round(ax)),int(round(ay))),(int(round(bx)),int(round(by))),tuple(int(v) for v in cor),max(1,g))
    def poli(s,P,cor,g=1): Q=np.array([s.p(*p) for p in P]); cv2.polylines(s.c,[np.rint(Q).astype(int)],False,tuple(int(v) for v in cor),g)
    def retg(s,x0,y0,x1,y1,rampa,luz=0.):   # retângulo com volume cilíndrico horizontal
        s.cap((x0,(y0+y1)/2),(x1,(y0+y1)/2),(y1-y0)/2,None,rampa,luz)
    def up(s): return cv2.resize(s.c,(1080,1920),interpolation=cv2.INTER_NEAREST)
_rg=np.random.default_rng(4); _s=_rg.uniform(0,1,(12,40)).astype(np.float32); RUI=cv2.resize(_s,(GW*2,GH*2),interpolation=cv2.INTER_CUBIC)
def fundo(T,t):
    cx,cy,z=T.cam; ox,oy=int(cx*.35)%GW,int(cy*.35)%GH; h=RUI[oy:oy+GH,ox:ox+GW]*.55+.18*np.sin(GY*.09+np.sin(GX*.03+t*.4)*2)+.1; r=R['fundo']; T.c[:]=r[np.clip(np.floor(h*len(r)+BAY),0,len(r)-1).astype(int)]
# ---- gordura (Voronoi)
_f=np.array([(-50+c*34+(l%2)*17,l*25) for l in range(7) for c in range(15)],float)+_rg.uniform(-7,7,(105,2))
def gordura(T,y0,t):
    cx,cy,z=T.cam; Y0=int(max(0,T.p(0,y0)[1]))
    if Y0>=GH: return
    X=(GX[Y0:]-GW/2)/z+cx; Y=(GY[Y0:]-GH/2)/z+cy-y0; P=np.stack([_f[:,0],_f[:,1]*1.0+8],1); D=np.hypot(X[...,None]-P[:,0],(Y[...,None]-P[:,1])*1.25); i=np.argsort(D,2)[:,:,:2]; d1=np.take_along_axis(D,i[:,:,:1],2)[:,:,0]; d2=np.take_along_axis(D,i[:,:,1:2],2)[:,:,0]; e=d2-d1
    ex=X-P[i[:,:,0],0]; ey=Y-P[i[:,:,0],1]; h=.40-.022*(ey*1.6+ex)+.16*np.clip(e/9,0,1); m=e>2.4; T._pinta(0,Y0,h,m,'gordura',~m)
FONTE='../arte/PressStart2P.ttf'
