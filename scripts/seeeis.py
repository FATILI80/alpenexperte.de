#!/usr/bin/env python3
"""Eis auf dem Spitzingsee aus Sentinel-2 (Szenenklassifikation SCL, 20 m).
Je wolkenfreier Aufnahme: Anteil der Seepixel mit Klasse 11 (Schnee/Eis) und Klasse 6 (Wasser).
Gültig nur, wenn mindestens 70 % der Seepixel klar als Eis/Schnee oder Wasser erkannt sind (keine Wolke, kein Schatten).
Daten: Copernicus Sentinel-2 L2A über Earth Search (Element 84), ohne Konto. See-Umriss: aus klaren Sommerbildern (Wasser in mind. 80 % der Bilder).
Aufruf: python3 seeeis.py <ordner>  -> seeeis.csv (alle Aufnahmen), see.json (Umriss)"""
import csv, datetime as dt, json, os, sys, urllib.parse, urllib.request
import numpy as np
import rasterio
from rasterio.warp import transform as wtrans

ORD = sys.argv[1] if len(sys.argv) > 1 else '.'
ES = 'https://earth-search.aws.element84.com/v1/search'


def holj(u, data=None, ct='application/json'):
    rq = urllib.request.Request(u, data=(json.dumps(data).encode() if isinstance(data, dict) else data),
                                headers={'Content-Type': ct, 'User-Agent': 'alpenexperte-seeeis'})
    return json.load(urllib.request.urlopen(rq, timeout=120))


KASTEN = (47.655, 11.874, 47.673, 11.897)   # S, W, N, O um den Spitzingsee


def see():
    """Seemaske aus Sommeraufnahmen: Pixel, die in mindestens 80 % der klaren Sommerbilder als Wasser (SCL 6) gelten.
    Ohne externe Kartendienste; gespeichert als Fenster der Kachel 32TQT."""
    p = os.path.join(ORD, 'see.json')
    if os.path.exists(p):
        return json.load(open(p))
    sz = [f for f in szenen('2025-06-15', '2025-09-15') if '32TQT' in f['id'] and f['properties'].get('eo:cloud_cover', 100) < 15]
    stapel, fenster = [], None
    for f in sz:
        with rasterio.open(f['assets']['scl']['href']) as ds:
            if fenster is None:
                xs, ys = wtrans('EPSG:4326', ds.crs, [KASTEN[1], KASTEN[3]], [KASTEN[0], KASTEN[2]])
                inv = ~ds.transform
                c0, r1 = inv * (xs[0], ys[0]); c1, r0 = inv * (xs[1], ys[1])
                fenster = [int(r0), int(r1) + 1, int(c0), int(c1) + 1, str(ds.crs), list(ds.transform)[:6]]
            stapel.append(ds.read(1, window=((fenster[0], fenster[1]), (fenster[2], fenster[3]))))
    if len(stapel) < 4:
        sys.exit('zu wenig Sommerbilder für die Seemaske')
    S = np.stack(stapel)
    wasser = (S == 6).mean(axis=0) >= 0.8
    # nur die größte zusammenhängende Wasserfläche (der See)
    from scipy import ndimage
    lab, n = ndimage.label(wasser)
    if n == 0:
        sys.exit('kein Wasser gefunden')
    groesste = np.argmax(ndimage.sum(wasser, lab, range(1, n + 1))) + 1
    maske = (lab == groesste)
    g = {'fenster': fenster, 'maske': maske.astype(int).tolist(), 'pixel': int(maske.sum()), 'sommerbilder': len(stapel)}
    json.dump(g, open(p, 'w'))
    print('Seemaske:', g['pixel'], 'Pixel (20 m) aus', len(stapel), 'Sommerbildern', flush=True)
    return g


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


def auswerten(href, g):
    r0, r1, c0, c1 = g['fenster'][:4]
    with rasterio.open(href) as ds:
        a = ds.read(1, window=((r0, r1), (c0, c1)))
    v = a[np.array(g['maske'], bool)]
    n = v.size
    return n, int((v == 11).sum()), int((v == 6).sum())


def main():
    os.makedirs(ORD, exist_ok=True)
    g = see()
    datei = os.path.join(ORD, 'seeeis.csv')
    da = set()
    if os.path.exists(datei):
        da = {r['datum'] for r in csv.DictReader(open(datei, encoding='utf-8'))}
    heute = dt.date.today()
    neu = []
    for jahr in range(2017, heute.year + (2 if heute.month >= 11 else 1)):
        von = f'{jahr - 1}-11-01' if jahr > 2017 else '2016-11-01'
        bis = min(f'{jahr}-04-30', heute.isoformat())
        if von > heute.isoformat():
            continue
        tage = {}
        for f in szenen(von, bis):
            d = f['properties']['datetime'][:10]
            if '32TQT' not in f['id'] or d in da or d in tage:
                continue
            tage[d] = f
        for d, f in sorted(tage.items()):
            try:
                n, eis, wasser = auswerten(f['assets']['scl']['href'], g)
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
