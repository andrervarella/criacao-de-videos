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
def fonte(t,p=900): f=ImageFont.truetype(MONT,t); f.set_variation_by_axes([p]); return f
def texto(s,tam,cor=(255,255,255),caixa=None,peso=900,borda=9):
    k=(s,tam,cor,caixa,peso,borda)
    if k not in _c:
        f=fonte(tam,peso); b=f.getbbox(s,stroke_width=borda); px,py=(26,14) if caixa else (4,4); asc=f.getbbox('ÁÇ',stroke_width=borda); w,h=b[2]-b[0]+2*px,asc[3]-asc[1]+2*py
        im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
        if caixa: d.rectangle([0,0,w-1,h-1],fill=caixa+(255,))
        d.text((px-b[0],py-asc[1]),s,font=f,fill=cor+(255,),stroke_width=0 if caixa else borda,stroke_fill=(8,8,10,255)); _c[k]=np.array(im)
    return _c[k]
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
            k=.90+.10*eo(seg(t,a,a+.10)); L=[texto(w.rstrip('.,').upper(),78,AMAR if norm(w) in FORTE else (255,255,255),None,900,8) for w in ws]; linhas=[[]]; larg=0
            for q in L:
                if larg+q.shape[1]>880 and linhas[-1]: linhas.append([]); larg=0
                linhas[-1].append(q); larg+=q.shape[1]+14
            yy=y-(len(linhas)-1)*46
            for li in linhas:
                w=sum(q.shape[1] for q in li)+14*(len(li)-1); x=W/2-w*k/2
                for q in li: cola(f,q,x+q.shape[1]*k/2,yy,k); x+=(q.shape[1]+14)*k
                yy+=92
_t={}
def placa(a,b):
    if (a,b) not in _t:
        fa,fb=fonte(50,900),fonte(41,700); w=int(max(fa.getlength(a),fb.getlength(b)))+78; assert w<=880,(a,b,w)
        im=Image.new('RGBA',(w,136),(14,14,18,255)); d=ImageDraw.Draw(im); d.rectangle([0,0,11,135],fill=AMAR+(255,)); d.text((40,40),a,font=fa,fill=AMAR+(255,),anchor='lm'); d.text((40,96),b,font=fb,fill=(255,255,255,255),anchor='lm'); _t[a,b]=np.array(im)
    return _t[a,b]
def tecnico(f,t,L,y=1544):
    for t0,t1,a,b in L:
        if t0<=t<t1: p=placa(a,b); w=max(12,int(p.shape[1]*eo(seg(t,t0,t0+.25)))); cola(f,p[:,:w],70+w/2,y)
_v={}
def clipe(n,t):   # quadro do clipe no instante t, na proporção do Reel
    if n not in _v: c=cv2.VideoCapture(f'{R}/clipes/{n}.mp4'); L=[]; 
    if n not in _v:
        while True:
            ok,q=c.read()
            if not ok: break
            L.append(q[:,:,::-1].copy())
        _v[n]=L
    L=_v[n]; return L[max(0,min(len(L)-1,int(t*24+1e-6)))]
def tela(q,z=1.,cx=.5,cy=.5,dx=0,dy=0):   # enche a tela; z = zoom em volta de (cx,cy)
    h,w=q.shape[:2]; e=max(W/w,H/h)*z; X=min(max(cx*w*e-W/2,0),w*e-W)-dx; Y=min(max(cy*h*e-H/2,0),h*e-H)-dy
    return cv2.warpAffine(q,np.float32([[e,0,-X],[0,e,-Y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def escuro(f,k): return cv2.convertScaleAbs(f,alpha=k)
