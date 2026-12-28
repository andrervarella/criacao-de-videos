# Agachamento do Diabito: 3 poses geradas + descida por código (cada parte vai do ponto da pose em pé ao da pose de baixo)
import cv2,numpy as np,subprocess,os,sys
from scipy.interpolate import RBFInterpolator
A=os.path.dirname(os.path.abspath(__file__))+'/../'; le=lambda n:cv2.imread(A+'arte/agacha-'+n+'.jpg')
P,M,F=le('em-pe'),le('meio'),le('fundo'); H,W=P.shape[:2]
# nome: em pé, meio, fundo
L=dict(anE=((90,545),(95,930),(95,930)),anD=((1090,570),(1085,965),(1085,965)),anEc=((90,320),(95,705),(95,705)),anEb=((90,768),(95,1155),(95,1155)),anDc=((1090,372),(1085,768),(1085,768)),anDb=((1090,770),(1085,1160),(1085,1160)),
 puE=((262,515),(265,900),(265,900)),puD=((935,520),(940,910),(940,910)),topo=((640,205),(700,635),(700,635)),queixo=((700,635),(720,1085),(720,1085)),chE=((495,425),(570,845),(570,845)),chD=((775,430),(830,850),(830,850)),
 coE=((225,835),(215,1215),(215,1215)),coD=((975,850),(965,1230),(965,1230)),ombE=((400,590),(430,980),(430,980)),peito=((690,790),(697,1205),(697,1205)),
 ciE=((470,955),(430,1255),(430,1255)),ciD=((790,965),(752,1305),(752,1305)),ciM=((630,955),(610,1328),(610,1335)),virilha=((635,1225),(612,1480),(607,1492)),
 baE=((397,1172),(335,1310),(290,1290)),baEi=((615,1205),(515,1490),(492,1510)),baD=((857,1178),(890,1350),(905,1300)),baDi=((655,1205),(740,1510),(738,1505)),
 joE=((470,1350),(435,1500),(412,1480)),joD=((830,1355),(815,1545),(815,1500)),paE=((315,1450),(290,1470),(245,1420)),paEi=((535,1450),(470,1510),(452,1520)),paDi=((680,1450),(760,1550),(757,1540)),paD=((885,1450),(950,1470),(972,1420)),
 toE=((295,1605),(295,1605),(290,1605)),toEi=((445,1605),(440,1605),(440,1605)),toDi=((735,1605),(745,1605),(745,1605)),toD=((885,1605),(900,1605),(905,1605)),
 raP=((245,1100),(207,1310),(182,1300)),raB=((300,1342),(215,1520),(180,1500)),raF=((388,1255),(272,1490),(238,1490)))
FIX=[(175,1740),(330,1755),(475,1735),(705,1725),(880,1750),(1050,1735)]
K=list(L); pt=lambda i:np.array([L[k][i] for k in K]+FIX,np.float32)
CONT={0:[(0,318),(120,322),(180,400),(192,480),(320,480),(330,515),(420,515),(420,440),(455,420),(455,330),(525,275),(580,200),(700,220),(730,300),(760,295),(812,370),(800,470),(860,520),(890,495),(975,495),(975,470),(1010,390),(1050,370),(1152,378),(1152,770),(1040,768),(1030,780),(985,852),(830,850),(795,900),(800,990),(862,1180),(865,1340),(892,1440),(880,1590),(1000,1650),(1055,1740),(960,1755),(840,1750),(700,1725),(735,1580),(670,1450),(690,1360),(640,1230),(620,1230),(530,1410),(540,1450),(470,1580),(482,1720),(420,1760),(170,1745),(200,1660),(290,1610),(320,1520),(310,1440),(385,1340),(300,1348),(200,1280),(155,1225),(200,1130),(260,1095),(278,1225),(330,1280),(385,1225),(400,1140),(465,980),(400,810),(310,845),(210,835),(165,770),(0,772)],
 2:[(0,700),(120,705),(180,790),(195,860),(330,860),(345,890),(485,895),(480,860),(530,840),(530,760),(590,700),(680,630),(760,650),(790,720),(812,722),(860,790),(850,850),(870,890),(970,885),(990,820),(1050,765),(1152,775),(1152,1160),(1060,1160),(1020,1165),(995,1230),(830,1230),(770,1250),(755,1275),(880,1275),(960,1330),(985,1410),(900,1590),(1000,1650),(1055,1740),(850,1755),(700,1730),(765,1600),(755,1530),(610,1495),(600,1495),(450,1530),(435,1590),(482,1720),(420,1765),(170,1755),(200,1660),(290,1610),(240,1532),(150,1500),(130,1400),(105,1370),(185,1290),(200,1395),(165,1395),(180,1450),(235,1465),(240,1340),(330,1265),(440,1250),(395,1190),(280,1225),(200,1215),(160,1130),(130,1155),(0,1160)]}
CONT[1]=[(x,y) for x,y in CONT[2]]
def recorte(im,i):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(CONT[i])],1); g=np.full((H,W),cv2.GC_BGD,np.uint8); d=cv2.dilate(m,np.ones((61 if i==1 else 41,)*2,np.uint8)); e=cv2.erode(m,np.ones((61 if i==1 else 41,)*2,np.uint8)); g[d>0]=cv2.GC_PR_BGD; g[m>0]=cv2.GC_PR_FGD; g[e>0]=cv2.GC_FGD
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); v=(h[:,:,0]>34)&(h[:,:,0]<56)&(h[:,:,1]>150)&(h[:,:,2]>90); g[(d>0)&v]=cv2.GC_FGD
    cv2.grabCut(im,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); r=((g==1)|(g==3)).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(r); r=(l==1+s[1:,4].argmax()).astype(np.uint8); return cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
R=[recorte(x,i) for i,x in enumerate((P,M,F))]
gr=lambda m,k:cv2.dilate(m,np.ones((k,k),np.uint8))>0
def fundo():   # academia vazia: cada pose mostra o que a outra esconde
    f=F.copy(); b=gr(R[2],25); a=gr(R[0],25); f[b&~a]=P[b&~a]; return cv2.inpaint(f,(a&b).astype(np.uint8)*255,5,cv2.INPAINT_TELEA)
G=fundo(); C=[np.dstack([x,r*255]) for x,r in zip((P,M,F),R)]; g=np.stack(np.meshgrid(np.arange(0,W+1,16),np.arange(0,H+1,16)),-1).reshape(-1,2).astype(np.float32); fm=((H//16)+1,(W//16)+1)
def quadro(k,trem=0,dy=0):
    i=0 if k<.6 else 1 if k<.86 else 2; q=pt(0)*(1-k)+pt(2)*k; m=RBFInterpolator(q+np.random.default_rng(1).normal(0,.01,q.shape),pt(i)-q,kernel='thin_plate_spline',smoothing=20)(g)+g
    mx,my=[cv2.resize(m[:,j].reshape(fm).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR) for j in(0,1)]; c=cv2.remap(C[i],mx+trem,my,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE); f=G.copy(); z=c[:,:,3]>127; f[z]=c[:,:,:3][z]; return f
if __name__=='__main__':
    if len(sys.argv)>1: cv2.imwrite(sys.argv[1],np.hstack([cv2.resize(x,(288,512)) for x in [G]+[quadro(k) for k in(0,.2,.4,.49,.55,.7,.84,.9,1)]])); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','768x1344','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',A+'clipes/agacha.mp4'],stdin=subprocess.PIPE); u=None
    for n in range(0,158,2):
        t=n/24; s=max(0,min(1,(t-2.2)/3.2)); k=s*s*(3-2*s); tr=(3 if n//2%2 else -3) if k>.8 else 0
        if (k,tr)!=u: q=cv2.resize(quadro(k,tr),(768,1344),interpolation=cv2.INTER_AREA).tobytes(); u=(k,tr)
        p.stdin.write(q); p.stdin.write(q)
    p.stdin.close(); p.wait()
