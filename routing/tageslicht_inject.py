#!/usr/bin/env python3
"""Tageslicht-Kasten auf den Wandertouren ab der Oberen Firstalm: spätester Start = Sonnenuntergang − Gehzeit − 30 Min.
Rechnung im Browser (js/tageslicht.js). Idempotent, läuft aus seo_inject."""
import glob, re
KASTEN = ('<div id="tl-box" data-geh="{geh}"{so} style="background:#fff7ed;border:1px solid #fed7aa;border-left:6px solid #ea580c;'
          'border-radius:12px;padding:10px 14px;margin:0 0 14px;">🌅 Tageslicht wird berechnet …</div>'
          '<script src="/js/tageslicht.js?v=20261225" defer></script>')
def main():
    n = 0
    for f in sorted(glob.glob('content/wandern/touren/*.html')):
        s = open(f, encoding='utf-8').read()
        if 'id="tl-box"' in s or '<h2 id="beschreibung"' not in s: continue
        g = re.search(r'⏱️ Gehzeit</b><br>[^<]*?(\d+):(\d\d)', s); st = re.search(r'🚩 Start</b><br>([^<]*)', s)
        if not g or not st or 'Obere Firstalm' not in st.group(1): continue
        geh = int(g.group(1)) * 60 + int(g.group(2))
        i = s.find('<h2 id="beschreibung"')
        s = s[:i] + KASTEN.format(geh=geh, so=' data-sommer="1"' if 'Nicht im Winter gehen' in s else '') + s[i:]
        open(f, 'w', encoding='utf-8').write(s); n += 1
    print('Tageslicht-Kasten ergänzt:', n)
if __name__ == '__main__': main()
