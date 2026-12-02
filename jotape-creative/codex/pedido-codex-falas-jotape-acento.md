# Pedido para o Codex — falas do vídeo da jotápe.creative (roteiro do acento)

Criado em 02/12/2026 no Claude Code. **Substitui o [`pedido-codex-locucao-jotape.md`](pedido-codex-locucao-jotape.md)** (gravação única na voz Puck), que não chegou ao GitHub.

As falas entregues em `voz-opusclip-jotape-apresentacao/` (“Toda marca começa do zero…”) são de outro roteiro e **não servem** para este vídeo. Este pedido grava as falas do vídeo que já está pronto, em `jotape-creative/entrega/jotape-apresentacao-v1.mp4`.

Leia só este arquivo e o [`vozes-jotape-acento.json`](vozes-jotape-acento.json). Não altere nenhum outro arquivo do projeto.

## O que gerar

**8 falas,** uma por arquivo, todas na voz **Sadachbia**, no OpusClip, com o `texto` e a `direcao` de cada item do JSON:

| Arquivo | Fala | Entra no vídeo |
|---|---|---|
| `acento00.wav` | Tem marca que passa batido. | 0,2 s |
| `acento01.wav` | A não ser que tenha acento. | 3,0 s |
| `acento02.wav` | Prazer, a gente é a jotápe. | 5,0 s |
| `acento03.wav` | A gente coloca o acento na sua marca. | 6,5 s |
| `acento04.wav` | Identidade visual. Social media. Campanhas. Motion design. | 9,5 s |
| `acento05.wav` | Ideia vira marca. Marca vira movimento. | 19,2 s |
| `acento06.wav` | Bora dar acento pra sua marca? Fala com a gente. | 23,9 s |
| `acento07.wav` | Jotápe Creative. | 28,8 s |

- **Pronúncia:** “jotápe” tem três sílabas, **jo-TÁ-pe**, com a tônica no “tá”. “Creative”, “social media” e “motion design” em inglês.
- **As falas 04 e 05 têm pausas dentro** (1,5 s entre os itens da lista e 1 s entre as duas frases). Não corte as pausas: o Claude Code separa as frases e encaixa cada uma no segundo certo.

**Custo:** pela entrega anterior, **1 crédito por fala, uns 8 créditos**. Vale o que o Codex mostrar. **Mostre o custo e espere o ok do criador antes de gerar.**

## Onde salvar

- Pasta `voz-opusclip-jotape-acento/`, na raiz do repositório, como a `voz-opusclip-jotape-apresentacao/`.
- Os 8 WAV e um `vozes.json` no mesmo formato da entrega anterior: para cada fala, `arquivo`, `texto`, `texto_enviado`, `direcao`, `job_id`, `idempotency_key`, `creditos_cobrados`, `duracao_segundos` e a transcrição do faster-whisper `medium`, sem dar o texto como dica.

## Regras

- **Não editar os áudios** e não gerar de novo por conta própria. Se uma palavra sair trocada, avisar na resposta.
- **Se já existir um job com a mesma `idempotency_key`,** usar esse resultado em vez de pagar de novo.
- **Se não der para baixar os WAV,** gravar os links temporários em `voz-opusclip-jotape-acento/links-temporarios.json` e avisar.

## Commit e push

- Repositório: **https://github.com/Mazinho021/Projetos**
- Branch: **`codex/crimecarton`**, a mesma da entrega anterior. Nunca usar `push --force`.
- Fazer commit e push **logo depois de cada fala pronta**, e de novo no fim com o `vozes.json`. Responder com o hash do último commit.
