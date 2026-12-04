// Diagnostic avec défilement complet pour forcer le chargement des images lazy.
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
  for (const name of ['index', 'catalogue']) {
    await page.goto(`${BASE}/${name}.html`, { waitUntil: 'networkidle' });
    // Defiler lentement pour declencher tous les lazy-loading
    const height = await page.evaluate(() => document.body.scrollHeight);
    for (let y = 0; y < height; y += 600) {
      await page.evaluate((v) => window.scrollTo(0, v), y);
      await page.waitForTimeout(120);
    }
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(1500);
    await page.screenshot({ path: `${OUT}/${name}-scrolled.png`, fullPage: true });
    const imgs = await page.evaluate(() => Array.from(document.images).map((i) => ({
      src: (i.currentSrc || i.src || '').split('/').pop(),
      complete: i.complete, nw: i.naturalWidth, nh: i.naturalHeight,
    })));
    const bad = imgs.filter((i) => !i.complete || i.nw === 0);
    console.log(name, 'images:', imgs.length, 'non chargees:', bad.length);
    bad.forEach((b) => console.log('  ', JSON.stringify(b)));
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
