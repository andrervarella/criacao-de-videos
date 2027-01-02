# Capa: a dos cílios na balança
from comum import *
L=cv2.imread(R+'/arte/balanca.jpg')[:,:,::-1].copy(); f=nitido(tela(L,1.0,.5,.0)).copy()
cola(f,texto('CREATINA',13,(255,255,255)),540,1060); cola(f,texto('ENGORDA?',14,AMAR),540,1230)
cv2.imwrite(R+'/capa-1080x1920.png',f[:,:,::-1])
