# Episódio 2: o que vai embora junto com a gordura, e como segurar
from comum import *
CAN=D('com'); MAS=D('mas',CAN); GAS=D('o',D('gordura',MAS)); PQ=D('por',GAS); PR=D('proteína',PQ); TD=D('todo',PR); SOQ=D('só',TD); FAL=D('se',SOQ); STR=D('e',D('músculo',FAL)); AVI=D('ninguém',STR); DEZ=D('de',D('falta',AVI)); FC=D('e',D('magra',DEZ)); OS=D('o',D('cai',FC)); TB=D('aí',OS); FRA=D('pode',TB); AG=D('agora',FRA); MES=D('mesmo',AG); DIF=D('o',D('menos',MES)); MUS=D('musculação',DIF); REC=D('o',MUS); FIC=D('fica',REC); COM=D('e',D('usando',FIC)); POU=D('a',D('iogurte',COM)); JUN=D('o',D('proteína',POU)); PEC=D('e',JUN); OSB=D('e',D('peças',PEC)); QT=D('a',D('d',OSB)); ZE=D('zera',QT); SUB=D('mas',ZE); RM=D('caneta',SUB); TR=D('e',D('médico',RM)); FI=D('me',TR); MD=D('e',FI)
def duas(t): return c('balanca',t*1.1,1.02+.04*seg(t,0,CAN),.5,.45,0,45,True)
def pica(t): return tela(aplica(t,D('caneta')+.1,sm(seg(t,D('caneta')+.2,MAS-.4))),1.42+.1*seg(t,CAN,MAS),.43,.745)
def gord(t): return uma(t,sm(seg(t,MAS+.3,GAS)))
def gasta(t): return aminos(t,0,1,1-.27*sm(seg(t,GAS+.2,PQ)))
def porque(t): return c('fraca',.3+(t-PQ),1.6,.42,.1)
def pecas(t): return aminos(t,1,0,1,sm(seg(t,PR+.6,TD-.2)))
def renova(t): k=seg(t,TD+.9,TD+1.7)*(1-sm(seg(t,D('monta',TD)-.1,D('monta',TD)+.5))); return aminos(t,float(t>D('monta',TD)-.2),float(TD+.6<t<D('monta',TD)),1-.10*k,sm(seg(t,D('monta',TD),SOQ)))
def semfome(t): return c('fraca',.2+(t-SOQ)*1.1,1.5,.42,.12)
def tira(t): return aminos(t,0,1,1-.27*sm(seg(t,D('tira',FAL)-.2,STR)))
def parada(t): return c('fraca',.3+(t-STR),1.03,.45,.3)
def semrecado(t): return fibra(t,.86-.1*seg(t,AVI,DEZ))
def conta(t): return dez(t,seg(t,DEZ,D('dois',DEZ)-.2)*1.01)
def solta(t): return c('fraca',np.interp(t,(FC,D('cai',FC)+.1,OS),(3.9,4.75,5.1)),1.05,.45,.4)
def osseo(t): return osso(t,sm(seg(t,D('menos',OS),TB-.4)))
def tombo(t): return c('tropeca',np.interp(t,(TB,FRA),(1.55,2.9)),1.02)
def quebra(t): return osso(t,1,eo(seg(t,D('virar',FRA)-.05,D('virar',FRA)+.25)))
def forte(t): return c('forte',vai(t-AG+.1),1.02)
def mesmo(t): return c('balanca',np.interp(t,(MES,DIF),(1.4,4.3)),1.05,.5,.45,0,50,True)
def mudou(t):
    a=c('forte',.5+(t-DIF)*.7,1.25,.42,.0)[0:954]; b=c('fraca',.6+(t-DIF),1.55,.36,.1)[60:1014]; return np.vstack([a,np.full((12,1080,3),(20,12,30),np.uint8),b])
def treina(t): return c('agacha',np.interp(t,(MUS,REC),(.5,3.9)),1.02)
def recado(t): return fibra(t,1.,1.,0,seg(t,FIC,FIC+.2))
def comida(t):
    for w,a in(('ovo','ovo'),('frango','frango'),('peixe','peixe'),('feijão','feijao'))[::-1]:
        if D('iogurte',COM)-.06>t>=D(w,COM)-.06: return mesa(t,a,1.9+.12*min(1,t-D(w,COM)))
    return mesa(t,'tudo',1.+.05*seg(t,COM,COM+1.6))
def primeiro(t): return mesa(t,'frango',np.interp(t,(POU,JUN),(1.35,1.75)))
def sinal(t): return fibra(t,1.,1.)
def leva(t): return aminos(t,1,0,1,sm(seg(t,PEC+.5,OSB)),1)
def ossobom(t): return osso_bem(t,sm(seg(t,OSB+.3,QT)))
def nutri(t): return mesa(t,'tudo',1.03+.08*seg(t,QT,ZE))
def zera(t): return c('balanca',2.6+(t-ZE)*.8,1.05,.5,.45,0,50,True)
def subiu(t): return c('forte',vai(t-SUB+.1),1.02)
def remedio(t): return escuro(tela(aplica(9,0),1.3+.04*seg(t,RM,TR),.4,.7),.45)
def junto(t): return c('agacha',np.interp(t,(TR,FI),(.6,3.8)),1.12)
def final(t): return c('balanca',np.interp(t,(FI,T),(.4,4.3)),1.04,.5,.45,0,40,True)
ROT=[(0,duas),(CAN,pica),(MAS,gord),(GAS,gasta),(PQ,porque),(PR,pecas),(TD,renova),(SOQ,semfome),(FAL,tira),(STR,parada),(AVI,semrecado),(DEZ,conta),(FC,solta),(OS,osseo),(TB,tombo),(FRA,quebra),(AG,forte),(MES,mesmo),(DIF,mudou),(MUS,treina),(REC,recado),(COM,comida),(POU,primeiro),(JUN,sinal),(PEC,leva),(OSB,ossobom),(QT,nutri),(ZE,zera),(SUB,subiu),(RM,remedio),(TR,junto),(FI,final)]
PAL_=dict(gord='a',gasta='f',pecas='f',renova='f',tira='f',semrecado='f',conta='a',osseo='o',quebra='o',recado='f',sinal='f',leva='f',ossobom='o')
TEC=[(GAS+.4,PQ,'MASSA MAGRA','aqui entra o músculo'),(PR+.5,TD,'AMINOÁCIDOS','as peças da proteína'),(TD+.4,SOQ,'RENOVAÇÃO PROTEICA','desmonta e monta todo dia'),(D('tira',FAL)-.2,STR,'CATABOLISMO','desmonta mais do que monta'),(OS+.5,TB,'DENSIDADE ÓSSEA','o quanto o osso é cheio'),(PEC+.4,OSB,'SÍNTESE PROTEICA','o músculo se refazendo'),(OSB+.3,QT,'CÁLCIO + VITAMINA D','ajudam a cuidar do osso')]
def extra(f,nome,t):
    if nome=='duas': cola(f,texto('PERDEU 20 QUILOS',8),540,190); cola(f,texto('DE QUÊ?',14,AMAR),540,335); chip(f,'PARTE 2',540,1580,RX_,t,0,8); [chip(f,'-20 kg',x,1330,VM if x<540 else VD,t,D('vinte')-.1,10) for x in DOIS]
    if nome=='gasta': chip(f,'FOI MÚSCULO JUNTO',540,1530,VM,t,D('músculo',GAS)-.1,8) if t<GAS+.4 else None
    if nome=='porque': chip(f,'POR QUÊ?',540,1560,VM,t,PQ+.1,12)
    if nome=='renova': chip(f,'DESMONTA' if t<D('monta',TD)-.1 else 'MONTA',540,1400,VM if t<D('monta',TD)-.1 else VD,t,D('desmonta')-.1,9)
    if nome=='semfome': forca(f,.9-.76*sm(seg(t,D('comia')-.2,D('proteína',SOQ)+.4)),t,'PROTEÍNA NO PRATO')
    if nome=='semrecado': chip(f,'SEM RECADO',540,1520,VM,t,AVI+.2,10)
    if nome=='conta': chip(f,'A CADA 10 kg PERDIDOS',540,470,ESC,t,DEZ,6); chip(f,'7,5 kg GORDURA',540,1640,AMAR,t,D('saem',DEZ),7) if t<D('dois',DEZ)-.1 else chip(f,'2,5 kg MASSA MAGRA',540,1640,VM,t,D('dois',DEZ)-.1,7)
    if nome=='solta': forca(f,.85-.6*sm(seg(t,D('força',FC)-.05,OS-.1)),t)
    if nome=='mesmo': [chip(f,'-20 kg',x,1330,VM if x<540 else VD,t,D('quase',MES)-.1,10) for x in DOIS]
    if nome=='mudou': cola(f,texto('O QUE MUDOU?',11,AMAR,ESC),540,960)
    if nome=='treina': chip(f,'3x POR SEMANA',540,1560,VD,t,D('três')-.1,9)
    if nome=='recado':
        if t<FIC: chip(f,'RECADO DO TREINO',540,1450,RX_,t,REC+.15,7)
        else: chip(f,'FICA!',540,1450,VD,t,FIC,14)
    if nome=='primeiro': chip(f,'PROTEÍNA PRIMEIRO',540,1640,VD,t,D('começa',POU)-.1,8)
    if nome=='sinal': chip(f,'O TREINO AVISA',540,1520,RX_,t,JUN+.1,8)
    if nome=='nutri': chip(f,'QUANTIDADE CERTA:',540,1310,ESC,t,D('certa',QT)-.2,6); chip(f,'COM NUTRICIONISTA',540,1470,VD,t,D('nutricionista')-.6,8)
    if nome=='zera': chip(f,'NÃO ZERA',540,1560,VM,t,D('não',ZE)-.05,11)
    if nome=='subiu': forca(f,.3+.7*eo(seg(t,D('força',SUB)-.1,D('subiu')+.3)),t)
    if nome=='remedio': chip(f,'É REMÉDIO',540,560,VM,t,RM+.35,12); chip(f,'SÓ COM MÉDICO',540,800,VD,t,D('só',RM),9); chip(f,'E RECEITA',540,1000,VD,t,D('médico'),9)
    if nome=='junto': chip(f,'TREINO + COMIDA',540,1560,VD,t,TR+.1,8)
    if nome=='final':
        if t<MD: chip(f,'ME SEGUE!',540,1560,VM,t,FI,12)
        else: chip(f,'MANDA PRA ELA!',540,1560,RX_,t,MD+.1,9)
BAIXO=('semfome','parada','solta','tombo','forte','treina','subiu','junto','final')
def leg(nome,t): return None if nome in('duas','mudou','remedio') else 1300 if nome in BAIXO else 1300 if nome=='porque' else 1130 if nome=='comida' and (t<D('ovo',COM)-.06 or t>=D('iogurte',COM)-.06) else 1080 if nome=='nutri' else 190 if nome in('mesmo','zera') else 300
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg,('gasta','pecas','renova','tira','osseo','leva','ossobom'))
