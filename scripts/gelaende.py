"""Hangneigung und Exposition entlang der Touren (Copernicus GLO-30) + Lawinen-Mikroregion der Oberen Firstalm (EAWS)."""
import json, math, glob, os, urllib.request
import numpy as np, rasterio
UA = {'User-Agent': 'alpenexperte.de Gelaendeauswertung (Kontakt: siehe Impressum alpenexperte.de)'}
T = {}
for lo in (11, 12):
    n = f'Copernicus_DSM_COG_10_N47_00_E{lo:03d}_00_DEM'
    with rasterio.open(f'https://copernicus-dem-30m.s3.amazonaws.com/{n}/{n}.tif') as ds: T[lo] = (ds.read(1).astype(np.float32), ds.transform)
def zelle(la, lo):
    a, tr = T[int(lo)]; c, r = ~tr * (lo, la); return a, int(r), int(c)
def neigung(la, lo):
    a, r, c = zelle(la, lo)
    if r < 1 or c < 1 or r >= a.shape[0]-1 or c >= a.shape[1]-1: return None, None
    w = a[r-1:r+2, c-1:c+2]
    dy = 6371000*math.radians(1/3600); dx = dy*math.cos(math.radians(la))
    gx = ((w[0,2]+2*w[1,2]+w[2,2])-(w[0,0]+2*w[1,0]+w[2,0]))/(8*dx)
    gy = ((w[2,0]+2*w[2,1]+w[2,2])-(w[0,0]+2*w[0,1]+w[0,2]))/(8*dy)   # Zeilen nach Süden
    s = math.degrees(math.atan(math.hypot(gx, gy)))
    asp = (math.degrees(math.atan2(-gx, gy)) + 360) % 360   # Richtung, in die der Hang abfällt (0 = Nord)
    return s, asp
def dist(a, b):
    p1, p2 = math.radians(a[1]), math.radians(b[1]); dl = math.radians(b[0]-a[0])
    return 2*6371000*math.asin(math.sqrt(math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
out = {}
for f in sorted(glob.glob('data/touren/*.geojson')):
    g = json.load(open(f)); feats = g['features'] if 'features' in g else [g]
    co = []
    for ft in feats:
        geo = ft['geometry']; cs = geo['coordinates'] if geo['type'] == 'LineString' else [p for l in geo['coordinates'] for p in l] if geo['type'] == 'MultiLineString' else []
        co += cs
    if len(co) < 2: continue
    pts, km = [], 0.0
    for i in range(len(co)-1):
        a, b = co[i], co[i+1]; d = dist(a, b); n = max(1, int(d // 20))
        for k in range(n):
            t = k/n; pts.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, km + d*t))
        km += d
    steil, cur, nord, sued, laenge = [], None, 0.0, 0.0, km
    for i, (lo, la, s0) in enumerate(pts):
        s, asp = neigung(la, lo)
        if s is None: continue
        step = (pts[i+1][2]-s0) if i+1 < len(pts) else 0
        if s >= 30:
            if cur and s0 - cur[1] <= 60: cur[1] = s0; cur[2] = max(cur[2], s)
            else:
                if cur: steil.append(cur)
                cur = [s0, s0, s]
        if s >= 10 and (asp >= 315 or asp <= 45): nord += step
        if s >= 10 and 135 <= asp <= 225: sued += step
    if cur: steil.append(cur)
    steil = [[round(a/1000, 2), round(b/1000, 2), round(m)] for a, b, m in steil if b - a >= 20 or m >= 33]
    out[os.path.basename(f).replace('.geojson', '')] = dict(km=round(laenge/1000, 2), steil=steil, steil_m=round(sum((b-a)*1000 for a, b, _ in steil)), nord=round(nord/laenge*100), sued=round(sued/laenge*100))
os.makedirs('gelaende', exist_ok=True); json.dump(out, open('gelaende/touren.json', 'w'), ensure_ascii=False, indent=0)
print('Touren:', len(out))
# EAWS-Mikroregion
pkt = {'Obere Firstalm': (11.8544, 47.6705), 'Rotwand': (11.9283, 47.6497), 'Brecherspitz': (11.8667, 47.6800), 'Wendelstein': (12.0121, 47.7034), 'Wallberg': (11.7959, 47.6563)}
def inpoly(x, y, ring):
    c = False; j = len(ring)-1
    for i in range(len(ring)):
        xi, yi = ring[i][:2]; xj, yj = ring[j][:2]
        if ((yi > y) != (yj > y)) and (x < (xj-xi)*(y-yi)/(yj-yi+1e-15)+xi): c = not c
        j = i
    return c
res = {}
for u in ['https://raw.githubusercontent.com/eaws/eaws-regions/master/public/micro-regions/DE-BY_micro-regions.geojson.json',
          'https://raw.githubusercontent.com/eaws/eaws-regions/main/public/micro-regions/DE-BY_micro-regions.geojson.json',
          'https://regions.avalanches.org/micro-regions/DE-BY_micro-regions.geojson.json']:
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: gj = json.loads(r.read())
        print('Regionen von', u)
        for ft in gj['features']:
            geo = ft['geometry']; polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
            for name, (x, y) in pkt.items():
                if any(inpoly(x, y, p[0]) for p in polys): res[name] = ft['properties']
        break
    except Exception as e: print('fehlgeschlagen', u, e)
json.dump(res, open('gelaende/lawinenregion.json', 'w'), ensure_ascii=False, indent=1); print(res)
