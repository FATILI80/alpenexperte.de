"""Zusätzliche, aus den Daten berechnete Abschnitte für Tourenseiten (nichts erfunden):
- Anstiege: längster zusammenhängender Anstieg + steilster Abschnitt (aus den Höhenwerten der Spur)
- Abschnitte: Belag/Wegart der Reihe nach mit Kilometerangaben (aus den OSM-WayTags der BRouter-Auswertung)
- Ähnliche Touren: interne Links nach Länge/Höhenmetern
"""
import math
from kern import H2

ASPHALT = {'asphalt', 'paved', 'concrete', 'concrete:plates', 'paving_stones', 'sett', 'chipseal'}
SCHOTTER = {'gravel', 'fine_gravel', 'compacted', 'pebblestone', 'unpaved'}
NATUR = {'dirt', 'ground', 'earth', 'grass', 'mud', 'sand', 'rock', 'wood'}
STRASSE = {'residential', 'unclassified', 'secondary', 'tertiary', 'primary', 'service', 'living_street', 'trunk'}


def _hav(a, b):
    R = 6371000
    p1, p2 = math.radians(a[1]), math.radians(b[1])
    dp, dl = p2 - p1, math.radians(b[0] - a[0])
    return 2 * R * math.asin(math.sqrt(math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2))


def _km(m): return f'{m / 1000:.1f}'.replace('.', ',')
def _t(x): return f'{round(x):,}'.replace(',', '.')


def _profil(coords, schritt=50):
    """Gleichmäßig alle `schritt` m neu abgetastet und über ±150 m geglättet."""
    d, pts = 0.0, []
    for i, c in enumerate(coords):
        if i: d += _hav(coords[i - 1], c)
        if len(c) > 2: pts.append((d, c[2]))
    if len(pts) < 3 or pts[-1][0] < 500: return []
    out, j = [], 0
    x = 0.0
    while x <= pts[-1][0]:
        while j < len(pts) - 2 and pts[j + 1][0] < x: j += 1
        (d0, e0), (d1, e1) = pts[j], pts[j + 1]
        e = e0 + (e1 - e0) * ((x - d0) / (d1 - d0) if d1 > d0 else 0)
        out.append([x, e]); x += schritt
    k = max(1, 150 // schritt)
    roh = [e for _, e in out]
    for i in range(len(out)):
        win = roh[max(0, i - k):i + k + 1]
        out[i][1] = sum(win) / len(win)
    return out


def anstiege(coords, art='gravel'):
    p = _profil(coords)
    if not p: return ''
    # Anstiege mit 10 m Hysterese
    climbs, lo_i, hi_i, steigend = [], 0, 0, False
    for i in range(1, len(p)):
        if p[i][1] > p[hi_i][1]: hi_i = i
        if not steigend:
            if p[i][1] < p[lo_i][1]: lo_i = hi_i = i
            elif p[i][1] - p[lo_i][1] >= 10: steigend = True
        else:
            if p[hi_i][1] - p[i][1] >= 10:
                climbs.append((lo_i, hi_i)); lo_i = hi_i = i; steigend = False
    if steigend: climbs.append((lo_i, hi_i))
    climbs = [(a, b) for a, b in climbs if p[b][1] - p[a][1] >= 30]
    fenster = 1000 if art == 'gravel' else 500
    n = max(1, fenster // 50)
    steil = None
    for i in range(len(p) - n):
        g = (p[i + n][1] - p[i][1]) / (p[i + n][0] - p[i][0]) * 100
        if steil is None or g > steil[0]: steil = (g, i, i + n)
    zeilen = []
    if climbs:
        a, b = max(climbs, key=lambda c: p[c[1]][1] - p[c[0]][1])
        gain, dist = p[b][1] - p[a][1], p[b][0] - p[a][0]
        zeilen.append(('⛰️ Größter Anstieg', f'km {_km(p[a][0])}–{_km(p[b][0])}: {_km(dist)} km, rund {_t(gain)} Hm, im Schnitt {gain / dist * 100:.0f} %'.replace('.', ',')))
        zeilen.append(('🔁 Anstiege ab 30 Hm', f'{len(climbs)}'))
    if steil and steil[0] >= 2:
        g, i, j = steil
        zeilen.append((f'📐 Steilste {"1.000" if fenster == 1000 else "500"} m', f'km {_km(p[i][0])}–{_km(p[j][0])}: im Schnitt {g:.0f} %'))
    abw = sum(max(0, p[i - 1][1] - p[i][1]) for i in range(1, len(p)))
    zeilen.append(('⬇️ Abstieg gesamt (gerechnet)', f'rund {_t(abw)} Hm'))
    if not zeilen: return ''
    return (H2('anstiege', '📐 Anstiege im Detail')
            + '<div style="display:grid;gap:6px;max-width:640px;">' + ''.join(
                f'<div style="display:grid;grid-template-columns:minmax(150px,220px) 1fr;gap:10px;background:#f8fafc;border:1px solid #e5e7eb;border-radius:8px;padding:8px 10px;font-size:.92rem;"><b>{k}</b><span>{v}</span></div>'
                for k, v in zeilen) + '</div>'
            + '<p style="font-size:.85rem;color:#4b5563;">Gerechnet aus den Höhenwerten der Spur (Geländemodell, auf 50 m geglättet). Kurze Rampen können vor Ort steiler sein; die Höhenmeter oben stammen aus der BRouter-Auswertung und können leicht abweichen.</p>')


def _klasse(t, art):
    sf, hw = t.get('surface'), t.get('highway')
    if art == 'wandern':
        if hw in ('path', 'footway', 'steps') or sf in NATUR:
            sac = t.get('sac_scale')
            return {'mountain_hiking': 'Bergweg', 'demanding_mountain_hiking': 'anspruchsvoller Bergweg',
                    'alpine_hiking': 'Alpinsteig'}.get(sac, 'Wanderweg / Pfad')
        if hw == 'track' or sf in SCHOTTER: return 'Forstweg'
        if sf in ASPHALT or hw in STRASSE: return 'Straße / Asphalt'
        return 'Weg (Art nicht erfasst)'
    if sf in ASPHALT or (sf is None and hw in STRASSE): return 'Asphalt'
    if sf in SCHOTTER or hw == 'track': return 'Schotter / Forstweg'
    if sf in NATUR or hw in ('path', 'footway'): return 'Pfad / Naturboden'
    if hw == 'cycleway': return 'Radweg'
    return 'nicht erfasst'


FARBE = {'Asphalt': '#64748b', 'Straße / Asphalt': '#64748b', 'Radweg': '#0ea5e9', 'Schotter / Forstweg': '#a16207', 'Forstweg': '#a16207',
         'Pfad / Naturboden': '#15803d', 'Wanderweg / Pfad': '#15803d', 'Bergweg': '#b91c1c', 'anspruchsvoller Bergweg': '#7f1d1d', 'Alpinsteig': '#000'}


def abschnitte(msgs, art='gravel'):
    runs = []
    for m in msgs[1:]:
        try:
            t = dict(x.split('=', 1) for x in m[9].split() if '=' in x); d = int(m[3])
        except Exception:
            continue
        k = _klasse(t, art)
        if runs and runs[-1][0] == k: runs[-1][1] += d
        else: runs.append([k, d])
    ges = sum(d for _, d in runs)
    if ges < 1000 or not runs: return ''
    mind = max(300, ges * 0.03)
    merged = []
    for k, d in runs:
        if merged and (d < mind or merged[-1][0] == k): merged[-1][1] += d
        else: merged.append([k, d])
    if merged and merged[0][1] < mind and len(merged) > 1:
        merged[1][1] += merged[0][1]; merged.pop(0)
    out, pos = [], 0
    for k, d in merged:
        out.append((pos, pos + d, k)); pos += d
    if len(out) > 14: return ''
    balken = ''.join(f'<span title="{k}" style="display:block;height:14px;width:{(b - a) / ges * 100:.2f}%;background:{FARBE.get(k, "#cbd5e1")};"></span>' for a, b, k in out)
    liste = ''.join(f'<li><b>km {_km(a)}–{_km(b)}</b> · {k}</li>' for a, b, k in out)
    return (H2('abschnitte', '🧩 Abschnitt für Abschnitt')
            + f'<div style="display:flex;border-radius:7px;overflow:hidden;margin:6px 0 8px;max-width:720px;">{balken}</div>'
            + f'<ul style="line-height:1.7;color:#1f2933;columns:2 260px;">{liste}</ul>'
            + '<p style="font-size:.85rem;color:#4b5563;">Zusammengefasst aus den OpenStreetMap-Angaben entlang der Strecke; kurze Wechsel unter rund 300 m sind dem vorherigen Abschnitt zugeschlagen.</p>')


ANZEIGE_KM = {}  # rid -> Länge wie auf der Tourenkarte; leer = aus den Metern gerundet
def aehnliche(rid, alle, basis, n=3):
    """alle: [(rid, name, laenge_m, hm, url)]"""
    cur = next((x for x in alle if x[0] == rid), None)
    if not cur: return ''
    rest = sorted((x for x in alle if x[0] != rid), key=lambda x: abs(x[2] - cur[2]) / 1000 + abs(x[3] - cur[3]) / 100)[:n]
    if not rest: return ''
    return (H2('aehnlich', '➡️ Ähnliche Touren')
            + '<ul style="line-height:1.8;">' + ''.join(f'<li><a href="{u}">{nm}</a> – {ANZEIGE_KM.get(r) or _km(l)} km, {_t(h)} Hm</li>' for r, nm, l, h, u in rest)
            + f'</ul><p><a href="{basis}">Alle Touren im Überblick →</a></p>')
