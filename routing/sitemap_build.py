#!/usr/bin/env python3
"""Sitemap aus allen veröffentlichten HTML-Seiten; lastmod = letztes Commit-Datum der Datei."""
import subprocess, os, re
from datetime import date
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
BASIS = 'https://alpenexperte.de/'
AUS = ('_', 'docs/', 'templates/', 'routing/')
AUS_DATEI = {'offline.html', 'produktvergleich.html', 'content/beobachtung/index.html', 'content/warnung/index.html', 'content/vorschau/heute.html'}
files = [f for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True).stdout.split()
         if not f.startswith(AUS) and f not in AUS_DATEI]
heute = date.today().isoformat()
zeilen = []
for f in sorted(files):
    d = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f], capture_output=True, text=True).stdout.strip() or heute
    if f == 'index.html':
        loc, prio = BASIS, '1.0'
    else:
        loc = BASIS + (f[:-len('index.html')] if f.endswith('/index.html') else f)
        prio = '0.8' if f.count('/') <= 2 and not f.startswith(('impressum', 'datenschutz', 'haftungs', 'rechtliches', 'kontakt')) else '0.5'
    m = re.search(r'rel="canonical" href="([^"]+)"', open(f, encoding='utf-8', errors='ignore').read())
    if m and m.group(1).startswith(BASIS):
        loc = m.group(1)
    zeilen.append(f'  <url><loc>{loc}</loc><lastmod>{d}</lastmod><priority>{prio}</priority></url>')
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(zeilen) + '\n</urlset>\n')
print(len(zeilen), 'URLs')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
