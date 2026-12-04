#!/usr/bin/env node
// Renders 1200x630 share images into docs/og/.
// Usage: node scripts/generate-og-images.js [manifest.json]
// Without a manifest it renders every article in docs/data/articles_index.json.
// manifest: [{slug, title, kicker?}]. Set CHROMIUM_PATH to use a specific browser.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const page = ({ title, kicker }) => `<!doctype html><html><body style="margin:0;width:1200px;height:630px;background:#0a0a0a;
font-family:Inter,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;display:flex;flex-direction:column;justify-content:center;
padding:0 80px;box-sizing:border-box;border-left:12px solid #ff6b35">
<div style="color:#ff6b35;font-size:24px;font-weight:700;letter-spacing:3px;text-transform:uppercase">${esc(kicker || 'Bosser')}</div>
<div style="color:#fff;font-size:${title.length > 60 ? 54 : 68}px;font-weight:800;line-height:1.12;letter-spacing:-1.5px;margin:28px 0 36px;max-width:1000px">${esc(title)}</div>
<div style="color:#b3b3b3;font-size:26px">Antti Tevanlinna · bosser.consulting</div></body></html>`;
(async () => {
  const items = process.argv[2]
    ? JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))
    : JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'docs', 'data', 'articles_index.json'), 'utf8')).articles
        .map(a => ({ slug: a.slug, title: a.title, kicker: 'Agentic Strategy Newsletter' }));
  const out = path.join(__dirname, '..', 'docs', 'og');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  const p = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  for (const it of items) {
    await p.setContent(page(it));
    await p.screenshot({ path: path.join(out, `${it.slug}.png`) });
  }
  await browser.close();
  console.log(`${items.length} images written to docs/og/`);
})();
