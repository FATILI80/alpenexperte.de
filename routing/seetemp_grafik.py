#!/usr/bin/env python3
"""Grafik „Seetemperatur vom Satelliten“ aus data/seetemp.csv (Branch seetemp, scripts/seetemp_landsat.py).
Je See ein Jahresverlauf: frühere Jahre als graue Punkte, das aktuelle Jahr farbig."""
import csv, datetime as dt

FARBE = {'schliersee': '#1d4ed8', 'spitzingsee': '#0f766e'}
NAME = {'schliersee': 'Schliersee', 'spitzingsee': 'Spitzingsee'}


def daten(pfad='data/seetemp.csv'):
    D = {}
    for r in csv.DictReader(open(pfad, encoding='utf-8')):
        if r['gueltig'] != '1' or r['temp_c'] == '': continue
        D.setdefault(r['see'], []).append((dt.date.fromisoformat(r['datum']), float(r['temp_c'])))
    return D


def grafik_see(see, werte, jahr):
    W, H, L, R, T, B = 680, 240, 44, 12, 12, 30
    lo, hi = -2, 28
    X = lambda d: L + (W - L - R) * (d.timetuple().tm_yday - 1) / 365
    Y = lambda v: T + (H - T - B) * (hi - max(lo, min(hi, v))) / (hi - lo)
    c = FARBE[see]
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Oberflächentemperatur {NAME[see]} vom Satelliten im Jahresverlauf" style="width:100%;height:auto;display:block;font:12px system-ui,sans-serif">']
    for v in range(0, hi + 1, 5):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#e2e8f0"/><text x="{L - 6}" y="{Y(v) + 4:.1f}" text-anchor="end" fill="#64748b">{v} °C</text>')
    for i, m in enumerate(['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']):
        x = X(dt.date(2001, i + 1, 15)); s.append(f'<text x="{x:.1f}" y="{H - 10}" text-anchor="middle" fill="#64748b">{m}</text>')
    for d, v in werte:
        if d.year != jahr:
            s.append(f'<circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="3" fill="#94a3b8" opacity=".55"/>')
    akt = sorted((d, v) for d, v in werte if d.year == jahr)
    if akt:
        s.append(f'<polyline fill="none" stroke="{c}" stroke-width="2" points="' + ' '.join(f'{X(d):.1f},{Y(v):.1f}' for d, v in akt) + '"/>')
        for d, v in akt:
            s.append(f'<circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{c}" stroke="#fff" stroke-width="1.5"><title>{d.strftime("%d.%m.%Y")}: {str(v).replace(".", ",")} °C</title></circle>')
    s.append('</svg>')
    return ''.join(s)


def grafik(heute=None):
    D = daten()
    jahr = (heute or dt.date.today()).year
    out = []
    for see in ('schliersee', 'spitzingsee'):
        w = D.get(see, [])
        if not w: continue
        letzte = max(w)
        jahre = sorted({d.year for d, _ in w})
        warm = max((v, d) for d, v in w if d.year == jahr) if any(d.year == jahr for d, _ in w) else None
        kopf = (f'<p style="margin:0 0 6px;"><strong style="color:{FARBE[see]}">{NAME[see]}</strong> – letzte klare Aufnahme {letzte[0].strftime("%d.%m.%Y")}: '
                f'<strong>{str(letzte[1]).replace(".", ",")} °C</strong>' + (f' · wärmster Wert {jahr}: {str(warm[0]).replace(".", ",")} °C am {warm[1].strftime("%d.%m.")}' if warm else '')
                + f' <span style="color:#64748b">({len(w)} Aufnahmen seit {jahre[0]})</span></p>')
        out.append(f'<div style="background:#fff;border:1px solid #cbd5e1;border-left:6px solid {FARBE[see]};border-radius:12px;padding:12px 14px;margin:8px 0;">' + kopf + grafik_see(see, w, jahr)
                   + f'<div style="font-size:.82rem;color:#334155;margin-top:4px;"><span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:{FARBE[see]};vertical-align:middle"></span> {jahr} &nbsp; '
                   f'<span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#94a3b8;vertical-align:middle"></span> frühere Jahre</div></div>')
    return ''.join(out), sum(len(v) for v in D.values())


if __name__ == '__main__':
    h, n = grafik(); open('/tmp/st.html', 'w').write('<html><body style="max-width:720px">' + h + '</body></html>'); print(n)
