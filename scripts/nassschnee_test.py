#!/usr/bin/env python3
"""Machbarkeitstest: Sentinel-1 GRD (Planetary Computer) ohne Konto lesbar? Fenster um die Obere Firstalm."""
import json, urllib.request
STAC = 'https://planetarycomputer.microsoft.com/api/stac/v1/search'
def get(u, data=None):
    rq = urllib.request.Request(u, data=json.dumps(data).encode() if data else None, headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(rq, timeout=60))
r = get(STAC, {'collections': ['sentinel-1-grd'], 'intersects': {'type': 'Point', 'coordinates': [11.854, 47.670]},
               'datetime': '2026-11-01T00:00:00Z/2026-12-21T23:59:59Z', 'limit': 50})
it = r['features']
print('Szenen:', len(it))
for f in it[:12]:
    p = f['properties']
    print(f['id'], p.get('sat:relative_orbit'), p.get('sat:orbit_state'), p.get('platform'))
tok = get('https://planetarycomputer.microsoft.com/api/sas/v1/token/sentinel-1-grd')
print('Token:', 'ok' if tok.get('token') else tok)
import rasterio, numpy as np
from rasterio.transform import from_gcps
f = it[0]; href = f['assets']['vv']['href'] + '?' + tok['token']
with rasterio.open(href) as ds:
    gcps, crs = ds.gcps
    print('Groesse', ds.width, ds.height, 'GCPs', len(gcps), crs)
    inv = ~from_gcps(gcps)
    c, rr = inv * (11.854, 47.670)
    c, rr = int(c), int(rr)
    print('Pixel Firstalm', c, rr)
    w = ds.read(1, window=((rr - 50, rr + 50), (c - 50, c + 50)))
    print('Fenster', w.shape, 'Mittel DN', float(np.mean(w)), 'min', int(w.min()), 'max', int(w.max()))
