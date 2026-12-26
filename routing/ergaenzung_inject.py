#!/usr/bin/env python3
"""Ergänzungen vom 25.12.2026, beliebig oft ausführbar: Blick-Leiste und Autor auf der Startseite, Heimweg-Hinweise,
Fußzeile (Über mich, Datenstatus), unbelegte Versprechen ersetzt, Angaben für Suchmaschinen auf Tourenseiten."""
import re, glob, json, html
G = lambda f: open(f, encoding='utf-8').read()
def S(f, neu, alt):
    if neu != alt: open(f, 'w', encoding='utf-8').write(neu); return 1
    return 0
def block(h, name, inhalt, vor=None, nach=None):
    """Block zwischen Markern einsetzen oder ersetzen."""
    a, z = f'<!--{name}-START-->', f'<!--{name}-ENDE-->'
    if a in h: return re.sub(re.escape(a) + r'.*?' + re.escape(z), lambda m: a + inhalt + z, h, count=1, flags=re.S)
    anker = vor or nach; assert h.count(anker) >= 1, (name, anker)
    i = h.index(anker) + (0 if vor else len(anker)); return h[:i] + a + inhalt + z + '\n' + h[i:]
SEITEN = [f for f in glob.glob('**/*.html', recursive=True) if not f.startswith('routing/')]
n = 0
# 1) Startseite
h0 = h = G('routing/alte_startseite.html')
def feld(k, icon, href, wert, text): return (f'<a id="bl-{k}" href="{href}" style="flex:1 1 30%;min-width:96px;background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:8px 6px;text-align:center;text-decoration:none;color:#1f2933;line-height:1.3;">'
    f'<span aria-hidden="true">{icon}</span> <b style="font-size:1.08rem;color:#14532d;white-space:nowrap;">{wert}</b><small style="display:block;font-size:.78rem;color:#374151;">{text}</small></a>')
h = block(h, 'BLICK', '<section id="blick" aria-label="Auf einen Blick" style="max-width:1100px;margin:14px auto 4px;padding:0 16px;"><div style="display:flex;flex-wrap:wrap;gap:8px;">'
    + feld('temp', '🌡️', '/content/werkzeuge/index.html#jetzt' if 'id="jetzt"' in G('content/werkzeuge/index.html') else '/wetter-webcams.html', '…', 'an der Alm (Modell)') + feld('schnee', '❄️', '/wetter-webcams.html#gemessen', '…', 'Schnee am See, gemessen')
    + feld('lawine', '⚠️', '/content/werkzeuge/index.html#wz-lawine', '…', 'Lawinenbericht') + feld('sonne', '🌇', '/content/wandern/index.html', '…', 'Sonne geht unter') + feld('bus', '🚌', '/content/heimweg/index.html', '…', 'letzter Bus ab Sattel')
    + feld('taxi', '🚕', '/content/heimweg/index.html#taxi', 'Taxi', 'Nummern für abends') + '</div></section><script src="/js/blick.js?v=20261226b" defer></script>', vor='<!--GRUSS-START' if '<!--GRUSS-START' in h else '<section id="highlights"')
h = block(h, 'AUTOR', '<section id="wer" aria-labelledby="wer-titel" style="max-width:1100px;margin:22px auto 8px;padding:0 16px;"><div style="background:#fff;border:1px solid #cbd5e1;border-radius:14px;padding:16px 18px;color:#1f2933;line-height:1.6;">'
    '<h2 id="wer-titel" style="color:#14532d;font-size:1.3rem;margin:0 0 6px;">Über diese Seite</h2><p style="margin:0 0 10px;">Touren, Wetter, Hütten und Sterne rund um den Spitzingsee: eigene Erfahrung und geprüfte Daten, aus 1.375 Metern Höhe. Hier steht, was Gäste hier oben jeden Tag fragen. Ein privates Projekt, kein Angebot der Hütte.</p>'
    '<a href="/about.html" style="display:inline-block;color:#14532d;font-weight:700;">Mehr über diese Seite →</a></div></section>', nach=None, vor='<section id="du-bist"')
h = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")alpenexperte\.de: Keine Tourismus-Werbung[^"]*(")', r'\1Spitzingsee, Schliersee und Tegernsee aus erster Hand: Wandern, Gravel, Rodeln, Hütten und Wetter. Eigene Erfahrung und geprüfte Daten, aus 1.375 m Höhe.\2', h)
h = h.replace('Verifiziertes Voralpen- & Alpinwissen. Erfahrung & Sicherheit für dein Bergerlebnis. Unabhängige Tests, Hütten-Guides, Alpinwissen.', 'Spitzingsee, Schliersee und Tegernsee aus erster Hand: Touren, Hütten, Wetter und Sterne. Eigene Erfahrung und geprüfte Daten, aus 1.375 m Höhe.')
if 'Wege &amp; Speisekarte' not in h:
    k = '<a href="/content/uebernachten/index.html#feiern" style="flex:0 0 auto;'; assert h.count(k) == 1
    h = h.replace(k, '<a href="/content/obere-firstalm/index.html" style="flex:0 0 auto;background:#fff;color:#14532d;border:1px solid #14532d;padding:6px 11px;border-radius:999px;text-decoration:none;font-weight:600;font-size:.85rem;white-space:nowrap;">🥾 Wege &amp; Speisekarte</a> ' + k)
n += S('routing/alte_startseite.html', h, h0)
# 2) Heimweg-Hinweis auf passenden Seiten
HW = ('<div style="background:#e0f2fe;border-left:5px solid #0369a1;border-radius:10px;padding:12px 16px;margin:14px 0;color:#1f2933;line-height:1.6;"><b>🚕 Abends heimkommen:</b> Der letzte Bus ab Spitzingsattel fährt Montag bis Freitag um 17:32 Uhr, am Wochenende und an Feiertagen um 18:02 Uhr. '
      'Danach hilft nur ein Taxi. <a href="/content/heimweg/index.html">Taxi-Nummern und Tipps</a></div>')
for f, anker in [('anreise.html', r'<h2[^>]*id="parken"'), ('content/uebernachten/index.html', r'<h2[^>]*>🎉 Feiern'), ('content/winter/firstalm-rodelbahn.html', r'<h2'), ('content/winter/rodeln-familie.html', r'<h2'), ('content/faq/index.html', r'<h2'), ('restaurants.html', r'<h2')]:
    h0 = h = G(f); m = re.search(anker, h[h.index('<main'):] if '<main' in h else h); assert m, f
    i = m.start() + (h.index('<main') if '<main' in h else 0)
    if '<!--HEIMWEG-START-->' in h: h = block(h, 'HEIMWEG', HW, vor='x')
    else: h = h[:i] + '<!--HEIMWEG-START-->' + HW + '<!--HEIMWEG-ENDE-->\n' + h[i:]
    n += S(f, h, h0)
# 3) Alle Seiten: Fußzeile
for f in SEITEN:
    h0 = h = G(f)
    h = h.replace('Verifiziertes Voralpen- & Alpinwissen. Seit 2025.', 'Eigene Erfahrung und geprüfte Daten, aus 1.375 m Höhe am Spitzingsee. Seit 2025.').replace('Verifiziertes Voralpen- &amp; Alpinwissen. Seit 2025.', 'Eigene Erfahrung und geprüfte Daten, aus 1.375 m Höhe am Spitzingsee. Seit 2025.')
    h = h.replace('<li><a href="/about.html">Über mich</a></li>', '<li><a href="/about.html">Über diese Seite</a></li>')
    if 'href="/about.html">Über diese Seite' not in h: h = re.sub(r'(\n?[ \t]*)(<li><a href="/impressum\.html">Impressum</a></li>)', r'\1<li><a href="/about.html">Über diese Seite</a></li>\1<li><a href="/content/status/index.html">Datenstatus</a></li>\1\2', h, count=1)
    # 3b) Cookie-Hinweis: Besuche werden gezählt (Vercel Web Analytics, ohne Cookies), also nicht „keine Analyse“
    h = re.sub(r'Kein\s+Tracking, keine Analyse\.', 'Besuche werden anonym und ohne Cookies gezählt.', h)
    # 4) Tourenseiten: wer schreibt, worum geht es (schema.org)
    if re.match(r'content/(wandern|gravel)/touren/', f):
        d = html.unescape(re.search(r'<meta name="description"\s+content="([^"]*)"', h).group(1)); u = re.search(r'rel="canonical" href="([^"]+)"', h).group(1); t = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S).group(1))).strip()
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'url': u, 'name': t, 'description': d, 'inLanguage': 'de', 'author': {'@type': 'Person', 'name': 'Fatih Özhan', 'url': 'https://alpenexperte.de/about.html'}, 'mainEntity': {'@type': 'TouristTrip', 'name': t, 'description': d, 'touristType': 'Wandern' if '/wandern/' in f else 'Gravelbike'}}, ensure_ascii=False)
        h = block(h, 'TOURDATEN', f'<script type="application/ld+json">{ld}</script>', vor='</head>')
    n += S(f, h, h0)
h0 = h = G('about.html')
h = block(h, 'PERSON', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'AboutPage', 'url': 'https://alpenexperte.de/about.html', 'name': 'Über alpenexperte.de', 'author': {'@type': 'Person', 'name': 'Fatih Özhan'}}, ensure_ascii=False) + '</script>', vor='</head>')
n += S('about.html', h, h0)
# 5) llms.txt
h0 = h = G('llms.txt')
w = len(glob.glob('content/wandern/touren/*.html'))
h = re.sub(r'Wandern: \d+ Touren', 'Wandern: 36 Touren', h)
if '/content/heimweg/' not in h: h = h.replace('- [Wetter, Webcams, Schneelage]', '- [Heimweg am Abend: letzter Bus und Taxi-Nummern](https://alpenexperte.de/content/heimweg/index.html)\n- [Wetter, Webcams, Schneelage]')
if '## Daten' not in h: h = h.rstrip('\n') + '\n\n## Daten und Methoden\n- [Methoden, Prognosegüte, Stationsblätter, Spaltenerklärung, CSV-Dateien (CC BY 4.0)](https://alpenexperte.de/content/methodik/index.html)\n- [Klima am Spitzing: Messreihen seit 1951](https://alpenexperte.de/content/klima/index.html)\n- [Daten-Kompendium](https://alpenexperte.de/content/daten/index.html)\n- [Aufgaben für die Schule mit echten Messwerten](https://alpenexperte.de/content/schule/index.html)\n- [Datenstatus](https://alpenexperte.de/content/status/index.html)\nWettervorhersagen beruhen auf Modellen des Deutschen Wetterdienstes, Messwerte stammen vom Lawinenwarndienst Bayern, dem Landesamt für Umwelt und dem Deutschen Wetterdienst. Die Auswertungen sind nicht unabhängig geprüft.\n'
n += S('llms.txt', h, h0)
# 6) Aktuelle Verhältnisse (Skitouren), Status (Rodelbahn), Antwort zum Jägerkamp (Wildschutz)
def titel(h, t, d):
    t, d = html.escape(t), html.escape(d)
    h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t}</title>', h, count=1, flags=re.S)
    for a in ('property="og:title"', 'name="twitter:title"'): h = re.sub(r'(<meta ' + a + r'\s+content=")[^"]*(")', lambda m: m[1] + t + m[2], h)
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'): h = re.sub(r'(<meta ' + a + r'\s+content=")[^"]*(")', lambda m: m[1] + d + m[2], h)
    return h
VH = '<script src="/js/verhaeltnisse.js?v=20261225" defer></script>'
def wert(k, icon, name): return (f'<div id="vh-{k}" style="background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:10px 12px;color:#1f2933;line-height:1.4;"><div style="font-size:.9rem;">{icon} {name}</div><b style="font-size:1.25rem;color:#14532d;">…</b><small style="display:block;font-size:.82rem;color:#374151;">wird geladen</small></div>')
f = 'content/winter/skitouren/index.html'; h0 = h = G(f)
h = titel(h, 'Skitouren Spitzingsee: aktuelle Verhältnisse und vier Touren', 'Skitouren am Spitzingsee aktuell: Schneehöhe, Lawinenstufe, Wind und Temperatur vom Berg, dazu Rotwand, Taubenstein, Brecherspitz und Bodenschneid.')
h = block(h, 'VERHAELTNISSE', '<section id="aktuell" aria-labelledby="aktuell-titel" style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:14px;padding:14px 16px;margin:0 0 20px;scroll-margin-top:140px;"><h2 id="aktuell-titel" style="color:#14532d;font-size:1.3rem;margin:0 0 10px;">Aktuelle Verhältnisse</h2>'
    '<div id="vh-box" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;">' + wert('lawine', '⚠️', 'Lawinengefahr') + wert('schnee', '❄️', 'Schneehöhe') + wert('neu', '🌨️', 'Neuschnee-Vorhersage') + wert('wind', '💨', 'Wind') + wert('temp', '🌡️', 'Temperatur') + '</div>'
    '<p style="margin:12px 0 0;color:#1f2933;line-height:1.6;"><b>Diese Werte sind keine Freigabe für eine Tour.</b> Gefahrenstellen, Höhenlagen und Hangrichtungen stehen nur im <a href="https://lawinenwarndienst.bayern.de/" target="_blank" rel="noopener">vollständigen Lawinenbericht</a>. Ein Blick auf die <a href="/wetter-webcams.html#webcams">Webcams</a> hilft bei Sicht und Schneelage.</p>'
    '<p style="margin:8px 0 0;font-size:.82rem;color:#374151;">Messwerte und Lawinenbericht: Lawinenwarndienst Bayern, Bayerisches Landesamt für Umwelt (CC BY 4.0). Vorhersage: Deutscher Wetterdienst, eigene Auswertung. <a href="/content/status/index.html">Wie aktuell sind die Daten?</a></p></section>' + VH, vor='<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;">')
n += S(f, h, h0)
f = 'content/winter/firstalm-rodelbahn.html'; h0 = h = G(f)
h = titel(h, 'Rodelbahn Obere Firstalm: heute geöffnet? Status, Zeiten, Preise', 'Ist die Rodelbahn an der Oberen Firstalm heute offen? Tagesaktueller Status, Mondscheinrodeln bis 22:30 Uhr, Schlittenverleih 7 €, ca. 2,5 km, Anreise und Heimweg.')
h = block(h, 'BAHNSTATUS', '<div id="rb-status" aria-live="polite" style="background:#374151;color:#fff;border-radius:12px;padding:14px 18px;margin:12px 0;line-height:1.55;">Ob die Bahn heute offen ist, steht auf <a href="https://www.mondscheinrodeln.de/" target="_blank" rel="noopener" style="color:#fff;font-weight:700;">mondscheinrodeln.de</a>.</div>' + VH, vor='<!--HEIMWEG-START-->')
n += S(f, h, h0)
f = 'content/winter/wildschutzgebiete.html'; h0 = h = G(f)
h = titel(h, 'Jägerkamp gesperrt? Wildschutzgebiete am Spitzingsee', 'Jägerkamp, Lämpersberg, Benzingspitz, Wildes Fräulein und Maroldschneid: Betretungsverbot vom 1. Dezember bis 14. Juli. Ausnahmen, Karte und Bußgeld, mit Quellen.')
h = block(h, 'JAEGERKAMP', '<div style="background:#fff;border:2px solid #991b1b;border-radius:12px;padding:12px 16px;margin:14px 0;color:#1f2933;line-height:1.6;"><b>Ist der Jägerkamp gesperrt?</b> Ja, vom <b>1. Dezember bis 14. Juli</b>. Er liegt im Wildschutzgebiet. Ab 31. März gibt es zwei Ausnahmen: den Weg 642 von der Jägerbauernalm herauf und den Weg vom Gipfel nach Westen. <a href="#gebiete">Alle Gebiete und Quellen</a></div>', vor='<figure')
n += S(f, h, h0)
# 7) Parkplatz Spitzingsattel, Webcam-Titel, Hinweise auf die Firstalm-Seite
f = 'anreise.html'; h0 = h = G(f)
h = titel(h, 'Parkplatz Spitzingsattel: 8 € am Tag, Bus 362 und Anreise', 'Parken am Spitzingsattel kostet 8 € pro Tag. Dazu Ausweichparkplatz am Kurvenlift, Bus 362, Bahn RB 55, letzter Bus am Abend und Anfahrt zum Spitzingsee.')
h = block(h, 'PARKPLATZ', '<div style="background:#fff;border:2px solid #1d4ed8;border-radius:12px;padding:12px 16px;margin:14px 0;color:#1f2933;line-height:1.6;"><b>Parkplatz Spitzingsattel:</b> 8 € pro Tag. An schönen Wochenenden ist es dort recht voll, meistens findet man aber noch einen Platz. Wenn nicht, nimm den Parkplatz am Kurvenlift, knapp einen Kilometer weiter. <a href="#parken">Mehr zum Parken</a></div>', vor='<nav class="sprung">')
h = h.replace('Ausgangspunkt für die Obere Firstalm, die Aiplspitz und den Jägerkamp.</p>', 'Ausgangspunkt für die Obere Firstalm, die Aiplspitz und den Jägerkamp. Der Jägerkamp ist vom 1. Dezember bis 14. Juli <a href="/content/winter/wildschutzgebiete.html">als Wildschutzgebiet gesperrt</a>.</p>')
n += S(f, h, h0)
f = 'wetter-webcams.html'; h0 = h = G(f)
h = titel(h, 'Webcam Obere Firstalm live, Wetter und Lawinenlage Spitzingsee', 'Webcams von der Oberen Firstalm und vom Spitzingsee, dazu Messwerte vom Berg, Regenradar, Neuschnee-Vorhersage und Lawinenlage auf einer Seite.')
n += S(f, h, h0)
FA = '<p style="background:#e8f5e9;border-left:5px solid #2e7d32;border-radius:10px;padding:11px 16px;margin:14px 0;color:#1f2933;line-height:1.6;"><a href="/content/obere-firstalm/index.html"><b>Zur Oberen Firstalm wandern</b></a>: fünf Wege hinauf, Öffnungszeiten und Speisekarte</p>'
for f, anker in [('content/wandern/index.html', '<!--WZ-START-->'), ('content/uebernachten/index.html', '<h2 id="region"')]:
    h0 = h = G(f)
    if '<!--FIRSTALM-START-->' in h: h = block(h, 'FIRSTALM', FA, vor='x')
    else: i = h.index(anker, h.index('<main')); h = h[:i] + '<!--FIRSTALM-START-->' + FA + '<!--FIRSTALM-ENDE-->\n' + h[i:]
    n += S(f, h, h0)
print('Dateien geändert:', n)
