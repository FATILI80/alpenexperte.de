"""Fünfter Quellentest: fairer Vergleich der letzten ~20 Stunden (C-LAEF-Läufe Offset 0-5) gegen LfU/DWD, Stationskoordinaten, INCA-Höhen, Schneestationen."""
import json, os, re, sys, urllib.request, urllib.parse, math, time
import numpy as np, netCDF4
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'alpenexperte.de Quellentest (https://alpenexperte.de)'}
def get(url, binary=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        b = r.read(); return b if binary else b.decode('utf-8', 'replace')
def save(n, x): open(os.path.join(OUT, n), 'w', encoding='utf-8').write(x if isinstance(x, str) else json.dumps(x, indent=1, ensure_ascii=False))
erg = {}
def versuch(name, fn):
    try: erg[name] = fn(); print('OK', name)
    except Exception as e: erg[name] = 'FEHLER: ' + repr(e)[:500]; print('FEHLER', name, e)
G = 'https://www.gkd.bayern.de/de/meteo/'
def text(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))
def stamm():
    o = {}
    for k, p in {'brecherspitz': 'lufttemperatur/bayern/brecherspitz-42711000', 'spitzingsee': 'schnee/bayern/spitzingsee-freiland-1-42712000'}.items():
        t = text(get(G + p + '/stammdaten')); i = t.find('Ostwert'); o[k] = t[max(0, i - 500):i + 500] if i >= 0 else t[1500:3000]
    return o
versuch('stammdaten', stamm)
def schneestationen():
    h = get(G + 'schnee/tabellen'); rows = re.findall(r'<tr[^>]*>(.*?)</tr>', h, re.S)
    r = [text(x) for x in rows]; return {'n': len(r), 'miesbach_umgebung': [x for x in r if re.search(r'Spitzing|Miesbach|Wendelstein|Soin|Sudelfeld|Rotwand|Schliersee|Bayrischzell|Kreuth|Tegernsee|Brauneck|Lenggries|Wallberg|Bodenschneid|Firstalm|Stümpfling', x)], 'alle': r[:60]}
versuch('schneestationen', schneestationen)
LAT0, DLAT, LON0, DLON = 43.002, 0.009, 5.0317, 0.0135
def zelle(la, lo): return round((la - LAT0) / DLAT), round((lo - LON0) / DLON)
P = {'spitzingsee': (47.662, 11.8906), 'brecherspitz': (47.6785, 11.8690), 'firstalm': (47.6701, 11.854)}
nc = '/tmp/oro.nc'; open(nc, 'wb').write(get('https://public.hub.geosphere.at/public/resources/misc/nwp_oro-v2-1km.nc', True)); H = np.asarray(netCDF4.Dataset(nc).variables['orog'][:])
zellen = []
for n, (la, lo) in P.items():
    i, j = zelle(la, lo)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1): zellen.append((n, i + di, j + dj, round(LAT0 + (i + di) * DLAT, 4), round(LON0 + (j + dj) * DLON, 4), float(H[i + di, j + dj])))
GS = 'https://dataset.api.hub.geosphere.at/v1/timeseries/forecast/nwp-v2-1h-1km'
def laeufe():
    o = []
    for off in range(6):
        q = [('parameters', '2t,tp,sf,snowlmt,sy'), ('output_format', 'geojson'), ('forecast_offset', str(off)), ('start', '2026-12-22T00:00')] + [('lat_lon', f'{z[3]},{z[4]}') for z in zellen]
        d = json.loads(get(GS + '?' + urllib.parse.urlencode(q)))
        o.append({'offset': off, 'ref': d.get('reference_time'), 'ts': d['timestamps'][:40], 'zellen': [{'geom': f['geometry']['coordinates'], **{k: v['data'][:40] for k, v in f['properties']['parameters'].items()}} for f in d['features']]}); time.sleep(.5)
    save('claef_laeufe.json', {'zellen': zellen, 'laeufe': o}); return [(x['ref'], x['ts'][0], len(x['ts'])) for x in o]
versuch('laeufe', laeufe)
def inca_dem():
    fn = '/tmp/inca.nc'; open(fn, 'wb').write(get('https://public.hub.geosphere.at/public/resources/misc/forecast/nowcast-v1-15min-1km_DEM.nc', True))
    ds = netCDF4.Dataset(fn); Z = np.asarray(ds.variables['ZH'][:]); LA = np.asarray(ds.variables['lat'][:]); LO = np.asarray(ds.variables['lon'][:])
    m = (LA > 46.3) & (LA < 48.05) & (LO > 10.7) & (LO < 12.95); ii, jj = np.where(m)
    a, b, c, e = ii.min(), ii.max() + 1, jj.min(), jj.max() + 1
    save('inca_dem.json', {'lat': np.round(LA[a:b, c:e], 4).tolist(), 'lon': np.round(LO[a:b, c:e], 4).tolist(), 'h': np.round(Z[a:b, c:e]).astype(int).tolist()})
    return {'shape': [int(b - a), int(e - c)]}
versuch('inca_dem', inca_dem)
versuch('inca_jetzt', lambda: json.loads(get('https://dataset.api.hub.geosphere.at/v1/timeseries/forecast/nowcast-v1-15min-1km?parameters=t2m,rr,ff,fx,pt&output_format=geojson&' + urllib.parse.urlencode([('lat_lon', f'{la},{lo}') for la, lo in P.values()]))))
versuch('lfu', lambda: json.loads(get('https://alpenexperte.de/api/brecherspitz')))
def lfu_lang():
    o = {}
    for k, p in {'t_brecherspitz': 'lufttemperatur/bayern/brecherspitz-42711000', 't_spitzingsee': 'lufttemperatur/bayern/spitzingsee-freiland-1-42712000', 'schnee': 'schnee/bayern/spitzingsee-freiland-1-42712000'}.items():
        t = get(G + p + '/messwerte/tabelle?' + urllib.parse.urlencode({'beginn': '20.12.2026', 'ende': '23.12.2026'}))
        o[k] = re.findall(r'(\d{2}\.\d{2}\.\d{4}) (\d{2}:\d{2})\s*</td>\s*<td[^>]*>\s*(-?[\d,]+)', t)[:120]
    return o
versuch('lfu_lang', lfu_lang)
versuch('nied', lambda: [(x['timestamp'][:16], x.get('precipitation')) for x in json.loads(get('https://api.brightsky.dev/weather?dwd_station_id=04617&date=2026-12-21&last_date=2026-12-23T18:00'))['weather']])
save('zusammenfassung5.json', erg)
