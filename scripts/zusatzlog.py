"""Zusatz-Mitschriften auf dem Branch 'messlog' (20.12.2026):
inversion.csv – stündlich gemessene Temperatur Spitzingsee Freiland (1.100 m) und Brecherspitz (ca. 1.625 m), LfU über /api/brecherspitz.
               Zeiten wie auf gkd.bayern.de (MEZ). Fehlende Stunden der letzten Tage werden nachgetragen.
lawine.csv    – Gefahrenstufe des Lawinenwarndienstes Bayern für die Region DE-BY-42 (Bayerische Voralpen Mitte), ein Eintrag pro Tag,
               aus den EAWS-Lageberichten (static.avalanche.report); nur abgeschlossene Tage, fehlende seit 1. November werden nachgetragen.
sonne.csv     – Sonnenscheindauer pro Tag aus dem Wettermodell (Open-Meteo, sunshine_duration) für Obere Firstalm und Spitzingsee.
               Modellwert, keine Messung; Bergschatten ist nicht berücksichtigt. Nur abgeschlossene Tage, die letzten 7 Tage werden nachgetragen (seit 21.12.2026).
staub.csv     – Saharastaub (µg/m³ am Boden) und Aerosol-Dicke (AOD 550 nm) pro Stunde an der Oberen Firstalm aus dem CAMS-Modell
               (Copernicus, mit Satellitendaten angeglichen) über Open-Meteo. Modellwert, keine Messung (seit 23.12.2026).
Aufruf: python3 zusatzlog.py <ordner>"""
import csv, json, os, sys, urllib.request, datetime as dt
ORDNER = sys.argv[1] if len(sys.argv) > 1 else '.'
UA = {'User-Agent': 'alpenexperte.de messlog (Kontakt: siehe Impressum)'}
def hole(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r: return json.load(r)
def vorhanden(datei, spalte):
    if not os.path.exists(datei): return set()
    with open(datei, encoding='utf-8') as f: return {z[spalte] for z in csv.DictReader(f)}
def anhaengen(datei, felder, zeilen):
    neu = not os.path.exists(datei)
    with open(datei, 'a', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=felder)
        if neu: w.writeheader()
        for z in zeilen: w.writerow(z)

# 1) Inversion: gleiche Messstunde an See und Gipfel
try:
    d = hole('https://alpenexperte.de/api/brecherspitz')
    see = {x['zeit']: x['wert'] for x in d.get('temp_see') or []}
    gip = {x['zeit']: x['wert'] for x in d.get('temperatur') or []}
    datei = os.path.join(ORDNER, 'inversion.csv'); da = vorhanden(datei, 'zeit_mez')
    neu = [{'zeit_mez': t, 'spitzingsee_temp': see[t], 'brecherspitz_temp': gip[t], 'differenz_oben_minus_unten': round(gip[t] - see[t], 1)}
           for t in sorted(set(see) & set(gip)) if t not in da]
    anhaengen(datei, ['zeit_mez', 'spitzingsee_temp', 'brecherspitz_temp', 'differenz_oben_minus_unten'], neu)
    print('Inversion: neue Stunden', len(neu))
except Exception as e: print('Inversion fehlgeschlagen:', e)

# 2) Lawinengefahrenstufe pro Tag
STUFE = {'low': 1, 'moderate': 2, 'considerable': 3, 'high': 4, 'very_high': 5}
REGION = 'DE-BY-42'
try:
    datei = os.path.join(ORDNER, 'lawine.csv'); da = vorhanden(datei, 'datum')
    heute = dt.date.today(); start = dt.date(heute.year if heute.month >= 11 else heute.year - 1, 11, 1)
    neu = []
    for i in range((heute - start).days):  # nur abgeschlossene Tage (endgültige Fassung im Archiv)
        tag = (start + dt.timedelta(days=i)).isoformat()
        if tag in da: continue
        j = None
        for sp in ('_de', ''):
            try: j = hole(f'https://static.avalanche.report/eaws_bulletins/{tag}/{tag}-DE-BY{sp}.json'); break
            except Exception: pass
        if not j: continue
        for b in j.get('bulletins') or []:
            if not any(r.get('regionID') == REGION for r in b.get('regions') or []): continue
            werte = [STUFE.get(r.get('mainValue')) for r in b.get('dangerRatings') or []]
            werte = [w for w in werte if w]
            if not werte: continue
            neu.append({'datum': tag, 'stufe_max': max(werte), 'stufe_min': min(werte),
                        'probleme': ' '.join(sorted({p.get('problemType', '') for p in b.get('avalancheProblems') or []})),
                        'veroeffentlicht': b.get('publicationTime', '')})
            break
    anhaengen(datei, ['datum', 'stufe_max', 'stufe_min', 'probleme', 'veroeffentlicht'], neu)
    print('Lawine: neue Tage', len(neu))
except Exception as e: print('Lawine fehlgeschlagen:', e)

# 3) Eigene Beobachtungen an der Alm (Eingabe über /content/beobachtung/, gespeichert in Redis) – vollständige Sicherung als CSV
try:
    d = hole('https://alpenexperte.de/api/beobachtung')
    L = d.get('beobachtungen')
    if isinstance(L, list) and L:
        felder = ['datum', 'nebel', 'neuschnee', 'rodel', 'notiz', 'erfasst']
        with open(os.path.join(ORDNER, 'beobachtung.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=felder, extrasaction='ignore'); w.writeheader()
            for z in L: w.writerow(z)
    print('Beobachtungen gesichert:', len(L or []))
except Exception as e: print('Beobachtungen fehlgeschlagen:', e)

# 4) Sonnenscheindauer pro Tag (Modell, keine Messung)
try:
    datei = os.path.join(ORDNER, 'sonne.csv'); da = vorhanden(datei, 'datum')
    url = ('https://api.open-meteo.com/v1/forecast?latitude=47.6701,47.6620&longitude=11.8540,11.8906&elevation=1375,1100'
           '&daily=sunshine_duration,daylight_duration&past_days=7&forecast_days=1&timezone=Europe%2FBerlin')
    d = hole(url); fa, see = d[0]['daily'], d[1]['daily']
    heute = dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).date().isoformat()
    neu = []
    for i, tag in enumerate(fa['time']):
        if tag >= heute or tag in da: continue
        sf, ss, tl = fa['sunshine_duration'][i], see['sunshine_duration'][i], fa['daylight_duration'][i]
        if sf is None or ss is None: continue
        neu.append({'datum': tag, 'firstalm_sonne_h': round(sf / 3600, 1), 'spitzingsee_sonne_h': round(ss / 3600, 1),
                    'tageslaenge_h': round(tl / 3600, 1) if tl is not None else '', 'quelle': 'Open-Meteo Modell'})
    anhaengen(datei, ['datum', 'firstalm_sonne_h', 'spitzingsee_sonne_h', 'tageslaenge_h', 'quelle'], neu)
    print('Sonne: neue Tage', len(neu))
except Exception as e: print('Sonne fehlgeschlagen:', e)

# 5) Saharastaub und Aerosol pro Stunde (CAMS-Modell mit Satellitendaten, über Open-Meteo Air Quality; keine Messung an der Alm)
try:
    datei = os.path.join(ORDNER, 'staub.csv'); da = vorhanden(datei, 'zeit')
    url = ('https://air-quality-api.open-meteo.com/v1/air-quality?latitude=47.6701&longitude=11.8540'
           '&hourly=dust,aerosol_optical_depth&past_days=3&forecast_days=1&timezone=Europe%2FBerlin')
    h = hole(url)['hourly']
    jetzt = dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).strftime('%Y-%m-%dT%H:%M')
    neu = []
    for i, t in enumerate(h['time']):
        if t >= jetzt or t in da: continue
        s, a = h['dust'][i], h['aerosol_optical_depth'][i]
        if s is None and a is None: continue
        neu.append({'zeit': t, 'staub_ugm3': '' if s is None else s, 'aod_550': '' if a is None else a, 'quelle': 'CAMS über Open-Meteo'})
    anhaengen(datei, ['zeit', 'staub_ugm3', 'aod_550', 'quelle'], neu)
    print('Staub: neue Stunden', len(neu))
except Exception as e: print('Staub fehlgeschlagen:', e)
