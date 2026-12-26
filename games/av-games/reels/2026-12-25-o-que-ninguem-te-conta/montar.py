#!/usr/bin/env python3
"""Reel 'O que ninguém te conta' v3 — AV Games. 1080x1920, 30 fps.
Narração ElevenLabs cortada em dois pontos para entrar: (A) o narrador do Protocolo Zero (MiniMax) e (B) duas vozes do Boteco."""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
PZ = '/home/claude/protocolo-0-game/'
FI = '/home/claude/boteco-fiado-so-amanha/divulgacao/trailer-instagram/'
AR = 'arashi/marketing/comercial_curto/ARASHI_VANGUARD_comercial_curto.mp4'
BO = 'boteco/marketing/Boteco Simulator - comercial v7 gameplay.mp4'
VOX = 'boteco/game/assets/audio/vox/'
INTRO = PZ + 'assets/av_games_2026-12-01/AV_GAMES_intro_1080p.mp4'
IMG = {
 'lua': PZ + 'assets/biblioteca_oficial/2026-11-26-silas-fase1/cutscenes/silas-nex-saida-lua.png',
 'torre': PZ + 'assets/cenas_repintadas_2026-12-01/FENAKY_cs15c_chegada_torre.png',
 'nave_a': PZ + 'assets/cenas_repintadas_2026-12-01/FENAKY_cs15d_viagem_a.png',
 'nave_b': PZ + 'assets/cenas_repintadas_2026-12-01/FENAKY_cs15d_viagem_b.png',
 'moto': PZ + 'assets/cenas_dono_2026-12-05/MOTO_silas_nex_fuga_nexus_chuva.png',
 'ftw': '/home/claude/ftw-race/assets/previews/cascavel/reta-principal.png',
}
NARR = 'narr/narr5.mp3'; WORDS = 'narr/words5.json'
os.makedirs('seg9', exist_ok=True); os.makedirs('ov9', exist_ok=True)

# cortes na narração (tempo da narração) e amostras inseridas
CUT1, CUT2 = 29.72, 32.18
A = [(PZ + 'jogo_fase1/assets/audio/narr/narr_001.ogg', 'O mundo mudou, e três grandes blocos passaram a disputar o controle do futuro.', 'NARRADOR DO PROTOCOLO ZERO')]
T3 = 'boteco/marketing/Boteco Simulator - trailer vertical v3.mp4'
B6 = 'boteco/marketing/Boteco Simulator - comercial v6 carro do ovo.mp4'
# (arquivo, início, duração, recorte, legenda, quem)
B = [('boteco/marketing/gameplay-reel/esconder_pensao.mp4', 0.0, 10.33, '1060:596:110:40', [(0.0, 'Eu sou um santo. Eu sou um santo.', 'ADILSON · ESCONDIDO DA PENSÃO'), (2.6, 'Bar arrumadinho. Tudo no lugar.', 'SARGENTO MOREIRA'), (5.6, 'TRUCO, marreco! Corre não, sô!', 'SEU FIRMINO'), (8.1, 'Hã? Que gritaria é essa aí?', 'SARGENTO MOREIRA')], None),
     ('boteco/marketing/gameplay-reel/pedreiro.mp4', 0.3, 4.9, '1000:562:280:0', [(0.0, 'Mestre de obra! Nóis vai te pagá... semana que vem.', 'VARDECI · O PEDREIRO')], None)]
PAD = 0.35
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
DA = sum(dur(p) + PAD for p, *_ in A); DB = sum(x[2] + PAD for x in B)
def ab(t):  # tempo da narração -> tempo do vídeo (início de trecho)
    if t < CUT1: return t
    if t < CUT2: return t + DA
    return t + DA + DB
def ab_end(t):  # fim de trecho: um corte exato fica antes da amostra inserida
    if t <= CUT1: return t
    if t <= CUT2: return t + DA
    return t + DA + DB
NARR_END = dur(NARR); TOTAL = ab(NARR_END) + 2.0
A0, B0 = CUT1, ab(CUT2) - DB
print('DA', round(DA,2), 'DB', round(DB,2), 'TOTAL', round(TOTAL,2))

# (t0, t1 em tempo de NARRAÇÃO [ou 'abs' com tempos absolutos], fonte, início na fonte, recorte, título, badge, rótulo)
CA = '1080:1090:0:420'; CB = '1080:620:0:610'; CBX = '1080:990:0:600'
PZM = PZ+'jogo_fase1/revisao/animacao_0312/golpes_casaco_maos_em_jogo.mp4'
GR = PZ+'marketing/gameplay-reel/'
AG = 'arashi/marketing/gameplay-reel/'; CZ = '1000:562'
BG = 'boteco/marketing/gameplay-reel/'; CB2 = '1120:630'
M0, M1 = 44.6, 48.22; MD = (M1 - M0) / 5
SEG = [
 (0.0, 2.84, GR+'casaco_lamina.mp4', 5.5, None, 'CRIEI GAMES SEM\nENTENDER NADA DISSO', None, None),
 (2.84, 6.2, AG+'chefe_entrada.mp4', 0.8, CZ, 'O SEGREDO QUE EU DEMOREI\n6 MESES PRA APRENDER', None, None),
 (6.2, 9.48, BG+'truco.mp4', 0.0, CB2, 'O SEGREDO QUE EU DEMOREI\n6 MESES PRA APRENDER', None, None),
 (9.48, 13.89, FI+'c09.mp4', 1.0, None, 'FERRAMENTAS CERTAS\n+ IA BOA', None, None),
 (13.89, 16.04, 'CODE', 0, None, None, ('CLAUDE', 'Opus · escreve o código'), None),
 (16.04, 18.68, GR+'fuga_cadeia_combate.mp4', 1.0, None, None, ('CLAUDE', 'Opus · escreve o código'), None),
 (18.68, 20.6, AG+'ren_combate.mp4', 3.0, CZ, None, ('GODOT', 'motor do jogo'), None),
 (20.6, 22.72, 'CODE2', 0, None, None, ('GITHUB', 'guarda tudo do projeto'), None),
 (22.72, 24.56, FI+'c05.mp4', 0.3, None, None, ('PIXELLAB', 'arte em pixel'), None),
 (24.56, 27.04, IMG['lua'], 0, None, None, ('CHATGPT', 'imagem de cena'), None),
 (27.04, CUT1, IMG['torre'], 0, None, None, ('MINIMAX', 'voz do narrador'), None),
 ('abs', A0, A0 + DA, GR+'nave.mp4', 0.0, None, None, ('MINIMAX', 'voz do narrador'), None),
 (CUT1, CUT2, BG+'mecanico_desculpa.mp4', 0.0, CB2, None, ('ELEVENLABS', 'voz dos personagens'), None),
] + [('abs', B0 + sum(x[2] + PAD for x in B[:j]), B0 + sum(x[2] + PAD for x in B[:j+1]), x[0], x[1], x[3], None, ('ELEVENLABS', 'voz dos personagens'), None) for j, x in enumerate(B)] + [
 (CUT2, 35.92, GR+'plataforma_castlevania.mp4', 2.6, None, None, ('VERCEL', 'link · joga no celular'), None),
 (35.92, 41.15, BG+'mecanico.mp4', 0.4, CB2, 'PERSONAL TRAINER\nHORAS VAGAS · SÓ NO CELULAR', None, None),
 (41.15, 42.9, GR+'navinha_ou_moto.mp4', 0.5, None, 'HISTÓRIA · PIADAS\nPERSONAGENS: ISSO É MEU', None, None),
 (42.9, M0, BG+'penalti_bebado.mp4', 3.2, '960:540', 'HISTÓRIA · PIADAS\nPERSONAGENS: ISSO É MEU', None, None),
 (M0, M0+MD, AG+'poder_roubado.mp4', 5.0, CZ, None, None, 'ARASHI VANGUARD'),
 (M0+MD, M0+2*MD, BG+'caramelo_espetinho.mp4', 2.2, CB2, None, None, 'BOTECO SIMULATOR'),
 (M0+2*MD, M0+3*MD, GR+'navinha_ou_moto.mp4', 6.0, None, None, None, 'PROTOCOLO ZERO'),
 (M0+3*MD, M0+4*MD, FI+'c06.mp4', 0.2, None, None, None, 'FIADO SÓ AMANHÃ'),
 (M0+4*MD, M1, IMG['ftw'], 0, None, None, None, 'FTW RACE · EM PREPARAÇÃO'),
 ('abs', ab(M1), TOTAL, INTRO, 1.0, None, None, None, None),
]
# normaliza para tempos absolutos
S2 = []
q = lambda t: round(t * FPS) / FPS   # prende cada corte à grade de quadros (senão o concat vai derrapando)
for s in SEG:
    if s[0] == 'abs': S2.append((q(s[1]), q(s[2])) + tuple(s[3:]))
    else: S2.append((q(ab(s[0])), q(ab_end(s[1]))) + tuple(s[2:]))
SEG = S2

F = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(sz, wght=800):
    f = ImageFont.truetype(F, sz); f.set_variation_by_axes([wght]); return f
MONO = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 30)
def run(cmd): subprocess.run(cmd, check=True)

# ---------- 1. segmentos ----------
def seg_video(i, s):
    t0, t1, src, ss, crop, *_ = s; d = t1 - t0; out = f'seg9/{i:02d}.mp4'
    if src in ('CODE', 'CODE2'):
        code_card(d, out, 'boteco/marketing/build_comercial7.py' if src == 'CODE2' else 'arashi/marketing/comercial_curto/montar.py'); return out
    if src.endswith('.png'):
        # imagem inteira (sem distorcer): fundo borrado + zoom lento por recorte proporcional
        n = int(d * FPS)
        vf = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness=-0.3:saturation=0.8[bg];"
              f"[b]scale=iw*1.12:ih*1.12:flags=lanczos,crop=iw/1.12*(1-0.08*n/{n}):ih/1.12*(1-0.08*n/{n}):(iw-ow)/2:(ih-oh)/2,scale={W}:-2:flags=lanczos[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={FPS},format=yuv420p")
        run(['ffmpeg','-v','error','-y','-loop','1','-i',src,'-t',f'{d+0.5:.3f}','-frames:v',str(round(d*FPS)),'-filter_complex',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','18',out])
        return out
    pre = f'crop={crop},' if crop else ''
    # cena do Prefeito no comercial v7 dura só ~3,8 s: estica no tempo (quase parada, só a caixa de fala)
    vf = (f"[0:v]{pre}split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness=-0.25:saturation=0.8[bg];"
          f"[b]scale={W}:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={FPS},format=yuv420p")
    tin = d
    run(['ffmpeg','-v','error','-y','-ss',f'{ss:.3f}','-t',f'{tin:.3f}','-i',src,'-t',f'{d+0.5:.3f}','-frames:v',str(round(d*FPS)),'-filter_complex',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','18',out])
    return out

def code_card(d, out, path):
    src = open(path, encoding='utf8').read().splitlines()[:120]
    lh = 40; img = Image.new('RGB', (W, lh*len(src)+H), (16, 18, 24)); dr = ImageDraw.Draw(img)
    for k, line in enumerate(src):
        col = (120, 200, 255) if line.strip().startswith(('def','import','from','for','if')) else (200, 205, 215)
        if line.strip().startswith('#'): col = (110, 160, 110)
        dr.text((60, H//2 + k*lh), line[:52], font=MONO, fill=col)
    img.save('/tmp/code.png'); n = int(d*FPS); speed = (lh*len(src)) / n
    run(['ffmpeg','-v','error','-y','-loop','1','-i','/tmp/code.png','-t',f'{d+0.5:.3f}','-frames:v',str(round(d*FPS)),'-vf',f"crop={W}:{H}:0:'min(n*{speed:.3f},ih-{H})',format=yuv420p",'-r',str(FPS),'-an','-c:v','libx264','-preset','veryfast','-crf','18',out])

def exact(i, s, p):
    """garante exatamente round(d*FPS) quadros: concat sem derrapar em relação ao áudio"""
    N = round((s[1] - s[0]) * FPS)
    n = int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip() or 0)
    if n == N: return p
    q = p.replace('.mp4', '_x.mp4')
    run(['ffmpeg','-v','error','-y','-i',p,'-vf',f'tpad=stop_mode=clone:stop={max(0,N-n)+2},fps={FPS}','-frames:v',str(N),'-an','-c:v','libx264','-preset','veryfast','-crf','18',q])
    return q
parts = [exact(i, s, seg_video(i, s)) for i, s in enumerate(SEG)]
open('seg9/list.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg9/list.txt','-c','copy','base9.mp4'])

# ---------- 2. overlays ----------
def shadow_text(dr, xy, txt, f, fill, anchor='ma', stroke=10):
    dr.text(xy, txt, font=f, fill=(0,0,0), anchor=anchor, stroke_width=stroke, stroke_fill=(0,0,0))
    dr.text(xy, txt, font=f, fill=fill, anchor=anchor)
def title_png(txt, name):
    img = Image.new('RGBA', (W, 420), (0,0,0,0)); dr = ImageDraw.Draw(img); y = 60
    for k, l in enumerate(txt.split('\n')):
        sz = 88
        while sz > 40 and dr.textlength(l, font=font(sz)) > W - 100: sz -= 4
        shadow_text(dr, (W//2, y), l, font(sz), (255, 214, 0) if k == 0 else (255,255,255)); y += sz + 22
    img.save(name)
def label_png(txt, name):
    img = Image.new('RGBA', (W, 200), (0,0,0,0)); dr = ImageDraw.Draw(img)
    sz = 64
    while dr.textlength(txt, font=font(sz)) > W - 160: sz -= 4
    f = font(sz); tw = dr.textlength(txt, font=f); x0 = (W - tw)//2 - 40
    dr.rounded_rectangle((x0, 40, x0+tw+80, 150), 28, fill=(0,0,0,200), outline=(255,214,0,255), width=5)
    dr.text((W//2, 95), txt, font=f, fill=(255,255,255), anchor='mm'); img.save(name)
def badge_png(tool, sub, name):
    img = Image.new('RGBA', (W, 300), (0,0,0,0)); dr = ImageDraw.Draw(img)
    f1 = font(76, 900); f2 = font(40, 600)
    tw = max(dr.textlength(tool, font=f1), dr.textlength(sub, font=f2)) + 120; x0 = (W - tw)//2
    dr.rounded_rectangle((x0, 20, x0+tw, 260), 40, fill=(12, 12, 16, 225), outline=(255,255,255,230), width=6)
    dr.rounded_rectangle((x0+28, 70, x0+104, 146), 18, fill=(255,214,0,255))
    dr.text((x0+130, 108), tool, font=f1, fill=(255,255,255), anchor='lm')
    dr.text((x0+130, 200), sub, font=f2, fill=(255,214,0), anchor='lm'); img.save(name)
def speaker_png(quem, name):
    img = Image.new('RGBA', (W, 120), (0,0,0,0)); dr = ImageDraw.Draw(img)
    f = font(40, 800); tw = dr.textlength(quem, font=f); x0 = (W - tw)//2 - 30
    dr.rounded_rectangle((x0, 20, x0+tw+60, 100), 20, fill=(224, 75, 42, 235), outline=(0,0,0,255), width=4)
    dr.text((W//2, 60), quem, font=f, fill=(255,255,255), anchor='mm'); img.save(name)

ovs = []
for i, s in enumerate(SEG):
    t0, t1, src, ss, crop, title, badge, label = s
    if title:
        p = f'ov9/t{i}.png'; title_png(title, p); ovs.append((p, 0, 120, t0, t1))
    if label:
        p = f'ov9/l{i}.png'; label_png(label, p); ovs.append((p, 0, 1300, t0, t1))
    if badge:
        p = f'ov9/b{i}.png'
        if not os.path.exists(p): badge_png(badge[0], badge[1], p)
        ovs.append((p, 0, 1250, t0, t1))
img = Image.new('RGBA', (W, 420), (0,0,0,0)); dr = ImageDraw.Draw(img)
shadow_text(dr, (W//2, 40), 'QUER JOGAR DE GRAÇA?', font(70), (255,255,255))
shadow_text(dr, (W//2, 160), 'COMENTA', font(96, 900), (255,214,0))
shadow_text(dr, (W//2, 280), 'SEGREDO', font(120, 900), (255,214,0))
img.save('ov9/cta.png'); ovs.append(('ov9/cta.png', 0, 1150, ab(M1), TOTAL))
img = Image.new('RGBA', (W, 80), (0,0,0,0)); dr = ImageDraw.Draw(img)
shadow_text(dr, (W-40, 40), '@_avgames', font(34, 700), (255,255,255), anchor='rm', stroke=5)
img.save('ov9/wm.png'); ovs.append(('ov9/wm.png', 0, 1830, 0, TOTAL))

# legendas: narração (tempos mapeados) + amostras (linha inteira, em 2 linhas se precisar)
fcap = font(58, 800)
def cap_png(txt, name, lines=1):
    img = Image.new('RGBA', (W, 120*lines), (0,0,0,0)); dr = ImageDraw.Draw(img)
    if lines == 1: shadow_text(dr, (W//2, 60), txt, fcap, (255,255,255), anchor='mm', stroke=8)
    else:
        ws = txt.split(); half = len(ws)//2 + 1
        for k, l in enumerate([' '.join(ws[:half]), ' '.join(ws[half:])]):
            f = fcap; sz = 58
            while dr.textlength(l, font=font(sz, 800)) > W - 60: sz -= 3
            shadow_text(dr, (W//2, 60 + k*110), l, font(sz, 800), (255,214,0), anchor='mm', stroke=8)
    img.save(name)
words = [w for w in json.load(open(WORDS)) if w['type'] == 'word']
chunks, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) >= 5 or w['text'][-1] in '.,…?:!': chunks.append(cur); cur = []
if cur: chunks.append(cur)
for k, c in enumerate(chunks):
    txt = ' '.join(x['text'] for x in c).replace('…', '...'); p = f'ov9/c{k:02d}.png'; cap_png(txt, p)
    t0 = c[0]['start']; t1 = chunks[k+1][0]['start'] if k+1 < len(chunks) else c[-1]['end'] + 0.6
    if t0 < CUT1 <= t1: t1 = CUT1
    if t0 < CUT2 <= t1: t1 = CUT2
    ovs.append((p, 0, 1690, ab(t0), ab(t1 - 0.01)))
t = A0
for j, (p, txt, quem) in enumerate(A):
    d = dur(p); cap_png(txt, f'ov9/sa{j}.png', 2); speaker_png(quem, f'ov9/qa{j}.png')
    ovs.append((f'ov9/sa{j}.png', 0, 1600, t, t + d + PAD)); ovs.append((f'ov9/qa{j}.png', 0, 1515, t, t + d + PAD)); t += d + PAD
t = B0
for j, (p, ss_, d, crop_, lines, _q) in enumerate(B):
    for m, (off, txt, quem) in enumerate(lines):
        t0 = t + off; t1 = t + (lines[m+1][0] if m+1 < len(lines) else d + PAD)
        cap_png(txt, f'ov9/sb{j}_{m}.png', 2); speaker_png(quem, f'ov9/qb{j}_{m}.png')
        ovs.append((f'ov9/sb{j}_{m}.png', 0, 1600, t0, t1)); ovs.append((f'ov9/qb{j}_{m}.png', 0, 1515, t0, t1))
    t += d + PAD

# ---------- 3. composição ----------
inputs = ['-i', 'base9.mp4']; fc = ''; last = '[0:v]'
for k, (p, x, y, t0, t1) in enumerate(ovs):
    inputs += ['-i', p]
    fc += f"{last}[{k+1}:v]overlay={x}:{y}:enable='between(t,{t0:.3f},{t1:.3f})'[v{k}];"; last = f'[v{k}]'
run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc.rstrip(';'),'-map',last,'-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','video9_mudo.mp4'])

# ---------- 4. áudio: narração cortada + amostras + música ----------
def sil(d): return f"anullsrc=r=44100:cl=stereo:d={d:.3f}"
pieces = []  # filtros que geram [pN]
ins = ['-i', NARR] + sum([['-i', p] for p, *_ in A], []) + sum([['-ss', f'{x[1]:.3f}', '-t', f'{x[2]:.3f}', '-i', x[0]] for x in B], [])
k = 0; labs = []
def piece(expr):
    global k; labs.append(f'[p{k}]'); r = expr + f'[p{k}]'; k += 1; return r
fa = [piece(f"[0:a]atrim=0:{CUT1},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo")]
idx = 1
for p, *_ in A:
    fa.append(piece(f"[{idx}:a]aformat=sample_rates=44100:channel_layouts=stereo,apad=pad_dur={PAD}")); idx += 1
fa.append(piece(f"[0:a]atrim={CUT1}:{CUT2},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo"))
for x in B:
    fa.append(piece(f"[{idx}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=1.6,apad=pad_dur={PAD}")); idx += 1
fa.append(piece(f"[0:a]atrim={CUT2},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo"))
fa.append(''.join(labs) + f"concat=n={len(labs)}:v=0:a=1,adelay=200|200,apad[voz]")
run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fa),'-map','[voz]','-t',f'{TOTAL:.3f}','voz9.wav'])
run(['ffmpeg','-v','error','-y','-i',AR,'-vn','-af','volume=0.22,afade=t=in:d=1','-t','28','musica.wav'])
run(['ffmpeg','-v','error','-y','-i','video9_mudo.mp4','-i','voz9.wav','-stream_loop','-1','-i','musica.wav',
     '-filter_complex', f"[2:a]atrim=0:{TOTAL},volume='if(between(t,{A0},{A0+DA})+between(t,{B0},{B0+DB}),0.45,1)':eval=frame,afade=t=out:st={TOTAL-2}:d=2[m];[1:a][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[a]",
     '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','AV Games - O que ninguem te conta v9.mp4'])
print('ok', round(TOTAL, 2))
