"""Dritter Quellentest: Orografie (C-LAEF 1 km und INCA), Symbolschlüssel aus der Hilfestellung, vergangene Stunden eines älteren Laufs."""
import json, os, re, sys, io, base64, zlib, urllib.request, urllib.parse
import numpy as np, netCDF4
from pypdf import PdfReader
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'alpenexperte.de Quellentest (https://alpenexperte.de)'}
def get(url, binary=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
        b = r.read(); return b if binary else b.decode('utf-8', 'replace')
def save(n, x): open(os.path.join(OUT, n), 'w', encoding='utf-8').write(x if isinstance(x, str) else json.dumps(x, indent=1, ensure_ascii=False))
erg = {}
def versuch(name, fn):
    try: erg[name] = fn(); print('OK', name)
    except Exception as e: erg[name] = 'FEHLER: ' + repr(e)[:500]; print('FEHLER', name, e)
for u in ('https://public.hub.geosphere.at/public/resources/misc/forecast/Hilfestellung_DE_nwp-ensemble-v2-1h-1km.pdf',
          'https://public.hub.geosphere.at/public/resources/misc/forecast/Hilfestellung_DE_nowcast-v1-15min-1km.pdf'):
    def pdf(u=u):
        r = PdfReader(io.BytesIO(get(u, True))); t = '\n'.join((p.extract_text() or '') for p in r.pages)
        save('pdf_' + u.split('/')[-1][:-4] + '.txt', t); return len(t)
    versuch('pdf_' + u.split('/')[-1], pdf)
P = {'firstalm': (47.6701, 11.854), 'spitzingsee': (47.6620, 11.8906), 'brecherspitz': (47.6840, 11.8730), 'rotwand': (47.6497, 11.9306),
     'schliersee': (47.7360, 11.8600), 'wendelstein': (47.7036, 12.0122), 'bozen': (46.4983, 11.3548), 'innsbruck': (47.2692, 11.4041)}
def oro(u, name):
    b = get(u, True); fn = '/tmp/' + name + '.nc'; open(fn, 'wb').write(b)
    ds = netCDF4.Dataset(fn)
    info = {'kb': len(b) // 1024, 'vars': {k: [list(v.dimensions), list(v.shape), str(getattr(v, 'units', '')), str(getattr(v, 'long_name', ''))] for k, v in ds.variables.items()},
            'attrs': {k: str(getattr(ds, k))[:200] for k in ds.ncattrs()}}
    names = list(ds.variables)
    latn = next(k for k in names if k.lower() in ('lat', 'latitude', 'y', 'rlat'))
    lonn = next(k for k in names if k.lower() in ('lon', 'longitude', 'x', 'rlon'))
    hv = next(k for k, v in ds.variables.items() if v.ndim >= 2)
    lat = np.asarray(ds.variables[latn][:]); lon = np.asarray(ds.variables[lonn][:]); H = np.asarray(np.squeeze(ds.variables[hv][:]), dtype='f8')
    info['latlon'] = [latn, lonn, hv, list(lat.shape), list(lon.shape), list(H.shape)]
    if lat.ndim == 1:
        info['lat_bereich'] = [float(lat.min()), float(lat.max()), float(lat[1] - lat[0])]; info['lon_bereich'] = [float(lon.min()), float(lon.max()), float(lon[1] - lon[0])]
        w = {}
        for n, (la, lo) in P.items():
            i = int(np.argmin(np.abs(lat - la))); j = int(np.argmin(np.abs(lon - lo)))
            w[n] = {'gitter': [round(float(lat[i]), 5), round(float(lon[j]), 5)], 'hoehe': round(float(H[i, j]), 1), 'umgebung': np.round(H[max(i-1, 0):i+2, max(j-1, 0):j+2]).tolist()}
        info['punkte'] = w
        if name == 'claef':
            la0, la1, lo0, lo1 = 46.30, 48.05, 10.70, 12.95
            I = np.where((lat >= la0) & (lat <= la1))[0]; J = np.where((lon >= lo0) & (lon <= lo1))[0]
            S = np.round(H[I.min():I.max() + 1, J.min():J.max() + 1]).astype('<i2')
            asc = lat[1] > lat[0]
            meta = {'lat0': float(lat[I.min()]), 'dlat': float(lat[1] - lat[0]), 'nlat': int(S.shape[0]), 'lon0': float(lon[J.min()]), 'dlon': float(lon[1] - lon[0]), 'nlon': int(S.shape[1]),
                    'aufsteigend': bool(asc), 'quelle': u, 'variable': hv, 'b64_zlib_int16le': base64.b64encode(zlib.compress(S.tobytes(), 9)).decode()}
            save('orografie_claef_ausschnitt.json', meta); info['ausschnitt'] = {k: v for k, v in meta.items() if k != 'b64_zlib_int16le'}; info['ausschnitt']['kb'] = len(meta['b64_zlib_int16le']) // 1024
    return info
versuch('oro_claef', lambda: oro('https://public.hub.geosphere.at/public/resources/misc/nwp_oro-v2-1km.nc', 'claef'))
versuch('oro_inca', lambda: oro('https://public.hub.geosphere.at/public/resources/misc/forecast/nowcast-v1-15min-1km_DEM.nc', 'inca'))
GS = 'https://dataset.api.hub.geosphere.at/v1/timeseries/forecast/nwp-v2-1h-1km'
def vergangen():
    out = {}
    for extra in ([('forecast_offset', '3')], [('forecast_offset', '3'), ('start', '2026-12-22T23:00')], [('start', '2026-12-22T23:00')]):
        q = [('parameters', '2t,tp'), ('lat_lon', '47.6701,11.854'), ('output_format', 'geojson')] + extra
        try:
            d = json.loads(get(GS + '?' + urllib.parse.urlencode(q)))
            out[str(extra)] = {'ref': d.get('reference_time'), 'ts': [d['timestamps'][0], d['timestamps'][-1]], 'n': len(d['timestamps'])}
        except Exception as e: out[str(extra)] = repr(e)[:300]
    return out
versuch('vergangene_stunden', vergangen)
save('zusammenfassung3.json', erg)
