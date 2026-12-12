// Рендер макетов: HTML → PNG. Запуск: node tools/layouts/render.js [имя.html ...]
// Размер кадра берётся из data-атрибутов <body data-w="1080" data-h="1080">.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const DIR = __dirname;
const OUT = path.join(DIR, 'out');

(async () => {
  const args = process.argv.slice(2);
  const files = (args.length ? args : fs.readdirSync(DIR).filter(f => f.endsWith('.html')))
    .map(f => path.isAbsolute(f) ? f : path.join(DIR, f));
  fs.mkdirSync(OUT, { recursive: true });

  const browser = await chromium.launch();
  for (const file of files) {
    const page = await browser.newPage({ deviceScaleFactor: 2 });
    await page.goto('file://' + file);
    await page.waitForLoadState('networkidle');
    const dims = await page.evaluate(() => {
      const b = document.body;
      return { w: +b.dataset.w || 1080, h: +b.dataset.h || 1080 };
    });
    await page.setViewportSize({ width: dims.w, height: dims.h });
    await page.waitForTimeout(250);
    const out = path.join(OUT, path.basename(file).replace(/\.html$/, '.png'));
    await page.screenshot({ path: out });
    console.log(out, dims.w + 'x' + dims.h, '@2x');
    await page.close();
  }
  await browser.close();
})();
