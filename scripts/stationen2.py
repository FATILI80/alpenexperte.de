import json, math, os, urllib.request
UA = {'User-Agent': 'alpenexperte.de'}
LA, LO = 47.6705, 11.8544
def km(a, b): p1, p2 = math.radians(LA), math.radians(a); dl = math.radians(b - LO); return 6371*2*math.asin(math.sqrt(math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
os.makedirs('stationen', exist_ok=True)
for u in ['https://static.avalanche.report/weather_stations/stations.geojson', 'https://api.avalanche.report/weather_stations/stations.geojson']:
    try:
        g = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
        out = []
        for f in g['features']:
            lo, la = f['geometry']['coordinates'][:2]; d = km(la, lo)
            if d <= 45: out.append(dict(km=round(d, 1), h=(f['geometry']['coordinates'][2:] or [None])[0], **f['properties']))
        out.sort(key=lambda x: x['km'])
        json.dump(out, open('stationen/avalanche_report.json', 'w'), ensure_ascii=False, indent=1)
        print(u, len(g['features']), 'gesamt')
        for o in out: print(o['km'], o.get('name'), o.get('h'), o.get('operator'), o.get('LWD-Nummer') or o.get('LWD-Region'), sorted(k for k, v in o.items() if isinstance(v, (int, float)) and k not in ('km', 'h')))
        break
    except Exception as ex: print('x', u, ex)
