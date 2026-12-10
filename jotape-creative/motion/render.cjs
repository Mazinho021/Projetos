const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
(async () => {
  const [file, dir, opt] = process.argv.slice(2);
  fs.mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const page = await browser.newPage();
  page.on('pageerror', e => console.error('Erro na página:', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error('console:', m.text()); });
  await page.goto(pathToFileURL(path.resolve(file)).href);
  await page.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  const { N, FPS } = await page.evaluate(() => ({ N: window.N, FPS: window.FPS }));
  const frames = opt ? opt.split(',').map(s => Math.round(parseFloat(s) * FPS)) : [...Array(N).keys()];
  for (const f of frames) {
    const url = await page.evaluate(f => window.renderJPG(f), f);
    fs.writeFileSync(path.join(dir, String(f).padStart(5, '0') + '.jpg'), Buffer.from(url.split(',')[1], 'base64'));
  }
  await browser.close();
})();
