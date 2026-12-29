# O MiniMax colou 3 estrelas amarelas paradas no clipe tonto: troca pelo fundo do primeiro quadro
import cv2,numpy as np,subprocess,os
p=os.path.dirname(os.path.abspath(__file__))+'/../clipes/tonto.mp4'; c=cv2.VideoCapture(p); L=[]
while True:
    ok,q=c.read()
    if not ok: break
    L.append(q)
h,w=L[0].shape[:2]; m=np.zeros((h,w),np.uint8)
am=lambda q:((q[:,:,2]>215)&(q[:,:,1]>180)&(q[:,:,0]<90)).astype(np.uint8)
ac=sum(am(q).astype(int) for q in L[len(L)//2:]); m=((ac>len(L)//4)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,lb,st,_=cv2.connectedComponentsWithStats(m)
cx=[]
for i in range(1,n):
    if st[i,4]>250: x,y,a,b=st[i,:4]; e=int(max(a,b)*.55)+4; cx.append((max(0,x-e//2),max(0,y-e//2),min(w,x+a+e//2),min(h,y+b+e//2)))
print(w,h,cx); M=np.zeros((h,w),np.float32); [cv2.rectangle(M,(a,b),(c_,d),1,-1) for a,b,c_,d in cx]; M=cv2.GaussianBlur(M,(0,0),3)[:,:,None]
pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','/tmp/tonto2.mp4'],stdin=subprocess.PIPE)
for q in L: pr.stdin.write((q*(1-M)+L[0]*M).astype(np.uint8).tobytes())
pr.stdin.close(); pr.wait(); os.replace('/tmp/tonto2.mp4',p)
