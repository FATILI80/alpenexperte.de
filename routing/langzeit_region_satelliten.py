#!/usr/bin/env python3
"""Wie viele Satelliten stehen nachts über der Alm in der Sonne? Aufruf: python3 routing/langzeit_region_satelliten.py <Rohdaten>
Bahnen aller aktiven Satelliten (CelesTrak, OMM) mit SGP4 gerechnet, Erdschatten als Zylinder, nur Bahnen unter 2.000 km.
Die Bahnen gelten für Ende Dezember 2026; für andere Tage wird nur der Stand der Sonne getauscht (gleiche Uhrzeit), nicht die Bahn."""
import sys, os, gzip, io, csv, json, math, datetime as D
import numpy as np
from sgp4.api import Satrec, SatrecArray, WGS72, jday
ROH = sys.argv[1] if len(sys.argv) > 1 else '/tmp/roh'
A = json.load(gzip.open(os.path.join(ROH, 'aktiv.json.gz'))); S = []
for a in A:
    s = Satrec(); ep = (D.datetime.fromisoformat(a['EPOCH']) - D.datetime(1949, 12, 31)).total_seconds() / 86400
    s.sgp4init(WGS72, 'i', int(a['NORAD_CAT_ID']) % 100000, ep, a['BSTAR'], 0., 0., a['ECCENTRICITY'], math.radians(a['ARG_OF_PERICENTER']), math.radians(a['INCLINATION']), math.radians(a['MEAN_ANOMALY']), a['MEAN_MOTION'] * 2 * math.pi / 1440, math.radians(a['RA_OF_ASC_NODE'])); S.append(s)
arr = SatrecArray(S); SL = np.array([a['OBJECT_NAME'].startswith('STARLINK') for a in A])
halb = (398600.4418 / (np.array([a['MEAN_MOTION'] for a in A]) * 2 * np.pi / 86400) ** 2) ** (1 / 3); LEO = halb - 6378.137 < 2000
LAT, LON = math.radians(47.6701), math.radians(11.8544); f = 1 / 298.257223563; e2 = f * (2 - f); n_ = 6378.137 / math.sqrt(1 - e2 * math.sin(LAT) ** 2); h_ = 1.375
ORT = np.array([(n_ + h_) * math.cos(LAT) * math.cos(LON), (n_ + h_) * math.cos(LAT) * math.sin(LON), (n_ * (1 - e2) + h_) * math.sin(LAT)]); OBEN = np.array([math.cos(LAT) * math.cos(LON), math.cos(LAT) * math.sin(LON), math.sin(LAT)])
def gmst(jd, fr):
    T = (jd - 2451545.0 + fr) / 36525; return ((67310.54841 + (876600 * 3600 + 8640184.812866) * T + 0.093104 * T * T - 6.2e-6 * T ** 3) % 86400) / 240 * math.pi / 180
def sonne(t):                                       # Richtung zur Sonne, erdfest, auf rund 0,01 Grad genau
    jd, fr = jday(t.year, t.month, t.day, t.hour, t.minute, 0); n = jd - 2451545.0 + fr; L = math.radians((280.460 + .9856474 * n) % 360); g = math.radians((357.528 + .9856003 * n) % 360)
    l = L + math.radians(1.915) * math.sin(g) + math.radians(.020) * math.sin(2 * g); e = math.radians(23.439 - 4e-7 * n); de = math.asin(math.sin(e) * math.sin(l)); lo = math.atan2(math.cos(e) * math.sin(l), math.cos(l)) - gmst(jd, fr)
    return np.array([math.cos(de) * math.cos(lo), math.cos(de) * math.sin(lo), math.sin(de)])
def orte(Z):
    J = [jday(t.year, t.month, t.day, t.hour, t.minute, 0) for t in Z]; e, r, _ = arr.sgp4(np.array([j[0] for j in J]), np.array([j[1] for j in J])); r[e != 0] = np.nan; w = np.array([gmst(*j) for j in J]); c, s = np.cos(w), np.sin(w)
    return np.stack([r[:, :, 0] * c + r[:, :, 1] * s, -r[:, :, 0] * s + r[:, :, 1] * c, r[:, :, 2]], -1)
TAGE = (('21. Dezember', D.date(2026, 12, 21), 1), ('20. März', D.date(2026, 3, 20), 1), ('21. Juni', D.date(2026, 6, 21), 2)); E = {'satelliten': len(A), 'starlink': int(SL.sum()), 'unter_2000_km': int(LEO.sum()), 'naechte': {}}; zeilen = []
P = {(h, m): orte([D.datetime(2026, 12, 28 + i, h, m) + D.timedelta(minutes=5 * k) for i in range(4) for k in range(3)]) for h in range(24) for m in (0, 15, 30, 45)}
for name, tag, zone in TAGE:
    R = []
    for (h, m), p in P.items():
        s = sonne(D.datetime(tag.year, tag.month, tag.day, h, m))
        if math.degrees(math.asin(s @ OBEN)) > -6: continue          # erst ab dem Ende der bürgerlichen Dämmerung
        d = p - ORT; hoehe = np.degrees(np.arcsin((d @ OBEN) / np.linalg.norm(d, axis=-1))); q = p @ s; licht = (q > 0) | (np.sqrt(np.maximum((p ** 2).sum(-1) - q * q, 0)) > 6378.137)
        z = lambda c: round(float(np.sum(c & LEO[:, None], axis=0).mean()), 1); R.append(((h * 60 + m + 60 * zone) % 1440, z((hoehe > 30) & licht), z((hoehe > 30) & licht & SL[:, None]), z(hoehe > 30), z(hoehe > 10)))
    R.sort(key=lambda x: (x[0] - 720) % 1440); E['naechte'][name] = R; zeilen += [[name, f'{x[0] // 60:02d}:{x[0] % 60:02d}', *x[1:]] for x in R]
K = [r for r in csv.DictReader(io.TextIOWrapper(gzip.open(os.path.join(ROH, 'satcat.csv.gz')), encoding='utf-8')) if r['OBJECT_TYPE'] == 'PAY']; E['im_orbit'] = {}
for j in range(2000, 2027):
    e = f'{j}-12-31'; da = [r for r in K if r['LAUNCH_DATE'] <= e and (not r['DECAY_DATE'] or r['DECAY_DATE'] > e)]; E['im_orbit'][j] = [len(da), sum(r['OBJECT_NAME'].startswith('STARLINK') for r in da)]
json.dump(E, open('data/region-satelliten.json', 'w', encoding='utf-8'), ensure_ascii=False)
with open('data/reihen/satelliten-nacht.csv', 'w', newline='', encoding='utf-8') as f_: w = csv.writer(f_); w.writerow(['tag', 'uhrzeit', 'beleuchtet_ueber_30_grad', 'davon_starlink', 'alle_ueber_30_grad', 'alle_ueber_10_grad']); w.writerows(zeilen)
print('ok', E['satelliten'], E['starlink'], {k: len(v) for k, v in E['naechte'].items()}, E['im_orbit'][2018], E['im_orbit'][2026])
for k, v in E['naechte'].items(): print(k, [(x[0] // 60, round(x[1]), round(x[2])) for x in v[::4]])
