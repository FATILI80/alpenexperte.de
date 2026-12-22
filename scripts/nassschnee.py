#!/usr/bin/env python3
"""Nasser Schnee vom Radar (Sentinel-1, C-Band) an den offenen Hängen rund um die Obere Firstalm.

Physik: Flüssiges Wasser im Schnee schluckt das Radarsignal; die Rückstreuung fällt gegenüber einer Vergleichsaufnahme
derselben Bahn deutlich ab. Verfahren nach Nagler & Rott (2000) bzw. Nagler u. a. (2016): Verhältnis aktuelle Aufnahme /
Referenz in dB, nass, wenn das Verhältnis unter der Schwelle liegt (VV: -3 dB; zusätzlich VH protokolliert).
Referenz je Bahn: Median der schneefreien Aufnahmen vom 1.8. bis 10.10. des Jahres.

Daten: Sentinel-1 GRD (Copernicus, ESA), über den Microsoft Planetary Computer (STAC + SAS-Token ohne Konto).
Gebiet: Raster alle 40 m im Kasten um die Alm, nur Punkte außerhalb von OSM-Waldflächen (Radar sieht im Wald keinen Schnee).
Geometrie: je Szene eine lokale Affin-Anpassung aus den 16 nächsten GCPs (GRD ist nicht orthorektifiziert); da Referenz und
Aufnahme dieselbe Bahn haben, heben sich Gelände-Effekte im Verhältnis weitgehend auf.
Aufruf: python3 nassschnee.py <ordner>   (schreibt nassschnee.csv, referenz-<bahn>-<pol>.npy, gebiet.json)"""
import csv, datetime as dt, json, os, sys, urllib.request, urllib.parse
import numpy as np
import rasterio
from rasterio.transform import from_gcps
from rasterio.control import GroundControlPoint

ORD = sys.argv[1] if len(sys.argv) > 1 else '.'
BOX = (47.652, 11.825, 47.688, 11.905)          # S, W, N, O
STAC = 'https://planetarycomputer.microsoft.com/api/stac/v1/search'
SCHWELLE_VV = -3.0


def holj(u, data=None, ct='application/json'):
    rq = urllib.request.Request(u, data=(json.dumps(data).encode() if isinstance(data, dict) else data),
                                headers={'Content-Type': ct, 'User-Agent': 'alpenexperte-nassschnee'})
    return json.load(urllib.request.urlopen(rq, timeout=120))


def gebiet():
    p = os.path.join(ORD, 'gebiet.json')
    if os.path.exists(p):
        return json.load(open(p))
    s, w, n, o = BOX
    q = f'[out:json][timeout:60];(way["landuse"="forest"]({s},{w},{n},{o});way["natural"="wood"]({s},{w},{n},{o});relation["landuse"="forest"]({s},{w},{n},{o});relation["natural"="wood"]({s},{w},{n},{o}););out geom;'
    d = holj('https://overpass-api.de/api/interpreter', ('data=' + urllib.parse.quote(q)).encode(), 'application/x-www-form-urlencoded')
    ringe = []
    for e in d['elements']:
        if e['type'] == 'way' and e.get('geometry'):
            ringe.append(('o', [(g['lon'], g['lat']) for g in e['geometry']]))
        elif e['type'] == 'relation':
            for m in e.get('members', []):
                if m.get('geometry') and len(m['geometry']) > 2:
                    ringe.append(('i' if m.get('role') == 'inner' else 'o', [(g['lon'], g['lat']) for g in m['geometry']]))
    from matplotlib.path import Path
    dlat = 40 / 111320.0
    dlon = 40 / (111320.0 * np.cos(np.radians((s + n) / 2)))
    lats = np.arange(s, n, dlat); lons = np.arange(w, o, dlon)
    LO, LA = np.meshgrid(lons, lats); P = np.c_[LO.ravel(), LA.ravel()]
    wald = np.zeros(len(P), bool)
    for art, r in ringe:
        if art == 'o':
            wald |= Path(r).contains_points(P)
    for art, r in ringe:
        if art == 'i':
            wald &= ~Path(r).contains_points(P)
    frei = P[~wald]
    g = {'punkte': frei.round(6).tolist(), 'alle': int(len(P)), 'wald': int(wald.sum()), 'box': BOX}
    json.dump(g, open(p, 'w'))
    print('Gebiet:', len(frei), 'offene Punkte von', len(P), flush=True)
    return g


def szenen(von, bis):
    out, url, body = [], STAC, {'collections': ['sentinel-1-grd'], 'bbox': [BOX[1], BOX[0], BOX[3], BOX[2]],
                                  'datetime': f'{von}T00:00:00Z/{bis}T23:59:59Z', 'limit': 200}
    d = holj(url, body)
    out += d['features']
    return sorted(out, key=lambda f: f['properties']['datetime'])


TOKEN = {}


def token():
    if 't' not in TOKEN:
        TOKEN['t'] = holj('https://planetarycomputer.microsoft.com/api/sas/v1/token/sentinel-1-grd')['token']
    return TOKEN['t']


def proben(href, pts):
    """DN² (Leistung) gemittelt über 3x3 Pixel an jedem Punkt; NaN wo ungültig."""
    with rasterio.open(href + '?' + token()) as ds:
        gcps, _ = ds.gcps
        lo0, la0 = pts[:, 0].mean(), pts[:, 1].mean()
        nah = sorted(gcps, key=lambda g: (g.x - lo0) ** 2 + (g.y - la0) ** 2)[:16]
        inv = ~from_gcps(nah)
        cols, rows = inv * (pts[:, 0], pts[:, 1])
        cols, rows = np.asarray(cols), np.asarray(rows)
        c0, c1 = int(np.floor(cols.min())) - 3, int(np.ceil(cols.max())) + 3
        r0, r1 = int(np.floor(rows.min())) - 3, int(np.ceil(rows.max())) + 3
        if c0 < 0 or r0 < 0 or c1 > ds.width or r1 > ds.height:
            return None
        a = ds.read(1, window=((r0, r1), (c0, c1))).astype('float64')
    a[a <= 0] = np.nan
    a = a ** 2
    ci = np.round(cols - c0).astype(int); ri = np.round(rows - r0).astype(int)
    acc = np.zeros(len(pts)); n = np.zeros(len(pts))
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            v = a[ri + dr, ci + dc]; ok = ~np.isnan(v)
            acc[ok] += v[ok]; n[ok] += 1
    with np.errstate(invalid='ignore'):
        return np.where(n >= 5, acc / n, np.nan)


def referenz(bahn, pol, pts, jahr):
    p = os.path.join(ORD, f'referenz-{bahn}-{pol}.npy')
    if os.path.exists(p):
        return np.load(p)
    sz = [f for f in szenen(f'{jahr}-08-01', f'{jahr}-10-10') if f['properties'].get('sat:relative_orbit') == bahn]
    st = []
    for f in sz:
        try:
            v = proben(f['assets'][pol]['href'], pts)
            if v is not None:
                st.append(v)
        except Exception as e:
            print('  Referenz-Szene übersprungen', f['id'], e, flush=True)
    if len(st) < 3:
        print('  zu wenig Referenzszenen für Bahn', bahn, pol, len(st), flush=True)
        return None
    r = np.nanmedian(np.vstack(st), axis=0)
    np.save(p, r)
    print('  Referenz Bahn', bahn, pol, 'aus', len(st), 'Szenen', flush=True)
    return r


def main():
    os.makedirs(ORD, exist_ok=True)
    g = gebiet()
    pts = np.array(g['punkte'])
    datei = os.path.join(ORD, 'nassschnee.csv')
    felder = ['zeit_utc', 'satellit', 'bahn', 'richtung', 'punkte_gueltig', 'anteil_nass_vv_prozent', 'median_vv_db', 'median_vh_db', 'szene']
    da, zeiten = set(), set()
    if os.path.exists(datei):
        for r in csv.DictReader(open(datei, encoding='utf-8')):
            da.add(r['szene']); zeiten.add((r['zeit_utc'], str(r['bahn'])))
    heute = dt.date.today()
    jahr_ref = heute.year if heute.month >= 11 else heute.year - 1
    neu = []
    for f in szenen(f'{jahr_ref}-11-01', heute.isoformat()):
        if f['id'] in da:
            continue
        pr = f['properties']; bahn = pr.get('sat:relative_orbit')
        if (pr['datetime'][:16], str(bahn)) in zeiten:  # dieselbe Aufnahme in zwei Kacheln
            continue
        zeiten.add((pr['datetime'][:16], str(bahn)))
        try:
            rv = referenz(bahn, 'vv', pts, jahr_ref); rh = referenz(bahn, 'vh', pts, jahr_ref)
            if rv is None or rh is None:
                continue
            vv = proben(f['assets']['vv']['href'], pts); vh = proben(f['assets']['vh']['href'], pts)
            if vv is None or vh is None:
                continue
        except Exception as e:
            print('Szene übersprungen', f['id'], e, flush=True)
            continue
        with np.errstate(divide='ignore', invalid='ignore'):
            dvv = 10 * np.log10(vv / rv); dvh = 10 * np.log10(vh / rh)
        # Radarschatten/Überlagerung grob ausschließen: sehr schwache oder sehr starke Referenz
        lo, hi = np.nanpercentile(rv, [5, 95])
        ok = np.isfinite(dvv) & np.isfinite(dvh) & (rv > lo) & (rv < hi)
        if ok.sum() < 200:
            continue
        zeile = {'zeit_utc': pr['datetime'][:16], 'satellit': pr.get('platform', ''), 'bahn': bahn,
                 'richtung': pr.get('sat:orbit_state', ''), 'punkte_gueltig': int(ok.sum()),
                 'anteil_nass_vv_prozent': round(100 * float((dvv[ok] < SCHWELLE_VV).mean()), 1),
                 'median_vv_db': round(float(np.median(dvv[ok])), 2), 'median_vh_db': round(float(np.median(dvh[ok])), 2), 'szene': f['id']}
        neu.append(zeile)
        print(zeile, flush=True)
    if neu:
        neu_datei = not os.path.exists(datei)
        with open(datei, 'a', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=felder)
            if neu_datei:
                w.writeheader()
            w.writerows(sorted(neu, key=lambda r: r['zeit_utc']))
    print('Neue Aufnahmen:', len(neu))


if __name__ == '__main__':
    main()
