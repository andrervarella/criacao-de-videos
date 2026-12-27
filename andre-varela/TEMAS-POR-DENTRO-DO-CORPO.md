# Série "por dentro do corpo": estilo e temas (27/12/2026, recomendação)

## Estilo
- Referência de formato: @8bit_sciences (1,1 mi de seguidores). Não copiar desenho dele; usar o nosso motor em `reels/2026-12-27-dor-dois-dias-depois/scripts/`.
- Dele: grade 270x480 (1 pixel = 4 na tela), 60 qps. Nossa: 360x640 (1 pixel = 3), 7 tons por material, contorno escuro e pontilhado leve ("16 bits").
- Estrutura que se repete nos virais: impacto no 1º segundo, mergulho, etapas com etiqueta curta e linha, relógio (HORAS, DIAS), conserto, volta para fora e loop.
- A nossa diferença: narração em português, o André como personagem e estudo por trás.
- A escada, a corrida e o agachamento têm que mexer de verdade (quadril, joelho, pé).

## Regras do André (27/12/2026)
- Vídeo limpo: um assunto por cena, poucas etiquetas, legenda simples (branca, palavra-chave em amarelo).
- Personagem só como figura, quando precisar. Não mexer a boca nem fazer parecer que a voz é dele.
- Explicar simples e de forma geral. Não falar de estudo no vídeo; as fontes ficam só no arquivo.
- **Base científica forte sempre.** Ordem de busca: meta-análise e revisão sistemática; posição de entidade (ISSN, ACSM, sociedades médicas); revisão; estudo isolado só quando não houver melhor, e anotado como tal. Ver também o que dizem profissionais de saúde reconhecidos. Guardar tudo no `LEGENDA-E-FONTES.md` do vídeo, com os limites. Só depois traduzir para a linguagem popular do público do perfil.
- **Voz:** narrador da AV Games, com entonação trabalhada para o assunto (ver `metodo/VOZ-E-LINGUAGEM.md`).
- **Duas camadas de explicação:** a voz fala simples e a tela mostra o nome técnico. Faixa escura embaixo, à esquerda, sempre no mesmo lugar: termo em amarelo e uma linha curta em branco (ex.: CONTRAÇÃO EXCÊNTRICA / gera força enquanto alonga). Um termo por vez, 2 s ou mais, fora dos botões do Instagram, e só termo que a fonte sustenta. Função `tecnico` em `scripts/base.py`, lista `TEC` em `cena.py`.
- **Mascotes animados podem ficar** (o nervo que dorme e grita no gráfico, a gota de mala): o André gosta. Limpo não é vazio.
- **Exercício com o peso certo:** se a fala é de treino com carga, o personagem aparece com barra ou halter. Agachamento com barra pronto em `arte/barra00-12.png`.
- **Termo certo:** lactato. "Ácido lático" só quando for citar o mito popular.
- **Personagem:** Diabito (`personagem-diabito/LEIA.md`); o André desenhado nos vídeos da beta-alanina e do músculo (o Diabito no supino não agradou, 27/12/2026).
- **Formato da explicação:** seguir `ESTUDO-8BIT-SCIENCES.md` e `ESTUDO-OUTRAS-REFERENCIAS.md` (mergulho no corpo, uma fatia de tecido viva, células trabalhando).
- Comparação do dia a dia ajuda (ex.: frear o carro na ladeira).

## Estilo novo e pauta completa: ver `PAUTA-E-ESTILO-2.md`

## Ordem de produção
1. Pré-treino que formiga (feito, v6)
2. Como o músculo cresce (feito, v4; mascote "pedreiro" pode voltar em outros vídeos)
3. Cãibra no abdômen
4. 30 dias de academia por dentro
5. A vista escureceu ao levantar da cama
6. A vista escureceu ao puxar peso (outro motivo, outro vídeo)
7. Bolha ou calo na barra (estudado, roteiro abaixo)
Depois: os demais.

## Temas (views do vídeo dele que inspirou, vistas no perfil em 27/12/2026)
| Tema nosso | Inspiração | Views |
|---|---|---|
| Caiu da esteira: o que acontece no joelho ralado | Scraped Knee | 17,9 mi |
| Cãibra: por que a panturrilha trava | Cramp | 9,6 mi |
| Como o músculo cresce | Muscle | 9,3 mi |
| Canelada na caixa do salto | Scraped tibia | 7,2 mi |
| Anilha no dedo do pé | Smashed fingernail / Stubbed toe | 3,8 mi / 2,8 mi |
| Calo da barra: por que a mão engrossa | Blister | 3,3 mi |
| Pré-treino que formiga o rosto | Pins and needles | 2,3 mi |
| Levantou do exercício e a vista escureceu | Black out | 1,9 mi |
| 30 dias de academia por dentro | Push-ups 30 days | 1,3 mi |
| Treinou e vai tirar sangue | (busca no Google Brasil) | 34,3 mil buscas |
Cada tema precisa de pesquisa em estudo antes do roteiro.


## Pauta 7: bolha ou calo na barra
**Referência enviada pelo André:** instagram.com/reel/DhVWH6LOaWQ (24 s, em inglês). Mão agarra a barra, corte mostra osso e pele, a pele racha por dentro, entra líquido e vira bolha; depois a camada de fora engrossa e vira calo; termina avisando que o calo não impede bolha.
**O que aproveitar:** pergunta no 1º segundo, um corte da mão que mostra osso mexendo e pele parada, final com ressalva. **O que fazer diferente:** desenho nosso, comparação do dia a dia, o que fazer com a bolha e com o calo (o Reel dele não diz).

| Fato | Fonte | Força |
|---|---|---|
| A bolha não nasce da pele esfregando: a pele gruda, o osso mexe, e isso repetido rasga a camada do meio | Revisões no J Athl Train, 2024 (PMC10783477 e PMC10783476) | Revisão; feita sobre pés |
| O espaço enche de líquido; em 24 h a base já está se refazendo, em 5 dias há camada nova | Knapik et al., 1995, PubMed 8570998 | Revisão |
| Calo é resposta normal: a pele produz mais células por fora e solta menos | Freeman, 2002, Am Fam Physician; Manual MSD (2025) | Revisão clínica; quase tudo sobre pés |
| Calo na palma de quem faz barra é descrito na literatura | Hoyt et al., 2023, PMC9981353 | Relato de caso com revisão |
| Bolha: não estourar, cobrir, esperar; costuma sarar em 1 a 2 semanas | Academia Americana de Dermatologia (aad.org) | Orientação de entidade |

**Limites:** não achei meta-análise sobre calo de treino; a melhor evidência é de pé, não de mão. Falar "costuma", não prometer. A frase "calo reduz a pressão na mão (J Hand Ther 2016)" circula em blog e não foi confirmada: não usar.

**Roteiro (rascunho, para o André aprovar):**
Fez barra e a mão ficou assim? Isso é bolha ou é calo? Olha por dentro. Quando você segura a barra, a pele gruda nela. Só que o osso continua mexendo. A pele estica pra lá e pra cá, igual tapete preso com alguém pisando em cima. Se for demais, de uma vez, ela abre por dentro. Aí entra líquido no espaço, e pronto: bolha. Agora, se for aos poucos, a pele aprende. Ela vai empilhando camada por fora e fica mais grossa. Isso é o calo. Ele protege, mas não é armadura: se exagerar, dá bolha até embaixo dele. Deu bolha? Não estoura. Cobre e dá um tempo da barra. Se ficar vermelho, quente ou com pus, procura um médico. Agora, manda pra quem...
