# Pedido para o Codex — locução do vídeo da jotápe.creative

Criado em 01/12/2026 no Claude Code, que não tem a geração de voz do OpusClip. O vídeo de apresentação da jotápe.creative já está pronto sem voz, em `jotape-creative/entrega/`. Falta a locução.

Leia só este arquivo e o JSON abaixo. Não altere nenhum outro arquivo do projeto.

## O que gerar

1. **Uma gravação**, com os parâmetros de [`pedido-locucao-jotape.json`](pedido-locucao-jotape.json) (voz Puck, português do Brasil).
2. Salvar em `jotape-creative/codex/locucao-jotape.wav`, com o registro em `locucao-jotape-job.json`.

**Custo:** deve ser **1 crédito** (uns 25 s de fala), mas vale o que o Codex mostrar. **Mostre o custo e espere o ok do criador antes de gerar.**

## Regras

- **Não editar o áudio.** O Claude Code corta as frases e encaixa cada uma no segundo certo do vídeo.
- **Conferir a gravação** com o faster-whisper `medium`, sem dar o texto como dica, e registrar a transcrição no job.
- **Se uma palavra sair trocada,** avisar na resposta, sem gerar de novo.
- **Se já existir um job com a mesma `idempotencyKey`,** usar esse resultado em vez de pagar de novo.
- **Se não der para baixar o WAV,** gravar o link temporário em `jotape-creative/codex/links-temporarios.json` e avisar (item 6 do `AGENTS.md`).

## Branch

Criar a branch `codex/jotape-locucao` a partir da `claude/kind-babbage-hf550m`, fazer commit e push logo depois da gravação pronta. Nunca usar `push --force`.

## Onde cada frase entra no vídeo (para referência)

| Segundo | Frase |
|---|---|
| 0,2 | Tem marca que passa batido. |
| 3,0 | A não ser que tenha acento. |
| 5,0 | Prazer, a gente é a jotápe. |
| 6,4 | A gente coloca o acento na sua marca. |
| 9,5 · 11,9 · 14,3 · 16,7 | Identidade visual. · Social media. · Campanhas. · Motion design. |
| 19,2 · 21,1 | Ideia vira marca. · Marca vira movimento. |
| 23,9 | Bora dar acento pra sua marca? Fala com a gente. |
| 28,8 | jotápe ponto creative. |
