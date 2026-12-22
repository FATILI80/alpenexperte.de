"""Grafik: NASA Black Marble Jahreswerte (data/nachtlicht.json, erzeugt von scripts/nachtlicht.py im Branch nachtlicht)."""
import json, os

FARBEN = {'spitzingsee': '#1e3a8a', 'schliersee': '#0891b2', 'tegernsee': '#7c3aed', 'miesbach': '#c2410c', 'holzkirchen': '#b91c1c'}
GRID = '#e5e7eb'


def k(v, n=1):
    return f'{v:.{n}f}'.replace('.', ',')


def grafik(pfad='data/nachtlicht.json'):
    if not os.path.exists(pfad):
        return ''
    d = json.load(open(pfad, encoding='utf-8'))
    jahre = sorted(d['jahre'])
    namen = {o['id']: o['name'] for o in d['orte']}
    W = lambda o, j: d['jahre'][j]['werte'].get(o)
    B, H, L, R, O, U = 380, 240, 34, 20, 14, 26
    hi = 18
    sx = lambda i: L + i * (B - L - R) / (len(jahre) - 1)
    sy = lambda v: O + (hi - v) * (H - O - U) / hi
    s = [f'<svg viewBox="0 0 {B} {H}" style="width:100%;height:auto;display:block;font-family:system-ui,sans-serif" role="img" aria-label="Nächtliche Helligkeit von oben 2012 bis {jahre[-1]} für Orte rund um die Obere Firstalm, NASA Black Marble">']
    for v in range(0, hi + 1, 3):
        y = sy(v)
        s.append(f'<line x1="{L}" x2="{B-R}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/><text x="{L-5}" y="{y+4:.1f}" text-anchor="end" font-size="11" fill="#4b5563">{v}</text>')
    for i, j in enumerate(jahre):
        if (i % 3 == 0 and len(jahre) - 1 - i >= 2) or i == len(jahre) - 1:
            s.append(f'<text x="{sx(i):.1f}" y="{H-8}" text-anchor="middle" font-size="11" fill="#4b5563">{j}</text>')
    for o, f in FARBEN.items():
        pts = [(sx(i), sy(W(o, j)), j, W(o, j)) for i, j in enumerate(jahre) if W(o, j) is not None]
        s.append('<polyline fill="none" stroke="' + f + '" stroke-width="2" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y, *_ in pts) + '"/>')
        for x, y, j, v in pts:
            s.append(f'<g><title>{namen[o]} {j}: {k(v, 2)} nW/cm²/sr</title><circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{f}" stroke="#fff" stroke-width="2"/></g>')
    # Firstalm als Linie auf 0
    s.append(f'<polyline fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4" points="{sx(0):.1f},{sy(0):.1f} {sx(len(jahre)-1):.1f},{sy(0):.1f}"/>')
    s.append('</svg>')
    leg = ''.join(f'<span style="display:inline-flex;align-items:center;gap:5px;margin-right:12px;"><span style="width:14px;height:4px;border-radius:2px;background:{f};display:inline-block;"></span>{namen[o]}</span>' for o, f in FARBEN.items())
    leg += '<span style="display:inline-flex;align-items:center;gap:5px;margin-right:12px;"><span style="width:14px;height:0;border-top:3px dashed #facc15;display:inline-block;"></span><b>Obere Firstalm</b></span>'
    a, z = jahre[0], jahre[-1]
    mu = [W('muenchen', j) for j in jahre]
    zeilen = ' · '.join(f'{namen[o]} {k(W(o, a))} → {k(W(o, z))}' for o in ['firstalm', 'spitzingsee', 'schliersee', 'tegernsee', 'miesbach', 'holzkirchen', 'muenchen'])
    return ('<div style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:14px 16px;margin:14px 0;">'
            '<h3 style="margin:0 0 4px;color:#1e1b4b;font-size:1.05rem;">🛰️ Wie hell leuchten unsere Orte ins All? 2012 bis ' + z + '</h3>'
            '<p style="margin:0 0 8px;font-size:.9rem;color:#374151;">Jahreswert der Satelliten-Helligkeit in nW/cm²/sr, je Ort ein Bereich von rund 1,4 km. Tippe auf einen Punkt für den Wert. '
            f'München liegt mit {k(min(mu), 0)} bis {k(max(mu), 0)} weit über dem Rand der Grafik.</p>'
            f'<div style="font-size:.85rem;color:#1f2933;margin:0 0 6px;">{leg}</div>' + ''.join(s)
            + f'<p style="margin:10px 0 0;font-size:.85rem;color:#1f2933;"><b>{a} → {z}:</b> {zeilen}</p>'
            f'<p style="margin:8px 0 0;font-size:.8rem;color:#4b5563;">Daten: NASA Black Marble VNP46A4 (jährliches Komposit, ohne Schnee, alle Blickwinkel), Kachel h19v04, abgerufen über LAADS DAAC. Eigene Auswertung, Stand {d["stand"][8:10]}.{d["stand"][5:7]}.{d["stand"][:4]}; wird einmal im Jahr ergänzt.</p></div>')
