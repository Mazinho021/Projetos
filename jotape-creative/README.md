# jotápe.creative — vídeo de apresentação

Vídeo de 32,5 s, 1920 × 1080, 30 fps, para apresentar a jotápe e chamar clientes. Feito do zero, sem modelos prontos de animação:

- **HyperFrames** monta e renderiza o filme (HTML → MP4), em `motion/filme/`;
- **three.js** (o método da skill de motion) faz o acento verde e o quadrado do ícone em 3D, na camada `#cena3d` do `index.html`;
- **Canva** gerou as 4 fotos de vitrine (papelaria, celular, cartaz, notebook), com o ícone como referência;
- **Codex** fica com a locução: o pedido está em [`codex/pedido-codex-locucao-jotape.md`](codex/pedido-codex-locucao-jotape.md).

O vídeo pronto fica em `entrega/`.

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

| Segundo | O que acontece | Som |
|---|---|---|
| 0–1,9 | “tem marca que passa batido.” e “marca” em cinza, sem peso | — |
| 1,95–2,9 | o acento 3D cai girando e pousa no último “a” | ar da queda, impacto grave |
| 2,9–4,3 | “marca” ganha peso; “a não ser que tenha acento.” | — |
| 4,35–4,85 | o azul abre em círculo a partir do acento | whoosh |
| 4,9–6,55 | “prazer, a gente é a jotápe.”; o acento dá uma volta e pousa no fim de “acento” | pop no pouso |
| 8,65–9,5 | o acento sai num tiro; a primeira foto nasce como cartão e enche a tela | whoosh cinematográfico |
| 9,5–18,5 | “a gente faz”: identidade visual, social media, campanhas, motion design (trocas em chicote em 11,8, 14,2 e 16,6) | whoosh a cada troca |
| 18,45–19,05 | mergulho na linha do tempo do notebook | whoosh cinematográfico |
| 19,2–23,3 | “ideia vira marca.” → “marca vira movimento.” | whoosh leve no “movimento” |
| 23,3–26,4 | o verde sobe; “bora dar acento pra sua marca?” e o botão “fale com a gente →” | whoosh |
| 26,45 | o cursor clica e o escuro abre do clique | clique, whoosh |
| 27,15–27,9 | o quadrado 3D vem do fundo girando e pousa | subida + impacto grave |
| 27,95–28,6 | o acento volta e encaixa no quadrado | pop |
| 28,7–29,9 | “jotápe” se abre, o acento do nome cai, “.creative” é digitado | pop, teclado |
| 30,2–32,5 | “design com acento.” e o logo parado | — |

Efeitos: Pixabay, licença livre (`motion/filme/assets/sfx/CREDITS.md`). Música: ainda não tem.

## Como mexer

```bash
cd motion && npm install            # HyperFrames e three.js
python3 tools/montar_filme.py       # gera index.html e a assinatura a partir de tools/modelos/
cd filme && npx hyperframes preview # prévia no navegador, com a linha do tempo
npx hyperframes render -q high -o ../../entrega/jotape-apresentacao.mp4
```

O `index.html` e o `compositions/assinatura.html` são gerados: mude `tools/modelos/` e rode o `montar_filme.py`. As outras cenas ficam direto em `filme/compositions/`.
