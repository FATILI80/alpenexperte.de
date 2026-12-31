"""Stündliches Zweit-Protokoll (dwdlog.csv): DWD-Vorhersage (MOSMIX über brightsky.dev) für die Messpunkte.
Die Spalten om_* (Open-Meteo) bleiben seit 23.12.2026 leer; das ICON-D2-Modell steht in modelllog.csv. Temperatur gemessen wird an der LWD-Station Brecherspitz (ca. 1.625 m),
die Schneehöhe an Spitzingsee Freiland (1.100 m); Niederschlag an der DWD-Station 04617 Obere Firstalm."""
import csv, json, os, sys, urllib.request, datetime as dt
VERSATZ = range(10, 70, 10)  # 10-Minuten-Werte H-60 bis H-10 ergeben den amtlichen Stundenwert H (geprüft am 31.12.2026)
DATEI = sys.argv[1] if len(sys.argv) > 1 else 'dwdlog.csv'
UA = {'User-Agent': 'alpenexperte.de dwdlog'}
def hole(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r: return json.load(r)
jetzt = dt.datetime.now(dt.timezone.utc).replace(minute=0, second=0, microsecond=0)
z = {'abruf_utc': jetzt.strftime('%Y-%m-%d %H:%M')}
if os.path.exists(DATEI) and any(l.startswith(z['abruf_utc'] + ',') for l in open(DATEI, encoding='utf-8')): print('schon da'); sys.exit(0)
iso = lambda t: t.strftime('%Y-%m-%dT%H:%M:%S+00:00')
# DWD MOSMIX: Wert für jetzt und für in 24 Stunden
for name, wmo in [('brecherspitze', 'Z931'), ('spitzingsee', 'Z932'), ('firstalm', 'P966')]:
    try:
        d = hole(f'https://api.brightsky.dev/weather?wmo_station_id={wmo}&date={iso(jetzt)}&last_date={iso(jetzt + dt.timedelta(hours=24))}')
        W = {w['timestamp'][:13]: w for w in d.get('weather', [])}
        a, b = W.get(iso(jetzt)[:13]), W.get(iso(jetzt + dt.timedelta(hours=24))[:13])
        z[f'dwd_{name}_temp'] = a['temperature'] if a and a.get('temperature') is not None else ''
        z[f'dwd_{name}_temp_24h'] = b['temperature'] if b and b.get('temperature') is not None else ''
        z[f'dwd_{name}_nied_24h'] = b['precipitation'] if b and b.get('precipitation') is not None else ''
    except Exception as e: print('DWD', name, e)
# Bright Sky liefert für die laufenden Stunden der Station 04617 keine Messung, sondern stillschweigend die Vorhersage MOSMIX. Bis 31.12.2026 stand sie fälschlich als Messwert
# im Protokoll. Sie steht jetzt unter eigenem Namen in dwd_firstalm_nied_1h, gemessen wird direkt aus den 10-Minuten-Werten der Station.
try:
    d = hole(f'https://api.brightsky.dev/weather?wmo_station_id=P966&date={iso(jetzt)}&last_date={iso(jetzt)}')
    art = {q['id']: q['observation_type'] for q in d.get('sources', [])}; w = [x for x in d.get('weather', []) if x.get('precipitation') is not None and art.get(x['source_id']) == 'forecast']
    z['dwd_firstalm_nied_1h'] = w[-1]['precipitation'] if w else ''
except Exception as e: print('MOSMIX Niederschlag', e)
def messung():
    """Gemessener Niederschlag je Stunde (Ende der Stunde, Weltzeit) aus den letzten 24 Stunden: {'2026-12-31 14:00': 3.4}; nur volle Stunden mit sechs Werten, sonst ''. Dazu der Beginn des Fensters."""
    Z = hole('https://alpenexperte.de/api/firstalm').get('zehn') or []
    M = {dt.datetime.fromisoformat(x['t'].replace('Z', '+00:00')): x['mm'] for x in Z}
    if not M: return {}
    st, h = {}, min(M).replace(minute=0) + dt.timedelta(hours=2)
    while h <= jetzt:
        w = [M.get(h - dt.timedelta(minutes=m)) for m in VERSATZ]
        st[h.strftime('%Y-%m-%d %H:%M')] = round(sum(w), 2) if None not in w else ''; h += dt.timedelta(hours=1)
    return st
# Messung Temperatur Brecherspitz
try:
    m = hole('https://alpenexperte.de/api/brecherspitz'); v = (m.get('temperatur') or [None])[0]
    z['mess_brecherspitz_temp_zeit'] = v['zeit'] if v else ''; z['mess_brecherspitz_temp'] = v['wert'] if v else ''
except Exception as e: print('Messung', e)
F = ['abruf_utc', 'mess_brecherspitz_temp_zeit', 'mess_brecherspitz_temp', 'mess_firstalm_nied_1h',
     'dwd_brecherspitze_temp', 'dwd_brecherspitze_temp_24h', 'om_brecherspitze_temp', 'om_brecherspitze_temp_24h',
     'dwd_spitzingsee_temp', 'dwd_spitzingsee_temp_24h', 'dwd_firstalm_temp', 'dwd_firstalm_temp_24h', 'om_firstalm_temp', 'om_firstalm_temp_24h',
     'dwd_brecherspitze_nied_24h', 'dwd_spitzingsee_nied_24h', 'dwd_firstalm_nied_24h', 'om_firstalm_nied_1h', 'dwd_firstalm_nied_1h']
zeilen = list(csv.DictReader(open(DATEI, encoding='utf-8', newline=''))) if os.path.exists(DATEI) else []
zeilen.append(z)
try: M = messung()
except Exception as e: M = {}; print('Station', e)
for r in zeilen[-30:]:  # die Station meldet mit rund 30 Minuten Verzug: letzte Stunden nachtragen
    if r['abruf_utc'] in M: r['mess_firstalm_nied_1h'] = M[r['abruf_utc']]
with open(DATEI + '.neu', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=F, extrasaction='ignore', restval=''); w.writeheader(); w.writerows(zeilen)
os.replace(DATEI + '.neu', DATEI)
print(z)
