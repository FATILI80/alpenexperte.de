"""Einmaliger Test (23.12.2026): Welche freien Wetterquellen liefern was für die Obere Firstalm?"""
import json, os, sys, io, zipfile, math, re, urllib.request, urllib.parse, xml.etree.ElementTree as ET
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'alpenexperte.de Quellentest (https://alpenexperte.de)'}
def get(url, binary=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
        b = r.read(); return (b if binary else b.decode('utf-8', 'replace')), dict(r.headers)
def save(n, x): open(os.path.join(OUT, n), 'w', encoding='utf-8').write(x if isinstance(x, str) else json.dumps(x, indent=1, ensure_ascii=False))
def dist(a, b, c, d):
    R = 6371.0; p1, p2 = math.radians(a), math.radians(c); dl = math.radians(d - b); dp = p2 - p1
    return 2 * R * math.asin(math.sqrt(math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
LAT, LON = 47.6701, 11.854
PUNKTE = [('firstalm', 47.6701, 11.854), ('spitzingsee', 47.6620, 11.8906), ('brecherspitz', 47.6840, 11.8730), ('rotwand', 47.6497, 11.9306)]
erg = {}
def versuch(name, fn):
    try: erg[name] = fn(); print('OK', name)
    except Exception as e: erg[name] = 'FEHLER: ' + repr(e)[:400]; print('FEHLER', name, e)
GS = 'https://dataset.api.hub.geosphere.at/v1'
def gs(ds, mode='forecast'):
    m, h = get(f'{GS}/timeseries/{mode}/{ds}/metadata'); m = json.loads(m); save(f'gs_{ds}_meta.json', m)
    par = [p['name'] for p in m.get('parameters', [])]
    q = [('parameters', ','.join(par))] + [('lat_lon', f'{la},{lo}') for _, la, lo in PUNKTE] + [('output_format', 'geojson')]
    d, h2 = get(f'{GS}/timeseries/{mode}/{ds}?' + urllib.parse.urlencode(q)); save(f'gs_{ds}_punkte.json', d)
    d = json.loads(d)
    kurz = {'parameter': [(p['name'], p.get('unit'), p.get('long_name') or p.get('description')) for p in m.get('parameters', [])],
            'bbox': m.get('bbox') or m.get('spatial_extent'), 'zeiten': (d.get('timestamps') or [])[:3] + ['...'] + (d.get('timestamps') or [])[-2:],
            'n_zeiten': len(d.get('timestamps') or []), 'ratelimit': {k: v for k, v in h2.items() if 'ratelimit' in k.lower()},
            'punkte': [{'geom': f['geometry'], 'erste_werte': {k: (v.get('data') or [])[:6] for k, v in f['properties']['parameters'].items()}} for f in d.get('features', [])]}
    return kurz
versuch('geosphere_nwp_v2_1km', lambda: gs('nwp-v2-1h-1km'))
versuch('geosphere_ensemble_v2_1km', lambda: gs('ensemble-v2-1h-1km'))
versuch('geosphere_nowcast_15min', lambda: gs('nowcast-v1-15min-1km'))
def tawes():
    m, _ = get(f'{GS}/station/current/tawes-v1-10min/metadata'); m = json.loads(m)
    st = sorted(m.get('stations', []), key=lambda s: dist(LAT, LON, s['lat'], s['lon']))[:8]
    return {'naechste': [(s['id'], s['name'], s.get('altitude'), round(dist(LAT, LON, s['lat'], s['lon']), 1)) for s in st],
            'parameter': [(p['name'], p.get('unit'), p.get('long_name')) for p in m.get('parameters', [])][:60]}
versuch('geosphere_tawes', tawes)
def mosmix(sid):
    b, _ = get(f'https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_L/single_stations/{sid}/kml/MOSMIX_L_LATEST_{sid}.kmz', True)
    z = zipfile.ZipFile(io.BytesIO(b)); x = z.read(z.namelist()[0]).decode('latin-1')
    ns = {'kml': 'http://www.opengis.net/kml/2.2', 'dwd': 'https://opendata.dwd.de/weather/lib/pointforecast_dwd_extension_V1_0.xsd'}
    r = ET.fromstring(x)
    zeiten = [t.text for t in r.iter('{%s}TimeStep' % ns['dwd'])]
    pm = r.find('.//kml:Placemark', ns)
    el = {f.get('{%s}elementName' % ns['dwd']): f.find('dwd:value', ns).text.split() for f in pm.iter('{%s}Forecast' % ns['dwd'])}
    return {'name': pm.find('kml:description', ns).text, 'koord': pm.find('.//kml:coordinates', ns).text, 'n_zeiten': len(zeiten),
            'zeiten': zeiten[:2] + zeiten[-1:], 'kb': len(b) // 1024,
            'elemente': {k: v[:8] for k, v in el.items()}}
for sid in ('P966', 'Z931', 'Z932', '10980'):
    versuch(f'mosmix_{sid}', lambda sid=sid: mosmix(sid))
def katalog():
    t, _ = get('https://www.dwd.de/DE/leistungen/met_verfahren_mosmix/mosmix_stationskatalog.cfg?view=nasPublication&nn=16102')
    z = []
    for line in t.splitlines():
        m = re.match(r'^(\S+)\s+(\S+)\s+(.+?)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+)\s*$', line)
        if m:
            la, lo = float(m.group(4)), float(m.group(5))
            if dist(LAT, LON, la, lo) < 35: z.append((m.group(1), m.group(3).strip(), la, lo, int(m.group(6)), round(dist(LAT, LON, la, lo), 1)))
    return {'zeilen_gesamt': len(t.splitlines()), 'nah': sorted(z, key=lambda r: r[-1]), 'kopf': t.splitlines()[:3]}
versuch('mosmix_katalog_35km', katalog)
BS = 'https://api.brightsky.dev'
versuch('brightsky_sources', lambda: [(s.get('dwd_station_id'), s.get('wmo_station_id'), s.get('station_name'), s.get('observation_type'), s.get('height'), round(s.get('distance', 0) / 1000, 1), s.get('last_record'))
                                       for s in json.loads(get(f'{BS}/sources?lat={LAT}&lon={LON}&max_dist=30000')[0])['sources']])
versuch('brightsky_current', lambda: json.loads(get(f'{BS}/current_weather?lat={LAT}&lon={LON}')[0]))
versuch('brightsky_alerts', lambda: json.loads(get(f'{BS}/alerts?lat={LAT}&lon={LON}')[0]))
def radar():
    d = json.loads(get(f'{BS}/radar?lat={LAT}&lon={LON}&distance=10000&format=plain')[0])
    r = d['radar']; return {'n': len(r), 'erste': r[0]['timestamp'], 'letzte': r[-1]['timestamp'], 'quelle': r[0].get('source'),
                            'bbox': d.get('bbox'), 'pos': d.get('latlon_position'), 'max_je_schritt': [max(max(z) for z in x['precipitation_5']) for x in r][:40]}
versuch('brightsky_radar', radar)
def metno():
    d = json.loads(get(f'https://api.met.no/weatherapi/locationforecast/2.0/complete?lat={LAT}&lon={LON}&altitude=1375')[0])
    ts = d['properties']['timeseries']; v = set(); n1 = set(); n6 = set(); stunden = 0
    for t in ts:
        v |= set(t['data']['instant']['details']); n1 |= set((t['data'].get('next_1_hours') or {}).get('details', {})); n6 |= set((t['data'].get('next_6_hours') or {}).get('details', {}))
        stunden += 1 if 'next_1_hours' in t['data'] else 0
    return {'instant': sorted(v), 'next_1_hours': sorted(n1), 'next_6_hours': sorted(n6), 'n': len(ts), 'stuendlich': stunden,
            'bis': ts[-1]['time'], 'meta': d['properties']['meta'], 'geo': d['geometry'], 'erster': ts[0]}
versuch('metno', metno)
def lawinen_stationen():
    d = json.loads(get('https://static.avalanche.report/weather_stations/stations.geojson')[0])
    f = sorted(d['features'], key=lambda f: dist(LAT, LON, f['geometry']['coordinates'][1], f['geometry']['coordinates'][0]))[:12]
    return [(x['properties'].get('name'), x['properties'].get('operator') or x['properties'].get('LWD-Nummer'), x['geometry']['coordinates'],
             round(dist(LAT, LON, x['geometry']['coordinates'][1], x['geometry']['coordinates'][0]), 1),
             {k: x['properties'][k] for k in list(x['properties'])[:30]}) for x in f]
versuch('avalanche_report_stationen', lawinen_stationen)
def uvi():
    d = json.loads(get('https://opendata.dwd.de/climate_environment/health/forecasts/uvi.json')[0])
    return {'kopf': {k: d[k] for k in d if k != 'content'}, 'orte': [c.get('city') for c in d.get('content', [])], 'beispiel': (d.get('content') or [None])[:3]}
versuch('dwd_uvi', uvi)
def icon_groesse():
    t, _ = get('https://opendata.dwd.de/weather/nwp/icon-d2/grib/00/t_2m/')
    gr = re.findall(r'href="([^"]+regular-lat-lon[^"]+)".*?\s(\d+)\s*$', t, re.M)
    t2, _ = get('https://opendata.dwd.de/weather/nwp/v1/m/')
    return {'beispiel': gr[:3], 'anzahl': len(gr), 'v1_m_listing': t2[:3000]}
versuch('dwd_icon_d2', icon_groesse)
save('zusammenfassung.json', erg)
