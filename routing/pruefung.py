#!/usr/bin/env python3
"""Prüft vor jedem Übertragen die ganze Seite auf Rückfälle. Aufruf: python3 routing/pruefung.py [Vergleichsstand, Standard origin/main]
Exit-Code 1 bei Fehlern. Namen, die nie erscheinen dürfen, stehen nur als SHA-256 hier (das Repo ist öffentlich)."""
import collections, datetime, hashlib, html, json, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASIS = sys.argv[1] if len(sys.argv) > 1 else 'origin/main'
GESPERRT = {'14b53a4d657a14bfd1e235e360dd09eb32fe31cd8fc64d35492cf944632440fc',
            'cdb1093d4e9ec13e6ae00560f46b2fc7d1b608ea965869710b02cac93810a201',
            '228b82165d04876348863cff45480c5ab36ffd1bc074c1b227402c632b7d4148',
            '696c362ae157edc4bd11d3475c9c5a4c7a506de65b03dd2e9b5161580424319a'}
def git(*a): return subprocess.run(['git', *a], capture_output=True, text=True).stdout
def lies(f): return open(f, encoding='utf-8', errors='ignore').read()
alle = git('ls-files', '--cached', '--others', '--exclude-standard').split('\n')
seiten = [f for f in alle if f.endswith('.html') and not f.startswith(('_', 'routing/', 'docs/', 'templates/')) and os.path.exists(f)]
S = {f: lies(f) for f in seiten}
fehler = []
def melde(art, f, text): fehler.append(f'{art}: {f} – {text}')

# 1 gesperrte Namen (ganze Wörter) in allem, was öffentlich ist; Ausnahme: der Name eines Taxibetriebs direkt hinter „Taxi“ (Freigabe Fatih, 25.12.2026)
hat = {}
for f in alle:
    if f.endswith(('.html', '.js', '.json', '.py', '.md', '.svg', '.yml', '.geojson', '.gpx')) and '/vendor/' not in '/' + f and os.path.exists(f):
        for w in set(re.findall(r'[A-Za-zÄÖÜäöüß]{4,}', re.sub(r'\b[Tt]axi L[a-z]{6}\b', 'Taxi', S.get(f) or lies(f)))):
            w = w.lower()
            if w not in hat: hat[w] = hashlib.sha256(w.encode()).hexdigest() in GESPERRT
            if hat[w]: melde('Name', f, 'gesperrter Name gefunden (' + w[0] + '…)')

# Keine Seite darf von einer Weiterleitung verdeckt werden
UM = [(re.compile(r['source']), r['destination']) for r in json.loads(lies('vercel.json'))['redirects'] if ':' not in r['source'] and not r.get('has')]
for f in seiten:
    for m, z in UM:
        if f != 'index.html' and m.fullmatch('/' + f): melde('Verdeckt', f, 'wird weitergeleitet nach ' + z)
# Hauptadresse: immer ohne www und gleich der eigenen Adresse (sonst wertet Google die Seite als Duplikat)
for f in seiten:
    m = re.search(r'rel="canonical" href="([^"]+)"', S[f])
    if m and m.group(1).replace('index.html', '').rstrip('/') != ('https://alpenexperte.de/' + f).replace('index.html', '').rstrip('/'): melde('Hauptadresse', f, 'canonical zeigt auf ' + m.group(1))
zaehl = lambda muster, f: len(re.findall(muster, S[f]))
wander = len([f for f in seiten if f.startswith('content/wandern/touren/')])
gravelseiten = len([f for f in seiten if f.startswith('content/gravel/touren/')])
gravel = len(set(re.findall(r'id="tour-([A-Z][A-Z0-9-]+)"', S['gravel.html'])))
mtb = len(json.loads(re.search(r'window\.GRAVEL_TOUREN=(\[.*?\]);', lies('js/mtb-touren-daten.js'), re.S)[1]))
SOLL = [(r'(\d+) (?:Wanderrouten|Wandertouren|hikes)\b', wander), (r'(\d+) (?:Gravel-Touren|gravel tours)\b', gravel), (r'(\d+) MTB-Touren\b', mtb), (r'(\d+) Tourenseiten\b', wander + gravelseiten)]
beschr = collections.defaultdict(list)
for f, s in S.items():
    sicht = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', s, flags=re.S)
    # 2 Schreibweise
    for m in re.findall(r'Alpen-Experte|Alpenexperte\.de|AlpenExperte', s): melde('Schreibweise', f, m)
    # 3 Von der Unteren Firstalm wird nicht gerodelt
    nur = re.sub('<[^>]+>', '', sicht)
    for m in re.finditer(r'Rodelbahn (?:(?:an|von|ab) der |ab )?Unterer?n? Firstalm|Untere Firstalm[^.<]{0,20}Rodelbahn\b', nur):
        if not re.search(r'Richtigstellung|Korrektur|stimmt nicht', nur[max(0, m.start() - 160):m.end() + 160]): melde('Rodelbahn', f, 'Untere Firstalm als Rodelbahn')
    # 4 Tourenzahlen (Neuigkeiten sind Geschichte und bleiben)
    if f != 'neuigkeiten.html':
        t = re.sub(r'<section aria-labelledby="neu".*?</section>', '', s, flags=re.S)
        for muster, soll in SOLL:
            for z in re.findall(muster, t):
                if int(z) >= 15 and int(z) != soll: melde('Tourenzahl', f, f'{z} statt {soll} ({muster[6:40]})')
    # 5 Menü
    if f not in ('offline.html', 'offline-hinweis.html', '404.html', 'index.html'):  # Startseite hat ihr eigenes Menü (js/start-heute.js)
        if zaehl('id="navToggle"', f) != 1: melde('Menü', f, 'Menüknopf fehlt oder ist doppelt')
        n = len(re.findall(r'<script[^>]*src="/?js/(?:main|script)\.js', s))
        if n != 1: melde('Menü', f, f'Menü-Skript {n}-mal geladen')
        if zaehl(r'href="/css/neu\.css', f) != 1 or zaehl(r'src="/js/neu\.js', f) != 1: melde('Design', f, 'neues Design fehlt oder ist doppelt (routing/neu_inject.py ausführen)')
    # 6 Skripte doppelt
    for q, n in collections.Counter(x.split('?')[0].lstrip('/') for x in re.findall(r'<script[^>]*\ssrc="([^"]+)"', s)).items():
        if n > 1: melde('Skript', f, f'{q} {n}-mal geladen')
    # 7 Titel, Beschreibung, Vorschau
    k = s[:s.find('</head>')]
    kopf = lambda p: (re.search(p, k, re.S) or [None, ''])[1].strip()
    d = kopf(r'<meta name="description"\s+content="([^"]*)"'); t = kopf(r'<title>(.*?)</title>'); ot = kopf(r'property="og:title"\s+content="([^"]*)"'); ou = kopf(r'property="og:url"\s+content="([^"]*)"')
    if f not in ('offline.html', '404.html') and not (d and t): melde('Kopf', f, 'Titel oder Beschreibung fehlt')
    if d: beschr[d].append(f)
    if f != 'index.html':
        if ot and html.unescape(ot) != html.unescape(t): melde('Vorschau', f, 'og:title passt nicht zum Titel (routing/vorschau_inject.py ausführen)')
        if ou and ou not in ('https://alpenexperte.de/' + f, 'https://alpenexperte.de/' + f.replace('index.html', '')): melde('Vorschau', f, 'og:url ' + ou)
for d, fs in beschr.items():
    if len(fs) > 1: melde('Kopf', fs[0], 'gleiche Beschreibung wie ' + ', '.join(fs[1:]))
# 8 geänderte Skripte brauchen eine neue Versionsnummer, sonst behält der Browser ein Jahr lang das alte
alt_seiten = {}
if git('rev-parse', '--verify', '-q', BASIS):
    for j in git('diff', '--name-only', '--diff-filter=M', BASIS, '--', 'js/*.js', 'css/*.css').split():
        name = re.escape(j)
        for f, s in S.items():
            neu = set(re.findall(r'(?:src|href)="/?' + name + r'(\?v=[^"]*)?"', s))
            if neu:
                if f not in alt_seiten: alt_seiten[f] = git('show', f'{BASIS}:{f}')
                if neu & set(re.findall(r'(?:src|href)="/?' + name + r'(\?v=[^"]*)?"', alt_seiten[f])): melde('Version', f, f'{j} geändert, aber gleiche Versionsnummer')
else: print('Hinweis: Vergleichsstand', BASIS, 'fehlt, Versionsnummern nicht geprüft')
# 8b türkische und englische Seiten: Uhrzeiten, Preise, Telefonnummern, Kilometer und Höhen müssen auf den deutschen Seiten stehen
def klar(f): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', S.get(f, '')))))
DAZU = {'content/en/getting-there.html': ['content/heimweg/index.html'], 'content/tr/ulasim.html': ['content/heimweg/index.html'], 'content/tr/index.html': ['content/wandern/index.html', 'content/obere-firstalm/index.html', 'content/uebernachten/index.html']}  # sonst zählt nur die im Kopf genannte deutsche Seite
for f in seiten:
    if 'Automatisch gebaut aus _sprachen/' not in S[f]: continue
    q = re.search(r'hreflang="de" href="https://alpenexperte\.de/([^"]*)"', S[f]); q = [(q[1] if q else '') or 'index.html'] + DAZU.get(f, [])
    deutsch = ' '.join(klar(x) for x in q); dz = re.sub(r'[^0-9]', '', deutsch); uhr = {f'{int(a):02d}:{b}' for a, b in re.findall(r'\b(\d{1,2})[:.](\d{2})\b', deutsch)}
    zahl = {x.replace('.', '') for x in re.findall(r'\d[\d.]*(?:,\d+)?', deutsch)}
    t = re.sub(r'(?s)<footer.*', ' ', S[f][S[f].find('<article'):]); en = f.startswith('content/en/'); t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    for h, m in re.findall(r'\b(\d{1,2})[:.](\d{2})\b(?!\d| ?m\b| ?metre)', t):
        z = f'{int(h) + (12 if en and re.search(re.escape(h + "." + m) + r" ?pm", t) else 0):02d}:{m}'
        if int(h) < 24 and int(m) < 60 and z not in uhr: melde('Übersetzung', f, f'Uhrzeit {z} steht nicht auf {" oder ".join(q)}')
    euro = set(re.findall(r'(\d+)(?:,\d\d)? ?(?:€|Euro)', deutsch))
    for w in re.findall(r'€ ?(\d+)|(\d+) ?€', t):
        if ''.join(w) not in euro: melde('Übersetzung', f, f'Preis {"".join(w)} € steht nicht auf {" oder ".join(q)}')
    for w in re.findall(r'€ ?(\d+)|(\d+) ?€|(\d[\d.,]*) ?(?:km|m)\b', t):
        w = ''.join(w); w = w.replace(',', '') if en and re.fullmatch(r'\d,\d{3}', w) else (w.replace('.', ',') if en else w.replace('.', ''))
        if w not in zahl: melde('Übersetzung', f, f'Wert {w} steht nicht auf {" oder ".join(q)}')
    for tel in re.findall(r'href="tel:\+49(\d+)"', S[f]):
        if tel not in dz: melde('Übersetzung', f, f'Telefonnummer 0{tel} steht nicht auf {" oder ".join(q)}')
# 9 abgelaufener Gruß (nur Hinweis)
g = lies('routing/gruss.html') if os.path.exists('routing/gruss.html') else ''
m = re.match(r'<!-- BIS (\d{4}-\d{2}-\d{2})', g)
if m and datetime.date.today().isoformat() > m[1] and False: pass
print(f'Wandern {wander}, Gravel {gravel} (davon {gravelseiten} mit eigener Seite), MTB {mtb}')
for x in fehler[:60]: print('✗', x)
print(f'{len(seiten)} Seiten geprüft, {len(fehler)} Fehler')
sys.exit(1 if fehler else 0)
