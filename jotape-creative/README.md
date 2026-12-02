# jotápe.creative — vídeo de apresentação

Vídeo de 33,1 s, 1920 × 1080, 30 fps, com locução, para apresentar a jotápe e chamar clientes. Feito do zero, sem modelos prontos de animação:

- **HyperFrames** monta e renderiza o filme (HTML → MP4), em `motion/filme/`;
- **three.js** (o método da skill de motion) faz o acento verde e o quadrado do ícone em 3D, na camada `#cena3d` do `index.html`;
- **Canva** gerou as 4 fotos de vitrine (papelaria, celular, cartaz, notebook), com o ícone como referência;
- **Codex** gerou as 8 falas no OpusClip, na voz Sadachbia: o pedido está em [`codex/pedido-codex-falas-jotape-acento.md`](codex/pedido-codex-falas-jotape-acento.md). Os WAV originais ficam em `motion/filme/assets/voz/originais/`, e os usados no vídeo, nivelados a −17 LUFS, em `motion/filme/assets/voz/`.

O vídeo pronto fica em `entrega/`: `jotape-apresentacao-v2.mp4` (com voz, −14 LUFS) e `jotape-apresentacao-v1.mp4` (sem voz).

## Logo

O logo não foi redesenhado: `motion/tools/vetorizar_logo.py` separa por cor as imagens oficiais (quadrado azul, JP creme, acento verde, letras e “.creative”) e traça cada parte em vetor (`motion/assets/logo-paths.json`).

A IA do Canva desenhou o símbolo errado nas fotos (“S´” e “p´”). `motion/tools/encaixar_logo.py` apaga o símbolo errado e encaixa o ícone oficial no lugar, com a luz da foto. As posições estão em `motion/tools/logos-nas-fotos.json`, e as fotos originais do Canva em `motion/filme/assets/img/originais/`.

## Cores e letras

| | |
|---|---|
| Azul | `#2C35FF` |
| Verde-limão | `#C5FF2F` |
| Creme | `#F4F1EA` |
| Tinta | `#0F1120` |
| Títulos | Archivo Black |
| Apoio | Space Mono |

## Roteiro e som (cue sheet)

A voz manda no ritmo: cada palavra entra na tela quando a voz a diz. As falas 04 e 05 são cortadas nas pausas (`data-media-start`), para cada serviço e cada frase sair junto com a imagem.

| Segundo | O que acontece | Voz | Som |
|---|---|---|---|
| 0–1,9 | “tem marca que passa batido.” e “marca” em cinza, sem peso | fala 00 (0,2) | — |
| 1,95–2,9 | o acento 3D cai girando e pousa no último “a” | | ar da queda, impacto grave |
| 2,9–4,4 | “marca” ganha peso; “a não ser que tenha acento.” | fala 01 (3,0) | — |
| 4,35–4,85 | o azul abre em círculo a partir do acento | | whoosh |
| 4,9–6,8 | “prazer, a gente é a” e “jotape”; o acento dá uma volta e pousa no “a”, no “tá” da voz | fala 02 (4,95) | pop no pouso |
| 7,1–8,5 | “a gente coloca o acento na sua marca.”; o acento salta para o fim de “acento” | fala 03 (7,05) | pop no pouso |
| 9,05–10,1 | o acento sai num tiro; a primeira foto nasce como cartão e enche a tela | | whoosh cinematográfico |
| 10,1–19 | “a gente faz”: identidade visual, social media, campanhas, motion design (trocas em chicote em 12,4, 14,8 e 17,2) | fala 04, um pedaço por serviço | whoosh a cada troca |
| 19,05–19,65 | mergulho na linha do tempo do notebook | | whoosh cinematográfico |
| 19,8–23,9 | “ideia vira marca.” → “marca vira movimento.” | fala 05, em dois pedaços | whoosh leve no “movimento” |
| 23,9–27 | o verde sobe; “bora dar acento pra sua marca?” e o botão “fale com a gente →” | fala 06 (24,45) | whoosh, subida |
| 27,05 | o cursor clica e o escuro abre do clique | | clique, whoosh |
| 27,75–28,5 | o quadrado 3D vem do fundo girando e pousa | | impacto grave |
| 28,55–29,2 | o acento volta e encaixa no quadrado | | pop |
| 29,3–30,5 | “jotápe” se abre, o acento do nome cai, “.creative” é digitado | fala 07 (29,35) | pop, teclado |
| 30,8–33,1 | “design com acento.” e o logo parado | | — |

Efeitos: Pixabay, licença livre (`motion/filme/assets/sfx/CREDITS.md`). Música: ainda não tem.

## Como mexer

```bash
cd motion && npm install            # HyperFrames e three.js
python3 tools/montar_filme.py       # gera index.html e a assinatura a partir de tools/modelos/
cd filme && npx hyperframes preview # prévia no navegador, com a linha do tempo
npx hyperframes render -q high -o ../../entrega/jotape-apresentacao.mp4
```

O `index.html` e o `compositions/assinatura.html` são gerados: mude `tools/modelos/` e rode o `montar_filme.py`. As outras cenas ficam direto em `filme/compositions/`.
