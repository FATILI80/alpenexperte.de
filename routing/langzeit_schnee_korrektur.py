#!/usr/bin/env python3
"""Korrigiert die Grafik „20 Winter am Spitzingsee“ in routing/langzeit_daten.py (24.12.2026).
Fehler vorher: (1) Fehlte die Schneehöhe, wurde das Wasseräquivalent (mm) als Schneehöhe gelesen (153 Tage).
(2) Einzelne Ausreißer des Sensors galten als größte Schneehöhe (z. B. 266 cm am 02.03.2026 zwischen 44 und 40 cm).
Aufruf: python3 routing/langzeit_schnee_korrektur.py <csv-Export der LfU-Station 42712000: Datum,Schneehöhe,Wasseräquivalent>"""
import csv, datetime as dt, re, statistics as st, sys
F = 'routing/langzeit_daten.py'
def zahl(x):
    try: return float(x.replace('.', '').replace(',', '.'))
    except ValueError: return None
D = {}
for r in list(csv.reader(open(sys.argv[1], encoding='utf-8')))[1:]:
    p = r[0].split('.')
    if len(p) == 3 and zahl(r[1]) is not None: D[f'{p[2][:4]}-{p[1]}-{p[0]}'] = zahl(r[1])   # nur die Spalte Schneehöhe
def umfeld(k, s):
    t = dt.date.fromisoformat(k); return [D[x] for i in range(1, 6) if (x := (t + dt.timedelta(s * i)).isoformat()) in D]
RAUS = set()
for k in D:
    a, b = umfeld(k, -1), umfeld(k, 1)
    if len(a) > 1 and len(b) > 1 and D[k] - st.median(a) > 45 and D[k] - st.median(b) > 45: RAUS.add(k)
RAUS.discard('2014-12-31')   # echter Neuschnee: 83 mm Wasser im Schnee, am Folgetag 76 cm
C = {k: v for k, v in D.items() if k not in RAUS}
V = dict(C); K = sorted(C)
for a, b in zip(K, K[1:]):   # Lücken bis drei Tage aus den Nachbartagen
    x, y = dt.date.fromisoformat(a), dt.date.fromisoformat(b); n = (y - x).days - 1
    if 1 <= n <= 3:
        for i in range(1, n + 1): V[(x + dt.timedelta(i)).isoformat()] = C[a] + (C[b] - C[a]) * i / (n + 1)
W = {}
for y in range(2005, 2026):
    a, b = dt.date(y, 11, 1), dt.date(y + 1, 4, 30); T = [(a + dt.timedelta(i)).isoformat() for i in range((b - a).days + 1)]
    W[y] = (sum(V.get(k, 0) >= 30 for k in T), round(max(C[k] for k in T if k in C)), sum(k in D for k in T) / len(T))
s = open(F, encoding='utf-8').read()
i = s.index('id="langzeit-schnee"'); j = s.index('<h3 id="langzeit-', i + 10); t = s[i:j]
def balken(m):
    y = int(m[1][:4]); tage, mx, ant = W[y]; x = float(m[2]); o = 196 - tage * 1.1375; gut = ant >= .9
    return (f'<g><title>Winter {m[1]}: {tage} Tage mit mindestens 30 cm, höchste Schneehöhe {mx} cm' + ('' if gut else f' (nur {ant * 100:.0f} % der Tage gemessen)') + '</title>'
            f'<path d="M{x:.1f},196.0 V{o + 3:.1f} Q{x:.1f},{o:.1f} {x + 3:.1f},{o:.1f} H{x + 23.2:.1f} Q{x + 26.2:.1f},{o:.1f} {x + 26.2:.1f},{o + 3:.1f} V196.0 Z" fill="{"#0369a1" if gut else "url(#lz-schr)"}" stroke="{"none" if gut else "#0369a1"}"')
alt = re.findall(r'<g><title>Winter (\d{4}/\d\d): ([^<]*)</title>', t)
t, n = re.subn(r'<g><title>Winter (\d{4}/\d\d): [^<]*</title><path d="M([\d.]+),[^"]*" fill="[^"]*" stroke="[^"]*"', balken, t); assert n == 21, n
A = st.mean(W[y][0] for y in range(2005, 2016) if W[y][2] >= .9); B = st.mean(W[y][0] for y in range(2016, 2026) if W[y][2] >= .9)
def linie(t, x1, x2, tx, mw):
    yl = 196 - mw * 1.1375
    t, n = re.subn(rf'<line x1="{x1}" x2="{x2}" y1="[\d.]+" y2="[\d.]+"', f'<line x1="{x1}" x2="{x2}" y1="{yl:.1f}" y2="{yl:.1f}"', t); assert n == 1
    t, n = re.subn(rf'<text x="{tx}" y="[\d.]+"([^>]*)>Ø \d+ Tage', lambda m: f'<text x="{tx}" y="{yl - 6:.1f}"{m[1]}>Ø {mw:.0f} Tage', t); assert n == 1
    return t
t = linie(linie(t, '38.0', '348.1', '193.0', A), '348.1', '630.0', '489.0', B)
t, n = re.subn(r'im Schnitt \d+ Tage in den Wintern bis 2015/16, \d+ Tage ab 2016/17', f'im Schnitt {A:.0f} Tage in den Wintern bis 2015/16, {B:.0f} Tage ab 2016/17', t); assert n == 1
t, n = re.subn(r'8 Tage im Winter 2006/07, \d+ Tage 2011/12 und 2017/18', f'{W[2006][0]} Tage im Winter 2006/07, {W[2011][0]} Tage 2011/12 und 2017/18', t); assert n == 1 and W[2011][0] == W[2017][0]
zusatz = ' Korrigiert am 24.12.2026: Einzelne Messfehler sind entfernt, Lücken bis drei Tage aus den Nachbartagen ergänzt.'
if zusatz not in t: t, n = re.subn(r'Eigene Auswertung\.(</p>)', 'Eigene Auswertung.' + zusatz + r'\1', t, count=1); assert n == 1
open(F, 'w', encoding='utf-8').write(s[:i] + t + s[j:])
neu = re.findall(r'<g><title>Winter (\d{4}/\d\d): ([^<]*)</title>', t)
print('Ausreißer', sorted(RAUS)); print('Mittel', round(A, 1), round(B, 1))
for a, b in zip(alt, neu):
    if a != b: print(a[0], '|', a[1], '->', b[1])
