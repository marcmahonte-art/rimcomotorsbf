// Captures du site en ligne avec défilement complet.
const { chromium } = require('C:/Users/Lenovo/AppData/Local/npm-cache/_npx/2334a3ea0ef73d73/node_modules/playwright');
const fs = require('fs');
const BASE = 'https://marcmahonte-art.github.io/rimcomotorsbf';
const OUT = 'C:/Users/Lenovo/Desktop/Projet/rimco/apercus/diagnostic';
fs.mkdirSync(OUT, { recursive: true });

(async () => {
  const browser = await chromium.launch({
    executablePath: 'C:/Users/Lenovo/AppData/Local/ms-playwright/chromium-1243/chrome-win64/chrome.exe',
  });
  const page = await browser.newPage({ viewport: { width: 1440, height: 950 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  for (const name of ['', 'catalogue.html', 'showroom.html']) {
    const url = `${BASE}/${name}`;
    await page.goto(url, { waitUntil: 'networkidle' });
    const height = await page.evaluate(() => document.body.scrollHeight);
    for (let y = 0; y < height; y += 600) {
      await page.evaluate((v) => window.scrollTo(0, v), y);
      await page.waitForTimeout(100);
    }
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(1200);
    const key = name.replace('.html', '') || 'index';
    await page.screenshot({ path: `${OUT}/live-${key}.png`, fullPage: true });
    const imgs = await page.evaluate(() => Array.from(document.images).map((i) => ({
      src: (i.currentSrc || i.src || '').split('/').pop(),
      complete: i.complete, nw: i.naturalWidth,
    })));
    const bad = imgs.filter((i) => i.src && (!i.complete || i.nw === 0));
    console.log(key, 'images:', imgs.length, 'cassees:', bad.length);
    bad.forEach((b) => console.log('  ', JSON.stringify(b)));
  }
  console.log('erreurs console:', errors.length);
  errors.slice(0, 5).forEach((e) => console.log('  ', e));
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
