# Tira as marcações de entonação ([calm] etc.) da lista de palavras e acerta o início da palavra seguinte. Uso: entrada.mp3 palavras.json saida.json
import json,sys,subprocess,numpy as np
mp3,jin,jout=sys.argv[1:]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mp3,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); r=[]; ini=None
for w in json.load(open(jin)):
    if '[' in w['text'] or ']' in w['text']: ini=w['start'] if ini is None else ini; continue
    if ini is not None:
        t=max(ini,w['start']-.4)
        while t<w['start'] and 20*np.log10(np.sqrt(np.mean(x[int(t*16000):int(t*16000)+160]**2))+1e-9)<-42: t+=.01
        w['start']=round(t,3); ini=None
    r.append(w)
json.dump(r,open(jout,'w'),ensure_ascii=False)
