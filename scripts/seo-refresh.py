#!/usr/bin/env python3
"""One-off SEO refresh for docs/: article descriptions from the article's own
opening, og:image tags, Article structured data, sitemap. Safe to re-run."""
import re, html, json, glob, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
SITE = 'https://bosser.consulting'
idx = {a['slug']: a for a in json.load(open(os.path.join(ROOT, 'data/articles_index.json')))['articles']}

def opening(body, title='', limit=155):
    """First sentences of the article in the author's own words."""
    out = ''
    for p in re.findall(r'<(?:p|div class="reader-text-block__paragraph")[^>]*>(.*?)</(?:p|div)>', body, re.S):
        t = html.unescape(re.sub(r'<[^>]+>', '', p)).strip()
        t = re.sub(r'\s+', ' ', t)
        t = re.sub(r'^subtitle:\s*', '', t)
        if not t or t.startswith('Antti Tevanlinna') or t.lower().rstrip('.') == title.lower().rstrip('.'):
            continue
        t = t.rstrip(' —-')
        if not t.strip('. '): continue
        if t[-1] not in '.!?…:': t += '.'
        out = (out + ' ' + t).strip()
        if len(out) > limit: break
    if len(out) > limit:
        m = [x.end() for x in re.finditer(r'[.!?]["”]?(?=\s)', out[:limit + 1])]
        out = out[:m[-1]] if m and m[-1] > 80 else out[:limit].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    return out

def bad(desc, title):
    return desc.endswith('...') or desc.startswith('Strategic insights and leadership perspectives')

manifest = []
for f in sorted(glob.glob(os.path.join(ROOT, 'articles/*.html'))):
    slug = os.path.basename(f)[:-5]
    s = open(f).read()
    title = html.unescape(re.search(r'<h1 class="article-title">(.*?)</h1>', s, re.S).group(1).strip())
    m = re.search(r'<meta name="description" content="([^"]*)">', s)
    desc = html.unescape(m.group(1))
    if bad(desc, title):
        body = s.split('<div class="article-content">', 1)[1]
        new = opening(body, title)
        if new:
            esc = html.escape(new, quote=True)
            for pat in (r'(<meta name="description" content=")[^"]*(">)',
                        r'(<meta property="og:description" content=")[^"]*(">)',
                        r'(<meta name="twitter:description" content=")[^"]*(">)'):
                s = re.sub(pat, lambda k: k.group(1) + esc + k.group(2), s)
            desc = new
    img = f'{SITE}/og/{slug}.png'
    if 'og:image' not in s:
        s = s.replace('    <!-- Twitter Card -->',
            f'    <meta property="og:image" content="{img}">\n    <meta property="og:image:width" content="1200">\n    <meta property="og:image:height" content="630">\n    <meta property="og:site_name" content="Bosser">\n\n    <!-- Twitter Card -->', 1)
        s = re.sub(r'(<meta name="twitter:description"[^>]*>)', r'\1\n    <meta name="twitter:image" content="' + img + '">', s, count=1)
    date = idx.get(slug, {}).get('publish_date', '')
    date = date if re.match(r'\d{4}-\d\d-\d\d', date or '') else None
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
          "image": img, "inLanguage": "en",
          "author": {"@type": "Person", "name": "Antti Tevanlinna", "url": "https://www.linkedin.com/in/anttitevanlinna/"},
          "publisher": {"@type": "Organization", "name": "Bosser Oy", "url": SITE + "/"},
          "mainEntityOfPage": f"{SITE}/articles/{slug}.html", "url": f"{SITE}/articles/{slug}.html"}
    if date: ld["datePublished"] = date
    block = '    <script type="application/ld+json">\n' + json.dumps(ld, indent=4, ensure_ascii=False).replace('\n', '\n    ') + '\n    </script>\n'
    s = re.sub(r' *<script type="application/ld\+json">.*?</script>\n', '', s, flags=re.S)
    s = s.replace('    <link rel="stylesheet" href="../site.css">\n</head>', block + '    <link rel="stylesheet" href="../site.css">\n</head>', 1)
    assert 'ld+json' in s, f
    open(f, 'w').write(s)
    manifest.append({"slug": slug, "title": title, "date": date, "desc": desc})
json.dump(manifest, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False) if len(sys.argv) > 1 else None
for a in manifest: print(len(a['desc']), a['slug'], '|', a['desc'])
