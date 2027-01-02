# Creatina engorda?: a dos cílios (38) e o do moicano (37)
from comum import *
from viva import Viva
VE=(214,24,36); AZ=(28,96,190); LAR=(214,104,20); BR=(255,255,255); RX=(96,40,160)
CL=D('calma')-.05; OL=D('olha')-.05; SA=D('ela',D('toma'))-.05; PO=D('só')-.05; BI=D('o',D('junto'))-.05; BS=D('e',D('cheio'))-.04; GO=D('e',D('média'))-.03; EN=D('e',D('aumentou'))-.03; GA=D('o',D('força'))-.04; RC=D('a',D('segundos'))-.03; RE=D('e',D('rapidinho'))-.04; CR=D('é',D('mais',RE))-.04; CO=D('e',D('cresce'))-.03; SG=D('o',D('pouco'))-.04; ES=D('o',D('esquecer'))-.04; AG=D('agora')-.04; TE=D('tem')-.04; MN=D('e',D('antes'))-.03
ida=lambda t,v=1.,a=0.,b=4.9:a+(lambda q:q if q<b-a else 2*(b-a)-q)((t*v)%(2*(b-a)))
p_=lambda x,y,rx,ry,ax,ay,q,v,f=0:(x*2.4,y*2.4,rx*2.4,ry*2.4,ax,ay,q,v,f)
L_=lambda L,r,ax,ay,q,v:[p_(x,y,r,r,ax*(1 if i%2 else -1),ay,q,v+.35*(i%4),i*1.37) for i,(x,y) in enumerate(L)]
TOM=Viva(R+'/arte/toma.jpg',[p_(265,220,140,160,8,0,.03,6),p_(335,340,60,90,0,-7,0,6),p_(50,110,60,70,0,0,.06,5,1),p_(445,120,60,70,0,0,.06,5,2)])
SAN=Viva(R+'/arte/sangue.jpg',L_([(115,95),(180,155),(97,235),(150,340),(247,460),(365,565)],58,18,22,.05,8))
POR=Viva(R+'/arte/porta.jpg',[p_(305,410,75,105,16,24,.04,8)]+L_([(175,400),(105,365),(55,315),(12,285),(10,205)],48,12,22,.06,9)+L_([(275,270),(320,250),(345,320),(385,235),(415,305),(440,215),(420,410),(460,270),(460,370)],36,9,15,.05,8))
BIC=Viva(R+'/arte/biceps.jpg',[p_(75,220,80,90,0,-18,.03,6),p_(395,220,70,80,0,-18,.03,6),p_(105,640,75,75,0,0,.025,2)])
ENE=Viva(R+'/arte/energia.jpg',L_([(375,95),(265,155),(415,215),(305,265)],58,16,34,.05,10)+L_([(215,420),(290,470)],60,8,14,.05,8)+L_([(70,470),(160,525),(150,635)],62,0,0,.05,2.6))
EST=Viva(R+'/arte/estoque.jpg',[p_(95,80,65,65,26,24,.05,9)]+L_([(165,155),(240,145),(320,150),(210,185),(285,190),(155,290),(250,280),(330,300),(195,340),(270,355),(145,385),(340,380),(220,425),(300,440),(155,460),(345,470),(155,530),(220,510),(300,520),(340,540),(155,600),(235,600),(315,600)],34,6,11,.05,8))
MIL=Viva(R+'/arte/milkshake.jpg',[p_(150,290,90,90,7,0,.04,7),p_(375,210,90,100,7,0,.04,7,1),p_(225,400,90,110,0,0,.015,7)])
def infla(f,cx,cy,rx,ry,g):
    cx,cy,rx,ry=cx*2.4,cy*2.4,rx*2.4,ry*2.4; h,w=f.shape[:2]; gy,gx=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot((gx-cx)/rx,(gy-cy)/ry); k=np.clip((1.55-d)/.6,0,1); k=k*k*(3-2*k)*g/(1+g)
    return cv2.remap(f,(gx-(gx-cx)*k).astype(np.float32),(gy-(gy-cy)*k*.55).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def gancho(t): k=sm(seg(t,D('e')-.1,D('balança')+.3)); return c('balanca',ida(t),1.75-.72*k,.5,.2+.3*k)
def naoeu(t): return tela(BIC(t-CL),2.3-.15*seg(t,CL,OL),.2,.80)
def toma(t): k=sm(seg(t,OL,D('toma')+.2)); return tela(TOM(t-OL),1.03+.6*k,.5+.08*k,.3+.02*k)
def sangue(t): k=sm(seg(t,SA+.1,PO-.25)); return tela(SAN(t-SA),1.55-.15*k,.15+.7*k,.1+.58*k)
def porta(t): k=sm(seg(t,PO,D('sozinha')+.2)); j=sm(seg(t,D('leva')-.1,BI)); return tela(POR(t-PO),1.8-.5*k,.8-.55*k+.15*j,.48-.05*k)
def biceps(t): u=t-BI; g=-.10+.32*back(seg(t,D('fica')-.05,D('cheio')+.2)); k=sm(seg(t,BI,BS)); return tela(infla(BIC(u),235,255,120,190,g),1.3-.2*k,.48,.2+.04*k)
def sobe_(t): k=sm(seg(t,BS,BS+.45)); return c('balanca',ida(t-BS,1.,1.5,4.9),1.1+.9*k,.5,.5+.44*k)
def fat(t): k=sm(seg(t,GO,GO+.3)); return tela(BIC(t-GO),1.2+1.2*k,.48-.28*k,.3+.50*k)
def serve(t): return c('repeticao',ida(t-EN,1.,0,4.9),1.5-.2*seg(t,EN,GA),.62,.28)
def gasta(t): return tela(infla(ENE(t-GA),150,540,130,120,.03*np.sin(t*5)),1.75+.1*seg(t,GA,RC),.12,.68)
def recarga(t): k=sm(seg(t,RC+.1,D('rapidinho'))); return tela(ENE(t-GA),1.6-.15*k,.35+.45*k,.6-.48*k)
def repet(t): return c('repeticao',ida(t-RE,1.1,1.2,4.9),1.05+.12*seg(t,RE,CR),.5,.3)
def cresce(t): u=t-CR; g=.10+.24*back(seg(t,D('músculo',CR),D('cresce')+.3)); return tela(infla(BIC(u),235,255,120,190,g),1.12,.48,.22)
def dose(t): k=sm(seg(t,D('três',CO)-.1,D('gramas'))); j=sm(seg(t,D('até')-.1,D('até')+.35)); z=sm(seg(t,D('o',D('treino',D('até')))-.1,D('horário')+.3)); return tela(TOM(t-CO),1.1+1.1*k-1.0*j+.5*z,.5-.28*k+.28*j+.1*z,.3+.24*k-.24*j)
def calend(t): return escuro(cv2.GaussianBlur(tela(EST(t-SG),1.3,.5,.3),(0,0),12),.45)
def estoque(t):
    k=seg(t,ES+.2,D('encher')+.1); f=EST(t-ES); top,bot=175*2.4,625*2.4; lim=bot-(bot-top+90)*k; h=f.shape[0]; a=np.clip((lim-np.arange(h,dtype=np.float32))/36+.5,0,1); x=np.arange(f.shape[1],dtype=np.float32)
    jx=np.clip(1-np.abs(x-242*2.4)/(125*2.4),0,1)**.25*(np.abs(x-242*2.4)<125*2.4); m=(a[:,None]*jx[None]*(np.arange(h)[:,None]>105*2.4))[...,None]*.80
    f=(f*(1-m)+np.float32([70,8,22])*m).astype(np.uint8); return tela(f,1.12,.5,.35)
def milk(t): k=sm(seg(t,AG,D('leite'))); j=sm(seg(t,D('aí')-.05,D('culpa'))); return tela(MIL(t-AG),1.9-.85*k+.3*j,.5,.12+.2*k)
def aviso(t): return escuro(cv2.GaussianBlur(tela(TOM(t-TE),1.3,.5,.3),(0,0),14),.5)
def manda(t): k=sm(seg(t,MN,T)); return c('balanca',ida(t-MN,1.,.5,4.9),1.04+.6*k,.5,.45-.28*k)
ROT=[(0,gancho),(CL,naoeu),(OL,toma),(SA,sangue),(PO,porta),(BI,biceps),(BS,sobe_),(GO,fat),(EN,serve),(GA,gasta),(RC,recarga),(RE,repet),(CR,cresce),(CO,dose),(SG,calend),(ES,estoque),(AG,milk),(TE,aviso),(MN,manda)]
PAL_={}
TEC=[(SA+.5,PO,'CREATINA','tem na carne e no peixe'),(D('leva')-.05,BI,'ÁGUA INTRACELULAR','água dentro do músculo'),(GA+.3,RC,'ATP','a energia rápida do músculo'),(RC+.4,RE,'FOSFOCREATINA','recarrega a energia rápida'),(CR+.3,CO,'HIPERTROFIA','o músculo crescendo')]
def extra(f,nome,t):
    if nome=='gancho' and t>=D('balança')-.05: chip(f,'+1 KG',540,1290,VE,t,D('balança')-.05,13)
    if nome=='naoeu': chip(f,'NÃO FUI EU!',540,420,LAR,t,CL+.15,11)
    if nome=='porta' and t>=D('água')-.05: chip(f,'+ ÁGUA',540,300,AZ,t,D('água')-.05,13)
    if nome=='biceps' and t>=D('cheio')-.05: chip(f,'MAIS CHEIO',540,200,VD,t,D('cheio')-.05,10)
    if nome=='sobe_' and t>=D('um',BS)-.05: chip(f,'+1 KG',540,640,VE,t,D('um',BS)-.05,13)
    if nome=='fat' and t>=D('não',GO)-.05: chip(f,'NÃO AUMENTOU',540,420,VD,t,D('não',GO)-.05,10)
    if nome=='repet' and t>=D('repetição')-.05: chip(f,'+1 REPETIÇÃO',540,1600,LAR,t,D('repetição')-.05,10)
    if nome=='dose':
        a,b=D('até')-.05,D('o',D('treino',D('até')))-.05
        if D('três',CO)-.05<=t<a: chip(f,'3 A 5 G POR DIA',540,1600,VD,t,D('três',CO)-.05,9)
        elif a<=t<b: chip(f,'ATÉ SEM TREINO!',540,1600,LAR,t,a,9)
        elif t>=b: chip(f,'NO HORÁRIO QUE DER',540,1600,AZ,t,b,7)
    if nome=='calend':
        n=int(28*sm(seg(t,SG+.1,ES-.1)))
        for i in range(28):
            x,y=150+(i%7)*114,640+(i//7)*124; on=i<n; bloco(f,x-5,y-5,x+101,y+111,ESC); bloco(f,x,y,x+96,y+106,(70,200,110) if on else (92,70,130)); bloco(f,x,y,x+96,y+20,(150,240,170) if on else (130,104,170))
            if on: cola(f,texto('OK',5,BR),x+48,y+64)
    if nome=='estoque': s=1+min(3,int(4*seg(t,ES+.2,D('encher')+.1))); chip(f,f'SEMANA {s}',540,1620,VD if s==4 else RX,t,ES+.2,11)
    if nome=='milk' and t>=D('não',D('aí'))-.05: chip(f,'NÃO FOI A CREATINA!',540,1600,VE,t,D('não',D('aí'))-.05,7)
    if nome=='aviso':
        for p,s,y in(('rim','PROBLEMA NO RIM',560),('grávida','GRÁVIDA',730),('remédio','REMÉDIO TODO DIA',900)): chip(f,s,540,y,RX,t,D(p)-.05,8)
        chip(f,'FALE COM O MÉDICO',540,1130,VD,t,D('fala')-.05,8)
def leg(nome,t):
    return dict(gancho=1100,naoeu=1500,toma=1440,sangue=1370,porta=1370,biceps=1420,sobe_=420,fat=1500,serve=1440,gasta=1370,recarga=1370,repet=1390,cresce=1370,dose=1390,calend=1330,estoque=1350,milk=1390,aviso=1400,manda=1380)[nome]
def quadro(n): return quadro_de(n,ROT,PAL_,TEC,extra,leg)
assert all(a[0]<b[0] for a,b in zip(ROT,ROT[1:])),[(round(r[0],2),r[1].__name__) for r in ROT]
