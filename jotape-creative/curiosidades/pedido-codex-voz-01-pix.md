# Pedido para o Codex: voz do vídeo 1 de curiosidades (jotápe.creative)

Criado em 13/12/2026 no Claude Code. **Este pedido não é da série “A parte que faltou”.** É do canal de curiosidades da jotápe.creative, na pasta `jotape-creative/curiosidades/`, e as regras da série não valem aqui.

**Só três vozes no OpusClip: nenhuma imagem e nada no Kairogen.** Não alterar nenhum outro arquivo. Fazer tudo nesta conversa.

## Ordem

1. Criar a branch `codex/jotape-curiosidades-voz` a partir da `claude/blissful-keller-n9g5rw`, que já contém este pedido. Nunca usar `push --force`.
2. **Mostrar o custo das três gerações e esperar o ok do criador.**
3. Gerar a narração no OpusClip, uma vez para cada pedido, com os parâmetros exatos de cada JSON (`voice`, `style` e `text`), sem mudar o texto e sem encurtar o estilo, que já tem menos de 500 caracteres:
   - `jotape-creative/curiosidades/pedido-voz-01-pix-puck.json`
   - `jotape-creative/curiosidades/pedido-voz-01-pix-fenrir.json`
   - `jotape-creative/curiosidades/pedido-voz-01-pix-sadachbia.json`
4. Salvar cada áudio em WAV, sem editar, em `jotape-creative/curiosidades/voz-01-pix-puck.wav`, `voz-01-pix-fenrir.wav` e `voz-01-pix-sadachbia.wav`.
5. **Se não der para baixar os WAV,** gravar o nome e o link temporário de cada um em `jotape-creative/curiosidades/links-temporarios.json`, fazer o commit e o push e avisar. O Claude baixa os arquivos antes de os links expirarem.
6. Fazer o commit e o push na `codex/jotape-curiosidades-voz` logo depois de cada voz pronta, e responder com o link do commit.

## A voz

Rapaz de uns 22 anos, apresentador de curiosidades: jovem, animado e simpático, como quem conta uma descoberta a um amigo. As três vozes (Puck, Fenrir e Sadachbia) são testes para o criador escolher a do canal.
