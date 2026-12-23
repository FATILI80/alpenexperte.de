"""Stündliches Protokoll: Wettermodell gegen Messung (LfU, über /api/brecherspitz). Modell bis 23.12.2026: Open-Meteo, seitdem GeoSphere Austria (C-LAEF 1 km).
Hängt eine Zeile an messlog.csv an. Läuft per GitHub Actions auf dem Branch 'messlog'."""
import csv, json, os, sys, urllib.request, datetime as dt
import quellen as q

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

# Modell: GeoSphere Austria, C-LAEF 1 km (CC BY 4.0), seit 23.12.2026; davor Open-Meteo (Spalte modell). Schneehöhe rechnet dieses Modell nicht mit.
try:
    lauf, G = q.geosphere('nwp-v2-1h-1km', ['2t', 'tp', 'rain'], start=jetzt.strftime('%Y-%m-%dT%H:%M')); STD = dt.timedelta(hours=1)
    for name in ('spitzingsee', 'firstalm'):
        w = lambda k: G[name].get(jetzt + k * STD); cm = lambda k: q.schnee_cm(w(k), q.temp(name, w(k)))
        r = lambda v, d: '' if v is None else round(v, d)
        zeile[f'{name}_modell_schnee_letzte_std_cm'] = r(cm(0), 2)
        zeile[f'{name}_modell_niederschlag_letzte_std_mm'] = r((w(0) or {}).get('tp'), 2)
        zeile[f'{name}_modell_temp'] = r(q.temp(name, w(0)), 1)
        s = [cm(k) for k in range(1, 25)]; zeile[f'{name}_modell_neuschnee_24h_cm'] = round(sum(s), 1) if all(x is not None for x in s) else ''
    zeile['modell'] = 'GeoSphere C-LAEF'
except Exception as e:
    print('Modell fehlgeschlagen:', e)

FELDER = ['abruf_utc'] + [f'mess_{k}{s}' for k in ('schnee', 'temperatur', 'wind', 'feuchte') for s in ('_zeit', '')] + \
    [f'{n}_{f}' for n in ('spitzingsee', 'firstalm') for f in ('modell_schnee_letzte_std_cm', 'modell_niederschlag_letzte_std_mm',
     'modell_temp', 'modell_schneehoehe_cm', 'modell_neuschnee_24h_cm')] + ['modell']
neu = not os.path.exists(DATEI)
if not neu:  # einmalig: Spalte "modell" ergänzen
    with open(DATEI, encoding='utf-8') as f: r = csv.DictReader(f); alt = list(r); kopf = r.fieldnames or []
    if 'modell' not in kopf:
        with open(DATEI, 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=FELDER, extrasaction='ignore', restval=''); w.writeheader()
            for x in alt: x['modell'] = 'Open-Meteo'; w.writerow(x)
        print('Spalte modell ergänzt:', len(alt), 'Zeilen')
with open(DATEI, 'a', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FELDER, extrasaction='ignore')
    if neu: w.writeheader()
    w.writerow(zeile)
print(zeile)
