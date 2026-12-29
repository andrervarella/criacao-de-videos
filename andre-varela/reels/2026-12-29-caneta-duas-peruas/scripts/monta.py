import subprocess,sys,os,json
AQ=os.path.dirname(os.path.abspath(__file__))
def parte(k):
    from cena import quadro,N,FPS; a,b=k*N//2,(k+1)*N//2; o=f'/tmp/p{k}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(quadro(n).tobytes())
    p.stdin.close(); assert p.wait()==0; return o
if len(sys.argv)>1: parte(int(sys.argv[1])); sys.exit()
if __name__=='__main__':
    ps=[subprocess.run([sys.executable,__file__,str(k)],check=True) and f'/tmp/p{k}.mp4' for k in (0,1)];   # uma parte por vez, para caber na memória
    open('/tmp/l.txt','w').write(''.join(f"file '{p}'\n" for p in ps))
    subprocess.run([sys.executable,AQ+'/som.py'],check=True)
    I=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1].split('I:')[1].split('LUFS')[0]
    o=AQ+'/../'+json.load(open(AQ+'/../config.json'))['saida']+'-1080x1920.mp4'; e=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/l.txt']; v=['-c:v','libx264','-preset','slow','-b:v','6500k','-maxrate','14M','-bufsize','20M','-pix_fmt','yuv420p','-passlogfile','/tmp/pl']
    subprocess.run(e+v+['-pass','1','-an','-f','null','-'],check=True)
    subprocess.run(e+['-i','/tmp/mix.wav']+v+['-pass','2','-af',f'volume={-14-float(I)}dB,alimiter=limit=0.84:level=false','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o],check=True)
