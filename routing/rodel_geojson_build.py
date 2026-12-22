#!/usr/bin/env python3
"""Rodelbahnen für die 3D-Ansicht: die OSM-Wegstücke aus content/winter/gpx/rodel-*.gpx zu EINER Linie verketten.
Ausgabe: content/winter/geojson/rodel-<name>.geojson (ohne Höhen – die holt sich die 3D-Ansicht aus dem Geländemodell
und dreht die Linie so, dass sie bergab läuft). Stücke, die nicht anschließen (Abzweige), werden weggelassen und gemeldet."""
import glob, json, math, os, re

def hav(a, b):
    R = 6371000; p1, p2 = math.radians(a[1]), math.radians(b[1])
    return 2 * R * math.asin(math.sqrt(math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(b[0] - a[0]) / 2) ** 2))

MAXLUECKE = 40  # m

def kette(segs):
    segs = [s for s in segs if len(s) > 1]
    segs.sort(key=lambda s: -sum(hav(s[i], s[i + 1]) for i in range(len(s) - 1)))
    linie, rest = list(segs[0]), segs[1:]
    while True:
        best = None
        for i, s in enumerate(rest):
            for ende in ('kopf', 'fuss'):
                for rev in (False, True):
                    t = s[::-1] if rev else s
                    d = hav(linie[-1], t[0]) if ende == 'fuss' else hav(t[-1], linie[0])
                    if d <= MAXLUECKE and (best is None or d < best[0]): best = (d, i, ende, t)
        if not best: break
        d, i, ende, t = best
        linie = linie + t[1:] if ende == 'fuss' else t[:-1] + linie
        rest.pop(i)
    return linie, rest

for f in sorted(glob.glob('content/winter/gpx/rodel-*.gpx')):
    s = open(f, encoding='utf-8').read()
    segs = [[(float(b), float(a)) for a, b in re.findall(r'lat="([-\d.]+)" lon="([-\d.]+)"', g)] for g in re.findall(r'<trkseg>(.*?)</trkseg>', s, re.S)]
    linie, rest = kette(segs)
    L = sum(hav(linie[i], linie[i + 1]) for i in range(len(linie) - 1))
    weg = sum(sum(hav(r[i], r[i + 1]) for i in range(len(r) - 1)) for r in rest)
    name = os.path.basename(f)[:-4]
    gj = {'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'quelle': 'OpenStreetMap (piste:type=sled), verkettet', 'laenge_m': round(L)},
          'geometry': {'type': 'LineString', 'coordinates': [[round(x, 6), round(y, 6)] for x, y in linie]}}]}
    json.dump(gj, open(f'content/winter/geojson/{name}.geojson', 'w'), separators=(',', ':'))
    print(f'{name}: {round(L)} m verkettet, {len(rest)} Stücke / {round(weg)} m weggelassen')
