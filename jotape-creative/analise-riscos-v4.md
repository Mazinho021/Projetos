# O que ainda pode dar errado no v4 (análise de 10/12/2026)

Análise do prompt do multiverso v4 (`roteiro-v4-multiverso.md`), comparado com as pranchas e com tudo o que o João já reclamou: o rosto, a pose parada, o borrão, a teia, a pulseira, o portal, o tênis, o objeto que ninguém entende e a marca que não aparece.

## A. Erros que vêm da prancha, que o texto não vence

O Seedance trata a prancha como o personagem inteiro, com a roupa e os acessórios. Quando o texto diz uma coisa e a prancha mostra outra, a prancha costuma ganhar. Foi por isso que a pulseira e o risco no tênis voltaram duas vezes.

| Risco | O que a prancha v2 mostra | Correção |
|---|---|---|
| **Pulseira no pulso da teia** | Pulseira prateada em quase todas as vistas e em **todas as 8 mãos** da seção 6 | O Codex tira a pulseira da prancha e põe o dispositivo laranja no pulso esquerdo |
| **Teia saindo da mão fechada** | A seção 6 tem um “punho fechado” e não tem a pose da teia | O Codex troca o “punho fechado” pela pose da teia (palma para a frente, médio e anelar dobrados) |
| **Risco parecido com o da Nike** | O tênis tem uma faixa azul curva na lateral, que lembra o logo | O Codex deixa a lateral do tênis lisa: branco com a biqueira e o calcanhar azuis |
| **Mochila aparecendo** | A pose “caminhando” tem uma mochila azul | O Codex tira a mochila |
| **Letras inventadas no vídeo** | A prancha é cheia de títulos e rótulos | Uma versão da prancha **sem nenhum texto** para mandar ao gerador |

Essas correções não gastam créditos do Kairogen, só o limite do Codex.

## B. Erros do próprio prompt

1. **A cena 7 tem 5 s e uns 10 acontecimentos:** corrida, pulo, fumaça, pouso, giro de câmera, respiro, tela para a câmera, toque no dispositivo, holograma, portal e mergulho. Na v3, o Flash pulou o giro de câmera justamente nessa cena. **Correção:** 12 s com quatro cenas de 3 s (120 créditos no Flash, contra 110), ou tirar o giro de câmera e o “mostrar a tela”.
2. **O prompt está longo demais:** são uns 9.400 caracteres, e o Flash tende a seguir o começo e esquecer o fim. **Correção:** cortar as repetições (o portal, o rosto e as proibições aparecem duas ou três vezes) para uns 5.000.
3. **As proibições citam o erro que queremos evitar.** Escrever “no flips”, “no blur” e “no swoosh” põe essas palavras na cabeça do modelo. **Correção:** dizer o certo em positivo (“every frame crisp and sharp”, “plain blank sneakers”) e deixar uma lista curta de proibições no fim.
4. **Não diz o que a mão direita faz depois de lançar a teia.** No balanço, ela segura o fio; no pouso, apoia no chão; e no topo, toca o dispositivo. Sem isso, o modelo pode soltar o celular para segurar a teia, trocar o celular de mão ou fazer o celular sumir. **Correção:** dizer a tarefa de cada mão em cada cena.
5. **O vídeo é vertical, e o balanço é de lado.** O corpo pode sair do quadro ou ficar cortado pela borda, como o Renato no muro, na série. **Correção:** “corpo inteiro sempre dentro do quadro, no meio da altura”.
6. **O som pode vir com voz ou música.** O pedido é sem fala, mas o gerador às vezes inventa gritos, murmúrios ou trilha. **Correção:** “no voices, no grunts, no music, only the listed sound effects”.
7. **A roupa no começo da queda não está escrita.** Ele sai do quarto de camiseta marrom e se transforma no ar. Sem dizer como ele começa, o modelo já começa com a roupa do quadrinho, e a transformação some. **Correção:** dizer que no primeiro segundo ele ainda está de camiseta marrom e calça cáqui.
8. **A tela do celular se mexe o tempo todo.** Colar o contador de curtidas numa tela que se mexe é difícil e fica torto. **Correção:** na edição, um close da tela feito em código, reto e grande, como os da série. O vídeo mostra você olhando a tela, e o close mostra o post.

## C. Erros nos pedidos 1 e 3

1. **Os dois estão como “troque esta frase”.** Na hora de gerar, posso colar o texto errado. **Correção:** escrever os dois prompts completos antes.
2. **O rosto em 3D ficou genérico nos closes da Parte A.** O prompt do quarto só descreve o rosto como “o da prancha”. **Correção:** descrever o rosto em 3D traço a traço, como fizemos com o do quadrinho.
3. **A pulseira no quarto:** a prancha 3D tem pulseira e anel. No mundo real, antes do portal, ela pode ficar, e o dispositivo só aparece no multiverso. **Decisão do João.**
4. **A mão feminina pode virar uma mulher inteira** ou sair em 3D, e não em quadrinho. A proibição já existe, mas o resultado precisa ser conferido.
5. **A marca:** o azulejo gigante do mundo da marca sai liso, e a logo entra na edição. Assim, a marca aparece com letra perfeita.

## Ordem sugerida

1. O Codex corrige a prancha (A), sem gastar créditos.
2. Eu reescrevo os três prompts completos com as correções B e C, sem gastar créditos.
3. O João recarrega e escreve “pode gerar” para cada pedido.
