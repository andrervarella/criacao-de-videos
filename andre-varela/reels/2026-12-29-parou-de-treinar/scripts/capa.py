# Capa: o mesmo braço treinado e parado
from comum import *
g=lambda n:tela(IMG[n],1.22,.42,.0)[70:1030]
f=nitido(np.vstack([g('treinado'),g('parado')])).copy(); f[954:966]=ESC
cola(f,texto('PAROU DE TREINAR...',7,(255,255,255)),540,855); cola(f,texto('O MÚSCULO SOME?',9,AMAR),540,985)
cola(f,texto('TREINANDO',6,(255,255,255),VD),250,690); cola(f,texto('2 MESES PARADO',6,(255,255,255),VM),540,1620)
cv2.imwrite(R+'/capa-1080x1920.png',f[:,:,::-1])
