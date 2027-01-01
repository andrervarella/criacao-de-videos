# Conserta as imagens geradas: tira a mão solta do fígado e troca o chão da cena final por um banco estofado
import cv2,numpy as np,os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','arte/')
f=cv2.imread(A+'fila.jpg'); m=np.zeros(f.shape[:2],np.uint8)
cv2.fillPoly(m,[np.int32([(612,900),(640,845),(700,800),(770,850),(812,876),(868,800),(935,770),(950,850),(1000,872),(1020,925),(1075,900),(1085,960),(1040,1060),(900,1090),(770,1070),(640,1010),(612,960)])],255)
# protege a gotinha da direita e a grande
for c,r in(((1043,785),96),((742,690),118),((822,830),40)): cv2.circle(m,c,r,0,-1)
m[870:915,1005:1052]=0
g=cv2.inpaint(f,m,9,cv2.INPAINT_TELEA); k=cv2.GaussianBlur(m,(0,0),5)[:,:,None]/255.; s=cv2.GaussianBlur(g,(0,0),22); r=np.random.default_rng(1).normal(0,4,(512,288,1)); r=cv2.resize(r,(1152,2048),interpolation=0)[:,:,None]
navy=np.float32([78,26,22]); s=s*.25+navy*.75+r
cv2.imwrite(A+'fila.jpg',np.clip(f*(1-k)+s*k,0,255).astype(np.uint8),[1,95])
f=cv2.imread(A+'dupla.jpg'); y0=1638; h=2048-y0
t=np.zeros((h,1152,3),np.float32); t[:]=(150,52,70); t[:,:]*=np.linspace(1.15,.55,h)[:,None,None]; t[:10]=(12,8,12); t[10:26]=(215,120,140); t[70:78]=(12,8,12); t[78:]*=.72
t+=cv2.resize(np.random.default_rng(2).normal(0,3,(h//4+1,288)),(1152,h),interpolation=0)[:,:,None]
for x in range(130,1152,300): cv2.line(t,(x,26),(x-14,70),(60,20,30),6)
f[y0:]=np.clip(t,0,255); cv2.imwrite(A+'dupla.jpg',f,[1,95])
