# Estilo 2 e pauta (27/12/2026)
Pedido do André: combinar o nosso esquema (narração, faixa técnica, ciência) com o visual do Reel DhYMfsXORzt ("para onde vai a gordura", 26 s, sem voz e sem marca do perfil) e usar geração de vídeo. Personagem não precisa ser ele: criar figurões diferentes e virais.

## Estilo 2
- Personagem original e exagerado, de perto (uns 70% da tela), careta, roupa colorida. Nunca copiar o corredor do Reel nem personagem conhecido.
- Regra do André (27/12): todo personagem novo nasce bem caricato, figurão, e sempre diferente dos anteriores (corpo, idade, cabelo, roupa e cenário). Não repetir bigode com faixa na cabeça: lembra o corredor de referência.
- Pixel art de alta definição, contorno escuro, luz dramática de uma cor só (pôr do sol, neon) e cenário detalhado, mais escuro que o personagem.
- Pergunta grande na tela desde o começo; mira no ponto do corpo; mergulho; uma fatia de tecido; relógio; volta com o corpo mudado; loop.
- Nosso diferencial: narrador em português e faixa com o termo técnico.
- Texto na tela sempre por código, nunca pela geração (sai errado).
- Produção: imagem de partida (PixelLab ou outra ferramenta) e movimento no vidIQ MiniMax H3 (8 s = 48 créditos, 768p). A anatomia gerada precisa ser conferida quadro a quadro; o que sair errado fica com o nosso motor em código.
- Primeira imagem de teste: `personagens-virais/bigode-caibra-384x688.png`.

## Pauta que faltava
1. Cãibra no abdômen (próxima) 2. 30 dias de academia por dentro 3. Vista escureceu ao levantar da cama 4. Vista escureceu ao puxar peso 5. Bolha ou calo na barra

## Quatro ideias novas, com a ciência conferida
| Tema | O que se sustenta | Fonte | Cuidado |
|---|---|---|---|
| Para onde vai a gordura? | A maior parte da massa sai pela respiração, como CO2 (84%), e o resto como água (16%) | Meerman e Brown, BMJ 2014, PubMed 25516540 | É cálculo, não medição em pessoas. Respirar mais rápido parado não emagrece |
| Mil abdominais derretem a barriga? | Treinar um músculo não tirou mais gordura daquele lugar (13 estudos, 1.158 pessoas) | Ramirez-Campillo et al., 2022, Human Movement (meta-análise) | A conta foi feita comparando um membro com o outro, não a barriga |
| Dor de lado correndo | Melhor explicação: irritação da membrana que forra a barriga | Morton e Callister, 2015, PMC4281377 (revisão) | Ainda não provado: dizer "é a mais aceita" |
| Parou de treinar: o músculo some? | 10 semanas parado; em 5 semanas de volta, recuperou o nível de antes | Halonen et al., 2024, PubMed 39364857 | Um estudo, com iniciantes |

Dor de lado: feito em `reels/2026-12-28-dor-de-lado-correndo`, esperando a aprovação do André.
Gordura e caneta: roteiros em `ROTEIRO-GORDURA-E-CANETA.md` (29/12).

Parou de treinar: roteiro em `ROTEIRO-PAROU-DE-TREINAR.md`, escolhido pelo André em 29/12.

Vista escureceu: roteiro em `ROTEIRO-VISTA-ESCURECEU.md`, escolhido pelo André em 28/12.

## Cãibra: base
Miller et al., 2022, J Athl Train, PMC8775277 (revisão): vários fatores, não uma causa só; alongar com calma é o tratamento na hora; "beba mais água" para todo mundo não é a melhor prevenção.

Roteiro e checagem: `ROTEIRO-CAIBRA-ABDOMINAL.md`.

## Padrão aprovado (27/12/2026)
Depois da cãibra pixelada, o André pediu para refazer a dor na escada "no estilo desse último". Este é o padrão da série:
- Pixel de verdade por `pixelar.py` (180x320, 40 cores por cena), 12 quadros por segundo, letra Jersey 10.
- Uma comparação do dia a dia segura a explicação inteira (carro sem freio, geladeira na escada) e aparece em cena.
- Figurão novo por vídeo. Já usados: vovô de topete branco; grandalhão careca de perna fina; diva da academia de coque loiro; corredor ruivo de barba ao vento.
- O que a IA errar na fisiologia é refeito por código.
- Moldes: `reels/2026-12-27-caibra-no-abdominal-v2` e `reels/2026-12-27-dor-na-escada-pixel-v2`.
- Dentro do corpo, só coisa do corpo. Células, enzimas e fibras podem ser personagenzinhos com função de limpar, reparar e construir. Nada de cimento, tijolo ou ferramenta no meio do músculo.
- Exagero em rosto, cabelo, roupa e careta. Corpo proporcional: nada de tronco enorme com perna fina.
- Diabito nos vídeos da série: usar `personagem-diabito/pixel-oficial/` como referência. Primeiro vídeo: `reels/2026-12-28-dor-na-escada-diabito`, esperando a aprovação do André.
- Página dos vídeos: um vídeo carregado por vez, versão leve 720x1280 para assistir e a original só no botão de baixar. Com cinco pesados juntos, a cãibra não abriu no celular do André (28/12).

## Como a gordura é queimada: base conferida (28/12/2026)
Caminho: adrenalina sobe e insulina baixa; enzimas (ATGL e HSL) quebram a gota de gordura em ácidos graxos e glicerol; o ácido graxo viaja no sangue de carona na albumina; entra no músculo e na mitocôndria (CPT1) e vira energia, CO2 e água. Fontes: PMC7767423, PubMed 24577718, PMC2887286.
Destino: 84% da massa sai como CO2 pela respiração e 16% como água; 10 kg de gordura pedem 29 kg de oxigênio (Meerman e Brown, BMJ 2014, PubMed 25516540; é cálculo).
Cuidados: soltar gordura da célula não é o mesmo que emagrecer; no fim do dia manda o gasto maior que o consumo. Respirar mais rápido parado não emagrece. A célula murcha, não some.

## Corpo por dentro: cena nova em cada vídeo (correção do André, 29/12/2026)
- **Não repetir** entre vídeos: fibra listrada, mitocôndria laranja, vaso reto em pixel, bolinhas coloridas de proteína. Ele achou repetido e genérico.
- **O que ele aprovou:** gordura e músculo com rosto, em desenho detalhado e animado (`reels/2026-12-29-mil-abdominais/arte/corte.jpg`).
- **Corpo e músculo normais** (30/12/2026): ele achou bizarro o homem sem pele e o músculo com rosto na coxa. O que melhorou: personagem em raio X transparente, fundo azul-escuro, pixel art limpa, osso branco e só o músculo do assunto aceso (`reels/2026-12-29-mil-abdominais/arte/prancha-cenas-novas-v2.jpg`). Rosto só nas células de gordura e no músculo berrando do corte.
- **Tom fofo** (30/12/2026): ele achou o rosto do músculo berrando agressivo demais. Órgãos e moléculas com carinha simpática (`reels/2026-12-30-cafe-e-pre-treino/arte/`).
- Cada cena mostra o que é específico daquele tema: que lugar do corpo, quem faz o quê. Antes de montar, conferir se a cena já apareceu em outro vídeo.

## Gancho (pedido do André, 28/12/2026)
A primeira frase já é o problema que a pessoa sente ("Sabe aquela dor do lado da barriga..."), para ela se reconhecer. A primeira imagem mostra a mesma coisa. Situação, lugar ou público (km 5, Hyrox) só depois.

## Ideias de três referências (29/12/2026, consulta opcional, esperando a escolha do André)
Fontes: Reel DgtFNIoTGPM (@wilsonsabatini_personal, pixel art, 44 s) e prints de @rafaelaraujocn e @rodrigo_mansano_.
- **Série com nome e número:** "Por dentro do corpo, episódio N", e o fim anuncia o próximo.
- **Mais curto:** testar 45 a 55 s, com uma ideia por cena e troca a cada 2 a 4 s.
- **Uma barra que segue o vídeo inteiro**, ligada ao problema (visão, fôlego, dor). Visual nosso; não copiar o painel de XP e nível dele.
- **Vídeo de 7 s:** clipe já pronto em loop, uma frase de até 12 palavras e a explicação na legenda.
- **Contraintuição com base:** gordura e abdominal. Nunca frase falsa para chocar.
- **Para o André gravar:** o que observa antes de montar um treino; o que não faz e por quê; história de aluno, só com autorização.
Não usar: lista até o primeiro lugar, muro de tijolo como músculo, promessa de venda.

## Personagem do "Parou de treinar" (29/12/2026)
O André quer **gente, nunca animal nem criatura**, com visual bem exótico. Não quis: fortão da praia, rainha de bateria, sertanejo, nem a prancha com caramelo e pombo. Opções humanas em `personagens-virais/parou-de-treinar/seis-humanos-exoticos-numerados.png`.

Também não quis os exóticos de fora da academia (circo, discoteca, viking): **o personagem tem que ser frequentador de academia, na academia**. Prancha: `seis-da-academia-numerados.png`.

Pediu "mais esquisitos": cara, corpo e mania bem estranhos (não bonitos nem sarados), sempre gente e na academia. Prancha: `seis-esquisitos-numerados.png`.

Regra final dele: **a pessoa é esquisita (rosto, cabelo, corpo), a roupa é a comum de academia** (regata, camiseta, short, legging, tênis). Nada de fantasia. Prancha: `seis-esquisitos-roupa-de-treino-numerados.png`.

### Referência: onda dos "personagens esquisitos" (pesquisa de 29/12/2026)
Jean Phil, Benjamin Stachio, Archibald Brown e Derek Mercer (IA, desde 17/09/2026). O que funciona: corpo e cabelo absurdos + **cara séria, sem expressão** + lugar comum + um gesto que se repete + nenhuma explicação. Usar só a fórmula; não copiar cabelo, bigode, terno nem gesto deles.
Fontes: sprites.ai/ai-characters e deepseek.com.br/quem-e-jean-phil. Quatro originais nossos: `personagens-virais/parou-de-treinar/quatro-serios-numerados.png` (no 1, tirar o desenho que saiu no peito da camiseta).

29/12, 18:26: o André respondeu "Ok" e logo pediu "mais alguns" nesse estilo sério. Prancha nova, números 5 a 10: `seis-serios-numerados.png`. Vídeo pausado até ele escolher. Narração já gravada, serve para qualquer personagem (o fim cita "a perna que você nunca treinou").

**Aprovado em 29/12/2026, 18:52: nº 9, o Cogumelo.** Estilo que ele aprovou para figurões: humano esquisito, corpo e cabelo absurdos, cara séria, roupa comum de treino, na academia.

**Limite do exagero (29/12/2026):** cabelo, rosto e bigode podem ser absurdos, mas **coxa e quadril têm tamanho normal**. Corpo bufante demais ele não quer.

## Segunda pesquisa de esquisitos e próximos temas (29/12/2026, 22:40)
**Referência que o André mandou:** instagram.com/reel/DhDjDtxsAjZ (@morbid.virus, 13 s). Careca de cabeça pontuda, narigão caído, bocão, bigodinho ralo, rugas; berra fazendo remada. Close no rosto (0 a 3 s), corpo inteiro (3 a 6 s), volta ao grito (6 a 10 s) e corte seco para um patinho de borracha na máquina.
**Aproveitar:** começar com o rosto ocupando a tela, careta de esforço máximo, corte para objeto bobo. **Não aproveitar:** o rosto dele, o patinho e o tronco gigante com perna fina.
**Outros:** @oreidoscortsofc (corte de cabelo num velho narigudo, 21,3 mi), @dada_ahoufe_ (susto na câmera, 16,9 mi), @face_witness (rosto montado em retrato falado, "deixaria ele entrar?", 4,2 mi), Benjamin Stachio.
**Padrão:** rosto absurdo fazendo coisa comum, bem de perto, som real da ação e final sem explicação.

| Tema | Base | Personagem proposto (esperando o André) |
|---|---|---|
| 30 dias de academia por dentro | falta pesquisar | novato de pescoço fino, orelha de abano e olho saltado |
| Mil abdominais secam a barriga? | **feito em 29/12** | Projeto verão e Blogueira |
| Bolha ou calo na barra | conferida, roteiro em rascunho | mulher de mãozona, dentuça e cabelo em pé |
| Vista escureceu ao puxar peso | falta pesquisar | careca narigudo que vai ficando roxo |
