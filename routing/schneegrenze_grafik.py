#!/usr/bin/env python3
"""Grafik „Schneegrenze vom Satelliten“ aus data/schneegrenze.csv (Branch schneegrenze, scripts/schneegrenze.py).
Dieser Winter als Punkte mit Linie, frühere Winter (seit 2017/18) als graues Band (Spannweite je halbem Monat)."""
import csv, datetime as dt

UNTEN, OBEN = 750, 1900


def wert(g):
    if not g: return None
    if g.startswith('<'): return UNTEN
    if g.startswith('>'): return OBEN
    return min(OBEN, max(UNTEN, int(g)))


def winter_von(d):
    return d.year if d.month >= 10 else d.year - 1


def tag_im_winter(d):
    return (d - dt.date(winter_von(d), 10, 1)).days


def daten(pfad='data/schneegrenze.csv'):
    out = []
    for r in csv.DictReader(open(pfad, encoding='utf-8')):
        if r['gueltig'] != '1': continue
        v = wert(r['schneegrenze_m'])
        if v is None: continue
        d = dt.date.fromisoformat(r['datum'])
        if d.month in (7, 8, 9): continue
        out.append((d, v))
    return out


def grafik(heute=None):
    D = daten()
    heute = heute or dt.date.today()
    jetzt = winter_von(heute)
    dieser = [(tag_im_winter(d), v, d) for d, v in D if winter_von(d) == jetzt]
    frueher = [(tag_im_winter(d), v) for d, v in D if winter_von(d) < jetzt]
    W, H, L, R, T, B = 680, 300, 52, 14, 14, 36
    tage = 243  # 1. Okt. bis 31. Mai
    X = lambda t: L + (W - L - R) * t / tage
    Y = lambda v: T + (H - T - B) * (OBEN - v) / (OBEN - UNTEN)
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Schneegrenze vom Satelliten: dieser Winter im Vergleich zu den Wintern seit 2017" style="width:100%;height:auto;display:block;font:12px system-ui,sans-serif">']
    for v in range(800, OBEN + 1, 200):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#e2e8f0"/><text x="{L - 6}" y="{Y(v) + 4:.1f}" text-anchor="end" fill="#64748b">{v:,}'.replace(',', '.') + ' m</text>')
    for i, m in enumerate(['Okt', 'Nov', 'Dez', 'Jan', 'Feb', 'Mär', 'Apr', 'Mai']):
        t = (dt.date(2001 if i < 3 else 2002, (10 + i - 1) % 12 + 1, 1) - dt.date(2001, 10, 1)).days
        s.append(f'<text x="{X(t + 15):.1f}" y="{H - 14}" text-anchor="middle" fill="#64748b">{m}</text><line x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{H - B}" y2="{H - B + 4}" stroke="#94a3b8"/>')
    # Alm-Höhe als Bezug
    s.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(1375):.1f}" y2="{Y(1375):.1f}" stroke="#9a3412" stroke-dasharray="4 4"/><text x="{W - R - 4}" y="{Y(1375) - 5:.1f}" text-anchor="end" fill="#9a3412">Obere Firstalm 1.375 m</text>')
    # Band früherer Winter: je 15 Tage 25.–75. Perzentil
    import statistics
    pts_o, pts_u = [], []
    for a in range(0, tage, 15):
        w = sorted(v for t, v in frueher if a <= t < a + 15)
        if len(w) >= 4:
            q = statistics.quantiles(w, n=4)
            pts_o.append((X(a + 7.5), Y(q[2]))); pts_u.append((X(a + 7.5), Y(q[0])))
    if pts_o:
        poly = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts_o + pts_u[::-1])
        s.append(f'<polygon points="{poly}" fill="#cbd5e1" opacity=".7"/>')
    if dieser:
        dieser.sort()
        s.append('<polyline fill="none" stroke="#0369a1" stroke-width="2.5" points="' + ' '.join(f'{X(t):.1f},{Y(v):.1f}' for t, v, _ in dieser) + '"/>')
        for t, v, d in dieser:
            s.append(f'<circle cx="{X(t):.1f}" cy="{Y(v):.1f}" r="4.5" fill="#0369a1" stroke="#fff" stroke-width="1.5"><title>{d.strftime("%d.%m.%Y")}: {"unter " if v == UNTEN else ("über " if v == OBEN else "")}{v:,} m</title></circle>'.replace(',', '.'))
    s.append('</svg>')
    leg = ('<div style="display:flex;gap:16px;flex-wrap:wrap;font-size:.85rem;color:#334155;margin:4px 0 0;">'
           f'<span><span style="display:inline-block;width:18px;height:4px;background:#0369a1;vertical-align:middle;border-radius:2px"></span> Winter {jetzt}/{str(jetzt + 1)[2:]}</span>'
           '<span><span style="display:inline-block;width:18px;height:10px;background:#cbd5e1;vertical-align:middle"></span> übliche Spanne der Winter seit 2017/18 (mittlere Hälfte)</span></div>')
    letzte = dieser[-1] if dieser else None
    kopf = ''
    if letzte:
        t, v, d = letzte
        txt = 'Schnee bis ganz unten (unter 750 m)' if v == UNTEN else ('kaum Schnee, auch ganz oben' if v == OBEN else f'Schnee ab etwa {v:,} m'.replace(',', '.'))
        kopf = f'<p id="sg-letzte" style="margin:0 0 8px;font-size:1.05rem;"><strong>Letzte klare Aufnahme, {d.strftime("%d.%m.%Y")}:</strong> {txt}.</p>'
    live = ('<script>(function(){var e=document.getElementById("sg-letzte");if(!e)return;'
            'fetch("https://raw.githubusercontent.com/FATILI80/alpenexperte.de/schneegrenze/schneegrenze.csv",{cache:"no-store"}).then(function(r){return r.text()}).then(function(t){'
            'var z=t.trim().split("\\n").map(function(l){return l.trim().split(",")}).filter(function(c){return c[2]==="1"&&c[3]});if(!z.length)return;var c=z[z.length-1],g=c[3],d=c[0].split("-");'
            'var txt=g.charAt(0)==="<"?"Schnee bis ganz unten (unter 750 m)":g.charAt(0)===">"?"kaum Schnee, auch ganz oben":"Schnee ab etwa "+(+g).toLocaleString("de-DE")+" m";'
            'e.innerHTML="<strong>Letzte klare Aufnahme, "+d[2]+"."+d[1]+"."+d[0]+":</strong> "+txt+".";}).catch(function(){});})();</script>')
    return kopf + ''.join(s) + leg + live, len(D)


if __name__ == '__main__':
    h, n = grafik(); open('/tmp/sg.html', 'w').write('<html><body style="max-width:720px">' + h + '</body></html>'); print(n)
