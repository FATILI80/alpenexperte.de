"""Richtung, Luftlinie und Sichtbarkeit der Hütten aus dem Hüttenführer ab Oberer Firstalm.
Gelände: Copernicus GLO-30 DEM. Lage: OpenStreetMap über Overpass."""
import json, math, os, re, time, urllib.request, urllib.parse
import numpy as np, rasterio
UA = {'User-Agent': 'alpenexperte.de Huettenrichtung (Kontakt: siehe Impressum alpenexperte.de)'}
LAT0, LON0, AUGE, R, K, BAUM = 47.6705, 11.8544, 1.7, 6371000.0, 0.13, 20.0
def get(u, data=None, n=0):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, data=data, headers=UA), timeout=300) as r: return r.read()
    except Exception:
        if n < 2: time.sleep(20); return get(u, data, n + 1)
        raise
LATS, LONS = [47], [11, 12]; NY = NX = 3600
mos = np.full((NY, 2*NX), np.nan, dtype=np.float32)
for j, lo in enumerate(LONS):
    nm = f'Copernicus_DSM_COG_10_N47_00_E{lo:03d}_00_DEM'
    with rasterio.open(f'https://copernicus-dem-30m.s3.amazonaws.com/{nm}/{nm}.tif') as ds:
        a = ds.read(1).astype(np.float32)
    if a.shape != (NY, NX):
        from PIL import Image; a = np.array(Image.fromarray(a).resize((NX, NY), Image.BILINEAR), dtype=np.float32)
    mos[:, j*NX:(j+1)*NX] = a
def hoehe(lat, lon):
    y = (48 - lat)*NY - 0.5; x = (lon - 11)*NX - 0.5
    y0 = np.clip(np.floor(y).astype(int), 0, NY-2); x0 = np.clip(np.floor(x).astype(int), 0, 2*NX-2); fy = y-y0; fx = x-x0
    return mos[y0,x0]*(1-fx)*(1-fy)+mos[y0,x0+1]*fx*(1-fy)+mos[y0+1,x0]*(1-fx)*fy+mos[y0+1,x0+1]*fx*fy
H0 = max(float(hoehe(np.array([LAT0]), np.array([LON0]))[0]), 1375.0) + AUGE
def winkel(h, d): return np.degrees(np.arctan2(h - d*d/(2*R)*(1-K) - H0, d))
def ziel(az, d):
    p1, l1, t = math.radians(LAT0), math.radians(LON0), math.radians(az); dr = d/R
    p2 = np.arcsin(np.sin(p1)*np.cos(dr)+np.cos(p1)*np.sin(dr)*np.cos(t))
    return np.degrees(p2), np.degrees(l1+np.arctan2(np.sin(t)*np.sin(dr)*np.cos(p1), np.cos(dr)-np.sin(p1)*np.sin(p2)))
BB = '(47.40,11.30,47.85,12.35)'
q = f'[out:json][timeout:180];(nwr["tourism"~"^(alpine_hut|wilderness_hut|guest_house|hotel|chalet|hostel)$"]["name"]{BB};nwr["amenity"~"^(restaurant|cafe|biergarten|pub)$"]["name"]{BB};nwr["building"~"^(hut|cabin|farm_auxiliary)$"]["name"]{BB};);out center tags;'
el = None
for ep in ['https://overpass.private.coffee/api/interpreter', 'https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter', 'https://maps.mail.ru/osm/tools/overpass/api/interpreter']:
    try: el = json.loads(get(ep, data=urllib.parse.urlencode({'data': q}).encode()))['elements']; print('Overpass', ep); break
    except Exception as e: print('fehlgeschlagen', ep, e)
if el is None: raise SystemExit('kein Overpass')
def norm(s): return re.sub(r'[^a-zäöüß]', '', s.lower().replace('ß','ss'))
GUT = {'alpine_hut','wilderness_hut','restaurant','guest_house','hotel','cafe','chalet','hostel','biergarten','pub','fast_food','bar'}
H = json.load(open('scripts/huetten_namen.json'))
out, fehl = [], []
for hid, name in H:
    n = norm(name); kand = []
    for e in el:
        t = e.get('tags', {}); on = norm(t.get('name', ''))
        if not on: continue
        if on == n: s = 0
        elif n in on or on in n: s = 1
        else: continue
        typ = t.get('tourism') or t.get('amenity') or ''
        kand.append((s, 0 if typ in GUT else 1, e))
    if not kand: fehl.append(name); continue
    kand.sort(key=lambda k: (k[0], k[1])); e = kand[0][2]
    la = e.get('lat') or e['center']['lat']; lo = e.get('lon') or e['center']['lon']
    p1, p2 = math.radians(LAT0), math.radians(la); dl = math.radians(lo-LON0)
    d = 2*R*math.asin(math.sqrt(math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
    az = (math.degrees(math.atan2(math.sin(dl)*math.cos(p2), math.cos(p1)*math.sin(p2)-math.sin(p1)*math.cos(p2)*math.cos(dl)))+360) % 360
    hg = float(hoehe(np.array([la]), np.array([lo]))[0])
    w = float(winkel(np.array([hg+5.0]), np.array([d]))[0])
    dd = np.arange(300, max(d-150, 301), 15.0)
    if d > 500:
        a2, o2 = ziel(az, dd); vor = float(np.nanmax(winkel(hoehe(a2, o2)-BAUM, dd)))
    else: vor = -90.0
    out.append(dict(id=hid, n=name, osm=t.get('name') if False else e['tags']['name'], typ=f"{e['type']}/{e['id']}", lat=round(la,5), lon=round(lo,5),
                    az=round(az,1), d=round(d/1000,2), hg=round(hg), w=round(w,2), frei=round(w-vor,2), anz=len(kand)))
os.makedirs('panorama', exist_ok=True)
json.dump(dict(standort=dict(lat=LAT0, lon=LON0, h=H0), huetten=out, nicht_gefunden=fehl), open('panorama/huetten.json','w'), ensure_ascii=False, indent=1)
print(len(out), 'gefunden; fehlen:', fehl)
