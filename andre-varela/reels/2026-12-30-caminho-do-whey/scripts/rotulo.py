# Conserta as letrinhas do pote da loira copiando a faixa e a parte branca do pote da mesa (mesmo rótulo, lido certo)
import cv2,numpy as np,os
A=os.path.dirname(os.path.abspath(__file__))+'/../arte/'
m=lambda x,y:(580+(x-504)/1.0667,1080+y/1.0667); l=lambda x,y:(580+x/.9877,1120+y/.9877)
def passa(f,g,o,d):
    o=np.float32([m(*p) for p in o]); d=np.float32([l(*p) for p in d]); H=cv2.getPerspectiveTransform(o,d); w=cv2.warpPerspective(g,H,(f.shape[1],f.shape[0]),flags=cv2.INTER_CUBIC)
    k=np.zeros(f.shape[:2],np.uint8); cv2.fillPoly(k,[d.astype(np.int32)],255); k=cv2.GaussianBlur(cv2.erode(k,np.ones((7,7),np.uint8)),(0,0),3)[:,:,None]/255.
    s=k[:,:,0]>.5; dif=np.median(f[s],0)-np.median(w[s],0); return np.clip(f*(1-k)+(w+dif)*k,0,255).astype(np.uint8)
if __name__=='__main__':
    f=cv2.imread(A+'loira.jpg'); g=cv2.imread(A+'mesa.jpg')
    f=passa(f,g,[(584,48),(878,48),(878,112),(584,112)],[(92,60),(416,60),(416,126),(92,126)])
    f=passa(f,g,[(560,586),(884,586),(884,656),(560,656)],[(61,648),(443,648),(443,730),(61,730)])
    cv2.imwrite(A+'loira-pote.jpg',f,[1,95]); cv2.imwrite('/tmp/z.png',f[1100:1960,540:1130])
