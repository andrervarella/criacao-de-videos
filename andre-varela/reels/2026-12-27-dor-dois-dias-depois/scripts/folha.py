import sys,cv2,numpy as np; from cena import quadro,FPS
ts=[float(x) for x in sys.argv[2].split(',')]; c=int(sys.argv[3]) if len(sys.argv)>3 else 8
q=[cv2.resize(quadro(round(t*FPS)),(270,480),interpolation=cv2.INTER_AREA) for t in ts]
while len(q)%c:q.append(np.zeros_like(q[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(q[i:i+c]) for i in range(0,len(q),c)])[:,:,::-1])
