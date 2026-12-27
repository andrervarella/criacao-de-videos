from base import *; from fibra import fibra
C1=5.27; TR=dep('trava',0); S2=dep('pra',5); S3=dep('só',10); AC=dep('acelerar',S3); FR=dep('frear',S3); S4=dep('e',FR+.5); EC=dep('encurtada',S4); FF=dep('fraco',S4); S5=dep('o',FF); MU=dep('e',S5); SO=dep('soltar',S5); EX=dep('é',SO); S6=dep('e',EX); PE=dep('mas',S6); S7=dep('então',S6); ES=dep('estica',S7); FV=dep('o',ES); MS=dep('e',FV); S8=dep('agora',MS); S9=dep('e',dep('atendimento',S8))
def trava(t):
    if t<TR: return tela(clipe('c1',C1-TR+t))
    k=t-TR; z=1+.10*eo(seg(k,0,.12))+.55*sm(seg(t,TR+1.6,S2)); a=max(0,1-k/.7); q=clipe('c1',C1+k*.55)
    return tela(q,z,.5-.06*seg(t,TR+1.6,S2),.55+.12*seg(t,TR+1.6,S2),np.sin(k*90)*16*a,np.cos(k*77)*12*a)
def medidor(f,t,ac,fr,t0,y=1270):
    for i,(n,v,cor) in enumerate((('ACELERA',ac,VERM),('FREIA',fr,AZUL))):
        yy=y+i*104; x0=70-int(700*(1-eo(seg(t,t0+i*.08,t0+.3+i*.08)))); cv2.rectangle(f,(x0,yy-42),(x0+800,yy+42),(14,14,18),-1); cola(f,texto(n,40,cor,None,900,3),x0+140,yy)
        tr=np.sin(t*60)*4*(v>.9); n_=12
        for b in range(n_):
            x=x0+285+b*42; on=b<v*n_+tr*.05-.01; cv2.rectangle(f,(x,yy-25),(x+32,yy+25),cor if on else (44,46,56),-1)
def s3(t):
    f=tela(clipe('raiox',t-S3),1.02); medidor(f,t,.42+.55*sm(seg(t,AC-.1,AC+.6)),.75-.5*sm(seg(t,FR-.1,FR+.5)),S3+.9); return f
def s4(t):
    c=EC-.35
    if t<c: return tela(clipe('c1',2.35+(t-S4)*1.15))
    f=tela(clipe('raiox',4.7+(t-c)),1.02); a=eo(seg(t,EC-.1,EC+.35))   # setas mostram o músculo encurtado
    if t<FF-.9:
        for y0,s in((640,1),(1330,-1)):
            y=y0+s*(70*a+10*np.sin(t*9)); P=np.array([[850,y+s*70],[792,y-s*10],[828,y-s*10],[828,y-s*90],[872,y-s*90],[872,y-s*10],[908,y-s*10]],int)+np.array([80,0])
            cv2.fillPoly(f,[P],(255,255,255)); cv2.polylines(f,[P],True,(8,8,10),7,cv2.LINE_AA)
    else: medidor(f,t,.97,.25-.2*sm(seg(t,FF,FF+.45)),FF-.9)
    return f
def s5(t):
    if t<MU: return tela(clipe('nervo',5.2+t-S5),1.+.12*seg(t,S5,MU),.5,.35)
    k=0
    for q in range(4): k+=.25*back(seg(t,MU+.12+q*.28,MU+.34+q*.28))
    return fibra(t,k,1,sm(seg(t,SO-.4,SO)))
def s6(t): return tela(clipe('agua',.45+(t-S6)*1.0),1.+.14*sm(seg(t,PE,S7)),.35,.6)
def s7(t):   # só os trechos de boca fechada: quando abre, a IA devolve dentes que já caíram
    if t<FV: return tela(clipe('along',(t-S7)*.62 if t<ES else 4.95+(t-ES)*.66),1.42+.06*seg(t,S7,FV),.62,.545)
    if t<MS: f=tela(clipe('nervo',.7+(t-FV)*1.0),1.05); medidor(f,t,.97-.6*sm(seg(t,FV+.5,MS-.2)),.08+.75*sm(seg(t,FV+.1,FV+.9)),FV-.2); return f
    return fibra(t,1-sm(seg(t,MS+.1,MS+1.)),.6*(1-seg(t,MS+.1,MS+1.)))
def s8(t):
    f=escuro(tela(clipe('along',5.2+(t-S8)*.24),1.42,.62,.545),.30); L=[('TONTURA',dep('tontura',S8)),('VÔMITO',dep('vômito',S8)),('URINA ESCURA',dep('urina',S8))]; a=dep('para',S8)
    for i,(s,q) in enumerate(L):
        if t>=q: cola(f,texto(s,84,(255,255,255),(176,24,30)),540,700+i*165,back(seg(t,q,q+.2)))
    if t>=a: cola(f,texto('PARE E PROCURE',62,(14,14,18),AMAR),540,1235,back(seg(t,a,a+.2))); cola(f,texto('ATENDIMENTO',62,(14,14,18),AMAR),540,1335,back(seg(t,a+.06,a+.26)))
    return f
def s9(t): return tela(clipe('c1',(C1-TR)*seg(t,S9,T)))
ROT=[(0,trava),(S2,lambda t:tela(clipe('nervo',(t-S2)*.8),1.03)),(S3,s3),(S4,s4),(S5,s5),(S6,s6),(S7,s7),(S8,s8),(S9,s9)]
TEC=[(TR,S2,'CÃIBRA','contração involuntária e dolorosa'),(S2+.6,S3,'NEURÔNIO MOTOR','leva a ordem até o músculo'),(AC-.4,FR-.2,'FUSO MUSCULAR','sensor que ajuda a contrair'),(FR-.2,S4,'ÓRGÃO DE GOLGI','sensor do tendão que ajuda a relaxar'),(S4+.2,S5,'RETO ABDOMINAL','contraindo já encurtado'),(MU,EX,'ACTINA E MIOSINA','os fios que puxam a fibra'),(EX,S6,'TEORIA NEUROMUSCULAR','a mais aceita, ainda em estudo'),(S6+.3,S7,'ÁGUA E SAIS MINERAIS','são só uma parte da história'),(S7+.8,FV,'ALONGAMENTO ESTÁTICO','leve, até a cãibra passar'),(FV+.1,S8,'INIBIÇÃO REFLEXA','o provável efeito do alongamento')]
def quadro(n):
    t=n/FPS; i=[j for j,r in enumerate(ROT) if r[0]<=t+1e-9][-1]; f=ROT[i][1](t).copy(); a=ROT[i][0]
    if i and t-a<.09 and i not in(8,): f=cv2.addWeighted(f,1,np.full_like(f,255),.35*(1-(t-a)/.09),0)
    tecnico(f,t,TEC)
    if t<TR+1.75:
        k=1 if t<TR else 1+.06*max(0,1-(t-TR)/.3)
        for q,(s,c,tam) in enumerate((('POR QUE DÁ CÃIBRA',(255,255,255),84),('NO ABDOMINAL?',AMAR,104))): cola(f,texto(s,tam,c,None,900,11),540,290+q*118,k)
    else: legenda(f,t)
    return f
