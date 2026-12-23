"""Stündliches Zweit-Protokoll (dwdlog.csv): DWD-Vorhersage (MOSMIX über brightsky.dev) für die Messpunkte.
Die Spalten om_* (Open-Meteo) bleiben seit 23.12.2026 leer; das ICON-D2-Modell steht in modelllog.csv. Temperatur gemessen wird an der LWD-Station Brecherspitz (ca. 1.625 m),
die Schneehöhe an Spitzingsee Freiland (1.100 m); Niederschlag an der DWD-Station 04617 Obere Firstalm."""
import csv, json, os, sys, urllib.request, datetime as dt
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
# DWD-Station Obere Firstalm: gemessener Niederschlag der letzten Stunde
try:
    d = hole(f'https://api.brightsky.dev/weather?dwd_station_id=04617&date={iso(jetzt - dt.timedelta(hours=1))}&last_date={iso(jetzt)}')
    w = [x for x in d.get('weather', []) if x.get('precipitation') is not None]
    z['mess_firstalm_nied_1h'] = w[-1]['precipitation'] if w else ''
except Exception as e: print('Station', e)
# Messung Temperatur Brecherspitz
try:
    m = hole('https://alpenexperte.de/api/brecherspitz'); v = (m.get('temperatur') or [None])[0]
    z['mess_brecherspitz_temp_zeit'] = v['zeit'] if v else ''; z['mess_brecherspitz_temp'] = v['wert'] if v else ''
except Exception as e: print('Messung', e)
F = ['abruf_utc', 'mess_brecherspitz_temp_zeit', 'mess_brecherspitz_temp', 'mess_firstalm_nied_1h',
     'dwd_brecherspitze_temp', 'dwd_brecherspitze_temp_24h', 'om_brecherspitze_temp', 'om_brecherspitze_temp_24h',
     'dwd_spitzingsee_temp', 'dwd_spitzingsee_temp_24h', 'dwd_firstalm_temp', 'dwd_firstalm_temp_24h', 'om_firstalm_temp', 'om_firstalm_temp_24h',
     'dwd_brecherspitze_nied_24h', 'dwd_spitzingsee_nied_24h', 'dwd_firstalm_nied_24h', 'om_firstalm_nied_1h']
neu = not os.path.exists(DATEI)
with open(DATEI, 'a', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=F, extrasaction='ignore')
    if neu: w.writeheader()
    w.writerow(z)
print(z)
