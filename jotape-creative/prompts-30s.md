# Prompts do vídeo “Outro Mundo” (30 s), no modelo de 7 blocos

Tirados de [`roteiro-30s.md`](roteiro-30s.md), no formato de [`modelo-prompt-7-blocos.md`](modelo-prompt-7-blocos.md). **Nada foi gerado.** Só gera quando o João escrever “pode gerar”.

| Parte | Cenas | Tempo no filme | Duração | Referências (nesta ordem) | Voz |
|---|---|---|---|---|---|
| A | 1 a 4: quarto e portal | 0–17 s | 17 s | 1. `prancha-marca-3d.png` · 2. `prancha-aranhaverso-roupa-nova-v2.png` | `audio/voz-parte-a-17s.wav` |
| B | 5 a 8: multiverso, mundo da marca e volta | 17–29 s | 12 s | 1. `prancha-aranhaverso-roupa-nova-v2.png` · 2. `prancha-marca-3d.png` | `audio/voz-parte-b-12s.wav` |

**Custo exato** (`estimate_cost` em 09/12/2026, 720p, com as referências e a voz):

| | Parte A (17 s) | Parte B (12 s) | Total |
|---|---|---|---|
| Seedance 2.5 Flash | 170 | 120 | **290** |
| Seedance 2.5 | 257 | 182 | **439** |

Na hora de gerar, subir a prancha v2 e as duas faixas de voz para o Kairogen (o orçamento usou arquivos do mesmo tipo, e o preço não muda).

A cena 9 (cartão final, 29–30 s) é feita inteira na edição. Na Parte A, a prancha do quadrinho entra só para a mão do portal sair no mesmo traço.

**Feito na edição, por cima do vídeo:** as telas do celular e do monitor, a mensagem do Beto, o contador de curtidas, as onomatopeias, a logo sobre o ícone gigante, o adesivo do monitor, a trilha, os “plim” e o cartão final. Por isso, o prompt pede telas lisas e nenhum texto.

---

## PARTE A — cenas 1 a 4 (17 s)

```
[1. OPENING]
A 17-second vertical 9:16 cinematic sequence. A confident young Brazilian content creator in his dark bedroom at midnight gets a disappointing message on his phone, then a comic-book portal tears open in his computer monitor and an inked comic hand pulls him inside.

[2. REFERENCES]
Image 1 = the main character in the bedroom: smooth stylized 3D collectible-figure style, brown t-shirt, khaki cargo pants, cream sneakers. Use it for his face, hair, body and outfit in the whole sequence.
Image 2 = the same man drawn in the comic-book world. Use it ONLY for the drawing style of the inked comic hand and the comic debris that come out of the portal; he himself does not change style in this part.
Both images show the SAME person: keep his face, curly hair with fade, thin mustache, small hoop earrings and silver chain identical.
Audio 1 = his own recorded voice. He speaks exactly these words, with lip sync, at the times below.

[3. STORY]
At 23:47 a client's post got no likes. Calm and a little cocky, he throws the post onto his monitor, presses Enter, and the monitor rips open like wet paper; an inked comic hand offers him a handshake, he shakes it like closing a deal, and it yanks him into the screen. The empty gaming chair keeps spinning.

[4. TIMELINE]
0.0–0.4 s: black screen, silence.
0.4–2.5 s: a phone screen lights up in the dark and lights his face from below. He is reclined in a gaming chair, feet crossed on the desk. Over-the-shoulder close-up on the phone; he zooms into it with two fingers and raises one eyebrow.
2.5–4.8 s: he looks straight into the camera, dry and half-smiling, and says the first line (2.6 s).
4.8–6.0 s: he drops his feet, spins the chair to face a large monitor and swipes from the phone toward it.
6.0–8.2 s: side medium shot, him in the foreground, monitor glowing behind him. Shaking his head as if he has seen this a thousand times, he says the second line (6.2 s).
8.2–10.0 s: he cracks the knuckles of both hands and pulls the keyboard closer.
10.0–12.6 s: close-up of his face lit by cold blue monitor light, a half smile; almost whispering, he says the third line (10.4 s).
12.6–13.0 s: he hits ENTER hard. Everything freezes for half a second.
13.0–14.6 s: the monitor bulges like wet paper and tears from the inside; halftone dots and torn comic-page pieces fly around the room like confetti; the light shifts from blue to magenta and cyan. A big inked comic-book hand (thick black outline, halftone shading) reaches out of the tear and stops in front of him, open, offering a handshake.
14.6–16.4 s: unafraid, he looks at the hand, then at the camera, shakes it like closing a deal and says the fourth line (15.0 s), with a small grin.
16.4–17.0 s: the hand yanks him out of the chair and he vanishes into the monitor; the camera is sucked in after him while the empty chair keeps spinning in the room.

[5. LOOK]
Bedroom: smooth stylized 3D collectible-figure look, like image 1. Dark room, cold blue monitor light, warm phone glow, gaming chair, desk, keyboard, a fan. ALWAYS this 3D look for the room and for him. Plain undecorated walls: NO posters, no pictures, no characters on the walls.
The phone screen and the monitor screen are ALWAYS plain, flat, evenly lit bright screens with NO text, numbers or images (they are replaced in editing).
Portal: the only comic-book elements are the tear, the halftone confetti and the inked hand, drawn like image 2: black ink outlines, halftone dots, slightly offset colors.

[6. AUDIO]
Dialogue in Brazilian Portuguese, his voice from Audio 1, lip-synced:
2.6 s "Postou? Ninguém viu?" — finish by 4.7 s.
6.2 s "Mas ninguém gosta do que é comum." — finish by 8.0 s.
10.4 s "Toda ideia começa no mundo real…" — finish by 12.4 s.
15.0 s "…mas cresce em outro." — finish by 16.4 s.
Sound effects: room tone with a fan, crickets outside and a low computer hum from 0.4 s; short whoosh at 5.8 s; chair creak at 5.0 s; knuckle cracks at 8.5 s; a sharp keyboard click at 12.6 s, then total silence until 13.0 s; stereo paper tearing and TV static from 13.0 s; a deep FWOOSH at 16.4 s; the chair spinning and creaking, fading away, until 17.0 s.
No music. No narration other than his lines. No subtitles.

[7. CONTINUITY CHECKLIST]
- Same face, curly hair, mustache, earrings and chain in every shot.
- Brown t-shirt, khaki cargo pants, cream sneakers the whole time.
- Phone and monitor screens plain and bright, with no text.
- No text, letters, logos or subtitles anywhere in the frame.
- No posters or characters from other brands on the walls.
- Five fingers on every hand, including the comic hand.
- He is never scared: calm, confident, a little cocky.
- The last frame is him being pulled into the monitor, never a black frame.
```

---

## PARTE B — cenas 5 a 8 (12 s)

```
[1. OPENING]
A 12-second vertical 9:16 sequence. The same young man falls into a comic-book multiverse, swings across the city on a lime-green web, dives through a blue rounded-square portal into a clean 3D brand world, then is back in his bedroom.

[2. REFERENCES]
Image 1 = the man in the comic-book multiverse: comic drawing style, open mustard-yellow short-sleeve shirt over an orange long-sleeve top, white tee with teal collar, baggy brick-red cargo pants with white belt, light-blue and white sneakers.
Image 2 = the same man in smooth stylized 3D collectible-figure style, brown t-shirt, khaki cargo pants, cream sneakers.
Both images show the SAME person: keep his face, curly hair with fade, thin mustache, small hoop earrings and silver chain identical.
Audio 1 = his own recorded voice. He speaks exactly these words, with lip sync, at the times below.

[3. STORY]
The multiverse redraws him in its own style while he falls; he swings on a lime-green web carrying a plain burger post card that gets better with every swing, throws it into a blue icon-shaped portal and dives after it, lands in the 3D brand world back in his own clothes, and ends back in his chair as notifications pour in.

[4. TIMELINE]
0.0–1.2 s: comic-book world. Low angle, he falls head-first toward camera between drawn buildings, still in a brown t-shirt (image 2 outfit, but drawn in the comic style of image 1). He crashes through three comic panels that shatter like glass; with each panel one piece changes: brown t-shirt → open mustard-yellow shirt over orange top; khaki pants → brick-red cargo; cream sneakers → light-blue and white. From 1.2 s he matches image 1 exactly.
1.2–2.0 s: still in mid-air, he points his wrist and shoots a lime-green web that sticks to a building.
2.0–5.0 s: side tracking shot at speed, a big swing across the city. Under his arm he carries a card showing a burger: on the first swing it turns from grey to full color, on the second it steams, on the third it glows lime green.
5.0–7.0 s: from behind him: an electric-blue portal shaped like a rounded square with a glowing border opens in the sky; he throws the card into it and dives after it, arms open; the portal grows until the frame is blue.
7.0–10.0 s: clean 3D brand world (style of image 2), infinite royal-blue and cream space, floating rounded squares and slow lime-green strokes. Back in his brown t-shirt, he lands crouched, stands up slowly, dusts off his shirt, the card lands perfect in his hand; behind him a giant plain blue rounded-square shape. Looking at the camera, calm, he says the first line (7.6 s).
10.0–12.0 s: hard cut to his dark bedroom (3D, image 2 look), he sits in the gaming chair as if he never left, a tiny halftone dot falls on his shoulder; the phone lights up again and again; he turns the phone to the camera, gives a side smile and a hang loose sign, and says the second line (11.0 s).

[5. LOOK]
Multiverse (0.0–5.0 s): animated comic book, like image 1: thick black ink outlines, halftone dots, flat slightly offset colors, animated on twos, night city of drawn buildings. ALWAYS drawn 2D comic style. NEVER 3D, never realistic.
Portal (5.0–7.0 s): electric blue, rounded square, glowing edge, the only blue light in the city.
Brand world (7.0–10.0 s): smooth stylized 3D collectible-figure look, royal blue and cream only, lime-green accents. The giant rounded square behind him is plain, with NO letters (the logo is added in editing).
Bedroom (10.0–12.0 s): same 3D bedroom, dark, cold monitor light. Plain walls, NO posters.
The burger card and the phone screen show NO text or numbers. The phone screen is a plain bright screen.

[6. AUDIO]
Dialogue in Brazilian Portuguese, his voice from Audio 1, lip-synced:
7.6 s "E eu levo a sua marca pra outro mundo." — finish by 9.6 s.
11.0 s "Quer apostar?" — finish by 11.7 s.
Sound effects: strong wind from 0.0 s; three quick page-flip snaps at 0.2, 0.6 and 1.0 s; a web shot "thwip" at 1.3 s; a short magical chime at 2.5, 3.5 and 4.5 s as the card transforms; at 5.0 s everything cuts to a single deep underwater-like hum until 7.0 s; a muffled landing thump at 7.1 s; a crystal "ting" at 9.5 s when the card lands; at 10.0 s four rapid phone notification pings in a row.
No music. No subtitles.

[7. CONTINUITY CHECKLIST]
- Same face, curly hair, mustache, earrings and chain in every shot and in both styles.
- In close-ups his face follows the reference sheets exactly (slim face, defined jaw, thin mustache); never a generic round cartoon face.
- From 1.2 s to 7.0 s the open mustard-yellow shirt is ALWAYS visible over the orange top, in every pose.
- From 7.0 s to the end he wears the brown t-shirt again.
- The multiverse is ALWAYS 2D comic style, never 3D.
- The web is always lime green.
- No text, letters, logos, numbers or onomatopoeia words in the frame.
- No characters from other brands, no masks, no superhero suits.
- Five fingers on every hand.
- The last frame is him with the hang loose sign, never a black frame.
```
