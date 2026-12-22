#!/usr/bin/env python3
"""Eis auf dem Spitzingsee aus Sentinel-2 (Szenenklassifikation SCL, 20 m).
Je wolkenfreier Aufnahme: Anteil der Seepixel mit Klasse 11 (Schnee/Eis) und Klasse 6 (Wasser).
Gültig nur, wenn mindestens 70 % der Seepixel klar als Eis/Schnee oder Wasser erkannt sind (keine Wolke, kein Schatten).
Daten: Copernicus Sentinel-2 L2A über Earth Search (Element 84), ohne Konto. See-Umriss: OpenStreetMap.
Aufruf: python3 seeeis.py <ordner>  -> seeeis.csv (alle Aufnahmen), see.json (Umriss)"""
import csv, datetime as dt, json, os, sys, urllib.parse, urllib.request
import numpy as np
import rasterio
from rasterio.warp import transform as wtrans
from matplotlib.path import Path

ORD = sys.argv[1] if len(sys.argv) > 1 else '.'
ES = 'https://earth-search.aws.element84.com/v1/search'


def holj(u, data=None, ct='application/json'):
    rq = urllib.request.Request(u, data=(json.dumps(data).encode() if isinstance(data, dict) else data),
                                headers={'Content-Type': ct, 'User-Agent': 'alpenexperte-seeeis'})
    return json.load(urllib.request.urlopen(rq, timeout=120))


def see():
    p = os.path.join(ORD, 'see.json')
    if os.path.exists(p):
        return json.load(open(p))
    q = '[out:json][timeout:60];(way["natural"="water"]["name"="Spitzingsee"](47.65,11.87,47.68,11.90);relation["natural"="water"]["name"="Spitzingsee"](47.65,11.87,47.68,11.90););out geom;'
    import time
    d = None
    for versuch, srv in enumerate(['https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter', 'https://overpass-api.de/api/interpreter']):
        try:
            d = holj(srv, ('data=' + urllib.parse.quote(q)).encode(), 'application/x-www-form-urlencoded'); break
        except Exception as e:
            print('Overpass', srv, e, flush=True); time.sleep(20)
    if d is None:
        sys.exit('Overpass nicht erreichbar')
    ringe = []
    for e in d['elements']:
        if e['type'] == 'way':
            ringe.append([(g['lon'], g['lat']) for g in e['geometry']])
        else:
            for m in e.get('members', []):
                if m.get('role') == 'outer' and m.get('geometry'):
                    ringe.append([(g['lon'], g['lat']) for g in m['geometry']])
    if not ringe:
        sys.exit('See-Umriss nicht gefunden')
    json.dump({'ringe': ringe}, open(p, 'w'))
    return {'ringe': ringe}


def szenen(von, bis):
    out, body = [], {'collections': ['sentinel-2-l2a'], 'intersects': {'type': 'Point', 'coordinates': [11.887, 47.664]},
                     'datetime': f'{von}T00:00:00Z/{bis}T23:59:59Z', 'query': {'eo:cloud_cover': {'lt': 80}}, 'limit': 100}
    url = ES
    while True:
        d = holj(url, body)
        out += d['features']
        nx = [l for l in d.get('links', []) if l.get('rel') == 'next']
        if not nx:
            break
        url = nx[0]['href']; body = nx[0].get('body', body)
    return out


def auswerten(href, ringe, cache):
    with rasterio.open(href) as ds:
        key = (str(ds.crs), ds.transform.a, ds.transform.c, ds.transform.f)
        if key not in cache:
            lon = np.concatenate([np.array(r)[:, 0] for r in ringe]); lat = np.concatenate([np.array(r)[:, 1] for r in ringe])
            xs, ys = wtrans('EPSG:4326', ds.crs, lon, lat)
            inv = ~ds.transform
            c, r = inv * (np.array(xs), np.array(ys))
            c0, c1, r0, r1 = int(c.min()) - 2, int(c.max()) + 3, int(r.min()) - 2, int(r.max()) + 3
            # Pixelmittelpunkte im See
            cc, rr = np.meshgrid(np.arange(c0, c1) + .5, np.arange(r0, r1) + .5)
            X, Y = ds.transform * (cc.ravel(), rr.ravel())
            lo, la = wtrans(ds.crs, 'EPSG:4326', list(X), list(Y))
            P = np.c_[lo, la]
            m = np.zeros(len(P), bool)
            for ring in ringe:
                m |= Path(ring).contains_points(P)
            cache[key] = (c0, c1, r0, r1, m.reshape(cc.shape))
        c0, c1, r0, r1, m = cache[key]
        a = ds.read(1, window=((r0, r1), (c0, c1)))
    v = a[m]
    n = v.size
    eis = int((v == 11).sum()); wasser = int((v == 6).sum())
    return n, eis, wasser


def main():
    os.makedirs(ORD, exist_ok=True)
    ringe = see()['ringe']
    datei = os.path.join(ORD, 'seeeis.csv')
    da = set()
    if os.path.exists(datei):
        da = {r['datum'] for r in csv.DictReader(open(datei, encoding='utf-8'))}
    heute = dt.date.today()
    neu, cache = [], {}
    for jahr in range(2017, heute.year + 1):
        von = f'{jahr - 1}-11-01' if jahr > 2017 else '2016-11-01'
        bis = min(f'{jahr}-04-30', heute.isoformat())
        if von > heute.isoformat():
            continue
        tage = {}
        for f in szenen(von, bis):
            d = f['properties']['datetime'][:10]
            if d in da or d in tage:
                continue
            tage[d] = f
        for d, f in sorted(tage.items()):
            try:
                n, eis, wasser = auswerten(f['assets']['scl']['href'], ringe, cache)
            except Exception as e:
                print('übersprungen', d, e, flush=True)
                continue
            klar = (eis + wasser) / n if n else 0
            zeile = {'datum': d, 'seepixel': n, 'eis_schnee': eis, 'wasser': wasser, 'klar_prozent': round(100 * klar),
                     'eis_prozent': round(100 * eis / (eis + wasser)) if eis + wasser else '', 'gueltig': int(klar >= 0.7)}
            neu.append(zeile)
        print(jahr, 'fertig, Aufnahmen bisher', len(neu), flush=True)
    if neu:
        alt = list(csv.DictReader(open(datei, encoding='utf-8'))) if os.path.exists(datei) else []
        alle = sorted(alt + neu, key=lambda r: r['datum'])
        with open(datei, 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=['datum', 'seepixel', 'eis_schnee', 'wasser', 'klar_prozent', 'eis_prozent', 'gueltig'])
            w.writeheader(); w.writerows(alle)
    print('Neue Aufnahmen:', len(neu))


if __name__ == '__main__':
    main()
