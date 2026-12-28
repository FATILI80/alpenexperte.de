"""Stündliches Protokoll: Messung (LfU, über /api/brecherspitz) nach messlog.csv und dazu unsere Vorhersage aus DWD-Modelldaten nach modelllog.csv.
Bis 23.12.2026 stand das Modell (Open-Meteo) direkt in messlog.csv; diese Spalten bleiben seitdem leer.
Hängt je eine Zeile an. Läuft per GitHub Actions auf dem Branch 'messlog'."""
import csv, json, os, sys, time, urllib.request, datetime as dt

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
    for v in range(3):  # Quelle kurz weg: frisch (am Zwischenspeicher vorbei) noch einmal versuchen
        if m.get('temperatur') and m.get('wind') and m.get('schnee') and not m.get('aus_aufzeichnung'): break
        time.sleep(60); m = hole(f'https://alpenexperte.de/api/brecherspitz?frisch={int(time.time())}')
    for k in m.get('aus_aufzeichnung') or []: m[k] = []  # eigene Aufzeichnung nicht noch einmal als Messung eintragen
    for k in ('schnee', 'temperatur', 'wind', 'feuchte'):
        v = (m.get(k) or [None])[0]
        zeile[f'mess_{k}_zeit'] = v['zeit'] if v else ''
        zeile[f'mess_{k}'] = v['wert'] if v else ''
except Exception as e:
    print('Messung fehlgeschlagen:', e)

# Modell: unsere Vorhersage aus ICON-D2 (Branch "vorhersage", siehe vorhersage.py) -> eigene Datei modelllog.csv
try:
    v = hole('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/vorhersage/vorhersage.json')
    i = int(jetzt.timestamp() // 3600) - v['t0']; m = {'abruf_utc': zeile['abruf_utc'], 'lauf_utc': v['laeufe']['icon_d2']}
    for ort, h in (('spitzingsee', 1100), ('firstalm', 1375), ('brecherspitz', 1625)):
        p = v['punkte'][ort]; k = (p['modellhoehe'] - h) * 0.0065
        t = lambda j: '' if p['t'][j] is None else round(p['t'][j] + k, 1)
        summe = lambda f: round(sum(x or 0 for x in p[f][i + 1:i + 25]), 1)
        m.update({f'{ort}_temp': t(i), f'{ort}_temp_24h': t(i + 24), f'{ort}_nied_1h_mm': p['rr'][i], f'{ort}_schnee_1h_mm': p['sn'][i], f'{ort}_schneehoehe_cm': '' if p['sh'][i] is None else round(p['sh'][i] * 100, 1),
                  f'{ort}_nied_24h_mm': summe('rr'), f'{ort}_schnee_24h_mm': summe('sn'), f'{ort}_boe_kmh': p['bo'][i], f'{ort}_schneefallgrenze_m': p['sg'][i]})
    D2 = os.path.join(os.path.dirname(DATEI) or '.', 'modelllog.csv'); neu = not os.path.exists(D2)
    with open(D2, 'a', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(m))
        if neu: w.writeheader()
        w.writerow(m)
    print(m)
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
