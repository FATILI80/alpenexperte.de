"""Zweiter Quellentest: Orografie C-LAEF 1 km, Symbolschlüssel (Hilfestellung-PDF), Radar, Ensemble-Spannen."""
import json, os, re, sys, io, base64, zlib, urllib.request, urllib.parse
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
seiten = {}
def links():
    out = {}
    for ds in ('nwp-v2-1h-1km', 'ensemble-v2-1h-1km', 'nowcast-v1-15min-1km'):
        h = get(f'https://data.hub.geosphere.at/dataset/{ds}'); seiten[ds] = h
        out[ds] = sorted(set(re.findall(r'href="(https?://[^"]+\.(?:nc|pdf|tif|csv|json)[^"]*)"', h)))
        rs = sorted(set(re.findall(r'href="(/dataset/' + ds + r'/resource/[^"]+)"', h)))
        out[ds + '_resources'] = rs
        for r in rs[:12]:
            try:
                t = get('https://data.hub.geosphere.at' + r)
                out[ds + '_resources'].append(sorted(set(re.findall(r'href="(https?://[^"]+\.(?:nc|pdf|tif|csv|json|zip)[^"]*)"', t))))
            except Exception as e: out[ds + '_resources'].append(repr(e))
    return out
versuch('links', links)
save('links.json', erg['links'] if isinstance(erg['links'], dict) else {})
def alle_urls():
    L = erg.get('links') or {}
    u = []
    for k, v in (L.items() if isinstance(L, dict) else []):
        for x in v:
            if isinstance(x, list): u += x
            elif isinstance(x, str) and x.startswith('http'): u.append(x)
    return sorted(set(u))
def pdftext():
    import subprocess; subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'pypdf'], check=True)
    from pypdf import PdfReader
    t = {}
    for u in [x for x in alle_urls() if x.lower().endswith('.pdf')][:4]:
        b = get(u, True); r = PdfReader(io.BytesIO(b)); txt = '\n'.join((p.extract_text() or '') for p in r.pages)
        t[u] = len(txt); save('pdf_' + re.sub(r'[^A-Za-z0-9]+', '_', u.split('/')[-1])[:60] + '.txt', txt)
    return t
versuch('pdf', pdftext)
def orografie():
    import subprocess; subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'netCDF4', 'numpy'], check=True)
    import numpy as np, netCDF4
    ncs = [x for x in alle_urls() if x.lower().endswith('.nc')]
    res = {'gefunden': ncs}
    for u in ncs:
        if 'nwp' not in u and 'oro' not in u.lower() and 'topo' not in u.lower(): continue
        b = get(u, True); fn = os.path.join('/tmp', u.split('/')[-1]); open(fn, 'wb').write(b)
        ds = netCDF4.Dataset(fn); res[u] = {'kb': len(b)//1024, 'vars': {k: (v.dimensions, v.shape, getattr(v, 'units', ''), getattr(v, 'long_name', '')) for k, v in ds.variables.items()}}
        lat = next((ds.variables[k][:] for k in ('lat', 'latitude', 'y') if k in ds.variables), None)
        lon = next((ds.variables[k][:] for k in ('lon', 'longitude', 'x') if k in ds.variables), None)
        hv = next((k for k, v in ds.variables.items() if v.ndim >= 2), None)
        if lat is None or lon is None or hv is None: continue
        H = np.squeeze(ds.variables[hv][:]); lat = np.asarray(lat); lon = np.asarray(lon)
        res[u]['lat_bereich'] = [float(lat.min()), float(lat.max()), float(lat[1]-lat[0]) if lat.ndim == 1 else None]
        res[u]['lon_bereich'] = [float(lon.min()), float(lon.max()), float(lon[1]-lon[0]) if lon.ndim == 1 else None]
        P = {'firstalm': (47.6701, 11.854), 'spitzingsee': (47.6620, 11.8906), 'brecherspitz': (47.6840, 11.8730), 'rotwand': (47.6497, 11.9306), 'schliersee': (47.7360, 11.8600), 'wendelstein': (47.7036, 12.0122)}
        werte = {}
        for n, (la, lo) in P.items():
            i = int(np.argmin(np.abs(lat - la))); j = int(np.argmin(np.abs(lon - lo)))
            werte[n] = {'gitter': [float(lat[i]), float(lon[j])], 'hoehe': float(H[i, j]), 'umgebung': H[i-1:i+2, j-1:j+2].round(0).tolist()}
        res[u]['punkte'] = werte
        # Ausschnitt Alpenrand Bayern/Tirol/Südtirol als Int16, base64
        la0, la1, lo0, lo1 = 46.30, 48.05, 10.70, 12.95
        I = np.where((lat >= la0) & (lat <= la1))[0]; J = np.where((lon >= lo0) & (lon <= lo1))[0]
        S = np.asarray(H[I.min():I.max()+1, J.min():J.max()+1]).round().astype('<i2')
        meta = {'lat0': float(lat[I.min()]), 'dlat': float(lat[1]-lat[0]), 'nlat': int(S.shape[0]), 'lon0': float(lon[J.min()]), 'dlon': float(lon[1]-lon[0]), 'nlon': int(S.shape[1]),
                'quelle': u, 'variable': hv, 'b64_int16_le': base64.b64encode(zlib.compress(S.tobytes(), 9)).decode()}
        save('orografie_ausschnitt.json', meta); res[u]['ausschnitt'] = {k: v for k, v in meta.items() if k != 'b64_int16_le'}
        res[u]['ausschnitt']['kb_b64'] = len(meta['b64_int16_le']) // 1024
    return res
versuch('orografie', orografie)
def radar():
    d = json.loads(get('https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=50000'))
    bb = d.get('bbox'); pos = d.get('latlon_position'); r = d['radar']
    out = {'n': len(r), 'erste': r[0]['timestamp'], 'letzte': r[-1]['timestamp'], 'quelle': r[0].get('source'), 'bbox': bb, 'pos': pos, 'geometry': d.get('geometry')}
    import array
    h = bb[2] - bb[0] + 1; w = bb[3] - bb[1] + 1; reihe = []
    for x in r:
        a = array.array('h'); a.frombytes(zlib.decompress(base64.b64decode(x['precipitation_5'])))
        px = int(round(pos['y'])) if pos else h // 2; py = int(round(pos['x'])) if pos else w // 2
        reihe.append((x['timestamp'][11:16], a[px * w + py] if 0 <= px < h and 0 <= py < w else None, max(a)))
    out['punkt_und_max'] = reihe; out['kb'] = len(json.dumps(d)) // 1024
    return out
versuch('radar', radar)
def ensemble():
    q = [('parameters', 'sf_p10,sf_p50,sf_p90,tp_p10,tp_p50,tp_p90,2t_p10,2t_p50,2t_p90,snowlmt_p10,snowlmt_p50,snowlmt_p90,10fg_p90'), ('lat_lon', '47.6701,11.854'), ('output_format', 'geojson')]
    d = json.loads(get('https://dataset.api.hub.geosphere.at/v1/timeseries/forecast/ensemble-v2-1h-1km?' + urllib.parse.urlencode(q)))
    p = d['features'][0]['properties']['parameters']; ts = d['timestamps']
    summe = {k: round(sum(v['data'][:24]), 1) for k, v in p.items() if k.startswith(('sf', 'tp'))}
    return {'reftime': d.get('reference_time'), 'ts0': ts[0], 'n': len(ts), 'summen_24h': summe, 'stunden': {k: v['data'][:12] for k, v in p.items()}}
versuch('ensemble', ensemble)
def nwp_lauf():
    q = [('parameters', 'sf,tp,2t,sy,pt,snowlmt'), ('lat_lon', '47.6701,11.854'), ('output_format', 'geojson')]
    d = json.loads(get('https://dataset.api.hub.geosphere.at/v1/timeseries/forecast/nwp-v2-1h-1km?' + urllib.parse.urlencode(q)))
    p = d['features'][0]['properties']['parameters']; ts = d['timestamps']
    return {'reftime': d.get('reference_time'), 'ts': [ts[0], ts[-1]], 'n': len(ts), 'sy_werte': sorted(set(p['sy']['data'])), 'pt_werte': sorted(set(p['pt']['data'])),
            'sf_24h': round(sum(p['sf']['data'][:24]), 2), 'tp_24h': round(sum(p['tp']['data'][:24]), 2), 'kopf': {k: v for k, v in d.items() if k not in ('features', 'timestamps')}}
versuch('nwp_lauf', nwp_lauf)
save('zusammenfassung2.json', erg)
