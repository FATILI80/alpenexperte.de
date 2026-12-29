"""Eigene Wettervorhersage aus den offenen Modelldaten des Deutschen Wetterdienstes (opendata.dwd.de, CC BY 4.0).
Ersetzt seit 23.12.2026 Open-Meteo. Quellen, in dieser Reihenfolge:
  Stunde 0–48   ICON-D2  (Maschenweite rund 2 km, alle 3 Stunden neu)
  bis Stunde 120 ICON-EU (rund 6,5 km, Läufe 00 und 12 UTC)
  danach        MOSMIX_L (Stationsvorhersage, rund 10 Tage) – nur für Punkte mit Station
Dazu Saharastaub (ICON-ART-EU, einmal am Tag), UV-Index (DWD, mit Wolken), die Spanne aus 20 Vorhersagen (ICON-D2-EPS, 00 und 12 UTC) und Schneehöhe/Schneewasser (SNOW4, täglich).
Aufruf: python3 vorhersage.py <ordner>   schreibt vorhersage.json (Ergebnis) und roh.json (Zwischenstand).
Alle Zeiten UTC, Stundenwerte. Stundensummen und Böen gelten für die Stunde VOR dem Zeitpunkt."""
import bz2, concurrent.futures as cf, datetime as dt, io, json, math, os, re, sys, time, urllib.request, zipfile
import eccodes as ec, numpy as np

ORDNER = sys.argv[1] if len(sys.argv) > 1 else '.'
HIER = os.path.dirname(os.path.abspath(__file__))
PUNKTE = json.load(open(os.path.join(HIER, 'punkte.json'), encoding='utf-8'))
NWP = 'https://opendata.dwd.de/weather/nwp/v1/m/'
MOS = 'https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_L/single_stations/{0}/kml/MOSMIX_L_LATEST_{0}.kmz'
UVD = 'https://opendata.dwd.de/climate_environment/health/forecasts/'
UTC = dt.timezone.utc
VERSION = 2

def hole(u, n=3):
    for i in range(n):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)'}), timeout=60) as r: return r.read()
        except Exception as e:
            f = e; time.sleep(2 * (i + 1))
    raise f
def liste(u): return [x for x in re.findall(r'href="([^"?][^"]*)"', hole(u).decode('utf8', 'replace')) if not x.startswith('.') and not x.startswith('/')]
def laeufe(modell, p='T_2M'): return sorted(x.strip('/') for x in liste(f'{NWP}{modell}/p/{p}/r/'))
def zeit(lauf): return dt.datetime.strptime(lauf.replace('%3A', ':'), '%Y-%m-%dT%H:%M').replace(tzinfo=UTC)
def schritt(h): return f'PT{h:03d}H00M.grib2'
def werte(b):
    h = ec.codes_new_from_message(b)
    try:
        ec.codes_set(h, 'missingValue', 1e20); v = ec.codes_get_values(h); v[v > 9e19] = np.nan
        return v
    finally: ec.codes_release(h)

GITTER = {}
def gitter(modell, lauf):
    """Je Vorhersagepunkt der passende Gitterpunkt (nah und auf ähnlicher Höhe: 100 m Höhenunterschied zählen wie 0,7 km Abstand):
    Index, Höhe im Modell, Abstand, Nachbarn im Umkreis von 5 km (nur ICON-D2)"""
    if modell in GITTER: return GITTER[modell]
    F = {}
    for p in ('CLAT', 'CLON', 'HSURF'):
        r = laeufe(modell, p); r = lauf if lauf in r else r[-1]
        u = f'{NWP}{modell}/p/{p}/r/{r}/s/'; F[p] = werte(hole(u + liste(u)[0]))
    la, lo = F['CLAT'], F['CLON']
    if np.nanmax(np.abs(la)) < 2: la, lo = np.degrees(la), np.degrees(lo)
    aus = {}
    for p in PUNKTE:
        d = np.hypot((la - p['lat']) * 111.2, (lo - p['lon']) * 111.2 * math.cos(math.radians(p['lat'])))
        i = int(np.nanargmin(d + (0 if p['h'] is None else 0.7 * np.abs(F['HSURF'] - p['h']) / 100)))
        aus[p['id']] = (i, round(float(F['HSURF'][i])), round(float(d[i]), 1), np.flatnonzero(d <= 5) if modell == 'icon-d2' else np.array([i]))
    GITTER[modell] = aus; return aus

def vollstaendig(modell, lauf, felder, letzte):
    def ok(p):
        try: return schritt(letzte) in liste(f'{NWP}{modell}/p/{p}/r/{lauf}/s/')
        except Exception: return False
    with cf.ThreadPoolExecutor(8) as x: return all(x.map(ok, felder))

def lade(modell, lauf, felder, stunden, pfad='{p}/r/{l}/s/'):
    """{feld: {punkt: [Wert je Stunde]}}; dekodiert wird nacheinander, geladen parallel"""
    g = gitter(modell, lauf); aus = {p: {q: [None] * len(stunden) for q in g} for p in felder}; fehl = []
    def eins(a):
        p, k, h = a
        try: return a, hole(f'{NWP}{modell}/p/' + felder[p].format(p=p, l=lauf) + schritt(h))
        except Exception as e: return a, None
    auf = [(p, k, h) for p in felder for k, h in enumerate(stunden)]
    with cf.ThreadPoolExecutor(12) as x:
        for (p, k, h), b in x.map(eins, auf):
            if b is None: fehl.append((p, h)); continue
            v = werte(b)
            for q, (i, _, _, nb) in g.items():
                w = float(v[i]); aus[p][q][k] = None if math.isnan(w) else w
                if p.startswith('RR5#'): aus[p][q][k] = float(np.nanmean(v[nb])); continue   # Ensemble: gleich das Mittel im 5-km-Umkreis
                # Niederschlag: Mittel im 5-km-Umkreis. Ein einzelner 2-km-Punkt liegt leicht im Windschatten (Alm am 23.12.2026: 20 statt 35 mm).
                if p == 'TOT_PREC': aus.setdefault('RR5', {r: [None] * len(stunden) for r in g})[q][k] = float(np.nanmean(v[nb]))
                # Gewitter zählt, wenn es an irgendeinem Punkt im Umkreis blitzt
                if p == 'WW' and len(nb) > 1 and np.nanmax(v[nb]) >= 95: aus[p][q][k] = 95.0
    ohne0 = [f for f in fehl if f[1] != 0]
    if len(ohne0) > 5: raise RuntimeError(f'{modell} {lauf}: {len(ohne0)} Dateien fehlen, z. B. {ohne0[:3]}')
    if ohne0: print('  fehlend:', ohne0)
    return aus

F_D2 = 'T_2M TD_2M TOT_PREC SNOW_GSP GRAU_GSP SNOW_CON H_SNOW SNOWLMT HZEROCL VMAX_10M U_10M V_10M CLCT CLCL CAPE_ML WW PMSL ASWDIR_S'.split()
F_EU = [f for f in F_D2 if f != 'GRAU_GSP']
NORMAL = '{p}/r/{l}/s/'

def sonnenhoehe(t, lat, lon):
    """Sinus der Sonnenhöhe (Näherung, für die Umrechnung der Direktstrahlung)"""
    n = (t - dt.datetime(2000, 1, 1, 12, tzinfo=UTC)).total_seconds() / 86400
    g = math.radians(357.528 + 0.9856003 * n); L = 280.46 + 0.9856474 * n
    l = math.radians(L + 1.915 * math.sin(g) + 0.02 * math.sin(2 * g)); e = math.radians(23.439)
    dek = math.asin(math.sin(e) * math.sin(l)); ra = math.degrees(math.atan2(math.cos(e) * math.sin(l), math.cos(l)))
    sw = math.radians((280.46061837 + 360.98564736629 * n + lon - ra) % 360)
    return math.sin(math.radians(lat)) * math.sin(dek) + math.cos(math.radians(lat)) * math.cos(dek) * math.cos(sw)

def stundenwerte(R, lauf, stunden, g, ziel=None):
    """Rohfelder eines Laufs -> Stundenreihen {punkt: {epochstunde: {...}}}. Dreistündige Schritte (ICON-EU ab +78 h) werden aufgeteilt."""
    t0 = zeit(lauf); aus = {}
    tal_i = 'schliersee'
    for p in PUNKTE:
        q = p['id']; H = g[q][1]; W = {f: R[f][q] for f in R}; reihe = {}
        zh = (ziel or {}).get(q, H)
        for k in range(1, len(stunden)):
            h0, h1 = stunden[k - 1], stunden[k]; n = h1 - h0
            def d(f):
                a, b = W[f][k - 1] if h0 else 0, W[f][k]
                return None if a is None or b is None else max(0.0, b - a)
            rp, rr = d('TOT_PREC'), d('RR5'); teile = [d(f) for f in ('SNOW_GSP', 'GRAU_GSP', 'SNOW_CON') if f in W]
            anteil = None if rp is None or None in teile or rp < 0.05 else min(1, sum(teile) / rp)   # Schneeanteil am eigenen Punkt
            a, b = W['ASWDIR_S'][k - 1] if h0 else 0, W['ASWDIR_S'][k]
            strahl = None if a is None or b is None else max(0.0, (b * h1 - a * h0) / n)   # Mittel seit Laufbeginn -> Mittel im Schritt
            for j in range(1, n + 1):
                t = t0 + dt.timedelta(hours=h0 + j); f = j / n
                def m(x):
                    a, b = W[x][k - 1], W[x][k]
                    return b if a is None or n == 1 else a if b is None else a + (b - a) * f
                T, Td, sl, ng = m('T_2M'), m('TD_2M'), W['SNOWLMT'][k], W['HZEROCL'][k]
                # Schneefallgrenze/Nullgradgrenze fehlen bzw. gleich Modellboden, wenn sie unter dem Gitterpunkt liegen -> Wert vom Talpunkt Schliersee
                if q in ('firstalm', 'spitzingsee', 'brecherspitz', 'rotwand', 'schliersee'):
                    if sl is None or sl > 9000: sl = R['SNOWLMT'][tal_i][k]
                    if ng is None or ng <= H + 5: ng = R['HZEROCL'][tal_i][k]
                    boden = g[tal_i][1]
                else: boden = H
                if sl is None or sl > 9000: sl = boden
                u, v = m('U_10M'), m('V_10M'); s = None
                if strahl is not None:
                    e = sonnenhoehe(t - dt.timedelta(minutes=30), p['lat'], p['lon'])
                    s = 60 if e > 0.05 and strahl / e > 120 else 0      # WMO: Sonnenschein ab 120 W/m² direkt
                r1 = None if rr is None else rr / n; s1 = None
                # Schneeanteil: vom Modellpunkt, oder aus der Schneefallgrenze (±100 m), wenn der echte Ort deutlich höher/tiefer liegt
                if r1 is not None: s1 = r1 * (anteil if anteil is not None and abs((p.get('h') or H) - H) <= 100 else min(1, max(0, ((p.get('h') or H) - (sl - 100)) / 200)))
                reihe[int(t.timestamp() // 3600)] = dict(
                    t=None if T is None else round(T - 273.15 + (H - zh) * 0.0065, 2), td=None if Td is None else round(Td - 273.15 + (H - zh) * 0.0065, 2),
                    rr=None if r1 is None else round(r1, 2), sn=None if s1 is None else round(s1, 2), sh=None if m('H_SNOW') is None else round(m('H_SNOW'), 3),
                    sg=round(sl), ng=None if ng is None else round(ng), bo=None if W['VMAX_10M'][k] is None else round(W['VMAX_10M'][k] * 3.6, 1),
                    ws=None if u is None or v is None else round(math.hypot(u, v) * 3.6, 1), cc=None if m('CLCT') is None else round(m('CLCT')),
                    cl=None if m('CLCL') is None else round(m('CLCL')), ca=None if m('CAPE_ML') is None else round(m('CAPE_ML')),
                    ww=None if W['WW'][k] is None else round(W['WW'][k]), p=None if m('PMSL') is None else round(m('PMSL') / 100, 1), so=s)
        aus[q] = reihe
    return aus

def mosmix(st, H):
    b = hole(MOS.format(st)); z = zipfile.ZipFile(io.BytesIO(b)); x = z.read(z.namelist()[0]).decode('latin1')
    T = [int(dt.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp() // 3600) for s in re.findall(r'<dwd:TimeStep>([^<]+)<', x)]
    hs = float(re.search(r'<kml:coordinates>[^,<]+,[^,<]+,([\d.]+)', x).group(1))
    def e(n):
        m = re.search(r'elementName="%s">\s*<dwd:value>([^<]*)' % n, x)
        return [None if w == '-' else float(w) for w in m.group(1).split()] if m else [None] * len(T)
    E = {n: e(n) for n in ('TTT', 'Td', 'RR1c', 'RRS1c', 'FX1', 'FF', 'N', 'Nl', 'ww', 'PPPP', 'SunD1', 'R101')}
    f = lambda v, a=1, b=0, n=1: None if v is None else round(v * a + b, n)
    k = (hs - H) * 0.0065
    aus = {}
    for i, t in enumerate(T):
        w = {n: E[n][i] for n in E}
        aus[t] = dict(t=f(w['TTT'], 1, -273.15 + k, 2), td=f(w['Td'], 1, -273.15 + k, 2), rr=f(w['RR1c'], n=2), sn=f(w['RRS1c'], n=2), sh=None, sg=None, ng=None,
                      bo=f(w['FX1'], 3.6), ws=f(w['FF'], 3.6), cc=f(w['N'], n=None), cl=f(w['Nl'], n=None), ca=None, ww=f(w['ww'], n=None), p=f(w['PPPP'], .01), so=f(w['SunD1'], 1 / 60, n=None), rp=f(w['R101'], n=None))
    lauf = re.search(r'<dwd:IssueTime>([^<]+)<', x)
    return aus, (lauf.group(1) if lauf else '')

def staub(lauf):
    g = gitter('icon-art-eu', lauf)
    st = list(range(0, 121, 3)); nass = [f'ACCWETDEPO_{a}_DUST{b}' for a in ('GSP', 'CON') for b in 'ABC']
    F = {'DUST_TOTAL_MC': '{p}/lvt1/150/lv1/74/r/{l}/s/', 'TAOD_DUST': NORMAL}; F.update({n: NORMAL for n in nass})
    R = lade('icon-art-eu', lauf, F, st); t0 = int(zeit(lauf).timestamp() // 3600); q = 'firstalm'
    ab = [sum((R[n][q][k] or 0) for n in nass) * 1e6 for k in range(len(st))]           # kg/m² -> mg/m²
    return {'lauf': lauf.replace('%3A', ':'), 'zeit': [t0 + h for h in st],
            'boden_ug': [None if v is None else round(v * 1e9, 1) for v in R['DUST_TOTAL_MC'][q]],  # kg/m³ -> µg/m³
            'aod': [None if v is None else round(v, 3) for v in R['TAOD_DUST'][q]], 'nass_mg_summe': [round(v, 1) for v in ab]}

def schnee_cm(mm, t): return mm * 100 / (67.92 + 51.25 * math.exp(min(0, t) / 2.59))   # Hedstrom & Pomeroy (1998), wie in api/wetter.js

def ensemble(lauf):
    """ICON-D2-EPS: 20 leicht verschieden gestartete Vorhersagen. Je vollem Kalendertag und für 48 Stunden: 10-/50-/90-%-Werte an der Oberen Firstalm."""
    from zoneinfo import ZoneInfo
    m = 'icon-d2-eps'; GITTER[m] = gitter('icon-d2', laeufe('icon-d2')[-1]); t0 = zeit(lauf); B = ZoneInfo('Europe/Berlin')
    mitternacht = [h for h in range(49) if (t0 + dt.timedelta(hours=h)).astimezone(B).hour == 0]
    st = sorted(set(range(0, 49, 3)) | set(mitternacht)); F = {}
    for e in range(1, 21):
        for n, p in (('RR5', 'TOT_PREC'), ('TP', 'TOT_PREC'), ('SN', 'SNOW_GSP'), ('GR', 'GRAU_GSP'), ('T', 'T_2M')): F[f'{n}#{e}'] = p + '/r/{l}/e/' + f'{e:02d}/s/'
    R = lade(m, lauf, F, st); q = 'firstalm'; H = GITTER[m][q][1]; Z = []
    for e in range(1, 21):
        z = []
        for k in range(1, len(st)):
            d = lambda n: max(0.0, (R[f'{n}#{e}'][q][k] or 0) - (R[f'{n}#{e}'][q][k - 1] or 0))
            t = (R[f'T#{e}'][q][k] + R[f'T#{e}'][q][k - 1]) / 2 - 273.15 + (H - 1375) * 0.0065; tp, rr = d('TP'), d('RR5')
            sn = rr * (min(1, (d('SN') + d('GR')) / tp) if tp >= 0.05 else (1 if t < 1 else 0))
            z.append((st[k - 1], st[k], rr, schnee_cm(sn, t), R[f'T#{e}'][q][k] - 273.15 + (H - 1375) * 0.0065))
        Z.append(z)
    def zus(a, b):
        W = [[x for x in z if x[0] >= a and x[1] <= b] for z in Z]; Q = lambda v: [round(float(x), 1) for x in np.percentile(v, (10, 50, 90))]
        sn = [sum(x[3] for x in w) for w in W]
        return {'nied_mm': Q([sum(x[2] for x in w) for w in W]), 'schnee_cm': Q(sn), 'tmin': Q([min(x[4] for x in w) for w in W]), 'tmax': Q([max(x[4] for x in w) for w in W]),
                'schnee_ab10': int(sum(x >= 10 for x in sn)), 'schnee_ab20': int(sum(x >= 20 for x in sn)), 'schnee_alle': sorted(round(x, 1) for x in sn)}
    G = [0] * (t0.astimezone(B).hour == 1 and 0 not in mitternacht) + mitternacht; tage = []
    for a, b in zip(G, G[1:]): tage.append({'tag': (t0 + dt.timedelta(hours=a + 2)).astimezone(B).date().isoformat(), **zus(a, b)})
    return {'lauf': lauf.replace('%3A', ':'), 'n': 20, 'tage': tage, 'gesamt48': zus(0, 48)}

def snow4():
    """SNOW4 (DWD): Schneehöhe und Wasser im Schnee, aus Messungen auf ein 1-km-Raster übertragen (täglich 12 UTC). Rasterfeld 34002: 0,6 km neben der Alm, 1.360 m."""
    aus = {}
    for a, n in (('gdn', 'hoehe_cm'), ('gwn', 'wasser_mm')):
        u = f'https://opendata.dwd.de/weather/nwp/snow4/{a}/'; f = sorted(x for x in liste(u) if x.endswith('.zip'))[-1]
        z = zipfile.ZipFile(io.BytesIO(hole(u + f))); v = z.read(z.namelist()[0]).split()
        if len(v) != 610610: raise RuntimeError('SNOW4: Raster geändert')
        w = float(v[34002]); aus[n] = None if w < -90 else round(w, 1); aus['datum'] = re.search(r'vzp(\d{4})(\d\d)(\d\d)', f).expand(r'\1-\2-\3')
    return aus

def uv():
    f = sorted(x for x in liste(UVD) if 'icreu_uvi_icreu' in x)[-1]; b = hole(UVD + f); aus = {}; pos = 0
    while (q := b.find(b'GRIB', pos)) >= 0:
        L = int.from_bytes(b[q + 8:q + 16], 'big'); h = ec.codes_new_from_message(b[q:q + L])
        tag = dt.datetime.strptime(str(ec.codes_get(h, 'dataDate')), '%Y%m%d').date() + dt.timedelta(days=len(aus))
        aus[tag.isoformat()] = round(ec.codes_grib_find_nearest(h, 47.6701, 11.854)[0]['value'], 1); ec.codes_release(h); pos = q + L
    return aus

def main():
    P_R, P_V = os.path.join(ORDNER, 'roh.json'), os.path.join(ORDNER, 'vorhersage.json')
    roh = json.load(open(P_R)) if os.path.exists(P_R) else {}
    if roh.get('version') != VERSION: roh = {'version': VERSION}
    jetzt = dt.datetime.now(UTC); neu = False
    def merken(k, reihen): roh[k] = {q: {str(t): w for t, w in r.items()} for q, r in reihen.items()}
    # Neuer Punkt in punkte.json: den laufenden Modellstand noch einmal laden, sonst fehlen ihm die Werte und der Lauf bricht ab (29.12.2026)
    fehlt = [p['id'] for p in PUNKTE if p['id'] not in (roh.get('d2') or {})] if roh.get('d2') else []
    if fehlt: print('Neue Punkte:', fehlt)
    # 1) ICON-D2
    L = laeufe('icon-d2')
    ziele = [next(l for l in reversed(L) if vollstaendig('icon-d2', l, F_D2, 48))]
    if not roh.get('alt'):   # erster Start: Stunden seit gestern Abend aus älterem Lauf
        frueh = [l for l in L if zeit(l) <= jetzt - dt.timedelta(hours=18)]
        if frueh: ziele.insert(0, frueh[-1])
    for l in ziele:
        if roh.get('d2_lauf') == l and not fehlt: continue
        t = time.time(); R = lade('icon-d2', l, {f: NORMAL for f in F_D2}, list(range(49))); g = gitter('icon-d2', l)
        roh['hoehe'] = {q: g[q][1] for q in g}; roh['abstand'] = {q: g[q][2] for q in g}
        S = stundenwerte(R, l, list(range(49)), g); alt = roh.setdefault('alt', {}); ab = int(jetzt.timestamp() // 3600) - 54
        for q, r in S.items():                    # vergangene Stunden aufheben (für "gestern Abend" und Tageswerte)
            v = {**alt.get(q, {}), **{str(k): w for k, w in (roh.get('d2') or {}).get(q, {}).items()}, **{str(k): w for k, w in r.items()}}
            alt[q] = {k: w for k, w in v.items() if ab <= int(k) <= int(jetzt.timestamp() // 3600) + 1}
        merken('d2', S); roh['d2_lauf'] = l; neu = True; print('ICON-D2', l, round(time.time() - t), 's')
    # 2) ICON-EU (00/12 UTC), Stunden ab +36 (überlappt mit D2)
    try:
        L = [l for l in laeufe('icon-eu') if zeit(l).hour in (0, 12)]
        l = next(l for l in reversed(L) if vollstaendig('icon-eu', l, F_EU, 120))
        if roh.get('eu_lauf') != l or fehlt:
            t = time.time(); st = list(range(36, 79)) + list(range(81, 121, 3)); R = lade('icon-eu', l, {f: NORMAL for f in F_EU}, st); g = gitter('icon-eu', l)
            merken('eu', stundenwerte(R, l, st, g, roh['hoehe'])); roh['eu_lauf'] = l; neu = True; print('ICON-EU', l, round(time.time() - t), 's')
    except Exception as e: print('ICON-EU fehlgeschlagen:', e)
    # 3) MOSMIX, 4) UV, 5) Staub
    try:
        M = {}
        for p in PUNKTE:
            if p.get('mosmix'): M[p['id']], roh['mos_lauf'] = mosmix(p['mosmix'], roh['hoehe'][p['id']])
        merken('mos', M); neu = True
    except Exception as e: print('MOSMIX fehlgeschlagen:', e)
    try: roh['uv'] = uv()
    except Exception as e: print('UV fehlgeschlagen:', e)
    try:
        l = next(l for l in reversed(laeufe('icon-art-eu', 'TAOD_DUST')) if zeit(l).hour == 0 and vollstaendig('icon-art-eu', l, ['TAOD_DUST', 'ACCWETDEPO_GSP_DUSTB'], 120))
        if (roh.get('staub') or {}).get('lauf') != l.replace('%3A', ':'):
            t = time.time(); roh['staub'] = staub(l); print('ICON-ART', l, round(time.time() - t), 's')
    except Exception as e: print('Staub fehlgeschlagen:', e)
    try: roh['snow4'] = snow4()
    except Exception as e: print('SNOW4 fehlgeschlagen:', e)
    try:
        def fertig(l): return schritt(48) in liste(f'{NWP}icon-d2-eps/p/T_2M/r/{l}/e/20/s/') and schritt(48) in liste(f'{NWP}icon-d2-eps/p/TOT_PREC/r/{l}/e/20/s/')
        l = next(l for l in reversed(laeufe('icon-d2-eps')) if zeit(l).hour in (0, 12) and fertig(l))
        if (roh.get('eps') or {}).get('lauf') != l.replace('%3A', ':'):
            t = time.time(); roh['eps'] = ensemble(l); print('ICON-D2-EPS', l, round(time.time() - t), 's')
    except Exception as e: print('Ensemble fehlgeschlagen:', repr(e))
    # Zusammensetzen
    FELD = ['t', 'td', 'rr', 'sn', 'sh', 'sg', 'ng', 'bo', 'ws', 'cc', 'cl', 'ca', 'ww', 'p', 'so', 'rp']
    t1 = int(jetzt.timestamp() // 3600) - 50; pk = {}
    for p in PUNKTE:
        q = p['id']; D, E, M, A = ({int(k): w for k, w in (roh.get(n) or {}).get(q, {}).items()} for n in ('d2', 'eu', 'mos', 'alt'))
        d2_ende = max(D); gm = [t for t in E if t in D and t > d2_ende - 7]
        # Schneehöhe von ICON-EU und D2 passt wegen der Modellhöhe nicht zusammen: an der Nahtstelle angleichen
        vs = [D[t]['sh'] - E[t]['sh'] for t in gm if D[t]['sh'] is not None and E[t]['sh'] is not None]; versatz = sum(vs) / len(vs) if vs else 0
        ende = t1 + 50 + 24 * 8; reihe = {f: [] for f in FELD}; quelle = ''; letzte = None
        for t in range(t1, ende):
            w = dict(D.get(t) or A.get(t) or {}); s = 'D' if w else ''
            if not w and t in E and t > d2_ende:
                w = dict(E[t]); s = 'E'
                if w['sh'] is not None: w['sh'] = round(max(0, w['sh'] + versatz), 3)
            if not w and t in M: w = dict(M[t]); s = 'M'; w['sh'] = letzte       # MOSMIX hat keine Schneehöhe: letzten Wert halten
            if w.get('sh') is not None: letzte = w['sh']
            if w: w['rp'] = (M.get(t) or {}).get('rp')
            quelle += s or '-'
            for f in FELD: reihe[f].append(w.get(f))
        pk[q] = {'name': p['name'], 'lat': p['lat'], 'lon': p['lon'], 'hoehe': p['h'], 'modellhoehe': roh['hoehe'][q], 'abstand_km': roh['abstand'][q], 'modell': quelle, **reihe}
    sauber = lambda l: (l or '').replace('%3A', ':')
    json.dump({'quelle': 'Datenbasis: Deutscher Wetterdienst (ICON-D2, ICON-EU, MOSMIX, ICON-ART, UV-Index), CC BY 4.0, eigene Auswertung alpenexperte.de', 'erzeugt': jetzt.strftime('%Y-%m-%dT%H:%MZ'),
               'laeufe': {'icon_d2': sauber(roh.get('d2_lauf')), 'icon_eu': sauber(roh.get('eu_lauf')), 'mosmix': roh.get('mos_lauf')}, 't0': t1, 'punkte': pk, 'uv': roh.get('uv'), 'staub': roh.get('staub'), 'eps': roh.get('eps'), 'snow4': roh.get('snow4')},
              open(P_V, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(roh, open(P_R, 'w'), separators=(',', ':'))
    f = pk['firstalm']; i = 50
    print('Firstalm jetzt:', {k: f[k][i] for k in FELD}, '| Modellquellen', {c: f['modell'].count(c) for c in 'DEM-'})
main()
