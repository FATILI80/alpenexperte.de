"""Gemeinsame Abrufe der freien Wetterquellen für die stündlichen Mitschriften (seit 23.12.2026, ersetzt Open-Meteo).
GeoSphere Austria (CC BY 4.0): Modell C-LAEF AlpeAdria 1 km, Ensemble aus 17 Läufen, Analyse/Kurzfrist INCA. https://data.hub.geosphere.at
Deutscher Wetterdienst (CC BY 4.0) über brightsky.dev: Punktvorhersage MOSMIX und Messwerte der Station 04617 Obere Firstalm.
Alle Zeiten in UTC."""
import json, math, urllib.request, urllib.parse, datetime as dt
UA = {'User-Agent': 'alpenexperte.de/1.0 (https://alpenexperte.de/impressum.html)'}
UTC = dt.timezone.utc
def hole(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r: return json.load(r)
def zeit(s): return dt.datetime.fromisoformat(s.replace('Z', '+00:00')).astimezone(UTC)
GS = 'https://dataset.api.hub.geosphere.at/v1/timeseries/forecast/'
# Name -> Breite, Länge, Höhe der Messstelle, Modellhöhe C-LAEF, Modellhöhe INCA (jeweils nächste Gitterzelle)
ORTE = {'brecherspitz': (47.6785, 11.8690, 1625, 1344, 1392), 'spitzingsee': (47.6620, 11.8906, 1100, 1173, 1255), 'firstalm': (47.6701, 11.8540, 1375, 1463, 1360)}
def geosphere(satz, parameter, **extra):
    """-> (Lauf, {ort: {zeit: {parameter: wert}}})"""
    q = [('parameters', ','.join(parameter)), ('output_format', 'geojson')] + list(extra.items()) + [('lat_lon', f'{o[0]},{o[1]}') for o in ORTE.values()]
    d = hole(GS + satz + '?' + urllib.parse.urlencode(q)); T = [zeit(t) for t in d['timestamps']]; aus = {}
    for n, f in zip(ORTE, d['features']):
        p = f['properties']['parameters']; aus[n] = {t: {k: p[k]['data'][i] for k in p} for i, t in enumerate(T)}
    return d.get('reference_time', ''), aus
def temp(ort, w, spalte=3, feld='2t'):
    """Modelltemperatur auf die Höhe der Messstelle umgerechnet (0,65 °C je 100 m)"""
    v = (w or {}).get(feld); return None if v is None else round(v + 0.0065 * (ORTE[ort][spalte] - ORTE[ort][2]), 1)
def schnee_cm(w, t):
    """Neuschnee in cm: fester Niederschlag (gesamt minus Regen, also Schnee und Graupel) mal 0,7 cm je mm; über +2 °C null"""
    if not w or w.get('tp') is None or w.get('rain') is None: return None
    return 0.0 if t is not None and t > 2 else max(0.0, w['tp'] - w['rain']) * 0.7
def anteil(grenze, hoehe): return 0.0 if grenze is None else max(0.0, min(1.0, (hoehe + 100 - grenze) / 200))
def station_niederschlag(von, bis):
    """Gemessener Stundenniederschlag DWD-Station 04617 Obere Firstalm. Nur echte Messwerte: Bright Sky füllt fehlende Stunden sonst mit der Vorhersage auf."""
    iso = lambda t: t.strftime('%Y-%m-%dT%H:%M:%S+00:00')
    d = hole('https://api.brightsky.dev/weather?' + urllib.parse.urlencode({'dwd_station_id': '04617', 'date': iso(von), 'last_date': iso(bis)}))
    art = {s['id']: s.get('observation_type') for s in d.get('sources', [])}; aus = {}
    for w in d.get('weather', []):
        q = (w.get('fallback_source_ids') or {}).get('precipitation', w.get('source_id'))
        if w.get('precipitation') is not None and art.get(q) in ('historical', 'current'): aus[zeit(w['timestamp'])] = w['precipitation']
    return aus
def station_10min():
    """Heutige 10-Minuten-Werte derselben Station (über unseren Baustein /api/firstalm), auf volle Stunden summiert; nur vollständige Stunden."""
    d = hole('https://alpenexperte.de/api/firstalm'); S = {}
    for x in d.get('zehn') or []:
        t = zeit(x['t']); e = t if t.minute == 0 else t.replace(minute=0) + dt.timedelta(hours=1); S.setdefault(e, []).append(x['mm'])
    return {t: round(sum(v), 2) for t, v in S.items() if len(v) == 6 and all(x is not None for x in v)}
def tageslaenge(tag, breite=47.67):
    """Tageslänge in Stunden (Sonnenmitte bei -0,833 Grad), Näherung auf wenige Minuten"""
    n = tag.timetuple().tm_yday; dek = math.radians(-23.44) * math.cos(2 * math.pi / 365.24 * (n + 10) + 2 * 0.0167 * math.sin(2 * math.pi / 365.24 * (n - 2)))
    b = math.radians(breite); c = (math.sin(math.radians(-0.833)) - math.sin(b) * math.sin(dek)) / (math.cos(b) * math.cos(dek))
    return round(2 * math.degrees(math.acos(max(-1, min(1, c)))) / 15, 1)
