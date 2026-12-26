#!/usr/bin/env python3
"""BreadcrumbList (JSON-LD) für Seiten, die noch keine haben – aus Pfad und Seitentiteln."""
import subprocess, re, os, json, html
SKIP = {'index.html', 'impressum.html', 'datenschutz.html', 'haftungsausschluss.html', 'offline.html', '404.html', 'kontakt.html'}
def titel(p):
    try: s = open(p, encoding='utf-8').read()
    except OSError: return None
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S) or re.search(r'<title>(.*?)</title>', s, re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else None
    if not t: return None
    t = re.sub(r'^[^\wÄÖÜäöü]+', '', t).split(' | ')[0].split(' – ')[0].strip()
    return t[:70]
def main():
    n = 0
    for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True).stdout.split():
        if f.startswith('_') or f in SKIP: continue
        s = open(f, encoding='utf-8').read()
        if 'BreadcrumbList' in s or '</head>' not in s: continue
        items = [('Startseite', 'https://alpenexperte.de/')]
        teile = f.split('/')[:-1]
        for i in range(1, len(teile) + 1):
            idx = '/'.join(teile[:i]) + '/index.html'
            if idx != f and os.path.exists(idx):
                t = titel(idx)
                if t: items.append((t, 'https://alpenexperte.de/' + idx))
        t = titel(f)
        if not t: continue
        items.append((t, 'https://alpenexperte.de/' + f))
        ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
              'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': a, 'item': b} for i, (a, b) in enumerate(items)]}
        s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>', 1)
        open(f, 'w', encoding='utf-8').write(s); n += 1
    print('Breadcrumbs ergänzt:', n)
if __name__ == '__main__': main()
