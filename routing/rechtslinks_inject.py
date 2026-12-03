#!/usr/bin/env python3
"""Stellt sicher, dass jede Seite Impressum und Datenschutz verlinkt (§ 5 DDG: leicht erreichbar)."""
import subprocess, re
LINKS = ('<p class="rechtslinks" style="margin:8px 0 0;font-size:.85rem;"><a href="/impressum.html">Impressum</a> · '
         '<a href="/datenschutz.html">Datenschutz</a> · <a href="/rechtliches/affiliate-transparenz.html">Affiliate-Transparenz</a></p>')
def main():
    n = 0
    for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True).stdout.split():
        if f.startswith('_'): continue
        s = open(f, encoding='utf-8').read()
        if re.search(r'href="[^"]*impressum', s, re.I) and re.search(r'href="[^"]*datenschutz', s, re.I): continue
        if 'class="rechtslinks"' in s: continue
        if '</footer>' in s: s = s.replace('</footer>', LINKS + '</footer>', 1)
        elif '</body>' in s: s = s.replace('</body>', '<footer style="text-align:center;padding:16px;">' + LINKS + '</footer></body>', 1)
        else: continue
        open(f, 'w', encoding='utf-8').write(s); n += 1
    print('Rechtslinks ergänzt:', n)
if __name__ == '__main__': main()
