"""Stündliches Protokoll: Wettermodell (Open-Meteo) gegen Messung (LfU, über /api/brecherspitz).
Hängt eine Zeile an messlog.csv an. Läuft per GitHub Actions auf dem Branch 'messlog'."""
import csv, json, os, sys, urllib.request, datetime as dt

DATEI = sys.argv[1] if len(sys.argv) > 1 else 'messlog.csv'
UA = {'User-Agent': 'alpenexperte.de messlog'}

def hole(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)

jetzt = dt.datetime.now(dt.timezone.utc).replace(minute=0, second=0, microsecond=0)
zeile = {'abruf_utc': jetzt.strftime('%Y-%m-%d %H:%M')}

# Doppelte Stunde vermeiden (mehrere Läufe können sich überschneiden)
if os.path.exists(DATEI):
    with open(DATEI, encoding='utf-8') as f:
        if any(l.startswith(zeile['abruf_utc'] + ',') for l in f):
            print('Stunde schon protokolliert:', zeile['abruf_utc']); sys.exit(0)

# Messung (LfU-Rohdaten, Zeiten in MEZ wie auf gkd.bayern.de)
try:
    m = hole('https://alpenexperte.de/api/brecherspitz')
    for k in ('schnee', 'temperatur', 'wind', 'feuchte'):
        v = (m.get(k) or [None])[0]
        zeile[f'mess_{k}_zeit'] = v['zeit'] if v else ''
        zeile[f'mess_{k}'] = v['wert'] if v else ''
except Exception as e:
    print('Messung fehlgeschlagen:', e)

# Modell: Station Spitzingsee Freiland (1.100 m) und Obere Firstalm (1.375 m)
ORTE = [('spitzingsee', 47.6620, 11.8906, 1100), ('firstalm', 47.6701, 11.8540, 1375)]
url = ('https://api.open-meteo.com/v1/forecast?latitude=' + ','.join(str(o[1]) for o in ORTE)
       + '&longitude=' + ','.join(str(o[2]) for o in ORTE)
       + '&elevation=' + ','.join(str(o[3]) for o in ORTE)
       + '&hourly=snowfall,precipitation,temperature_2m,snow_depth&past_hours=3&forecast_hours=25&timezone=GMT')
try:
    d = hole(url)
    d = d if isinstance(d, list) else [d]
    ziel = jetzt.strftime('%Y-%m-%dT%H:%M')
    for (name, *_), o in zip(ORTE, d):
        h = o['hourly']; i = h['time'].index(ziel)
        zeile[f'{name}_modell_schnee_letzte_std_cm'] = h['snowfall'][i]
        zeile[f'{name}_modell_niederschlag_letzte_std_mm'] = h['precipitation'][i]
        zeile[f'{name}_modell_temp'] = h['temperature_2m'][i]
        sd = h['snow_depth'][i]
        zeile[f'{name}_modell_schneehoehe_cm'] = round(sd * 100) if sd is not None else ''
        zeile[f'{name}_modell_neuschnee_24h_cm'] = round(sum(x or 0 for x in h['snowfall'][i + 1:i + 25]), 1)
except Exception as e:
    print('Modell fehlgeschlagen:', e)

FELDER = ['abruf_utc'] + [f'mess_{k}{s}' for k in ('schnee', 'temperatur', 'wind', 'feuchte') for s in ('_zeit', '')] + \
    [f'{n}_{f}' for n in ('spitzingsee', 'firstalm') for f in ('modell_schnee_letzte_std_cm', 'modell_niederschlag_letzte_std_mm',
     'modell_temp', 'modell_schneehoehe_cm', 'modell_neuschnee_24h_cm')]
neu = not os.path.exists(DATEI)
with open(DATEI, 'a', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FELDER, extrasaction='ignore')
    if neu: w.writeheader()
    w.writerow(zeile)
print(zeile)
