#!/usr/bin/env python3
"""Gravel-Werkzeuge auf gravel.html: Tour-Finder und Fahrzeit-Rechner.

Datenbasis (nichts erfunden):
- Liste, Titel, Abschnitt und „selbst gefahren“ aus den Tourkarten auf gravel.html
- Länge, Höhenmeter und Fahrzeit aus der BRouter-Auswertung (GeoJSON-Properties
  track-length, filtered ascend, total-time), höchster Punkt aus den Höhenwerten der Spur
- Untergrund aus den OSM-WayTags je Abschnitt (wie auf den Tourseiten)
Ausgabe: js/gravel-touren-daten.js und ein Block zwischen Markern auf gravel.html.
Die Seite wird außerdem neu geordnet: Werkzeuge oben, „Tour einreichen“ vor die FAQ.
Idempotent: mehrfaches Ausführen ändert nichts weiter.
"""
import json, os, re

ASPHALT = {'asphalt', 'paved', 'concrete', 'concrete:plates', 'paving_stones', 'sett', 'chipseal'}
SCHOTTER = {'gravel', 'fine_gravel', 'compacted', 'pebblestone', 'unpaved'}
NATUR = {'dirt', 'ground', 'earth', 'grass', 'mud', 'sand', 'rock', 'wood'}
STRASSE = {'residential', 'unclassified', 'secondary', 'tertiary', 'primary', 'service', 'living_street', 'trunk'}

ABSCHNITTE = [('sec-tirol', 'Grenzgänger Tirol'), ('sec-italien', 'Transalp'), ('sec-firstalm20', 'Bayern-Korridor'),
              ('cat-easy', 'Easy Gravel'), ('cat-alpine', 'Alpine Gravel'), ('cat-epic', 'Epic Bikepacking')]

F = 'gravel.html'
G = open(F, encoding='utf-8').read()


def geo(rid):
    for suf in ('_gravel', ''):
        p = f'content/gravel/geojson/{rid}{suf}.geojson'
        if os.path.exists(p):
            return json.load(open(p))['features'][0]
    return None


def unbefestigt(msgs):
    a = {'befestigt': 0, 'unbefestigt': 0, 'offen': 0}
    for m in msgs[1:]:
        t = dict(x.split('=', 1) for x in m[9].split() if '=' in x)
        d = int(m[3]); sf = t.get('surface'); hw = t.get('highway')
        if sf in ASPHALT or (sf is None and hw in STRASSE): a['befestigt'] += d
        elif sf in SCHOTTER or sf in NATUR or (sf is None and hw in ('track', 'path')): a['unbefestigt'] += d
        else: a['offen'] += d
    ges = sum(a.values()) or 1
    return round(100 * a['unbefestigt'] / ges)


pos = sorted((G.find(f'id="{i}"'), n) for i, n in ABSCHNITTE if G.find(f'id="{i}"') > 0)
touren = []
linien = []
for m in re.finditer(r'class="mini-karte" data-route="([^"]+)"', G):
    rid = m.group(1)
    start = max(G.rfind('<h4', 0, m.start()), G.rfind('<h3', 0, m.start()))
    start = G.rfind('<div', 0, start - 1)
    karte = G[start:m.start()]
    titel = re.sub('<[^>]+>', '', re.search(r'<h[34][^>]*>(.*?)</h[34]>', karte, re.S).group(1)).strip()
    titel = titel.replace('&amp;', '&')
    ab = ''
    for p, n in pos:
        if m.start() > p: ab = n
    f = geo(rid)
    if not f:
        continue
    pr = f['properties']
    koords = f['geometry']['coordinates']
    hoehen = [c[2] for c in koords if len(c) > 2]
    hp = max(koords, key=lambda c: c[2] if len(c) > 2 else -1)
    schritt = max(1, len(koords) // 150)
    linie = [[round(c[0], 4), round(c[1], 4)] for c in koords[::schritt]] + [[round(koords[-1][0], 4), round(koords[-1][1], 4)]]
    seite = f'/content/gravel/touren/{rid.lower()}.html'
    touren.append({
        'id': rid, 't': titel, 'ab': ab,
        'typ': 'Runde' if rid.startswith('R') else ('Grenzgänger' if rid.startswith('GG') else 'Zieltour'),
        'km': round(int(pr['track-length']) / 1000, 1), 'hm': int(pr['filtered ascend']),
        'min': round(int(pr['total-time']) / 60), 'max': round(max(hoehen)) if hoehen else None,
        'ub': unbefestigt(pr.get('messages') or [[]]), 'selbst': 'selbst gefahren' in karte,
        'url': seite if os.path.exists(seite.lstrip('/')) else f'#tour-{rid}',
        'hp': [round(hp[1], 4), round(hp[0], 4)],
    })
    linien.append({'type': 'Feature', 'properties': {'id': rid}, 'geometry': {'type': 'LineString', 'coordinates': linie}})

os.makedirs('js', exist_ok=True)
json.dump({'type': 'FeatureCollection', 'features': linien}, open('content/gravel/alle-touren.geojson', 'w'), separators=(',', ':'))
open('js/gravel-touren-daten.js', 'w', encoding='utf-8').write(
    '/* Automatisch erzeugt von routing/gravel_werkzeuge_build.py aus den BRouter-Daten der Touren. */\n'
    'window.GRAVEL_TOUREN=' + json.dumps(touren, ensure_ascii=False, separators=(',', ':')) + ';\n')

# Anker je Tourkarte (für Links aus dem Finder)
neu = []
for m in re.finditer(r'<div style="background:#16242b;border:1px solid #0288d1;border-radius:10px;padding:13px;">', G):
    neu.append(m.start())
for st in reversed(neu):
    ende = G.find('data-route="', st)
    rid = G[ende + 12:G.find('"', ende + 12)]
    if f'id="tour-{rid}"' not in G:
        G = G[:st] + f'<div id="tour-{rid}" ' + G[st + 5:]

SEL = 'padding:7px;border-radius:8px;border:1px solid #94a3b8;background:#fff;color:#1f2933;font-size:.9rem;'
BLOCK = f'''<!--GRAVEL-WERKZEUGE-START-->
<section id="werkzeuge" style="max-width:1100px;margin:20px auto;padding:0 16px;">
<h2 style="color:#14532d;margin:0 0 6px;">🧮 Tour-Finder</h2>
<p style="color:#1f2933;margin:0 0 10px;line-height:1.5;">{len(touren)} der 71 Touren mit Karte auf einen Blick. Es fehlt nur F06 (Kreuth &amp; Weißachtal), deren Strecke noch nicht berechnet ist. Filtern und sortieren rechnet in deinem Browser, es werden keine Daten verschickt.</p>
<div id="gf-filter" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">
<label style="font-size:.82rem;color:#334155;">Art<br><select id="gf-typ" style="{SEL}width:100%;"><option value="">alle</option><option>Runde</option><option>Zieltour</option><option>Grenzgänger</option></select></label>
<label style="font-size:.82rem;color:#334155;">Länge<br><select id="gf-km" style="{SEL}width:100%;"><option value="">alle</option><option value="0-25">bis 25 km</option><option value="25-50">25–50 km</option><option value="50-100">50–100 km</option><option value="100-9999">über 100 km</option></select></label>
<label style="font-size:.82rem;color:#334155;">Höhenmeter<br><select id="gf-hm" style="{SEL}width:100%;"><option value="">alle</option><option value="0-500">bis 500 Hm</option><option value="500-1000">500–1.000 Hm</option><option value="1000-99999">über 1.000 Hm</option></select></label>
<label style="font-size:.82rem;color:#334155;">Mindestens unbefestigt: <strong id="gf-ub-w">0 %</strong><br><input id="gf-ub" type="range" min="0" max="80" step="10" value="0" style="width:100%;"></label>
<label style="font-size:.82rem;color:#334155;">Sortieren<br><select id="gf-sort" style="{SEL}width:100%;"><option value="km">nach Länge</option><option value="hm">nach Höhenmetern</option><option value="min">nach Fahrzeit</option><option value="ub">nach Schotteranteil</option></select></label>
<label style="font-size:.82rem;color:#334155;display:flex;align-items:center;gap:6px;"><input id="gf-selbst" type="checkbox"> nur selbst gefahren</label>
</div>
<p id="gf-anzahl" style="font-size:.88rem;color:#334155;margin:10px 0 6px;"></p>
<div id="gf-liste" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:8px;max-height:560px;overflow:auto;padding:2px;"></div>
<p style="font-size:.78rem;color:#4b5563;margin:8px 0 0;">Länge, Höhenmeter und Fahrzeit: BRouter-Auswertung der Strecke (Rechenmodell, ohne Pausen). „Unbefestigt“: Anteil der Strecke mit Schotter-, Naturboden- oder Forstweg-Angabe in OpenStreetMap; vor Ort kann es abweichen.</p>

<h2 id="ampel" style="color:#14532d;margin:26px 0 6px;">🚦 Heute fahrbar? Wetter am höchsten Punkt</h2>
<p style="color:#1f2933;margin:0 0 10px;line-height:1.5;">Tour wählen und auf „Prüfen“ tippen. Die Seite holt dann Modellwerte des Deutschen Wetterdienstes für den höchsten Punkt der Tour (siehe <a href="/datenschutz.html#wetter">Datenschutz</a>). Wegzustand, Sperrungen und Eis im Schatten kennt das Modell nicht.</p>
<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:end;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">
<label style="font-size:.82rem;color:#334155;flex:1 1 260px;">Tour<br><select id="am-tour" style="{SEL}width:100%;"></select></label>
<button type="button" id="am-pruefen" style="padding:9px 16px;border-radius:8px;border:0;background:#14532d;color:#fff;font-weight:700;cursor:pointer;">Prüfen</button>
</div>
<div id="am-ergebnis" style="margin-top:10px;"></div>
<p style="font-size:.78rem;color:#4b5563;margin:8px 0 0;">So entsteht die Ampel, je Tag von 8 bis 18 Uhr: 🔴 wenn das Modell am höchsten Punkt Schnee am Boden (ab 2 cm) oder Neuschnee (ab 1 cm) erwartet. 🟡 bei Regen ab 2 mm, Temperaturen unter 2 °C (Glätte möglich) oder einer Nullgradgrenze unter dem höchsten Punkt. Sonst 🟢. Werte: Deutscher Wetterdienst (ICON, CC BY 4.0), eigene Auswertung; Modellwerte, keine Messung.</p>

<h2 id="karte-alle" style="color:#14532d;margin:26px 0 6px;">🗺️ Alle Touren auf einer Karte</h2>
<p style="color:#1f2933;margin:0 0 10px;line-height:1.5;">Die Karte lädt Kartenkacheln von OpenStreetMap und erst, wenn du auf den Knopf tippst (siehe <a href="/datenschutz.html#karten">Datenschutz</a>). Die Linien sind vereinfacht. Genaue Spuren gibt es als GPX bei jeder Tour.</p>
<p style="margin:0 0 10px;"><a href="/downloads/gravel-aushang.pdf">🖨️ Aushang zum Ausdrucken (PDF, mit QR-Code)</a> · <a href="/downloads/gpx-gravel-alle.zip" download>⬇ Alle GPX-Dateien als ZIP</a></p>
<div id="ka-box" style="height:420px;border-radius:12px;border:1px solid #cbd5e1;background:#e2e8f0;display:flex;align-items:center;justify-content:center;"><button type="button" id="ka-laden" style="padding:10px 18px;border-radius:8px;border:0;background:#14532d;color:#fff;font-weight:700;cursor:pointer;">🗺️ Karte laden</button></div>
<p style="font-size:.82rem;color:#334155;margin:6px 0 0;"><span style="color:#2e7d32;font-weight:700;">━</span> Runde · <span style="color:#0277bd;font-weight:700;">━</span> Zieltour · <span style="color:#c2410c;font-weight:700;">━</span> Grenzgänger. Auf eine Linie tippen öffnet den Namen und den Link.</p>

<h2 id="fahrzeit" style="color:#14532d;margin:26px 0 6px;">⏱️ Fahrzeit-Rechner: Zurück vor der Dunkelheit?</h2>
<p style="color:#1f2933;margin:0 0 10px;line-height:1.5;">Tour wählen, Startzeit und Pausen eintragen. Grundlage ist die Fahrzeit aus dem BRouter-Modell. Mit dem Tempo-Regler passt du sie an dich an.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">
<label style="font-size:.82rem;color:#334155;grid-column:1/-1;">Tour<br><select id="fz-tour" style="{SEL}width:100%;"></select></label>
<label style="font-size:.82rem;color:#334155;">Datum<br><input id="fz-datum" type="date" style="{SEL}width:100%;"></label>
<label style="font-size:.82rem;color:#334155;">Start<br><select id="fz-start" style="{SEL}width:100%;"><option>05:00</option><option>05:15</option><option>05:30</option><option>05:45</option><option>06:00</option><option>06:15</option><option>06:30</option><option>06:45</option><option>07:00</option><option>07:15</option><option>07:30</option><option>07:45</option><option>08:00</option><option>08:15</option><option>08:30</option><option>08:45</option><option selected>09:00</option><option>09:15</option><option>09:30</option><option>09:45</option><option>10:00</option><option>10:15</option><option>10:30</option><option>10:45</option><option>11:00</option><option>11:15</option><option>11:30</option><option>11:45</option><option>12:00</option><option>12:15</option><option>12:30</option><option>12:45</option><option>13:00</option><option>13:15</option><option>13:30</option><option>13:45</option><option>14:00</option><option>14:15</option><option>14:30</option><option>14:45</option><option>15:00</option><option>15:15</option><option>15:30</option><option>15:45</option><option>16:00</option><option>16:15</option><option>16:30</option><option>16:45</option><option>17:00</option><option>17:15</option><option>17:30</option><option>17:45</option><option>18:00</option><option>18:15</option><option>18:30</option><option>18:45</option><option>19:00</option><option>19:15</option><option>19:30</option><option>19:45</option><option>20:00</option></select></label>
<label style="font-size:.82rem;color:#334155;">Pausen (Minuten)<br><input id="fz-pause" type="number" min="0" max="600" step="15" value="45" style="{SEL}width:100%;"></label>
<label style="font-size:.82rem;color:#334155;">Tempo: <strong id="fz-faktor-w">wie Modell</strong><br><input id="fz-faktor" type="range" min="-3" max="3" step="1" value="0" style="width:100%;"></label>
</div>
<div id="fz-ergebnis" style="margin-top:10px;border-radius:12px;padding:12px 14px;background:#fff;border:2px solid #14532d;color:#1f2933;line-height:1.6;">…</div>
<p style="font-size:.78rem;color:#4b5563;margin:8px 0 0;">Der Tempo-Regler ändert die reine Fahrzeit in Schritten von 15 % (gemütlicher bis sportlicher). Sonnenuntergang berechnet für die Obere Firstalm (47,67° N, 11,85° O) mit astronomy-engine; ab Sonnenuntergang dauert es je nach Jahreszeit noch etwa eine halbe Stunde, bis es zum Fahren zu dunkel ist. Bei Zieltouren ist die Rückfahrt mit Bahn oder Bus nicht eingerechnet.</p>
</section>
<script src="/js/gravel-touren-daten.js?v={len(touren)}b" defer></script>
<script src="/js/vendor/astronomy-2.1.19.min.js" defer></script>
<script src="/js/gravel-werkzeuge.js?v=20261225" defer></script>
<!--GRAVEL-WERKZEUGE-ENDE-->'''

G = re.sub(r'<!--GRAVEL-WERKZEUGE-START-->.*?<!--GRAVEL-WERKZEUGE-ENDE-->\s*', '', G, flags=re.S)
# „Tour einreichen“-Kasten vom Kopf an die Stelle vor der FAQ verschieben
m = re.search(r'<div id="tour-einreichen".*?</a></div>\s*', G, re.S)
if m and G.find('id="tour-einreichen"') < G.find('id="touren"'):
    kasten = m.group(0); G = G[:m.start()] + G[m.end():]
    faq = G.find('<h2 id="faq-title"')
    sec = G.rfind('<section', 0, faq)
    G = G[:sec] + kasten + G[sec:]
kopf = G.find('</header>', G.find('<main')) + len('</header>')
G = G[:kopf] + '\n' + BLOCK + '\n' + G[kopf:]
# Sprungleiste: Link zum Finder
if 'href="#ampel"' not in G:
    G = re.sub(r'<a href="#werkzeuge"[^>]*>[^<]*</a><a href="#fahrzeit"[^>]*>[^<]*</a>', '', G)
    G = G.replace('<div id="mobile-gravel-nav" class="kat-nav" style="position:sticky;top:0;z-index:50;background:#0b1318;border:1px solid #0288d1;border-radius:10px;padding:10px;margin:14px 0;display:flex;flex-wrap:wrap;gap:8px;">',
                  '<div id="mobile-gravel-nav" class="kat-nav" style="position:sticky;top:0;z-index:50;background:#0b1318;border:1px solid #0288d1;border-radius:10px;padding:10px;margin:14px 0;display:flex;flex-wrap:wrap;gap:8px;"><a href="#werkzeuge" style="background:#14532d;color:#fff !important;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:0.84rem;font-weight:700;">🧮 Tour-Finder</a><a href="#fahrzeit" style="background:#14532d;color:#fff !important;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:0.84rem;font-weight:700;">⏱️ Fahrzeit</a><a href="#ampel" style="background:#14532d;color:#fff !important;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:0.84rem;font-weight:700;">🚦 Fahrbar?</a><a href="#karte-alle" style="background:#14532d;color:#fff !important;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:0.84rem;font-weight:700;">🗺️ Alle auf Karte</a>', 1)
for rid in re.findall(r'class="mini-karte" data-route="([^"]+)"', G):
    if f'id="tour-{rid}"' not in G:
        G = G.replace(f'class="mini-karte" data-route="{rid}"', f'id="tour-{rid}" class="mini-karte" data-route="{rid}"', 1)
open(F, 'w', encoding='utf-8').write(G)
print('Touren im Finder:', len(touren))
import runpy; runpy.run_path('routing/tagesuhr_inject.py')  # Kasten „Welche Tageszeit ist im Sommer am besten?“ steht im erzeugten Block und muss danach wieder hinein
