#!/usr/bin/env python3
"""Reel 'O que ninguém te conta' — AV Games. 1080x1920, 30 fps.
Fontes: comerciais já existentes nos repos (recortadas sem os textos antigos) + narração ElevenLabs."""
import json, os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
PZ = '/home/claude/protocolo-0-game/'
AR = 'arashi/marketing/comercial_curto/ARASHI_VANGUARD_comercial_curto.mp4'
BO = 'boteco/marketing/Boteco Simulator - comercial v7 gameplay.mp4'
INTRO = PZ + 'assets/av_games_2026-12-01/AV_GAMES_intro_1080p.mp4'
MOTO = PZ + 'assets/cenas_dono_2026-12-05/MOTO_silas_nex_fuga_nexus_chuva.png'
os.makedirs('seg', exist_ok=True); os.makedirs('ov', exist_ok=True)

# (t0, t1, fonte, início na fonte, recorte "w:h:x:y" ou None, título, badge, legenda-pequena)
SEG = [
 (0.0, 4.4, AR, 20.3, '1080:1090:0:420', 'CRIEI GAMES\nSEM SABER PROGRAMAR', None, None),
 (4.4, 8.2, PZ+'jogo_fase1/revisao/animacao_0312/golpes_casaco_lamina_em_jogo.mp4', 2.0, None, 'O QUE NINGUÉM\nTE CONTA', None, None),
 (8.2, 12.2, BO, 16.4, '1080:620:0:610', 'PERSONAL TRAINER\nHORAS VAGAS · SÓ NO CELULAR', None, None),
 (12.2, 13.4, AR, 10.0, '1080:1090:0:420', None, None, 'ARASHI VANGUARD'),
 (13.4, 14.6, BO, 25.0, '1080:620:0:610', None, None, 'BOTECO SIMULATOR'),
 (14.6, 15.8, PZ+'jogo_fase1/revisao/animacao_0312/corrida_presidiario_em_jogo.mp4', 0.8, None, None, None, 'PROTOCOLO ZERO'),
 (15.8, 18.6, BO, 49.0, '1080:990:0:600', 'FERRAMENTAS CERTAS\n+ IA BOA', None, None),
 (18.6, 21.0, 'CODE', 0, None, None, ('CLAUDE', 'Opus · escreve o código'), None),
 (21.0, 23.6, PZ+'jogo_fase1/revisao/animacao_0312/golpes_casaco_maos_em_jogo.mp4', 3.0, None, None, ('CLAUDE', 'Opus · escreve o código'), None),
 (23.6, 25.5, AR, 12.0, '1080:1090:0:420', None, ('GODOT', 'motor do jogo'), None),
 (25.5, 27.8, 'CODE2', 0, None, None, ('GITHUB', 'guarda tudo do projeto'), None),
 (27.8, 29.7, PZ+'jogo_fase1/revisao/animacao_0312/golpes_presidiario_em_jogo.mp4', 2.0, None, None, ('PIXELLAB', 'arte em pixel'), None),
 (29.7, 32.5, MOTO, 0, None, None, ('CHATGPT', 'imagem de cena'), None),
 (32.5, 34.5, AR, 0.3, '1080:1090:0:420', None, ('MINIMAX', 'voz do narrador'), None),
 (34.5, 36.9, BO, 32.6, '1080:990:0:600', None, ('ELEVENLABS', 'voz dos personagens'), None),
 (36.9, 40.4, AR, 16.0, '1080:1090:0:420', None, ('VERCEL', 'link · joga no celular'), None),
 (40.4, 44.3, BO, 44.4, '1080:990:0:600', 'HISTÓRIA · PIADAS\nPERSONAGENS: ISSO É MEU', None, None),
 (44.3, 47.3, PZ+'jogo_fase1/assets/cutscenes_hf/jorge/JC-01_video_v1.mp4', 0.0, None, 'INSPIRAÇÃO NOS CLÁSSICOS\nRESULTADO ÚNICO', None, None),
 (47.3, 52.8, INTRO, 1.0, None, None, None, None),
]
TOTAL = SEG[-1][1]

F = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(sz, wght=800):
    f = ImageFont.truetype(F, sz); f.set_variation_by_axes([wght]); return f
MONO = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 30)

def run(cmd): subprocess.run(cmd, check=True)

# ---------- 1. segmentos ----------
def seg_video(i, s):
    t0, t1, src, ss, crop, *_ = s; d = t1 - t0; out = f'seg/{i:02d}.mp4'
    if src in ('CODE', 'CODE2'):
        code_card(d, out, 'boteco/marketing/build_comercial7.py' if src == 'CODE2' else 'arashi/marketing/comercial_curto/montar.py'); return out
    if src.endswith('.png'):
        # Ken Burns lento na pintura
        vf = (f"scale=2160:-1,zoompan=z='1+0.0015*in':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(d*FPS)}:s={W}x{H}:fps={FPS},"
              f"format=yuv420p")
        run(['ffmpeg','-v','error','-y','-loop','1','-i',src,'-t',f'{d:.3f}','-vf',vf,'-r',str(FPS),'-an','-c:v','libx264','-preset','veryfast','-crf','18',out])
        return out
    pre = f'crop={crop},' if crop else ''
    vf = (f"[0:v]{pre}split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness=-0.25:saturation=0.8[bg];"
          f"[b]scale={W}:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={FPS},format=yuv420p")
    run(['ffmpeg','-v','error','-y','-ss',f'{ss:.3f}','-i',src,'-t',f'{d:.3f}','-filter_complex',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','18',out])
    return out

def code_card(d, out, path):
    """Painel escuro com código real do repositório rolando (ideia: 'o Claude escreve o código')."""
    src = open(path, encoding='utf8').read().splitlines()[:120]
    lh = 40; img = Image.new('RGB', (W, lh*len(src)+H), (16, 18, 24)); dr = ImageDraw.Draw(img)
    for k, line in enumerate(src):
        col = (120, 200, 255) if line.strip().startswith(('def','import','from','for','if')) else (200, 205, 215)
        if line.strip().startswith('#'): col = (110, 160, 110)
        dr.text((60, H//2 + k*lh), line[:52], font=MONO, fill=col)
    img.save('/tmp/code.png')
    n = int(d*FPS); speed = (lh*len(src)) / n
    vf = f"crop={W}:{H}:0:'min(n*{speed:.3f},ih-{H})',format=yuv420p"
    run(['ffmpeg','-v','error','-y','-loop','1','-i','/tmp/code.png','-t',f'{d:.3f}','-vf',vf,'-r',str(FPS),'-an','-c:v','libx264','-preset','veryfast','-crf','18',out])

parts = [seg_video(i, s) for i, s in enumerate(SEG)]
open('seg/list.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg/list.txt','-c','copy','base.mp4'])

# ---------- 2. overlays ----------
def shadow_text(dr, xy, txt, f, fill, anchor='ma', stroke=10):
    dr.text(xy, txt, font=f, fill=(0,0,0), anchor=anchor, stroke_width=stroke, stroke_fill=(0,0,0))
    dr.text(xy, txt, font=f, fill=fill, anchor=anchor)

def title_png(txt, name):
    img = Image.new('RGBA', (W, 420), (0,0,0,0)); dr = ImageDraw.Draw(img)
    lines = txt.split('\n'); y = 60
    for k, l in enumerate(lines):
        sz = 88
        while sz > 40 and dr.textlength(l, font=font(sz)) > W - 100: sz -= 4
        f = font(sz)
        shadow_text(dr, (W//2, y), l, f, (255, 214, 0) if k == 0 else (255,255,255)); y += sz + 22
    img.save(name)

def label_png(txt, name):
    img = Image.new('RGBA', (W, 200), (0,0,0,0)); dr = ImageDraw.Draw(img)
    f = font(64); tw = dr.textlength(txt, font=f)
    x0 = (W - tw)//2 - 40
    dr.rounded_rectangle((x0, 40, x0+tw+80, 150), 28, fill=(0,0,0,200), outline=(255,214,0,255), width=5)
    dr.text((W//2, 95), txt, font=f, fill=(255,255,255), anchor='mm'); img.save(name)

def badge_png(tool, sub, name):
    img = Image.new('RGBA', (W, 300), (0,0,0,0)); dr = ImageDraw.Draw(img)
    f1 = font(76, 900); f2 = font(40, 600)
    tw = max(dr.textlength(tool, font=f1), dr.textlength(sub, font=f2)) + 120
    x0 = (W - tw)//2
    dr.rounded_rectangle((x0, 20, x0+tw, 260), 40, fill=(12, 12, 16, 225), outline=(255,255,255,230), width=6)
    dr.rounded_rectangle((x0+28, 70, x0+104, 146), 18, fill=(255,214,0,255))  # marcador amarelo (sem logo de terceiros)
    dr.text((x0+130, 108), tool, font=f1, fill=(255,255,255), anchor='lm')
    dr.text((x0+130, 200), sub, font=f2, fill=(255,214,0), anchor='lm'); img.save(name)

ovs = []  # (png, x, y, t0, t1)
for i, s in enumerate(SEG):
    t0, t1, src, ss, crop, title, badge, label = s
    if title:
        p = f'ov/t{i}.png'; title_png(title, p); ovs.append((p, 0, 120, t0, t1))
    if label:
        p = f'ov/l{i}.png'; label_png(label, p); ovs.append((p, 0, 1300, t0, t1))
    if badge:
        p = f'ov/b{i}.png'
        if not os.path.exists(p): badge_png(badge[0], badge[1], p)
        ovs.append((p, 0, 1250, t0, t1))
# CTA final
img = Image.new('RGBA', (W, 420), (0,0,0,0)); dr = ImageDraw.Draw(img)
shadow_text(dr, (W//2, 40), 'QUER JOGAR DE GRAÇA?', font(70), (255,255,255))
shadow_text(dr, (W//2, 160), 'COMENTA', font(96, 900), (255,214,0))
shadow_text(dr, (W//2, 280), 'SEGREDO', font(120, 900), (255,214,0))
img.save('ov/cta.png'); ovs.append(('ov/cta.png', 0, 1150, 47.3, TOTAL))
# marca d'água
img = Image.new('RGBA', (W, 80), (0,0,0,0)); dr = ImageDraw.Draw(img)
shadow_text(dr, (W-40, 40), '@_avgames', font(34, 700), (255,255,255), anchor='rm', stroke=5)
img.save('ov/wm.png'); ovs.append(('ov/wm.png', 0, 1830, 0, TOTAL))

# legendas sincronizadas (3-4 palavras, cortando nas pontuações)
words = [w for w in json.load(open('narr/words.json')) if w['type'] == 'word']
chunks, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) >= 5 or w['text'][-1] in '.,…?:!':
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
fcap = font(58, 800)
for k, c in enumerate(chunks):
    txt = ' '.join(x['text'] for x in c).replace('…', '...')
    img = Image.new('RGBA', (W, 120), (0,0,0,0)); dr = ImageDraw.Draw(img)
    shadow_text(dr, (W//2, 60), txt, fcap, (255,255,255), anchor='mm', stroke=8)
    p = f'ov/c{k:02d}.png'; img.save(p)
    t0 = c[0]['start']; t1 = chunks[k+1][0]['start'] if k+1 < len(chunks) else c[-1]['end'] + 0.6
    ovs.append((p, 0, 1690, t0, t1))

# ---------- 3. composição + áudio ----------
inputs = ['-i', 'base.mp4']
fc = ''; last = '[0:v]'
for k, (p, x, y, t0, t1) in enumerate(ovs):
    inputs += ['-i', p]
    fc += f"{last}[{k+1}:v]overlay={x}:{y}:enable='between(t,{t0:.3f},{t1:.3f})'[v{k}];"; last = f'[v{k}]'
fc = fc.rstrip(';')
run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc,'-map',last,'-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','video_mudo.mp4'])

# música: trilha do próprio comercial do Arashi (música do jogo), baixa, com fade
run(['ffmpeg','-v','error','-y','-i',AR,'-vn','-af','volume=0.22,afade=t=in:d=1','-t','28','musica.wav'])
run(['ffmpeg','-v','error','-y','-i','video_mudo.mp4','-i','narr/narr.mp3','-stream_loop','-1','-i','musica.wav',
     '-filter_complex', f"[1:a]adelay=200|200,apad[n];[2:a]atrim=0:{TOTAL},afade=t=out:st={TOTAL-2}:d=2[m];[n][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[a]",
     '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',
     'AV Games - O que ninguem te conta.mp4'])
print('ok', TOTAL)
