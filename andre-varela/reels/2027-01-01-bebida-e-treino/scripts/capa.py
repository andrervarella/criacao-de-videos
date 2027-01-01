# Capa: bigodudo com a latinha e o halter
from comum import *
L=cv2.imread(R+'/arte/bigode.jpg')[:,:,::-1].copy(); f=nitido(tela(L,1.0,.5,.0)).copy()
cola(f,texto('BEBEU DEPOIS',8,(255,255,255)),540,1290); cola(f,texto('DO TREINO?',10,AMAR),540,1415)
cv2.imwrite(R+'/capa-1080x1920.png',f[:,:,::-1])
