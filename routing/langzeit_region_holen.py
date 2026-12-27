#!/usr/bin/env python3
"""Holt alle Rohdaten der Langzeit-Auswertungen direkt von den Anbietern.
Aufruf: python3 routing/langzeit_region_holen.py <Zielordner>   (braucht requests und pyproj, Dauer rund 20 Minuten)
Danach: langzeit_region_rechnen.py <Ordner> und langzeit_region_satelliten.py <Ordner>."""
import sys, os, re, io, csv, gzip, json, math, zipfile, datetime as D
import requests
from pyproj import Transformer
ZIEL = sys.argv[1] if len(sys.argv) > 1 else 'roh'; os.makedirs(ZIEL, exist_ok=True)
BREITE, LAENGE = 47.6701, 11.8544                    # Obere Firstalm
CDC = 'https://opendata.dwd.de/climate_environment/CDC/'
S = requests.Session(); S.headers['User-Agent'] = 'Mozilla/5.0 (alpenexperte.de Datenauswertung)'; S.headers['Accept-Language'] = 'de'
pfad = lambda n: os.path.join(ZIEL, n)
def hol(u):
    for _ in range(4):
        try:
            r = S.get(u, timeout=300)
            if r.ok: return r.content
            if r.status_code == 404: return None
        except requests.RequestException: pass
    raise SystemExit('nicht erreichbar: ' + u)
liste = lambda u: re.findall(r'href="([^"?/]+)"', hol(u).decode('utf-8', 'replace'))
def produkt(u):
    z = zipfile.ZipFile(io.BytesIO(hol(u))); return z.read(next(n for n in z.namelist() if n.startswith('produkt')))
def packen(name, b): open(pfad(name), 'wb').write(gzip.compress(b)); print('ok', name, len(b))

# ---------- Radiosonden München (NOAA IGRA): Temperatur in 1.375 m, Nullgradgrenze, Boden
def aufstiege(name):
    z = zipfile.ZipFile(io.BytesIO(hol(f'https://www.ncei.noaa.gov/pub/data/igra/data/data-por/{name}-data.txt.zip'))); kopf, L = None, []
    w = lambda s: None if s.strip() in ('', '-9999', '-8888') else int(s)
    for l in io.TextIOWrapper(z.open(z.namelist()[0]), encoding='ascii', errors='replace'):
        if l[0] == '#':
            if kopf: yield kopf, L
            kopf, L = (int(l[13:17]), int(l[18:20]), int(l[21:23]), int(l[24:26])), []
        else: t = w(l[22:27]); L.append((w(l[9:15]), w(l[16:21]), None if t is None else t / 10))
    if kopf: yield kopf, L
def profil(L, boden):
    P = sorted(([p, g, t] for p, g, t in L if p and p >= 30000 and t is not None), key=lambda x: -x[0])
    if len(P) < 4: return []
    if P[0][1] is None: P[0][1] = boden
    for i in range(1, len(P)):                       # fehlende Höhe hypsometrisch aus der Fläche darunter
        if P[i][1] is None: P[i][1] = P[i - 1][1] + 29.27 * ((P[i][2] + P[i - 1][2]) / 2 + 273.15) * math.log(P[i - 1][0] / P[i][0])
    return [(z, t) for _, z, t in P]
bei = lambda H, z: next((ta + (tb - ta) * (z - a) / (b - a) for (a, ta), (b, tb) in zip(H, H[1:]) if a <= z <= b and b > a), None)
def null(H):                                         # oberster Durchgang durch 0 Grad, -1 = Frost in der ganzen Säule
    for (a, ta), (b, tb) in reversed(list(zip(H, H[1:]))):
        if ta > 0 >= tb and b > a: return round(a + (b - a) * ta / (ta - tb))
    return None if H[0][1] > 0 else -1
with open(pfad('sonde.csv'), 'w') as o:
    o.write('station,jahr,monat,tag,stunde,t1375,null_m,t_boden\n'); n = 0; leer = lambda v: '' if v is None else v
    for name, boden in (('GMM00010866', 529), ('GMM00010868', 489)):
        for (j, m, d, h), L in aufstiege(name):
            H = profil(L, boden)
            if len(H) < 4: continue
            t = bei(H, 1375); o.write(f'{name[-5:]},{j},{m},{d},{h},{leer(None if t is None else round(t, 1))},{leer(null(H))},{H[0][1]}\n'); n += 1
print('ok sonde.csv', n)

# ---------- DWD: Station 04617 (Tageswerte, 10 Minuten), Wendelstein, Temperaturraster, KOSTRA
for sub, name in (('historical', 'tageswerte_RR_04617'), ('recent', 'tageswerte_RR_04617_akt')):
    u = f'{CDC}observations_germany/climate/daily/more_precip/{sub}/'; packen(name + '.txt.gz', produkt(u + next(f for f in liste(u) if f.startswith('tageswerte_RR_04617'))))
A = []
for sub in ('historical/', 'recent/', 'now/'):
    u = CDC + 'observations_germany/climate/10_minutes/precipitation/' + sub
    for f in liste(u):
        if '04617' in f and f.endswith('.zip'): A += produkt(u + f).decode('latin1').split('\n')[1:]
packen('rr10.txt.gz', '\n'.join(A).encode())
u = CDC + 'observations_germany/climate/daily/kl/historical/'; packen('KL_05467_historical.txt.gz', produkt(u + next(f for f in liste(u) if f.startswith('tageswerte_KL_05467'))))
gx, gy = Transformer.from_crs(4326, 31467, always_xy=True).transform(11.9069, 47.6612)      # Schwarzenkopfhütte
with open(pfad('traster.csv'), 'w') as o:
    o.write('jahr,monat,ort,t\n'); n = 0
    for m, mn in ((11, '11_Nov'), (12, '12_Dec'), (1, '01_Jan'), (2, '02_Feb'), (3, '03_Mar'), (4, '04_Apr')):
        u = f'{CDC}grids_germany/monthly/air_temperature_mean/{mn}/'
        for f in liste(u):
            k = re.search(r'_(\d{4})\d\d\.asc\.gz$', f)
            if not k or not 1961 <= int(k[1]) <= 2006: continue
            Z = gzip.decompress(hol(u + f)).decode().split('\n'); h = {x.split()[0].lower(): float(x.split()[1]) for x in Z[:6]}
            r = int(h['nrows']) - 1 - int((gy - h['yllcorner']) / h['cellsize']); c = int((gx - h['xllcorner']) / h['cellsize']); o.write(f'{k[1]},{m},schwarzenkopf,{float(Z[6 + r].split()[c]) / 10}\n'); n += 1
print('ok traster.csv', n)
u = CDC + 'grids_germany/return_periods/precipitation/KOSTRA/KOSTRA_DWD_2020/asc/'; kx, ky = Transformer.from_crs(4326, 3035, always_xy=True).transform(LAENGE, BREITE); E = {}
for f in liste(u):
    if not f.endswith('.zip'): continue
    z = zipfile.ZipFile(io.BytesIO(hol(u + f)))
    for n in z.namelist():
        if not n.startswith('Hn') or not n.endswith('.asc'): continue
        Z = z.read(n).decode('latin1').split('\n'); h, i = {}, 0
        while re.match('[A-Za-z]', Z[i].strip() or '0'): p = Z[i].split(); h[p[0].lower()] = float(p[1]); i += 1
        E[n] = float(Z[i + int(h['nrows']) - 1 - int((ky - h['yllcorner']) / h['cellsize'])].split()[int((kx - h['xllcorner']) / h['cellsize'])])
json.dump(E, open(pfad('kostra.json'), 'w')); print('ok kostra.json', len(E))

# ---------- DWD Phänologie: Jahresmelder im Umkreis von 30 km bis 1.000 m Höhe
t = hol(CDC + 'help/PH_Beschreibung_Phaenologie_Stationen_Jahresmelder.txt').decode('latin1'); ST = set()
for z in t.split('\n')[1:]:
    z = [x.strip() for x in z.split(';')]
    try:
        if math.hypot((float(z[3]) - LAENGE) * 74.9, (float(z[2]) - BREITE) * 111.2) <= 30 and float(z[4]) <= 1000: ST.add(z[0])
    except (ValueError, IndexError): pass
ARTEN = 'Hasel|Schneegloeckchen|Loewenzahn|Rosskastanie|Rotbuche|Fichte|Schwarzer_Holunder|Sommer-Linde|Eberesche|Herbstzeitlose'
with open(pfad('phaenologie.csv'), 'w') as o:
    o.write('art,stat,jahr,phase,datum,tag\n'); n = 0
    for sub in ('historical', 'recent'):
        u = f'{CDC}observations_germany/phenology/annual_reporters/wild/{sub}/'; neu = {}
        for f in liste(u):
            k = re.sub(r'_\d{4}_\d{4}_hist\.txt|_akt\.txt', '', f)
            if f.startswith('PH_Jahresmelder') and f.endswith('.txt') and re.search(ARTEN, f): neu[k] = max(neu.get(k, ''), f)
        for k, f in neu.items():
            for z in hol(u + f).decode('latin1').split('\n')[1:]:
                z = [x.strip() for x in z.split(';')]
                if len(z) > 7 and z[0] in ST: o.write(f'{k.split("Jahresmelder_")[-1]},{z[0]},{z[1]},{z[4]},{z[5]},{z[7]}\n'); n += 1
print('ok phaenologie.csv', n, 'Stellen', len(ST))

# ---------- LfU Bayern: Abfluss, Tageswerte der ganzen Reihe
zahl = lambda s: s.strip().replace('.', '').replace(',', '.') if ',' in s else s.strip()
with open(pfad('pegel.csv'), 'w') as o:
    o.write('pegel,datum,mittel,max,min\n')
    for k, p in (('leitzach_stauden', 'stauden-18242005'), ('weissach_oberach', 'oberach-18212004'), ('rottach_rottach', 'rottach-18216005')):
        t = hol(f'https://www.gkd.bayern.de/de/fluesse/abfluss/isar/{p}/gesamtzeitraum/tabelle').decode('utf-8', 'replace'); td = r'\s*<td[^>]*>\s*'
        R = re.findall(r'<tr[^>]*>' + td + r'(\d\d)\.(\d\d)\.(\d{4})\s*</td>' + (td + r'([^<]*)</td>') * 3, t); print('ok', k, len(R))
        for d, m, j, a, b, c in R: o.write(f'{k},{j}-{m}-{d},{zahl(a)},{zahl(b)},{zahl(c)}\n')

# ---------- Lawinenlageberichte, Region Bayerische Voralpen Mitte (DE-BY-42), seit Dezember 2021
L, d = [], D.date(2021, 10, 1)
while d <= D.date.today():
    if d.month in (6, 7, 8, 9): d = D.date(d.year, 10, 1); continue
    for sp in ('_de', ''):
        b = hol(f'https://static.avalanche.report/eaws_bulletins/{d}/{d}-DE-BY{sp}.json')
        if b: break
    for x in (json.loads(b).get('bulletins') or []) if b else []:
        if any(r.get('regionID') == 'DE-BY-42' for r in x.get('regions') or []): L.append({'d': d.isoformat(), 'dr': x.get('dangerRatings') or [], 'ap': [{'problemType': p.get('problemType')} for p in x.get('avalancheProblems') or []]})
    d += D.timedelta(1)
json.dump(L, open(pfad('lawinen.json'), 'w')); print('ok lawinen.json', len(L))

# ---------- CelesTrak: Bahnen aller aktiven Satelliten, Satellitenkatalog
packen('aktiv.json.gz', hol('https://celestrak.org/NORAD/elements/gp.php?GROUP=active&FORMAT=json')); packen('satcat.csv.gz', hol('https://celestrak.org/pub/satcat.csv'))
