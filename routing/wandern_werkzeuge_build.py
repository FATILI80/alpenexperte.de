#!/usr/bin/env python3
"""Wander-Werkzeuge auf content/wandern/index.html: Tour-Finder und Gehzeit-Rechner nach DIN 33466 / DAV.
Daten aus den Tourseiten content/wandern/touren/*.html (Länge, Höhenmeter, Schwierigkeit, höchster Punkt).
Idempotent (Marker)."""
import glob, json, re

F = 'content/wandern/index.html'
G = open(F, encoding='utf-8').read()
touren = []
for f in sorted(glob.glob('content/wandern/touren/*.html')):
    s = open(f, encoding='utf-8').read()
    rid = f.split('/')[-1][:-5]
    titel = re.sub('<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1)).replace('🥾', '').strip().replace('&amp;', '&')
    def wert(lbl):
        m = re.search(lbl + r'.{0,200}?>\s*(?:ca\.\s*)?(?:↑\s*)?([\d.,:]+)(?:\s*/\s*↓\s*[\d.]+)?\s*(km|Hm|m|Std)', s, re.S)
        return m.group(1) if m else None
    km = wert('Länge'); hm = wert('Höhenmeter'); hi = wert('Höchster Punkt'); gz = wert('Gehzeit')
    sw = re.search(r'Schwierigkeit.{0,200}?>\s*(T\d(?:[–-]T\d)?)', s, re.S)
    runde = '(Runde)' in s[:s.find('</header>')] if '</header>' in s else '(Runde)' in s
    if not (km and hm):
        continue
    ab = re.search(r'⛰️ Höhenmeter</b><br>↑[^<]*↓\s*([\d.]+)', s)
    touren.append({'id': rid, 't': titel, 'km': float(km.replace('.', '').replace(',', '.')), 'hm': int(hm.replace('.', '')),
                   'max': int(hi.replace('.', '')) if hi else None, 'sw': sw.group(1) if sw else '', 'gz': gz or '', **({'ab': int(ab.group(1).replace('.', ''))} if ab else {}),
                   'runde': runde, 'url': f'/content/wandern/touren/{rid}.html'})
open('js/wandern-touren-daten.js', 'w', encoding='utf-8').write(
    '/* Automatisch erzeugt von routing/wandern_werkzeuge_build.py aus den Tourseiten. */\nwindow.WANDER_TOUREN='
    + json.dumps(touren, ensure_ascii=False, separators=(',', ':')) + ';\n')

S = 'padding:7px;border-radius:8px;border:1px solid #94a3b8;background:#fff;color:#1f2933;font-size:.9rem;width:100%;'
L = 'font-size:.82rem;color:#334155;'
BLOCK = f'''<!--WANDERN-WERKZEUGE-START-->
<section id="werkzeuge" style="margin:0 0 28px;">
<h2 style="color:#14532d;margin:0 0 6px;">🧮 Tour-Finder</h2>
<p style="color:#1f2933;margin:0 0 10px;line-height:1.5;">{len(touren)} Touren mit eigener Tourseite. Filtern rechnet in deinem Browser.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">
<label style="{L}">Schwierigkeit<br><select id="wf-sw" style="{S}"><option value="">alle</option><option value="T1">T1</option><option value="T2">T2</option><option value="T3">T3</option><option value="T4">T4</option><option value="-">ohne Angabe</option></select></label>
<label style="{L}">Höhenmeter<br><select id="wf-hm" style="{S}"><option value="">alle</option><option value="0-400">bis 400 Hm</option><option value="400-800">400–800 Hm</option><option value="800-99999">über 800 Hm</option></select></label>
<label style="{L}">Länge<br><select id="wf-km" style="{S}"><option value="">alle</option><option value="0-8">bis 8 km</option><option value="8-15">8–15 km</option><option value="15-999">über 15 km</option></select></label>
<label style="{L}">Sortieren<br><select id="wf-sort" style="{S}"><option value="km">nach Länge</option><option value="hm">nach Höhenmetern</option><option value="max">nach Gipfelhöhe</option></select></label>
</div>
<p id="wf-anzahl" style="font-size:.88rem;color:#334155;margin:10px 0 6px;"></p>
<p style="margin:0 0 6px;font-size:.88rem;"><a href="/downloads/gpx-wandern-alle.zip" download>⬇ Alle GPX-Dateien als ZIP</a> · <a href="/downloads/wandern-aushang.pdf">🖨️ Aushang mit QR-Code</a></p>
<div id="wf-liste" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px;max-height:480px;overflow:auto;padding:2px;"></div>

<h2 id="gehzeit" style="color:#14532d;margin:26px 0 6px;">⏱️ Gehzeit-Rechner: Zurück vor der Dunkelheit?</h2>
<p style="color:#1f2933;margin:0 0 10px;line-height:1.5;">Tour wählen oder eigene Werte eintragen. Gerechnet wird wie bei den Alpenvereinen: pro Stunde 300 Hm bergauf, 500 Hm bergab und 4 km in der Ebene; der kleinere der beiden Zeitwerte (Höhe, Strecke) wird halbiert und zum größeren addiert. Dein eigenes Tempo kannst du einstellen.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">
<label style="{L}grid-column:1/-1;">Tour (füllt die Werte aus)<br><select id="gz-tour" style="{S}"><option value="">– eigene Werte –</option></select></label>
<label style="{L}">Länge (km)<br><input id="gz-km" type="number" min="0" step="0.1" value="10" style="{S}"></label>
<label style="{L}">Hm bergauf<br><input id="gz-auf" type="number" min="0" step="10" value="600" style="{S}"></label>
<label style="{L}">Hm bergab<br><input id="gz-ab" type="number" min="0" step="10" value="600" style="{S}"></label>
<label style="{L}">Mein Tempo bergauf (Hm/h)<br><input id="gz-vauf" type="number" min="100" step="50" value="300" style="{S}"></label>
<label style="{L}">bergab (Hm/h)<br><input id="gz-vab" type="number" min="100" step="50" value="500" style="{S}"></label>
<label style="{L}">in der Ebene (km/h)<br><input id="gz-vkm" type="number" min="1" step="0.5" value="4" style="{S}"></label>
<label style="{L}">Datum<br><input id="gz-datum" type="date" style="{S}"></label>
<label style="{L}">Start<br><select id="gz-start" style="{S}"><option>05:00</option><option>05:15</option><option>05:30</option><option>05:45</option><option>06:00</option><option>06:15</option><option>06:30</option><option>06:45</option><option>07:00</option><option>07:15</option><option>07:30</option><option>07:45</option><option>08:00</option><option>08:15</option><option>08:30</option><option>08:45</option><option selected>09:00</option><option>09:15</option><option>09:30</option><option>09:45</option><option>10:00</option><option>10:15</option><option>10:30</option><option>10:45</option><option>11:00</option><option>11:15</option><option>11:30</option><option>11:45</option><option>12:00</option><option>12:15</option><option>12:30</option><option>12:45</option><option>13:00</option><option>13:15</option><option>13:30</option><option>13:45</option><option>14:00</option><option>14:15</option><option>14:30</option><option>14:45</option><option>15:00</option><option>15:15</option><option>15:30</option><option>15:45</option><option>16:00</option><option>16:15</option><option>16:30</option><option>16:45</option><option>17:00</option><option>17:15</option><option>17:30</option><option>17:45</option><option>18:00</option><option>18:15</option><option>18:30</option><option>18:45</option><option>19:00</option><option>19:15</option><option>19:30</option><option>19:45</option><option>20:00</option></select></label>
<label style="{L}">Pausen (Minuten)<br><input id="gz-pause" type="number" min="0" step="15" value="60" style="{S}"></label>
</div>
<div id="gz-ergebnis" style="margin-top:10px;border-radius:12px;padding:12px 14px;background:#fff;border:2px solid #14532d;color:#1f2933;line-height:1.6;">…</div>
<p style="font-size:.78rem;color:#4b5563;margin:8px 0 0;">Formel nach DIN 33466, die auch der Deutsche Alpenverein für Gehzeiten nutzt (<a href="https://www.alpenverein.de/artikel/tourenplanung-so-planst-du-deine-bergwanderung_33b4c02b-bb81-492e-be09-8213b2d00649" target="_blank" rel="noopener">DAV: Tourenplanung</a>). Das Ergebnis ist reine Gehzeit ohne Pausen; Gelände, Schnee, Gruppe und Kondition ändern sie deutlich. Sonnenuntergang berechnet für die Obere Firstalm (astronomy-engine).</p>
</section>
<script src="/js/wandern-touren-daten.js?v={len(touren)}" defer></script>
<script src="/js/vendor/astronomy-2.1.19.min.js" defer></script>
<script src="/js/wandern-werkzeuge.js?v=20261225" defer></script>
<!--WANDERN-WERKZEUGE-ENDE-->'''
G = re.sub(r'<!--WANDERN-WERKZEUGE-START-->.*?<!--WANDERN-WERKZEUGE-ENDE-->\s*', '', G, flags=re.S)
a = G.find('<!-- ===== ROUTEN-GRID')
G = G[:a] + BLOCK + '\n' + G[a:]
open(F, 'w', encoding='utf-8').write(G)
print('Wandertouren:', len(touren))
