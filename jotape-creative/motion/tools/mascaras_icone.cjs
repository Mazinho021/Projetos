// Gera máscaras do JP e do acento oficiais (2000 px, em coordenadas do quadrado do ícone)
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const L = JSON.parse(fs.readFileSync(process.argv[2])).icon; const out = process.argv[3];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2000, height: 2000 } });
  for (const [nome, d] of [['glifo', L.glyph], ['acento', L.accent], ['quadrado', L.tile]]) {
    await p.setContent(`<body style="margin:0;background:#000"><svg width="2000" height="2000" viewBox="0 0 1000 1000"><path d="${d}" fill="#fff"/></svg></body>`);
    await p.screenshot({ path: `${out}/mascara-${nome}.png` });
  }
  await b.close();
})();
