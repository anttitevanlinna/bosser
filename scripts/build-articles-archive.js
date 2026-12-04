#!/usr/bin/env node
// Writes docs/articles/index.html: a plain, static list of every article,
// so people and search engines can reach all articles without JavaScript.
// Usage: node scripts/build-articles-archive.js
const fs = require('fs');
const path = require('path');

const docs = path.join(__dirname, '..', 'docs');
const { articles } = JSON.parse(fs.readFileSync(path.join(docs, 'data', 'articles_index.json'), 'utf8'));
const esc = s => String(s).replace(/&(?!#?\w+;)/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const isDate = d => /^\d{4}-\d{2}-\d{2}/.test(d || '');
const fmt = d => new Date(d + 'T12:00:00Z').toLocaleDateString('en-US', { month: 'short', day: 'numeric', timeZone: 'UTC' });

const published = articles.filter(a => fs.existsSync(path.join(docs, 'articles', `${a.slug}.html`)));
const dated = published.filter(a => isDate(a.publish_date)).sort((a, b) => b.publish_date.localeCompare(a.publish_date));
const undated = published.filter(a => !isDate(a.publish_date));

const groups = new Map();
dated.forEach(a => {
    const year = a.publish_date.slice(0, 4);
    if (!groups.has(year)) groups.set(year, []);
    groups.get(year).push(a);
});
if (undated.length) groups.set('Earlier', undated);

const item = a => `                    <li><a href="${a.slug}.html">${esc(a.title)}</a>${isDate(a.publish_date) ? ` <time datetime="${a.publish_date.slice(0, 10)}">${fmt(a.publish_date.slice(0, 10))}</time>` : ''}</li>`;
const sections = [...groups].map(([year, list]) => `                <h2>${year}</h2>
                <ul class="archive-list">
${list.map(item).join('\n')}
                </ul>`).join('\n');

const description = `All ${published.length} articles from the Agentic Strategy newsletter by Antti Tevanlinna, newest first.`;
const html = `<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>All articles | Agentic Strategy newsletter - Bosser</title>
    <script defer src="https://cloud.umami.is/script.js" data-website-id="eb766906-49ac-4f5c-941c-b107cf0e7c4f"></script>
    <meta name="description" content="${description}">
    <link rel="stylesheet" href="../styles.css">
    <link rel="canonical" href="https://bosser.consulting/articles/">
    <link rel="icon" href="../training/favicon.svg" type="image/svg+xml">
    <meta property="og:type" content="website">
    <meta property="og:title" content="All articles | Agentic Strategy newsletter">
    <meta property="og:description" content="${description}">
    <meta property="og:url" content="https://bosser.consulting/articles/">
    <meta property="og:image" content="https://bosser.consulting/og/bosser.png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:site_name" content="Bosser">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:image" content="https://bosser.consulting/og/bosser.png">
    <link rel="stylesheet" href="../site.css">
    <style>
        .archive h2 { font-size: 1rem; letter-spacing: 0.08em; text-transform: uppercase; color: #ff6b35; margin: 48px 0 8px; }
        .archive ul.archive-list { list-style: none; padding: 0; margin: 0; }
        .archive ul.archive-list li { margin: 0; display: flex; justify-content: space-between; align-items: baseline; gap: 24px; padding: 14px 0; border-bottom: 1px solid #333333; }
        .archive-list a { color: #ffffff; text-decoration: none; font-size: 1.125rem; }
        .archive-list a:hover { color: #ff6b35; }
        .archive-list time { color: #666666; font-size: 0.875rem; white-space: nowrap; }
        .archive { padding-bottom: 96px; }
    </style>
</head>
<body>
    <nav class="site-nav" aria-label="Main navigation">
        <div class="site-nav-inner">
            <a class="site-brand" href="../">Bosser</a>
            <ul class="site-links">
                <li><a href="../training/">Training</a></li>
                <li><a href="../#proof">Approach</a></li>
                <li><a href="../#articles" aria-current="true">Thinking</a></li>
                <li><a href="../#contact">Contact</a></li>
            </ul>
        </div>
    </nav>

    <main>
        <header class="article-header">
            <div class="container">
                <div class="article-meta">
                    <span>Agentic Strategy newsletter</span>
                    <span>${published.length} articles</span>
                </div>
                <h1 class="article-title">All articles</h1>
            </div>
        </header>

        <div class="article-content archive">
            <div class="container">
${sections}
            </div>
        </div>
    </main>
</body>
</html>
`;
fs.writeFileSync(path.join(docs, 'articles', 'index.html'), html);
console.log(`docs/articles/index.html written with ${published.length} articles`);
