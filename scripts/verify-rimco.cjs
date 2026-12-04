// Vérification visuelle du site Rimco Motors rebrandé.
const { chromium } = require('C:/Users/Lenovo/AppData/Local/npm-cache/_npx/2334a3ea0ef73d73/node_modules/playwright');
const fs = require('fs');

const OUT = 'apercus/rimco';
fs.mkdirSync(OUT, { recursive: true });

(async () => {
  const browser = await chromium.launch({
    executablePath: 'C:/Users/Lenovo/AppData/Local/ms-playwright/chromium-1243/chrome-win64/chrome.exe',
  });
  const errors = [];
  const page = await browser.newPage({ viewport: { width: 1440, height: 950 }, deviceScaleFactor: 1 });
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message));

  for (const name of ['index', 'catalogue', 'services', 'a-propos', 'showroom']) {
    await page.goto(`http://127.0.0.1:3015/${name}.html`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(900);
    await page.screenshot({ path: `${OUT}/${name}-top.png` });
    const info = await page.evaluate(() => ({
      title: document.title,
      h1: document.querySelector('h1')?.textContent?.trim(),
      cards: document.querySelectorAll('[data-kl-card], .sy-card[data-vehicle]').length,
      whatsapp: document.querySelector('a[href*="wa.me"]')?.getAttribute('href'),
      phone: document.body.textContent.includes('+226 54 62 21 74'),
      address: document.body.textContent.includes('1503, 01 BP'),
      oldRefs: /PS Motor|Toyota|Changan|Landwind|Skynomad|Jetour|Mercedes|Lexus|Zotye|Garantie 1 an/i.test(document.body.textContent),
      // Ignore les <img> sans src (ex. image du dialogue fiche véhicule,
      // alimentée dynamiquement lors de l'ouverture).
      brokenImages: Array.from(document.images)
        .filter((i) => i.getAttribute('src') && i.complete && i.naturalWidth === 0)
        .map((i) => i.getAttribute('src')),
    }));
    console.log(name, JSON.stringify(info));
  }

  // Accueil : sections clés
  await page.goto('http://127.0.0.1:3015/index.html', { waitUntil: 'networkidle' });
  for (const [sel, file] of [['.kl-cats', 'categories'], ['#arrivees', 'arrivees'], ['#nous-trouver', 'contact'], ['#pourquoi-rimco-motors', 'pourquoi'], ['.kl-brands', 'marques'], ['.sy-footer', 'footer']]) {
    const el = await page.$(sel);
    if (el) {
      await el.scrollIntoViewIfNeeded();
      await page.waitForTimeout(700);
      await page.screenshot({ path: `${OUT}/home-${file}.png` });
    }
  }

  // Mobile
  const mobile = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
  await mobile.goto('http://127.0.0.1:3015/index.html', { waitUntil: 'networkidle' });
  await mobile.waitForTimeout(700);
  await mobile.screenshot({ path: `${OUT}/home-mobile.png` });

  console.log('errors:', errors.length ? errors.join(' | ') : 'none');
  await browser.close();
})();
