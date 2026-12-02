# Guia opcional — Higgsfield + ElevenLabs

> **Status:** SUGESTÃO, não regra. Usar quando o André assinar o Higgsfield e o ElevenLabs.
> Até lá, seguir com as ferramentas atuais (PixelLab, Fenaky, Google Flow/Nano Banana, MiniMax, vozes do vidIQ, FFmpeg/HyperFrames).
> Origem: vídeo do Soneca "A IA gravou esse VÍDEO inteiro com MAGI 2" (patrocinado pelo Higgsfield) — 01/12/2026.

Este é o guia-mestre. Cada repositório tem um arquivo curto apontando para cá com as sugestões específicas dele.

---

## 1. O método em 4 etapas

**Imagem → Vídeo → Áudio → Montagem**

1. **Imagem base** (no vídeo: modelo Seedream). Prompt descreve **produto/personagem, material, luz e enquadramento**. Nunca "faça uma imagem bonita".
   Conferir nome/logo e detalhes antes de seguir — imagem base boa economiza retrabalho.
2. **Vídeo** (Magi 2, exclusivo do Higgsfield). A imagem entra como referência e é citada no prompt como "imagem 1".
3. **Áudio**: voz pelo ElevenLabs (ou pelo áudio do próprio Higgsfield).
4. **Montagem**: as cenas são juntadas **por código** (aqui: FFmpeg/HyperFrames neste repositório).

## 2. Consistência (o ponto mais valioso)

- Criar um **projeto** por trabalho (ex.: "PZ Cutscenes", "GTA Loucura Apresentador").
- Usar a **biblioteca de elementos** com 3 categorias, com nomes claros:
  - **Personagem** (ex.: Silas Venn, Ren Arashi, avatar do André)
  - **Local** (ex.: hangar, cidade cyberpunk, academia)
  - **Objeto** (ex.: espada, moto, pote de suplemento)
- No prompt, citar sempre na **mesma ordem**: personagem = imagem 1, local = imagem 2, objeto = imagem 3. Conferir que a ordem anexada bate com o texto.
- Salvar referência **não garante** perfeição, mas dá base fixa.
- Para continuar uma cena, **não trocar roupa, luz e objeto ao mesmo tempo**.

## 3. Regras práticas de take

- **Uma ação clara por take.** Ex.: "entra no quadro → pega o objeto → mostra para a câmera". Movimentos concorrendo quebram a consistência.
- Movimento de câmera simples (aproximação lenta, reflexo passando, logo legível no fim).
- Takes de **10–15 s**, 16:9 para trailer/YouTube/Steam, 9:16 para Reels.
- **Revisar** sempre: rosto, mãos, objeto e continuidade do fundo. Se algo mudou, ajustar **só aquela parte** do prompt e gerar de novo.
- Melhorar **uma coisa por vez**. Começar pequeno.

## 4. Voz

- Separar **texto falado** (o que diz) de **descrição de estilo** (como soa).
- Ouvir a pronúncia de nomes (marca, personagem) e o ritmo antes de aprovar.
- **Pausa bem colocada > música alta.**
- Uma **voz fixa por personagem** (já é regra no Protocolo Zero).

## 5. Custos (do vídeo, conferir na hora de assinar)

- Magi 2: ~**2,5 créditos/segundo** (15 s ≈ 37,5 créditos, 1080p). O outro modelo comparado custava ~6x mais.
- Planos (cobrança anual): Plus ~US$ 25/mês (1.000 créditos); Ultra ~US$ 40/mês (3.000 créditos).
- Fórmula rápida: **duração × 2,5 = créditos**. Sempre olhar o custo exibido antes de gerar.

## 6. Onde usar (ideias)

| Frente | Sugestão |
|---|---|
| **Instagram André Varela** | Avatar digital do André apresentando dicas curtas e a consultoria (sem substituir os vídeos dele treinando, que são os que dão view). Útil em dias sem gravação. |
| **Treinamentos FTW / Diabo Verde** | Avatar apresentando produto (estilo "Lu da Magalu"): pega o pote, mostra, fala o benefício. |
| **GTA Loucura** | Personagem narrador fixo da página (cômico/caricato), aparecendo na abertura/fechamento dos cortes. A voz pode continuar sendo a do André distorcida, ou ElevenLabs. |
| **AV Games — comerciais** | Takes de 10–15 s com logo legível no final; misturar com gameplay gravado. Vinheta da logo AV Games (estilo EA). |
| **Cutscenes dos jogos** | Biblioteca de elementos com os personagens oficiais → mesmo rosto em todas as cenas. Personagem que fala aparece mexendo a boca; voz entra depois pelo ElevenLabs. |

## 7. Ideia de venda contínua (do vídeo)

Vídeo de produto feito com IA continuou vendendo **meses depois** de publicado (TikTok Shop). Vale para: comercial dos jogos, produtos FTW, consultoria. Conteúdo "evergreen" > conteúdo de moda.

## 8. Conectores

- Higgsfield e ElevenLabs têm conector no Claude (estavam com conexão incompleta em 01/12/2026). Quando conectados, o Claude pode gerar e conferir direto.
- Atenção: o conector do ElevenLabs no catálogo é focado em **agentes de voz**; confirmar se gera narração/dublagem (text-to-speech) antes de contar com ele.
