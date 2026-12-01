#!/usr/bin/env python3
"""Ersetzt in allen HTML-Seiten <img src="/images/x.jpg|png"> durch WebP (falls vorhanden) und ergänzt srcset mit 800-px-Fassung.
Meta-Tags (og:image, twitter:image) bleiben JPEG. Idempotent; wird am Ende der Builder aufgerufen."""
import os, re, subprocess
from urllib.parse import unquote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def dateien():
    a = subprocess.run(['git', 'ls-files', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    b = subprocess.run(['git', 'ls-files', '--others', '--exclude-standard', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    return [f for f in sorted(set(a + b)) if not f.startswith(('_', 'node_modules'))]

def nachruesten(tag, basis):
    pfad = unquote(basis)
    if '-400.webp' not in tag and 'srcset="' in tag and os.path.exists(os.path.join(ROOT, (pfad + '-400.webp').lstrip('/'))):
        tag = tag.replace('srcset="', f'srcset="{basis}-400.webp 400w, ', 1)
    if re.search(r'position:absolute;inset:0|height:\s*1[0-6]\dpx|height: 100%; object-fit: cover|silo-card|object-fit:\s*cover;\s*display:block', tag):
        tag = tag.replace('sizes="(max-width: 820px) 100vw, 1000px"', 'sizes="(max-width: 600px) 50vw, 360px"')
    return tag

def ersetze(m):
    tag = m.group(0)
    src = re.search(r'src="(/images/[^"?]+\.(?:jpe?g|png))"', tag, re.I)
    if not src:
        w = re.search(r'src="(/images/[^"?]+?)(?<!-800)(?<!-400)\.webp"', tag)
        if not w: return tag
        return nachruesten(tag, w.group(1))
    pfad = unquote(src.group(1))
    webp = os.path.splitext(pfad)[0] + '.webp'
    if not os.path.exists(os.path.join(ROOT, webp.lstrip('/'))): return tag
    url_webp = os.path.splitext(src.group(1))[0] + '.webp'
    tag = tag.replace(src.group(1), url_webp, 1)
    klein = os.path.splitext(pfad)[0] + '-800.webp'
    mini = os.path.splitext(pfad)[0] + '-400.webp'
    url_mini = os.path.splitext(src.group(1))[0] + '-400.webp'
    if 'srcset=' in tag and '-400.webp' not in tag and os.path.exists(os.path.join(ROOT, mini.lstrip('/'))):
        tag = re.sub(r'srcset="', f'srcset="{url_mini} 400w, ', tag, count=1)
    if 'srcset=' not in tag and os.path.exists(os.path.join(ROOT, klein.lstrip('/'))):
        url_klein = os.path.splitext(src.group(1))[0] + '-800.webp'
        vor = f'{url_mini} 400w, ' if os.path.exists(os.path.join(ROOT, mini.lstrip('/'))) else ''
        tag = tag.replace(f'src="{url_webp}"', f'src="{url_webp}" srcset="{vor}{url_klein} 800w, {url_webp} 1400w" sizes="(max-width: 820px) 100vw, 1000px"', 1)
    # kleine Kacheln (Grids/Karten): realistische Anzeigebreite statt 100vw
    if re.search(r'position:absolute;inset:0|height:\s*1[0-6]\dpx|height: 100%; object-fit: cover|silo-card|object-fit:\s*cover;\s*display:block', tag) and 'sizes="(max-width: 820px) 100vw, 1000px"' in tag:
        tag = tag.replace('sizes="(max-width: 820px) 100vw, 1000px"', 'sizes="(max-width: 600px) 50vw, 360px"')
    return tag

def main():
    for rel in dateien():
        p = os.path.join(ROOT, rel)
        s = open(p, encoding='utf-8').read()
        neu = re.sub(r'<img\b[^>]*>', ersetze, s)
        if neu != s:
            open(p, 'w', encoding='utf-8').write(neu)

if __name__ == '__main__':
    main(); print('webp ok')
