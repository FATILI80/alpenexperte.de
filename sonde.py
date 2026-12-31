"""Regen- und Schneekarte für die Wetterseite: Niederschlag je Stunde aus ICON-D2 (DWD, CC BY 4.0) als kleine Bilder.

Aufruf: python3 karte.py <ordner>   schreibt karte.json (nur, wenn ein neuer Modelllauf vollständig da ist)
Bild = Farbnummer je Bildpunkt: 0 trocken, 1 bis 6 Regen, 7 bis 12 Schnee (mehr als die Hälfte des Wassers fällt gefroren).
Ausschnitt und Größe müssen zu js/niederschlag.js und api/_radarbild.js passen.
"""
import base64
import concurrent.futures as cf
import datetime as dt
import io
import json
import math
import os
import re
import sys
import time
import urllib.request

import eccodes as ec
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree

NWP = 'https://opendata.dwd.de/weather/nwp/v1/m/icon-d2/p/'
W, H = 440, 391
X0, X1, Y0, Y1 = 9.4, 14.6, 46.35, 49.45
STUNDEN = 48
STUFEN = [.1, .5, 1, 2.5, 5, 10]                      # mm in der Stunde
FARBEN = ['b7e4c0', '7ccf8d', '3faa5a', '1f7f3f', '0f5529', 'e2a11b',
          'cfe8f7', '9fd0ee', '63aede', '2f83c4', '1b5a99', '6a3fa0']
ALM = (11.854, 47.6701)
REGEN, SCHNEE = 'TOT_PREC', ('SNOW_GSP', 'GRAU_GSP', 'SNOW_CON')


def hole(u, n=3):
    for i in range(n):
        try:
            a = urllib.request.Request(u, headers={'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)'})
            with urllib.request.urlopen(a, timeout=60) as r:
                return r.read()
        except Exception as e:
            f = e
            time.sleep(2 * (i + 1))
    raise f


def liste(u):
    return [x.strip('/') for x in re.findall(r'href="([^"?][^"]*)"', hole(u).decode('utf8', 'replace')) if x[0] not in './']


def werte(b):
    h = ec.codes_new_from_message(b)
    try:
        ec.codes_set(h, 'missingValue', 1e20)
        v = ec.codes_get_values(h)
    finally:
        ec.codes_release(h)
    v[v > 9e19] = 0
    return v


def datei(h):
    return f'PT{h:03d}H00M.grib2'


def merkator(f):
    return math.log(math.tan(math.pi / 4 + math.radians(f) / 2))


def raster(lauf):
    """Für jeden Bildpunkt die drei nächsten Modellpunkte und ihre Gewichte"""
    C = {}
    for p in ('CLAT', 'CLON'):
        r = sorted(liste(f'{NWP}{p}/r/'))
        r = lauf if lauf in r else r[-1]
        u = f'{NWP}{p}/r/{r}/s/'
        C[p] = werte(hole(u + liste(u)[0]))
    la, lo = C['CLAT'], C['CLON']
    if np.abs(la).max() < 2:
        la, lo = np.degrees(la), np.degrees(lo)
    xs = X0 + (np.arange(W) + .5) / W * (X1 - X0)
    my = merkator(Y1) - (np.arange(H) + .5) / H * (merkator(Y1) - merkator(Y0))
    gx, gy = np.meshgrid(xs, np.degrees(2 * np.arctan(np.exp(my)) - math.pi / 2))
    k = math.cos(math.radians(48))
    d, ix = cKDTree(np.c_[lo * k, la]).query(np.c_[gx.ravel() * k, gy.ravel()], k=3)
    if d[:, 0].max() > .05:
        raise RuntimeError('Kartenausschnitt liegt außerhalb des Modellgebiets')
    g = 1 / np.maximum(d, 1e-4)
    return ix, g / g.sum(1, keepdims=True)


def bild(rr, sn):
    k = np.digitize(rr, STUFEN)
    im = Image.fromarray(np.where(k > 0, k + np.where(sn > .5 * rr, 6, 0), 0).astype('u1'))
    pal = [0, 0, 0] + [int(c[i:i + 2], 16) for c in FARBEN for i in (0, 2, 4)]
    im.putpalette(pal)
    o = io.BytesIO()
    im.save(o, 'PNG', optimize=True, transparency=0)
    return base64.b64encode(o.getvalue()).decode()


def main(ordner):
    pfad = os.path.join(ordner, 'karte.json')
    felder = (REGEN,) + SCHNEE
    lauf = None
    for l in reversed(sorted(liste(f'{NWP}{REGEN}/r/'))):
        if all(datei(STUNDEN) in liste(f'{NWP}{f}/r/{l}/s/') for f in felder):
            lauf = l
            break
    if not lauf:
        raise RuntimeError('kein vollständiger Lauf')
    name = lauf.replace('%3A', ':')
    if os.path.exists(pfad) and json.load(open(pfad)).get('lauf') == name:
        return print('Karte: Lauf', name, 'schon da')
    ix, g = raster(lauf)
    A = {f: np.zeros((STUNDEN + 1, H, W), 'f4') for f in felder}

    def eins(a):
        return a, hole(f'{NWP}{a[0]}/r/{lauf}/s/{datei(a[1])}')
    with cf.ThreadPoolExecutor(8) as x:
        for (f, h), b in x.map(eins, [(f, h) for f in felder for h in range(1, STUNDEN + 1)]):
            A[f][h] = (werte(b)[ix] * g).sum(1).reshape(H, W)
    rr = np.maximum(np.diff(A[REGEN], axis=0), 0)
    sn = np.maximum(np.diff(sum(A[f] for f in SCHNEE), axis=0), 0)
    ax = int((ALM[0] - X0) / (X1 - X0) * W)
    ay = int((merkator(Y1) - merkator(ALM[1])) / (merkator(Y1) - merkator(Y0)) * H)
    um = (slice(None), slice(ay - 3, ay + 4), slice(ax - 3, ax + 4))   # Mittel im Umkreis von rund 3 bis 4 km
    ar, as_ = rr[um].mean((1, 2)), sn[um].mean((1, 2))
    t0 = dt.datetime.strptime(name, '%Y-%m-%dT%H:%M').replace(tzinfo=dt.timezone.utc)
    aus = {'lauf': name, 'erste': int(t0.timestamp()) + 3600, 'schritt': 3600,
           'bilder': [bild(rr[h], sn[h]) for h in range(STUNDEN)],
           'alm': [[round(float(a), 1), int(s > .5 * a)] for a, s in zip(ar, as_)]}
    with open(pfad, 'w') as f:
        json.dump(aus, f, separators=(',', ':'))
    print('Karte:', name, len(aus['bilder']), 'Bilder', os.path.getsize(pfad) // 1024, 'KB')


if __name__ == '__main__':
    os.makedirs('daten',exist_ok=True); s=time.time(); main('daten'); print('LIVE',round(time.time()-s),'s',os.path.getsize('daten/karte.json')); main('daten')
    K=json.load(open('daten/karte.json')); print('LIVE',K['lauf'],K['alm'])
