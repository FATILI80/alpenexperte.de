"""Rundum-Horizont und sichtbare Gipfel ab Oberer Firstalm.
Gelände: Copernicus GLO-30 DEM (ESA/© DLR, AWS Open Data). Gipfel: OpenStreetMap (natural=peak) über Overpass."""
import json, math, os, time, urllib.request, urllib.parse
import numpy as np, rasterio
UA = {'User-Agent': 'alpenexperte.de Panorama (Kontakt: siehe Impressum alpenexperte.de)'}
LAT0, LON0, H_ALM, AUGE = 47.6705, 11.8544, None, 1.7
LATS, LONS = range(46, 48), range(10, 14)   # Kacheln N46..N47, E010..E013
R, K = 6371000.0, 0.13
BAUM = 20.0  # Copernicus ist ein Oberflächenmodell (Wald enthalten): für die Verdeckung 20 m abziehen
def get(u, data=None, n=0):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, data=data, headers=UA), timeout=300) as r: return r.read()
    except Exception as e:
        if n < 2: time.sleep(20); return get(u, data, n + 1)
        raise
os.makedirs('/tmp/dem', exist_ok=True)
NY, NX = 3600, 3600
mos = np.full((len(LATS) * NY, len(LONS) * NX), np.nan, dtype=np.float32)
for i, la in enumerate(sorted(LATS, reverse=True)):
    for j, lo in enumerate(LONS):
        nm = f'Copernicus_DSM_COG_10_N{la:02d}_00_E{lo:03d}_00_DEM'
        fn = f'/tmp/dem/{nm}.tif'
        if not os.path.exists(fn): open(fn, 'wb').write(get(f'https://copernicus-dem-30m.s3.amazonaws.com/{nm}/{nm}.tif'))
        with rasterio.open(fn) as ds:
            a = ds.read(1).astype(np.float32)
            if a.shape != (NY, NX):
                from PIL import Image
                a = np.array(Image.fromarray(a).resize((NX, NY), Image.BILINEAR), dtype=np.float32)
            mos[i*NY:(i+1)*NY, j*NX:(j+1)*NX] = a
        print(nm, 'ok', flush=True)
LATMAX, LONMIN = max(LATS) + 1, min(LONS)
def hoehe(lat, lon):
    y = (LATMAX - lat) * NY - 0.5; x = (lon - LONMIN) * NX - 0.5
    y0 = np.clip(np.floor(y).astype(int), 0, mos.shape[0]-2); x0 = np.clip(np.floor(x).astype(int), 0, mos.shape[1]-2)
    fy = y - y0; fx = x - x0
    return (mos[y0, x0]*(1-fx)*(1-fy) + mos[y0, x0+1]*fx*(1-fy) + mos[y0+1, x0]*(1-fx)*fy + mos[y0+1, x0+1]*fx*fy)
h_dem = float(hoehe(np.array([LAT0]), np.array([LON0]))[0])
H0 = max(h_dem, 1375.0) + AUGE
print('DEM-Höhe am Standort', h_dem)
def ziel(az, d):
    # Großkreis
    p1, l1, t = math.radians(LAT0), math.radians(LON0), np.radians(az)
    dr = d / R
    p2 = np.arcsin(np.sin(p1)*np.cos(dr) + np.cos(p1)*np.sin(dr)*np.cos(t))
    l2 = l1 + np.arctan2(np.sin(t)*np.sin(dr)*np.cos(p1), np.cos(dr) - np.sin(p1)*np.sin(p2))
    return np.degrees(p2), np.degrees(l2)
D = np.concatenate([np.arange(300, 5000, 15), np.arange(5000, 30000, 30), np.arange(30000, 160000, 60)]).astype(np.float64)
def winkel(h, d): return np.degrees(np.arctan2(h - d*d/(2*R)*(1-K) - H0, d))
STEP = 0.1
AZ = np.arange(0, 360, STEP)
hor = np.zeros(len(AZ)); hor_d = np.zeros(len(AZ))
# Maske: innerhalb des Mosaiks
for k, az in enumerate(AZ):
    la, lo = ziel(az, D)
    ok = (la > min(LATS)) & (la < LATMAX) & (lo > LONMIN) & (lo < max(LONS) + 1)
    h = hoehe(la[ok], lo[ok]); w = winkel(h, D[ok])
    w = np.where(np.isnan(w), -90, w); m = int(np.argmax(w)); hor[k] = w[m]; hor_d[k] = D[ok][m]
print('Horizont fertig', flush=True)
q = '[out:json][timeout:180];node["natural"="peak"]["name"](46.2,10.05,47.95,13.95);out body;'
el = None
for ep in ['https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter', 'https://maps.mail.ru/osm/tools/overpass/api/interpreter']:
    try:
        el = json.loads(get(ep, data=urllib.parse.urlencode({'data': q}).encode()))['elements']; print('Overpass', ep); break
    except Exception as e:
        print('Overpass fehlgeschlagen', ep, e)
if el is None: raise SystemExit('kein Overpass erreichbar')
gip = []
for e in el:
    t = e.get('tags', {}); la, lo = e['lat'], e['lon']
    p1, p2 = math.radians(LAT0), math.radians(la); dl = math.radians(lo - LON0)
    d = 2*R*math.asin(math.sqrt(math.sin((p2-p1)/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
    if d < 300 or d > 155000: continue
    az = (math.degrees(math.atan2(math.sin(dl)*math.cos(p2), math.cos(p1)*math.sin(p2) - math.sin(p1)*math.cos(p2)*math.cos(dl))) + 360) % 360
    try: ele = float(str(t.get('ele', '')).replace(',', '.').split()[0])
    except Exception: ele = float(hoehe(np.array([la]), np.array([lo]))[0])
    w = float(winkel(np.array([ele]), np.array([d]))[0])
    # Sicht: maximaler Winkel davor auf dem Strahl
    dd = D[D < d - 200]
    if len(dd):
        a2, o2 = ziel(az, dd); hh = hoehe(a2, o2) - BAUM; vor = float(np.nanmax(winkel(hh, dd)))
    else: vor = -90
    gip.append(dict(n=t['name'], e=round(ele), az=round(az, 2), w=round(w, 3), d=round(d/1000, 1), sicht=w >= vor - 0.03, vor=round(vor, 3), frei=round(w - vor, 3),
                    osm=e['id'], wiki=t.get('wikipedia', '') or t.get('wikidata', '')))
json.dump(dict(standort=dict(lat=LAT0, lon=LON0, h=H0, h_dem=h_dem), schritt=STEP, horizont=[round(x, 3) for x in hor], hor_d=[int(x) for x in hor_d],
               gipfel=sorted([g for g in gip if g['sicht']], key=lambda g: g['az']), alle=sorted([g for g in gip if g['d'] < 40], key=lambda g: g['az']),
               quellen=['Copernicus GLO-30 DEM (ESA, © DLR/Airbus, über AWS Open Data)', 'OpenStreetMap-Mitwirkende (ODbL)']),
          open('panorama/panorama.json', 'w'), ensure_ascii=False)
print('sichtbare Gipfel:', sum(g['sicht'] for g in gip), 'von', len(gip))
