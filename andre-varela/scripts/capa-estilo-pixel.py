import sys; sys.path.insert(0,sys.argv[1]+'/scripts'); from cena import *
k=sys.argv[2]
if k=='caibra': f=pixel(c1(4.95,1.12,.45,.55,dy=150),'v',AM['v']).copy(); L=[('POR QUE A',10,(255,255,255)),('BARRIGA TRAVA?',10,AMAR)]; s='CÃIBRA NO ABDOMINAL'
elif k=='lado': f=pixel(c('corre',7.6,1.08,.5,.5,dy=330,ceu=True),'o',AM['o']).copy(); L=[('POR QUE DÓI',10,(255,255,255)),('DO LADO?',12,AMAR)]; s='CORRIDA E HYROX'
elif k=='vista': f=vista(pixel(c('tonto',1.3,1.05,.5,.5,dy=330,ceu=True),'g',AM['g']).copy(),.45,.36,86,170); L=[('POR QUE A VISTA',9,(255,255,255)),('ESCURECE?',14,AMAR)]; s='NO TREINO E NA CAMA'
elif k=='caneta': f=pixel(c('balanca',.1,1.,.5,.5,0,222,True),'g',AM['g']).copy(); L=[('O QUE A BALANÇA',9,(255,255,255)),('NÃO MOSTRA',12,AMAR)]; s='CANETA EMAGRECEDORA'
elif k=='diabito': f=pixel(c('escada',.5,1.04,.5,.5,dy=190,ceu=True),'e',AM['e']).copy(); L=[('POR QUE SÓ DÓI',10,(255,255,255)),('2 DIAS DEPOIS?',10,AMAR)]; s='DOR NA ESCADA'
else: f=pixel(c('escada',.9,1.04,.5,.5,dy=250,ceu=True),'e',AM['e']).copy(); L=[('POR QUE SÓ DÓI',10,(255,255,255)),('2 DIAS DEPOIS?',10,AMAR)]; s='DOR NA ESCADA'
for i,(t,z,cor) in enumerate(L): cola(f,texto(t,z,cor),540,(205 if k=='caneta' else 350)+i*150)
cola(f,texto(s,7,(255,255,255),(196,30,44)),540,1560)
cv2.imwrite(sys.argv[1]+'/arte/capa-1080x1920.png',f[:,:,::-1]); cv2.imwrite(f'/tmp/capa-{k}.png',f[:,:,::-1])
