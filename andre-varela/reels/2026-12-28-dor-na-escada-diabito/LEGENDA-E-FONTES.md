# Dor na escada com o Diabito (28/12/2026)
Mesma narração e mesmas cenas de dentro do músculo da `2026-12-27-dor-na-escada-pixel-v2`, com o Diabito pixelado oficial no lugar da diva.

## Legenda do post
Treinou perna na segunda e na quarta tá descendo a escada de lado? 😅

Não é ácido lático. O músculo produz lactato, e ele vai embora mais ou menos uma hora depois do treino.

O que pega é a descida do agachamento. É tipo descer uma geladeira pela escada: você não empurra, você segura. Se o músculo não tá acostumado, umas partes bem pequenas saem do lugar. Aí o corpo manda as células de limpeza e depois as que ajudam a fibra a se refazer. Nesse meio tempo, o músculo solta umas substâncias que deixam os nervos ali do lado mais sensíveis. É a explicação mais aceita hoje.

O pior costuma ser entre um e três dias, e em mais ou menos uma semana passa. Na próxima vez, costuma doer bem menos.

E mais dor não quer dizer treino melhor, tá?

Se a dor só piora, a perna incha muito ou o xixi escurece, procura atendimento.

Manda pra quem sumiu depois do treino de perna 👇

#dormuscular #treinodeperna #musculação #personaltrainer #treino

## Base
- Pico entre 48 e 72 h e causa exata ainda desconhecida: PubMed 30537791. A fáscia pode participar: PubMed 34502387.
- Neutrófilos chegam primeiro, depois macrófagos: PubMed 15637171. Limpeza dos restos: PMC12391213.
- Células satélite depois de exercício com descida; em dano leve ainda há dúvida: PubMed 22876722.
- NGF, solto pela fibra e pelas células satélite, deixa o nervo sensível: PubMed 26467448 e 20220009. A maior parte vem de estudo em animal.
- Urina escura é sinal de alerta: s40279-017-0689-z.
- Por isso a tela diz "a mais aceita hoje, mas ainda em estudo".
- Figura de linguagem: rosto nas células, dentes na parte estragada e o tamanho delas (na vida real a proporção é outra). O gráfico de dias é ilustrativo.

## Como refazer
1. `python3 scripts/agacha.py` monta o clipe do agachamento a partir das três poses em `arte/`.
2. `python3 scripts/monta.py` gera o vídeo.
- Escada, geladeira e final feliz: imagem de partida em `../../personagem-diabito/cenas/` e movimento no MiniMax H3.
- O filtro do MiniMax recusou a imagem do agachamento duas vezes, com créditos devolvidos. Por isso a descida é por código.
- Clipes sem som: gemido, pisada e ronco da geladeira feitos em `scripts/som.py`.
Gasto: 192 créditos do vidIQ e 0 do ElevenLabs.
