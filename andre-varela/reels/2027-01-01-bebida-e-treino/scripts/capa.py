# Capa v2: bigodudo no Réveillon com a Skolapso
from comum import *
L=cv2.imread(R+'/arte/reveillon.jpg')[:,:,::-1].copy(); f=nitido(tela(L,1.0,.5,.0)).copy()
cola(f,texto('RESSACA',13,(255,255,255)),540,1350); cola(f,texto('DA VIRADA',12,AMAR),540,1510)
cv2.imwrite(R+'/capa-1080x1920.png',f[:,:,::-1])
