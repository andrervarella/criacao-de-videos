import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude/criacao-de-videos/andre-varela'); from pixelar import *
o=cv2.imread('/home/claude/criacao-de-videos/andre-varela/personagem-2d/originais/av-frente-1024x1536.png')
l=o[402:442,536:642].astype(np.float32); l=cv2.resize(l,None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC)
b,g,r=l[:,:,0],l[:,:,1],l[:,:,2]; br=np.clip((g-70)/110,0,1); ve=np.clip((r-g-40)/90,0,1); br=br*(1-ve)
al=np.clip(br+ve,0,1); al[int(24*6):, int(92*6):]=0
cor=np.zeros_like(l); cor[:]=(34,24,26); cor[ve>.35]=(40,30,214)
ys,xs=np.where(al>.5); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); al=al[y0:y1+1,x0:x1+1]; cor=cor[y0:y1+1,x0:x1+1]; H,W=al.shape
cv2.imwrite('logo-ftw-escura.png',np.dstack([cor,al*255]).astype(np.uint8)); print(W,H)
im=cv2.imread('base.jpg'); Q=np.float32(eval(sys.argv[1])); M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),Q)
a=cv2.warpPerspective(al,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA)[:,:,None]; c=cv2.warpPerspective(cor,M,(im.shape[1],im.shape[0]),borderMode=cv2.BORDER_REPLICATE)
s=im.astype(np.float32); luz=np.clip(cv2.GaussianBlur(s.mean(2),(0,0),3)/235,.75,1.05)[:,:,None]; f=(s*(1-a)+c*luz*a).clip(0,255).astype(np.uint8); cv2.imwrite('corredor-ftw-1152x2048.jpg',f,[1,95])
p=pixelar(f,180,paleta(f,180)); cv2.imwrite('corredor-ftw-pixel-1080x1920.png',p); cv2.imwrite('v.jpg',np.hstack([cv2.resize(f,(720,1280)),cv2.resize(p,(720,1280))]))
