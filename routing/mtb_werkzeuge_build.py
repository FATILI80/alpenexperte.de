#!/usr/bin/env python3
"""MTB-Werkzeuge auf content/mtb/index.html: Tour-Finder, Fahrzeit-Rechner, Ampel, Übersichtskarte.
Daten: Tourkarten der Seite + BRouter-GeoJSON (Profil mtb). Nutzt js/touren-werkzeuge.js (gemeinsam mit Gravel-Logik).
Idempotent (Marker)."""
import json, os, re
F = 'content/mtb/index.html'
G = open(F, encoding='utf-8').read()
G = re.sub(r'<!--MTB-WERKZEUGE-START-->.*?<!--MTB-WERKZEUGE-ENDE-->\s*', '', G, flags=re.S)
h2pos = [(m.start(), re.sub(r'<[^>]+>|\(.*?\)|&amp;', lambda x: '&' if x.group(0) == '&amp;' else '', m.group(1)).strip())
         for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', G, re.S)]
touren, linien = [], []
for m in re.finditer(r'class="mini-karte" data-route="([^"]+)"', G):
    rid = m.group(1)
    h4 = G.rfind('<h4', 0, m.start())
    titel = re.sub('<[^>]+>', '', re.search(r'<h4[^>]*>(.*?)</h4>', G[h4:m.start()], re.S).group(1)).strip().replace('&amp;', '&')
    ab = ''
    for p, n in h2pos:
        if p < m.start(): ab = re.sub(r'^[^\wÄÖÜ]+', '', n).strip()
    p = f'content/mtb/geojson/{rid}_mtb.geojson'
    if not os.path.exists(p): continue
    f = json.load(open(p))['features'][0]; pr = f['properties']; k = f['geometry']['coordinates']
    hp = max(k, key=lambda c: c[2] if len(c) > 2 else -1)
    st = max(1, len(k) // 150)
    linien.append({'type': 'Feature', 'properties': {'id': rid}, 'geometry': {'type': 'LineString', 'coordinates': [[round(c[0], 4), round(c[1], 4)] for c in k[::st]] + [[round(k[-1][0], 4), round(k[-1][1], 4)]]}})
    touren.append({'id': rid, 't': titel, 'typ': ab, 'ab': ab, 'km': round(int(pr['track-length']) / 1000, 1),
                   'hm': int(pr['filtered ascend']), 'min': round(int(pr['total-time']) / 60), 'max': round(hp[2]) if len(hp) > 2 else None,
                   'ub': None, 'selbst': False, 'url': f'#tour-{rid}', 'hp': [round(hp[1], 4), round(hp[0], 4)]})
for rid in [t['id'] for t in touren]:
    if f'id="tour-{rid}"' not in G:
        G = G.replace(f'class="mini-karte" data-route="{rid}"', f'id="tour-{rid}" class="mini-karte" data-route="{rid}"', 1)
json.dump({'type': 'FeatureCollection', 'features': linien}, open('content/mtb/alle-touren.geojson', 'w'), separators=(',', ':'))
typen = sorted({t['typ'] for t in touren})
open('js/mtb-touren-daten.js', 'w', encoding='utf-8').write('/* Automatisch erzeugt von routing/mtb_werkzeuge_build.py */\nwindow.TOUREN_CFG={geo:"/content/mtb/alle-touren.geojson",farben:'
    + json.dumps(dict(zip(typen, ['#2e7d32', '#b45309', '#991b1b', '#0277bd'])), ensure_ascii=False) + '};\nwindow.GRAVEL_TOUREN='
    + json.dumps(touren, ensure_ascii=False, separators=(',', ':')) + ';\n')
S = 'padding:7px;border-radius:8px;border:1px solid #94a3b8;background:#fff;color:#1f2933;font-size:.9rem;width:100%;'
L = 'font-size:.82rem;color:#334155;'
opt = ''.join(f'<option value="{t}">{t}</option>' for t in typen)
BLOCK = f'''<!--MTB-WERKZEUGE-START-->
<section id="werkzeuge" style="margin:18px 0 26px;">
<h2 style="color:#14532d;margin:0 0 6px;">🧮 Tour-Finder</h2>
<p style="color:#1f2933;margin:0 0 10px;">Alle {len(touren)} MTB-Touren ab der Oberen Firstalm. Rechnet in deinem Browser.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">
<label style="{L}">Kategorie<br><select id="gf-typ" style="{S}"><option value="">alle</option>{opt}</select></label>
<label style="{L}">Länge<br><select id="gf-km" style="{S}"><option value="">alle</option><option value="0-25">bis 25 km</option><option value="25-50">25–50 km</option><option value="50-9999">über 50 km</option></select></label>
<label style="{L}">Höhenmeter<br><select id="gf-hm" style="{S}"><option value="">alle</option><option value="0-700">bis 700 Hm</option><option value="700-1600">700–1.600 Hm</option><option value="1600-99999">über 1.600 Hm</option></select></label>
<label style="{L}">Sortieren<br><select id="gf-sort" style="{S}"><option value="km">nach Länge</option><option value="hm">nach Höhenmetern</option><option value="min">nach Fahrzeit</option></select></label>
<input id="gf-ub" type="hidden" value="0"><span id="gf-ub-w" hidden></span><input id="gf-selbst" type="checkbox" hidden>
</div>
<p id="gf-anzahl" style="font-size:.88rem;color:#334155;margin:10px 0 6px;"></p>
<div id="gf-liste" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px;max-height:500px;overflow:auto;padding:2px;"></div>
<p style="font-size:.78rem;color:#4b5563;margin:8px 0 0;">Länge, Höhenmeter und Fahrzeit: BRouter-Auswertung mit MTB-Profil (Rechenmodell, ohne Pausen, ohne Schiebestücke).</p>
<h2 id="ampel" style="color:#14532d;margin:26px 0 6px;">🚦 Heute fahrbar? Wetter am höchsten Punkt</h2>
<p style="color:#1f2933;margin:0 0 10px;">Nach Klick auf „Prüfen“ lädt die Seite Modellwerte des Deutschen Wetterdienstes (<a href="/datenschutz.html#wetter">Datenschutz</a>). Wegzustand und Sperrungen kennt das Modell nicht.</p>
<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:end;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;"><label style="{L}flex:1 1 260px;">Tour<br><select id="am-tour" style="{S}"></select></label><button type="button" id="am-pruefen" style="padding:9px 16px;border-radius:8px;border:0;background:#14532d;color:#fff;font-weight:700;">Prüfen</button></div>
<div id="am-ergebnis" style="margin-top:10px;"></div>
<p style="font-size:.78rem;color:#4b5563;margin:8px 0 0;">🔴 Schnee am Boden ab 2 cm oder Neuschnee ab 1 cm · 🟡 Regen ab 2 mm, unter 2 °C oder Nullgradgrenze unter dem höchsten Punkt · sonst 🟢. Je Tag 8–18 Uhr.</p>
<h2 id="karte-alle" style="color:#14532d;margin:26px 0 6px;">🗺️ Alle Touren auf einer Karte</h2>
<div id="ka-box" style="height:420px;border-radius:12px;border:1px solid #cbd5e1;background:#e2e8f0;display:flex;align-items:center;justify-content:center;"><button type="button" id="ka-laden" style="padding:10px 18px;border-radius:8px;border:0;background:#14532d;color:#fff;font-weight:700;">🗺️ Karte laden</button></div>
<p style="font-size:.78rem;color:#4b5563;margin:6px 0 0;">Kartenkacheln von OpenStreetMap, erst nach Klick (<a href="/datenschutz.html#karten">Datenschutz</a>). Farben nach Kategorie.</p>
<h2 id="fahrzeit" style="color:#14532d;margin:26px 0 6px;">⏱️ Fahrzeit-Rechner: Zurück vor der Dunkelheit?</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:8px;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">
<label style="{L}grid-column:1/-1;">Tour<br><select id="fz-tour" style="{S}"></select></label>
<label style="{L}">Datum<br><input id="fz-datum" type="date" style="{S}"></label><label style="{L}">Start<br><select id="fz-start" style="{S}"><option>05:00</option><option>05:15</option><option>05:30</option><option>05:45</option><option>06:00</option><option>06:15</option><option>06:30</option><option>06:45</option><option>07:00</option><option>07:15</option><option>07:30</option><option>07:45</option><option>08:00</option><option>08:15</option><option>08:30</option><option>08:45</option><option selected>09:00</option><option>09:15</option><option>09:30</option><option>09:45</option><option>10:00</option><option>10:15</option><option>10:30</option><option>10:45</option><option>11:00</option><option>11:15</option><option>11:30</option><option>11:45</option><option>12:00</option><option>12:15</option><option>12:30</option><option>12:45</option><option>13:00</option><option>13:15</option><option>13:30</option><option>13:45</option><option>14:00</option><option>14:15</option><option>14:30</option><option>14:45</option><option>15:00</option><option>15:15</option><option>15:30</option><option>15:45</option><option>16:00</option><option>16:15</option><option>16:30</option><option>16:45</option><option>17:00</option><option>17:15</option><option>17:30</option><option>17:45</option><option>18:00</option><option>18:15</option><option>18:30</option><option>18:45</option><option>19:00</option><option>19:15</option><option>19:30</option><option>19:45</option><option>20:00</option></select></label>
<label style="{L}">Pausen (Minuten)<br><input id="fz-pause" type="number" min="0" step="15" value="60" style="{S}"></label>
<label style="{L}">Tempo: <strong id="fz-faktor-w">wie Modell</strong><br><input id="fz-faktor" type="range" min="-3" max="3" step="1" value="0" style="width:100%;"></label></div>
<div id="fz-ergebnis" style="margin-top:10px;border-radius:12px;padding:12px 14px;background:#fff;border:2px solid #14532d;color:#1f2933;line-height:1.6;">…</div>
<p style="font-size:.78rem;color:#4b5563;margin:8px 0 0;">Fahrzeit aus dem BRouter-Modell, Tempo-Regler in 15-%-Schritten. Sonnenuntergang für die Obere Firstalm (astronomy-engine).</p>
</section>
<script src="/js/mtb-touren-daten.js?v={len(touren)}" defer></script><script src="/js/vendor/astronomy-2.1.19.min.js" defer></script><script src="/js/gravel-werkzeuge.js?v=20261225" defer></script>
<!--MTB-WERKZEUGE-ENDE-->'''
a = G.find('<h1', G.find('<main'))
a = G.find('</p>', a) + 4 if G.find('</p>', a) - a < 3000 else G.find('>', a) + 1
G = G[:a] + '\n' + BLOCK + '\n' + G[a:]
open(F, 'w', encoding='utf-8').write(G)
print('MTB-Touren:', len(touren), typen)
