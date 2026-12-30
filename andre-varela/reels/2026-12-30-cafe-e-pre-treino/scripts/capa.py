# Capa: os dois personagens, café em cima e pré-treino embaixo
from comum import *
L=lambda n:cv2.imread(R+'/arte/'+n+'.jpg')[:,:,::-1].copy()
a=tela(L('mulher'),1.05,.5,.0)[60:950]; b=tela(L('homem-pote'),1.0,.5,.0)[140:1170]
f=nitido(np.vstack([a,b])).copy(); f[882:898]=ESC
cola(f,texto('CAFÉ NÃO TE DÁ',9,(255,255,255)),540,830); cola(f,texto('ENERGIA!',11,AMAR),540,975)
cv2.imwrite(R+'/capa-1080x1920.png',f[:,:,::-1])
