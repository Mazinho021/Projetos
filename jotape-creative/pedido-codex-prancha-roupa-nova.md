# Pedido para o Codex — corrigir a prancha da roupa nova (jotápe.creative)

Criado em 09/12/2026 no Claude Code. **Este pedido não é da série “A parte que faltou”:** é de outro projeto do criador, o vídeo da marca jotápe.creative, que fica na pasta `jotape-creative/`. As regras de composição da série (painel, etiquetas, botões do TikTok) não valem aqui.

**Só uma imagem: nenhuma voz e nada no Kairogen.** Não alterar nenhum outro arquivo do projeto. Fazer tudo nesta conversa, sem abrir agentes em paralelo.

## Ordem

1. Criar a branch `codex/jotape-prancha` a partir da `claude/blissful-keller-n9g5rw`, que já contém este pedido. Nunca usar `push --force`.
2. Baixar a prancha atual (link público do Kairogen):
   `https://cdn.kairogen.ai/gallery/images/6b156ce6724639784de93a52/fa117e7a-8e60-4c3e-97ec-b4d0b3dd2c3f.png`
3. **Editar essa imagem**, mantendo tudo o que está certo e corrigindo só os erros da lista abaixo. Não desenhar uma prancha nova do zero: o rosto e o traço já foram aprovados.
4. Salvar o resultado em `jotape-creative/pranchas/prancha-aranhaverso-roupa-nova-v2.png`, no maior tamanho que o gerador permitir, na proporção vertical 2:3.
5. Commit e push na `codex/jotape-prancha` logo que a imagem ficar pronta, e responder com o link do commit.

## O que já está certo e NÃO pode mudar

- **O rosto,** em todas as vistas e expressões: o traço de quadrinho animado, o bigode fino, os brincos pequenos de argola e o tom de pele.
- **O cabelo,** do jeito que está. O criador aprovou o volume atual.
- **O traço e o layout:** contorno preto grosso, retícula, cores levemente deslocadas e as 7 seções na mesma ordem e posição.
- **A calça cargo larga vermelho-tijolo, o cinto branco, o tênis azul-claro e branco, a gola verde-água, a corrente e a pulseira de prata.**
- **A mochila azul só na pose “Caminhando”.**

## Os erros para corrigir

### 1. A camisa amarela aberta tem que aparecer em TODAS as vistas e poses

A roupa completa, igual em todo lugar, de fora para dentro:
- **camisa amarelo-mostarda de manga curta e botões, sempre aberta**, com a barra comprida e curva passando do quadril;
- **blusa laranja de manga comprida**, com as mangas puxadas até o antebraço, aparecendo por baixo da camisa amarela;
- **camiseta branca com a gola verde-água** aparecendo no pescoço.

Hoje a camisa amarela **falta** em:
- **Seção 1 (giro 360°):** “3/4 frente esq.”, “perfil esquerdo” e “3/4 costas esq.”, onde ele aparece só de blusa laranja;
- **Seção 5 (poses):** “Correndo”, “Pulando”, “Agachado”, “Sentado”, “Explicando”, “Braços cruzados” e “Acenando”, onde ele aparece só de camiseta branca com mangas laranja.

Em todas essas, vestir a camisa amarela aberta por cima, com a barra caindo e acompanhando o movimento. Nas vistas de costas, a camisa amarela cobre as costas até abaixo do quadril.

### 2. A paleta de cores do rodapé

Trocar as amostras e os nomes pelos da roupa nova, nesta ordem:

| Amostra | Nome |
|---|---|
| marrom médio quente | PELE (tom médio quente) |
| preto | CABELO (preto) |
| amarelo-mostarda | CAMISA (amarelo-mostarda) |
| laranja | BLUSA (laranja) |
| verde-água | GOLA (verde-água) |
| vermelho-tijolo | CALÇA (vermelho-tijolo) |
| azul-claro | TÊNIS (azul e branco) |

### 3. Os textos tortos

Corrigir as letras trocadas dos títulos e legendas, em português, como “Proporções”, “Ângulos”, “Costas”, “Expressões”, “Explicando”, “Determinado”, “Brincalhão”, “Fonemas” e “Sincronia labial”. No cabeçalho, trocar a linha do estilo por **“ESTILO: QUADRINHO ANIMADO”**, sem citar o nome de nenhum filme.

## Proibido

- Logos, símbolos, emblemas ou letras na roupa.
- Uniforme de herói, máscara ou capa.
- Mudar o rosto, o cabelo ou o traço.
