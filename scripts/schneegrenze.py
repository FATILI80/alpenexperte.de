#!/usr/bin/env python3
"""Schneegrenze rund um die Obere Firstalm aus Sentinel-2 (Szenenklassifikation SCL, 20 m) und dem Copernicus-Höhenmodell (GLO-30).

Gebiet: Brecherspitz, Bodenschneid, Rotwand, Spitzingsee (Kasten unten).
Je Aufnahme und je 50-m-Höhenstufe: Anteil der klar gesehenen Pixel, die als Schnee (SCL 11) erkannt sind.
Schneegrenze = unterste Höhenstufe, ab der alle höheren Stufen mindestens 50 % Schnee zeigen.

Wald verdeckt Schnee (der Satellit sieht die Baumkronen). Deshalb zählen nur „offene“ Pixel:
solche, die in mindestens 30 % der klaren Hochwinter-Aufnahmen (Jan./Feb.) als Schnee erkannt wurden – Wiesen, Almen, Pisten, Fels.
Gültig ist eine Aufnahme nur, wenn mindestens 60 % dieser offenen Pixel klar zu sehen sind (keine Wolke, kein Schatten).

Daten: Copernicus Sentinel-2 L2A über Earth Search (Element 84), Copernicus DEM GLO-30 (AWS Open Data), beide ohne Konto.
Aufruf: python3 schneegrenze.py <ordner>  -> schneegrenze.csv, gebiet.json
"""
import csv, datetime as dt, json, os, sys, urllib.request
import numpy as np
import rasterio
from rasterio.warp import transform as wtrans, reproject, Resampling

ORD = sys.argv[1] if len(sys.argv) > 1 else '.'
ES = 'https://earth-search.aws.element84.com/v1/search'
DEM = 'https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N47_00_E011_00_DEM/Copernicus_DSM_COG_10_N47_00_E011_00_DEM.tif'
KASTEN = (47.630, 11.820, 47.690, 11.960)   # S, W, N, O
KACHEL = '32TQT'
STUFE = 50


def holj(u, data=None):
    rq = urllib.request.Request(u, data=(json.dumps(data).encode() if data else None),
                                headers={'Content-Type': 'application/json', 'User-Agent': 'alpenexperte-schneegrenze'})
    return json.load(urllib.request.urlopen(rq, timeout=120))


def szenen(von, bis):
    out, body = [], {'collections': ['sentinel-2-l2a'], 'bbox': [KASTEN[1], KASTEN[0], KASTEN[3], KASTEN[2]],
                     'datetime': f'{von}T00:00:00Z/{bis}T23:59:59Z', 'query': {'eo:cloud_cover': {'lt': 70}}, 'limit': 100}
    url = ES
    while True:
        d = holj(url, body)
        out += d['features']
        nx = [l for l in d.get('links', []) if l.get('rel') == 'next']
        if not nx:
            break
        url = nx[0]['href']; body = nx[0].get('body', body)
    return [f for f in out if KACHEL in f['id']]


def fenster_von(ds):
    xs, ys = wtrans('EPSG:4326', ds.crs, [KASTEN[1], KASTEN[3]], [KASTEN[0], KASTEN[2]])
    inv = ~ds.transform
    c0, r1 = inv * (xs[0], ys[0]); c1, r0 = inv * (xs[1], ys[1])
    return int(r0), int(r1) + 1, int(c0), int(c1) + 1


def lies(href, fe):
    with rasterio.open(href) as ds:
        return ds.read(1, window=((fe[0], fe[1]), (fe[2], fe[3])))


def gebiet():
    """Fenster in der Kachel, Höhen je Pixel (aus GLO-30 auf das 20-m-Raster) und Maske der offenen Flächen."""
    p = os.path.join(ORD, 'gebiet.json')
    if os.path.exists(p):
        g = json.load(open(p))
        g['hoehe'] = np.array(g['hoehe'], dtype=np.float32); g['offen'] = np.array(g['offen'], bool)
        return g
    hw = []
    for jahr in (2021, 2022, 2023, 2024, 2025):
        hw += [f for f in szenen(f'{jahr}-01-05', f'{jahr}-02-28') if f['properties'].get('eo:cloud_cover', 100) < 20]
    if len(hw) < 6:
        sys.exit('zu wenig klare Hochwinter-Aufnahmen')
    fe, ziel_t, ziel_crs, stapel = None, None, None, []
    for f in hw:
        href = f['assets']['scl']['href']
        with rasterio.open(href) as ds:
            if fe is None:
                fe = fenster_von(ds)
                ziel_crs = ds.crs
                ziel_t = ds.window_transform(((fe[0], fe[1]), (fe[2], fe[3])))
        stapel.append(lies(href, fe))
    S = np.stack(stapel)
    klar = np.isin(S, (4, 5, 6, 11))
    schnee = (S == 11)
    anteil = schnee.sum(0) / np.maximum(klar.sum(0), 1)
    offen = (anteil >= 0.3) & (klar.sum(0) >= 4)
    hoehe = np.zeros(S.shape[1:], dtype=np.float32)
    with rasterio.open(DEM) as dem:
        reproject(rasterio.band(dem, 1), hoehe, dst_transform=ziel_t, dst_crs=ziel_crs, resampling=Resampling.bilinear)
    g = {'fenster': list(fe), 'hoehe': hoehe.round(0).tolist(), 'offen': offen.astype(int).tolist(),
         'offene_pixel': int(offen.sum()), 'hochwinterbilder': len(hw)}
    json.dump(g, open(p, 'w'))
    print('Gebiet:', g['offene_pixel'], 'offene Pixel aus', len(hw), 'Hochwinterbildern; Höhe',
          int(hoehe[offen].min()), '–', int(hoehe[offen].max()), 'm', flush=True)
    g['hoehe'] = hoehe; g['offen'] = offen
    return g


def auswerten(a, g):
    off, h = g['offen'], g['hoehe']
    klar = np.isin(a, (4, 5, 6, 11)) & off
    anteil_klar = klar.sum() / off.sum()
    stufen = {}
    for u in range(int(h[off].min() // STUFE * STUFE), int(h[off].max()) + 1, STUFE):
        m = klar & (h >= u) & (h < u + STUFE)
        if m.sum() >= 30:
            stufen[u] = float((a[m] == 11).mean())
    grenze = ''
    hs = sorted(stufen)
    if hs:
        if all(stufen[u] >= 0.5 for u in hs):
            grenze = f'<{hs[0]}'   # alles verschneit bis in die unterste Stufe
        elif stufen[hs[-1]] < 0.5:
            grenze = f'>{hs[-1] + STUFE}'   # selbst ganz oben kaum Schnee
        else:
            for u in reversed(hs):
                if stufen[u] < 0.5:
                    grenze = str(u + STUFE); break
    return anteil_klar, grenze, stufen


def main():
    os.makedirs(ORD, exist_ok=True)
    g = gebiet()
    datei = os.path.join(ORD, 'schneegrenze.csv')
    da = set()
    if os.path.exists(datei):
        da = {r['datum'] for r in csv.DictReader(open(datei, encoding='utf-8'))}
    heute = dt.date.today()
    neu = []
    for start in range(2017, heute.year + 1):
        von, bis = f'{start}-10-01', min(f'{start + 1}-06-30', heute.isoformat())
        if von > heute.isoformat():
            continue
        tage = {}
        for f in szenen(von, bis):
            d = f['properties']['datetime'][:10]
            if d not in da and d not in tage:
                tage[d] = f
        for d, f in sorted(tage.items()):
            try:
                a = lies(f['assets']['scl']['href'], g['fenster'])
            except Exception as e:
                print('übersprungen', d, e, flush=True); continue
            klar, grenze, stufen = auswerten(a, g)
            neu.append({'datum': d, 'klar_prozent': round(100 * klar), 'gueltig': int(klar >= 0.6), 'schneegrenze_m': grenze,
                        'stufen': ' '.join(f'{u}:{round(100 * v)}' for u, v in sorted(stufen.items()))})
        print('Winter', start, 'fertig, Aufnahmen bisher', len(neu), flush=True)
    if neu:
        alt = list(csv.DictReader(open(datei, encoding='utf-8'))) if os.path.exists(datei) else []
        alle = sorted(alt + neu, key=lambda r: r['datum'])
        with open(datei, 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=['datum', 'klar_prozent', 'gueltig', 'schneegrenze_m', 'stufen'])
            w.writeheader(); w.writerows(alle)
    print('Neue Aufnahmen:', len(neu))


if __name__ == '__main__':
    main()
