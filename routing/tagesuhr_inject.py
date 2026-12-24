#!/usr/bin/env python3
"""Kasten „Welche Tageszeit ist im Sommer am besten?“ (Regen und Gewitter je Stunde) auf der Wander- und der Gravel-Seite.
Zahlen aus data/kompendium.json. Nach gravel_werkzeuge_build.py / wandern_werkzeuge_build.py erneut ausführen (ersetzt sich selbst)."""
import json, re
D = json.load(open('data/kompendium.json', encoding='utf-8'))
R, G = D['regen_jja']['ab01'], D['gewitter']['anteil']
H = range(6, 23); X0, X1 = 58, 356; BR = (X1 - X0) / len(H)
Z = lambda v: f'{v:.1f}'.replace('.', ',')
def text(x, y, t, a='middle', g=11, f='#4b5563', fett=False):
    return f'<text x="{x:.1f}" y="{y}" text-anchor="{a}" font-size="{g}" fill="{f}"' + (' font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke"' if fett else '') + f'>{t}</text>'
def reihe(w, unten, hoch, mx, farbe, hell, name, einheit):
    o = text(X0 - 8, unten - hoch / 2 + 4, name, 'end', 12, '#111827') + f'<line x1="{X0}" x2="{X1}" y1="{unten}" y2="{unten}" stroke="#94a3b8"/>'
    for i, h in enumerate(H):
        x = X0 + i * BR + 1; b = BR - 2; y = unten - hoch * w[h] / mx; r = min(2.5, unten - y)
        o += f'<path d="M{x:.1f},{unten} V{y + r:.1f} Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} H{x + b - r:.1f} Q{x + b:.1f},{y:.1f} {x + b:.1f},{y + r:.1f} V{unten} Z" fill="{hell if 9 <= h < 13 else farbe}"><title>{h} bis {h + 1} Uhr: {name} {Z(w[h])} %</title></path>'
    return o
mitte = lambda h: X0 + (h - 6 + .5) * BR
SVG = ('<svg viewBox="0 0 360 158" role="img" aria-label="Regen und Gewitter im Sommer nach Uhrzeit: von 9 bis 13 Uhr am seltensten, am Abend am häufigsten" style="width:100%;max-width:600px;height:auto;display:block;margin:6px auto 2px;font-family:inherit;">'
       + f'<rect x="{X0 + 3 * BR:.1f}" y="4" width="{4 * BR:.1f}" height="134" rx="6" fill="#dcfce7"/>' + text(X0 + 5 * BR, 17, 'beste Zeit', g=11.5, f='#14532d')
       + reihe(R, 74, 44, 20, '#0369a1', '#7dd3fc', 'Regen', '%') + reihe(G, 136, 44, 5, '#b45309', '#fcd34d', 'Gewitter', '%')
       + text(mitte(20), 28, '19 %', g=11.5, f='#111827', fett=True) + text(mitte(10.5), 38, '14 %', g=11.5, f='#111827', fett=True)
       + text(mitte(18.5), 90, '4,8 %', g=11.5, f='#111827', fett=True) + text(mitte(10.5), 126, '0,4 %', g=11.5, f='#111827', fett=True)
       + ''.join(text(mitte(h), 152, f'{h} Uhr' if h == 6 else h) for h in (6, 9, 12, 15, 18, 21)) + '</svg>')
assert round(sum(R[9:13]) / 4) == 14 and round(max(R[18:22])) == 19 and round(sum(G[9:13]) / 4, 1) == .4 and round(max(G), 1) == 4.8, (R[9:13], G[9:13])
def kasten(heute):
    return ('<!--TAGESUHR--><details id="tagesuhr" style="background:#fff;border:1px solid #cbd5e1;border-left:6px solid #0369a1;border-radius:12px;padding:4px 14px;margin:14px 0 20px;color:#1f2933;line-height:1.55;scroll-margin-top:140px;">'
            '<summary style="cursor:pointer;font-weight:700;color:#14532d;font-size:1.08rem;padding:9px 0;min-height:44px;">☔ Welche Tageszeit ist im Sommer am besten?</summary>' + SVG
            + '<p style="margin:8px 0;"><b>Von 9 bis 13 Uhr ist es am ruhigsten.</b> Dann regnet es selten, und Gewitter sind die Ausnahme. Ab 14 Uhr nehmen Gewitter deutlich zu, die meisten gibt es von 17 bis 21 Uhr.</p>'
            f'<p style="margin:0 0 10px;font-size:.88rem;color:#4b5563;">Anteil der Stunden mit Regen an der Oberen Firstalm (Juni bis August 2007 bis 2026) und mit Gewitter am Wendelstein (Mai bis August 1981 bis 2011). Mittelwerte, keine Vorhersage: Für heute gilt {heute}. Quelle: Deutscher Wetterdienst, eigene Auswertung. <a href="/content/daten/index.html#wandern">Alle Zahlen im Daten-Kompendium</a></p>'
            '</details><script>(function(){var m=new Date().getMonth()+1,d=document.getElementById("tagesuhr");if(d&&(m>4&&m<10||location.hash==="#tagesuhr"))d.open=true;})();</script><!--/TAGESUHR-->\n')
for f, vor, heute in (('content/wandern/index.html', '<!--WANDERN-WERKZEUGE-START-->', 'der Gewitter-Check oben'), ('gravel.html', '<h2 id="karte-alle"', 'die Ampel oben')):
    s = re.sub(r'<!--TAGESUHR-->.*?<!--/TAGESUHR-->\n?', '', open(f, encoding='utf-8').read(), flags=re.S)
    assert s.count(vor) == 1, (f, s.count(vor)); s = s.replace(vor, kasten(heute) + vor)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
