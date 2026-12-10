# “OUTRO MUNDO” v5: os três prompts completos, prontos para gerar

Escrito em 10/12/2026, com as correções de `analise-riscos-v4.md` e esta regra do João:

> **A prancha é a base, não um molde.** Ela trava só a identidade: o rosto, o cabelo, o corpo, as proporções e a roupa. As poses, os gestos, as mãos, os olhos e as expressões da prancha **não** são para copiar: eles vêm do roteiro e do prompt.

Por isso cada prompt começa com uma “trava de referência” que diz o que a prancha passa e o que não passa.

**O que mudou em relação à v4:**

- **a trava da prancha:** só a identidade, sem poses, gestos nem expressões;
- **a tarefa de cada mão** escrita em cada cena;
- **o corpo inteiro sempre dentro do quadro;**
- **o som** só com os efeitos listados, sem vozes inventadas nem música;
- **o certo dito no positivo,** com uma lista curta de proibições no fim;
- **o multiverso em 12 s,** com 4 cenas de 3 s, para nada ser pulado;
- **os prompts com uns 4.500 a 5.500 caracteres,** sem repetições;
- **o nome dos filmes no prompt do multiverso (decisão do João em 10/12/2026):** *Spider-Man: Into the Spider-Verse* e *Across the Spider-Verse* como referência de estilo, para o gerador não ter que adivinhar. Nenhuma imagem dos filmes vai junto: a única imagem é a prancha do João, que só trava a identidade. Para não virar o Homem-Aranha, o prompt diz que ele é um personagem novo, sem máscara, sem uniforme e sem o símbolo da aranha. Se o gerador recusar por causa do nome, o prompt volta à versão sem nome, que só descreve o estilo;
- **do trailer que o João mandou (10/12/2026):** velocidade desenhada com rabiscos de nanquim e leve separação de cor, em vez de borrão; luz neon magenta, ciano e violeta, com contorno de luz no corpo; fundos mais suaves, como pintura, com o personagem nítido na frente; um giro de câmera quase de cabeça para baixo no balanço; e a câmera correndo pelo túnel do portal. O trailer fica só aqui, fora do GitHub.

**Decisão padrão (o João pode mudar):** no quarto, ainda no mundo real, ele fica com a pulseira da prancha 3D. O dispositivo laranja só aparece no multiverso.

**Nada foi gerado.** Cada pedido só é gerado depois de o João escrever “pode gerar” para ele.

## Referências de cada pedido

| Pedido | Imagem | Áudio | Flash | Normal |
|---|---|---|---|---|
| 1. Quarto e portal, 12 s | prancha 3D (`prancha-marca-3d.png`) | `voz-v2-quarto-12s.wav` | 120 | 183 |
| 2. Multiverso, 12 s | prancha v3 sem texto (`prancha-aranhaverso-v3-sem-texto.png`), depois de o Codex entregar | nenhum | 120 | 183 |
| 3. Marca e volta, 6 s | prancha 3D | `voz-g3-6s.wav` | 60 | 92 |

Os valores são conferidos de novo com `estimate_cost` antes de gerar, com as referências finais.

---

## Pedido 1 · Quarto e portal (12 s)

```text
A 12-second stylized 3D short film scene, vertical 9:16. A confident young content creator, alone in his dark bedroom at midnight, sees that a client's burger promotion got almost no likes. He turns to his computer, presses Enter, the screen glitches, and a glowing orange hexagonal portal, opened by someone on the other side, unfolds in front of the monitor. A slender feminine comic-book hand reaches out; he shakes it like closing a deal, and it pulls him inside. Four shots, stylized 3D collectible-figure animation, real moving camera.

[Reference lock]
@Image 1 locks only his identity: face, skin tone, curly high-top hair with skin fade, thin mustache, small silver hoop earrings, silver chain, silver bracelet, brown t-shirt, khaki cargo pants, cream sneakers, body proportions and the 3D look. His face: slim oval face, defined jaw, almond-shaped dark brown eyes of natural size, straight nose slightly wide at the tip, full lips. Poses, gestures, hand shapes, expressions, the blue background, the green marks and the layout of @Image 1 are NOT copied: his acting comes only from the storyboard below.
@Audio 1 is his own voice. He speaks only the four lines below, with lip sync, keeping the timbre and relaxed pace of @Audio 1.

[World]
A small dark bedroom with plain dark walls; a black gaming chair; a large monitor on a desk on the RIGHT; a keyboard; a small desk fan. Soft matte 3D materials, shallow depth of field. Light: only the phone (cold white, from below) and the monitor (cold blue, from the right), until the portal adds warm orange light, violet glow and yellow streaks.
His phone: a normal-sized black smartphone, always in his LEFT hand. Its screen is a plain bright surface.

[The portal]
Always exactly six sides, always orange and yellow. A point of orange light in the air in front of the monitor; a small glitching orange hexagon; then thick glowing orange-and-yellow hexagonal frames unfold outward one after another, nested in depth like a tunnel, locking with sharp snaps and slowly rotating in alternating directions, with scanline texture and tiny technical markings. Inside: violet and white light around a blinding white core. Thin violet threads around it, bright yellow streaks shooting outward. Anything crossing it splits into offset magenta and cyan copies for an instant.

[The hand]
A slender feminine hand drawn in flat black comic ink with halftone shading, long fingers, short teal nails, a hoodie cuff and a chunky black wrist device with a glowing orange hexagonal face. Only the hand and forearm come out of the portal. It is the only drawn 2D element in the room.

[Motion and acting]
The camera moves in 3D with real parallax. His full body is always inside the frame when the shot is wide. He moves continuously: weight shifts, breathing, the chair turning, shirt and hair following through. He blinks, his eyes track the phone, the screen and the hand, and his half smile grows slowly; expressions change gradually inside each shot and carry into the next.

[Storyboard]
[0-3s] Extreme close-up, 85mm, slow drift in. Darkness, <a phone notification "plim"> at 0.3s; the phone in his left hand lights his face from below. He reads, blinks once, one eyebrow slowly rises. At 1.5s he lifts his eyes to the camera and says, dry and half-amused, in Brazilian Portuguese: {Postou? Ninguém viu?} <desk fan hum, crickets outside>. End: looking at the camera, half smiling.
[3-6s] Side medium shot, 35mm, the camera circling the chair as it turns. He swings his feet down from the desk <chair creak>; the chair spins toward the monitor on the right; the phone stays in his left hand. At 3.7s, shaking his head with a small exhale, he says in Brazilian Portuguese: {Mas ninguém gosta do que é comum.} His right hand pulls the keyboard closer. End: facing the glowing monitor, leaning forward.
[6-9s] Close-up, 85mm, slow push-in on his face lit cold blue. He rolls his shoulders. At 6.4s, almost whispering, a half smile growing, he says in Brazilian Portuguese: {Toda ideia começa no mundo real…} At 8.2s his right hand presses Enter hard <one sharp keyboard click>; the monitor light on his face glitches into split red, green and blue, the room light flickers <electric buzz>, then total silence. End: eyes on the screen, a confident smile.
[9-12s] Frontal medium shot, 35mm, slow push-in. The portal opens in front of the monitor exactly as described <three sharp snaps, a rising hum, glass cracking>; warm orange light floods his face. The feminine hand reaches out, palm open. He grins and shakes it with his right hand; at 9.7s he says in Brazilian Portuguese: {…mas cresce em outro.} At 11.2s the hand grips and pulls him out of the chair, the phone still in his left hand; his body splits into magenta and cyan copies as it enters the tunnel <deep FWOOSH>. End: the empty chair spinning in front of the glowing portal.

[Sound] Only his four lines and the listed sound effects. No music, no other voices.
[Avoid] subtitles, on-screen text, letters or numbers on screens, posters, logos on clothes or shoes, other people besides the hand, black frames, blue or octagonal portals.
```

---

## Pedido 2 · Multiverso (12 s, sem fala)

```text
A 12-second animated short film scene, vertical 9:16, no dialogue, in the exact animation style of the films Spider-Man: Into the Spider-Verse and Spider-Man: Across the Spider-Verse. A young man falls out of a glowing orange hexagonal portal into a night city drawn like a comic book, is redrawn into his comic outfit as he falls, then tours the city in fluid three-dimensional motion — swinging on webs down an avenue, running and leaping across rooftops — with his phone in his hand, whose screen comes alive along the way. On top of the tallest building he opens his own portal with the device on his wrist and dives in. Four shots.

[Reference lock]
@Image 1 locks only his identity: face, skin tone, curly high-top hair with skin fade, thin mustache, small silver hoop earrings, silver chain, body proportions, and the outfit: open mustard-yellow short-sleeve shirt with a long curved hem, orange long-sleeve top with the sleeves pushed up, white tee with a teal collar, baggy brick-red cargo pants, white belt, white sneakers with light-blue toe and heel, plain sides, and the black device with the orange hexagonal face on his left wrist. Poses, gestures, hand shapes and expressions of @Image 1 are NOT copied: his acting comes only from the storyboard below. Render him as an original new character who lives inside the Spider-Verse films: the same person as @Image 1, but drawn, lit and animated exactly like the main characters of those films. He is not Spider-Man: no mask, no spider suit, no spider emblem.

[Style]
The look of the Spider-Verse films: a 3D-animated world and character rendered to look hand-drawn: varied-weight black ink outlines over the 3D forms, crosshatching on cheekbones, jaw and neck, halftone-dot shading, flat colors with slight offset-print misregistration. His face is hand-inked with narrow almond eyes under heavy upper lids. The city is drawn too: every building, window, water tower, antenna, yellow taxi and elevated-train car has ink outlines, flat colors and halftone dots, at many depths, under a halftone night sky with a big pale moon.
Every frame is crisp and fully drawn; his body, face and hands always stay sharp and readable. Fast motion is drawn, never blurred: loose hand-drawn black ink scribble lines trail behind his limbs, a slight magenta-and-cyan color offset outlines his silhouette for an instant, and ink speed lines streak the background. His motion is smooth, fluid and continuous, with weight.
Light: dramatic night lighting, never flat. Neon magenta, cyan and violet light from signs and windows; a strong colored rim light outlines his silhouette; deep soft shadows. Backgrounds are softer and painterly, like airbrush and watercolor, with glowing out-of-focus city lights, while he stays sharply inked in front.

[Camera and acting]
The camera travels through the city with strong parallax, following him, banking, and passing antennas and train cars close to the lens. His full body always stays inside the frame, around the middle of its height. He blinks, breathes hard after running, his eyes look where he is going, he glances at his phone and his grin grows; expressions change gradually and carry into the next shot.

[Hands and props]
Left hand: always holds his normal-sized black phone. The phone screen shows only a burger photo: dull grey at first, then full color, then glowing and steaming.
Right hand: fires the webs, holds the web line while swinging, touches the rooftop when landing, and taps the wrist device.
The web shot: his right arm snaps straight toward the target, the wrist bent back with the palm facing forward, middle and ring fingers pressed into the palm, index, pinky and thumb extended. A thin white web strand with a black ink outline fires from the center of the inside of his bare right wrist, just below the palm, splats into a small star-shaped web, pulls taut, and swings his body.
The portals: like the hexagonal multiverse portals of Spider-Man: Across the Spider-Verse, always exactly six sides, always orange and yellow; thick glowing hexagonal frames unfolding one after another, nested like a tunnel and rotating, violet and white light inside around a white core, violet threads and yellow streaks around them; anything crossing splits into magenta and cyan copies.

[Storyboard]
[0-3s] Low angle, 24mm, between converging drawn buildings, the camera slowly rotating. A portal unfolds in the night sky and he falls out toward the camera, still in a brown t-shirt and khaki pants, phone in his left hand. His body glitches three times <three glitch crackles at 0.4s, 1.0s and 1.6s>; with each glitch his drawing and outfit change further into @Image 1's comic version, and on the last one the orange device appears on his left wrist. His face goes from surprise to a delighted grin. At 2.2s he fires the first web to a building on the RIGHT <thwip> and his right hand grips the line. End: starting to swing.
[3-6s] Side tracking shot, 35mm, the camera flying beside him. A long, smooth swing from LEFT to RIGHT down an avenue, his feet just above the roofs of yellow taxis, the elevated train passing on the other side close to the lens <wind, a train roaring past>. At the bottom of the arc he lets go, glides for a moment with arms and legs spread while the camera rolls almost upside down with him, then fires a second web higher up. At 4.6s the burger photo on his phone turns from grey to full color <a bright chime>; he glances at it and laughs. End: rising toward the rooftops.
[6-9s] Lateral tracking shot, 24mm, the camera running beside him. He lands on a rooftop, right hand touching the roof, and runs, ducking under an antenna, water towers passing in the foreground; he leaps the gap between two buildings and the camera tilts down for a moment to the street far below <footsteps, wind of the jump>. At 7.4s the burger on his phone glows and steams <a second chime>. End: landing crouched on the edge of the tallest building.
[9-12s] The camera moves slowly half around him, revealing the whole drawn city and the moon. He catches his breath, smiles at the camera, then his right fingers tap the device on his left wrist; a small orange hexagonal hologram flickers up and a portal unfolds in the sky in front of him <three sharp snaps, a deep hum; the wind stops>. He dives in with arms open, phone in hand, splitting into colored copies, and for an instant the camera rushes with him down the tunnel through radial streaks of violet, cyan and magenta light. Only after he passes through, the frame floods with deep royal blue (#2A34FF). End: a frame filled with royal blue.

[Sound] Only the listed sound effects. No music, no voices, no grunts.
[Avoid] subtitles, on-screen text, letters or numbers on the phone, speech balloons, onomatopoeia words, logos on clothes or shoes, a backpack, masks or superhero suits, photographic or realistic buildings, blue or octagonal portals.
```

---

## Pedido 3 · Marca e volta (6 s)

```text
A 6-second stylized 3D short film scene, vertical 9:16. The young man drops out of royal-blue light into a clean brand world; the phone in his hand lights up with the burger photo glowing in full color. Then a hard cut puts him back in his bedroom chair as notifications pour in, and he shows the phone to the camera with a hang-loose sign. Two shots, stylized 3D collectible-figure animation, moving camera.

[Reference lock]
@Image 1 locks only his identity: face, skin tone, curly high-top hair with skin fade, thin mustache, small silver hoop earrings, silver chain, silver bracelet, brown t-shirt, khaki cargo pants, cream sneakers, body proportions and the 3D look. His face: slim oval face, defined jaw, almond-shaped dark brown eyes of natural size, straight nose slightly wide at the tip, full lips. Poses, gestures, hand shapes, expressions, the green marks and the layout of @Image 1 are NOT copied: his acting comes only from the storyboard below.
@Audio 1 is his own voice. He speaks only the two lines below, with lip sync, keeping the timbre and calm pace of @Audio 1.

[World]
Brand world: a flat royal-blue space (#2A34FF) with a soft cream floor and, behind him, a giant royal-blue rounded-square tile with a soft cream edge and a completely blank face. Soft studio light.
Bedroom: the same dark bedroom, plain dark walls, black gaming chair, monitor on the right.
His phone: a normal-sized black smartphone, always in his LEFT hand; its screen is a plain bright surface showing only a burger photo.

[Motion and acting]
The camera moves gently in 3D. His full body stays inside the frame in the wide shot. He moves with weight, blinks and breathes, and his expressions change gradually.

[Storyboard]
[0-3s] Frontal medium-wide shot, 50mm, slow push-in. The frame starts fully royal blue; he drops in and lands crouched on the cream floor <a deep thud>, his right hand touching the floor; he stands and brushes off his t-shirt. He raises the phone in his left hand; its screen lights up bright with the burger photo in full color <a bright chime>. At 0.6s, calm and confident, he says in Brazilian Portuguese: {E eu levo a sua marca pra outro mundo.} End: holding the glowing phone, looking at the camera with a growing smile.
[3-6s] Hard cut to the bedroom, frontal medium shot, 50mm, easing in. He sits in the gaming chair; the phone in his left hand keeps buzzing <plim, plim, plim, plim>; he glances at it, laughs softly, turns the screen toward the camera, and his right hand makes a hang-loose sign: thumb and pinky out, the other three fingers folded. At 4.6s, with a grin, he says in Brazilian Portuguese: {Quer apostar?} End: hang-loose held, phone facing the camera, relaxed smile, still breathing.

[Sound] Only his two lines and the listed sound effects. No music, no other voices.
[Avoid] subtitles, on-screen text, letters or numbers on the tile or the phone, posters, logos on clothes or shoes, other people, a black frame at the end.
```

---

## Na edição (sem crédito)

- um close reto da tela do celular, feito em código, com o post do Beto e o contador de curtidas (3 → 12,4 mil), logo depois de cada momento em que ele olha para a tela;
- a mensagem do Beto, a logo no azulejo e o cartão final;
- a passagem de cor entre os pedidos e o corte dos quadros iniciais, se for preciso.
