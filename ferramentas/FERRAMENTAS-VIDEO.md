# Ferramentas gratuitas de vídeo (HyperFrames, FFmpeg, Whisper, yt-dlp)

Vale para **Claude, ChatGPT e Codex**. Complementa os PLAYBOOKs (não substitui).
Adotadas em 29/11/2026, depois de testadas.

## Resumo

| Ferramenta | Para que serve aqui | Custo | Status |
|---|---|---|---|
| **HyperFrames** (HeyGen) | Vídeo e motion feitos em HTML: aberturas, vinhetas com a logo, textos animados, legendas animadas, trailers de jogo | Grátis (Apache 2.0). App Studio Pro é opcional e pago | ✅ Adotada. Render testado (1080x1920) |
| **FFmpeg** | Cortar, juntar, converter, comprimir, extrair áudio/frames, queimar legenda | Grátis (código aberto) | ✅ Já era usado; vira padrão |
| **Whisper** (OpenAI) via `faster-whisper` | Transcrever fala em português → legenda `.srt`/`.vtt` e tempo de cada palavra | Grátis (MIT), roda local, sem API paga | ✅ Adotada (automação no GitHub) |
| **yt-dlp** | Baixar vídeo de referência para **estudar** (ritmo, cortes, ganchos) | Grátis (Unlicense) | ⚠️ Só uso pessoal/estudo, fora deste repo |

## Automações prontas neste repositório (rodam na nuvem do GitHub, grátis)

### 1. Legenda automática (Whisper)
- Suba o vídeo ou áudio numa pasta chamada `para-legendar/` dentro do post.
  Ex.: `andre-varela/posts/2026-12-01-agachamento/para-legendar/corte.mp4`
- Em poucos minutos aparecem ao lado: `corte.srt`, `corte.vtt`, `corte.txt` e `corte.palavras.json` (tempo de cada palavra, para legenda animada).
- Workflow: `.github/workflows/ferramentas-legendas-whisper.yml`. Script: `ferramentas/scripts/legendar.py`.
- Modelo padrão `large-v3-turbo` (melhor qualidade em português). `small` é mais rápido.
- **Sempre revisar** nomes próprios, termos técnicos (ex.: "RIR", "hipertrofia") e gírias antes de postar.

### 2. Render HyperFrames
- Cada vídeo é uma pasta dentro de uma pasta `hyperframes/`.
  Ex.: `andre-varela/hyperframes/abertura-v1-1080x1920/index.html`
- Ao subir ou alterar o `index.html`, o MP4 sai em `<projeto>/render/<projeto>.mp4`, já com link público.
- Workflow: `.github/workflows/ferramentas-render-hyperframes.yml`.
- Projeto-modelo testado: `ferramentas/testes/hyperframes/teste-av-1080x1920/` (logo AV + frase + barra vermelha).

## Qual usar em cada etapa (plano A → B → C)

Regra: começar pela **A**. Se ela falhar (erro, sem crédito, recusa, limite do plano ou qualidade ruim), passar para a **B**, depois **C**, sem parar o trabalho. Anotar no PLAYBOOK quando uma ferramenta falhar ou se sair melhor, para a ordem ir se ajustando.

| Etapa | A (primeira escolha) | B (se A falhar) | C (último recurso) |
|---|---|---|---|
| Pauta e tendências | vidIQ (`trending_videos`, `outliers`, `instagram_tiktok_outlier_search`, `keyword_research`) | Pesquisa web (Exa/notícias do dia) | Metricool (Insights do próprio perfil) |
| Achar o melhor momento de vídeo longo/live | vidIQ `video_watch` | AI Producer (OpusClip) transcrição | Whisper (pasta `para-legendar/`) + leitura do .txt |
| Baixar vídeo para trabalhar | AI Producer `start_link_download` (até 30 min) | vidIQ `edit_media` (`trim_media` direto do YouTube) | yt-dlp no PC do André (só estudo) |
| Cortar trechos | vidIQ `trim_media` / `cut_media` | FFmpeg (aqui ou no GitHub) | AI Producer |
| Transcrição / arquivo de legenda (.srt) | Whisper (grátis, sem limite) | vidIQ `transcribe_media` | AI Producer |
| Legenda queimada estilizada (Reels) | AI Producer `build_captions` | vidIQ `compose` com `captions` | Whisper + HyperFrames (legenda animada) ou FFmpeg (legenda simples) |
| Montar com moldura/layout (GTA v6) | vidIQ `compose` (`layout: fit`, áudio original) | FFmpeg (overlay da moldura) | HyperFrames |
| Abertura, vinheta, texto animado, carrossel animado, trailer de jogo | HyperFrames (grátis, controle total da marca) | vidIQ `motion_graphics` | Canva |
| Narração | Voz do André / ElevenLabs | Fenaky | vidIQ `voiceover` (só 4 vozes pt-BR, fraco) |
| Música | Suno (licenciada, plano pago) | vidIQ `generate_music` | Fenaky Music / PixelLab (jogos) |
| Cenas geradas por IA | Google Flow (créditos) | Fenaky (Muse/Ninja) | vidIQ `generate_video` |
| Capa / thumbnail | vidIQ `generate_thumbnail` + `score_thumbnail` | Canva | Imagem no ChatGPT |
| Conferência antes de postar (sempre) | FFmpeg: extrair quadros e checar tamanho/duração | vidIQ `media_file_info` | — |
| Publicação e agenda | Segue o PLAYBOOK de cada conta (Metricool / Windsor / vidIQ) | — | — |

Custos: Whisper, FFmpeg, HyperFrames e yt-dlp são grátis. vidIQ gasta créditos do plano Max (mensais). AI Producer (OpusClip) é gratuito por tempo limitado. Antes de gastar crédito pago fora do comum (vídeo de IA, render na nuvem), avisar o André.

## Exemplos rápidos

- **Reels com fala do André:** Whisper (legenda) → FFmpeg (corte) → HyperFrames ou OpusClip (legenda animada + vinheta).
- **Cortes GTA Loucura:** FFmpeg para cortar/encaixar no modelo v6; Whisper para legendar a fala do streamer. Manter crédito na tela.
- **Abertura, vinheta, carrossel animado, trailer de jogo (Steam):** HyperFrames.
- **Estudo de referência:** yt-dlp para baixar e analisar; nunca repostar.

## Comandos úteis (FFmpeg)

```bash
# Cortar de 00:12 a 00:42 sem perder qualidade
ffmpeg -ss 00:00:12 -to 00:00:42 -i in.mp4 -c:v libx264 -crf 20 -preset veryfast -c:a aac corte.mp4
# Vertical 1080x1920 com fundo desfocado
ffmpeg -i in.mp4 -filter_complex "[0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20[bg];[0]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:a copy vertical.mp4
# Queimar legenda .srt no vídeo
ffmpeg -i in.mp4 -vf "subtitles=in.srt:force_style='FontName=DejaVu Sans,FontSize=14,Outline=2,MarginV=160'" -c:a copy legendado.mp4
# Extrair áudio para o Whisper
ffmpeg -i in.mp4 -vn -ac 1 -ar 16000 audio.wav
```

## Regras

1. **yt-dlp:** nada baixado de terceiros entra neste repositório público, nem é repostado como se fosse nosso. Instagram e TikTok proíbem download nos termos de uso; use só para estudo. Cortes de streamer seguem o PLAYBOOK do GTA Loucura (crédito na tela).
2. **HyperFrames:** pode usar com Claude Code/Codex (skills locais: `npx skills add heygen-com/hyperframes`) e com o conector "HyperFrames by HeyGen" no ChatGPT/Claude.ai. No Claude Code o conector só lê projetos; quem cria é a skill/CLI local.
3. **Nomes e pastas:** seguir o `CLAUDE.md` (minúsculas, hífen, versão e tamanho).
4. **Nada é pago** nesta etapa. O HyperFrames Pro (US$ 25/mês) e o render na nuvem da HeyGen só com ok do André.

## Para o ChatGPT (copiar como instrução fixa)

> Nas tarefas de vídeo do André (AV, GTA Loucura e trailers de jogos), siga a tabela "Qual usar em cada etapa (plano A → B → C)" de `ferramentas/FERRAMENTAS-VIDEO.md` no repositório `andrervarella/criacao-de-videos`. Comece sempre pela ferramenta A da etapa; se falhar (erro, sem crédito, recusa, limite ou qualidade ruim), passe para a B e depois para a C, sem parar o trabalho, e registre no PLAYBOOK o que falhou. Use juntas as ferramentas pagas que já temos (vidIQ, OpusClip/AI Producer, Canva, Fenaky, ElevenLabs, Suno, Google Flow, Metricool, Windsor) e as gratuitas (HyperFrames, FFmpeg, Whisper e yt-dlp, este só para estudo e nunca para repostar). Antes de postar, conferir sempre os quadros do vídeo. Nada pago fora do comum sem o ok do André.
