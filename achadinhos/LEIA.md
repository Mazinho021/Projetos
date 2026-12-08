# Achadinhos · vídeo de apresentação

Vídeo vertical (1080 × 1920, 30 fps, 16,5 s) de boas-vindas ao grupo Achadinhos (ofertas da Shopee de casa e eletrônicos). Feito no esquema de motion design: um HTML com three.js, em que cada segundo dá sempre o mesmo quadro.

- `apresentacao-v1.html`: abrir no Chrome do computador para assistir, arrastar o tempo e exportar o MP4. Gerado a partir de `fonte/apresentacao.template.html` por `python3 fonte/montar_html.py v1`, que embute o logo.
- `fonte/render.cjs`: renderiza os quadros com o Playwright (`node fonte/render.cjs apresentacao-v1.html quadros/v1 all`); com `audit`, roda a auditoria e mostra a cue sheet.
- `fonte/sintetizar_som.py`: a trilha (120 BPM, Dó maior) e os efeitos, feitos em código e sincronizados com a cue sheet. Saem em `som/trilha.wav` e `som/efeitos.wav`.
- `narracao/`: o pedido de voz ao Codex (OpusClip, Laomedeia e Zephyr). Quando a voz chegar, os tempos da animação se ajustam à fala, e a mixagem fica com a voz em 0 dB, a trilha em −11 dB e os efeitos em −8 dB, com o final em −14 LUFS.
- Cor da marca: #FB6501, medida com conta-gotas no logo. Fonte dos letreiros: Nunito 900.
