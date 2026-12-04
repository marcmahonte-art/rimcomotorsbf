// Diagnostic des images : chargement, dimensions réelles vs affichées, ratio.
const { chromium } = require('C:/Users/Lenovo/AppData/Local/npm-cache/_npx/2334a3ea0ef73d73/node_modules/playwright');
const fs = require('fs');

const BASE = 'http://127.0.0.1:3015';
const OUT = 'C:/Users/Lenovo/Desktop/Projet/rimco/apercus/diagnostic';
fs.mkdirSync(OUT, { recursive: true });

(async () => {
  const browser = await chromium.launch({
    executablePath: 'C:/Users/Lenovo/AppData/Local/ms-playwright/chromium-1243/chrome-win64/chrome.exe',
  });
  const page = await browser.newPage({ viewport: { width: 1440, height: 950 }, deviceScaleFactor: 1 });

  for (const name of ['index', 'catalogue', 'services', 'a-propos', 'showroom']) {
    await page.goto(`${BASE}/${name}.html`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(1200);
    await page.screenshot({ path: `${OUT}/${name}-full.png`, fullPage: true });

    const imgs = await page.evaluate(() => {
      return Array.from(document.images).map((i) => {
        const r = i.getBoundingClientRect();
        const src = i.currentSrc || i.src || '';
        return {
          src: src.split('/').pop(),
          complete: i.complete,
          nw: i.naturalWidth,
          nh: i.naturalHeight,
          dispW: Math.round(r.width),
          dispH: Math.round(r.height),
          natRatio: i.naturalHeight ? +(i.naturalWidth / i.naturalHeight).toFixed(2) : null,
          dispRatio: r.height ? +(r.width / r.height).toFixed(2) : null,
          visible: r.width > 0 && r.height > 0,
        };
      });
    });

    const problems = imgs.filter(
      (i) => (!i.complete || i.nw === 0) || (i.visible && i.natRatio && i.dispRatio && Math.abs(i.natRatio - i.dispRatio) > 0.12)
    );
    console.log(`\n=== ${name} (${imgs.length} images) ===`);
    if (!problems.length) console.log('  aucune anomalie de chargement/ratio');
    for (const p of problems) console.log('  ', JSON.stringify(p));
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
