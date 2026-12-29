# Troca o quadril e as pernas nos clipes já gerados: tira o calção bufante e põe o da arte corrigida, sem mexer em braço, mão e barra
import cv2,numpy as np
A='/home/claude/criacao-de-videos/andre-varela/reels/2026-12-29-parou-de-treinar/'
N=cv2.imread(A+'arte/corpo-normal.jpg'); O=cv2.imread(A+'arte/treinado.jpg'); H,W=2048,1152; DX,DY=-22,-40
Y,X=np.mgrid[0:H,0:W]
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def corpo(I,x0,x1,y0):   # máscara de calção + pernas + tênis
    b,g,r=[I[:,:,k].astype(int) for k in range(3)]; z=(X>x0)&(X<x1)&(Y>y0)&(Y<1975)
    m=(((b-r>5)&(b>38))|((r-b>28)&(r>95))|((r>125)&(g>120)))&z; m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,el(9)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,el(4))
    n,l,s,_=cv2.connectedComponentsWithStats(m); o=np.zeros_like(m)
    for i in range(1,n):
        if s[i,4]>6000: o|=(l==i).astype(np.uint8)
    c,_=cv2.findContours(o,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(o,c,-1,1,-1); vao=(X>575)&(X<610)&(Y>1330)
    return o
mn=corpo(N,280,925,856); mn[(X>835)&(Y<1500)]=0; mn[(X<386)&(Y<1500)]=0
mn[(X>585)&(X<612)&(Y>1130)&(Y<1300)&(N.astype(int).sum(2)>250)]=0
mo=corpo(O,240,960,826); b,g,r=[O[:,:,k].astype(int) for k in range(3)]; mao=cv2.morphologyEx(((X>870)&(Y<1210)&(r-b>25)).astype(np.uint8),cv2.MORPH_OPEN,el(4))
mo=cv2.morphologyEx(mo,cv2.MORPH_CLOSE,el(70))*((Y>826)&(Y<1275))|mo; mo[(Y<960)&(np.abs(X-590)>np.interp(Y,(826,850,900,960),(182,215,275,325)))]=0
cal=(mo*(Y<1290)).astype(np.uint8)              # calção bufante, inteiro
mb=cv2.dilate(mn,el(14)); B=cv2.inpaint(cv2.resize(N,(W//2,H//2)),cv2.resize(mb,(W//2,H//2),interpolation=cv2.INTER_NEAREST),7,cv2.INPAINT_TELEA); B=np.where(cv2.dilate(mb,el(4))[:,:,None]>0,cv2.resize(B,(W,H),interpolation=cv2.INTER_CUBIC),N)   # chão e academia sem ele
RO=cv2.imread(A+'arte/rosca.jpg')              # fundo limpo onde ficava a mão da arte corrigida
bb,gg,rr=[N[:,:,k].astype(int) for k in range(3)]; mh=((X>840)&(X<1040)&(Y>800)&(Y<1225)&(rr-bb>24)&(rr>85)).astype(np.uint8); mh=cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(mh,cv2.MORPH_CLOSE,el(8)),cv2.MORPH_OPEN,el(3)),el(12))
C_=B.copy(); C_[Y>1040]=np.where(((mh>0)&(X>945))[:,:,None],RO,C_)[Y>1040]; r2=mh*(~((X>945)&(Y>1040))).astype(np.uint8); C_=cv2.inpaint(C_,r2,9,cv2.INPAINT_TELEA); g_=np.random.default_rng(1).normal(0,7,(H//3+1,W//3+1)).astype(np.float32); C_=np.where(r2[:,:,None]>0,np.clip(C_+cv2.resize(g_,(W,H),interpolation=cv2.INTER_NEAREST)[:,:,None],0,255),C_).astype(np.uint8)
mx=np.where(X<600,np.abs(550-X),1151-np.abs(1151-np.abs(1850-X))); esp=cv2.remap(N,mx.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)*.72   # chão espelhado, com a sombra do pé
p_=cv2.GaussianBlur((cv2.dilate(mn,el(16))*((Y>1840)&(Y<2010))).astype(np.float32),(0,0),6)[:,:,None]; B=np.clip(C_*(1-p_)+esp*p_,0,255).astype(np.uint8)
desl=lambda I:cv2.warpAffine(I,np.float32([[1,0,DX],[0,1,DY]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
N2=desl(N); m2=cv2.GaussianBlur(desl(cv2.dilate(mn,el(3))).astype(np.float32),(0,0),1.1)
tira=cv2.dilate(mo,el(11)); tira[Y<826]=0; tira=np.maximum(tira,((Y>1290)&(X>190)&(X<990)&(Y<1990)).astype(np.uint8)); tira=cv2.GaussianBlur(tira.astype(np.float32),(0,0),4)
def frente(F):   # o que passa na frente do calção: pele, regata e barra
    b,g,r=[F[:,:,k].astype(int) for k in range(3)]; z=Y<1262
    pele=((r-b>26)&(r>92)); verde=((g-b>14)&(g>=r)&(Y<905)); ferro=(F.min(2)>112)&(Y<1130); preto=((X<205)|(X>985))
    m=((pele|verde|ferro)&z).astype(np.uint8); m[(np.abs(X-592)<44)&(Y>842)&(Y<965)&~verde&~pele]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,el(5)); n,l,s,_=cv2.connectedComponentsWithStats(m); k=np.zeros(n,np.uint8); k[1:]=s[1:,4]>900; m=k[l]
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(m,[q for q in c if cv2.contourArea(q)<60000],-1,1,-1)
    return cv2.GaussianBlur(cv2.dilate(m,el(4)).astype(np.float32),(0,0),1.2)
def novo(F):
    f=F.astype(np.float32); p=frente(F)[:,:,None]; t=tira[:,:,None]; q=f*(1-t)+B*t; m=m2[:,:,None]; q=q*(1-m)+N2*m; z=np.maximum(t,m)*p   # volta a frente só onde mexemos
    return np.clip(q*(1-z)+f*z,0,255).astype(np.uint8)
def clip(n):   # o clipe é a arte sem 16 px em cima e embaixo
    v=cv2.VideoCapture(A+f'clipes/{n}.mp4'); L=[]
    while 1:
        k,f=v.read()
        if not k: return L
        g=np.zeros((H,W,3),np.uint8); g[16:2032]=cv2.resize(f,(W,2016),interpolation=cv2.INTER_CUBIC); g[:16]=g[16]; g[2032:]=g[2031]; L.append(g)
PN=cv2.imread(A+'arte/praia-corpo-normal.jpg'); ml=np.zeros((H,W),np.uint8); q=(X>770)&(X<850)&(Y>1080)&(Y<1165)&(PN.min(2)>105)&(np.abs(PN[:,:,2].astype(int)-PN[:,:,0])<40); ml[q]=1; ml=cv2.dilate(ml,el(6)); PN=cv2.inpaint(PN,ml,5,cv2.INPAINT_TELEA)
ln=np.where((X>395)&(X<745),848,884); kp=np.clip((Y-ln)/14,0,1).astype(np.float32); kp=cv2.GaussianBlur(kp,(0,0),2)[:,:,None]
praia=lambda F:np.clip(F*(1-kp)+PN*kp,0,255).astype(np.uint8)
if __name__=='__main__':
    import sys
    if 'tudo' not in sys.argv:
        P=clip('praia'); I=[novo(O),novo(clip('cutuca')[22]),novo(clip('cutuca')[95]),novo(clip('rosca')[3])]+[praia(P[i]) for i in(0,20,34,60)]
        cv2.imwrite('m.png',np.vstack([np.hstack([cv2.resize(x,(480,853)) for x in I[a:a+4]]) for a in(0,4)]))
        for y in(1290,1400,1480,1600,1700):
            z=np.where(m2[y]>.5)[0]; e=z[z<595]; d=z[z>595]; print(y,e.min(),e.max(),d.min(),d.max())
    else:
        import subprocess,os
        cv2.imwrite(A+'arte/treinado-v2.jpg',novo(O),[1,95]); cv2.imwrite(A+'arte/parado-v2.jpg',novo(cv2.imread(A+'arte/parado.jpg')),[1,95]); cv2.imwrite(A+'arte/praia-v2.jpg',PN,[1,95])
        for n in('murcha','cutuca','rosca','praia'):
            p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1890','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',A+f'clipes/{n}-v2.mp4'],stdin=subprocess.PIPE)
            for f in clip(n): p.stdin.write(cv2.resize((praia if n=='praia' else novo)(f)[16:2032],(1080,1890),interpolation=cv2.INTER_AREA).tobytes())
            p.stdin.close(); assert p.wait()==0
