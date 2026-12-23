"""Stündliches Vergleichs-Protokoll (dwdlog.csv): Vorhersagen gegen Messung, damit sich die Modelle fair vergleichen lassen. Zeile = volle Stunde in UTC.
Messung: Temperatur LWD-Stationen Brecherspitz (ca. 1.625 m) und Spitzingsee Freiland (1.100 m), Niederschlag DWD-Station 04617 Obere Firstalm.
Vorhersage: gs_ = GeoSphere Austria C-LAEF 1 km (seit 23.12.2026), inca_ = GeoSphere INCA (für die nächste volle Stunde), dwd_ = DWD-Punktvorhersage MOSMIX,
om_ = Open-Meteo (nur bis 23.12.2026). *_24h = Vorhersage für dieselbe Stunde am nächsten Tag, *_1h = Summe der letzten Stunde.
Messwerte erscheinen erst mit Verzögerung: Die Spalten mess_ bleiben zunächst leer und werden in den folgenden Läufen für die richtige Stunde nachgetragen.
Korrektur am 23.12.2026: Vorher stand in mess_firstalm_nied_1h die DWD-Vorhersage für die laufende Stunde statt der Messung (jetzt in dwd_firstalm_nied_1h),
und die gemessene Temperatur war um eine Stunde verschoben (MEZ statt UTC). Beides ist für alle alten Zeilen berichtigt."""
import csv, os, sys, urllib.parse, datetime as dt
import quellen as q
DATEI = sys.argv[1] if len(sys.argv) > 1 else 'dwdlog.csv'
STD = dt.timedelta(hours=1); TAG = dt.timedelta(hours=24)
jetzt = dt.datetime.now(q.UTC).replace(minute=0, second=0, microsecond=0)
H = lambda t: t.strftime('%Y-%m-%d %H:%M')
U = lambda s: dt.datetime.strptime(s, '%Y-%m-%d %H:%M').replace(tzinfo=q.UTC)
leer = lambda v: v is None or v == ''
ALT = ['abruf_utc', 'mess_brecherspitz_temp_zeit', 'mess_brecherspitz_temp', 'mess_firstalm_nied_1h',
       'dwd_brecherspitze_temp', 'dwd_brecherspitze_temp_24h', 'om_brecherspitze_temp', 'om_brecherspitze_temp_24h',
       'dwd_spitzingsee_temp', 'dwd_spitzingsee_temp_24h', 'dwd_firstalm_temp', 'dwd_firstalm_temp_24h', 'om_firstalm_temp', 'om_firstalm_temp_24h',
       'dwd_brecherspitze_nied_24h', 'dwd_spitzingsee_nied_24h', 'dwd_firstalm_nied_24h', 'om_firstalm_nied_1h']
NEU = ['dwd_firstalm_nied_1h', 'mess_spitzingsee_temp', 'gs_lauf'] + [f'gs_{o}_temp{e}' for o in q.ORTE for e in ('', '_24h')] + ['gs_firstalm_nied_24h'] + \
      [f'gs_{o}_{f}' for o in ('firstalm', 'spitzingsee') for f in ('nied_1h', 'regen_1h', 'sonne_min', 'neuschnee_24h_cm', 'neuschnee_24h_unten_cm', 'neuschnee_24h_oben_cm')] + \
      [f'inca_{o}_temp_1h' for o in q.ORTE]
FELDER = ALT + NEU
Z, kopf = [], []
if os.path.exists(DATEI):
    with open(DATEI, encoding='utf-8') as f: r = csv.DictReader(f); Z = list(r); kopf = r.fieldnames or []
# Messreihe beider Stationen, Zeit in MEZ wie auf gkd.bayern.de -> UTC (eigene Mitschrift inversion.csv plus die letzten Stunden direkt)
GIP, SEE = {}, {}
mez = lambda s: dt.datetime.strptime(s[:16], '%Y-%m-%dT%H:%M').replace(tzinfo=q.UTC) - STD
inv = os.path.join(os.path.dirname(DATEI) or '.', 'inversion.csv')
if os.path.exists(inv):
    for x in csv.DictReader(open(inv, encoding='utf-8')): GIP[mez(x['zeit_mez'])] = x['brecherspitz_temp']; SEE[mez(x['zeit_mez'])] = x['spitzingsee_temp']
try:
    m = q.hole('https://alpenexperte.de/api/brecherspitz')
    for x in m.get('temperatur') or []: GIP.setdefault(mez(x['zeit']), x['wert'])
    for x in m.get('temp_see') or []: SEE.setdefault(mez(x['zeit']), x['wert'])
except Exception as e: print('Messung LfU', e)
# Einmalige Umstellung der alten Zeilen (siehe Korrektur oben)
if Z and 'dwd_firstalm_nied_1h' not in kopf:
    for z in Z:
        if not leer(z.get('mess_brecherspitz_temp_zeit')) and not leer(z.get('mess_brecherspitz_temp')): GIP.setdefault(mez(z['mess_brecherspitz_temp_zeit']), z['mess_brecherspitz_temp'])
    for z in Z: z['dwd_firstalm_nied_1h'] = z.get('mess_firstalm_nied_1h', ''); z['mess_firstalm_nied_1h'] = ''; z['mess_brecherspitz_temp'] = ''; z['mess_brecherspitz_temp_zeit'] = ''
    print('Umstellung:', len(Z), 'alte Zeilen berichtigt')
da = {z['abruf_utc'] for z in Z}
if H(jetzt) not in da:
    z = {'abruf_utc': H(jetzt)}
    # DWD MOSMIX: nur echte Vorhersagewerte (Bright Sky mischt sonst Messwerte darunter)
    iso = lambda t: t.strftime('%Y-%m-%dT%H:%M:%S+00:00')
    for name, wmo in [('brecherspitze', 'Z931'), ('spitzingsee', 'Z932'), ('firstalm', 'P966')]:
        try:
            d = q.hole('https://api.brightsky.dev/weather?' + urllib.parse.urlencode({'wmo_station_id': wmo, 'date': iso(jetzt), 'last_date': iso(jetzt + TAG)}))
            art = {s['id']: s.get('observation_type') for s in d.get('sources', [])}; W = {q.zeit(w['timestamp']): w for w in d.get('weather', [])}
            def wert(t, k):
                w = W.get(t); v = w.get(k) if w else None
                return v if v is not None and art.get((w.get('fallback_source_ids') or {}).get(k, w.get('source_id'))) == 'forecast' else ''
            z[f'dwd_{name}_temp'] = wert(jetzt, 'temperature'); z[f'dwd_{name}_temp_24h'] = wert(jetzt + TAG, 'temperature'); z[f'dwd_{name}_nied_24h'] = wert(jetzt + TAG, 'precipitation')
            if name == 'firstalm': z['dwd_firstalm_nied_1h'] = wert(jetzt, 'precipitation')
        except Exception as e: print('DWD', name, e)
    # GeoSphere: Hauptlauf, Spannen, Kurzfrist
    G = {}
    try:
        lauf, G = q.geosphere('nwp-v2-1h-1km', ['2t', 'tp', 'rain', 'snowlmt', 'sund'], start=jetzt.strftime('%Y-%m-%dT%H:%M')); z['gs_lauf'] = lauf[:16]
        for o in q.ORTE:
            z[f'gs_{o}_temp'] = q.temp(o, G[o].get(jetzt)); z[f'gs_{o}_temp_24h'] = q.temp(o, G[o].get(jetzt + TAG))
        z['gs_firstalm_nied_24h'] = (G['firstalm'].get(jetzt + TAG) or {}).get('tp')
        for o in ('firstalm', 'spitzingsee'):
            w = G[o].get(jetzt) or {}; z[f'gs_{o}_nied_1h'] = w.get('tp'); z[f'gs_{o}_regen_1h'] = w.get('rain'); z[f'gs_{o}_sonne_min'] = None if w.get('sund') is None else round(w['sund'] / 60, 1)
            s = [q.schnee_cm(G[o].get(jetzt + k * STD), q.temp(o, G[o].get(jetzt + k * STD))) for k in range(1, 25)]
            z[f'gs_{o}_neuschnee_24h_cm'] = round(sum(s), 1) if all(x is not None for x in s) else None
    except Exception as e: print('GeoSphere', e)
    try:
        _, E = q.geosphere('ensemble-v2-1h-1km', ['tp_p10', 'tp_p90', 'snowlmt_p10', 'snowlmt_p90'])
        for o in ('firstalm', 'spitzingsee'):
            w = [E[o].get(jetzt + k * STD) for k in range(1, 25)]; h = q.ORTE[o][2]; m = z.get(f'gs_{o}_neuschnee_24h_cm')
            if all(w) and m is not None:
                z[f'gs_{o}_neuschnee_24h_unten_cm'] = round(min(m, sum((x['tp_p10'] or 0) * q.anteil(x['snowlmt_p90'], h) * 0.7 for x in w)), 1)
                z[f'gs_{o}_neuschnee_24h_oben_cm'] = round(max(m, sum((x['tp_p90'] or 0) * q.anteil(x['snowlmt_p10'], h) * 0.7 for x in w)), 1)
    except Exception as e: print('Ensemble', e)
    try:
        _, I = q.geosphere('nowcast-v1-15min-1km', ['t2m'])
        for o in q.ORTE: z[f'inca_{o}_temp_1h'] = q.temp(o, I[o].get(jetzt + STD), 4, 't2m')
    except Exception as e: print('INCA', e)
    Z.append(z)
else: print('Stunde schon da')
# Messwerte nachtragen, sobald sie da sind
offen = [z for z in Z if leer(z.get('mess_firstalm_nied_1h')) and jetzt - U(z['abruf_utc']) < dt.timedelta(days=10)]
if offen:
    N = {}
    try: N = q.station_10min()
    except Exception as e: print('Station 10 min', e)
    try: N.update(q.station_niederschlag(U(offen[0]['abruf_utc']), jetzt))
    except Exception as e: print('Station', e)
    for z in offen: z['mess_firstalm_nied_1h'] = N.get(U(z['abruf_utc']), '')
for z in Z:
    t = U(z['abruf_utc'])
    if leer(z.get('mess_brecherspitz_temp')) and t in GIP: z['mess_brecherspitz_temp'] = GIP[t]; z['mess_brecherspitz_temp_zeit'] = (t + STD).strftime('%Y-%m-%dT%H:%M')
    if leer(z.get('mess_spitzingsee_temp')) and t in SEE: z['mess_spitzingsee_temp'] = SEE[t]
# Lücken im GeoSphere-Teil der letzten 15 Stunden aus älteren Läufen füllen (jeweils der neueste Lauf, der damals schon fertig war)
luecke = [z for z in Z if leer(z.get('gs_firstalm_temp')) and dt.timedelta(0) <= jetzt - U(z['abruf_utc']) <= dt.timedelta(hours=15)]
if luecke:
    L = []
    for off in range(1, 6):
        try: ref, G = q.geosphere('nwp-v2-1h-1km', ['2t', 'tp', 'rain', 'sund'], forecast_offset=off, start=(jetzt - dt.timedelta(hours=18)).strftime('%Y-%m-%dT%H:%M')); L.append((q.zeit(ref), G))
        except Exception as e: print('Lücke, Lauf', off, e)
    n = 0
    for z in luecke:
        t = U(z['abruf_utc'])
        for ref, G in sorted(L, key=lambda x: x[0], reverse=True):
            if ref > t - 2 * STD: continue
            z['gs_lauf'] = ref.strftime('%Y-%m-%dT%H:%M'); n += 1
            for o in q.ORTE: z[f'gs_{o}_temp'] = q.temp(o, G[o].get(t))
            for o in ('firstalm', 'spitzingsee'):
                w = G[o].get(t) or {}; z[f'gs_{o}_nied_1h'] = w.get('tp'); z[f'gs_{o}_regen_1h'] = w.get('rain'); z[f'gs_{o}_sonne_min'] = None if w.get('sund') is None else round(w['sund'] / 60, 1)
            break
    print('GeoSphere nachgetragen:', n, 'von', len(luecke))
with open(DATEI + '.neu', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FELDER, extrasaction='ignore', restval='', lineterminator='\n'); w.writeheader()
    for z in sorted(Z, key=lambda z: z['abruf_utc']): w.writerow({k: '' if z.get(k) is None else z.get(k) for k in FELDER})
os.replace(DATEI + '.neu', DATEI)
print(Z[-1])
