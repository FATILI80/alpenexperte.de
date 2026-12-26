#!/usr/bin/env python3
"""Index für die Kompass-Navigation: alle Seiten mit ihren Abschnitten (h2/h3) -> js/navi-index.json.
Sprungziel je Abschnitt: #ah-<slug>; js/navi.js findet die Überschrift im Browser über denselben Slug."""
import html, json, re, subprocess, unicodedata


def slug(t):
    t = t.lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')):
        t = t.replace(a, b)
    t = unicodedata.normalize('NFKD', t)
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t[:50]


def text(x):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x))).strip()


def main():
    files = [f for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True).stdout.split()
             if not f.startswith(('_', 'docs/', 'templates/', 'content/en/', 'routing/', 'content/beobachtung/', 'content/warnung/', 'content/vorschau/')) and f not in ('offline.html', '404.html', 'suche.html')]
    idx = []
    for f in sorted(files):
        s = open(f, encoding='utf-8', errors='ignore').read()
        m = s.find('<main'); z = s.find('</main>')
        teil = s[m:z] if m >= 0 and z > m else s
        t = re.search(r'<title>(.*?)</title>', s, re.S)
        titel = html.unescape(re.sub(r'\s*\|\s*alpenexperte\.de\s*$', '', t.group(1).strip())) if t else f
        secs, seen = [], set()
        for tag, inner in re.findall(r'<(h[23])[^>]*>(.*?)</\1>', teil, re.S):
            tt = text(inner)
            if not tt or len(tt) > 90:
                continue
            sl = slug(re.sub(r'^[^\wÄÖÜäöü]+', '', tt))
            if not sl or sl in seen:
                continue
            seen.add(sl)
            secs.append([sl, tt, 2 if tag == 'h2' else 3])
        u = '/' + ('' if f == 'index.html' else f)
        idx.append({'u': u, 't': titel, 's': secs[:80]})
    json.dump(idx, open('js/navi-index.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('navi-index:', len(idx), 'Seiten,', sum(len(i['s']) for i in idx), 'Abschnitte')


if __name__ == '__main__':
    main()
