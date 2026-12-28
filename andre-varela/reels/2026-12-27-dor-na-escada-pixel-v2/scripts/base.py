# Texto, legenda, faixa técnica e leitura dos clipes (Reel da cãibra no abdominal, Estilo 2)
import cv2,numpy as np,json,os,re
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'..'); CFG=json.load(open(R+'/config.json')); W,H=1080,1920; FPS=24; N=round(CFG['dur']*FPS); T=N/FPS
MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'; AMAR=(255,222,110); AZUL=(90,200,255); VERM=(255,84,70)
seg=lambda t,a,b:max(0.,min(1.,(t-a)/(b-a))); sm=lambda k:k*k*(3-2*k); eo=lambda k:1-(1-k)**3
def back(k): c=1.9; return 1+(c+1)*(k-1)**3+c*(k-1)**2
def cola(f,s,x,y,esc=1.,al=1.):
    if esc!=1.: s=cv2.resize(s,None,fx=max(.02,esc),fy=max(.02,esc),interpolation=cv2.INTER_LINEAR)
    h,w=s.shape[:2]; x0,y0=int(round(x-w/2)),int(round(y-h/2)); a,b=max(0,-x0),max(0,-y0); s=s[b:max(0,H-y0),a:max(0,W-x0)]; x0,y0=max(0,x0),max(0,y0); h,w=s.shape[:2]
    if h<=0 or w<=0: return
    m=s[:,:,3:].astype(np.uint16)*int(al*256)>>8; q=f[y0:y0+h,x0:x0+w]; q[:]=((s[:,:,:3]*m+q*(255-m))//255).astype(np.uint8)
_c={}
FT=ImageFont.truetype(R+'/arte/jersey-10.ttf',1400/75)
def texto(s,k=7,cor=(255,255,255),caixa=None,borda=1):   # letra na grade: 1 ponto da fonte = k pixels
    q=(s,k,cor,caixa,borda)
    if q not in _c:
        w=int(FT.getlength(s))+8; im=Image.new('L',(w,24),0); d=ImageDraw.Draw(im); d.fontmode='1'; d.text((4,2),s,font=FT,fill=255); m=np.array(im)>127
        ys,xs=np.where(m); x0,x1=xs.min(),xs.max()+1; m=np.pad(m[2:20,x0:x1],3); o=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0; o=o|np.roll(o,1,0)
        r=np.zeros(m.shape+(4,),np.uint8)
        if caixa: r[:]=caixa+(255,)
        else: r[o]=(16,8,24,255)
        r[m]=cor+(255,); _c[q]=np.repeat(np.repeat(r,k,0),k,1)
    return _c[q]
PAL=json.load(open(R+'/audio/palavras.json')); FORTE=CFG['forte'].split(); norm=lambda x:re.sub(r'[.,:!?…]','',x).lower()
def dep(p,t0): return next(w['start'] for w in PAL if norm(w['text'])==p and w['start']>t0)
LEG=[];G=[]
for j,w in enumerate(PAL):
    G.append(w); fim=w['text'][-1] in '.,:!?…'; curta=len(w['text'])<3 and not fim
    if fim or j==len(PAL)-1 or (not curta and (len(G)>=3 or sum(len(q['text']) for q in G)>=11)): LEG.append([G[0]['start'],0,[q['text'] for q in G]]); G=[]
for a,b in zip(LEG,LEG[1:]): a[1]=b[0]
LEG[-1][1]=T
def legenda(f,t,y=330):
    for a,b,ws in LEG:
        if a<=t<b:
            pulo=-12 if t-a<.05 else 0; L=[texto(w.rstrip('.,').upper(),8,AMAR if norm(w) in FORTE else (255,255,255)) for w in ws]; linhas=[[]]; larg=0
            for q in L:
                if larg+q.shape[1]>900 and linhas[-1]: linhas.append([]); larg=0
                linhas[-1].append(q); larg+=q.shape[1]
            yy=y-(len(linhas)-1)*54+pulo
            for li in linhas:
                x=W/2-sum(q.shape[1] for q in li)/2
                for q in li: cola(f,q,x+q.shape[1]/2,yy); x+=q.shape[1]
                yy+=108
_t={}
def placa(a,b):
    if (a,b) not in _t:
        A,B=texto(a,5,AMAR,(20,12,30)),texto(b,4,(255,255,255),(20,12,30)); w=max(A.shape[1],B.shape[1])+30; assert w<=900,(a,b,w)
        im=np.zeros((210,w,4),np.uint8); im[:]=(20,12,30,255); im[:,:12]=AMAR+(255,); im[0:A.shape[0],18:18+A.shape[1]]=A; im[108:108+B.shape[0],18:18+B.shape[1]]=B; _t[a,b]=im
    return _t[a,b]
def tecnico(f,t,L,y=1560):
    for t0,t1,a,b in L:
        if t0<=t<t1: p=placa(a,b); w=max(12,int(p.shape[1]*eo(seg(t,t0,t0+.25)))//12*12); cola(f,p[:,:w],60+w/2,y)
_v={}
def clipe(n,t):   # quadro do clipe no instante t, na proporção do Reel
    if n not in _v: c=cv2.VideoCapture(f'{R}/clipes/{n}.mp4'); L=[]; 
    if n not in _v:
        while True:
            ok,q=c.read()
            if not ok: break
            L.append(q[:,:,::-1].copy())
        while len(_v)>1: _v.pop(next(iter(_v)))   # só 2 clipes na memória
        _v[n]=L
    L=_v[n]; return L[max(0,min(len(L)-1,int(t*24+1e-6)))]
def tela(q,z=1.,cx=.5,cy=.5,dx=0,dy=0,ceu=False):   # enche a tela; z = zoom em volta de (cx,cy)
    h,w=q.shape[:2]; e=max(W/w,H/h)*z; X=min(max(cx*w*e-W/2,0),w*e-W)-dx; Y=min(max(cy*h*e-H/2,0),h*e-H)-dy
    return cv2.warpAffine(q,np.float32([[e,0,-X],[0,e,-Y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101 if ceu else cv2.BORDER_REPLICATE)
def escuro(f,k): return cv2.convertScaleAbs(f,alpha=k)

import sys; sys.path.insert(0,AQ+'/../../..'); import pixelar as _p
_pal={}
def pixel(f,cena,amostras,w=180):   # paleta fixa por cena, para a cor não piscar
    if cena not in _pal: _pal[cena]=_p.paleta(np.hstack([q[:,:,::-1] for q in amostras()]),180,40)
    return _p.rapido(f[:,:,::-1],w,_pal[cena])[:,:,::-1]
def bloco(f,x0,y0,x1,y1,c): cv2.rectangle(f,(int(x0)//6*6,int(y0)//6*6),(int(x1)//6*6-1,int(y1)//6*6-1),c,-1)
def aponta(f,x,y,s,cor,xt,yt,k):   # linha fina com quadradinho, como mira
    if k<=0: return
    ye=yt+(y-yt)*min(1,k*1.6); bloco(f,min(x,x+6)-3,min(yt,ye),x+3,max(yt,ye),(255,255,255))
    if k>.6: bloco(f,x-18,y-18,x+18,y+18,(20,12,30)); bloco(f,x-12,y-12,x+12,y+12,cor)
    cola(f,texto(s,6,(20,12,30),cor),xt,yt)
