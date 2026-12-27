# Articula as pernas do desenho original (quadril, joelho, tornozelo). Nada é redesenhado: os pixels só mudam de lugar.
import numpy as np
P0=np.array([488.,900.]); HIP={0:np.array([405.,900.]),1:np.array([575.,900.])}; KNEE={0:np.array([400.,1104.]),1:np.array([570.,1104.])}; ANK={0:np.array([395.,1385.]),1:np.array([555.,1385.])}
MX,MT=420,60; CW,CH=1024+2*MX,1536+420     # margem da tela do boneco
ss=lambda v,a,b:(lambda k:k*k*(3-2*k))(np.clip((v-a)/(b-a),0,1))
def rot(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s],[s,c]])
def osso(p,o,d,ang,f): # gira e encurta ao longo do osso
    q=p-o; q=np.stack([q[:,0],q[:,1]*f],1); return d+q@rot(ang).T
def pose(img,pel,lean,pes):
    """pel=(dx,dy) do quadril; lean=inclinação do tronco; pes=[(dx,dy) pé esquerdo, pé direito]"""
    out=np.zeros((CH,CW,4),np.uint8); P=P0+pel; R=rot(lean); of=np.array([MX,MT])
    def pinta(xy,cor):
        q=np.rint(xy+of).astype(int); m=(q[:,0]>=0)&(q[:,0]<CW)&(q[:,1]>=0)&(q[:,1]<CH); out[q[m,1],q[m,0]]=cor[m]
    def pontos(m,s):
        y,x=np.nonzero(m&(img[:,:,3]>110)); c=img[y,x].copy(); c[:,3]=255; o=(np.arange(s)-(s-1)/2)/s
        for a in o:
            for b in o: yield np.stack([x+a,y+b],1).astype(np.float64),c
    Y,X=np.mgrid[0:1536,0:1024]; corte=np.interp(Y[:,0],[900,944,1500],[488,488,461])[:,None]
    tr=lambda p:P+(p-P0)@R.T
    def perna(l):
        H=P+R@(HIP[l]-P0); A=ANK[l]+np.array(pes[l]); D=A-H; d=np.hypot(*D); L1,L2=KNEE[l][1]-HIP[l][1],ANK[l][1]-KNEE[l][1]
        f=1-.55*(1-d/(L1+L2)) if d<L1+L2 else d/(L1+L2)+1e-4; a,b=L1*f,L2*f
        base=np.arctan2(-D[0],D[1]); co=np.clip((a*a+d*d-b*b)/(2*a*d),-1,1); dob=np.arccos(co)*(1 if l==0 else -1)
        t=base+dob; K=H+rot(t)@np.array([0,a]); E=A-K; s=np.arctan2(-E[0],E[1])
        m=(Y>=860)&((X<corte) if l==0 else (X>=corte))
        for p,c in pontos(m,3):
            y=p[:,1]; w0=1-ss(y,870,985); wk=ss(y,1050,1160); wa=ss(y,1362,1392)
            coxa=osso(p,HIP[l],H,t,f); can=osso(p,KNEE[l],K,s,f); pe=A+(p-ANK[l]); q=coxa*(1-wk)[:,None]+can*wk[:,None]; q=q*(1-wa)[:,None]+pe*wa[:,None]; q=q*(1-w0)[:,None]+tr(p)*w0[:,None]
            pinta(q,c)
    for p,c in pontos((Y>=850)&(Y<935)&(X>360)&(X<620),2): pinta(tr(p),c)
    perna(0); perna(1)
    for p,c in pontos(Y<872,2): pinta(tr(p),c)
    return out
