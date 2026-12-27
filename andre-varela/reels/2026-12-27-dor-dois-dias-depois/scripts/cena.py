# Reel "dor dois dias depois": desenha qualquer quadro a partir do tempo (determinístico)
import cv2, numpy as np, json, os
from PIL import Image, ImageDraw, ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'..'); PER=os.path.join(R,'..','..','personagem-2d','originais')
W,H=1080,1920; FPS=30; N=1223; T=N/FPS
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
ANI={n:[arte(f'{n}{i}') for i in range(9)] for n in('dorme','grita','acido')}
def anim(n,t,fps=9): q=[0,1,2,3,4,5,6,7,8]; return ANI[n][q[int(t*fps)%9]]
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
FORTE='perna segunda quarta lado ácido lático hora dentro peso segura estica fibras machucados pequenos quase horas nervos sensíveis dias pior dói semana passa repete dor nota treino manda'.split()
import re
LEG=[];i=0
G=[]
for j,w in enumerate(PAL):          # até 3 palavras por vez, quebrando na pontuação
    G.append(w); fim=w['text'][-1] in '.,:!?…'; curta=len(w['text'])<3 and not fim
    if fim or j==len(PAL)-1 or (not curta and (len(G)>=3 or sum(len(q['text']) for q in G)>=11)): LEG.append([G[0]['start'],0,[q['text'] for q in G]]); G=[]
for a,b in zip(LEG,LEG[1:]): a[1]=b[0]
LEG[-1][1]=T
def legenda(f,t,y=345):
    for a,b,ws in LEG:
        if a<=t<b:
            k=back(seg(t,a,a+.12))*.25+.75; L=[]
            for w in ws:
                l=re.sub(r'[.,:!?…]','',w).lower(); fo=l in FORTE
                L.append(texto(w.rstrip('.,').upper() if w!='quem...' else 'QUEM...',84,caixa=RED if fo else None))
            linhas=[[]]; larg=0
            for s in L:
                if larg+s.shape[1]>900 and linhas[-1]: linhas.append([]); larg=0
                linhas[-1].append(s); larg+=s.shape[1]+18
            yy=y-(len(linhas)-1)*56
            for li in linhas:
                w=sum(s.shape[1] for s in li)+18*(len(li)-1); x=W/2-w*k/2
                for s in li: cola(f,s,x+s.shape[1]*k/2,yy,k); x+=(s.shape[1]+18)*k
                yy+=112
            return
def rotulo(f,s,x,y,t,a,b,tam=50,cor=(255,255,255),caixa=(20,20,26)):
    if a<=t<b: cola(f,texto(s,tam,cor,caixa,800),x,y,back(seg(t,a,a+.2))*1.)
# ---------- cenas
_g=np.zeros((420,520,4),np.uint8); _g[:]=(255,40,30,0); _m=np.zeros((420,520),np.float32); cv2.ellipse(_m,(175,210),(62,120),6,0,360,1,-1); cv2.ellipse(_m,(345,210),(62,120),-6,0,360,1,-1); _g[:,:,3]=(cv2.GaussianBlur(_m,(0,0),30)*210).astype(np.uint8); BRILHO=_g
PASSO=1.02; DX,DY=52,34      # tamanho do degrau em pixels grandes
def escada(t,chip=None):
    u=t/PASSO+.72; n=np.floor(u); k=u-n
    e=sm(seg(k,.30,.72)); salto=np.sin(np.pi*seg(k,.30,.72))*13; bate=np.exp(-seg(k,.72,1)*5)*(k>=.72)+np.exp(-(k+.28)*4)*(k<.30)
    p=BE.copy(); cam=e; bx,by=135,402           # pé do boneco fixo na tela; a escada anda
    for j in range(-5,7):
        x0=int(round(bx-DX/2+(j-cam)*DX)); y0=int(round(by+(j-cam)*DY)); x1=x0+DX
        a,b=max(0,x0),min(270,x1)
        if a<b and y0<480:
            y=max(0,y0); p[y:,a:b]=(46,46,54); p[y:min(480,y0+3),a:b]=(176,178,188); p[y0+3:min(480,y0+6),a:b]=(96,98,108)
            if 0<=x0<270: p[y:,x0:min(270,x0+2)]=(24,24,30)
            for q in range(y0+12,480,9): p[q:q+1,a:b]=(38,38,45)
    f=up(p); trem=np.sin(t*47)*7*bate; ox,oy=(np.sin(t*90)*9*bate*(k>=.72 or k<.1),abs(np.sin(t*70))*8*bate)
    esc=.735; sq=DOR if bate>.12 or k<.30 else S['triste']
    cola(f,sq,540+trem+30,by*4-768*esc+22-salto*4+oy,esc,-4*np.sin(np.pi*seg(k,.3,.72))+trem*.35)
    if bate>.1:
        a=bate; ov=f.astype(np.uint8); 
        cola(f,BRILHO,540+trem,by*4-768*esc+22+175,1.15+.12*np.sin(t*30),0,a*.85)
    ai=(k-.72)/.28 if k>=.72 else (k+.28)/.28
    if 0<=ai<1.9: cola(f,texto('AI!',120,(255,255,255),BR),850,820-30*eo(cl(ai)),back(cl(ai*3)),9,1-seg(ai,1.4,1.9))
    return cv2.warpAffine(f,np.float32([[1,0,ox],[0,1,oy]]),(W,H),borderMode=cv2.BORDER_REPLICATE) if bate>.05 else f
def chip(f,s,x,y,t,a):
    k=back(seg(t,a,a+.2))
    if t<a: return
    c=np.zeros((210,230,4),np.uint8); c[:]=(236,236,240,255); c[:62]=RED+(255,); c[:5]=c[-5:]=c[:,:5]=c[:,-5:]=(12,12,16,255)
    tx=texto(s,78,(16,16,20),(236,236,240)); q=c[:,:,:3].copy(); cola2(q,tx,115,136); c[:,:,:3]=q; cola(f,c,x,y,k,-5)
def cola2(d,s,x,y):
    h,w=s.shape[:2]; x0,y0=x-w//2,y-h//2; a,b=max(0,-x0),max(0,-y0); s=s[b:b+d.shape[0]-max(0,y0),a:a+d.shape[1]-max(0,x0)]; x0,y0=max(0,x0),max(0,y0)
    h,w=s.shape[:2]; al=s[:,:,3:]/255.; q=d[y0:y0+h,x0:x0+w]; q[:]=(s[:,:,:3]*al+q*(1-al)).astype(np.uint8)
def acido(t):
    g=np.zeros((480,270,3),np.uint8); g[:]=(20,24,22); g[(YY+XX+t*22).astype(int)%40<20]=(24,30,26); g=luz(g,135,250,130,170,(120,190,60),.32)
    f=up(g); k=back(seg(t,3.97,4.25)); s=seg(t,6.2,7.75); x=540+900*s**1.6; e=5.2*k*(1-.45*s); y=1080-abs(np.sin(s*20))*46*(s>0)
    cola(f,anim('acido',t),x,y,e,-8*np.sin(s*20)*(s>0))
    if t>=5.42: rotulo(f,'NÃO FUI EU!',540,700,t,5.42,6.9,64,(16,16,20),(214,240,120))
    if t>=5.84:                     # relógio de 1 hora
        kk=back(seg(t,5.84,6.05)); c=np.zeros((260,260,4),np.uint8); cv2.circle(c,(130,130),122,(12,12,16,255),-1); cv2.circle(c,(130,130),108,(236,236,240,255),-1)
        a=360*sm(seg(t,6.0,7.7)); cv2.ellipse(c,(130,130),(96,96),-90,0,a,BR+(255,),-1); cv2.line(c,(130,130),(int(130+84*np.sin(np.radians(a))),int(130-84*np.cos(np.radians(a)))),(12,12,16,255),12); cola(f,c,540,1470-0,kk*.9)
    return f
def mergulho(t):
    k=seg(t,8.9,9.95); z=1+ (k**3)*13; fala=boca(t); f=up(BG); esc=.86
    cola(f,FALA[fala],540,560+768*esc,esc)
    alvo=(540+(395-512)*esc,560+940*esc)
    if t>8.45:
        a=seg(t,8.45,8.75); r=int(150-60*eo(a)); al=min(1,a*2)
        c=np.zeros((340,340,4),np.uint8); cv2.circle(c,(170,170),r,(255,255,255,255),9); cv2.circle(c,(170,170),r-16,BR+(255,),7)
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)): cv2.line(c,(170+dx*(r-26),170+dy*(r-26)),(170+dx*(r+16),170+dy*(r+16)),(255,255,255,255),9)
        cola(f,c,*alvo,1,30*a,al)
    if k>0:
        M=np.float32([[z,0,540-alvo[0]*z+(alvo[0]-540)*(1-k)],[0,z,960-alvo[1]*z+(alvo[1]-960)*(1-k)]]); f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
        if k>.45:
            r=int(1250*((k-.45)/.55)**1.5); m=np.zeros((480,270),np.uint8); cv2.circle(m,(135,240),r//4,1,-1); m=up(m)[:,:,None]; f=np.where(m,musculo(t),f)
            cv2.circle(f,(540,960),r,(255,170,150),10)
    return f
def boca(t):
    for w in PAL:
        if w['start']<=t<w['end']: return [1,2,1,0][int((t-w['start'])*11)%4]
    return 0
def carne(t):
    g=np.zeros((480,270,3),np.float32); g[:]=(58,14,22); n=np.sin(XX*.022+YY*.013+t*.7)+np.sin(YY*.03-XX*.012-t*.5); g+=n[:,:,None]*np.array((9,2,4)); return np.clip(np.floor(g/6)*6,0,255).astype(np.uint8)
def musculo(t):        # o músculo segura o peso enquanto estica
    p=carne(t); d=sm(seg(t,10.5,14.2)); topo,L=144,150+92*d; cx=135+ (np.sin(t*60)*1.0 if 12.2<t<14.4 else 0)
    v=(YY-topo)/L; lar=(56-15*d)*np.clip(np.sin(np.pi*np.clip(v,0,1)),0,1)**.8+8; u=(XX-cx)/lar; m=(np.abs(u)<1)&(v>=0)&(v<=1)
    q=u*3.5+3.5; i=np.floor(q); fr=q-i; per=7+5*d; tom=.60+.40*np.sin(np.pi*fr); st=((YY-topo)/(per*.62))%1
    c=np.stack([206*tom,52*tom,58*tom],2); c[st<.3]*=.90; c[(fr<.07)]=(84,14,24); br=(fr>.28)&(fr<.40); c[br]=np.minimum(255,c[br]*1.16)
    ten=(v<.10)|(v>.90); c[ten]=np.stack([226*tom,220*tom,206*tom],2)[ten]; p[m]=np.clip(c,0,255)[m]; bor=m&~cv2.erode(m.astype(np.uint8),np.ones((3,3))).astype(bool); p[bor]=(40,8,14)
    p[topo-16:topo+3,60:210]=(228,220,198); p[topo-16:topo-13,60:210]=(250,246,232); p[topo:topo+3,60:210]=(168,156,132); p[topo-17,60:210]=p[topo+3,60:210]=(30,20,20)
    yb=int(topo+L)
    cv2.rectangle(p,(28,yb+6),(242,yb+11),(190,192,202),-1); cv2.rectangle(p,(28,yb+10),(242,yb+11),(110,112,122),-1); cv2.rectangle(p,(131,yb-3),(139,yb+8),(150,152,160),-1)
    for x,r in((36,30),(46,38),(224,38),(234,30)):
        cv2.rectangle(p,(x-5,yb+8-r),(x+5,yb+8+r),(14,14,18),-1); cv2.rectangle(p,(x-3,yb+10-r),(x+3,yb+6+r),(48,48,56),-1); cv2.rectangle(p,(x-3,yb+8-r//2),(x+3,yb+10-r//2),RED,-1)
    f=up(p)
    def seta(x,y,dy,cor,a,b):
        if a<=t<b:
            z=np.sin(t*14)*12; c=np.zeros((200,130,4),np.uint8); pts=np.array([[65,8],[122,84],[86,84],[86,192],[44,192],[44,84],[8,84]]); 
            cv2.fillPoly(c,[pts],cor+(255,)); cv2.polylines(c,[pts],True,(10,10,14,255),9); cola(f,c,x,y+dy*z,back(seg(t,a,a+.2)),0 if dy<0 else 180)
    seta(170,860,-1,(240,240,244),12.25,14.6); seta(910,860,-1,(240,240,244),12.25,14.6); 
    seta(170,1130,1,BR,13.04,14.6); seta(910,1130,1,BR,13.04,14.6); 
    return f
FER=[(84,5,17.2),(182,7,17.45),(112,9,17.7)]
def fibras(t,reparo=0.):
    p=carne(t); est=1+.10*np.sin(t*5)*(t<17.2)+.12*seg(t,14.6,17.2); alt=36; o=YY+3*np.sin(XX*.02+t*.8); i=np.floor((o+8)/alt); fr=((o+8)/alt)%1
    x=(XX-135)/est; tom=.44+.50*np.sin(np.pi*fr); st=((x+t*3)/13+(i%2)*.5+i*.13)%1; c=np.stack([208*tom,60*tom+6*(i%3),66*tom],2); c[st<.24]*=.80; hi=(fr>.26)&(fr<.36); c[hi]*=1.12
    gap=(fr<.10)|(fr>.93); 
    nu=(((x+i*47)%96-20)/8)**2+((fr-.80)/.09)**2<1; c[nu]=(96,44,120)
    for fx,fi,ta in FER:
        a=eo(seg(t,ta,ta+.35))*(1-reparo)
        if a>0:
            w=(5+2.5*np.sin(np.floor(fr*9)*2.3+fi))*a; dx=np.abs(XX-fx-14*(fr-.5)-4*np.sin(np.floor(fr*7)*3.1+fi*2)); h=(i==fi)&(dx<w); gap|=h; b=(i==fi)&(dx<w+3)&~h; c[b]=(255,176,150)
    m=~gap; p[m]=np.clip(c,0,255)[m]; return p
_h=np.hypot(*(np.mgrid[0:400,0:400]-200.)); HALO=(np.clip(1-_h/198,0,1)**1.1*190).astype(np.uint8)
def nervo(t):
    ac=t>=25.67; m=seg(t,21.9,25.6); rep=0
    p=fibras(t); f=up(p)
    if t>=17.2:
        for fx,fi,ta in FER:
            if ta<=t<ta+.5:
                s=seg(t,ta,ta+.5)
                for q in range(10): a=q*.628+fi; r=20+150*eo(s); cv2.rectangle(f,(int(fx*4+r*np.cos(a))-7,int((fi*36+10)*4+r*np.sin(a))-7),(int(fx*4+r*np.cos(a))+7,int((fi*36+10)*4+r*np.sin(a))+7),(255,232,170),-1)
    if t>=18.94:
        e=back(seg(t,18.94,19.25))*4.6; tr=(np.sin(t*70)*10 if ac else np.sin(t*40)*7*max(0,m-.45)); x,y=540+tr,1130
        f[:]=(f*.62).astype(np.uint8); 
        halo=np.zeros((400,400,4),np.uint8); halo[:,:,:3]=(230,40,30) if ac else (250,200,90); halo[:,:,3]=HALO; cola(f,halo,x-60,y-60,1.35+.08*np.sin(t*(20 if ac else 3)))
        if t>=21.7:                                    # substâncias saindo das fibras até o nervo
            for q in range(26):
                a=((t-21.9)*.55+q/26)%1
                if t-21.9<q/26*1.4: continue
                sx=[80,1000][q%2]; sy=520+ (q*211)%1000; k=sm(a); xx=sx+(x-60-sx)*k; yy=sy+(y-60-sy)*k+30*np.sin(a*9+q); r=int(17*(1-.5*a)); cv2.circle(f,(int(xx),int(yy)),r+5,(30,8,40),-1); cv2.circle(f,(int(xx),int(yy)),r,(196,110,240),-1); cv2.circle(f,(int(xx-r*.3),int(yy-r*.3)),max(2,r//3),(240,210,255),-1)
        sp=anim('grita',t,14) if ac else anim('dorme',t,7)
        if not ac and m>0:                              # vai esquentando
            sp=sp.copy(); k=m*.75; sp[:,:,:3]=np.clip(sp[:,:,:3]*np.array([1,1-.55*k,1-.5*k]),0,255).astype(np.uint8)
        cola(f,sp,x,y,e*(1+.08*np.sin(t*22)*ac))
        if t<21.9:
            for q in range(3): a=((t-19)*.55+q/3)%1; cola(f,texto('Z',60+q*18),700+90*a,900-230*a,1,12*np.sin(t*3+q),min(1,3*a)*(1-a))
        rotulo(f,'NERVO',300,1420,t,19.52,21.6,52)
        if 21.9<=t<26.9:
            h=['+6 HORAS','+12 HORAS','+24 HORAS'][min(2,int((t-21.9)/1.5))]; j=21.9+min(2,int((t-21.9)/1.5))*1.5; cola(f,texto(h,58,(16,16,20),(236,236,240)),540,590,back(seg(t,j,j+.18)))
        if ac and t<25.85: f[:]=(f*.4+np.array([255,90,70])*.6).astype(np.uint8)
    return f
_dd=np.linspace(0,7,281); _q=np.interp(np.linspace(-2,9,441),[-2,0,.4,1,1.6,2,2.6,3.2,4,5,6,7,9],[0,.0,.05,.42,.88,1.04,.97,.70,.40,.17,.05,.0,0]); _k=np.exp(-np.linspace(-2.5,2.5,41)**2); _cv=np.convolve(_q,_k/_k.sum(),'same')[80:361]
def curva(d,alt=1.): # forma ilustrativa: sobe no 1º dia, pico entre 1 e 3, some perto do 7º
    return alt*np.interp(d,_dd,_cv)
def grafico(t):
    g=np.zeros((480,270,3),np.uint8); g[:]=(22,22,28); g[::16]=(30,30,37); g[:,::16]=(30,30,37); f=up(g)
    X=lambda d:150+d*112; Y=lambda v:1290-v*560
    fx=seg(t,27.45,28.0); 
    if fx>0: f[690:1290,int(X(1)):int(X(1)+(X(3)-X(1))*eo(fx))]=(74,18,26)
    cv2.line(f,(150,1294),(950,1294),(200,202,212),8); cv2.line(f,(150,690),(150,1294),(200,202,212),8)
    for d in range(1,8): cola(f,texto(str(d),50,(236,236,240) if d>3 else (255,255,255),None,800,5),X(d),1345)
    cola(f,texto('DIAS DEPOIS DO TREINO (DESENHO ILUSTRATIVO)',30,(200,202,212),None,700,4),550,1415); cola(f,texto('DOR',42,(255,255,255),RED,800),225,650)
    D=float(np.interp(t,[26.88,27.45,29.2,29.9,31.18,33.0],[0,.5,2,2.1,2.1,7])); ds=np.linspace(0,D,200); pts=np.array([[X(d),Y(curva(d))] for d in ds],int); cv2.polylines(f,[pts],False,(255,255,255),20); cv2.polylines(f,[pts],False,BR,12)
    if t>=33.6:
        D2=7*sm(seg(t,33.87,35.7)); pts=np.array([[X(d),Y(curva(d,.42))] for d in np.linspace(0,D2,200)],int)
        for a in range(0,199,8): cv2.polylines(f,[pts[a:a+5]],False,(214,218,230),12)
        rotulo(f,'PRÓXIMA VEZ',700,935,t,34.6,36.1,48,(16,16,20),(214,218,230))
        nx,ny=X(D2),Y(curva(D2,.42))
    else: nx,ny=X(D),Y(curva(D))
    v=curva(D) if t<33.6 else .2; sp=anim('grita',t,14) if v>.5 else anim('dorme',t,7)
    cola(f,sp,min(930,nx+30),ny-110+(np.sin(t*60)*8 if v>.5 else 0),2.2)
    rotulo(f,'O PICO',X(2),1235,t,28.0,33.4,46)
    return f
def nota(t):
    f=up(BG); joia=t>=38.15; sp=S['joinha'] if joia else FALA[boca(t)]; e=.86*(1+.03*np.sin(np.pi*seg(t,38.15,38.4))); cola(f,sp,385,640+768*.86,e)
    k=back(seg(t,36.75,37.0))
    if k>0 and t>=36.75:
        c=np.zeros((470,430,4),np.uint8); c[:]=(240,238,228,255); c[:86]=(40,40,50,255); c[:7]=c[-7:]=c[:,:7]=c[:,-7:]=(12,12,16,255); q=c[:,:,:3].copy()
        for yy in range(130,440,52): q[yy:yy+3,24:-24]=(198,204,214)
        cola2(q,texto('BOLETIM',50,(255,255,255),(40,40,50),800),215,44); cola2(q,texto('DOR',96,(24,24,30),(240,238,228)),215,190); cola2(q,texto('10',120,BR,(240,238,228)),215,340); c[:,:,:3]=q
        if t>=37.14: 
            s=seg(t,37.14,37.4); 
            cv2.line(c,(60,120),(int(60+310*min(1,s*2)),int(120+300*min(1,s*2))),BR+(255,),30)
            if s>.5: cv2.line(c,(370,120),(int(370-310*(s*2-1)),int(120+300*(s*2-1))),BR+(255,),30)
        cola(f,c,800,860,k,6)
    cola(f,texto('Fontes: Mizumura e Taguchi, 2016 · Damas et al., 2018',30,(236,236,240),(14,14,18),600),540,1530)
    return f
CORTES=[3.95,8.0,9.95,14.6,26.86,29.9,31.18,36.05,38.8]
def quadro(n):
    t=n/FPS
    if t<3.95: f=escada(t)
    elif t<8.0: f=acido(t)
    elif t<9.95: f=mergulho(t)
    elif t<14.6: f=musculo(t)
    elif t<26.86: f=nervo(t)
    elif t<29.9: f=grafico(t)
    elif t<31.18: f=escada(t-29.9)
    elif t<36.05: f=grafico(t)
    elif t<38.8: f=nota(t)
    else: f=escada(t-T)
    if t<3.95:
        if t<1.95: chip(f,'SEG',225,720,t,.88)
        else: chip(f,'QUA',225,720,t,1.95)
    for c in CORTES:
        if 0<=t-c<.07 and c not in(9.95,): f=(f*.55+np.array([255,255,255])*.45).astype(np.uint8)
    legenda(f,t); return f
