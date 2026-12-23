#!/usr/bin/env python3
"""Rubrik-Farben für alle Seiten (23.12.2026, Fatihs Wunsch: „Kategorien deutlicher, andere Farben, alle Seiten“).

Jede <h2> im <main> wird ein farbiger Balken; weiße Kacheln bis zur nächsten <h2> bekommen
denselben Farbstreifen links und einen leichten Farbton. Die Farbe richtet sich nach dem Thema
der Überschrift (z. B. Wetter immer blau, Lawinen/Sicherheit immer orange-rot), sonst nach der Reihenfolge.

Idempotent: bearbeitete Überschriften tragen data-rf, Kacheln data-rfk. Läuft beim Deploy über nav_werkzeuge_inject.
Ausgenommen: dunkle Seiten (Sternenhimmel), Rechtstexte, Seiten mit eigener Farbgebung (wetter-webcams.html).
"""
import glob, os, re

AUSNAHMEN = ('content/sternenhimmel/', 'datenschutz.html', 'impressum.html', 'bildnachweis.html', 'agb.html',
             'wetter-webcams.html', 'vendor/', 'node_modules/', '404.html', 'offline.html')

THEMEN = [  # (Farbe, Stichwörter) – erste Übereinstimmung gilt
    ('#c2410c', ('lawin', 'notfall', 'sicherheit', 'gefahr', 'warnung', 'achtung', 'risiko', 'erste hilfe', '⚠', '🆘', '🚨')),
    ('#1d4ed8', ('wetter', 'prognose', 'regen', 'gewitter', 'föhn', 'wind', 'temperatur', 'klima', '🌡', '⛅', '🌧', '⛈')),
    ('#0369a1', ('schnee', 'winter', 'rodel', 'ski', 'langlauf', 'schneeschuh', 'eis', '❄', '🛷', '⛷')),
    ('#4338ca', ('stern', 'nacht', 'himmel', 'mond', 'sonne', 'licht', 'satellit', '🌌', '🔭', '🌙', '☀')),
    ('#9a3412', ('hütte', 'alm', 'einkehr', 'essen', 'gastro', 'restaurant', 'übernacht', 'café', 'cafe', '🏠', '🍽', '🛏')),
    ('#b45309', ('gravel', 'mtb', 'rad', 'bike', 'e-bike', 'fahr', '🚴', '🚵')),
    ('#15803d', ('wander', 'tour', 'route', 'weg', 'gipfel', 'aufstieg', 'steig', 'klett', '🥾', '⛰', '🏔')),
    ('#be185d', ('kind', 'familie', 'spiel', 'entdeck', '👨', '👧', '🧒')),
    ('#166534', ('natur', 'tier', 'pflanze', 'wald', 'blume', 'vogel', 'wild', 'see', '🌲', '🦊', '🌿', '🌸')),
    ('#7c3aed', ('foto', 'webcam', 'bild', 'video', 'karte', 'gpx', '3d', 'profil', '📹', '📸', '🗺')),
    ('#0f766e', ('werkzeug', 'rechner', 'check', 'planer', 'packliste', 'ausrüstung', '🧰', '🧮', '🎒')),
]
REIHE = ['#0f766e', '#1d4ed8', '#7c3aed', '#b45309', '#be185d', '#475569']

def farbe(text, i):
    t = re.sub(r'<[^>]+>', '', text).lower()
    for c, worte in THEMEN:
        if any(w in t for w in worte):
            return c
    return REIHE[i % len(REIHE)]

def dunkel(hexwert):
    h = hexwert.lstrip('#')
    if len(h) == 3: h = ''.join(x * 2 for x in h)
    if len(h) != 6: return True
    r, g, b = (int(h[k:k + 2], 16) / 255 for k in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b < 0.45

H2 = re.compile(r'<h2\b([^>]*)>(.*?)</h2>', re.S)
KARTE = re.compile(r'<(div|a)\b([^>]*?)style="([^"]*?background:\s*#(?:fff|ffffff)\s*;[^"]*?border:[^"]*?border-radius[^"]*?)"', re.S)

def h2_neu(m, c):
    attr, inhalt = m.group(1), m.group(2)
    if 'data-rf' in attr:
        return m.group(0)
    st = re.search(r'style="([^"]*)"', attr)
    alt = st.group(1) if st else ''
    fm = re.search(r'(?:^|;)\s*color:\s*(#[0-9a-fA-F]{3,6})', alt)
    if fm and not dunkel(fm.group(1)):  # helle Schrift = Überschrift auf dunklem Grund – nicht anfassen
        return m.group(0)
    if 'background' in alt:
        return m.group(0)
    neu = (alt.rstrip(';') + ';' if alt else '') + f'background:{c};color:#fff;padding:10px 14px;border-radius:12px;line-height:1.3'
    attr2 = re.sub(r'style="[^"]*"', f'style="{neu}"', attr) if st else attr + f' style="{neu}"'
    inhalt = re.sub(r'(<a\b[^>]*?)(>)', r'\1 style="color:#fff"\2', inhalt) if '<a' in inhalt and 'style="color:#fff"' not in inhalt else inhalt
    return f'<h2{attr2} data-rf="{c}">{inhalt}</h2>'

def karte_neu(m, c):
    tag, vor, st = m.group(1), m.group(2), m.group(3)
    if 'data-rfk' in vor:
        return m.group(0)
    return f'<{tag}{vor}data-rfk="{c}" style="{st.rstrip(";")};border-left:6px solid {c};background:{c}0d"'

KLASSE = re.compile(r'<div class="(wz-k|wl-gr)"([^>]*)>\s*(?:<h3>(.*?)</h3>)?', re.S)
def klasse_neu(m, c):
    if 'data-rfk' in m.group(2):
        return m.group(0)
    if m.group(1) == 'wl-gr' and m.group(3):  # Gruppen der Werkzeugliste: eigene Farbe je Gruppe
        c = farbe(m.group(3), 0)
    kopf = f'<h3 style="color:{c}">{m.group(3)}</h3>' if m.group(3) is not None else ''
    return f'<div class="{m.group(1)}"{m.group(2)} data-rfk="{c}" style="border-left:6px solid {c};background:{c}0d;padding-left:12px;border-radius:12px">{kopf}'

def seite(text):
    a = text.find('<main')
    b = text.find('</main>')
    if a < 0 or b < 0:
        return text
    main = text[a:b]
    teile = re.split(r'(?=<h2\b)', main)
    aus, i = [teile[0]], 0
    for t in teile[1:]:
        m = H2.match(t)
        if not m:
            aus.append(t); continue
        vorhanden = re.search(r'data-rf="(#[0-9a-f]{6})"', m.group(1))
        c = vorhanden.group(1) if vorhanden else farbe(m.group(2), i)
        kopf = h2_neu(m, c)
        if 'data-rf' not in kopf:  # Überschrift ausgelassen (dunkler Bereich) → Kacheln auch nicht
            aus.append(t); i += 1; continue
        rest = KARTE.sub(lambda k: karte_neu(k, c), t[m.end():])
        rest = KLASSE.sub(lambda k: klasse_neu(k, c), rest)
        aus.append(kopf + rest); i += 1
    return text[:a] + ''.join(aus) + text[b:]

def main():
    n = 0
    for f in glob.glob('**/*.html', recursive=True):
        f = f.replace(os.sep, '/')
        if f.startswith(AUSNAHMEN) or any(x in f for x in AUSNAHMEN) or f.startswith('_'):
            continue
        s = open(f, encoding='utf-8').read()
        neu = seite(s)
        if neu != s:
            open(f, 'w', encoding='utf-8').write(neu); n += 1
    print('Rubrik-Farben gesetzt:', n)

if __name__ == '__main__':
    main()
