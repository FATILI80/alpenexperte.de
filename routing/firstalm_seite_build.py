#!/usr/bin/env python3
"""Obere Firstalm: Wege hinauf, Öffnungszeiten, Speisekarte (nur Link zur Alm), Touren ab der Alm -> content/obere-firstalm/index.html"""
import sys, os, re, html
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG
q = Q('Stand: 27. Dezember 2026. Verbindlich sind die Angaben auf firstalm.de.')
FA = ('Obere Firstalm – Speisen & Getränke, Öffnungszeiten', 'https://firstalm.de/speisen-getraenke')
FA = ('Obere Firstalm – Wegbeschreibung', 'https://firstalm.de/wegbeschreibung')
def dav(auf, ab, km):
    v, h = auf / 300 + ab / 500, km / 4; t = max(v, h) + min(v, h) / 2; m = round(t * 12) * 5; return f'{m // 60}:{m % 60:02d} Std.'
def tour(n):
    h = open(f'content/wandern/touren/{n}.html', encoding='utf-8').read(); d = html.unescape(re.search(r'name="description"\s+content="([^"]*)"', h).group(1))
    m = re.search(r': ([\d,]+) km, (.*?), ca\. ([\d:]+) Std', d); return m.group(1), m.group(2), m.group(3)
def hinauf(n):  # Streckentour ab der Alm, umgekehrt gegangen
    km, hm, _ = tour(n); a, b = re.search(r'↑ ([\d.]+) / ↓ ([\d.]+)', hm).groups(); return km, b, dav(float(b), float(a), float(km.replace(',', '.')))
L = lambda n, t: f'<a href="/content/wandern/touren/{n}.html">{t}</a>'
kT, hT = '3,8', 281; zT = dav(281, 2, 3.76)  # Taubensteinbahn – Untere Firstalm – Obere Firstalm, BRouter (hiking-mountain) 27.12.2026: 3,76 km, 281 Hm
k33, h33, z33 = hinauf('w33'); k29, h29, z29 = hinauf('w29'); k35, h35, z35 = hinauf('w35')
b = [FIG('obere-firstalm-terrasse.webp', 'Terrasse der Oberen Firstalm', 'Die Obere Firstalm auf 1.375 Metern.'),
     BOX('<b>Der kürzeste Weg:</b> vom Spitzingsattel in rund 45 Minuten hinauf, 2,4 km und 246 Höhenmeter.' + q(*FA) + ' Der Fahrweg ist für Autos gesperrt. Im Winter ist er zugleich die <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a>: Bitte am Rand gehen.', '#e8f5e9', '#2e7d32'),
     H2('wege', '🥾 Fünf Wege zur Oberen Firstalm'),
     TAB(['Start', 'Dauer hinauf', 'Höhenmeter', 'Gut zu wissen'], [
         ['<b>Spitzingsattel</b>', 'rund 45 Min.', '246', 'Am einfachsten, auch mit Kindern. <a href="/anreise.html">Bus 362 und Parkplatz</a> direkt am Sattel. Geht auch im Winter.'],
         ['<b>Spitzingsee, Taubensteinbahn</b>', 'rund ' + zT, str(hT), f'{kT} km am See entlang und über die Untere Firstalm.'],
         ['<b>Josefsthaler Wasserfälle</b>', 'rund ' + z33, h33, f'{k33} km über den Spitzingsattel. ' + L('w33', 'Karte und Höhenprofil')],
         ['<b>Bahnhof Neuhaus</b>', 'rund ' + z29, h29, f'{k29} km über das Bodenschneidhaus. ' + L('w29', 'Karte und Höhenprofil')],
         ['<b>Rottach-Egern</b>', 'rund ' + z35, h35, f'{k35} km über die Freudenreichalm. Nur im Sommer. ' + L('w35', 'Karte und Höhenprofil')]]),
     P('<small>Alle Zeiten außer der vom Spitzingsattel sind selbst gerechnet, nach der Formel des Alpenvereins und ohne Pausen. Strecken und Höhenmeter: BRouter auf Karten von OpenStreetMap. Karte und Höhenprofil zeigen die letzten drei Wege in der Gegenrichtung, also von der Alm hinunter.</small>'),
     H2('anreise', '🚌 Anreise mit Bahn, Bus oder Auto'),
     UL(['<b>Ohne Auto von München:</b> Bahn RB 55 bis Fischhausen-Neuhaus, dann Bus 362 bis zum Spitzingsattel. Fahrplan und Tickets: <a href="/anreise.html">Anreise</a>.',
         '<b>Mit dem Auto:</b> Der Parkplatz am Spitzingsattel kostet 8 € am Tag. An schönen Wochenenden ist er recht voll, meistens findet man aber noch einen Platz. Sonst geht es zum Parkplatz am Kurvenlift, knapp einen Kilometer weiter.',
         '<b>Mit Kindern:</b> Vom Spitzingsattel 50 Minuten bis eine Stunde einplanen.',
         '<b>Am Abend:</b> Vorher nachsehen, wann der <a href="/content/heimweg/index.html">letzte Bus</a> fährt.',
         '<b>Über Nacht:</b> Zimmer gibt es bei der Alm selbst, der Weg dorthin steht unter <a href="/content/uebernachten/index.html">Übernachten</a>.']),
     H2('zeiten', '🕒 Öffnungszeiten'),
     UL(['Täglich 8 bis 22 Uhr geöffnet, Küche bis 21 Uhr' + q(*FA), 'Frühstück 8 bis 10 Uhr', 'Tisch reservieren: <a href="tel:+4980267302">08026 7302</a> oder auf <a href="https://firstalm.de/tischreservierung" target="_blank" rel="noopener">firstalm.de</a>', 'Bezahlen: an den Kassen mit Karte oder bar, an den Kassen mit QR-Code nur mit Karte', 'Bis wann abends gerodelt wird und ob die Bahn heute offen ist: <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a>']),
     H2('speisekarte', '🍽️ Speisekarte'),
     P('Die aktuelle Speisekarte, die Getränkekarte und die Menüvorschläge für Gruppen stehen bei der Alm selbst. Preise stehen hier nicht, damit nichts Veraltetes stehen bleibt.'),
     '<p><a href="https://firstalm.de/speisen-getraenke" target="_blank" rel="noopener" style="display:inline-block;background:#14532d;color:#fff;padding:11px 16px;border-radius:8px;text-decoration:none;font-weight:700;">Speisekarte auf firstalm.de öffnen</a></p>',
     P('Ein Menü-Tipp steht auf der <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn-Seite</a>.'),
     H2('weiter', '⛰️ Wandern ab der Oberen Firstalm', 'Fünf kurze Runden für den Sommer, alle mit Start und Ziel an der Alm.'),
     TAB(['Tour', 'Länge', 'Höhenmeter', 'Gehzeit'], [[L(n, t), tour(n)[0] + ' km', tour(n)[1], tour(n)[2] + ' Std.'] for n, t in [('w26', 'Stümpfling und Suttenstein'), ('w02', 'Bodenschneid (1.669 m)'), ('w01', 'Brecherspitz (1.683 m)'), ('w07', 'Untere Firstalm und Spitzingsee'), ('w05', 'Spitzingsee und Wurzhütte')]]),
     P('Alle Routen mit Karte und GPX: <a href="/content/wandern/index.html">Wandern</a>. Für den Winter gibt es eigene Seiten: <a href="/content/winter/schneeschuh/firstalm.html">Schneeschuh zur Firstalm</a> und <a href="/content/winter/skitouren/index.html">Skitouren mit aktuellen Verhältnissen</a>.'),
     P('Abends heim: <a href="/content/heimweg/index.html">letzter Bus und Taxi</a>. Oder bleib gleich oben: <a href="/content/uebernachten/index.html">Übernachten</a>.'),
     P('<small>alpenexperte.de ist ein privates Projekt und kein Angebot der Hütte. Die Links zur Alm sind keine Werbelinks.</small>'), q.liste()]
os.makedirs('content/obere-firstalm', exist_ok=True)
seite('content/obere-firstalm/index.html', 'Obere Firstalm (1.375 m): Anreise, Wanderung, Öffnungszeiten', '🏡 Zur Oberen Firstalm wandern', 'Fünf Wege hinauf mit Dauer und Höhenmetern, dazu Anreise, Öffnungszeiten, Speisekarte und kurze Touren ab der Alm.', '',
      [('wege', 'Wege hinauf'), ('anreise', 'Anreise'), ('zeiten', 'Öffnungszeiten'), ('speisekarte', 'Speisekarte'), ('weiter', 'Touren ab der Alm'), ('quellen', 'Quellen')], ''.join(b),
      'Obere Firstalm am Spitzingsee: Parkplatz Spitzingsattel, Bahn RB 55 und Bus 362, dann rund 45 Minuten zu Fuß. Dazu fünf Wege, Öffnungszeiten und Speisekarte.', 'Obere Firstalm', '← <a href="/content/wandern/index.html">Wandern</a> · <a href="/anreise.html">Anreise &amp; Parken</a>')
