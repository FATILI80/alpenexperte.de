#!/usr/bin/env python3
"""Bindet das Design (css/neu.css, js/neu.js) in alle Seiten außer Start- und Offline-Seite ein. Läuft am Ende von nav_werkzeuge_inject.py mit. Idempotent."""
import os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = '20261226q'  # bei jeder Änderung an css/neu.css oder routing/neu_vorlage.js erhöhen
KOPF = f'<script>document.documentElement.classList.add("neu")</script><link rel="stylesheet" href="/css/neu.css?v={V}">'
FUSS = f'<script src="/js/neu.js?v={V}" defer onerror="document.documentElement.classList.remove(\'neu\')"></script>'
def main():
    n = 0
    for f in subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '*.html'], capture_output=True, text=True, cwd=ROOT).stdout.split('\n'):
        p = os.path.join(ROOT, f)
        if not f or f.startswith(('_', 'docs/', 'templates/', 'routing/', 'archive/')) or f in ('index.html', 'offline.html', '404.html') or not os.path.exists(p): continue
        t = open(p, encoding='utf-8').read()
        s = re.sub(r'<script>document\.documentElement\.classList\.add\("neu"\)</script><link rel="stylesheet" href="/css/neu\.css[^>]*>|<script src="/js/neu\.js[^>]*></script>', '', t)
        a = s.find('</head>'); b = s.rfind('</body>')
        if a < 0 or b < 0: print('  ohne head/body:', f); continue
        s = s[:a] + KOPF + s[a:b] + FUSS + s[b:]
        if s != t: open(p, 'w', encoding='utf-8').write(s); n += 1
    print('Design eingebunden:', n)
    subprocess.run(['python3', 'routing/startseite_build.py'], cwd=ROOT, check=True)
if __name__ == '__main__': main()
