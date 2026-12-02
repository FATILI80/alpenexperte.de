#!/usr/bin/env python3
"""Eingereichte Gravel-Touren („Von euch gefahren“).

Daten:  routing/community/touren.json   (Fahrer + Touren, nur mit Zustimmung zur Veröffentlichung)
GPX:    content/gravel/community/gpx/<tour-id>.gpx
Ausgabe:
  content/gravel/community/<fahrer>.html   Profil mit Folgen-Button und RSS
  content/gravel/community/<tour-id>.html  Tourenseite mit Karte, Höhenprofil, Like-Button
  content/gravel/community/<fahrer>.xml    RSS-Feed
  gravel.html                              Block zwischen <!--COMMUNITY--> … <!--/COMMUNITY--> (nur wenn Touren vorhanden)
Aufruf mit --daten <datei> für lokale Tests (schreibt dann nichts nach gravel.html).
"""
import html, json, math, os, re, sys
import xml.etree.ElementTree as ET
from email.utils import format_datetime
from datetime import datetime, timezone
sys.path.insert(0, 'routing')
from kern import seite, H2, P, UL

E = lambda t: html.escape(str(t), quote=True)
ORDNER = 'content/gravel/community'
DATEN = sys.argv[sys.argv.index('--daten') + 1] if '--daten' in sys.argv else 'routing/community/touren.json'
TEST = '--daten' in sys.argv
D = json.load(open(DATEN, encoding='utf-8'))
FAHRER = {f['id']: f for f in D.get('fahrer', [])}
TOUREN = [t for t in D.get('touren', []) if t.get('zustimmung') and t.get('geprueft') and t['fahrer'] in FAHRER]


def hav(a, b):
    R = 6371000
    p1, p2 = math.radians(a[1]), math.radians(b[1])
    dp, dl = p2 - p1, math.radians(b[0] - a[0])
    return 2 * R * math.asin(math.sqrt(math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2))


def gpx_lesen(pfad):
    root = ET.parse(pfad).getroot()
    ns = {'g': root.tag.split('}')[0].strip('{')} if '}' in root.tag else {}
    pts = root.findall('.//g:trkpt', ns) or root.findall('.//g:rtept', ns) if ns else root.findall('.//trkpt')
    coords = []
    for p in pts:
        ele = p.find('g:ele', ns) if ns else p.find('ele')
        c = [float(p.get('lon')), float(p.get('lat'))]
        if ele is not None and ele.text: c.append(float(ele.text))
        coords.append(c)
    return coords


def kennzahlen(coords):
    laenge = sum(hav(coords[i - 1], coords[i]) for i in range(1, len(coords)))
    eles = [c[2] for c in coords if len(c) > 2]
    auf, ref = 0.0, eles[0] if eles else None
    for e in eles[1:]:          # Hysterese 5 m gegen GPS-Rauschen
        if e - ref >= 5: auf += e - ref; ref = e
        elif ref - e >= 5: ref = e
    return laenge, auf, (min(eles) if eles else None), (max(eles) if eles else None)


def profil_svg(coords):
    pts, dist = [], 0.0
    for i, c in enumerate(coords):
        if i: dist += hav(coords[i - 1], c)
        if len(c) > 2: pts.append((dist, c[2]))
    if len(pts) < 2: return ''
    lo, hi = min(p[1] for p in pts), max(p[1] for p in pts)
    W, H, pad = 720, 200, 34
    span = max(hi - lo, 50); Dd = pts[-1][0] or 1
    step = max(1, len(pts) // 400)
    xy = [(pad + (d / Dd) * (W - pad - 8), H - 22 - (e - lo) / span * (H - 40)) for d, e in pts[::step]]
    linie = ' '.join(f'{x:.1f},{y:.1f}' for x, y in xy)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Höhenprofil" style="width:100%;height:auto;background:#f8fafc;border:1px solid #e5e7eb;border-radius:10px;">'
            f'<polygon points="{pad},{H-22} {linie} {xy[-1][0]:.1f},{H-22}" fill="#bfdbfe"/><polyline points="{linie}" fill="none" stroke="#1d4ed8" stroke-width="2"/>'
            f'<text x="4" y="16" font-size="11" fill="#4b5563">{tsd(hi)} m</text><text x="4" y="{H-26}" font-size="11" fill="#4b5563">{tsd(lo)} m</text>'
            f'<text x="{W-8}" y="{H-6}" font-size="11" fill="#4b5563" text-anchor="end">{kmfmt(Dd)} km</text></svg>')


tsd = lambda x: f'{round(x):,}'.replace(',', '.')
kmfmt = lambda m: f'{m/1000:.1f}'.replace('.', ',')
datum = lambda iso: datetime.strptime(iso, '%Y-%m-%d').strftime('%-d.%-m.%Y')

JS = """<script>(function(){
var F='ae_folge';function lf(){try{return JSON.parse(localStorage.getItem(F)||'{}')}catch(e){return {}}}
function sf(o){try{localStorage.setItem(F,JSON.stringify(o))}catch(e){}}
document.querySelectorAll('[data-folgen]').forEach(function(b){var id=b.dataset.folgen;
 function zeig(){var an=!!lf()[id];b.textContent=an?'✓ Du folgst':'⭐ Folgen';b.style.background=an?'#dcfce7':'#fff';}
 b.addEventListener('click',function(){var o=lf();if(o[id])delete o[id];else o[id]=new Date().toISOString().slice(0,10);sf(o);zeig();});zeig();});
document.querySelectorAll('[data-neu]').forEach(function(el){var o=lf(),f=el.dataset.fahrer;if(o[f]&&el.dataset.neu>o[f])el.style.display='inline-block';});
var L='ae_likes';function ll(){try{return JSON.parse(localStorage.getItem(L)||'{}')}catch(e){return {}}}
var bs=document.querySelectorAll('[data-like]');if(!bs.length)return;
var ids=[].map.call(bs,function(b){return b.dataset.like}).join(',');
fetch('/api/like?ids='+ids).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(z){
 bs.forEach(function(b){var id=b.dataset.like,n=z[id]||0;
  function zeig(){var an=!!ll()[id];b.innerHTML=(an?'❤️':'🤍')+' '+n;b.setAttribute('aria-pressed',an);}
  b.style.display='inline-block';zeig();
  b.addEventListener('click',function(e){e.preventDefault();var o=ll(),an=!!o[id];
   fetch('/api/like?id='+id+(an?'&aktion=weg':''),{method:'POST'}).then(function(r){return r.json()}).then(function(z){n=z[id];if(an)delete o[id];else o[id]=1;
    try{localStorage.setItem(L,JSON.stringify(o))}catch(e){}zeig();});});});
}).catch(function(){});})();</script>"""

BTN = 'border:1px solid #cbd5e1;border-radius:999px;padding:6px 14px;font-weight:700;cursor:pointer;font-size:.9rem;'


def like(tid): return f'<button type="button" data-like="{E(tid)}" style="display:none;{BTN}background:#fff;">🤍</button>'
def folgen(fid): return f'<button type="button" data-folgen="{E(fid)}" style="{BTN}background:#fff;">⭐ Folgen</button>'


def tourkarte(t, k):
    f = FAHRER[t['fahrer']]
    return (f'<div style="background:#fff;border:1px solid #dbeafe;border-left:5px solid #2563eb;border-radius:10px;padding:11px 13px;">'
            f'<span data-neu="{t["datum"]}" data-fahrer="{f["id"]}" style="display:none;background:#ea580c;color:#fff;font-size:.7rem;font-weight:700;border-radius:999px;padding:2px 7px;margin-bottom:4px;">NEU</span>'
            f'<a href="/{ORDNER}/{t["id"]}.html" style="display:block;color:#14532d;font-weight:700;text-decoration:none;">{E(t["titel"])}</a>'
            f'<span style="font-size:.86rem;color:#374151;">{k["km"]} km · ↑ {k["hm"]} Hm · {datum(t["datum"])}</span><br>'
            f'<span style="font-size:.84rem;">von <a href="/{ORDNER}/{f["id"]}.html">{E(f["name"])}</a></span> {like(t["id"])}</div>')


os.makedirs(ORDNER, exist_ok=True)
info = {}
for t in TOUREN:
    coords = gpx_lesen(f'{ORDNER}/gpx/{t["id"]}.gpx')
    laenge, auf, lo, hi = kennzahlen(coords)
    info[t['id']] = {'km': kmfmt(laenge), 'hm': tsd(auf), 'lo': lo, 'hi': hi, 'coords': coords}
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {}, 'geometry': {'type': 'LineString', 'coordinates': [c[:2] for c in coords]}}]},
              open(f'{ORDNER}/gpx/{t["id"]}.geojson', 'w'))

for t in TOUREN:
    f, k = FAHRER[t['fahrer']], info[t['id']]
    fakten = [('📏 Länge', k['km'] + ' km'), ('⛰️ Aufstieg', k['hm'] + ' Hm')] + ([('🔝 Höchster Punkt', tsd(k['hi']) + ' m')] if k['hi'] else []) + [('🚩 Start', E(t.get('start', '–')))]
    body = ('<div style="display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 10px;">'
            + ''.join(f'<span style="background:#f1f5f9;border:1px solid #e2e8f0;border-radius:8px;padding:8px 10px;font-size:.92rem;"><b>{a}</b><br>{b}</span>' for a, b in fakten) + '</div>'
            f'<p style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 14px;">'
            f'<span style="background:#dbeafe;color:#1e3a8a;border-radius:999px;padding:5px 11px;font-weight:700;font-size:.86rem;">🚴 gefahren von <a href="/{ORDNER}/{f["id"]}.html">{E(f["name"])}</a> · {datum(t["datum"])}</span>'
            f'<span style="background:#dcfce7;color:#14532d;border-radius:999px;padding:5px 11px;font-weight:700;font-size:.86rem;">✅ geprüft von Fatih</span> {like(t["id"])} {folgen(f["id"])}</p>')
    body += H2('beschreibung', '🧭 Beschreibung von ' + E(f['name'])) + P(E(t.get('text', '')))
    body += (H2('karte', '🗺️ Karte &amp; GPX') + f'<div id="tourkarte" data-geo="/{ORDNER}/gpx/{t["id"]}.geojson" style="height:360px;border-radius:12px;background:#e5e7eb;"></div>'
             f'<p style="font-size:.85rem;color:#4b5563;margin:6px 0 0;">Spur: GPX von {E(f["name"])}, Karte © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap-Mitwirkende</a>. '
             f'<a href="/{ORDNER}/gpx/{t["id"]}.gpx" download style="font-weight:700;color:#0369a1;">⬇ GPX herunterladen</a></p>')
    svg = profil_svg(k['coords'])
    if svg: body += H2('profil', '📈 Höhenprofil') + svg + '<p style="font-size:.85rem;color:#4b5563;">Höhenwerte aus der GPX-Datei; Aufstieg mit 5-m-Glättung gegen GPS-Rauschen berechnet.</p>'
    body += H2('hinweise', 'ℹ️ Gut zu wissen') + UL([
        'Diese Tour wurde eingereicht. Ich habe Strecke und Angaben geprüft, bin sie aber nicht unbedingt selbst gefahren.',
        'In Bayern nur geeignete Wege befahren, in Tirol nur freigegebene Routen: <a href="/content/gravel/rechtslage-bayern-tirol.html">Rechtslage Bayern &amp; Tirol</a>.',
        'Selbst eine Tour teilen? <a href="/content/gravel/tour-einreichen.html">Tour einreichen</a>.'])
    pfad = f'{ORDNER}/{t["id"]}.html'
    seite(pfad, f'{t["titel"]} – Gravel-Tour von {f["name"]}: {k["km"]} km', '🚴 ' + E(t['titel']),
          f'{k["km"]} km und {k["hm"]} Höhenmeter – eingereicht von {E(f["name"])}, geprüft von alpenexperte.de. Mit Karte, Höhenprofil und GPX.', '',
          [('beschreibung', 'Beschreibung'), ('karte', 'Karte & GPX'), ('profil', 'Höhenprofil'), ('hinweise', 'Gut zu wissen')], body,
          f'Gravel-Tour {t["titel"]} von {f["name"]}: {k["km"]} km, {k["hm"]} Hm. Karte, Höhenprofil, GPX.',
          f'<a href="/gravel.html">Gravel</a> › <a href="/{ORDNER}/{f["id"]}.html">{E(f["name"])}</a> › {E(t["titel"])}',
          f'← <a href="/{ORDNER}/{f["id"]}.html">Alle Touren von {E(f["name"])}</a> · <a href="/gravel.html#von-euch">Von euch gefahren</a>')
    s = open(pfad, encoding='utf-8').read()
    s = s.replace('</head>', '<link rel="stylesheet" href="/vendor/leaflet-1.9.4/leaflet.css">\n</head>', 1)
    s = s.replace('</body>', '<script src="/vendor/leaflet-1.9.4/leaflet.js"></script><script>(function(){var el=document.getElementById("tourkarte");if(!el||typeof L==="undefined")return;'
                  'var m=L.map(el,{scrollWheelZoom:false});L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:18,attribution:"© OpenStreetMap"}).addTo(m);'
                  'fetch(el.dataset.geo).then(function(r){return r.json()}).then(function(g){var l=L.geoJSON(g,{style:{color:"#1d4ed8",weight:4}}).addTo(m);m.fitBounds(l.getBounds(),{padding:[12,12]});});})();</script>'
                  + JS + '\n</body>', 1)
    open(pfad, 'w', encoding='utf-8').write(s)

for fid, f in FAHRER.items():
    ts = sorted([t for t in TOUREN if t['fahrer'] == fid], key=lambda t: t['datum'], reverse=True)
    if not ts: continue
    body = (f'<p style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">{folgen(fid)} '
            f'<a href="/{ORDNER}/{fid}.xml" style="font-size:.88rem;">RSS-Feed</a></p>'
            '<p style="font-size:.85rem;color:#4b5563;">„Folgen“ merkt sich nur dein Browser: Beim nächsten Besuch sind neue Touren markiert. Wir speichern dazu nichts.</p>')
    if f.get('ueber'): body += H2('ueber', 'Über ' + E(f['name'])) + P(E(f['ueber']))
    body += H2('touren', f'🚴 {len(ts)} Touren') + '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;">' + ''.join(tourkarte(t, info[t['id']]) for t in ts) + '</div>'
    pfad = f'{ORDNER}/{fid}.html'
    seite(pfad, f'Gravel-Touren von {f["name"]}', '🚴 Touren von ' + E(f['name']), f'{len(ts)} eingereichte Gravel-Touren, jede mit Karte, Höhenprofil und GPX.', '',
          [('touren', 'Touren')], body, f'{len(ts)} Gravel-Touren von {f["name"]} in der Region Spitzingsee mit GPX.',
          f'<a href="/gravel.html">Gravel</a> › {E(f["name"])}', '← <a href="/gravel.html#von-euch">Von euch gefahren</a>')
    s = open(pfad, encoding='utf-8').read().replace('</body>', JS + '\n</body>', 1)
    s = s.replace('</head>', f'<link rel="alternate" type="application/rss+xml" title="Touren von {E(f["name"])}" href="/{ORDNER}/{fid}.xml">\n</head>', 1)
    open(pfad, 'w', encoding='utf-8').write(s)
    items = ''.join(f'<item><title>{E(t["titel"])}</title><link>https://alpenexperte.de/{ORDNER}/{t["id"]}.html</link><guid>https://alpenexperte.de/{ORDNER}/{t["id"]}.html</guid>'
                    f'<pubDate>{format_datetime(datetime.strptime(t["datum"], "%Y-%m-%d").replace(tzinfo=timezone.utc))}</pubDate>'
                    f'<description>{info[t["id"]]["km"]} km, {info[t["id"]]["hm"]} Hm</description></item>' for t in ts)
    open(f'{ORDNER}/{fid}.xml', 'w', encoding='utf-8').write(
        f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Gravel-Touren von {E(f["name"])} – alpenexperte.de</title>'
        f'<link>https://alpenexperte.de/{ORDNER}/{fid}.html</link><description>Neue Touren von {E(f["name"])}</description>{items}</channel></rss>')

# Block auf gravel.html
if TOUREN:
    reihen = []
    for fid, f in FAHRER.items():
        ts = sorted([t for t in TOUREN if t['fahrer'] == fid], key=lambda t: t['datum'], reverse=True)
        if not ts: continue
        reihen.append(f'<div style="margin:0 0 16px;"><div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:0 0 8px;">'
                      f'<a href="/{ORDNER}/{fid}.html" style="font-size:1.1rem;font-weight:800;color:#1e3a8a;">{E(f["name"])}</a>'
                      f'<span style="color:#4b5563;font-size:.88rem;">{len(ts)} Tour{"en" if len(ts) != 1 else ""}</span> {folgen(fid)}</div>'
                      '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px;">'
                      + ''.join(tourkarte(t, info[t['id']]) for t in ts[:3]) + '</div>'
                      + (f'<a href="/{ORDNER}/{fid}.html" style="display:inline-block;margin-top:6px;font-weight:700;">Alle {len(ts)} Touren von {E(f["name"])} →</a>' if len(ts) > 3 else '') + '</div>')
    block = ('<!--COMMUNITY--><section id="von-euch" style="max-width:1100px;margin:24px auto;padding:18px;background:#eff6ff;border:2px solid #93c5fd;border-radius:16px;">'
             '<h2 style="margin:0 0 4px;color:#1e3a8a;">🚴 Von euch gefahren</h2><p style="margin:0 0 14px;color:#374151;">Eingereichte Touren – jede von mir geprüft. '
             '<a href="/content/gravel/tour-einreichen.html" style="font-weight:700;">Eigene Tour einreichen →</a></p>' + ''.join(reihen) + '</section>' + JS + '<!--/COMMUNITY-->')
else:
    block = ''
if not TEST:
    s = open('gravel.html', encoding='utf-8').read()
    s = re.sub(r'<!--COMMUNITY-->.*?<!--/COMMUNITY-->', '', s, flags=re.S)
    if block:
        i = s.find('<section', s.find('</header>', s.find('<h1')))
        s = s[:i] + block + s[i:]
    open('gravel.html', 'w', encoding='utf-8').write(s)
else:
    open('/tmp/community_block.html', 'w').write(block)
print(len(TOUREN), 'Community-Touren,', sum(1 for f in FAHRER if any(t['fahrer'] == f for t in TOUREN)), 'Fahrer')
if TOUREN and not TEST:
    import seo_inject; seo_inject.main()
