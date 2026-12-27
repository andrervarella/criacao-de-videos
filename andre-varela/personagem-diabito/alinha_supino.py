# Alinha os quadros do supino do Diabito (folha diabito-bench.png do jogo Diabito Fit Arcade) pelo canto esquerdo do banco.
import cv2,numpy as np,sys,os
a=cv2.imread(sys.argv[1],-1); H,W=362,543; AQ=os.path.dirname(os.path.abspath(__file__))
c=[a[r*H:(r+1)*H,k*W:(k+1)*W] for r in(0,1) for k in range(4)]
for n,i in enumerate((0,6,1,5,2,3)):   # do mais alto ao mais baixo
    q=c[i]; b,g,r=[q[:,:,j].astype(int) for j in range(3)]; m=(r>120)&(g<60)&(b<60)&(q[:,:,3]>200); m[:H//2]=0; x0=np.percentile(np.where(m)[1],1); yb=np.where(q[:,:,3]>127)[0].max()
    o=cv2.warpAffine(q,np.float32([[1,0,round(178-x0)],[0,1,385-yb]]),(620,400),flags=cv2.INTER_NEAREST); o[o[:,:,3]<100]=0; o[:,:,3]=np.where(o[:,:,3]>0,255,0); cv2.imwrite(f'{AQ}/supino{n}.png',o)
