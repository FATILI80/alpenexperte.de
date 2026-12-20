"""Nachtrag: Lage von vier Hütten aus OpenStreetMap (Overpass), Höhe aus Copernicus GLO-30."""
import json, math, os, time, urllib.request, urllib.parse
import numpy as np, rasterio
UA = {'User-Agent': 'alpenexperte.de Huettenrichtung (Kontakt: siehe Impressum alpenexperte.de)'}
LAT0, LON0, R = 47.6705, 11.8544, 6371000.0
Q = '[out:json][timeout:120];(nwr["name"~"Walleralm|Wendelstein.?[Aa]lm|Wendelsteiner Alm|Riederstein|Galaun|Schwaiger.?[Aa]lm"](47.55,11.65,47.80,12.15););out center tags;'
el = None
for ep in ['https://overpass.private.coffee/api/interpreter', 'https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter']:
    try:
        with urllib.request.urlopen(urllib.request.Request(ep, data=urllib.parse.urlencode({'data': Q}).encode(), headers=UA), timeout=200) as r:
            el = json.loads(r.read())['elements']; print('Overpass', ep); break
    except Exception as e: print('fehlgeschlagen', ep, e)
nm = 'Copernicus_DSM_COG_10_N47_00_E011_00_DEM'; nm2 = 'Copernicus_DSM_COG_10_N47_00_E012_00_DEM'
T = {}
for lo, n in [(11, nm), (12, nm2)]:
    with rasterio.open(f'https://copernicus-dem-30m.s3.amazonaws.com/{n}/{n}.tif') as ds: T[lo] = (ds.read(1), ds.transform)
def hoehe(la, lo):
    a, tr = T[int(lo)]; c, r = ~tr * (lo, la); return float(a[int(r), int(c)])
out = []
for e in el or []:
    t = e.get('tags', {}); la = e.get('lat') or e['center']['lat']; lo = e.get('lon') or e['center']['lon']
    p1, p2 = math.radians(LAT0), math.radians(la); dl = math.radians(lo - LON0)
    d = 2*R*math.asin(math.sqrt(math.sin((p2-p1)/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
    az = (math.degrees(math.atan2(math.sin(dl)*math.cos(p2), math.cos(p1)*math.sin(p2) - math.sin(p1)*math.cos(p2)*math.cos(dl))) + 360) % 360
    out.append(dict(name=t.get('name'), typ=f"{e['type']}/{e['id']}", art=t.get('tourism') or t.get('amenity') or t.get('natural') or t.get('place') or t.get('building'), ele=t.get('ele'), lat=round(la, 5), lon=round(lo, 5), az=round(az, 1), d=round(d/1000, 2), hg=round(hoehe(la, lo))))
os.makedirs('panorama', exist_ok=True); json.dump(out, open('panorama/huetten2.json', 'w'), ensure_ascii=False, indent=1); print(len(out))
