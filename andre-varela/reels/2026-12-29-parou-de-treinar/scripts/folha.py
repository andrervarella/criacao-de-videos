import sys,cv2,numpy as np; from cena import *
L=[float(x) for x in sys.argv[2:]] or list(np.linspace(.2,T-.1,24)); I=[cv2.resize(quadro(int(t*FPS)),(270,480),interpolation=cv2.INTER_AREA) for t in L]
while len(I)%8: I.append(I[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+8]) for i in range(0,len(I),8)])[:,:,::-1])
