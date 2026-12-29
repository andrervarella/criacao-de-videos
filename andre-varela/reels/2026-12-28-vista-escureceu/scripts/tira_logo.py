# Pedido do André: personagem sem logo. Apaga as letras dentro da camiseta branca, quadro a quadro, e pinta com o tecido em volta
import cv2,numpy as np,subprocess,os,sys
AQ=os.path.dirname(os.path.abspath(__file__))+'/../clipes/'
def limpa(q,cx):
    h,w=q.shape[:2]; v=q.astype(int); mx,mn=v.max(2),v.min(2)
    cam=((mn>140)&(mx-mn<62)).astype(np.uint8); n,lb,st,ce=cv2.connectedComponentsWithStats(cam)
    ok=[i for i in range(1,n) if st[i,4]>2500 and abs(ce[i][0]-w*cx)<w*.2 and h*.2<ce[i][1]<h*.62]
    if not ok: return q,0
    s=(lb==max(ok,key=lambda i:st[i,4])).astype(np.uint8); fe=cv2.morphologyEx(s,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)))
    c,_=cv2.findContours(s,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); ch=np.zeros_like(s); cv2.drawContours(ch,c,-1,1,-1)
    esc=((mn<120)).astype(np.uint8); m=((ch==1)&(s==0))|((fe==1)&(esc==1)&(cv2.erode(fe,np.ones((9,9),np.uint8))==1)); m=m.astype(np.uint8)
    n,lb,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((3,3),np.uint8))); k=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>25: k[lb==i]=1
    k=cv2.dilate(k,np.ones((7,7),np.uint8)); return cv2.inpaint(q,k,7,cv2.INPAINT_TELEA),int(k.sum())
KF=((46,482),(52,498),(58,517),(64,546),(70,583),(76,631),(78,652),(80,674),(82,700),(84,727),(86,760),(88,789),(94,786),(100,798),(104,798),(106,790),(108,777),(110,760),(112,733),(114,706),(116,678),(118,647),(120,616),(122,582),(124,548),(126,522),(130,482),(136,465),(142,462))   # altura da logo no clipe terra enquanto ele agacha
def agachado(q,i):
    y=int(np.interp(i,*zip(*KF))); h=int(np.interp(i,(46,76,82,86,104,116,120,124,142),(30,28,23,19,16,17,21,27,30))); a,b,c,d=y-h,y+h,337,460; z=q[a:b,c:d].astype(int); mn=z.min(2)
    k=np.zeros(q.shape[:2],np.uint8); k[a:b,c:d]=((mn<128)|((z[:,:,2]-z[:,:,1])>52)).astype(np.uint8); k=cv2.dilate(k,np.ones((7,7),np.uint8)); v=q.astype(np.float32); l=((v.min(2)>112)&(v.max(2)-v.min(2)<62)&(k==0)).astype(np.float32); l[:,:300]=0; l[:,500:]=0
    B=lambda x:cv2.GaussianBlur(x,(0,0),12); C=lambda x:cv2.GaussianBlur(x,(0,0),30); p=B(l)[:,:,None]; t=(B(v*l[:,:,None])+C(v*l[:,:,None])*.02)/(p+C(l)[:,:,None]*.02+1e-6); g=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.2)[:,:,None]; g=np.minimum(1,g*1.4); return (v*(1-g)+t*g).clip(0,255).astype(np.uint8)   # só tecido claro entra na conta, para não manchar
if __name__=='__main__':
    for n,cx in(('tonto',.5),('terra',.52),('banco',.51)):
        c=cv2.VideoCapture(AQ+n+'.mp4'); L=[]
        while True:
            ok,q=c.read()
            if not ok: break
            L.append(agachado(q,len(L)) if n=='terra' and 44<=len(L)<=142 else limpa(q,cx)[0])
        h,w=L[0].shape[:2]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',AQ+n+'_s.mp4'],stdin=subprocess.PIPE)
        [p.stdin.write(q.tobytes()) for q in L]; p.stdin.close(); p.wait()
        S=[cv2.resize(L[i][int(h*.12):int(h*.66),int(w*.15):int(w*.85)],(150,205)) for i in range(0,len(L),6 if n!='terra' else 6)]
        while len(S)<34: S.append(S[-1]*0)
        cv2.imwrite(f'/tmp/s_{n}.png',np.vstack([np.hstack(S[:17]),np.hstack(S[17:34])]))
