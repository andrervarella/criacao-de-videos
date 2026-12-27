# Cenários de "como o músculo cresce": fibra puxada, botão, fibra em corte com os fios, músculo em semanas
from pele16 import *
import cv2, os
R['amino']=hx('0a1c3c 1c4a8c 2c78c8 50a4ec 8cd0fc d4f2ff'); R['amino2']=hx('3c2204 8a5608 cc8c14 f0b830 fcdc70 fff4c4'); R['fio']=hx('3a0612 8a1a30 c03448 e2606a f49a98 ffd0c8'); R['corte']=hx('2a0814 3c0e1c 501626 641e30 7a283a 90344a')
AR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','arte')
def spr(n): a=cv2.imread(os.path.join(AR,n+'.png'),-1); return a[:,:,[2,1,0,3]].copy()
BATE=[spr(f'bate{i:02d}') for i in range(8)]; SONO=[spr(f'sono{i:02d}') for i in range(13)]; PRATO=spr('prato')
def poe(T,s,x,y,k=1.,vira=False):   # desenho centrado, na grade
    if k<=.02: return
    if vira: s=s[:,::-1]
    h,w=s.shape[:2]; w,h=max(1,int(w*k)),max(1,int(h*k)); s=cv2.resize(s,(w,h),interpolation=cv2.INTER_NEAREST); x0,y0=int(x-w/2),int(y-h/2); a,b=max(0,-x0),max(0,-y0); s=s[b:max(b,GH-y0),a:max(a,GW-x0)]; x0,y0=max(0,x0),max(0,y0)
    if s.size: q=T.c[y0:y0+s.shape[0],x0:x0+s.shape[1]]; m=s[:,:,3]>127; q[m]=s[:,:,:3][m]
def amino(T,x,y,s,a,q): R['beta'],o=R['amino' if q%2 else 'amino2'],R['beta']; mol(T,x,y,s,a); R['beta']=o
def hseta(T,x,y,d,k,rp='verm'):
    if k<=0: return
    L=34*k; T.cap((x-d*6,y),(x+d*L,y),6.5,None,rp,.3)
    for s in(-1,1): T.cap((x+d*(L+10),y),(x+d*(L-6),y+s*15),5.5,None,rp,.3)
def puxada(t,k,sente):
    """fibra segurando o peso: estica, afina e sente o puxão (k e sente de 0 a 1)"""
    T=Tela((180,320,1.)); liso(T); tr=1.4*np.sin(t*55)*k; L=74+30*k; r=52-10*k; y=310
    T.cap((180-L-46+tr,y),(180-L+12+tr,y),13,r*.72,'osso'); T.cap((180+L+46+tr,y),(180+L-12+tr,y),13,r*.72,'osso')
    T.cap((180-L+tr,y),(180+L+tr,y),r,None,'fibra',.02,13*(1+.4*k),.3)
    for q in range(-2,3): T.poli([(180-L+tr+j*(2*L)/12,y+q*r*.34+1.5*np.sin(j*1.3+q)) for j in range(13)],tuple(R['fibra'][2]),1)
    if sente>0:
        for q in range(7):
            x=180+(q-3)*L*.29+tr; v=.5+.5*np.sin(t*13-q*.9); T.elip((x,y+(10 if q%2 else -10)),5+3.5*v*sente,5+3.5*v*sente,'actina',0,.25)
    hseta(T,86,y-84,-1,k); hseta(T,274,y-84,1,k); return T
def kettle(T,x,y,s):   # y = base do peso
    r=46*s; c=y-r*.92; T.cap((x-r*.52,c-r*.7),(x-r*.34,c-r*1.62),r*.17,None,'ferro',.05); T.cap((x+r*.52,c-r*.7),(x+r*.34,c-r*1.62),r*.17,None,'ferro',-.1); T.cap((x-r*.34,c-r*1.66),(x+r*.34,c-r*1.66),r*.19,None,'ferro',.15)
    T.elip((x,c),r,r*.95,'ferro',0,-.10); T.elip((x,c+r*.05),r*.52,r*.50,'verm',0,.05)
def botao(t,ap,peso,on,tam=1.):
    """botão lá dentro: o peso cai em cima e aperta. ap 0..1 = quanto afundou; peso = altura (0 = encostado); tam = tamanho do peso"""
    T=Tela((180,320,1.)); liso(T); y=416; d=26*ap
    if on>0:
        for q in range(14): a=q*2*np.pi/14+t*.6; T.linha((180+140*np.cos(a),322+140*np.sin(a)),(180+(140+24*on)*np.cos(a),322+(140+24*on)*np.sin(a)),(255,226,120),3)
    T.elip((180,y+34),104,34,'ferro',0,-.12); T.cap((106,y+22),(254,y+22),15,None,'ferro',-.05)
    T.cap((132,y-4+d),(228,y-4+d),20,None,'verm',.02+.16*on); T.elip((180,y-14+d),66,15,'verm',0,.22+.2*on)
    if tam>0: kettle(T,180,y-8+d-peso,tam)
    return T
_h=[(0.,0.)]
for an in range(1,6):
    for k in range(6*an):
        l,m=divmod(k,an); a,b=np.pi/3*l,np.pi/3*(l+2); _h.append((an*np.cos(a)+m*np.cos(b),an*np.sin(a)+m*np.sin(b)))
def corte(t,n,cx=180,cy=300,base=None,esc=1.):
    """fibra vista de frente, cortada: n fios (miofibrilas) dentro; mais fios = mais grossa"""
    T=Tela((180,320,1.)); liso(T); r=(16*np.sqrt(max(n,1))*1.02+13)*esc; T.elip((cx,cy),r+9,r+9,'fibra',0,-.02); T.elip((cx,cy),r,r,'corte',0,-.15)
    for i in range(int(np.ceil(n))):
        k=eo(min(1,n-i)); x,y=_h[i]; T.elip((cx+x*30*esc+.6*np.sin(t*2+i),cy+y*30*esc+.6*np.cos(t*2.3+i)),13.2*esc*k,13.2*esc*k,'fio',0,.02+.35*(k<1))
    return T,r
def musculo(t,k):
    """músculo inteiro, engrossando com as semanas (k 0..1)"""
    T=Tela((180,330,1.)); liso(T); w=lambda q:(50+34*k)*np.sin(np.pi*np.clip(q,.02,.98))**.75+8
    ventre(T,[(180+.01*i,150+i*17) for i in range(20)],w,8,'fibra',est=8,tend=(.10,.90)); return T
