# Cãibra no abdominal, versão 2 (27/12/2026)
Vídeo pronto em `reels/2026-12-27-caibra-no-abdominal-v2/`, aguardando o André assistir.

Pedido do André depois de ver a v1: mais no estilo dos Reels enviados, explicação mais contextualizada, linguagem simples e popular, base científica de alta confiança. 

## O que muda no visual
- v1 era escura, com ruga e textura demais. A referência usa cor chapada em poucos tons, contorno limpo, pixel aparente, luz de fim de tarde, figura com volume.
- Imagem-guia: `personagens-virais/caibra/vovo-v2-por-do-sol-1152x2048.jpg`. Evitar o extremo oposto (desenho infantil, narigão, barriga virando bola).
- Raio-X em fundo verde-azulado com grade e só o que importa: osso, músculo, tendão e nervo.
- Letra de pixel e linha fina com quadradinho apontando o lugar. Câmera entra no corpo e sai pelo mesmo caminho.

## Narração (uns 75 segundos)
Última série de abdominal. Faltam duas... e a barriga vira uma pedra. Dói, e não solta de jeito nenhum.

O que aconteceu aí dentro?

Quem manda no músculo é o nervo. E funciona tipo um carro: tem um acelerador, que manda apertar, e um freio, que manda aliviar, pra você não passar do ponto.

Com o corpo descansado, os dois se entendem. Aperta na subida, alivia na descida.

Só que na última série o músculo já tá cansado. Aí o acelerador fica sensível demais, e o freio fica preguiçoso.

E tem outro detalhe: esse freio fica no tendão, a ponta que prende o músculo no osso, e ele acorda quando é puxado. No alto do abdominal a barriga tá toda encolhida. O tendão afrouxa, e o freio quase não avisa.

Pronto: pé no fundo e carro sem freio. O nervo só grita "aperta", e o músculo obedece. Essa é a explicação mais aceita pra cãibra.

E a falta de água? Pode pesar em alguns casos, mas sozinha não costuma explicar.

O que ajuda na hora é esticar. Deita de bruços, apoia os braços e sobe o peito devagar, sem forçar. Esticou, puxou o tendão, o freio acorda... e a barriga solta.

Se vier com tontura, vômito ou xixi escuro, para tudo e procura atendimento.

E manda pra quem sempre fala: só mais uma!

## Checagem
| Fala | Base | Confiança |
|---|---|---|
| Cansaço aumenta o "acelerador" (fuso) e reduz o "freio" (Golgi) | Miller 2022, PMC8775277; Nelson 2016, PubMed 27159592; Schwellnus 2009, BJSM, PubMed 18981039 | Melhor explicação atual. Parte vem de estudo em animal |
| Encolhido, o freio avisa menos | PMC3445088; PMC3984281 | Boa, dentro da mesma teoria |
| Água sozinha não costuma explicar | PMC8775277: perder 3 a 5% de líquido não mudou o limite para dar cãibra. Contraponto: PubMed 31696455 diz que alguns casos têm a ver com água e sal | Boa, por isso "em alguns casos" |
| Esticar ajuda na hora | PMC8775277, grau A | Alta |
| Sinais de alerta | PMC8775277 | Alta |

Contra a teoria: um estudo com cãibra provocada por eletricidade no pé (PubMed 20131142) viu o limite subir depois do cansaço. Por isso a narração diz "a explicação mais aceita", e não "está provado".
Limites: a revisão não fala da barriga; os estudos são de coxa, panturrilha e pé. A comparação com o carro é nossa.
Faixa técnica: CÃIBRA; NEURÔNIO MOTOR; FUSO MUSCULAR; ÓRGÃO DE GOLGI; ALONGAMENTO ESTÁTICO.

## Pixel (pedido do André, 27/12): mais pixelado
Todo quadro passa por `pixelar.py`: grade única de 180x320 (cada pixel vira um bloco de 6x6) e paleta fixa de 40 cores por cena, para não piscar. Guia: `personagens-virais/caibra/vovo-v2-pixelado-1080x1920.png`. Animar a 12 quadros por segundo, como sprite. Letra em fonte de pixel, na mesma grade. Legenda da fala continua legível no celular.
