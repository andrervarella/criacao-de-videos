# Rosca direta com barra, de lado: desenho original do André, cotovelo fixo, punho sempre supinado (só o antebraço gira).
import cv2,numpy as np,os
AQ=os.path.dirname(os.path.abspath(__file__))
P=AQ+'/../originais/av-lado-1024x1536.png'
a=cv2.imread(P,-1)[:,:,:3]; H,W=a.shape[:2]
bg=(np.abs(a.astype(int)-a[3,3].astype(int)).max(2)<22).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(bg,connectivity=4); f=np.isin(l,[i for i in range(1,n) if s[i,0]==0 or s[i,1]==0 or s[i,0]+s[i,2]==W or s[i,1]+s[i,3]==H])
al0=cv2.erode(np.where(f,0,255).astype(np.uint8),np.ones((5,5),np.uint8)); A=np.dstack([a,al0]); yy,xx=np.mgrid[0:H,0:W]
EX,EY=547,612; HX,HY=478,862
# máscara do braço nu (pele, tatuagem, relógio) abaixo da manga
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); pele=((hsv[:,:,0]<18)&(hsv[:,:,1]>80)&(hsv[:,:,2]>120)).astype(np.uint8); reg=((yy>484)&(yy<955)&(xx>405)&(xx<625))
m=(pele>0)&reg; m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))>0; m=(cv2.dilate(m.astype(np.uint8),np.ones((9,9),np.uint8))>0)&reg&(A[:,:,3]>0)
corpo=A.copy()
for y in range(484,956):
    q=np.where(m[y])[0]
    if len(q):
        x0,x1=q[0],q[-1]; e=np.arange(max(400,x0-62),x0-3); t=np.concatenate([e[::-1],e]); corpo[y,x0:x1+1]=A[y,t[np.arange(x1-x0+1)%len(t)]]
for y in range(752,956):      # calça: tecido da própria coxa, mais abaixo
    q=np.where(m[y])[0]
    if len(q): z=A[y+186,q+12]; esc=(z[:,3]==0)|(z[:,:3].max(1)<9); z=z.copy(); z[esc]=(38,28,28,255); corpo[y,q]=z
corpo[:,:,3]=A[:,:,3]
R=50
braco=A.copy(); cap=(xx-EX)**2+(yy-EY)**2<=R*R; braco[~(m&(yy<EY)|(m&cap))]=0
ante=A.copy(); ante[~((m&(yy>=EY)&(yy<835))|(m&cap))]=0
tat=cap&(yy<EY+4)&(ante[:,:,3]>0)&(ante[:,:,2]<150); ante[tat]=(98,158,240,255)   # sem pedaço de tatuagem na dobra
b0=cv2.imread(AQ+'/barra0.png',-1); ys,xs=np.mgrid[0:512,0:512]
red=(b0[:,:,2]>90)&(b0[:,:,1]<50)&(b0[:,:,0]<70)&(b0[:,:,3]>200); red&=(ys<160)&(xs>250); q=np.where(red); cx,cy=(q[1].min()+q[1].max())/2,(q[0].min()+q[0].max())/2; r=(q[1].max()-q[1].min())/2+2.5; d=b0.copy(); d[(xs-cx)**2+(ys-cy)**2>r*r]=0
def disco(o,x,y,raio=104):
    k=raio/r; M=np.float32([[k,0,x-cx*k],[0,k,y-cy*k]]); g=cv2.warpAffine(d,M,(W,H),flags=cv2.INTER_NEAREST); mm=g[:,:,3]>127; o[mm]=g[mm]
def sobre(o,s): mm=s[:,:,3]>127; o[mm]=s[mm]
def pose(t):   # graus de flexão a partir do braço solto; o bíceps engrossa ao subir
    k=1+.13*np.sin(np.radians(min(90,t*.75))); Mb=np.float32([[k,0,600*(1-k)],[0,1,0]]); bb=cv2.warpAffine(braco,Mb,(W,H),flags=cv2.INTER_NEAREST)
    M=cv2.getRotationMatrix2D((EX,EY),-t,1); g=cv2.warpAffine(ante,M,(W,H),flags=cv2.INTER_NEAREST); o=corpo.copy(); sobre(o,bb); sobre(o,g); al=((bb[:,:,3]>127)|(g[:,:,3]>127)).astype(np.uint8); o[(cv2.dilate(al,np.ones((9,9),np.uint8))>0)&(al==0)&(yy>505)]=(12,10,12,255); h=M@np.array([HX,HY,1]); disco(o,*h); return o
def quadros(n=15): return [pose(5+123*i/(n-1))[0:1100,130:700] for i in range(n)]
if __name__=='__main__':
    print(cx,cy,r); on=lambda x:(x[:,:,:3]*(x[:,:,3:]/255.)+110*(1-x[:,:,3:]/255.)).astype(np.uint8)
    v=[on(x)[0:1100,150:700] for x in [corpo]+[pose(t) for t in(6,35,65,95,120,138)]]; cv2.imwrite('/tmp/k.png',cv2.resize(np.hstack(v),None,fx=.6,fy=.6,interpolation=3))
