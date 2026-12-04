// Identifier précisément les ressources 404 sur le site en ligne.
const { chromium } = require('C:/Users/Lenovo/AppData/Local/npm-cache/_npx/2334a3ea0ef73d73/node_modules/playwright');
const BASE = 'https://marcmahonte-art.github.io/rimcomotorsbf';
(async () => {
  const browser = await chromium.launch({
    executablePath: 'C:/Users/Lenovo/AppData/Local/ms-playwright/chromium-1243/chrome-win64/chrome.exe',
  });
  const page = await browser.newPage();
  const bad = [];
  page.on('response', (r) => { if (r.status() >= 400) bad.push(`${r.status()} ${r.url()}`); });
  for (const name of ['', 'catalogue.html', 'services.html', 'a-propos.html', 'showroom.html']) {
    await page.goto(`${BASE}/${name}`, { waitUntil: 'networkidle' });
  }
  console.log(bad.length ? bad.join('\n') : 'aucune ressource 404');
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
