#!/usr/bin/env python3
"""Langzeit-Auswertungen für die Region -> Seite. Zahlen: data/region.json und data/region-satelliten.json
(gerechnet mit langzeit_region_rechnen.py und langzeit_region_satelliten.py).
VORSCHAU = True: Die Seite liegt unter content/vorschau/, ist auf noindex gestellt und nirgends verlinkt."""
import sys, os, json, html
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, BOX, TAB
from daten_grafik import rahmen, tab, Z, B
VORSCHAU = False
ZIEL = 'content/vorschau/forschung.html' if VORSCHAU else 'content/klima/region.html'
E = json.load(open('data/region.json', encoding='utf-8')); SAT = json.load(open('data/region-satelliten.json', encoding='utf-8'))
q = Q('Abruf aller Daten: 27. Dezember 2026. Alle Auswertungen sind eigene Rechnungen aus den genannten Daten.')
MON = 'Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez'.split()
MONL = 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split()
ALT, NEU, INK, LEISE = '#84938a', '#1d5aa6', '#17352a', '#46584c'
DWD = ('Deutscher Wetterdienst – Climate Data Center (CC BY 4.0)', 'https://opendata.dwd.de/climate_environment/CDC/')
IGRA = ('NOAA – Integrated Global Radiosonde Archive, Stationen München-Riem und Oberschleißheim (frei zugänglich, Datenpolitik der WMO)', 'https://www.ncei.noaa.gov/products/weather-balloon/integrated-global-radiosonde-archive')
GKD = ('Bayerisches Landesamt für Umwelt – Gewässerkundlicher Dienst, Abfluss (CC BY 4.0)', 'https://www.gkd.bayern.de/')
KOS = ('Deutscher Wetterdienst – KOSTRA-DWD-2020, Starkregen-Statistik (CC BY 4.0)', 'https://opendata.dwd.de/climate_environment/CDC/grids_germany/return_periods/precipitation/KOSTRA/KOSTRA_DWD_2020/')
LWD = ('Lawinenwarndienst Bayern – Lageberichte der Region Bayerische Voralpen Mitte', 'https://lawinenwarndienst.bayern.de/')
CEL = ('CelesTrak – Bahndaten der aktiven Satelliten und Satellitenkatalog', 'https://celestrak.org/')
LAW = ('Lawler, Boley, Rein (2022): Visibility Predictions for Near-future Satellite Megaconstellations, Astronomical Journal 163, 21', 'https://arxiv.org/abs/2109.04328')
VOR = ('Vorkauf u. a. (2021): Schneeschmelze in den Schweizer Alpen 1958 bis 2019, Climatic Change', 'https://doi.org/10.1007/s10584-021-03027-x')
MCH = ('MeteoSchweiz: Klimawandel in der Schweiz, Stand Januar 2026', 'https://www.meteoswiss.admin.ch/dam/jcr:57054a03-32b5-4f0c-b0bb-858ce6500c4a/klimawandel_DFIE_v2026.pdf')
LFUH = ('Bayerisches Landesamt für Umwelt: Auswirkungen des Klimawandels auf Hochwasserabflüsse', 'https://www.lfu.bayern.de/wasser/klimawandel_wasserhaushalt/auswirkung_auf_wasserhaushalt/hochwasserabfluesse/index.htm')
PHL = ('Deutscher Wetterdienst – Liste aller Stellen im phänologischen Beobachternetz, ausgewertet am 27. Dezember 2026', 'https://opendata.dwd.de/climate_environment/CDC/help/PH_Beschreibung_Phaenologie_Stationen_Jahresmelder.txt')
APP = ('top agrar (2023): Wetterdienst erweitert WarnWetter-App um Pflanzenmeldungen', 'https://www.topagrar.com/acker/news/deutscher-wetterdienst-erweitert-warnwetter-app-um-phaenologische-pflanzenmeldungen-13329210.html')
PHB = ('Deutscher Wetterdienst: Phänologie und Suche nach Beobachtern', 'https://www.dwd.de/DE/klimaumwelt/klimaueberwachung/phaenologie/phaenologie_node.html')

# ---------- Bausteine
tsd = lambda v: f'{v:,}'.replace(',', '.')
minus = lambda t: t.replace('-', '−')
proz = lambda m: minus(f'{100 * (m["neu"] / m["alt"] - 1):+.0f} %')
winter = lambda j: f'{j - 1}/{str(j)[2:]}'
datum = lambda s: f'{int(s[8:])}.{int(s[5:7])}.{s[:4]}'
P = lambda t: f'<p class="kp">{t}</p>'
H3 = lambda i, t: f'<h3 id="{i}" style="color:#14532d;margin:30px 0 6px;font-size:1.2rem;line-height:1.3;scroll-margin-top:80px">{t}</h3>'
K = lambda zeilen: '<details class="kd-g"><summary>So gerechnet, und wo die Grenzen liegen</summary><ul class="ku">' + ''.join(f'<li>{z}</li>' for z in zeilen) + '</ul></details>'
def t_(x, y, s, a='middle', g=13, f=INK, w=400):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{g}" fill="{f}"' + (f' font-weight="{w}" stroke="#fff" stroke-width="3.5" paint-order="stroke"' if w > 400 else '') + f'>{s}</text>'
leg = lambda paare: '<p class="kd-l">' + ''.join(f'<span><i data-farbe="1" style="background:{f}"></i>{n}</span>' for f, n in paare) + '</p>'
def fig(h, inhalt, titel, tabelle='', legende='', unter='Antippen zeigt den Wert.'):
    return rahmen(h, inhalt, titel, unter, tabelle).replace('<svg', legende + '<svg', 1)
def gitter(x0, x1, y0, y1, bis, schritte, einheit=''):
    o = ''
    for s in schritte:
        y = y0 - (y0 - y1) * s / bis; o += f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{"#8a9a90" if s == 0 else "#dfe6dd"}"/>' + t_(x0 - 6, y + 4.5, tsd(s) + (einheit if s == schritte[-1] else ''), 'end', 12, LEISE)
    return o
def saeule(x, w, y0, h, f):
    if h < .4: return ''
    r = min(3, w / 2, h); return f'<path d="M{x:.1f},{y0} V{y0 - h + r:.1f} Q{x:.1f},{y0 - h:.1f} {x + r:.1f},{y0 - h:.1f} H{x + w - r:.1f} Q{x + w:.1f},{y0 - h:.1f} {x + w:.1f},{y0 - h + r:.1f} V{y0} Z" fill="{f}"/>'
fang = lambda x, y1, w, y0: f'<rect x="{x:.1f}" y="{y1}" width="{w:.1f}" height="{y0 - y1 + 24}" fill="transparent"/>'
def tipp(text, inhalt): return f'<g data-t="{html.escape(text, quote=True)}">{inhalt}</g>'

def zeitreihe(J, W, alt, neu, bis, schritte, titel, satz, kopf):
    """Eine Säule je Winter; waagrechte Linien = Mittel der beiden Zeiträume."""
    x0, x1, y0, y1 = 40, B - 6, 190, 24; a, z = J[0], J[-1]; br = (x1 - x0) / (z - a + 1); wert = dict(zip(J, W)); X = lambda j: x0 + (j - a) * br; o = gitter(x0, x1, y0, y1, bis, schritte, ' %')
    for j in range(a, z + 1):
        f = ALT if 1966 <= j <= 1995 else NEU if 1997 <= j <= 2026 else '#c3cec5'
        o += tipp(f'Winter {winter(j)}: ' + (satz(Z(wert[j], 0)) if j in wert else 'zu viele Lücken'), (saeule(X(j) + .5, br - 1, y0, (y0 - y1) * wert[j] / bis, f) if j in wert else '') + fang(X(j), y1, br, y0))
        if j % 10 == 0: o += t_(X(j) + br / 2, y0 + 17, str(j), g=12, f=LEISE)
    for p, e, m, f in ((max(1966, a), 1995, alt, '#4c5a51'), (1997, 2026, neu, '#0f3a73')):
        y = y0 - (y0 - y1) * m / bis; o += f'<line x1="{X(p):.1f}" x2="{X(e) + br:.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="#fff" stroke-width="5"/><line x1="{X(p):.1f}" x2="{X(e) + br:.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{f}" stroke-width="2.5"/>' + t_((X(p) + X(e) + br) / 2, y1 - 9, f'im Mittel {Z(m, 0)} %', f=f, w=700)
    return fig(214, o, titel, tab(['Winter', kopf], [[winter(j), Z(wert[j], 0) + ' %'] for j in J]), leg(((ALT, '1965/66 bis 1994/95'), (NEU, '1996/97 bis 2025/26'))), 'Eine Säule je Winter. Antippen zeigt den Wert.')

CSS = '''<style>
.kp{color:#1f2933;line-height:1.65;margin:0 0 12px}.ku{list-style:disc;padding-left:20px;margin:6px 0 4px;line-height:1.6;color:#1f2933}.ku li{margin:0 0 7px}
.kd{margin:12px 0 14px;background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:12px 10px 10px;color:#1f2933}
.kd svg{width:100%;max-width:640px;height:auto;display:block;margin:0 auto;font-family:inherit}
.kd [data-t]{cursor:pointer}.kd .an path,.kd .an circle.p,.kd .an rect.p{stroke:#111827;stroke-width:1.6}
.kd-w{margin:6px 0 0;font-size:.95rem;line-height:1.45;color:#374151;min-height:1.45em;text-align:center}.kd-w.an{font-weight:700;color:#111827}
.kd-l{display:flex;flex-wrap:wrap;gap:4px 16px;margin:0 0 6px;font-size:.92rem;line-height:1.4;color:#1f2933}.kd-l span{display:inline-flex;align-items:center;gap:7px}.kd-l i{width:14px;height:14px;border-radius:3px;flex:none}
.kd-d{margin-top:6px;font-size:.92rem;overflow-x:auto}.kd-d summary,.kd-g summary{cursor:pointer;color:#14532d;font-weight:700;padding:9px 0;min-height:44px;line-height:1.45}
.kd-d table{border-collapse:collapse;width:100%}.kd-d th,.kd-d td{padding:5px 6px;border-bottom:1px solid #e5e7eb;text-align:left;font-variant-numeric:tabular-nums}
.kd-g{margin:0 0 8px;font-size:.95rem}
.kpf{list-style:none;margin:10px 0 0;padding:0}.kpf li{padding:9px 0;border-top:1px solid #e1e8e0;line-height:1.4}.kpf li:first-child{border-top:0}.kpf .bz{display:flex;align-items:center;gap:8px;margin-top:4px}.kpf .bz i{height:14px;border-radius:0 3px 3px 0;background:#1d5aa6;flex:none;min-width:3px}.kpf .bz i.sp{background:#c2570c}.kpf small{color:#46584c;font-size:.92rem;white-space:nowrap}
.kfa{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:12px;margin:12px 0}.kfa>div{background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:12px 14px;line-height:1.55;color:#1f2933}.kfa h3{margin:0 0 6px;color:#14532d;font-size:1.08rem}.kfa p{margin:0}.khw{list-style:none;margin:0;padding:0}.khw li{padding:7px 0;border-top:1px solid #e1e8e0}.khw li:first-child{border-top:0}.khw small{color:#46584c;font-size:.92rem}
.kue{margin:12px 0 8px;padding:0;list-style:none;border-top:1px solid #b9c6b8}.kue a{display:flex;justify-content:space-between;gap:12px;align-items:center;min-height:48px;padding:7px 0;border-bottom:1px solid #b9c6b8;text-decoration:none!important;line-height:1.35}.kue span{hyphens:auto;min-width:0}.kue b{text-align:right;flex:0 0 auto;max-width:48%;color:#17352a}
</style>'''
b = [CSS]
b.append(BOX('Verglichen werden die 30 Jahre <b>1966 bis 1995</b> mit den 30 Jahren <b>1997 bis 2026</b>, wenn die Reihe lang genug ist. Es sind Statistiken der Vergangenheit, keine Vorhersagen. '
             '„Gesichert“ heißt: Gäbe es keine Veränderung, käme ein so deutlicher Trend in weniger als 5 von 100 Fällen zustande.', '#e0f2fe', '#0369a1'))
b.append('<details class="kd-g"><summary>Verfahren für Fachleute</summary><ul class="ku"><li>Trend nach Theil-Sen, Test nach Mann-Kendall (zweiseitig, mit Bindungskorrektur), Schwelle p &lt; 0,05.</li><li>Unsicherheit: 95-%-Bereich aus einem Block-Bootstrap der Residuen (Blöcke von fünf Jahren, 400 bis 2.000 Wiederholungen). Bei der Nullgradgrenze Bootstrap über ganze Jahre.</li>'
         '<li>Ein Winter oder Jahr zählt nur, wenn mindestens 85 % der Tage vorliegen, bei Schneehöhe, Abfluss und Wind mindestens 95 %.</li><li>Wo viele Monate zugleich geprüft werden, ist im Schnitt einer von zwanzig auch ohne echten Trend auffällig. Einzelne Monate deshalb nicht überbewerten.</li></ul></details>')

b.append('@@UEBERBLICK@@')

# ================= Winter
b.append(H2('winter', 'Winter und Schnee'))
R = E['regen']; b.append(H3('regen', 'Im Winter fällt öfter Regen statt Schnee'))
b.append(zeitreihe(R['jahre'], R['werte'], R['alt'], R['neu'], 40, (0, 10, 20, 30, 40), f'Anteil des Regens am Niederschlag von Dezember bis März, früher {Z(R["alt"], 0)} Prozent, heute {Z(R["neu"], 0)} Prozent', lambda v: f'{v} % kamen als Regen', 'Regenanteil'))
b.append(P(f'Von Dezember bis März kamen auf Höhe der Alm früher im Schnitt {Z(R["alt"], 0)} % des Niederschlags als Regen herunter, heute sind es {Z(R["neu"], 0)} %. Der Anstieg ist gesichert. In den Wintern 2022/23 und 2023/24 war es fast ein Drittel.' + q(*DWD) + q(*IGRA)))
b.append(K([f'Bis 1978 notierte der Beobachter an der Schwarzenkopfhütte (1.336 m) jeden Tag, ob Regen oder Schnee fiel. An {tsd(R["eichtage"])} solchen Tagen ist geeicht, bei welcher Temperatur in Alm-Höhe es regnet. Die Temperatur stammt vom nächtlichen Wetterballon bei München.',
            f'Probe: {R["pruef"]["winter"]} Winter wurden einzeln weggelassen und dann geschätzt. Der Fehler lag im Mittel bei {Z(R["pruef"]["abweichung"])} Prozentpunkten.',
            f'Trend: +{Z(R["je_jz"])} Prozentpunkte je Jahrzehnt, Unsicherheit {Z(R["von"])} bis {Z(R["bis"])}, p = {Z(R["p"], 3)}.',
            'Ab 1979 ist die Art des Niederschlags geschätzt, nicht beobachtet. 2006 zog die Station von der Schwarzenkopfhütte zur Oberen Firstalm um. Winter mit großen Lücken fehlen.']))

S = E['schnee']; b.append(H3('schneegrad', 'Ein Grad wärmer, rund zwölf Schneetage weniger'))
x0, x1, y0, y1 = 40, B - 10, 200, 24; Xs = lambda t: x0 + (t + 4) / 5 * (x1 - x0); Ys = lambda d: y0 - d / 200 * (y0 - y1); o = gitter(x0, x1, y0, y1, 200, (0, 50, 100, 150, 200))
for t in range(-4, 2): o += t_(Xs(t) - (6 if t == 1 else 0), y0 + 17, minus(f'{t} °'), g=12, f=LEISE)
o += f'<line x1="{Xs(-3.7):.1f}" x2="{Xs(.9):.1f}" y1="{Ys(S["achse0"] - 3.7 * S["je_grad"]):.1f}" y2="{Ys(S["achse0"] + .9 * S["je_grad"]):.1f}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>'
for j, t, d in S['punkte']: o += tipp(f'Winter {winter(j)}: {minus(Z(t))} °C im Mittel, {d} Schneetage', f'<circle class="p" cx="{Xs(t):.1f}" cy="{Ys(d):.1f}" r="5" fill="{NEU}" fill-opacity=".85" stroke="#fff"/><circle cx="{Xs(t):.1f}" cy="{Ys(d):.1f}" r="12" fill="transparent"/>')
o += t_(x0, 12, 'Tage mit mindestens 30 cm Schnee', 'start', 12, LEISE) + t_(x1, y0 + 35, 'Mitteltemperatur November bis April', 'end', 12, LEISE)
b.append(fig(242, o, 'Schneetage gegen Wintertemperatur an der Schwarzenkopfhütte, 42 Winter: je wärmer, desto weniger Tage', tab(['Winter', 'Temperatur', 'Schneetage'], [[winter(j), minus(Z(t)) + ' °C', d] for j, t, d in S['punkte']]), unter='Ein Punkt je Winter. Antippen zeigt den Wert.'))
b.append(P(f'In {S["n"]} Wintern an der Schwarzenkopfhütte (1.336 m) hat jedes Grad mehr rund {Z(-S["je_grad"], 0)} Schneetage gekostet (Unsicherheit ± {Z(S["je_grad_pm"], 0)}). Mehr Niederschlag gleicht einen Teil aus: 100 mm mehr brachten rund {Z(S["je_100mm"], 0)} Tage zusätzlich (± {Z(S["je_100mm_pm"], 0)}).' + q(*DWD)))
b.append(K(['Winter 1961/62 bis 2005/06. Danach zog die Station um, und die Schneehöhen an der Alm passen seit 2018/19 nicht mehr zu den Nachbarstationen.', f'Temperatur aus dem 1-km-Raster des DWD. Temperatur und Niederschlag zusammen erklären gut die Hälfte der Unterschiede (R² = {Z(S["r2"], 2)}).', 'Das beschreibt vergangene Winter. Wie viel Schnee künftige Winter bringen, folgt daraus nicht.']))

L = E['lawine']; ST = ('#ccff66', '#ffff00', '#ff9900', '#ff0000'); b.append(H3('lawine', 'Lawinenlage: an sechs von zehn Tagen Stufe 1'))
x0, x1, y0, y1 = 46, B - 6, 190, 14; o = gitter(x0, x1, y0, y1, 100, (0, 25, 50, 75, 100), ' %'); br = (x1 - x0) / 5; zl = []
for i, m in enumerate(('12', '1', '2', '3', '4')):
    v = L['monate'][m]; n = sum(v); y = y0; name = MONL[int(m) - 1]; zl.append([name, *v, n])
    for s in range(4):
        h = (y0 - y1) * v[s] / n
        if h: o += tipp(f'{name}: Stufe {s + 1} an {v[s]} von {n} Tagen ({Z(100 * v[s] / n, 0)} %)', f'<rect class="p" x="{x0 + i * br + 7:.1f}" y="{y - h:.1f}" width="{br - 14:.1f}" height="{h:.1f}" fill="{ST[s]}" stroke="#46584c" stroke-width=".8"/>' + (t_(x0 + (i + .5) * br, y - h / 2 + 5, Z(100 * v[s] / n, 0)) if h > 15 else ''))
        y -= h
    o += t_(x0 + (i + .5) * br, y0 + 17, MON[int(m) - 1], f=LEISE)
b.append(fig(214, o, 'Anteil der Lawinenstufen je Monat', tab(['Monat', 'Stufe 1', 'Stufe 2', 'Stufe 3', 'Stufe 4', 'Tage'], zl), leg(((ST[0], '1 gering'), (ST[1], '2 mäßig'), (ST[2], '3 erheblich'), (ST[3], '4 groß'))), 'Anteil der Tage in Prozent. Antippen zeigt die Zahl.'))
A = L['stufen']; n = L['tage']; pa = L['probleme']['alle']
b.append(P(f'Seit Dezember 2021 gab es {n} Tage mit Lagebericht für die Bayerischen Voralpen Mitte. An {Z(100 * A[0] / n, 0)} % galt Stufe 1, an {Z(100 * A[1] / n, 0)} % Stufe 2, an {Z(100 * A[2] / n, 0)} % Stufe 3. Stufe 4 gab es an einem einzigen Tag, dem 2. Februar 2022.' + q(*LWD)
           + f' Das häufigste Problem ist Triebschnee ({pa["wind_slab"]} % der Tage), ab März nasser Schnee ({L["probleme"]["3"]["wet_snow"]} %).'))
b.append(P('Stufe 1 heißt nicht sicher. Für jede Tour zählt der <a href="https://lawinenwarndienst.bayern.de/" target="_blank" rel="noopener">Lagebericht vom selben Tag</a>.'))
b.append(K(['Gezählt ist die höchste Stufe des Tages über alle Höhenlagen. Das Archiv beginnt am 8. Dezember 2021: fünf Winter ohne fehlende Tage und der laufende bis 27. Dezember 2026.', 'Fünf Winter sind zu kurz für einen Trend. Der Bericht gilt für eine ganze Region, nicht für einen Hang.', 'Aus den Tagen ohne Bericht (Mai bis November) gibt es keine Werte, auch wenn noch Schnee lag.']))

I = E['inversion']; b.append(H3('inversion', 'Oben wärmer als unten: im Winter seltener geworden'))
b.append(zeitreihe(I['jahre'], I['werte'], I['alt'], I['neu'], 60, (0, 20, 40, 60), 'Anteil der Wintertage, an denen es mittags auf Alm-Höhe wärmer war als am Boden in München', lambda v: f'an {v} % der Tage oben wärmer', 'Tage'))
b.append(P(f'Bei einer Inversion ist es mittags in 1.375 m Höhe wärmer als am Boden in München. Das traf von Dezember bis Februar früher auf {Z(I["alt"], 0)} % der Tage zu, heute auf {Z(I["neu"], 0)} %.' + q(*IGRA) + ' Für diese drei Monate ist der Rückgang gesichert, für November bis Januar nicht. Er ist deshalb ein Hinweis und kein Beweis.'))
b.append(K(['Verglichen wird im selben Ballonaufstieg: Lufttemperatur am Boden gegen 1.375 m, 12 Uhr Weltzeit.', 'Der Startplatz wechselte 1976 von Riem nach Oberschleißheim. Auch nur ab 1978 gerechnet bleibt der Rückgang gesichert.', 'Nebel wird dabei nicht gemessen. Eine Inversion ist nur die Voraussetzung für ein Nebelmeer.']))

# ================= Frühling
b.append(H2('fruehling', 'Frostgrenze und Frühling'))
N = E['null']; T4 = E['tau']['April']; N4 = N[3]; b.append(H3('nullgrad', 'Im April liegt die Frostgrenze gut 360 Meter höher'))
x0, x1, y0, y1 = 52, B - 6, 236, 18; o = gitter(x0, x1, y0, y1, 4000, (0, 1000, 2000, 3000, 4000), ' m'); br = (x1 - x0) / 12; Yh = lambda h: y0 - (y0 - y1) * h / 4000; zl = []
o += f'<line x1="{x0}" x2="{x1}" y1="{Yh(1375):.1f}" y2="{Yh(1375):.1f}" stroke="#b8741a" stroke-width="2" stroke-dasharray="6 4"/>' + t_(x0 + 7.2 * br, Yh(1375) + 17, 'Höhe der Alm (1.375 m)', g=12, f='#8a5210', w=700)
for i, v in enumerate(N):
    x = x0 + (i + .5) * br; g = v['von'] > 0 or v['bis'] < 0; dz = minus(f'{v["neu"] - v["alt"]:+d}'); zl.append([MONL[i], tsd(v['alt']) + ' m', tsd(v['neu']) + ' m', dz + ' m', 'ja' if g else 'nein'])
    o += tipp(f'{MONL[i]}: früher {tsd(v["alt"])} m, heute {tsd(v["neu"])} m ({dz} m, {"gesichert" if g else "nicht gesichert"})', f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{Yh(v["alt"]):.1f}" y2="{Yh(v["neu"]):.1f}" stroke="{NEU}" stroke-width="2"/><circle class="p" cx="{x:.1f}" cy="{Yh(v["alt"]):.1f}" r="5" fill="{ALT}" stroke="#fff"/><circle class="p" cx="{x:.1f}" cy="{Yh(v["neu"]):.1f}" r="6" fill="{NEU}" stroke="#fff"/>' + fang(x0 + i * br, y1, br, y0))
    if g: o += t_(x, Yh(max(v['alt'], v['neu'])) - 11, dz, g=12, w=700)
    o += t_(x, y0 + 17, MON[i][0], f=LEISE)
b.append(fig(260, o, 'Mittlere Höhe der Nullgradgrenze über München je Monat, früher und heute', tab(['Monat', 'früher', 'heute', 'Unterschied', 'gesichert'], zl), leg(((ALT, '1966 bis 1995'), (NEU, '1997 bis 2026'))), 'Mit Zahl: gesicherter Unterschied in Metern.'))
b.append(P(f'Jede Nacht steigt bei München ein Wetterballon auf. Im April lag die Nullgradgrenze früher im Mittel bei {tsd(N4["alt"])} m, heute bei {tsd(N4["neu"])} m. Auf Alm-Höhe waren früher {Z(T4["alt"], 0)} von 100 Aprilnächten frostfrei, heute sind es {Z(T4["neu"], 0)}.' + q(*IGRA) + ' Auch im März, Juni und August ist der Anstieg gesichert. Im Januar hat sich dagegen nichts getan.'))
b.append(P('Zum Vergleich: Für die Schweiz nennt MeteoSchweiz einen Anstieg um 500 bis 600 m seit 1961.' + q(*MCH)))
b.append(K([f'Aufstiege um 0 Uhr Weltzeit seit August 1955, zusammen {tsd(E["aufstiege"]["null_uhr"])}. Angegeben ist der Median: Die Hälfte der Nächte liegt darüber, die Hälfte darunter.', 'Das ist die freie Luft über dem Münchner Umland, 50 km (bis 1976) und 70 km (seitdem) nördlich der Alm, und keine Messung an der Alm.', 'Die Messgeräte wurden mehrmals gewechselt. Der Vergleich mit den Stationen Zugspitze und Hohenpeißenberg zeigt zwischen den beiden Zeiträumen höchstens 0,2 °C Verschiebung, und zwar zur kühlen Seite.']))

b.append(H3('pflanzen', 'Hasel und Schneeglöckchen blühen zwei Wochen früher')); mx = max(abs(p['tage']) for p in E['pflanzen']); li = ''
for p in E['pflanzen']:
    d = -p['tage']; li += f'<li><b>{p["name"]}</b> <small>{p["alt"]} → {p["neu"]}</small><div class="bz"><i data-farbe="1"{"" if d >= 0 else " class=sp"} style="width:{max(abs(d) / mx * 55, 1):.0f}%"></i><span>{"kein Unterschied" if d == 0 else f"{abs(d)} Tage " + ("früher" if d > 0 else "später")}</span></div></li>'
b.append('<figure class="kd">' + leg(((NEU, 'früher als 1966 bis 1995'), ('#c2570c', 'später'))) + f'<ul class="kpf">{li}</ul></figure>')
b.append(P(f'Der Vergleich beruht auf Meldungen von {E["pflanzen_stationen"]} Beobachtungsstellen im Umkreis von 30 km, seit 1951. Im Frühling und Sommer ist alles früher dran, im Herbst ändert sich wenig.' + q(*DWD)))
b.append(BOX('<h4 id="mitmachen" style="margin:0 0 6px;font-size:1.08rem;color:#14532d;scroll-margin-top:80px">Selbst Blühtermine melden</h4>Das Netz wird dünn: 1953 meldeten im Umkreis 14 Stellen, 2026 noch drei. Schliersee fehlt seit 1983, Kreuth seit 2014. Über 1.000 m gibt es in ganz Deutschland seit 2021 keine aktive Stelle mehr.' + q(*PHL)
             + '<ul class="ku"><li><b>Einmal melden:</b> In der Vollversion der WarnWetter-App lassen sich Pflanze, Stadium, Datum und Ort eintragen, am besten mit Foto.' + q(*APP) + '</li><li><b>Jedes Jahr melden:</b> Der Wetterdienst sucht laufend Freiwillige, die dieselben Pflanzen im Umkreis von 5 km beobachten.' + q(*PHB) + ' Das kann auch eine Schule oder ein Gartenbauverein übernehmen.</li></ul>'))
b.append(K(['Die Stellen liegen in den Tälern zwischen 480 und 790 m, nicht an der Alm.', 'Jede Stelle hat ihr eigenes Kleinklima. Deshalb wird für jedes Jahr und für jede Stelle ein eigener Wert gerechnet (Median-Politur). Meldungen mit mehr als 30 Tagen Abweichung bleiben draußen.', 'Alle Verschiebungen sind gesichert, außer bei der Herbstzeitlose. In den letzten Jahren stützt sich der Wert auf wenige Beobachter.']))

# ================= Wasser
b.append(H2('wasser', 'Bäche und Starkregen'))
W = E['bach']['weissach_oberach']; LE = E['bach']['leitzach_stauden']; RO = E['bach']['rottach_rottach']; b.append(H3('baeche', 'Im Mai und Juni führen die Bäche weniger Wasser'))
for x in (W, LE, RO): x['monate'].sort(key=lambda m: m['monat'])
x0, x1, y0, y1 = 34, B - 10, 200, 24; sch = (x1 - x0) / 12; Xm = lambda i: x0 + (i + .5) * sch; Yq = lambda v: y0 - v / 8 * (y0 - y1); o = gitter(x0, x1, y0, y1, 8, (0, 2, 4, 6, 8)) + t_(x0, 12, 'Weißach, Kubikmeter Wasser je Sekunde', 'start', 12, LEISE)
for k, f in (('alt', ALT), ('neu', NEU)): o += '<path d="M' + ' L'.join(f'{Xm(i):.1f},{Yq(m[k]):.1f}' for i, m in enumerate(W['monate'])) + f'" fill="none" stroke="{f}" stroke-width="2.5" stroke-linejoin="round"/>'
for i, m in enumerate(W['monate']):
    o += tipp(f'{MONL[m["monat"] - 1]}: früher {Z(m["alt"])}, heute {Z(m["neu"])} m³/s ({proz(m)})', f'<circle class="p" cx="{Xm(i):.1f}" cy="{Yq(m["alt"]):.1f}" r="4" fill="{ALT}" stroke="#fff"/><circle class="p" cx="{Xm(i):.1f}" cy="{Yq(m["neu"]):.1f}" r="4.5" fill="{NEU}" stroke="#fff"/>' + fang(Xm(i) - sch / 2, y1, sch, y0)) + t_(Xm(i), y0 + 17, MON[m['monat'] - 1][0], f=LEISE)
pz = lambda m: proz(m) + (' *' if m['p'] < .05 else '')
b.append(fig(224, o, 'Monatlicher Abfluss der Weißach, früher und heute', tab(['Monat', 'Leitzach', 'Weißach', 'Rottach'], [[MONL[a['monat'] - 1], pz(a), pz(c), pz(d)] for a, c, d in zip(LE['monate'], W['monate'], RO['monate'])], 'Alle drei Bäche (* = gesichert)'), leg(((ALT, '1966 bis 1995'), (NEU, '1997 bis 2026')))))
ch = lambda x, m: next(proz(z) for z in x['monate'] if z['monat'] == m).lstrip('−+')
b.append(P(f'Im Mai fließt in der Weißach {ch(W, 5)} weniger Wasser als früher, in der Leitzach {ch(LE, 5)}, in der Rottach {ch(RO, 5)}. Im Juni ist es ähnlich. Beides ist gesichert, das Plus im März noch nicht.' + q(*GKD)
           + f' Die Hälfte des Wassers von Januar bis Juli ist heute rund eine Woche früher abgeflossen (Leitzach {-LE["schwerpunkt"]["tage"]}, Weißach {-W["schwerpunkt"]["tage"]}, Rottach {-RO["schwerpunkt"]["tage"]} Tage).'))
b.append(P('Dazu passt eine Studie aus der Schweiz: Dort war der Schnee an Bergstationen je Jahrzehnt knapp drei Tage früher weg.' + q(*VOR)))
b.append(K(['Pegel Stauden (Leitzach, 111 km² Einzugsgebiet, ab 1951 gerechnet), Oberach (Weißach, 96 km², ab 1958), Rottach (31 km², ab 1951). Tagesmittel, das Jahr beginnt am 1. November.', 'Weniger Wasser im Mai kann auch an Regen und Verdunstung liegen, nicht nur am Schnee. Ob sich Pegel, Bachbett oder Entnahmen verändert haben, ist nicht geprüft.', 'Der Spitzingsee gehört zu keinem dieser Bäche. Er fließt nach Süden ab, über die Rote Valepp nach Tirol.']))

SP = [sum(x['spitze']['monate'][m] for x in E['bach'].values()) for m in range(12)]; ges, so = sum(SP), sum(SP[4:9]); b.append(H3('hochwasser', 'Hochwasser kommt meist zwischen Mai und September'))
x0, x1, y0, y1 = 34, B - 6, 180, 20; br = (x1 - x0) / 12; o = gitter(x0, x1, y0, y1, 40, (0, 10, 20, 30, 40))
for i, v in enumerate(SP): o += tipp(f'{MONL[i]}: {v} von {ges} Jahreshöchstwerten', saeule(x0 + i * br + 2, br - 4, y0, (y0 - y1) * v / 40, NEU if 4 <= i <= 8 else ALT) + fang(x0 + i * br, y1, br, y0)) + t_(x0 + (i + .5) * br, y0 + 17, MON[i][0], f=LEISE) + t_(x0 + (i + .5) * br, y0 - (y0 - y1) * v / 40 - 5, v, g=12, w=700)
b.append(fig(204, o, f'Monat des höchsten Abflusses im Jahr, drei Bäche, {ges} Jahreshöchstwerte seit 1971', tab(['Monat', 'Leitzach', 'Weißach', 'Rottach'], [[MONL[m], *(x['spitze']['monate'][m] for x in (LE, W, RO))] for m in range(12)]), unter='Zahl der Jahreshöchstwerte je Monat, drei Bäche zusammen.'))
b.append(P(f'{so} von {ges} Jahreshöchstwerten an Leitzach, Weißach und Rottach fielen in die Monate Mai bis September, im April kein einziger.' + q(*GKD) + ' Ob die Spitzen größer werden, lässt sich aus 56 Jahren nicht ablesen: An keinem der drei Bäche ist ein Trend gesichert. Das ist keine Entwarnung. Das Landesamt für Umwelt erwartet für Südbayern bis 2100 höhere Hochwasserabflüsse.' + q(*LFUH)))
klasse = lambda v, h: 'seltener als alle 100 Jahre' if v >= h[2] else 'alle 50 bis 100 Jahre' if v >= h[1] else 'alle 20 bis 50 Jahre' if v >= h[0] else 'öfter als alle 20 Jahre'
b.append('<div class="kfa">' + ''.join(f'<div><h3>{x["name"]}</h3><ul class="khw">' + ''.join(f'<li><b>{datum(d)}</b> {Z(v, 0) if v >= 100 else Z(v)} m³/s<br><small>amtlich {klasse(v, x["hq"])}</small></li>' for d, v in x['groesste']) + '</ul></div>' for x in (LE, W, RO)) + '</div>')
b.append(K(['Die Karten zeigen die drei größten Hochwasser seit November 1970, höchster Wert des Tages. Die Wiederkehrzeiten sind aus den amtlichen Hochwasserwerten (HQ20, HQ50, HQ100) am jeweiligen Pegel abgelesen.', 'Zum Schutz vor Hochwasser gelten nur die amtlichen Karten und Warnungen.']))

G = E['starkregen']['dauer']; b.append(H3('starkregen', 'Starkregen an der Alm gegen die amtliche Statistik'))
x0, x1 = 66, B - 58; X1 = lambda a: x0 + a / 1.15 * (x1 - x0); u = 30 + 5 * 34; zl = []
o = f'<line x1="{X1(1):.1f}" x2="{X1(1):.1f}" y1="20" y2="{u}" stroke="#c2570c" stroke-width="2"/>' + t_(X1(1), 13, '100-Jahre-Wert', g=12, f='#9a3412', w=700)
for i, g in enumerate(G):
    h, d, kl = g['top'][0]; y = 42 + i * 34; w = X1(h / g['k100']) - x0; x10 = X1(g['k10'] / g['k100'])
    o += tipp(f'{g["dauer"]}: {Z(h)} mm ab {datum(d)}, ' + ('mehr als der 100-Jahre-Wert' if kl.startswith('über') else f'amtlich alle {kl} Jahre') + f' (100-Jahre-Wert: {Z(g["k100"])} mm)',
              t_(x0 - 8, y + 5, g['dauer'].replace('Minuten', 'Min.').replace('Stunden', 'Std.').replace('Stunde', 'Std.'), 'end') + f'<rect class="p" x="{x0}" y="{y - 10}" width="{w:.1f}" height="20" rx="2" fill="{NEU}"/><line x1="{x10:.1f}" x2="{x10:.1f}" y1="{y - 13}" y2="{y + 13}" stroke="#fff" stroke-width="4"/><line x1="{x10:.1f}" x2="{x10:.1f}" y1="{y - 13}" y2="{y + 13}" stroke="{INK}" stroke-width="2"/>'
              + t_(max(x0 + w, X1(1)) + 6, y + 5, Z(h, 0) + ' mm', 'start', w=700) + f'<rect x="0" y="{y - 17}" width="{B}" height="34" fill="transparent"/>')
    zl += [[g['dauer'], f'{Z(a)} mm', datum(c), e + ' Jahre'] for a, c, e in g['top'][:3]]
b.append(fig(u + 6, o, 'Größte Niederschläge an der Alm seit 2006 im Vergleich zum amtlichen 100-Jahre-Wert', tab(['Dauer', 'Menge', 'Beginn', 'amtlich alle'], zl, 'Die drei größten je Dauer'), leg(((NEU, 'größter Wert seit 2006'), (INK, 'amtlicher 10-Jahre-Wert')))))
b.append(P('Seit Oktober 2006 misst die Station an der Alm alle zehn Minuten.' + q(*DWD) + f' Am 7. August 2008 fielen in einer Stunde {Z(G[1]["top"][0][0])} mm. Das kommt hier laut Wetterdienst nur alle 10 bis 20 Jahre vor.' + q(*KOS) + f' Ende Mai und Anfang Juni 2013 waren es {Z(G[4]["top"][0][0], 0)} mm in 72 Stunden, mehr als der amtliche 100-Jahre-Wert von {Z(G[4]["k100"], 0)} mm.'))
b.append(K([f'{Z(E["starkregen"]["gueltig"], 0)} % der Zeit sind gültig gemessen. Größere Lücken gab es 2009, 2012 und 2019, dort kann etwas fehlen.', 'KOSTRA gilt für ein Feld von 5 mal 5 km und hat hier je nach Dauer eine Unsicherheit von 17 bis 36 %.', 'Bei Schnee und Wind misst das Gerät zu wenig. Für Planungen gelten die Originaldaten des Wetterdienstes.']))

# ================= Himmel und Wind
b.append(H2('himmel', 'Satelliten und Sturm'))
b.append(H3('satelliten', 'Satelliten: in der Dezembernacht fast keine, im Juni bis zum Morgen')); FS = {'21. Dezember': '#2563a8', '20. März': '#7a3fb0', '21. Juni': '#c2570c'}
x0, x1, y0, y1 = 38, B - 8, 200, 24; Xt = lambda m: x0 + ((m - 1020) % 1440) / 855 * (x1 - x0); Yn = lambda v: y0 - v / 120 * (y0 - y1); std = (x1 - x0) / 14.25; o = gitter(x0, x1, y0, y1, 120, (0, 30, 60, 90, 120)) + t_(x0, 12, 'Satelliten in der Sonne, höher als 30° über der Alm', 'start', 12, LEISE)
for h in (18, 20, 22, 0, 2, 4, 6): o += t_(Xt(h * 60), y0 + 17, f'{h} Uhr' if h == 18 else str(h), g=12, f=LEISE)
for n_, R_ in SAT['naechte'].items(): o += '<path d="M' + ' L'.join(f'{Xt(r[0]):.1f},{Yn(r[1]):.1f}' for r in R_) + f'" fill="none" stroke="{FS[n_]}" stroke-width="2.5" stroke-linejoin="round"/>'
D_ = {n_: {r[0]: r for r in R_} for n_, R_ in SAT['naechte'].items()}; zl = []
for h in [*range(17, 24), *range(0, 8)]:
    s = [(n_.split()[1], D_[n_].get(h * 60)) for n_ in FS]; zl.append([f'{h} Uhr', *[str(round(r[1])) if r else 'hell' for _, r in s]]); a_ = max(x0, Xt(h * 60) - std / 2)
    o += tipp(f'{h} Uhr: ' + ', '.join(f'{a} ' + (str(round(r[1])) if r else 'noch hell') for a, r in s), fang(a_, y1, min(x1, Xt(h * 60) + std / 2) - a_, y0))
o += t_(Xt(60), Yn(65) + 22, 'Juni', f='#9a3412', w=700) + t_(Xt(60), y0 - 14, 'Dezember', f='#1d4f8c', w=700) + t_(Xt(21 * 60) + 8, Yn(27) - 6, 'März', 'start', f='#5b21b6', w=700)
b.append(fig(224, o, 'Zahl der von der Sonne beschienenen Satelliten über 30 Grad Höhe in drei Nächten', tab(['Uhrzeit', '21. Dezember', '20. März', '21. Juni'], zl), leg(tuple((f, n_) for n_, f in FS.items()))))
OR = SAT['im_orbit']; jn = [r[1] for r in SAT['naechte']['21. Juni']]; dz_ = [r[1] for r in SAT['naechte']['21. Dezember'] if r[0] >= 1260 or r[0] <= 180]; assert min(jn) >= 60 and max(dz_) < 1, (min(jn), max(dz_))
b.append(P(f'Um die Erde kreisen {tsd(SAT["satelliten"])} aktive Satelliten, {tsd(SAT["starlink"])} davon gehören zu Starlink.' + q(*CEL) + ' Rund 90 stehen jederzeit höher als 30° über der Alm. Zu sehen sind sie nur, solange die Sonne sie noch trifft. In der Dezembernacht ist das zwischen 21 und 3 Uhr praktisch keiner. In der Juninacht sind es zu jeder Stunde mindestens 60.'))
b.append(P(f'Für Sternfotos ohne Striche taugt also die Mitte der Winternacht. Ende 2018 waren {tsd(OR["2018"][0])} Satelliten im Orbit, abgeschaltete mitgezählt, heute sind es {tsd(OR["2026"][0])}. Laut einer Studie trifft das Problem Orte um den 50. Breitengrad am stärksten.' + q(*LAW) + ''))
b.append('<div class="kd"><p style="margin:0 0 8px;font-weight:700">Heute Nacht: helle Satelliten und Starlink-Ketten</p><button type="button" id="sat-knopf" style="border:0;background:#17352a;color:#fff;border-radius:6px;padding:10px 16px;font:600 1rem inherit;min-height:48px;cursor:pointer">Überflüge berechnen</button><div id="sat-o" aria-live="polite" style="margin-top:6px;line-height:1.55"></div></div>'
         '<script>(function(){var b=document.getElementById("sat-knopf"),o=document.getElementById("sat-o");b.addEventListener("click",function(){b.disabled=true;b.textContent="rechnet …";function lade(u){return new Promise(function(ok,f){var s=document.createElement("script");s.src=u;s.onload=ok;s.onerror=f;document.head.appendChild(s);});}(window.WZ?Promise.resolve():lade("/js/wz/_basis.js?v=20261226w")).then(function(){return lade("/js/wz/satelliten.js?v=@@SATV@@");}).then(function(){b.style.display="none";WZ.satelliten(o);}).catch(function(){b.disabled=false;b.textContent="Nochmal versuchen";});});})();</script>'.replace('@@SATV@@', __import__('re').search(r'js/wz/satelliten\.js\?v=([0-9a-z]+)', open('content/sternenhimmel/index.html', encoding='utf-8').read()).group(1)))
b.append(K(['Bahnen vom 27. Dezember 2026, gerechnet mit SGP4, nur Höhen unter 2.000 km. Mittel aus zwölf Zeitpunkten an vier Tagen.', 'Gezählt sind Satelliten in der Sonne, nicht die sichtbaren. Viele sind für das bloße Auge zu schwach, eine Kamera mit langer Belichtung erfasst mehr davon.', 'Die Zahlen veralten schnell, weil laufend neue Satelliten starten.']))

O = E['sturm']; ok = O['klassen']['ab 118 km/h']; b.append(H3('sturm', f'Orkanböen am Wendelstein: an {Z(sum(ok), 0)} Tagen im Jahr'))
x0, x1, y0, y1 = 28, B - 6, 170, 20; br = (x1 - x0) / 12; o = gitter(x0, x1, y0, y1, 4, (0, 1, 2, 3, 4))
for i, v in enumerate(ok): o += tipp(f'{MONL[i]}: im Schnitt {Z(v)} Tage mit Orkanböen', saeule(x0 + i * br + 2, br - 4, y0, (y0 - y1) * v / 4, NEU) + fang(x0 + i * br, y1, br, y0)) + t_(x0 + (i + .5) * br, y0 + 17, MON[i][0], f=LEISE) + t_(x0 + (i + .5) * br, y0 - (y0 - y1) * v / 4 - 5, Z(v), g=12, w=700)
b.append(fig(194, o, 'Tage mit Orkanböen ab 118 km/h am Wendelstein je Monat', tab(['Monat', *O['klassen']], [[MONL[m], *(Z(v[m]) for v in O['klassen'].values())] for m in range(12)]), unter='Mittlere Zahl der Tage je Monat.'))
b.append(P(f'Am Wendelstein (1.832 m) gab es im Schnitt an {Z(sum(ok), 0)} Tagen im Jahr Böen ab 118 km/h, davon mehr als drei im Dezember. Die beiden stärksten: {O["groesste"][0][1]} km/h am 27. Februar 1990 (Orkan Vivian) und {O["groesste"][1][1]} km/h am 26. Dezember 1999 (Orkan Lothar).' + q(*DWD)))
b.append(K([f'{O["jahre"]} Jahre mit fast vollständigen Messungen zwischen {O["von"]} und {O["bis"]}. 2012 wurde die Station geschlossen, neuere Werte gibt es nicht.', 'Ein freier Gipfel ist kein Maß für die Alm oder die Täler. Dort weht es meist deutlich schwächer.']))

# ================= Nutzen
b.append(H2('nutzen', 'Für Schulen, Behörden und Forschung'))
b.append('<div class="kfa"><div><h3>Schulen</h3><p>Fertige Aufgaben mit echten Daten stehen auf der <a href="/content/schule/index.html">Schulseite</a>. Neu möglich: Schneetage gegen Temperatur auftragen, Satelliten zählen und nachrechnen, den ersten Blütentag im Schulgarten mit den Werten seit 1951 vergleichen.</p></div>'
         '<div><h3>Gemeinden und Behörden</h3><p>Fertiges <a href="/content/behoerden/index.html">Datenblatt und Quellenvermerk</a>. Starkregen, Hochwassermonate, Regen statt Schnee und Lawinenstufen für genau diese Gegend, jeweils mit Quelle und Unsicherheit. Amtlich sind nur die Originaldaten von Wetterdienst und Landesamt für Umwelt.</p></div>'
         '<div><h3>Forschung</h3><p>Alles zum Herunterladen, mit Vorlagen und Zitat: <a href="/content/forschung/index.html">Daten für die Forschung</a>. Eigene Daten entstehen an zwei Stellen: in der <a href="/content/methodik/index.html">stündlichen Mitschrift</a> von Vorhersage und Messung seit Dezember 2026 und bei den Beobachtungen an der Alm. Alles andere sind Auswertungen fremder Daten, die jeder nachrechnen kann.</p></div></div>')
DAT = [('regenanteil-winter', 'Regenanteil Dezember bis März, je Winter'), ('schneetage-temperatur', 'Schneetage, Temperatur und Niederschlag, je Winter'), ('lawinenstufen-monate', 'Tage je Lawinenstufe und Monat'), ('inversion-wintermittag', 'Wintertage, an denen es oben wärmer war'),
       ('tauwetter-almhoehe', 'Frostfreie Nächte in Alm-Höhe, je Winter'), ('nullgradgrenze-monate', 'Höhe der Nullgradgrenze je Monat, zwei Zeiträume'), ('pflanzen-jahreswerte', 'Zwölf Pflanzenereignisse, Jahreswerte seit 1951'), ('baeche-monate', 'Abfluss je Monat, drei Bäche, zwei Zeiträume'), ('baeche-jahre', 'Jahresabfluss und Schmelztermin, drei Bäche'),
       ('starkregen-firstalm', 'Größte Niederschläge an der Alm mit Wiederkehrzeit'), ('satelliten-nacht', 'Satelliten über der Alm, alle 15 Minuten, drei Nächte'), ('sturmtage-wendelstein', 'Sturmtage am Wendelstein je Monat')]
SPALTEN = {  # Spalte: (Typ, Erklärung)
 'winter': ('string', 'Winter, 2025/26 = Dezember 2025 bis Frühjahr 2026'), 'jahr': ('year', 'Kalenderjahr'), 'hydrologisches_jahr': ('year', 'Jahr vom 1. November des Vorjahres bis 31. Oktober'), 'monat': ('integer', '1 = Januar bis 12 = Dezember'),
 'regenanteil_dez_maerz_prozent': ('number', 'geschätzter Anteil des Regens am Niederschlag, Dezember bis März, in Prozent der Menge'), 'niederschlagstage': ('integer', 'Tage mit mindestens 1 mm, die in die Rechnung eingehen'),
 'temperatur_nov_apr_c': ('number', 'Mitteltemperatur November bis April aus dem 1-km-Raster des DWD, °C'), 'tage_ab_30_cm': ('integer', 'Tage mit mindestens 30 cm Schnee, November bis April'), 'niederschlag_nov_apr_mm': ('integer', 'Niederschlag November bis April, mm'),
 'tage_stufe_1': ('integer', 'Tage mit Höchststufe 1 (gering)'), 'tage_stufe_2': ('integer', 'Tage mit Höchststufe 2 (mäßig)'), 'tage_stufe_3': ('integer', 'Tage mit Höchststufe 3 (erheblich)'), 'tage_stufe_4': ('integer', 'Tage mit Höchststufe 4 (groß)'),
 'anteil_tage_almhoehe_waermer_als_muenchen_prozent': ('number', 'Anteil der Tage von Dezember bis Februar, an denen es um 12 Uhr Weltzeit in 1.375 m wärmer war als am Boden, Prozent'), 'anteil_naechte_ueber_null_prozent': ('number', 'Anteil der Nächte von Dezember bis März mit mehr als 0 °C in 1.375 m, 0 Uhr Weltzeit, Prozent'),
 'median_1966_1995_m': ('integer', 'mittlere Höhe der Nullgradgrenze 1966 bis 1995 (Median), Meter über Meer'), 'median_1997_2026_m': ('integer', 'dasselbe für 1997 bis 2026'), 'aenderung_m': ('integer', 'Unterschied, Meter'), 'unsicher_von_m': ('integer', 'untere Grenze des 95-%-Bereichs, Meter'), 'unsicher_bis_m': ('integer', 'obere Grenze des 95-%-Bereichs, Meter'),
 'ereignis': ('string', 'Pflanze und Entwicklungsstufe'), 'tag_im_jahr': ('number', 'Tag im Jahr (1 = 1. Januar), Mittel der Stellen im Umkreis von 30 km'), 'bach': ('string', 'Bach und Pegel'),
 'mittel_1966_1995_m3s': ('number', 'mittlerer Abfluss 1966 bis 1995, m³/s'), 'mittel_1997_2026_m3s': ('number', 'mittlerer Abfluss 1997 bis 2026, m³/s'), 'aenderung_prozent': ('integer', 'Unterschied in Prozent'), 'p_trend_ganze_reihe': ('number', 'p-Wert des Mann-Kendall-Tests über die ganze Reihe'),
 'mittlerer_abfluss_m3s': ('number', 'mittlerer Abfluss des Jahres, m³/s'), 'schwerpunkttag_jan_jul': ('integer', 'Tag im Jahr, an dem die Hälfte des Wassers von Januar bis Juli abgeflossen ist'),
 'dauer': ('string', 'Dauer des Regens'), 'niederschlag_mm': ('number', 'Menge in dieser Dauer, mm'), 'beginn': ('date', 'Tag, an dem der Zeitraum beginnt'), 'wiederkehr_jahre_kostra': ('string', 'Wiederkehrzeit nach KOSTRA-DWD-2020, Jahre'), 'kostra_10_jahre_mm': ('number', 'amtlicher 10-Jahre-Wert, mm'), 'kostra_100_jahre_mm': ('number', 'amtlicher 100-Jahre-Wert, mm'),
 'tag': ('string', 'Datum der gerechneten Nacht'), 'uhrzeit': ('string', 'Ortszeit'), 'beleuchtet_ueber_30_grad': ('number', 'Satelliten in der Sonne, höher als 30 Grad'), 'davon_starlink': ('number', 'davon Starlink'), 'alle_ueber_30_grad': ('number', 'alle Satelliten höher als 30 Grad, auch im Erdschatten'), 'alle_ueber_10_grad': ('number', 'alle Satelliten höher als 10 Grad'),
 'ab_62_kmh': ('number', 'Tage je Monat mit Böen ab 62 km/h'), 'ab_88_kmh': ('number', 'Tage je Monat mit Böen ab 88 km/h'), 'ab_118_kmh': ('number', 'Tage je Monat mit Böen ab 118 km/h')}
URL = 'https://alpenexperte.de/'; TITEL = 'Langzeit-Auswertungen für die Gegend um den Spitzingsee'; STAND = E['stand']
kopf = lambda n_: open(f'data/reihen/{n_}.csv', encoding='utf-8').readline().strip().split(',')
paket = {'profile': 'tabular-data-package', 'name': 'spitzingsee-langzeit', 'title': TITEL, 'version': STAND, 'homepage': URL + ZIEL, 'licenses': [{'name': 'CC-BY-4.0', 'path': 'https://creativecommons.org/licenses/by/4.0/'}],
         'sources': [{'title': a, 'path': c} for a, c in (DWD, IGRA, GKD, KOS, LWD, CEL)],
         'resources': [{'name': n_, 'path': n_ + '.csv', 'title': t, 'profile': 'tabular-data-resource', 'encoding': 'utf-8', 'schema': {'fields': [{'name': k, 'type': SPALTEN[k][0], 'description': SPALTEN[k][1]} for k in kopf(n_)]}} for n_, t in DAT]}
json.dump(paket, open('data/reihen/datapackage.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
LD = {'@context': 'https://schema.org/', '@type': 'Dataset', 'name': TITEL + ' (1951 bis 2026)', 'description': 'Zehn Reihen aus öffentlichen Messungen für die Bayerischen Voralpen bei Schliersee: Regenanteil im Winter, Schneetage, Nullgradgrenze, Pflanzenentwicklung, Abfluss von Leitzach, Weißach und Rottach, Starkregen an der Oberen Firstalm und Sturmtage am Wendelstein.',
      'url': URL + ZIEL, 'inLanguage': 'de', 'version': STAND, 'license': 'https://creativecommons.org/licenses/by/4.0/', 'isAccessibleForFree': True, 'creator': {'@type': 'Organization', 'name': 'alpenexperte.de', 'url': URL}, 'temporalCoverage': '1951-01-01/' + STAND,
      'spatialCoverage': {'@type': 'Place', 'name': 'Bayerische Voralpen um Spitzingsee, Schliersee und Tegernsee', 'geo': {'@type': 'GeoShape', 'box': '47.40 11.45 47.95 12.25'}}, 'keywords': ['Spitzingsee', 'Schliersee', 'Tegernsee', 'Schnee', 'Nullgradgrenze', 'Phänologie', 'Abfluss', 'Starkregen', 'Lawinen', 'Satelliten'],
      'isBasedOn': [c for _, c in (DWD, IGRA, GKD, KOS, LWD, CEL)], 'distribution': [{'@type': 'DataDownload', 'name': t, 'encodingFormat': 'text/csv', 'contentUrl': f'{URL}data/reihen/{n_}.csv'} for n_, t in DAT]}
b.append('<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + '</script>')
b.append(H3('dateien', 'Dateien zum Herunterladen'))
b.append('<ul class="ku">' + ''.join(f'<li><a href="/data/reihen/{n_}.csv" download>{t}</a> (CSV)</li>' for n_, t in DAT) + '<li><a href="/data/reihen/rechenweg.txt" download>Rechenweg als Python-Programm</a>, vom Abruf bis zum Ergebnis</li><li><a href="/data/reihen/datapackage.json" download>Erklärung aller Spalten</a> (maschinenlesbar, Frictionless Data Package)</li></ul>')
b.append(P('Probe am 27. Dezember 2026: Auf einem zweiten Rechner wurden alle Daten neu geladen und neu gerechnet. Alle zwölf Dateien waren gleich.'))
b.append(P('Lizenz der Auswertungen: <a href="https://creativecommons.org/licenses/by/4.0/deed.de" target="_blank" rel="license noopener">CC BY 4.0</a>. Ausgenommen sind Lawinenstufen und Satellitenzahlen, ihre Quellen nennen keine offene Lizenz (<a href="/rechtliches/datennutzung.html">Einzelheiten</a>). Bitte „alpenexperte.de“ und die jeweilige Datenquelle nennen, zum Beispiel so: alpenexperte.de (2026): ' + TITEL + ', Stand 27.12.2026, <span style="overflow-wrap:anywhere">' + URL + ZIEL + '</span>, abgerufen am …'))
b.append(BOX('Diese Auswertungen hat niemand Unabhängiges geprüft. Programmcode und Rechnungen sind mit Hilfe von KI entstanden. Für amtliche Zwecke und für die Sicherheit am Berg gelten die Originalquellen. Wer einen Fehler findet: Eine <a href="/impressum.html">Nachricht</a> genügt, Korrekturen stehen im <a href="/content/methodik/index.html#fehler">Fehlerbuch</a>.', '#fef9c3', '#a16207'))
b.append(q.liste())
b.append('''<script>
(function(){document.querySelectorAll('.kd').forEach(function(f){var w=f.querySelector('.kd-w');if(!w)return;f.querySelectorAll('[data-t]').forEach(function(g){function z(){f.querySelectorAll('.an').forEach(function(x){x.classList.remove('an');});g.classList.add('an');w.classList.add('an');w.textContent=g.getAttribute('data-t');}g.addEventListener('click',z);g.addEventListener('mouseenter',z);});});})();
</script>''')
UEB = [('regen', 'Regen statt Schnee im Winter', f'{Z(R["alt"], 0)} → {Z(R["neu"], 0)} %'), ('schneegrad', 'Ein Grad wärmer', f'{minus(Z(S["je_grad"], 0))} Schneetage'), ('lawine', 'Lawinenstufe 1', f'{Z(100 * A[0] / n, 0)} % der Tage'),
       ('inversion', 'Oben wärmer als unten', f'{Z(I["alt"], 0)} → {Z(I["neu"], 0)} %'), ('nullgrad', 'Frostgrenze im April', f'+{N4["neu"] - N4["alt"]} m'), ('pflanzen', 'Hasel blüht', f'{-E["pflanzen"][0]["tage"]} Tage früher'),
       ('baeche', 'Weißach im Mai', '−' + ch(W, 5) + ' Wasser'), ('hochwasser', 'Hochwasser Mai bis September', f'{so} von {ges}'), ('starkregen', 'Regen in 72 Stunden', f'{Z(G[4]["top"][0][0], 0)} mm'), ('satelliten', 'Satelliten, Dezember um 0 Uhr', 'fast keine'), ('sturm', 'Orkanböen am Wendelstein', f'{Z(sum(ok), 0)} Tage im Jahr')]
b[b.index('@@UEBERBLICK@@')] = '<ul class="kue">' + ''.join(f'<li><a href="#{i_}"><span>{t}</span><b>{w}</b></a></li>' for i_, t, w in UEB) + '</ul>'
lies = lambda f: open(f, encoding='utf-8').read()
open('data/reihen/rechenweg.txt', 'w', encoding='utf-8').write(lies('routing/langzeit_region_holen.py') + '\n\n# ' + '=' * 70 + '\n\n' + lies('routing/langzeit_region_rechnen.py') + '\n\n# ' + '=' * 70 + '\n\n' + lies('routing/langzeit_region_satelliten.py'))
os.makedirs(os.path.dirname(ZIEL), exist_ok=True)
seite(ZIEL, 'Langzeit-Auswertungen für den Spitzingsee und die Region', 'Was sich am Spitzingsee verändert hat',
      'Schnee, Frost, Bäche, Starkregen, Lawinen, Satelliten: elf Auswertungen aus öffentlichen Messreihen, die bis 1951 zurückreichen.', '',
      [('winter', 'Winter'), ('fruehling', 'Frühling'), ('wasser', 'Wasser'), ('himmel', 'Himmel und Wind'), ('nutzen', 'Für Schulen, Behörden, Forschung'), ('quellen', 'Quellen')],
      ''.join(b).replace('<table>', '<table data-keine-karten>'), 'Elf Langzeit-Auswertungen für die Gegend um den Spitzingsee aus öffentlichen Messreihen, mit Quellen, Grenzen und Dateien.', 'Langzeit-Auswertungen',
      '<a href="/content/klima/index.html">Klima am Spitzing</a> · <a href="/content/daten/index.html">Daten-Kompendium</a> · <a href="/content/methodik/index.html">So wird gemessen und gerechnet</a>')
if VORSCHAU:
    s = lies(ZIEL); i = s.find('<head>') + 6; s = s[:i] + '<meta name="robots" content="noindex,nofollow">' + s[i:]; open(ZIEL, 'w', encoding='utf-8').write(s)
