"""Hebt morgens und abends die stündliche Vorhersage auf (Branch messlog, stundenvorhersage.csv).

Zweck: im Winterbericht prüfen, ob Niederschlag zur vorhergesagten Stunde kam, nicht nur ob er kam.
Aufruf: python3 stundenlog.py <ordner>
Je Tag höchstens zwei Sätze: "morgens" (05 bis 09 UTC) und "abends" (17 bis 21 UTC), je 48 Stunden voraus.
Quelle: vorhersage.json im Branch "vorhersage" (DWD, ICON-D2/ICON-EU, CC BY 4.0).
"""
import csv
import datetime as dt
import json
import os
import sys
import urllib.request

URL = 'https://raw.githubusercontent.com/FATILI80/alpenexperte.de/vorhersage/vorhersage.json'
PUNKTE = ('firstalm', 'spitzingsee')
WERTE = ('t', 'rr', 'sn', 'sg', 'bo', 'ws')
KOPF = ['tag', 'satz', 'erzeugt_utc', 'lauf_d2_utc', 'punkt', 'stunde_utc', 'temp', 'nied_1h_mm', 'schnee_1h_mm_wasser',
        'schneefallgrenze_m', 'boe_kmh', 'wind_kmh']
STUNDEN = 48


def satz(jetzt):
    if 5 <= jetzt.hour <= 9:
        return 'morgens'
    if 17 <= jetzt.hour <= 21:
        return 'abends'
    return None


def zeilen(v, jetzt, name):
    t0 = v['t0']
    start = int(jetzt.timestamp() // 3600) - t0
    aus = []
    for punkt in PUNKTE:
        p = v['punkte'][punkt]
        for i in range(max(start, 0), min(start + STUNDEN, len(p['t']))):
            stunde = dt.datetime.fromtimestamp((t0 + i) * 3600, dt.timezone.utc).strftime('%Y-%m-%dT%H:00')
            aus.append([jetzt.strftime('%Y-%m-%d'), name, v['erzeugt'], v['laeufe']['icon_d2'], punkt, stunde]
                       + [p[w][i] for w in WERTE])
    return aus


def main(ordner, jetzt=None, quelle=None):
    jetzt = jetzt or dt.datetime.now(dt.timezone.utc)
    name = satz(jetzt)
    if not name:
        return print('Stundenvorhersage: nicht die Zeit dafür')
    pfad = os.path.join(ordner, 'stundenvorhersage.csv')
    tag = jetzt.strftime('%Y-%m-%d')
    neu = not os.path.exists(pfad)
    if not neu:
        with open(pfad, encoding='utf8') as f:
            if any(z[:2] == [tag, name] for z in csv.reader(f)):
                return print('Stundenvorhersage: schon gesichert')
    v = quelle or json.load(urllib.request.urlopen(URL, timeout=60))
    alter = jetzt - dt.datetime.strptime(v['erzeugt'], '%Y-%m-%dT%H:%MZ').replace(tzinfo=dt.timezone.utc)
    if alter > dt.timedelta(hours=4):
        return print('Stundenvorhersage: Datenstand zu alt, nächste Stunde erneut')
    z = zeilen(v, jetzt, name)
    with open(pfad, 'a', encoding='utf8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        if neu:
            w.writerow(KOPF)
        w.writerows(z)
    print('Stundenvorhersage gesichert:', tag, name, len(z), 'Zeilen')


if __name__ == '__main__':
    main(sys.argv[1])
