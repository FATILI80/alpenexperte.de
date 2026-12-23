#!/usr/bin/env python3
"""Oberflächentemperatur von Schliersee und Spitzingsee aus Landsat 8/9 (Collection 2, Level 2, Band ST_B10).

Je wolkenfreier Aufnahme: Median der Oberflächentemperatur über die Seepixel.
Seemaske: Pixel, die in mindestens 80 % der klaren Aufnahmen als Wasser markiert sind (QA_PIXEL Bit 7),
danach um 2 Pixel (60 m) nach innen verkleinert, damit kein Ufer mitgerechnet wird.
Gültig nur, wenn mindestens 70 % der Seepixel klar sind (QA_PIXEL Bit 6 „clear“ oder Bit 7 „water“, keine Wolke/Schatten/Schnee).

Achtung: Das ist die Temperatur der obersten Wasserhaut (Skin), nicht in 1 m Tiefe wie bei Messstationen.
Die Auflösung des Wärmebandes ist 100 m (auf 30 m umgerechnet) – beim kleinen Spitzingsee nur grob.

Daten: USGS Landsat Collection 2 über Microsoft Planetary Computer (anonymes Lesezeichen, kein Konto).
Aufruf: python3 seetemp_landsat.py <ordner>  -> seetemp.csv, seen.json
"""
import csv, datetime as dt, json, os, sys, urllib.request
import numpy as np
import rasterio
from rasterio.warp import transform as wtrans

ORD = sys.argv[1] if len(sys.argv) > 1 else '.'
PC = 'https://planetarycomputer.microsoft.com/api/stac/v1/search'
SAS = 'https://planetarycomputer.microsoft.com/api/sas/v1/token/landsat-c2-l2'
SEEN = {'schliersee': (47.712, 11.848, 47.748, 11.878), 'spitzingsee': (47.655, 11.874, 47.673, 11.897)}  # S, W, N, O
_tok = {'t': None, 'bis': 0}


def holj(u, data=None):
    rq = urllib.request.Request(u, data=(json.dumps(data).encode() if data else None),
                                headers={'Content-Type': 'application/json', 'User-Agent': 'alpenexperte-seetemp'})
    return json.load(urllib.request.urlopen(rq, timeout=120))


def token():
    import time
    if not _tok['t'] or time.time() > _tok['bis']:
        _tok['t'] = holj(SAS)['token']; _tok['bis'] = time.time() + 1800
    return _tok['t']


def signiert(href):
    return href + ('&' if '?' in href else '?') + token()


def szenen(von, bis):
    out, body = [], {'collections': ['landsat-c2-l2'], 'intersects': {'type': 'Point', 'coordinates': [11.86, 47.73]},
                     'datetime': f'{von}T00:00:00Z/{bis}T23:59:59Z',
                     'query': {'eo:cloud_cover': {'lt': 60}, 'platform': {'in': ['landsat-8', 'landsat-9']}}, 'limit': 200}
    url = PC
    while True:
        d = holj(url, body)
        out += d['features']
        nx = [l for l in d.get('links', []) if l.get('rel') == 'next']
        if not nx:
            break
        url = nx[0]['href']; body = nx[0].get('body', body)
    return out


def fenster(ds, k):
    xs, ys = wtrans('EPSG:4326', ds.crs, [k[1], k[3]], [k[0], k[2]])
    inv = ~ds.transform
    c0, r1 = inv * (xs[0], ys[0]); c1, r0 = inv * (xs[1], ys[1])
    return ((int(r0), int(r1) + 1), (int(c0), int(c1) + 1))


def lies(f, band, k):
    with rasterio.open(signiert(f['assets'][band]['href'])) as ds:
        return ds.read(1, window=fenster(ds, k), boundless=True, fill_value=0)


def gruppe(f):
    """Landsat-Pfad/Reihe: Masken gelten nur für dasselbe Raster."""
    return f'{f["properties"].get("landsat:wrs_path")}-{f["properties"].get("landsat:wrs_row")}'


def masken(sz):
    p = os.path.join(ORD, 'seen.json')
    m = json.load(open(p)) if os.path.exists(p) else {}
    from scipy import ndimage
    geaendert = False
    for g in sorted({gruppe(f) for f in sz}):
        for see, k in SEEN.items():
            key = f'{g}/{see}'
            if key in m:
                continue
            klar = [f for f in sz if gruppe(f) == g and f['properties'].get('eo:cloud_cover', 100) < 10
                    and f['properties']['datetime'][5:7] in ('05', '06', '07', '08', '09')][:20]
            if len(klar) < 4:
                continue
            stapel = [lies(f, 'qa_pixel', k) for f in klar]
            S = np.stack(stapel)
            wasser = ((S >> 7) & 1).astype(bool).mean(0) >= 0.8
            lab, n = ndimage.label(wasser)
            if not n:
                continue
            gr = (lab == (np.argmax(ndimage.sum(wasser, lab, range(1, n + 1))) + 1))
            innen = ndimage.binary_erosion(gr, iterations=2)
            if innen.sum() < 4:
                innen = ndimage.binary_erosion(gr, iterations=1)
            m[key] = {'maske': innen.astype(int).tolist(), 'pixel': int(innen.sum())}
            geaendert = True
            print('Maske', key, int(innen.sum()), 'Pixel', flush=True)
    if geaendert:
        json.dump(m, open(p, 'w'))
    return m


def main():
    os.makedirs(ORD, exist_ok=True)
    datei = os.path.join(ORD, 'seetemp.csv')
    da = set()
    if os.path.exists(datei):
        da = {(r['datum'], r['see'], r['satellit']) for r in csv.DictReader(open(datei, encoding='utf-8'))}
    heute = dt.date.today()
    sz = []
    for jahr in range(2013, heute.year + 1):
        sz += szenen(f'{jahr}-01-01', f'{jahr}-12-31')
    print('Aufnahmen gefunden:', len(sz), flush=True)
    m = masken(sz)
    neu = []
    for f in sorted(sz, key=lambda f: f['properties']['datetime']):
        d, sat = f['properties']['datetime'][:10], f['properties']['platform']
        for see, k in SEEN.items():
            key = f'{gruppe(f)}/{see}'
            if key not in m or (d, see, sat) in da:
                continue
            try:
                qa = lies(f, 'qa_pixel', k); st = lies(f, 'lwir11', k)
            except Exception as e:
                print('übersprungen', d, see, e, flush=True); continue
            mk = np.array(m[key]['maske'], bool)
            if qa.shape != mk.shape:
                continue
            q = qa[mk]
            wolke = ((q >> 3) & 1) | ((q >> 4) & 1) | ((q >> 1) & 1) | ((q >> 5) & 1)   # Wolke, Schatten, erweiterte Wolke, Schnee
            ok = (((q >> 6) & 1) | ((q >> 7) & 1)).astype(bool) & ~wolke.astype(bool) & (st[mk] > 0)
            anteil = ok.mean() if q.size else 0
            temp = ''
            if ok.sum():
                temp = round(float(np.median(st[mk][ok] * 0.00341802 + 149.0 - 273.15)), 1)
            neu.append({'datum': d, 'uhrzeit_utc': f['properties']['datetime'][11:16], 'see': see, 'satellit': sat,
                        'klar_prozent': round(100 * anteil), 'gueltig': int(anteil >= 0.7), 'temp_c': temp, 'seepixel': int(mk.sum())})
    if neu:
        alt = list(csv.DictReader(open(datei, encoding='utf-8'))) if os.path.exists(datei) else []
        alle = sorted(alt + neu, key=lambda r: (r['datum'], r['see']))
        with open(datei, 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=['datum', 'uhrzeit_utc', 'see', 'satellit', 'klar_prozent', 'gueltig', 'temp_c', 'seepixel'])
            w.writeheader(); w.writerows(alle)
    print('Neue Werte:', len(neu))


if __name__ == '__main__':
    main()
