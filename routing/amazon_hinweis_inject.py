#!/usr/bin/env python3
"""Pflichthinweis des Amazon-Partnerprogramms auf jeder Seite mit Amazon-Partnerlinks (in der Fußzeile)."""
import subprocess
SATZ = 'Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.'
ZEILE = ('<p class="amz-hinweis" style="margin:6px 0 0;font-size:.8rem;opacity:.85;">' + SATZ +
         ' <a href="/rechtliches/affiliate-transparenz.html">Mehr zu Partnerlinks</a></p>')
def main():
    n = 0
    for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True).stdout.split():
        if f.startswith('_'): continue
        s = open(f, encoding='utf-8').read()
        if 'tag=bb8ozi-21' not in s or 'class="amz-hinweis"' in s or 'qualifizierten Verk' in s: continue
        i = s.rfind('</footer>')
        if i >= 0: s = s[:i] + ZEILE + s[i:]
        elif '</body>' in s: s = s.replace('</body>', '<footer style="text-align:center;padding:12px;">' + ZEILE + '</footer></body>', 1)
        else: continue
        open(f, 'w', encoding='utf-8').write(s); n += 1
    print('Amazon-Hinweis ergänzt:', n)
if __name__ == '__main__': main()
