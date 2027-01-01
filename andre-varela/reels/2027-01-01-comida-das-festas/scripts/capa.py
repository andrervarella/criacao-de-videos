# Capa: a da balança apavorada
from comum import *
L=cv2.imread(R+'/arte/balanca.jpg')[:,:,::-1].copy(); f=nitido(tela(L,1.0,.5,.0)).copy()
cola(f,texto('+3 KG',16,(255,255,255),(214,24,36)),540,1110); cola(f,texto('NA CEIA?',13,AMAR),540,1330)
cv2.imwrite(R+'/capa-1080x1920.png',f[:,:,::-1])
