# Skills de vídeo e conteúdo recomendadas (04/12/2026)

Complementa `FERRAMENTAS-VIDEO.md` (HyperFrames, FFmpeg, Whisper e yt-dlp já adotados). Vale para Claude, ChatGPT e Codex.
Existência conferida no GitHub em 04/12/2026; **ainda não testadas no nosso fluxo**. Ler o SKILL.md antes de instalar. Tudo grátis. Recomendação, não regra: se não ajudar, largue e anote no PLAYBOOK.

| Ferramenta | Repositório | Onde entra no plano A→B→C |
|---|---|---|
| ffmpeg-skill | `kajisho5/ffmpeg-skill` | ~41 ferramentas FFmpeg locais + MCP (corte, legenda, reenquadrar, volume/loudness, export por plataforma). Usar na etapa **Conferência antes de postar** (duração, tamanho, volume) e como B em **Cortar trechos**. |
| Claude Shorts | `AgriciDaniel/claude-shorts` | Vídeo longo/live → cortes verticais com legenda animada (Remotion). Reserva grátis do OpusClip para **GTA Loucura** e devlogs do **AV Games**. |
| Motion Skills | `iart-ai/motion-skills` | Texto cinético, explainers, Reels animados. Alternativa ao HyperFrames para vinhetas e carrosséis animados. |
| Ghost Editor | `kurbaitaev/ghost-editor` | Gravação crua falando → Reel pronto (19 estilos). Ideal para o Instagram **André Varela** (ele falando dá mais views). Segundo o post de divulgação, renderiza no Mac: deixar para quando houver computador. |
| last30days | `mvanhorn/last30days-skill` | Pauta: o que o público falou nos últimos 30 dias (Reddit, X, YouTube, TikTok). Para GTA Loucura e AV Games. |
| Humanizer | `blader/humanizer` | Revisar legendas, roteiros e carrosséis para não soar como IA (regra do André). |
| VoiceStudio | `debpalash/VoiceStudio` | Alternativa local e grátis ao ElevenLabs (clonar/criar voz, dublar, transcrever). Roda no computador com placa de vídeo (CUDA) ou Mac: **só quando o André tiver computador**. Até lá, vozes dos jogos seguem no ElevenLabs. Usar só o repositório original; evitar forks recém-criados com app/modelos empacotados (risco de segurança). |
| Lista Awesome Claude Video Skills | (catálogo do Agent Skills Hub) | Consultar quando faltar ferramenta para uma etapa. |

## Receita: 1 gravação = 1 semana de conteúdo
1. André grava (aula, explicação, treino). Sobe em `para-legendar/` → Whisper gera a transcrição.
2. A partir da transcrição: 1 carrossel de 7 slides, 3 stories com enquete, 1 legenda com chamada para ação e 5 ganchos diferentes, mantendo o jeito de falar dele.
3. Passar o texto no Humanizer. Seguir o `CHECKLIST-ALCANCE-PERFIL-ZERO.md`.
