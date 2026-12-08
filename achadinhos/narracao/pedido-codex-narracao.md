# Pedido para o Codex: narração da apresentação do Achadinhos

Criado em 08/12/2026 no Claude Code, que não tem a geração de voz do OpusClip. O vídeo é a apresentação do grupo **Achadinhos** (ofertas da Shopee de casa e eletrônicos), um vídeo vertical de 16,5 s que dá as boas-vindas a quem entrou no grupo. Ele está em [`../apresentacao-v1.html`](../apresentacao-v1.html), e este pedido é só da voz.

**Este pedido não é da série “A parte que faltou”.** Ler só o [`AGENTS.md`](../../AGENTS.md) e este arquivo. Não ler o `CLAUDE.md` nem o `NOTAS.md`, e não alterar nenhum arquivo fora de `achadinhos/narracao/`.

## Branch

- Criar a branch `codex/achadinhos` a partir da `claude/eloquent-knuth-mwviux`, que tem este pedido.
- Fazer commit e push nela, nesta mesma conversa, logo depois de cada gravação pronta. Nunca usar `push --force`.

## O que gerar

São duas gravações com o mesmo texto, em duas vozes femininas, para o criador escolher a melhor.

1. **Laomedeia (voz principal, animada):**
   - gerar com [`pedido-narracao-laomedeia.json`](pedido-narracao-laomedeia.json);
   - salvar em `narracao-laomedeia.wav`, com o registro em `narracao-laomedeia-job.json`.
2. **Zephyr (segunda opção, mais clara):**
   - gerar com [`pedido-narracao-zephyr.json`](pedido-narracao-zephyr.json);
   - salvar em `narracao-zephyr.wav`, com o registro em `narracao-zephyr-job.json`.

Tudo vai em `achadinhos/narracao/`. O texto das duas é este:

> Sejam bem-vindos ao Achadinhos! Aqui tem achadinho de casa, de cozinha e eletrônicos, tudo da Shopee. Todo dia, às nove da manhã, chegam cinco produtos. E às sete da noite... mais cinco! Fica de olho e boas compras!

## Custo

Cada gravação tem uns 15 s e deve custar **1 crédito**, ou seja, uns **2 créditos** no total. O valor certo é o que o Codex mostrar antes de executar. A geração é paga e foi pedida pelo criador.

## Regras

- **Mandar os campos `voice`, `style` e `text` de cada JSON sem mudar nada.** O `style` já tem menos de 500 caracteres.
- **Não editar os áudios.**
- **Conferir cada gravação:** registrar no job a transcrição do faster-whisper `medium`, sem dar o texto como dica.
- **Se uma palavra sair trocada:** avisar na resposta, sem gerar de novo. O Claude Code confere e decide.
- **Se o serviço disser que já existe um job com a mesma `idempotencyKey`,** usar esse resultado em vez de pagar de novo.
- **Se não der para baixar os WAV,** gravar o nome e o link temporário de cada um em `achadinhos/narracao/links-temporarios.json`, fazer commit e push e avisar. O Claude Code baixa os arquivos antes de os links expirarem.

## Depois

O Claude Code junta a branch, confere as vozes e ajusta os tempos da animação à fala. A mixagem fica com a voz na frente, a trilha 11 dB abaixo e os efeitos 8 dB abaixo, com o final em −14 LUFS.
