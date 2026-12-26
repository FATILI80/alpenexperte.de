#!/usr/bin/env python3
"""Setzt im Hauptmenü aller Seiten als ersten Eintrag "🧰 Alle Werkzeuge" (20.12.2026, von Fatih freigegeben). Idempotent."""
import glob, os
MARK = 'data-nav="werkzeuge"'
LI = ('<li><a href="/content/werkzeuge/index.html" class="nav-link" ' + MARK +
      ' style="color:var(--color-primary);font-weight:700;">🧰 Alle Werkzeuge</a></li>\n                    ')
def main():
    n = 0
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    for f in glob.glob('*.html') + glob.glob('content/**/*.html', recursive=True):
        s = open(f, encoding='utf-8').read()
        a = s.find('<ul class="nav-list">')
        if a < 0 or MARK in s: continue
        i = s.find('<li', a)
        s = s[:i] + LI + s[i:]
        open(f, 'w', encoding='utf-8').write(s); n += 1
    print('Menüeintrag Werkzeuge ergänzt:', n)
if __name__ == "__main__":
    main()
    import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import navi_inject; navi_inject.main()
    import farben_inject; farben_inject.main()
    import neu_inject; neu_inject.main()
