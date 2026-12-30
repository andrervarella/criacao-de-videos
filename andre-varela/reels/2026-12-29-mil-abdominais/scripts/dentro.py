# Barriga por dentro: corte animado (arte) e o caminho da gordura (código)
from base import *
OURO=(255,206,84)
C=lambda f,x,y,r,c:cv2.circle(f,(int(x),int(y)),max(1,int(r)),c,-1)
def gota(f,x,y,r=16): C(f,x,y,r+6,(80,34,10)); C(f,x,y,r,OURO); C(f,x-r*.3,y-r*.3,r*.35,(255,250,214))
_y,_x=np.mgrid[0:1344,0:768].astype(np.float32); C0,C1=85.,735.
def afina(q,g):   # a camada de gordura fica mais fina (g de 1 a .3) e o músculo sobe e cresce na tela
    h=(C1-C0)*g; b=C0+h; m=(1344-b)/(1344-C1); k=np.clip((_y-b+40)/80,0,1); my=np.where(_y<C0,_y,np.where(_y<b,C0+(_y-C0)/g,C1+(_y-b)/m)); return cv2.remap(q,(384+(_x-384)/(1+(m-1)*k)).astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def fino(q,cx,cy,rx,ry,k):   # afina um pedaço do corpo, com transição macia
    h,w=q.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); d=np.exp(-((x/w-cx)/rx)**4-((y/h-cy)/ry)**4)*k; return cv2.remap(q,cx*w+(x-cx*w)*(1+d),y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
