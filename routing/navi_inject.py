#!/usr/bin/env python3
"""Bindet js/navi.js (Kompass-Navigation: Suche, Jetzt passend, Abschnitte) in lange Seiten ein. Läuft am Ende von nav_werkzeuge_inject.py mit."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import subprocess
SEITEN = [f for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True, cwd=ROOT).stdout.split()
          if not f.startswith(('_', 'docs/', 'templates/', 'content/en/')) and f not in ('offline.html', '404.html', 'index.html') and not f.startswith('routing/')]
TAG = '<script src="/js/navi.js?v=20261226r" defer></script>'


def main():
    n = 0
    for s in SEITEN:
        p = os.path.join(ROOT, s)
        if not os.path.exists(p):
            continue
        t = open(p, encoding='utf-8').read()
        neu = re.sub(r'<script src="/js/(?:kapitel|navi)\.js[^"]*" defer></script>', '', t)
        neu = neu.replace('</body>', TAG + '</body>', 1)
        # 3D-Flug-Knopf für Seiten mit kleinen Tourenkarten (MTB, Nordic Walking, Klettern)
        if ('class="mini-karte" data-route=' in neu or 'class="flug3d' in neu) and '/js/flug3d.js' not in neu and s != 'gravel.html':
            neu = neu.replace('</body>', '<script src="/js/flug3d.js?v=20261226w" defer></script></body>', 1)
        if neu != t:
            open(p, 'w', encoding='utf-8').write(neu); n += 1
    print('Kompass-Navigation eingebunden:', n)
    import sys as _s; _s.path.insert(0, os.path.join(ROOT, 'routing'))
    _alt = os.getcwd(); os.chdir(ROOT)
    import navi_index_build; navi_index_build.main()
    os.chdir(_alt)


if __name__ == '__main__':
    main()
