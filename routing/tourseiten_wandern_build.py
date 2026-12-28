#!/usr/bin/env python3
"""Einzelseiten für die Wandertouren -> content/wandern/touren/<id>.html (Schema wie Gravel)

Inhalt je Seite (alles aus vorhandenen Daten, nichts erfunden):
- Text, Wegpunkte, Hinweise und Quellen aus der Tourenkarte auf gravel.html
- Länge/Höhenmeter aus der BRouter-Auswertung (GeoJSON-Properties)
- höchster/tiefster Punkt + Höhenprofil (SVG) aus den Höhenwerten der Spur
- Untergrund-Anteile aus den OSM-WayTags je Abschnitt (BRouter „messages“)
- Karte (Leaflet, lokal) + GPX-Download
Danach bekommt jede Karte auf gravel.html einen Link „Tourenseite →“.
"""
import html, json, math, os, re, sys
sys.path.insert(0, 'routing')
from bs4 import BeautifulSoup
from kern import seite, H2, P, BOX, UL
import tour_extras as TX

E = lambda t: html.escape(t, quote=False)
ORDNER = 'content/wandern/touren'
os.makedirs(ORDNER, exist_ok=True)
QUELLE = 'content/wandern/index.html'
SRC = open(QUELLE, encoding='utf-8').read()
soup = BeautifulSoup(SRC, 'html.parser')

ASPHALT = {'asphalt', 'paved', 'concrete', 'concrete:plates', 'paving_stones', 'sett', 'chipseal'}
SCHOTTER = {'gravel', 'fine_gravel', 'compacted', 'pebblestone', 'unpaved'}
NATUR = {'dirt', 'ground', 'earth', 'grass', 'mud', 'sand', 'rock', 'wood'}
STRASSE = {'residential', 'unclassified', 'secondary', 'tertiary', 'primary', 'service', 'living_street', 'trunk'}


def geo(rid):
    for suf in ('_wandern', ''):
        p = f'content/wandern/geojson/{rid}{suf}.geojson'
        if os.path.exists(p):
            return p, json.load(open(p))['features'][0]
    return None, None


def hav(a, b):
    R = 6371000
    p1, p2 = math.radians(a[1]), math.radians(b[1])
    dp, dl = p2 - p1, math.radians(b[0] - a[0])
    return 2 * R * math.asin(math.sqrt(math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2))


SAC = {'hiking': 'Wanderweg (T1)', 'mountain_hiking': 'Bergweg (T2)', 'demanding_mountain_hiking': 'anspruchsvoller Bergweg (T3)',
       'alpine_hiking': 'Alpinwanderweg (T4)', 'demanding_alpine_hiking': 'anspruchsvoller Alpinweg (T5)', 'difficult_alpine_hiking': 'schwieriger Alpinweg (T6)'}
def untergrund(msgs):
    anteil = {}
    for m in msgs[1:]:
        t = dict(x.split('=', 1) for x in m[9].split() if '=' in x)
        d = int(m[3]); hw = t.get('highway'); sf = t.get('surface')
        if t.get('sac_scale') in SAC: k = SAC[t['sac_scale']]
        elif hw == 'track': k = 'Forst-/Almweg'
        elif sf in ASPHALT or hw in STRASSE: k = 'Asphalt / Straße'
        elif hw in ('path', 'footway', 'steps'): k = 'Pfad (ohne SAC-Angabe)'
        else: k = 'nicht erfasst'
        anteil[k] = anteil.get(k, 0) + d
    ges = sum(anteil.values()) or 1
    return {k: round(100 * v / ges) for k, v in anteil.items() if round(100 * v / ges)}


def profil_svg(coords):
    pts, dist = [], 0.0
    for i, c in enumerate(coords):
        if i: dist += hav(coords[i - 1], c)
        if len(c) > 2: pts.append((dist, c[2]))
    if len(pts) < 2: return '', None, None
    lo, hi = min(p[1] for p in pts), max(p[1] for p in pts)
    W, H, pad = 720, 200, 34
    span = max(hi - lo, 50); D = pts[-1][0] or 1
    step = max(1, len(pts) // 400)
    xy = [(pad + (d / D) * (W - pad - 8), H - 22 - (e - lo) / span * (H - 40)) for d, e in pts[::step]] + [(W - 8, H - 22 - (pts[-1][1] - lo) / span * (H - 40))]
    linie = ' '.join(f'{x:.1f},{y:.1f}' for x, y in xy)
    flaeche = f'{pad},{H-22} ' + linie + f' {W-8},{H-22}'
    km = D / 1000
    ticks = ''.join(f'<text x="{pad + (k / km) * (W - pad - 8):.0f}" y="{H-6}" font-size="11" fill="#4b5563" text-anchor="{"end" if f == 4 else "middle"}">{str(k).replace(".0","").replace(".",",")} km</text>'
                    for f, k in [(f, round(km * f / 4, 0 if km > 20 else 1)) for f in range(5)])
    svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Höhenprofil: {round(lo)} bis {round(hi)} m" style="width:100%;height:auto;background:#f8fafc;border:1px solid #e5e7eb;border-radius:10px;">'
           f'<polygon points="{flaeche}" fill="#bbf7d0"/><polyline points="{linie}" fill="none" stroke="#15803d" stroke-width="2"/>'
           f'<text x="4" y="16" font-size="11" fill="#4b5563">{tsd(hi)} m</text><text x="4" y="{H-26}" font-size="11" fill="#4b5563">{tsd(lo)} m</text>{ticks}</svg>')
    return svg, lo, hi


def tsd(x): return f'{round(x):,}'.replace(',', '.')


def kmfmt(m): return f'{m/1000:.1f}'.replace('.', ',')


def text_aus_karte(card):
    """Absätze und Listen aus der Karte, ohne Inline-Styles; Links behalten."""
    teile = []
    for el in card.find_all(['p', 'ul']):
        if el.find_parent('figure'): continue
        if el.name == 'p' and el.find_parent('ul'): continue
        for a in el.find_all('a'):
            for k in list(a.attrs):
                if k not in ('href', 'target', 'rel'): del a[k]
        for t in el.find_all(True):
            if t.name != 'a': t.attrs = {}
        el.attrs = {}
        teile.append(str(el))
    return teile


def bilder(card):
    out = []
    for f in card.find_all('figure'):
        img = f.find('img'); cap = f.find('figcaption')
        if img and img.get('src', '').startswith('/images/'):
            out.append((img['src'], img.get('alt', ''), cap.get_text(' ', strip=True) if cap else ''))
    return out


touren = []
for mk in soup.select('.mini-karte[data-route]'):
    rid = mk['data-route']
    card = mk
    while card and not (card.name == 'div' and card.find(['h3', 'h4'])): card = card.parent
    gp, g = geo(rid)
    if not g: continue
    touren.append((rid, card, gp, g))

BLAU = lambda t: f'<span style="display:inline-block;background:#f1f5f9;border:1px solid #e2e8f0;border-radius:8px;padding:8px 10px;font-size:.92rem;"><b>{t[0]}</b><br>{t[1]}</span>'
ALLE = [(_r, E(_c.find(['h3','h4']).get_text(' ', strip=True)), int(_g['properties']['track-length']), int(_g['properties']['filtered ascend']), f'/{ORDNER}/{_r.lower()}.html') for _r, _c, _gp, _g in touren]
# Länge so anzeigen, wie sie auf der Tourenkarte steht (sonst weicht die Liste durch doppeltes Runden um 0,1 km ab)
TX.ANZEIGE_KM = {_r: _m[1] for _r, _c, _gp, _g in touren if (_m := re.search(r'(\d+(?:,\d)?) km', _c.get_text(' ')))}
ergebnis = []
for idx, (rid, card, gp, g) in enumerate(touren):
    pr = g['properties']; coords = g['geometry']['coordinates']
    titel = card.find(['h3', 'h4']).get_text(' ', strip=True)
    kopf = card.find('div').get_text(' ', strip=True)
    selbst = 'selbst gegangen' in kopf or 'selbst gelaufen' in kopf
    start = re.search(r'Start:\s*([^·✅]+)', kopf)
    start = start.group(1).strip() if start else 'Obere Firstalm (1.375 m)'
    ziel = re.sub(r'^Ziel:\s*', '', titel)
    name = titel
    laenge, hm = int(pr['track-length']), int(pr['filtered ascend'])
    svg, lo, hi = profil_svg(coords)
    ug = untergrund(pr['messages'])

    slug = rid.lower()
    pfad = f'{ORDNER}/{slug}.html'
    grad = re.search(r'·\s*(T\d[–+-]?(?:\s*[–-]\s*T\d)?)\s*·', kopf); grad = grad.group(1) if grad else ''
    kkm = re.search(r'([\d,]+)\s*km', kopf); khm = re.search(r'↑↓?\s*([\d.]+)\s*Hm', kopf); kzeit = re.search(r'ca\.\s*([\d:]+\s*Std\.[^·]*)', kopf)
    kab = re.search(r'↓\s*([\d.]+)\s*Hm', kopf) if '/ ↓' in kopf else None  # Streckentour: Abstieg extra zeigen
    hmt = (f"↑ {(re.search(r'↑\s*([\d.]+)', kopf) or [0, tsd(hm)])[1]} / ↓ {kab.group(1)}" if kab else (khm.group(1) if khm else tsd(hm))) + ' Hm'
    fakten = [('📏 Länge', (kkm.group(1) if kkm else kmfmt(laenge)) + ' km'), ('⛰️ Höhenmeter', hmt),
              ('⏱️ Gehzeit', 'ca. ' + kzeit.group(1).strip() if kzeit else '–'), ('🧗 Schwierigkeit', grad or '–'),
              ('🔝 Höchster Punkt', tsd(hi) + ' m' if hi else '–'), ('🚩 Start', E(start))]
    body = ('<div style="display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 14px;">' + ''.join(BLAU(f) for f in fakten) + '</div>'
            + ('<p style="margin:0 0 10px;"><span style="background:#dcfce7;color:#14532d;border-radius:999px;padding:4px 10px;font-weight:700;font-size:.85rem;">✅ selbst gegangen</span></p>' if selbst else ''))
    body += H2('beschreibung', '🧭 Streckenverlauf') + ''.join(text_aus_karte(card))
    for src, alt, cap in bilder(card)[:2]:
        body += f'<figure style="margin:12px 0;"><img src="{src}" alt="{E(alt)}" loading="lazy" style="width:100%;max-height:360px;object-fit:cover;border-radius:12px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:4px;">{E(cap)}</figcaption></figure>'
    body += (H2('karte', '🗺️ Karte &amp; GPX') +
             f'<div id="tourkarte" data-geo="/{gp}" style="height:360px;border-radius:12px;background:#e5e7eb;"></div>'
             f'<p style="font-size:.85rem;color:#4b5563;margin:6px 0 0;">Linie: BRouter-Auswertung der Strecke, Karte © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap-Mitwirkende</a>. '
             f'<a href="/content/wandern/gpx/{rid}.gpx" download style="font-weight:700;color:#0369a1;">⬇ GPX herunterladen</a></p>')
    kurz = lambda t: re.split(r'\s*[(&/]|\s+und\s+', t.split('→')[-1].strip())[0].strip()
    body += (H2('flug3d', '🏔️ 3D-Ansicht &amp; Tourenflug') +
             f'<div class="flug3d" data-geojson="/{gp}" data-titel="{E(re.sub(r'\s*\(.*?\)', '', name).strip())}" data-start="{E(kurz(start))}" data-ziel="{E(re.sub(r'\s*\(.*?\)', '', re.sub(r'^Firstalm-Runde:\s*', '', ziel)).strip())}"></div>'
             '<p style="font-size:.85rem;color:#4b5563;margin:6px 0 0;">Die Strecke über dem echten Gelände (amtliches Höhenmodell, leicht überhöht) – blau bergauf, orange bergab. „Tour abfliegen“ fliegt die ganze Strecke ab.</p>')
    if svg:
        body += H2('profil', '📈 Höhenprofil') + svg + f'<p style="font-size:.85rem;color:#4b5563;">Höhenwerte aus der Spur (Geländemodell), {tsd(hm)} Hm Aufstieg laut BRouter.</p>'
    body += H2('untergrund', '🥾 Wegeart') + '<div style="display:grid;gap:6px;max-width:560px;">' + ''.join(
        f'<div style="display:grid;grid-template-columns:200px 1fr 46px;gap:8px;align-items:center;font-size:.9rem;"><span>{k}</span>'
        f'<span style="background:#e5e7eb;border-radius:6px;height:12px;overflow:hidden;"><span style="display:block;height:12px;width:{v}%;background:{"#64748b" if "Asphalt" in k else "#a16207" if "Forst" in k else "#15803d" if "T1" in k or "Pfad" in k else "#ca8a04" if "T2" in k else "#dc2626" if "T3" in k or "T4" in k or "T5" in k or "T6" in k else "#cbd5e1"};"></span></span><b>{v} %</b></div>'
        for k, v in sorted(ug.items(), key=lambda kv: -kv[1])) + '</div>' + \
        '<p style="font-size:.85rem;color:#4b5563;">Ausgewertet aus den OpenStreetMap-Angaben entlang der Strecke (Wegtyp und SAC-Wanderskala). Die Einstufung in OpenStreetMap ist nicht amtlich – maßgeblich sind Beschilderung und deine Einschätzung vor Ort.</p>'
    body += TX.abschnitte(pr['messages'], 'wandern') + TX.anstiege(coords, 'wandern')
    body += H2('hinweise', 'ℹ️ Gut zu wissen') + UL([
             'Gehzeiten nach DAV-Formel ohne Pausen. Trittsicherheit und Wetter entscheiden mehr als die Zahl – Tipps im <a href="/content/sicherheit/index.html">Sicherheits-Ratgeber</a>.',
             'Im Winter (1.12.–14.7.) gelten im Rotwandgebiet Betretungsverbote abseits der Wege: <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>.',
             *(['Rund um die Rotwand – am Sattel zwischen Tanzeck und Rauhkopf und am Soinsee – wurden Steingeräte aus der Mittelsteinzeit gefunden: <a href="/content/kultur_geschichte/spitzing-chronik.html#zeitleiste">Spitzing-Chronik</a>. Bitte nichts suchen oder graben – Bodenfunde sind geschützt.'] if 'Rotwand' in name else []),
             'Einkehr unterwegs: <a href="/huetten.html">Hüttenführer</a> · mit Hund: <a href="/content/wandern/mit-hund.html">Regeln &amp; Tipps</a>.',
             'Wetter und Webcams vorab: <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>.',
             '<b>Ohne Gewähr:</b> Beschreibung, Zeiten und GPX sind eine unverbindliche Orientierungshilfe. Wetter, Lawinenlage und Sperrungen prüfst du selbst – unterwegs bist du auf eigene Verantwortung.'])
    body += TX.aehnliche(rid, ALLE, '/content/wandern/index.html')
    ergebnis.append((rid, slug, name, laenge, hm))
    intro = (f'{fakten[0][1]}, {fakten[1][1]}' + (f', {fakten[2][1]}' if fakten[2][1] != '–' else '') + (f', Schwierigkeit {grad}' if grad else '') + f' – Start: {E(start)}. Mit Karte, Höhenprofil, Wegeart und GPX-Download.')
    seite(pfad, f'{name}: {fakten[0][1]}, {fakten[1][1]}, GPX', '🥾 ' + E(name), intro, '',
          [('beschreibung', 'Verlauf'), ('karte', 'Karte & GPX'), ('flug3d', '3D-Flug'), ('profil', 'Höhenprofil'), ('untergrund', 'Wegeart'), ('abschnitte', 'Abschnitte'), ('anstiege', 'Anstiege'), ('hinweise', 'Gut zu wissen')],
          body,
          f'{name}: {fakten[0][1]}, {fakten[1][1]}, {fakten[2][1]} ab {start}. Höhenprofil, Wegeart, Karte und GPX-Download.',
          f'<a href="/content/wandern/index.html">Wandern</a> › {E(name)}',
          '← <a href="/content/wandern/index.html">Alle 36 Wandertouren</a> · <a href="/huetten.html">Hüttenführer</a>')
    # Karte + Leaflet in die fertige Seite
    s = open(pfad, encoding='utf-8').read()
    if 'leaflet.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="/vendor/leaflet-1.9.4/leaflet.css">\n</head>', 1)
    if '/js/flug3d.js' not in s:
        s = s.replace('</body>', '<script src="/js/flug3d.js?v=20261228c" defer></script>\n</body>', 1)
    s = s.replace('</body>', '<style id="karte-ebene">.leaflet-container{position:relative;isolation:isolate}</style><script src="/vendor/leaflet-1.9.4/leaflet.js"></script><script>(function(){var el=document.getElementById("tourkarte");if(!el||typeof L==="undefined")return;'
                  'var m=L.map(el,{scrollWheelZoom:false});L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:18,attribution:"© OpenStreetMap"}).addTo(m);'
                  'fetch(el.dataset.geo).then(function(r){return r.json()}).then(function(g){var l=L.geoJSON(g,{style:{color:"#dc2626",weight:4}}).addTo(m);m.fitBounds(l.getBounds(),{padding:[12,12]});})'
                  '.catch(function(){el.innerHTML="<p style=\\"padding:10px\\">Karte konnte nicht geladen werden – GPX steht unten zum Download.</p>";});})();</script>\n</body>', 1)
    open(pfad, 'w', encoding='utf-8').write(s)

# Links auf der Wandern-Übersicht (idempotent)
s = open(QUELLE, encoding='utf-8').read()
s = re.sub(r' ?<a class="tourseite"[^>]*>[^<]*</a>', '', s)
for rid, slug, name, laenge, hm in ergebnis:
    s = re.sub(r'(<a class="gpx-dl"[^>]*href="/content/wandern/gpx/' + re.escape(rid) + r'\.gpx"[^>]*>[^<]*</a>)',
               r'\1 <a class="tourseite" href="/' + ORDNER + '/' + slug + r'.html" style="display:inline-block;margin:6px 0 0 10px;font-size:0.82rem;font-weight:700;color:#ffb74d;">Tourenseite mit Höhenprofil →</a>', s, count=1)
open(QUELLE, 'w', encoding='utf-8').write(s)
print(len(ergebnis), 'Tourenseiten')
import affiliate_inject; affiliate_inject.main()
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
