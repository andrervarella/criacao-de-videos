# Capa: loira forte com o pote e a coqueteleira
from comum import *
L=cv2.imread(R+'/arte/loira-pote.jpg')[:,:,::-1].copy()
f=nitido(tela(L,1.0,.5,.0)).copy()
cola(f,texto('PRA ONDE VAI',8,(255,255,255)),540,890); cola(f,texto('O SEU WHEY?',10,AMAR),540,1015)
cv2.imwrite(R+'/capa-1080x1920.png',f[:,:,::-1])
