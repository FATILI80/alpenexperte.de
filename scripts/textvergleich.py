"""Vergleicht Seitentexte mit den verlinkten Quellen (8-Wort-Folgen)."""
import html, io, json, os, re, subprocess, sys, time, urllib.request
UA = {'User-Agent': 'Mozilla/5.0 (alpenexperte.de Quellenpruefung; Kontakt siehe Impressum)'}
SEITEN = ['content/natur/index.html', 'content/botanik/index.html', 'content/fauna/index.html', 'content/almwirtschaft/index.html',
          'content/almkultur/index.html', 'content/limnologie/index.html', 'content/kultur_geschichte/index.html',
          'content/kultur_geschichte/bergbau-hausham.html', 'content/kultur_geschichte/firstalm-geschichte.html',
          'content/kultur_geschichte/spitzing-chronik.html', 'content/regional/index.html']
N = 7
def text_aus_html(t):
    t = re.sub(r'<(script|style|nav|header|footer)\b.*?</\1>', ' ', t, flags=re.S | re.I)
    return html.unescape(re.sub(r'<[^>]+>', ' ', t))
def worte(t): return re.findall(r'[a-zäöüß0-9]+', t.lower())
def hole(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
            b = r.read(15_000_000); ct = r.headers.get('Content-Type', '')
        if b[:4] == b'%PDF' or 'pdf' in ct:
            open('/tmp/q.pdf', 'wb').write(b)
            return subprocess.run(['pdftotext', '-q', '/tmp/q.pdf', '-'], capture_output=True, text=True, timeout=120).stdout
        return text_aus_html(b.decode('utf-8', 'replace'))
    except Exception as e:
        return 'FEHLER ' + str(e)[:80]
cache, erg = {}, {}
for s in SEITEN:
    h = open(s, encoding='utf-8').read()
    m = re.search(r'<main\b.*?</main>', h, flags=re.S); body = m.group(0) if m else h
    eig = worte(text_aus_html(re.sub(r'<ol[^>]*class="[^"]*quell.*?</ol>', ' ', body, flags=re.S)))
    links = sorted(set(u for u in re.findall(r'href="(https?://[^"#]+)', body) if 'amazon.' not in u and 'alpenexperte' not in u))
    treffer = []
    for u in links:
        if u not in cache: cache[u] = hole(u); time.sleep(0.5)
        q = cache[u]
        if q.startswith('FEHLER'): treffer.append({'quelle': u, 'fehler': q}); continue
        qw = worte(q); qs = set(tuple(qw[i:i + N]) for i in range(len(qw) - N + 1))
        i = 0; spans = []
        while i <= len(eig) - N:
            if tuple(eig[i:i + N]) in qs:
                j = i + N
                while j < len(eig) and tuple(eig[j - N + 1:j + 1]) in qs: j += 1
                spans.append(' '.join(eig[i:j])); i = j
            else: i += 1
        if spans: treffer.append({'quelle': u, 'stellen': spans})
    erg[s] = {'links': len(links), 'treffer': treffer}
    print(s, len(links), 'Quellen,', sum(len(t.get('stellen', [])) for t in treffer), 'Stellen', flush=True)
os.makedirs('pruefung', exist_ok=True)
json.dump(erg, open('pruefung/textvergleich.json', 'w'), ensure_ascii=False, indent=1)
