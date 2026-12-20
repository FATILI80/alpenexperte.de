"""Alle offenen Messstationen im Umkreis der Oberen Firstalm: DWD (CDC-Stationslisten aller Produkte) und GeoSphere Austria."""
import json, math, os, re, urllib.request
UA = {'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)'}
LA, LO = 47.6705, 11.8544
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120) as r: return r.read()
def km(a, b): p1, p2 = math.radians(LA), math.radians(a); dl = math.radians(b - LO); return 6371*2*math.asin(math.sqrt(math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
B = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
PROD = ['daily/kl', 'daily/more_precip', 'daily/water_equiv', 'daily/weather_phenomena', 'daily/solar',
        'hourly/air_temperature', 'hourly/precipitation', 'hourly/wind', 'hourly/sun', 'hourly/pressure', 'hourly/visibility', 'hourly/cloudiness', 'hourly/moisture', 'hourly/soil_temperature',
        '10_minutes/air_temperature', '10_minutes/precipitation', '10_minutes/wind', '10_minutes/solar', '10_minutes/extreme_wind',
        'monthly/kl', 'annual/kl']
st = {}
for p in PROD:
    for teil in ('recent', 'now', ''):
        try:
            idx = get(B + p + '/' + (teil + '/' if teil else '')).decode('latin-1')
            f = re.findall(r'href="([^"]*Beschreibung_Stationen[^"]*\.txt)"', idx)
            if not f: continue
            t = get(B + p + '/' + (teil + '/' if teil else '') + f[0]).decode('latin-1').split('\n')[2:]
            for l in t:
                if len(l) < 60: continue
                sid = l[0:5].strip(); von = l[6:14]; bis = l[15:23]; h = float(l[24:38]); la = float(l[39:50]); lo = float(l[51:60]); name = l[61:102].strip()
                d = km(la, lo)
                if d <= 35:
                    e = st.setdefault(sid, dict(id=sid, name=name, h=h, lat=la, lon=lo, km=round(d, 1), prod={}))
                    e['prod'][p + ('/' + teil if teil else '')] = [von, bis]
            break
        except Exception as ex: print('x', p, teil, ex)
L = sorted(st.values(), key=lambda e: e['km'])
os.makedirs('stationen', exist_ok=True); json.dump(L, open('stationen/dwd.json', 'w'), ensure_ascii=False, indent=1)
for e in L:
    aktiv = sorted(set(k.split('/')[0] + '/' + k.split('/')[1] for k, (v, b) in e['prod'].items() if b >= '20261101'))
    print(f"{e['id']} {e['name'][:32]:32s} {e['h']:6.0f} m {e['km']:5.1f} km  aktiv: {', '.join(aktiv)}")
# GeoSphere Austria (TAWES aktuell)
try:
    m = json.loads(get('https://dataset.api.hub.geosphere.at/v1/station/current/tawes-v1-10min/metadata'))
    G = sorted([dict(id=s['id'], name=s['name'], h=s.get('altitude'), km=round(km(s['lat'], s['lon']), 1)) for s in m['stations'] if km(s['lat'], s['lon']) <= 45], key=lambda x: x['km'])
    json.dump(dict(stationen=G, parameter=[p['name'] + ':' + p.get('long_name', '') for p in m.get('parameters', [])]), open('stationen/geosphere.json', 'w'), ensure_ascii=False, indent=1)
    print('GeoSphere:'); [print(' ', g) for g in G]
except Exception as ex: print('GeoSphere fehlgeschlagen', ex)
