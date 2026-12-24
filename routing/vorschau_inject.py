"""Vorschautexte zum Teilen (og:title, og:description, og:url) an Titel, Beschreibung und Adresse der jeweiligen Seite angleichen.
Grund: Seiten entstanden als Kopie einer Vorlage und behielten deren Vorschautext. Die Startseite behält ihren eigenen Text."""
import re, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def angleichen(s, rel):
    e = s.find('</head>')
    if e < 0 or rel == 'index.html': return s
    k, rest = s[:e], s[e:]
    t = re.search(r'<title>(.*?)</title>', k, re.S)
    d = re.search(r'<meta name="description"\s+content="([^"]*)"', k)
    werte = {'title': t and t[1].strip().replace('"', '&quot;'), 'description': d and d[1], 'url': 'https://alpenexperte.de/' + rel}
    c = re.search(r'rel="canonical" href="([^"]+)"', k)
    if c: werte['url'] = c[1]
    for name, w in werte.items():
        if w: k = re.sub(r'(<meta property="og:' + name + r'"\s+content=")[^"]*"', lambda m: m[1] + w + '"', k)
    return k + rest
def main():
    n = 0
    for rel in subprocess.run(['git', 'ls-files', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split('\n'):
        if not rel or rel.startswith('routing/'): continue
        p = os.path.join(ROOT, rel); s = open(p, encoding='utf-8').read(); neu = angleichen(s, rel)
        if neu != s: open(p, 'w', encoding='utf-8').write(neu); n += 1
    print('Vorschautexte angeglichen:', n)
if __name__ == '__main__': main()
