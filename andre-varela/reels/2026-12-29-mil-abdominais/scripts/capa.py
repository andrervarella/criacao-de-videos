# Capa: ele berrando no abdominal em cima, a barriga por dentro embaixo
from comum import *
a=tela(IMG['dupla'],1.0,.5,.0)[130:970]; b=tela(cv2.imread(R+'/arte/corte.jpg')[:,:,::-1].copy(),1.0,.5,.75)[840:1920]
f=nitido(np.vstack([a,b])).copy(); f[832:848]=ESC
cola(f,texto('MIL ABDOMINAIS',8,(255,255,255)),540,850); cola(f,texto('SECAM A BARRIGA?',8,AMAR),540,972)
cv2.imwrite(R+'/capa-1080x1920.png',f[:,:,::-1])
