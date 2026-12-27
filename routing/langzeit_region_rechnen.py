#!/usr/bin/env python3
"""Langzeit-Auswertungen für die Gegend um die Obere Firstalm (47,6701° N, 11,8544° O, 1.375 m).
Aufruf: python3 routing/langzeit_region_rechnen.py <Ordner mit Rohdaten>   (Rohdaten holt routing/langzeit_region_holen.py)
Ergebnis: data/region.json (Zahlen der Seite) und data/reihen/*.csv (Reihen zum Nachrechnen).
Verfahren: Trend = Theil-Sen je Jahrzehnt, Bereich = 95 % aus Block-Bootstrap (5 Jahre), p = Mann-Kendall zweiseitig."""
import sys, os, csv, gzip, io, json, math, re, collections, datetime as D
import numpy as np
from scipy.optimize import minimize
ROH = sys.argv[1] if len(sys.argv) > 1 else '/tmp/roh'
ALT, NEU = (1966, 1995), (1997, 2026)          # Vergleichszeiträume, je 30 Jahre
ZIEL = 'data/reihen/'
os.makedirs(ZIEL, exist_ok=True)
roh = lambda n: os.path.join(ROH, n)
zahl = lambda s: float(s) if s not in ('', '--') else None
winterjahr = lambda d: d.year + 1 if d.month >= 8 else d.year     # Winter 2025/26 -> 2026
in_ = lambda j, z: z[0] <= j <= z[1]
E = {'stand': '2026-12-27', 'zeitraeume': [list(ALT), list(NEU)]}

# ---------- Statistik
def steigung(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); i, j = np.triu_indices(len(x), 1); return float(np.median((y[j] - y[i]) / (x[j] - x[i])))
def mann_kendall(y):
    y = np.asarray(y, float); n = len(y); i, j = np.triu_indices(n, 1); s = np.sign(y[j] - y[i]).sum(); t = np.unique(y, return_counts=True)[1]
    v = (n * (n - 1) * (2 * n + 5) - (t * (t - 1) * (2 * t + 5)).sum()) / 18
    return math.erfc(abs(0 if s == 0 else (s - np.sign(s)) / math.sqrt(v)) / math.sqrt(2))
def trend(x, y, wdh=2000, block=5):
    x, y = np.asarray(x, float), np.asarray(y, float); m = steigung(x, y); b = np.median(y - m * x); r = y - m * x - b; n = len(x); z = np.random.default_rng(1); M = []
    for _ in range(wdh):
        k = np.concatenate([np.arange(s, s + block) for s in z.integers(0, n - block + 1, size=n // block + 1)])[:n]; M.append(steigung(x, m * x + b + r[k]))
    return {'je_jz': round(10 * m, 3), 'von': round(10 * float(np.percentile(M, 2.5)), 3), 'bis': round(10 * float(np.percentile(M, 97.5)), 3), 'p': round(mann_kendall(y), 4), 'n': n, 'erstes': int(x[0]), 'letztes': int(x[-1])}
def mittel(J, y, z): return round(float(np.mean([v for j, v in zip(J, y) if in_(j, z)])), 2)
def reihe(name, kopf, zeilen):
    with open(ZIEL + name + '.csv', 'w', newline='', encoding='utf-8') as f: w = csv.writer(f); w.writerow(kopf); w.writerows(zeilen)
    print('  ', name + '.csv', len(zeilen))

# ---------- 1 Radiosonde München: Temperatur in Alm-Höhe und Nullgradgrenze (0 Uhr UTC, geprüft gegen Zugspitze)
S = {}
for r in csv.DictReader(open(roh('sonde.csv'))):
    h = int(r['stunde']); t = '12' if h in (11, 12) else '00' if h in (23, 0, 1, 2) else None
    if not t: continue
    d = D.date(int(r['jahr']), int(r['monat']), int(r['tag'])) + D.timedelta(1 if h == 23 else 0)
    S.setdefault((d, t), (zahl(r['t1375']), zahl(r['null_m']), zahl(r['t_boden'])))
TAGE = {1: 31, 2: 28, 3: 31, 4: 30, 10: 31, 11: 30, 12: 31}
def anteil(termin, monate, frage):
    X = collections.defaultdict(list)
    for (d, t), v in S.items():
        if t == termin and d.month in monate and v[0] is not None and (termin == '00' or v[2] is not None): X[winterjahr(d)].append(frage(v))
    J = [j for j in sorted(X) if len(X[j]) >= .85 * sum(TAGE[m] for m in monate)]; return J, [100 * float(np.mean(X[j])) for j in J]
E['tau'] = {}
for n, mon in (('Dezember bis Februar', (12, 1, 2)), ('Dezember bis März', (12, 1, 2, 3)), ('April', (4,))):
    J, y = anteil('00', mon, lambda v: v[0] > 0); E['tau'][n] = {**trend(J, y), 'alt': mittel(J, y, ALT), 'neu': mittel(J, y, NEU)}
    if n == 'Dezember bis März': reihe('tauwetter-almhoehe', ['winter', 'anteil_naechte_ueber_null_prozent'], [[f'{j-1}/{str(j)[2:]}', round(v, 1)] for j, v in zip(J, y)])
Z = np.random.default_rng(3); E['null'] = []
for m in range(1, 13):
    Y = collections.defaultdict(list)
    for (d, t), v in S.items():
        if t == '00' and d.month == m and v[1] is not None: Y[d.year].append(v[1])
    a, b = ([j for j in sorted(Y) if in_(j, z) and len(Y[j]) >= 20] for z in (ALT, NEU)); med = lambda J: float(np.median(np.concatenate([Y[j] for j in J])))
    B = [med(Z.choice(b, len(b))) - med(Z.choice(a, len(a))) for _ in range(1000)]; lo, hi = np.percentile(B, [2.5, 97.5])
    E['null'].append({'monat': m, 'alt': round(med(a)), 'neu': round(med(b)), 'von': round(float(lo)), 'bis': round(float(hi)), 'unter_alm_alt': round(100 * float(np.mean([x < 1375 for j in a for x in Y[j]]))), 'unter_alm_neu': round(100 * float(np.mean([x < 1375 for j in b for x in Y[j]])))})
reihe('nullgradgrenze-monate', ['monat', 'median_1966_1995_m', 'median_1997_2026_m', 'aenderung_m', 'unsicher_von_m', 'unsicher_bis_m'], [[x['monat'], x['alt'], x['neu'], x['neu'] - x['alt'], x['von'], x['bis']] for x in E['null']])
E['aufstiege'] = {'gesamt': len(S), 'null_uhr': sum(k[1] == '00' for k in S), 'erster': min(d for d, t in S if t == '00').isoformat()}
J, y = anteil('12', (12, 1, 2), lambda v: v[0] > v[2]); E['inversion'] = {**trend(J, y), 'alt': mittel(J, y, ALT), 'neu': mittel(J, y, NEU), 'jahre': J, 'werte': [round(v) for v in y]}
Jn, yn = anteil('12', (11, 12, 1), lambda v: v[0] > v[2]); E['inversion']['nov_jan_p'] = trend(Jn, yn)['p']
reihe('inversion-wintermittag', ['winter', 'anteil_tage_almhoehe_waermer_als_muenchen_prozent'], [[f'{j-1}/{str(j)[2:]}', round(v, 1)] for j, v in zip(J, y)])

# ---------- 2 Regen statt Schnee: Beobachter-Schlüssel 1956-1978 eichen die Temperatur
R, H = {}, {}
for q in ('tageswerte_RR_04617', 'tageswerte_RR_04617_akt'):
    for z in io.TextIOWrapper(gzip.open(roh(q + '.txt.gz'))):
        p = [x.strip() for x in z.split(';')]
        if p[0].isdigit():
            d = D.datetime.strptime(p[1], '%Y%m%d').date()
            if float(p[3]) >= 0: R[d] = (float(p[3]), int(float(p[4])))
            if float(p[5]) >= 0: H[d] = float(p[5])
nacht = lambda d: S.get((d, '00'), (None,))[0]
X = [(d, rs, c, (nacht(d) + nacht(d + D.timedelta(1))) / 2) for d, (rs, c) in sorted(R.items()) if rs >= 1 and d.month in (11, 12, 1, 2, 3, 4) and nacht(d) is not None and nacht(d + D.timedelta(1)) is not None]
ART = {1: 1., 8: .5, 7: 0.}                       # nur Regen, gemischt, nur Schnee
eich = [x for x in X if x[0].year < 1979 and x[2] in ART]
def kurve(Q):
    T, y = np.array([x[3] for x in Q]), np.array([ART[x[2]] for x in Q])
    return minimize(lambda q: float(np.sum(np.logaddexp(0, -q[1] * (T - q[0])) * y + np.logaddexp(0, q[1] * (T - q[0])) * (1 - y))), [3., .5], method='Nelder-Mead').x
regen = lambda t, q: 1 / (1 + math.exp(-q[1] * (t - q[0]))); q0 = kurve(eich)
def regenreihe(mon):
    A = collections.defaultdict(lambda: [0., 0., 0]); tot = collections.Counter(winterjahr(d) for d, (rs, c) in R.items() if rs >= 1 and d.month in mon)
    for d, rs, c, t in X:
        if d.month in mon: a = A[winterjahr(d)]; a[0] += rs; a[1] += rs * regen(t, q0); a[2] += 1
    J = [j for j in range(1957, 2027) if A[j][2] >= .85 * tot[j] and tot[j] >= 15]; return J, [100 * A[j][1] / A[j][0] for j in J], [A[j][2] for j in J]
o, g = [], []
for j in range(1957, 1979):                       # Kreuzprüfung: Winter j bleibt bei der Eichung draußen
    te = [x for x in eich if winterjahr(x[0]) == j and x[0].month != 11 and x[0].month != 4]
    if len(te) < 15: continue
    q = kurve([x for x in eich if winterjahr(x[0]) != j]); s = sum(x[1] for x in te); o.append(100 * sum(x[1] * ART[x[2]] for x in te) / s); g.append(100 * sum(x[1] * regen(x[3], q) for x in te) / s)
J, y, n = regenreihe((12, 1, 2, 3)); E['regen'] = {**trend(J, y), 'alt': mittel(J, y, ALT), 'neu': mittel(J, y, NEU), 'jahre': J, 'werte': [round(v, 1) for v in y], 'tage': sum(n), 'eichtage': len(eich), 'umschlag': round(float(q0[0]), 1),
    'pruef': {'winter': len(o), 'r': round(float(np.corrcoef(o, g)[0, 1]), 2), 'abweichung': round(float(np.mean(np.abs(np.array(o) - g))), 1), 'beobachtet': round(float(np.mean(o)), 1), 'geschaetzt': round(float(np.mean(g)), 1)}}
reihe('regenanteil-winter', ['winter', 'regenanteil_dez_maerz_prozent', 'niederschlagstage'], [[f'{j-1}/{str(j)[2:]}', round(v, 1), k] for j, v, k in zip(J, y, n)])

# ---------- 3 Schneetage und Wintertemperatur (Schwarzenkopfhütte, 1.336 m, bis 2005/06)
T = {(int(r['jahr']), int(r['monat'])): float(r['t']) for r in csv.DictReader(open(roh('traster.csv'))) if r['ort'] == 'schwarzenkopf'}
P = []
for j in range(1962, 2007):
    tage = [D.date(j - 1, 11, 1) + D.timedelta(i) for i in range((D.date(j, 4, 30) - D.date(j - 1, 11, 1)).days + 1)]; v = [H[d] for d in tage if d in H]
    if len(v) >= .95 * len(tage): P.append((j, float(np.mean([T[(j - 1 if m > 10 else j, m)] for m in (11, 12, 1, 2, 3, 4)])), sum(x >= 30 for x in v) * len(tage) / len(v), sum(R[d][0] for d in tage if d in R)))
A = np.array(P); M = np.column_stack([np.ones(len(A)), A[:, 1], (A[:, 3] - A[:, 3].mean()) / 100]); b = np.linalg.lstsq(M, A[:, 2], rcond=None)[0]; e = A[:, 2] - M @ b; C = np.linalg.inv(M.T @ M) * (e @ e) / (len(A) - 3); f = 2.02 * np.sqrt(np.diag(C))
E['schnee'] = {'n': len(A), 'je_grad': round(b[1], 1), 'je_grad_pm': round(f[1], 1), 'je_100mm': round(b[2], 1), 'je_100mm_pm': round(f[2], 1), 'r2': round(1 - (e @ e) / ((A[:, 2] - A[:, 2].mean()) ** 2).sum(), 2), 'achse0': round(b[0], 1), 'mittel': round(A[:, 2].mean()), 'punkte': [[int(a), round(t, 2), round(s)] for a, t, s, _ in P]}
reihe('schneetage-temperatur', ['winter', 'temperatur_nov_apr_c', 'tage_ab_30_cm', 'niederschlag_nov_apr_mm'], [[f'{a-1}/{str(a)[2:]}', round(t, 2), round(s), round(r)] for a, t, s, r in P])

# ---------- 4 Phänologie: Stationen im Umkreis von 30 km, Jahreswert + Stationswert (Median-Politur)
PH = list(csv.DictReader(open(roh('phaenologie.csv')))); E['pflanzen'] = []; zeilen = []
def jahreswerte(art, phase):
    d = collections.defaultdict(dict)
    for r in PH:
        if r['art'].endswith(art) and r['phase'] == phase and r['tag'].isdigit(): d[r['stat']][int(r['jahr'])] = int(r['tag']) - (365 if r['datum'][:4] != r['jahr'] else 0)
    d = {s: v for s, v in d.items() if len(v) >= 8}; O = {s: 0. for s in d}
    def politur():
        for _ in range(60):
            Y = {}
            for j in sorted({j for v in d.values() for j in v}): Y[j] = float(np.median([v[j] - O[s] for s, v in d.items() if j in v]))
            for s, v in d.items(): O[s] = float(np.median([t - Y[j] for j, t in v.items()])) if v else 0.
        return Y
    Y = politur()
    for s, v in d.items():                         # Meldungen mit mehr als 30 Tagen Abweichung sind Fehler oder Nachblüte
        for j in list(v):
            if abs(v[j] - O[s] - Y[j]) > 30: del v[j]
    Y = politur(); c = float(np.mean(list(O.values()))); return {j: Y[j] + c for j in sorted(Y)}, len(d)
datum = lambda t: (D.date(2025, 1, 1) + D.timedelta(round(t) - 1)).strftime('%-d.%-m.')
for name, art, ph in (('Hasel blüht', '_Hasel', '5'), ('Schneeglöckchen blüht', 'Schneegloeckchen', '5'), ('Löwenzahn blüht', 'Loewenzahn', '5'), ('Kastanie treibt aus', 'Rosskastanie', '4'), ('Buche treibt aus', 'Rotbuche', '4'), ('Fichte treibt aus', 'Fichte', '8'), ('Holunder blüht', 'Holunder', '5'), ('Sommerlinde blüht', 'Sommer-Linde', '5'), ('Holunder reif', 'Holunder', '62'), ('Eberesche reif', 'Eberesche', '62'), ('Herbstzeitlose blüht', 'Herbstzeitlose', '5'), ('Buche verfärbt sich', 'Rotbuche', '31')):
    Y, k = jahreswerte(art, ph); J = list(Y); y = list(Y.values()); a, n_ = mittel(J, y, ALT), mittel(J, y, NEU)
    E['pflanzen'].append({'name': name, 'alt': datum(a), 'neu': datum(n_), 'tage': round(n_) - round(a), 'stationen': k, **trend(J, y, 1000)}); zeilen += [[j, name, round(v, 1)] for j, v in Y.items()]
reihe('pflanzen-jahreswerte', ['jahr', 'ereignis', 'tag_im_jahr'], zeilen); E['pflanzen_meldungen'] = len(PH); E['pflanzen_stationen'] = len({r['stat'] for r in PH})

# ---------- 5 Bäche: Jahresgang, Schneeschmelze, Hochwasser (hydrologisches Jahr ab 1. November)
F = collections.defaultdict(dict)
for r in csv.DictReader(open(roh('pegel.csv'))): F[r['pegel']][D.date.fromisoformat(r['datum'])] = (zahl(r['mittel']), zahl(r['max']))
hj = lambda d: d.year + 1 if d.month >= 11 else d.year
HQ = {'leitzach_stauden': (78, 95, 110), 'weissach_oberach': (120, 150, 170), 'rottach_rottach': (42, 50, 55)}   # amtliche HQ20, HQ50, HQ100 (GKD, Abruf 27.12.2026)
E['bach'] = {}; ZM, ZJ = [], []
for k, name, km2 in (('leitzach_stauden', 'Leitzach bei Fischbachau', 111.3), ('weissach_oberach', 'Weißach bei Rottach-Egern', 96.0), ('rottach_rottach', 'Rottach in Rottach-Egern', 31.1)):
    Y, Xm = collections.defaultdict(list), collections.defaultdict(list)
    for d, (m, x) in sorted(F[k].items()):
        if m is not None: Y[hj(d)].append((d, m))
        if x is not None: Xm[hj(d)].append((d, x))
    J = [j for j in sorted(Y) if len(Y[j]) >= 355 and 1951 <= j <= 2026]; mon = []
    for m in (11, 12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10):
        v = [float(np.mean([q for d, q in Y[j] if d.month == m])) for j in J]; t = trend(J, v, 400); mon.append({'monat': m, 'alt': mittel(J, v, ALT), 'neu': mittel(J, v, NEU), 'p': t['p']}); ZM.append([name, m, mon[-1]['alt'], mon[-1]['neu'], round(100 * (mon[-1]['neu'] / mon[-1]['alt'] - 1)), t['p']])
    sp, hm = [], []
    for j in J:
        v = [(d, q) for d, q in Y[j] if d.month <= 7]; c = np.cumsum([q for _, q in v]); sp.append(v[int(np.searchsorted(c, c[-1] / 2))][0].timetuple().tm_yday); hm.append(float(np.mean([q for _, q in Y[j]])))
    Jx = [j for j in sorted(Xm) if len(Xm[j]) >= 355 and 1971 <= j <= 2026]; sm = [max(Xm[j], key=lambda z: z[1]) for j in Jx]; t = trend(Jx, [x for _, x in sm]); mw = float(np.mean([x for _, x in sm]))
    ereig, frei = [], set()
    for d, x in sorted(((d, v[1]) for d, v in F[k].items() if v[1] is not None), key=lambda z: -z[1]):   # die größten, je Ereignis nur der höchste Tag
        if any(abs((d - e_).days) < 7 for e_ in frei): continue
        frei.add(d); ereig.append([d.isoformat(), x]);
        if len(ereig) == 3: break
    E['bach'][k] = {'name': name, 'km2': km2, 'jahre': [J[0], J[-1]], 'monate': mon, 'schwerpunkt': {**trend(J, sp), 'alt': datum(mittel(J, sp, ALT)), 'neu': datum(mittel(J, sp, NEU)), 'tage': round(mittel(J, sp, NEU)) - round(mittel(J, sp, ALT))},
        'spitze': {'n': len(Jx), 'je_jz_prozent': round(100 * t['je_jz'] / mw, 1), 'von': round(100 * t['von'] / mw, 1), 'bis': round(100 * t['bis'] / mw, 1), 'p': t['p'], 'monate': [sum(d.month == m for d, _ in sm) for m in range(1, 13)]}, 'groesste': ereig, 'hq': HQ[k], 'mq': round(float(np.mean(hm)), 2)}
    ZJ += [[name, j, round(a_, 2), b_] for j, a_, b_ in zip(J, hm, sp)]
reihe('baeche-monate', ['bach', 'monat', 'mittel_1966_1995_m3s', 'mittel_1997_2026_m3s', 'aenderung_prozent', 'p_trend_ganze_reihe'], ZM); reihe('baeche-jahre', ['bach', 'hydrologisches_jahr', 'mittlerer_abfluss_m3s', 'schwerpunkttag_jan_jul'], ZJ)

# ---------- 6 Starkregen an der Alm (10-Minuten-Werte seit 5.10.2006) gegen KOSTRA-DWD-2020
W = {}
for z in gzip.open(roh('rr10.txt.gz'), 'rt', errors='replace'):
    p = [x.strip() for x in z.split(';')]
    if len(p) >= 6 and p[1].isdigit() and float(p[4]) >= 0: W[D.datetime.strptime(p[1], '%Y%m%d%H%M')] = float(p[4])
t0 = min(W); n = int((max(W) - t0).total_seconds() // 600) + 1; r10 = np.full(n, np.nan)
for t, v in W.items(): r10[int((t - t0).total_seconds() // 600)] = v
KO = json.load(open(roh('kostra.json'))); TN = (1, 2, 3, 5, 10, 20, 30, 50, 100); c = np.concatenate([[0], np.cumsum(np.nan_to_num(r10))]); E['starkregen'] = {'von': t0.date().isoformat(), 'gueltig': round(100 * float(np.mean(~np.isnan(r10))), 1), 'dauer': []}; zeilen = []
for dauer, nm in ((10, '10 Minuten'), (60, '1 Stunde'), (360, '6 Stunden'), (1440, '24 Stunden'), (4320, '72 Stunden')):
    w = dauer // 10; s = c[w:] - c[:-w]; k = [KO[f'Hn_KOSTRA-DWD-2020_D{dauer:05d}_T{t:03d}.asc'] for t in TN]; top = []
    while len(top) < 5:
        i = int(np.argmax(s)); h = float(s[i]); kl = 'unter 1' if h < k[0] else 'über 100' if h >= k[-1] else f'{TN[max(x for x in range(9) if h >= k[x])]} bis {TN[max(x for x in range(9) if h >= k[x]) + 1]}'
        top.append([round(h, 1), (t0 + D.timedelta(minutes=10 * i, hours=1)).strftime('%Y-%m-%d'), kl]); s[max(0, i - w - 144):i + w + 144] = -1
    E['starkregen']['dauer'].append({'dauer': nm, 'min': dauer, 'k10': k[4], 'k100': k[8], 'top': top}); zeilen += [[nm, *x, k[4], k[8]] for x in top]
reihe('starkregen-firstalm', ['dauer', 'niederschlag_mm', 'beginn', 'wiederkehr_jahre_kostra', 'kostra_10_jahre_mm', 'kostra_100_jahre_mm'], zeilen)

# ---------- 7 Lawinenstufen, Region Bayerische Voralpen Mitte (DE-BY-42)
STUFE = {'low': 1, 'moderate': 2, 'considerable': 3, 'high': 4, 'very_high': 5}; st, pr = {}, collections.defaultdict(set)
for b_ in json.load(open(roh('lawinen.json'))):
    v = [STUFE[x['mainValue']] for x in b_['dr'] if x['mainValue'] in STUFE]
    if v: st[b_['d']] = max(st.get(b_['d'], 0), *v)
    for x in b_['ap']: pr[b_['d']].add({'wind_drifted_snow': 'wind_slab'}.get(x['problemType'], x['problemType']))
E['lawine'] = {'tage': len(st), 'von': min(st), 'bis': max(st), 'stufen': [sum(v == s for v in st.values()) for s in (1, 2, 3, 4, 5)], 'vier': [d for d in sorted(st) if st[d] >= 4], 'monate': {}, 'probleme': {}, 'winter': {}}
for m in (12, 1, 2, 3, 4):
    d_ = [d for d in st if int(d[5:7]) == m]; E['lawine']['monate'][m] = [sum(st[d] == s for d in d_) for s in (1, 2, 3, 4)]; E['lawine']['probleme'][m] = {k: round(100 * sum(k in pr[d] for d in d_) / len(d_)) for k in ('wind_slab', 'wet_snow', 'gliding_snow', 'persistent_weak_layers', 'new_snow')}
E['lawine']['probleme']['alle'] = {k: round(100 * sum(k in pr[d] for d in st) / len(st)) for k in ('wind_slab', 'wet_snow', 'gliding_snow', 'persistent_weak_layers', 'new_snow')}
for w in sorted({winterjahr(D.date.fromisoformat(d)) for d in st}): d_ = [d for d in st if winterjahr(D.date.fromisoformat(d)) == w]; E['lawine']['winter'][f'{w-1}/{str(w)[2:]}'] = [sum(st[d] == s for d in d_) for s in (1, 2, 3, 4)]
reihe('lawinenstufen-monate', ['monat', 'tage_stufe_1', 'tage_stufe_2', 'tage_stufe_3', 'tage_stufe_4'], [[m, *v] for m, v in E['lawine']['monate'].items()])

# ---------- 8 Sturm am Wendelstein (höchste Böe des Tages, Jahre mit mindestens 360 Tagen)
V = {}; f_ = io.TextIOWrapper(gzip.open(roh('KL_05467_historical.txt.gz'))); next(f_)
for z in f_:
    p = z.split(';')
    if float(p[3]) >= 0: V[p[1].strip()] = float(p[3])
voll = [j for j, n_ in sorted(collections.Counter(d[:4] for d in V).items()) if n_ >= 360]; E['sturm'] = {'jahre': len(voll), 'von': voll[0], 'bis': voll[-1], 'klassen': {}}
for g_, nm in ((17.2, 'ab 62 km/h'), (24.5, 'ab 88 km/h'), (32.7, 'ab 118 km/h')): E['sturm']['klassen'][nm] = [round(sum(d[:4] in voll and int(d[4:6]) == m and v >= g_ for d, v in V.items()) / len(voll), 1) for m in range(1, 13)]
E['sturm']['groesste'] = [[f'{d[:4]}-{d[4:6]}-{d[6:]}', round(v * 3.6)] for d, v in sorted(V.items(), key=lambda x: -x[1])[:5]]
reihe('sturmtage-wendelstein', ['monat', *(k.replace(' ', '_').replace('km/h', 'kmh') for k in E['sturm']['klassen'])], [[m + 1, *(v[m] for v in E['sturm']['klassen'].values())] for m in range(12)])

json.dump(E, open('data/region.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok data/region.json', os.path.getsize('data/region.json'))
