# PLAYBOOK — GTA Loucura (@gta6_loucura)

> Manual vivo da página. Vale para Claude, ChatGPT, Codex ou quem for trabalhar no conteúdo.
> **Objetivo:** fazer a @gta6_loucura viralizar no Instagram.
> Atualize este arquivo sempre que aprender algo novo (data + fonte na seção "Aprendizados").

---

## 0. Aprendizados com os números reais (27/12/2026)

> Ler antes de criar. É orientação, não regra: pedido do André continua ganhando. Números em [`metodo/BASE-VENCEDORA.md`](../metodo/BASE-VENCEDORA.md).

- **Funciona mais:** o próprio André na frente da câmera, tentando ou reagindo a algo do jogo, com uma pergunta na tela. Foi o recorde da página.
- **Funciona menos:** corte de streamer publicado em série. De todos, só um passou de 400 views. Fazer corte só quando for muito forte, em vez de um por dia.
- **Academia dentro do jogo:** deu alguns dos melhores resultados, mas outros vídeos parecidos ficaram perto de 150 views. O tema sozinho não garante.
- **Próximo teste:** gameplay do André com reação dele, no lugar de mais um corte.
- **Linguagem (recomendação):** zoeira rápida e solta, para quem joga GTA e quer rir. Ver [`VOZ-E-LINGUAGEM.md`](../metodo/VOZ-E-LINGUAGEM.md).

## 1. Como o André quer trabalhar

- **Autonomia:** a IA decide e executa (pesquisa, edição, legenda, hashtags, horário). Pergunta só quando precisar de algo dele: dinheiro, login, ou uma escolha de gosto. Quando perguntar, explica o porquê em 1 ou 2 linhas.
- **Respostas** em português do Brasil, curtas e didáticas. Passos manuais um por vez, pensados para celular Android.
- **Franqueza:** nunca dizer que algo foi conferido ou testado se não foi.
- **Ensinar no caminho:** quando uma regra do Instagram mudar o que fazemos (ex.: marcar quem não está no vídeo derruba alcance), explicar e anotar aqui.

## 2. Identidade visual

- **Logo:** plaquinha "GTA 6 LOUCURA" com @gta6_loucura → `logo/plaquinha-gta-loucura.png`
- **Paleta:** roxo escuro `#16061F`, rosa neon `#FF2491`, ciano `#2DE6F0`, branco.
- **Fonte:** Montserrat (Black/ExtraBold itálico nos títulos).
- **Fundo dos Reels:** `fundos/fundo-vice-neon-v1.png` (Vice City neon, gerado no ChatGPT).

## 3. Layout de Reels (v3) — regras fixas

Gerado por `scripts/layout_v3.py` a partir de um JSON de textos (ex.: `scripts/textos-exemplo.json`).

| Elemento | Regra |
|---|---|
| Janela do vídeo | 16:9, centro da tela. **Nada pode ficar em cima dela.** |
| Selo "AO VIVO" | Abaixo da janela, lado **esquerdo** (o direito fica sob os botões do Instagram). |
| Etiqueta rosa | Nome do streamer + contexto (ex.: "JORLAN VIEIRA • LIVE DE GTA 6"). |
| Título (2 linhas) | Linha 1 branca, linha 2 rosa. **Gancho chamativo, muda a cada vídeo.** |
| Legenda curta | 2 linhas: o que acontece + o desfecho. |
| Faixa rosa | Chamada para ação (marca um amigo, salva, comenta). |
| Crédito | Pílula com a fonte (canal/live do criador). |
| Contador | "CORTE DO DIA #00X" (cria série). |
| Áreas proibidas | Topo (~100px), lado direito abaixo do meio (botões), base (~260px, legenda do app). |

Montagem: a moldura com janela transparente vai neste repositório público (link `raw.githubusercontent.com`) e o vidIQ `compose` junta a moldura com o trecho do vídeo (`layout: fit`, áudio original).

## 4. Como escolher um corte

- **Poucos trechos** por vídeo, cada um com **contexto + desfecho** engraçado, irônico ou impactante. A piada tem que fazer sentido sozinha.
- **Duração:** ~30s ideal; até 45–60s se a história pedir.
- **Prioridade:** humor e identificação (ex.: "tá pago" de academia), descobertas absurdas do jogo, reações exageradas. **Sem spoiler de história.**
- **Fonte:** preferir a live/canal **original** do streamer, nunca um canal de cortes com marca d'água de terceiros.
- **Como achar:** vidIQ `video_watch` na live inteira (até 6h) com pedido de "momentos mais engraçados com início/fim/punchline e nota viral"; depois `trim_media` + `compose`.
- **Nunca** apagar ou cobrir a marca/crédito de outro criador.

## 5. Legenda do post e hashtags

Modelo:
```
[EMOJI] GANCHO EM CAIXA ALTA 😂
1–2 frases com o contexto e o nome do criador (@ correto, conferido).
Pergunta ou chamada (marca um amigo / comenta / salva) 👇
🎥 Créditos: live do @criador no YouTube
#gta6 #gtavi #tema1 #tema2 #tema3
```
- **Máximo 5 hashtags**, todas descritivas do vídeo. Hashtag hoje serve para classificar o post, não para gerar alcance.
- Escrever palavras-chave na legenda (ex.: "GTA 6", "academia", "Jason"): o Instagram usa o texto para entender o vídeo.
- **Marcar só quem aparece no vídeo** (o criador). Marcar influencers que não estão no vídeo parece spam e pode reduzir alcance.
- **Conferir o @ antes de marcar** (ex.: o Jorlan é @oficialjorlanvieira; o @jorlanvieira é outra pessoa).

## 6. Publicação

- **Formato:** Reels (também aparece na grade). É o formato que chega a quem não segue a página.
- **Ritmo:** 1 Reel por dia, à noite (~19h de Brasília) até termos dados próprios; depois usar o melhor horário dos insights.
- **Antes de postar:** baixar o vídeo montado e conferir 4 quadros (cena bate com o título? nada cobrindo rosto?).
- **Depois de postar:** ativar legendas automáticas (Reel → ⋯ → Gerenciar legendas) e responder comentários na primeira hora.
- **Ferramenta:** vidIQ (`video_upload` → `instagram_publish_reel` ou rascunho agendado). Publicar não gasta crédito.

## 6.1 Carrosséis (conteúdo ORIGINAL — prioridade)

Gerados por `scripts/carrossel_v1.py` a partir de `slides.json` (4:5, 1080x1350). Exemplo: `videos/2026-11-20-carrossel-bilhoes/`.

**Pauta:**
- O que está forte nas últimas horas: vidIQ `trending_videos` (`recentVphEngaged`, pt) e `instagram_tiktok_outlier_search`, além de busca de notícias do dia.
- Priorizar notícia oficial, números, curiosidades e listas ("5 coisas que…"), comparações e polêmicas leves.

**Estrutura (5 a 8 slides):**
1. **Capa:** etiqueta ("ÚLTIMA HORA • OFICIAL") + título de 2 linhas (branca + rosa) + 1 frase + faixa "DESLIZA…".
2. **Miolo:** um fato por slide, com número grande em cartão neon quando houver dado.
3. **Último slide:** pergunta para comentar + "SALVA E SEGUE".
- **Fonte em todo slide**, no rodapé. Nada de "vazou", nem informação sem fonte confiável.

**Checagem antes de postar:**
- Cada número e cada comparação conferidos contra a fonte, com o mesmo sentido. Ex.: "quase o mesmo que" ≠ "mais que".
- Estimativas sempre aparecem como estimativa (ex.: Sensor Tower).

**Imagens:**
- O que dá para fazer hoje: arte própria (fundo neon + tipografia + cartões).
- Frames de trailer/live: baixar o vídeo (vidIQ `trim_media`), extrair quadros com ffmpeg, escolher pela folha de contato e usar `foto_topo` no slides.json com crédito no canto da foto.
- Prints de lives e de notícias só com crédito visível, e o carrossel tem que ter edição substancial (texto, layout, análise), não pode ser só o print.
- Rede liberada em 20/11/2026 (claude.ai → Configurações → Capacidades): `assets.vidiq.com`, `ai-internal-ffmpeg-output-prod.s3.amazonaws.com` e `storage.googleapis.com`. Com isso dá para baixar prints e vídeos do vidIQ, montar slides com prints reais e **conferir quadros de todo vídeo antes de postar** (ffmpeg).

## 7. ⚠️ Regra de originalidade (MAIS IMPORTANTE)

O Instagram corta da recomendação as contas que mais repostam conteúdo dos outros do que criam conteúdo próprio:
- Contas que em 30 dias postam **principalmente** conteúdo de terceiros viram "agregadoras" e perdem alcance para quem não segue.
- Moldura, borda, marca d'água ou crédito na legenda **não** tornam o vídeo original. Edição **substancial** pode contar.
- A conta volta a ser recomendada quando a **maioria** dos posts dos últimos 30 dias é original.

**Regra da casa:** para cada corte de streamer, publicar pelo menos **2 posts originais**:
- Carrossel de notícias com arte própria
- Gameplay do próprio André ("Projeto Maromba")
- Memes e artes feitos por nós
- Análises e dicas com narração

Conferir de vez em quando: Configurações → **Status da conta** no Instagram.

## 8. Ferramentas

| Ferramenta | Para quê |
|---|---|
| vidIQ (MCP) | Pesquisa de tendências, assistir lives, cortar, montar com moldura, publicar |
| AI Producer (OpusClip) | Baixar vídeo (até 30 min), transcrever, legendar (gratuito por tempo limitado) |
| ChatGPT | Gerar imagens de fundo e artes, com prompt feito pelo Claude |
| Este repositório | Hospedar molduras e logos com link público |
| Higgsfield | Criar cenas com IA (intro, comerciais); **não** corta lives |

## 9. Histórico de posts

| Data | Post | Link |
|---|---|---|
| 20/11/2026 | Coringa — "WASTED" em português | https://www.instagram.com/reel/Df-csajHBCj/ |
| 20/11/2026 | Jorlan — "Tá pago sem treinar" (#003) | https://www.instagram.com/reel/Df-lJ2ACap6/ |
| 20/11/2026 | Carrossel — "US$ 3,79 bilhões no 1º dia" (arte própria + frames do Launch Trailer) | https://www.instagram.com/p/Df-r3SKFAa2/ |
| 21/11/2026 | Jorlan — "Perna fina" (#004) | https://www.instagram.com/reel/DgBQ_3JCmXi/ |
| 22/11/2026 | Jorlan — "Olympia" (#005), postado 9h40 | https://www.instagram.com/reel/DgC0iDwjLC8/ |
| 22/11/2026 | Carrossel — esteroides da Lucia (10 slides) | agendado 10h00 (vidIQ) |

## 10. Aprendizados (adicione no topo)

- **20/11/2026:** Checar o sentido exato das comparações antes de postar (o carrossel dos bilhões quase saiu com "mais que Avatar", mas a fonte dizia "quase o mesmo").

- **20/11/2026:** O Instagram limita contas que repostam conteúdo dos outros; borda e crédito não tornam o vídeo original; a conta precisa ter maioria de posts originais em 30 dias. Fontes: creators.instagram.com ("Rewarding original creators", 30/04/2026), Buffer, Metricool, Later.
- **20/11/2026:** Hashtags servem para classificar, não para gerar alcance; usar no máximo 5, descritivas. Legenda com palavras-chave ajuda a descoberta. Fontes: SocialPilot, Skeepers, Keywords Everywhere.
- **20/11/2026:** Reels de até 3 minutos podem ir para o Explorar. Fonte: SocialPilot.
- **20/11/2026:** Repositórios úteis no GitHub para estudar: `social-media-skills/skills` (106 skills de redes sociais para agentes) e `Anil-matcha/AI-Youtube-Shorts-Generator` (cortes automáticos com Whisper, roda em PC).

## Aprendizados 21/11/2026 — vídeo "13 anos... pra isso?!" (v1→v4)
- **Narração por TTS do vidIQ não agradou** (só 4 vozes pt-BR, nenhuma engraçada). Próximo passo: narração com a voz do André, acelerada/afinada, e um personagem narrador definido a partir de um perfil de referência que ele vai mandar.
- Narração, quando houver, entra **nas pausas** (congelando o quadro), nunca por cima da fala engraçada do streamer.
- Música de fundo: **bem baixa**, estilo pastelão. Para viralizar, preferir **música em alta escolhida no app** na hora de postar (o André posta manualmente) — então o vídeo sai **sem música**.
- **Layout v6 (`scripts/layout_v6_tela_grande.py`)**: vídeo grande 9:16 (800x1422), faixa de texto no topo que muda por cena (linha branca prepara, linha amarela entrega a piada), AO VIVO e crédito na linha de cima. Nada sobre o vídeo.
- **Abrir pelo clímax** (cold open de ~2s com o momento mais forte) e depois voltar para o começo.
- Numerar os momentos (#1, #2, #3) e fechar com "Quem foi pior? Comenta 1, 2 ou 3 / marca o amigo" (comentário + compartilhamento).
- Conferir se o clipe é mesmo do GTA 6 (um corte viral do Paulinho era GTA V).
- Downloads de YouTube/Instagram: AI Producer `start_link_download`. Música do vidIQ (domínio ai-music-tracks) não baixa direto: passar por `vidiq_edit_media normalize_loudness`.


## MODELOS PADRÃO (21/11/2026) — usar sempre
Ver `gta-loucura/modelos/README.md`. Vídeo = layout v6 (vídeo grande + letras dos carrosséis + fundo Vice City). Carrossel = `carrossel_v2_skyline.py` (mesmo fundo e letras). Os layouts antigos (v3, v4, v5, carrossel_v1) ficam só como histórico.

- 21/11/2026 16h43 — Carrossel "5 detalhes do GTA 6 que ninguém viu" (modelo v2, 7 slides) publicado via Windsor. Media ID 18484378495113065. Pauta tirada de um Reel de terceiros; cada assunto checado em fontes (Kotaku, Noobfeed, Supercar Blondie etc.). Itens sem confirmação foram descartados. Prints: Extended Look oficial (4K, Rockstar) + gameplay do canal TGG com crédito.
- Aprendizado: Reels de "curiosidades" podem usar animações conceituais de fã no lugar de gameplay real — sempre conferir antes de reaproveitar a pauta. Frames de vídeos longos (>30 min): `vidiq_edit_media extract_thumbnail` direto na URL do YouTube (1 crédito); para vídeos de até 30 min, `start_link_download` + ffmpeg com `-ss` direto na URL (sem baixar o arquivo inteiro).
- 21/11/2026 18h — Carrossel "Ele jogou GTA 6 só com a mente" (Neuralink, 9 slides) publicado via Windsor. Media ID 18120234809276372. Capa feita no ChatGPT pelo André; troquei o rosto do Musk gerado por IA pela foto real creditada (CC BY 2.0), o chip pela foto real do N1 e a arte do GTA por print oficial.
- Aprendizado: o vidIQ errou ao dizer que o vídeo da Neuralink era GTA V — a notícia confirmou GTA VI. Conferir sempre em fontes jornalísticas. Imagens geradas por IA não podem substituir foto real de pessoa real com crédito de foto real; usar colagem com fotos reais separadas, nunca cena fundida.

## Atualização de publicação (25/11/2026)
Para GTA Loucura, usar Windsor.ai como opção de publicação imediata e Metricool para agenda nativa, Insights e melhores horários; vidIQ segue opção de produção/hospedagem e publicação quando autorizado e verificado. Validar conta, permissões e limites em cada execução. Nunca duplicar peças em ferramentas distintas; conferir histórico, aprovação, qualidade e status real. Agendado não significa publicado. Dados de acesso e operação ficam somente nos protocolos privados.

## Ferramentas gratuitas (29/11/2026)

Usar também HyperFrames, FFmpeg, Whisper (legenda automática) e yt-dlp (só estudo): ver `ferramentas/FERRAMENTAS-VIDEO.md`.
