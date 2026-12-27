# Reel "dor dois dias depois": desenha qualquer quadro a partir do tempo (determinístico)
import cv2, numpy as np, json, os
from PIL import Image, ImageDraw, ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'..'); PER=os.path.join(R,'..','..','personagem-2d','originais')
W,H=1080,1920; FPS=30; CFG=json.load(open(os.path.join(R,'config.json'))); DUR=CFG['dur']; N=int(DUR*FPS); T=N/FPS
MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
RED=(161,17,24); BR=(214,30,40)
cl=lambda v,a=0.,b=1.:max(a,min(b,v)); seg=lambda t,a,b:cl((t-a)/(b-a)); sm=lambda k:k*k*(3-2*k); eo=lambda k:1-(1-k)**3
def back(k): c=1.9; return 1+(c+1)*(k-1)**3+c*(k-1)**2
def rgba(p): 
    a=cv2.imread(p,-1)
    if a.shape[2]==3: a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    return a[:,:,[2,1,0,3]].copy()
def arte(n): return rgba(os.path.join(R,'arte',n+'.png'))
def recorta(a):
    h,w=a.shape[:2]; c=a[:,:,:3].astype(int); bg=c[3,3]; m=(np.abs(c-bg).max(2)<16).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(m,connectivity=4); k=np.zeros((h,w),bool)
    for i in range(1,n):
        x,y,ww,hh,ar=s[i]
        if x==0 or y==0 or x+ww==w or y+hh==h or (ar>900 and y+hh<1340 and y>300): k|=l==i
    a[:,:,3]=np.where(k,0,255); a[:,:,3]=cv2.GaussianBlur(cv2.erode(a[:,:,3],np.ones((3,3),np.uint8)),(3,3),0); return a
def av(n): return recorta(rgba(os.path.join(PER,f'av-{n}-1024x1536.png')))
S={n:av(n) for n in('frente','triste','joinha')}
def rosto(base,img,org,cx,cy,rx,ry):   # cola só a região indicada: o resto do rosto continua o original
    b=S[base].copy(); m=np.zeros((256,256),np.float32); cv2.ellipse(m,(cx,cy),(rx,ry),0,0,360,1,-1); m=cv2.GaussianBlur(m,(9,9),0)[:,:,None]
    x,y=org; q=b[y:y+256,x:x+256,:3]; q[:]=(arte(img)[:,:,:3]*m+q*(1-m)).astype(np.uint8); return b
FALA=[S['frente'],rosto('frente','boca-o',(380,60),130,174,42,30),rosto('frente','boca-a',(380,60),130,174,44,32)]
DOR=rosto('triste','dor',(290,80),150,140,86,78)
def cola(f,s,x,y,esc=1.,ang=0.,al=1.,interp=None):   # x,y = centro
    h,w=s.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),ang,esc); M[0,2]+=x-w/2; M[1,2]+=y-h/2
    c=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]])@M.T; x0,y0=np.floor(c.min(0)).astype(int)-1; x1,y1=np.ceil(c.max(0)).astype(int)+1
    x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0 or al<=0: return
    M[0,2]-=x0; M[1,2]-=y0
    interp=interp if interp is not None else (cv2.INTER_NEAREST if esc>=2 else cv2.INTER_AREA if False else cv2.INTER_LINEAR)
    r=cv2.warpAffine(s,M,(x1-x0,y1-y0),flags=interp); a=(r[:,:,3:].astype(np.uint16)*int(al*256))>>8
    d=f[y0:y1,x0:x1]; d[:]=((r[:,:,:3]*a+d*(255-a))//255).astype(np.uint8)
def up(p): return cv2.resize(p,(W,H),interpolation=cv2.INTER_NEAREST)
def fundo(n): return arte(n)[:480,1:271,:3].copy()
BE,BG=fundo('fundo-escada'),fundo('fundo-academia')
YY,XX=np.mgrid[0:480,0:270].astype(np.float32)
def luz(p,cx,cy,rx,ry,cor,k):
    g=np.clip(1-((XX-cx)/rx)**2-((YY-cy)/ry)**2,0,1); g=np.floor(g*7)/7; return np.clip(p+g[:,:,None]*np.array(cor)*k,0,255).astype(np.uint8)
BE=luz(BE,135,270,130,190,(190,170,165),.42); BG=luz(BG,135,250,130,210,(180,180,195),.42)
# ---------- texto
_c={}
def fonte(t,p=900): 
    f=ImageFont.truetype(MONT,t); f.set_variation_by_axes([p]); return f
def texto(s,tam,cor=(255,255,255),caixa=None,peso=900,borda=9):
    k=(s,tam,cor,caixa,peso,borda)
    if k not in _c:
        f=fonte(tam,peso); b=f.getbbox(s,stroke_width=borda); px,py=(26,14) if caixa else (4,4); asc=f.getbbox('ÁÇ',stroke_width=borda); w,h=b[2]-b[0]+2*px,asc[3]-asc[1]+2*py; b=(b[0],asc[1])
        im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
        if caixa: d.rectangle([0,0,w-1,h-1],fill=caixa+(255,))
        d.text((px-b[0],py-b[1]),s,font=f,fill=cor+(255,),stroke_width=0 if caixa else borda,stroke_fill=(8,8,10,255)); _c[k]=np.array(im)
    return _c[k]
# ---------- legenda (tempo de cada palavra vem da gravação)
PAL=json.load(open(os.path.join(R,'audio','palavras.json')))
FORTE=CFG['forte'].split()
import re
LEG=[];i=0
G=[]
for j,w in enumerate(PAL):          # até 3 palavras por vez, quebrando na pontuação
    G.append(w); fim=w['text'][-1] in '.,:!?…'; curta=len(w['text'])<3 and not fim
    if fim or j==len(PAL)-1 or (not curta and (len(G)>=3 or sum(len(q['text']) for q in G)>=11)): LEG.append([G[0]['start'],0,[q['text'] for q in G]]); G=[]
for a,b in zip(LEG,LEG[1:]): a[1]=b[0]
LEG[-1][1]=T; LEG[0][0]=0
AMAR=(255,222,110)
def legenda(f,t,y=330):
    """legenda limpa: branca, com a palavra-chave em amarelo"""
    for a,b,ws in LEG:
        if a<=t<b:
            k=.90+.10*eo(seg(t,a,a+.10)); L=[texto(w.rstrip('.,').upper(),78,AMAR if re.sub(r'[.,:!?…]','',w).lower() in FORTE else (255,255,255),None,900,8) for w in ws]
            linhas=[[]]; larg=0
            for q in L:
                if larg+q.shape[1]>880 and linhas[-1]: linhas.append([]); larg=0
                linhas[-1].append(q); larg+=q.shape[1]+14
            yy=y-(len(linhas)-1)*46
            for li in linhas:
                w=sum(q.shape[1] for q in li)+14*(len(li)-1); x=W/2-w*k/2
                for q in li: cola(f,q,x+q.shape[1]*k/2,yy,k); x+=(q.shape[1]+14)*k
                yy+=92
            return
def rotulo(f,s,x,y,t,a,b,tam=50,cor=(255,255,255),caixa=(20,20,26)):
    if a<=t<b: cola(f,texto(s,tam,cor,caixa,800),x,y,back(seg(t,a,a+.2))*1.)
# ---------- tempo de cada palavra
_n=lambda x:re.sub(r'[.,:!?…]','',x).lower()
def tw(p,k=1,fim=False):
    L=[w for w in PAL if _n(w['text'])==p]; return L[k-1]['end' if fim else 'start']
def cola2(d,s,x,y):
    h,w=s.shape[:2]; x0,y0=x-w//2,y-h//2; a,b=max(0,-x0),max(0,-y0); s=s[b:b+d.shape[0]-max(0,y0),a:a+d.shape[1]-max(0,x0)]; x0,y0=max(0,x0),max(0,y0)
    h,w=s.shape[:2]; al=s[:,:,3:]/255.; q=d[y0:y0+h,x0:x0+w]; q[:]=(s[:,:,:3]*al+q*(1-al)).astype(np.uint8)
def boca(t):
    for w in PAL:
        if w['start']<=t<w['end']: return [1,2,1,0][int((t-w['start'])*11)%4]
    return 0
def mist(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def camera(t,K):
    for (t0,a),(t1,b) in zip(K,K[1:]):
        if t<t1: return mist(a,b,sm(seg(t,t0,t1)))
    return K[-1][1]

def figura(f,s,x,y,e): cola(f,s,x,y,e)
def academia(k=.55): return (up(BG)*k).astype(np.uint8)
def diferente(f,a,b,y,t,t0,t1):
    """A ≠ B, em texto grande"""
    if t>=t0: cola(f,texto(a,92),540,y,back(seg(t,t0,t0+.2)))
    if t>=t1:
        c=np.zeros((130,170,4),np.uint8); 
        for g,cor in((30,(8,8,10,255)),(18,BR+(255,))):
            for yy in(45,85): cv2.line(c,(28,yy),(142,yy),cor,g)
            cv2.line(c,(110,14),(60,116),cor,g)
        cola(f,c,540,y+130,back(seg(t,t1,t1+.2))); cola(f,texto(b,92),540,y+260,back(seg(t,t1+.06,t1+.26)))
def xis(f,x,y,t,t0,g=230):
    if t<t0: return
    c=np.zeros((2*g+60,2*g+60,4),np.uint8); k=seg(t,t0,t0+.22); o=30
    for esp,cor in((58,(8,8,10,255)),(38,BR+(255,))):
        e=min(1,k*2); cv2.line(c,(o,o),(int(o+2*g*e),int(o+2*g*e)),cor,esp)
        if k>.5: e=k*2-1; cv2.line(c,(o+2*g,o),(int(o+2*g-2*g*e),int(o+2*g*e)),cor,esp)
    cola(f,c,x,y)

norm=lambda x:re.sub(r'[.,:!?…]','',x).lower()
def dep(p,t0): return next(w['start'] for w in PAL if norm(w['text'])==p and w['start']>t0)   # 1ª vez da palavra depois de t0

# ---------- faixa técnica: a voz explica simples, a tela dá o nome técnico (termo + poucas palavras)
_t={}
def placa(a,b):
    if (a,b) not in _t:
        fa,fb=fonte(50,900),fonte(41,700); la,lb=fa.getlength(a),fb.getlength(b); w=int(max(la,lb))+78; assert w<=880,(a,b,w)
        im=Image.new('RGBA',(w,136),(14,14,18,255)); d=ImageDraw.Draw(im); d.rectangle([0,0,11,135],fill=AMAR+(255,)); d.text((40,40),a,font=fa,fill=AMAR+(255,),anchor='lm'); d.text((40,96),b,font=fb,fill=(255,255,255,255),anchor='lm'); _t[a,b]=np.array(im)
    return _t[a,b]
def tecnico(f,t,L,y=1544):
    for t0,t1,a,b in L:
        if t0<=t<t1:
            p=placa(a,b); k=eo(seg(t,t0,t0+.25)); w=max(12,int(p.shape[1]*k)); cola(f,p[:,:w].copy(),70+w/2,y,1)
def encolhe(f,k,cy): return cv2.warpAffine(f,np.float32([[k,0,540*(1-k)],[0,k,cy*(1-k)]]),(W,H),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
