"""Zusatz-Mitschriften auf dem Branch 'messlog' (20.12.2026):
inversion.csv – stündlich gemessene Temperatur Spitzingsee Freiland (1.100 m) und Brecherspitz (ca. 1.625 m), LfU über /api/brecherspitz.
               Zeiten wie auf gkd.bayern.de (MEZ). Fehlende Stunden der letzten Tage werden nachgetragen.
lawine.csv    – Gefahrenstufe des Lawinenwarndienstes Bayern für die Region DE-BY-42 (Bayerische Voralpen Mitte), ein Eintrag pro Tag,
               aus den EAWS-Lageberichten (static.avalanche.report); nur abgeschlossene Tage, fehlende seit 1. November werden nachgetragen.
sonne.csv     – Sonnenscheindauer pro Tag aus dem Wettermodell (bis 23.12.2026 Open-Meteo, seitdem DWD ICON-D2) für Obere Firstalm und Spitzingsee.
               Modellwert, keine Messung; Bergschatten ist nicht berücksichtigt. Nur abgeschlossene Tage, fehlende der letzten Tage werden nachgetragen (seit 21.12.2026).
staub.csv     – Saharastaub an der Oberen Firstalm aus dem DWD-Staubmodell ICON-ART-EU (seit 23.12.2026), je Tag: Höchstwert am Boden, optische Dicke, mit Niederschlag ausgewaschen.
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

# 4) Sonnenscheindauer pro Tag (Modell, keine Messung) und 5) Saharastaub, beides aus unserer DWD-Auswertung (vorhersage.py)
try:
    import math
    v = hole('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/vorhersage/vorhersage.json')
    MEZ = dt.timezone(dt.timedelta(hours=1)); tag_von = lambda t: dt.datetime.fromtimestamp(t * 3600, MEZ).date().isoformat()
    heute = dt.datetime.now(MEZ).date().isoformat()
    datei = os.path.join(ORDNER, 'sonne.csv'); da = vorhanden(datei, 'datum'); S = {}
    for ort in ('firstalm', 'spitzingsee'):
        for i, x in enumerate(v['punkte'][ort]['so']):
            if x is not None: S.setdefault(tag_von(v['t0'] + i), {}).setdefault(ort, []).append(x)
    neu = []
    for tag, o in sorted(S.items()):
        if tag >= heute or tag in da or any(len(o.get(k, [])) < 24 for k in ('firstalm', 'spitzingsee')): continue
        n = dt.date.fromisoformat(tag).timetuple().tm_yday; dek = math.radians(-23.44) * math.cos(2 * math.pi * (n + 10) / 365.25)
        tl = 24 / math.pi * math.acos(max(-1, min(1, (math.sin(math.radians(-0.833)) - math.sin(math.radians(47.67)) * math.sin(dek)) / (math.cos(math.radians(47.67)) * math.cos(dek)))))
        neu.append({'datum': tag, 'firstalm_sonne_h': round(sum(o['firstalm']) / 60, 1), 'spitzingsee_sonne_h': round(sum(o['spitzingsee']) / 60, 1), 'tageslaenge_h': round(tl, 1), 'quelle': 'DWD ICON-D2 Modell'})
    anhaengen(datei, ['datum', 'firstalm_sonne_h', 'spitzingsee_sonne_h', 'tageslaenge_h', 'quelle'], neu); print('Sonne: neue Tage', len(neu))
    st = v.get('staub')
    if st:   # je Modell-Lauf (00 UTC) eine Zeile: Höchstwerte der ersten 24 Stunden
        datei = os.path.join(ORDNER, 'staub.csv'); da = vorhanden(datei, 'datum') if os.path.exists(datei) and 'aod_max' in open(datei).readline() else None
        if da is None: os.path.exists(datei) and os.rename(datei, datei + '.alt'); da = set()
        tag = st['lauf'][:10]
        if tag not in da:
            anhaengen(datei, ['datum', 'boden_max_ug_m3', 'aod_max', 'nass_24h_mg_m2', 'quelle'], [{'datum': tag, 'boden_max_ug_m3': max(x or 0 for x in st['boden_ug'][:9]), 'aod_max': max(x or 0 for x in st['aod'][:9]), 'nass_24h_mg_m2': st['nass_mg_summe'][8], 'quelle': 'DWD ICON-ART-EU'}])
            print('Staub: neuer Tag', tag)
    # Spanne aus 20 Vorhersagen (ICON-D2-EPS): je Lauf und Vorhersagetag eine Zeile, damit sich später prüfen lässt, wie oft die Spanne stimmt
    e = v.get('eps')
    if e:
        datei = os.path.join(ORDNER, 'spanne.csv'); da = vorhanden(datei, 'schluessel'); neu = []
        for t in e['tage']:
            k = e['lauf'] + '|' + t['tag']
            if k not in da: neu.append({'schluessel': k, 'lauf_utc': e['lauf'], 'tag': t['tag'], **{f'{n}_{p}': t[n][i] for n in ('schnee_cm', 'nied_mm', 'tmin', 'tmax') for i, p in enumerate(('p10', 'p50', 'p90'))}, 'n': e['n']})
        anhaengen(datei, ['schluessel', 'lauf_utc', 'tag'] + [f'{n}_{p}' for n in ('schnee_cm', 'nied_mm', 'tmin', 'tmax') for p in ('p10', 'p50', 'p90')] + ['n'], neu); print('Spanne: neue Zeilen', len(neu))
    w = v.get('snow4')
    if w and w.get('wasser_mm') is not None:
        datei = os.path.join(ORDNER, 'schneewasser.csv')
        if w['datum'] not in vorhanden(datei, 'datum'): anhaengen(datei, ['datum', 'hoehe_cm', 'wasser_mm', 'quelle'], [{**w, 'quelle': 'DWD SNOW4, Rasterfeld 0,6 km neben der Alm (1.360 m)'}])
except Exception as e: print('Sonne/Staub fehlgeschlagen:', e)
