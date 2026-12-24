"""Kleine, handytaugliche SVG-Grafiken für das Daten-Kompendium (eine Achse, eine Farbe je Aussage, Werte beim Antippen)."""
import html
B = 360
T = lambda x, y, t, a='middle', g=11, f='#4b5563', w=400: f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{g}" fill="{f}"' + (f' font-weight="{w}" stroke="#fff" stroke-width="3" paint-order="stroke"' if w > 400 else '') + f'>{t}</text>'
from decimal import Decimal, ROUND_HALF_UP
Z = lambda v, n=1: str(Decimal(str(v)).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP)).replace('.', ',')   # kaufmännisch runden

def rahmen(h, inhalt, titel, unter='Tippe auf die Grafik für den Wert.', tabelle=''):
    return ('<figure class="kd"><svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg><p class="kd-w" aria-live="polite">%s</p>%s</figure>'
            % (B, h, html.escape(titel, quote=True), inhalt, unter, tabelle))

def tab(kopf, zeilen, name='Alle Zahlen'):
    return (f'<details class="kd-d"><summary>{name}</summary><table><thead><tr>' + ''.join(f'<th>{k}</th>' for k in kopf) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in z) + '</tr>' for z in zeilen) + '</tbody></table></details>')

def achse_y(x0, x1, y0, y1, mx, schritte, einheit=''):
    o = ''
    for s in schritte:
        y = y0 - (y0 - y1) * s / mx
        o += f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{"#94a3b8" if s == 0 else "#e2e8f0"}"/>' + T(x0 - 5, y + 4, f'{s}'.replace('.', ',') + (einheit if s == schritte[-1] else ''), 'end')
    return o

def balken(werte, marken, texte, farbe, mx, schritte, einheit='', hoehe=190, hell=None, beschrift=None, jede=1, luecke=2, titel='', tabelle='', unter=None):
    """werte: Liste; marken: Beschriftung der x-Achse; texte: Text beim Antippen; hell: Indexmenge in heller Farbe; beschrift: {index: text}"""
    x0, x1, y0, y1 = 34, B - 4, hoehe - 22, 18
    n = len(werte); br = (x1 - x0) / n; o = achse_y(x0, x1, y0, y1, mx, schritte, einheit); schild = ''
    for i, v in enumerate(werte):
        x = x0 + i * br + luecke / 2; w = br - luecke; h = (y0 - y1) * v / mx; r = min(3, w / 2, h)
        f = farbe[1] if hell and i in hell else farbe[0]
        p = f'M{x:.1f},{y0} V{y0 - h + r:.1f} Q{x:.1f},{y0 - h:.1f} {x + r:.1f},{y0 - h:.1f} H{x + w - r:.1f} Q{x + w:.1f},{y0 - h:.1f} {x + w:.1f},{y0 - h + r:.1f} V{y0} Z' if h > .3 else ''
        o += f'<g data-t="{html.escape(texte[i], quote=True)}">' + (f'<path d="{p}" fill="{f}"/>' if p else '') + f'<rect x="{x0 + i * br:.1f}" y="{y1 - 6}" width="{br:.1f}" height="{y0 - y1 + 24}" fill="transparent"/></g>'
        if marken[i] and i % jede == 0: o += T(x0 + i * br + br / 2, y0 + 15, marken[i])
        if beschrift and i in beschrift:
            hn = h if br > 24 else (y0 - y1) * max(werte[max(0, i - 1):i + 2]) / mx
            schild += T(x0 + i * br + br / 2, y0 - hn - 5, beschrift[i], 'middle', 11.5, '#111827', 700)
    return rahmen(hoehe, o + schild, titel, unter or 'Tippe auf einen Balken für den Wert.', tabelle)

def liegend(zeilen, farbe, mx, titel, unter, tabelle='', einheit='', links=106):
    """Waagrechte Balken: (Name, Wert, Anzeigetext, fett)"""
    o = ''; x0, x1 = links, B - 40
    for i, (n, v, t, fett) in enumerate(zeilen):
        y = 20 + i * 27; w = max((x1 - x0) * v / mx, 0)
        o += (f'<g data-t="{html.escape(n)}: {html.escape(t)}{html.escape(einheit)}">' + T(x0 - 8, y + 4, n, 'end', 12, '#111827', 700 if fett else 400)
              + (f'<path d="M{x0},{y - 8} H{x0 + w - min(3, w):.1f} Q{x0 + w:.1f},{y - 8} {x0 + w:.1f},{y - 8 + min(3, w):.1f} V{y + 8 - min(3, w):.1f} Q{x0 + w:.1f},{y + 8} {x0 + w - min(3, w):.1f},{y + 8} H{x0} Z" fill="{farbe}"/>' if w > .5 else f'<line class="p" x1="{x0}" x2="{x0}" y1="{y - 8}" y2="{y + 8}" stroke="{farbe}" stroke-width="2"/>')
              + T(x0 + w + 6, y + 4, t, 'start', 12, '#111827', 700 if fett else 400) + f'<rect x="0" y="{y - 13}" width="{B}" height="26" fill="transparent"/></g>')
    return rahmen(20 + len(zeilen) * 27, o, titel, unter, tabelle)
