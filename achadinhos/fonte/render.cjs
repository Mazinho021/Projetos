// uso: node render.cjs pagina.html saida [2.5,4.6] [sub]
//   com lista de segundos → só esses quadros; sem lista → o filme inteiro em PNG
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
(async () => {
  const [file, dir, opt, sub] = process.argv.slice(2);
  fs.mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch({ args: ['--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage();
  page.on('pageerror', e => console.error('Erro na página:', e.message));
  page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') console.error('console:', m.text()); });
  await page.goto(pathToFileURL(path.resolve(file)).href + (sub ? `?sub=${sub}` : ''));
  await page.waitForFunction(() => window.READY === true, null, { timeout: 180000 });
  if (opt === 'audit') { console.log((await page.evaluate(() => audit())).join('\n') || 'Auditoria limpa'); console.log(await page.evaluate(() => cueSheet())); await browser.close(); return; }
  const { N, FPS } = await page.evaluate(() => ({ N: window.N, FPS: window.FPS }));
  const frames = opt && opt !== 'all' ? opt.split(',').map(s => Math.round(parseFloat(s) * FPS)) : [...Array(N).keys()];
  const t0 = Date.now();
  for (const f of frames) {
    const url = await page.evaluate(f => window.renderPNG(f), f);
    fs.writeFileSync(path.join(dir, String(f).padStart(5, '0') + '.png'), Buffer.from(url.split(',')[1], 'base64'));
    if (f % 30 === 0) console.log('quadro', f, ((Date.now() - t0) / 1000).toFixed(0) + ' s');
  }
  await browser.close();
})();
