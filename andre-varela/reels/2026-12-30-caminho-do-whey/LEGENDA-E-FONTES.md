# O caminho do whey, do copo ao músculo (30/12/2026, 97 s)
Principal: mulher 15 (loira forte), com o pote 100% Whey 900 g sabor Leite e a coqueteleira transparente da FTW. Também: homem 1, senhor 7 e mulher 16.

## Legenda
Pra onde vai o seu whey? 🥛💪

Sabe de onde vem o whey? O leite vira queijo, e sobra um líquido: o soro. Filtra, seca e pronto: whey! De 100 litros de leite saem só uns 700 g, por isso 1 kg pede mais de 100 litros.

De 20 g de proteína do leite, só umas 2 g viram músculo novo nas primeiras horas. E o resto não foi jogado fora:

1️⃣ no estômago e no intestino, a proteína é cortada em pedacinhos, os aminoácidos
2️⃣ intestino e fígado seguram quase metade, pra se renovar
3️⃣ o que sobra roda o corpo inteiro
4️⃣ no músculo, a leucina dá a largada, e o treino deixa ele com mais fome de proteína

👵👴 Com a idade, o músculo responde menos. Numa pessoa de 70 kg, um jovem se resolve com uns 17 g por refeição. O mais velho precisa de uns 28 g.

A proteína pode vir do whey ou da comida: ovo, frango, peixe, leite, feijão. O whey ajuda porque é fácil de tomar e completa o que faltou no prato, mas suplemento não substitui comida. A base é uma alimentação equilibrada. Se ela já dá conta, talvez você nem precise.

E whey sozinho não faz milagre: é proteína com treino de força.

Tem problema no rim, alergia ao leite ou alguma doença? Fala com o médico ou com a nutricionista antes.

Manda pra quem toma whey e falta no treino... ou pro seu pai e pra sua mãe ❤️

Parceria com a FTW Suplementos

#whey #proteina #musculação #terceiraidade #personaltrainer

## Fontes e cuidados
Tabelas em `../../ROTEIRO-CAMINHO-DO-WHEY.md`. O "2 g de 20 g" veio de caseína (proteína do leite), em 12 homens jovens em repouso, em 5 h: por isso a tela diz "proteína do leite". 17 g e 28 g valem para 70 kg (0,24 e 0,40 g/kg, Moore 2015, só homens).
- **Publicidade:** o André presta serviço para a FTW e o produto aparece o vídeo todo. Marcar "parceria paga".

## Gasto
vidIQ: 36 em personagens, 132 em artes, 240 em clipes (a cena da leucina foi refeita porque saiu com cara brava; a do treino, porque os idosos estavam em cima de caixotes). ElevenLabs: 651 na fala; a transcrição indicou 165. PixelLab: 10 gerações.
Versão 2 (pedido do André): trecho "proteína do whey ou da comida, suplemento não substitui comida, alimentação equilibrada". Mais 12 do vidIQ (`arte/comidas.png`) e 118 do ElevenLabs; emenda em `scripts/emenda.py`.
Versão 3: homens 24 (queijaria) e 26 (fazenda) com a curiosidade do leite, logo depois de "E o resto?". Mais 72 do vidIQ e 112 do ElevenLabs; emenda em `scripts/emenda2.py`. A boca do 24 veio vermelha e foi recolorida para o tom natural (evitar caricatura racista).
Versão 4: explicação passo a passo do leite (leite, queijo, soro, whey), desenhada em código com `arte/leite-passos.png`; saiu a fala do lixo e do porco (ficou só na legenda). Mais 12 do vidIQ e 152 do ElevenLabs; emenda em `scripts/emenda3.py` (parte da v2).
Versão 5: voltou a fala do lixo e do porco (gravação da v3, sem custo; `scripts/emenda4.py`), com a cena nova `arte/lixo.jpg` animada em código. Mais 12 do vidIQ. O porco só aparece quando é citado.
Versão 6 (31/12): saiu de vez a parte do lixo e do porco, da fala e da legenda (o André achou que dá ar de que a proteína não é boa; `emenda4.py` e `arte/lixo.jpg` ficaram sem uso). Apagada a terceira mão da loira em todas as cenas e na capa (`scripts/mao.py`), sem gasto.

## Aprendizado
- Contar braços e mãos de cada personagem antes de animar.
- Curiosidade que liga o produto a lixo ou bicho não entra, mesmo sendo verdade.
- Ao cortar uma fala, conferir se sobrou na imagem algo que só aquela fala explicava (o porquinho).
- Conta com duas medidas (leite e soro) confunde: mostrar o caminho com desenho e seta antes do número.
- Bolinha "determinada" sai com cara de brava: pedir olhos redondos, sem sobrancelha.
- Pote parado: `scripts/rotulo.py` conserta as letrinhas e `cena.py` cola o desenho nítido por cima em todos os quadros.
- Na capa com produto, não usar frase que pareça falar mal dele ("só 2 g viram músculo").

## Não reaproveitar em outro vídeo
Cenas do corpo: `colar`, `jardim`, `pedagio`, `botao`, `senhor`. Também não repetir `queijo` e `fazenda`.
