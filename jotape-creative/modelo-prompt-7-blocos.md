# Modelo de prompt em 7 blocos (jotápe.creative)

Baseado no “Guia do real ao pixel”, do Caio Rafael (Camaleon Studios). Vale para todo vídeo gerado com IA da jotápe.

## O caminho de cada vídeo

1. **Roteiro** (`roteiro-*.md`): a história, para o João aprovar. O gerador nunca lê esse arquivo.
2. **Prompt de cada parte** (`prompts-*.md`): o roteiro traduzido para o gerador, neste modelo, em inglês.
3. **Custo exato** com `estimate_cost`, mostrado ao João.
4. **Geração só depois do “pode gerar”** do João, para aquele pedido.
5. **Edição:** telas de celular, textos, logo, onomatopeias, trilha e cartão final. A IA erra letras e números, então nada disso vai no prompt.

## Skills de direção (instaladas em 10/12/2026, a pedido do João)

Antes de escrever qualquer prompt de vídeo, carregar as duas skills em `.claude/skills/`:

- **`video`** (Serge Shima, smixs/visual-skills, CC BY 4.0): direção, dramaturgia, plano, lente, luz, continuidade e retenção. Seguir a ordem de leitura obrigatória dela.
- **`seedance-2-5-video-director`** (liyue-aigc, MIT): a sintaxe e os limites do Seedance 2.5, a tabela de travas de cada referência (`@Image N`: papel, quando vale, o que manter, o que **não** herdar) e a auditoria final. Ela escreve em chinês por padrão; aqui, o prompt final vai em inglês, e a conversa com o João em português.

As duas só escrevem prompt. A geração continua dependendo do “pode gerar” do João.

## Regras

- **Uma parte por pedido,** de 5 a 17 s. Se uma sair ruim, refaz só ela.
- **As referências vão sempre na mesma ordem,** porque o prompt chama cada uma pelo número.
- **O formato do prompt é o mesmo da configuração** (9:16 nos dois). O gerador obedece à configuração.
- **As falas são a voz gravada do João,** anexada como áudio de referência, com os tempos iguais aos do prompt.
- **Toda troca de mundo tem um motivo na tela:** um rasgo, um portal, uma mão, um clarão.
- **Cada mundo tem uma regra fixa de visual,** escrita como “sempre” e “nunca”.
- **Um estilo de desenho por geração (lição da Parte B, 09/12/2026):** com as pranchas 3D e de quadrinho no mesmo pedido, e a frase “o mesmo rosto nos dois estilos”, o Seedance desenhou o rosto do quadrinho com a cara do 3D. Cada mundo é gerado à parte, só com a prancha dele. Escrever “a mesma pessoa”, e não “o mesmo rosto”, e descrever como o rosto é desenhado naquele estilo (traço, hachura, sombra).
- **Para um estilo forte, começar de um quadro pronto:** gerar antes uma imagem do primeiro quadro no estilo certo e usar como primeiro quadro do vídeo.
- **Dizer o que não fazer:** sem texto, sem legenda, sem logo, sem personagem de outra marca, sem tela preta no fim.

## Os 7 blocos

```
[1. ABERTURA]
A {duração}-second vertical 9:16 sequence. {Uma frase: quem, onde, que mundos.}

[2. REFERÊNCIAS]
Image 1 = {quem/que mundo, roupa}. Image 2 = {…}. All images show the SAME person:
keep face, hair, earrings and chain identical. Audio 1 = his recorded voice; he speaks
exactly these words with lip sync.

[3. HISTÓRIA]
{O trecho do roteiro em uma ou duas frases.}

[4. LINHA DO TEMPO]
0.0–X.X s: {câmera} — {ação} — {como termina}.
X.X–Y.Y s: …
(Cada fala com o segundo em que começa e o prazo para terminar.)

[5. VISUAL DE CADA MUNDO]
{Mundo A}: {traço, material, luz, cores}. ALWAYS … NEVER …
{Mundo B}: …

[6. ÁUDIO]
Dialogue (Brazilian Portuguese, his voice from Audio 1):
at X.X s "…" — finish by Y.Y s.
Sound effects: {lista com o segundo}. No music. No subtitles.

[7. CHECKLIST DE CONTINUIDADE]
- {o que não pode falhar, uma linha cada}
```
