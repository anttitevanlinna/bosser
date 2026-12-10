// Screenshot every <figure> of a page: node shot_figures.js <url> <out-prefix> [scale]
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 1248, height: 900 }, deviceScaleFactor: Number(process.argv[4] || 1) });
  await p.goto(process.argv[2]);
  await p.waitForTimeout(1200);
  const figs = await p.$$('figure');
  for (let i = 0; i < figs.length; i++) await figs[i].screenshot({ path: process.argv[3] + i + '.png' });
  console.log(figs.length);
  await b.close();
})();
