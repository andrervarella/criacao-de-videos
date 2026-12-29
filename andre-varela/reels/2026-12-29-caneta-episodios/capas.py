# Capas dos episódios: python3 capas.py 1|2
import sys,os; k=sys.argv[1]; P=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,f'{P}/ep{k}/scripts'); from comum import *
if k=='1': f=nitido(tela(aplica(9,0),1.0,.5,.5)).copy(); L=[('O QUE A CANETA',10,(255,255,255),620),('FAZ POR DENTRO',10,AMAR,770)]; s='PARTE 1'
else:
    a=c('forte',.6,1.25,.42,.0)[0:954]; b=c('fraca',.6,1.55,.36,.1)[60:1026]; f=nitido(np.vstack([a,b])).copy(); L=[('EMAGRECEU...',11,(255,255,255),900),('E O MÚSCULO?',12,AMAR,1050)]; s='PARTE 2'
for t,z,cor,y in L: cola(f,texto(t,z,cor),540,y)
cola(f,texto(s,10 if k=='1' else 7,(255,255,255),VM),540,1650 if k=='1' else 765); cv2.imwrite(f'{P}/ep{k}/capa-1080x1920.png',f[:,:,::-1])
