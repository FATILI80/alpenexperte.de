#!/usr/bin/env python3
"""Daten-Kompendium -> content/daten/index.html. Zahlen aus data/kompendium.json (Auswertungen vom 24.12.2026), Verzeichnis aus daten_katalog.py."""
import sys, os, json, html, datetime as dt, statistics as st
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, BOX, TAB
P = lambda t: f'<p class="kp">{t}</p>'
UL = lambda x: '<ul class="ku">' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'
from daten_grafik import balken, liegend, rahmen, tab, achse_y, T, Z, B
from daten_katalog import K as KAT
D = json.load(open('data/kompendium.json', encoding='utf-8'))
q = Q('Stand: 24. Dezember 2026, vier Quellen am 27. Dezember ergänzt. Alle Auswertungen sind eigene Rechnungen aus den genannten Daten.')
MON = 'Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez'.split()
MONL = 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split()
DWD = ('Deutscher Wetterdienst – Climate Data Center, freie Klimadaten (CC BY 4.0)', 'https://opendata.dwd.de/climate_environment/CDC/')
GMN = ('Global Meteor Network – gemessene Meteorbahnen (CC BY 4.0); Vida u. a. (2021), Monthly Notices of the Royal Astronomical Society 506, 5046–5074', 'https://globalmeteornetwork.org/data/')
KP = ('GFZ Helmholtz-Zentrum für Geoforschung – Kp-Index seit 1932 (CC BY 4.0)', 'https://kp.gfz.de/')
S2 = ('ESA / Copernicus – Sentinel-2, eigene Auswertung der Schneegrenze', 'https://earth-search.aws.element84.com/v1')
UNF = ('Statistische Ämter des Bundes und der Länder – Unfallatlas 2016 bis 2025 (dl-de/by-2-0)', 'https://unfallatlas.statistikportal.de/')
SVZ = ('Bayerische Straßenbauverwaltung – Straßenverkehrszählung 2021 (BAYSIS)', 'https://www.baysis.bayern.de/')
SWOT = ('NASA / CNES – SWOT, Höhe von Seen (LakeSP), abgerufen über Hydrocron', 'https://podaac.jpl.nasa.gov/SWOT')
LFU = ('Bayerisches Landesamt für Umwelt – Gewässerkundlicher Dienst (CC BY 4.0)', 'https://www.gkd.bayern.de/')
EFDA = ('Viana-Soto u. a. (2026): European Forest Disturbance Atlas 3.0, Technische Universität München (CC BY 4.0)', 'https://zenodo.org/records/21722408')
HAN = ('Hansen u. a. – Global Forest Change 2000 bis 2025, Universität Maryland (CC BY 4.0)', 'https://glad.earthengine.app/view/global-forest-change')
BM = ('NASA Black Marble – Jahreswerte VNP46A4 (Suomi NPP) und VJ146A4 (NOAA-20), eigene Auswertung', 'https://blackmarble.gsfc.nasa.gov/')
SPA = ('GeoSphere Austria – SPARTACUS, tägliche Temperatur und Sonne seit 1961 (CC BY 4.0)', 'https://data.hub.geosphere.at/')
MCD = ('NASA / ORNL DAAC – MODIS Land Cover Dynamics (MCD12Q2), Beginn des Grüns 2001 bis 2024', 'https://modis.ornl.gov/')
CRO = ('Deutscher Wetterdienst – Nutzermeldungen der WarnWetter-App (CC BY 4.0)', 'https://opendata.dwd.de/weather/crowdsourcing/warnwetter/')
TERRA = ('NASA Earthdata (17.11.2026): New Terra Observations to Cease on December 1, 2026', 'https://earthdata.nasa.gov/data/alerts-outages/new-terra-observations-cease-december-1-2026')
NPP = ('NOAA NESDIS (2.11.2026): Ende der Daten von Suomi NPP, Nachfolger NOAA-21 und NOAA-20', 'https://www.nesdis.noaa.gov/news/update-4-cessation-of-suomi-national-polar-orbiting-partnership-s-npp-data-users-november-02-2026-1540-utc-and-decommissioning-issued-november-2-2026-1800-utc')
AQUA = ('NASA (2026): Terra – The End of an Era, mit Zeitplan für Aqua', 'https://science.nasa.gov/science-research/earth-science/terra-the-end-of-an-era/')
GAIA = ('ESA – Gaia Data Release 4', 'https://www.cosmos.esa.int/web/gaia/dr4')
CSS = '''<style>
.kp{color:#1f2933;line-height:1.65;margin:0 0 14px}.ku{list-style:disc;padding-left:22px;margin:0 0 16px;line-height:1.6;color:#1f2933}.ku li{margin:0 0 7px}
.kd{margin:12px 0 18px;background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:12px 12px 10px;color:#1f2933}
.kd svg{width:100%;max-width:640px;height:auto;display:block;margin:0 auto;font-family:inherit}
.kd [data-t]{cursor:pointer}.kd .an path,.kd .an circle.p,.kd .an line.p{stroke:#111827;stroke-width:1.6}
.kd-w{margin:6px 0 0;font-size:.92rem;line-height:1.45;color:#374151;min-height:1.45em;text-align:center}.kd-w.an{font-weight:700;color:#111827}
.kd-d{margin-top:6px;font-size:.88rem}.kd-d summary{cursor:pointer;color:#14532d;font-weight:700;padding:6px 0;min-height:32px}
.kd-d table{border-collapse:collapse;width:100%}.kd-d th,.kd-d td{padding:4px 6px;border-bottom:1px solid #e5e7eb;text-align:left;font-variant-numeric:tabular-nums}
.kz{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:10px;margin:12px 0}
.kz div{background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:10px 12px;line-height:1.4;font-size:.9rem;color:#374151}.kz b{display:block;font-size:1.55rem;color:#111827;line-height:1.2}
.kf{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.kf button{border:1px solid #14532d;background:#fff;color:#14532d;border-radius:999px;padding:8px 13px;font-size:.92rem;font-weight:700;min-height:40px;cursor:pointer}.kf button[aria-pressed="true"]{background:#14532d;color:#fff}
.kl{list-style:none;margin:10px 0 16px;padding:0;background:#fff;border:1px solid #cbd5e1;border-radius:12px}.kl li{padding:10px 14px;border-top:1px solid #e5e7eb;line-height:1.5;color:#1f2933}.kl li:first-child{border-top:0}
.kk{background:#fff;border:1px solid #cbd5e1;border-radius:12px;margin:0 0 10px}.kk>summary{cursor:pointer;padding:12px 14px;font-weight:700;color:#14532d;font-size:1.04rem;min-height:44px}
.kk ul{list-style:none;margin:0;padding:0 14px 6px}.kk li{border-top:1px solid #e5e7eb;padding:10px 0;line-height:1.5;color:#1f2933}
.kk li b{font-size:1rem}.kk small{display:block;color:#4b5563;font-size:.85rem;margin-top:3px}
.ks{display:inline-block;font-size:.76rem;font-weight:700;border-radius:999px;padding:2px 9px;margin-left:6px;vertical-align:1px;white-space:nowrap}
.ks-offen{background:#ede9fe;color:#4c1d95}.ks-an{background:#dcfce7;color:#14532d}.ks-neu{background:#dbeafe;color:#1e3a8a}.ks-konto{background:#fef3c7;color:#78350f}.ks-nein{background:#e5e7eb;color:#374151}
</style>'''
H3 = lambda t: f'<h3 style="color:#14532d;margin:24px 0 4px;font-size:1.15rem;">{t}</h3>'
pz = lambda v, n=0: Z(v, n) + ' %'
b = [CSS]
n_an = sum(k[1] == 'an' for k in KAT); n_neu = sum(k[1] == 'neu' for k in KAT); n_ko = sum(k[1] == 'konto' for k in KAT); n_ne = sum(k[1] == 'nein' for k in KAT); n_of = sum(k[1] == 'offen' for k in KAT)
b.append(BOX(f'Welche öffentlichen Daten gibt es für die Gegend um die Obere Firstalm, und was sagen sie? {len(KAT)} Quellen stehen im Verzeichnis. '
             f'<b>{n_an}</b> sind schon im Einsatz, <b>{n_neu}</b> wurden neu getestet und sind brauchbar. Zuerst kommen die Ergebnisse, danach das ganze Verzeichnis.', '#e0f2fe', '#0369a1'))
b.append(P('<b>Neu:</b> Elf Auswertungen über Jahrzehnte, von Regen statt Schnee bis zu den Satelliten am Nachthimmel, stehen auf der Seite <a href="/content/klima/region.html">Was sich am Spitzingsee verändert hat</a>.'))

# ---------------- Sterne
b.append(H2('sterne', '⭐ Sterne: Wann lohnt sich die Nacht?'))
b.append(H3('Oktober hat die klarsten Abende'))
W = [x[0] for x in D['klar']['05467']]; HP = [x[0] for x in D['klar']['02290']]
b.append(balken(W, [m[0] for m in MON], [f'{MONL[i]}: {W[i]} von 100 Abenden klar' for i in range(12)], ('#4338ca', '#a5b4fc'), 50, (0, 10, 20, 30, 40, 50), ' %',
                hell=[i for i in range(12) if i not in (9, 5)], beschrift={9: '43 %', 5: '21 %'}, titel='Anteil klarer Abende je Monat am Wendelstein, höchster Wert Oktober mit 43 Prozent, niedrigster Juni mit 21 Prozent',
                tabelle=tab(['Monat', 'Wendelstein (1.832 m)', 'Hoher Peißenberg (977 m)'], [[MONL[i], pz(W[i]), pz(HP[i])] for i in range(12)])))
b.append(P('Anteil der Abende, an denen gegen 22 Uhr Winterzeit höchstens ein Viertel des Himmels bedeckt war. Beobachtet von Menschen am Wendelstein, 12 km von der Alm, 1951 bis 2012.' + q(*DWD)
           + ' Im Winter ist es oben öfter klar als im Vorland: im Dezember an 34 statt 25 von 100 Abenden, oft weil der Nebel unten liegt.'))
if D.get('hostrada_text'): b.append(P(D['hostrada_text']))
b.append(H3('Von oben gesehen ist die Alm dunkel'))
NL = D['nachtlicht']
b.append(liegend([(n, v, Z(v), i == 'firstalm') for i, n, v in NL['npp2025']], '#4338ca', 70, 'Nächtliche Helligkeit 2025 vom Satelliten: München 68,0, Holzkirchen 10,6, Miesbach 7,9, Tegernsee 6,9, Schliersee 3,6, Spitzingsee 0,7, Obere Firstalm 0,0', 'Helligkeit von oben im Jahr 2025, in nW/cm²/sr.',
                tab(['Ort', 'Suomi NPP 2025', 'NOAA-20 2025'], [[n, Z(v), Z(NL['noaa2025'][i])] for i, n, v in NL['npp2025']])))
b.append(P('Die NASA misst, wie hell die Erde nachts von oben ist. Über der Alm steht in allen 14 Jahren von 2012 bis 2025 der Wert <b>0,0</b>.' + q(*BM) + ' Das heißt: so dunkel, dass der Satellit nichts erkennt. Einzelne Lampen sieht er nicht. '
           'Der bisherige Satellit Suomi NPP ist seit November 2026 aus. Zum Vergleich der Nachfolger NOAA-20 für 2018 bis 2025: Er zeigt im Mittel 7 % weniger, der Verlauf ist fast gleich, und auch er misst über der Alm 0,0. Die Reihe kann also weitergehen.'))
b.append(H3('3.028 Sternschnuppen über der Alm im Jahr 2026'))
M = [137, 45, 112, 162, 119, 143, 199, 818, 314, 396, 174, 409]
assert sum(M) == 3028
b.append(balken(M, [m[0] for m in MON], [f'{MONL[i]} 2026: {M[i]} gemessene Sternschnuppen' + (' (bis 24.12.)' if i == 11 else '') for i in range(12)], ('#4338ca', '#a5b4fc'), 1000, (0, 250, 500, 750, 1000),
                hell=[i for i in range(12) if i != 7], beschrift={7: '818'}, titel='Gemessene Sternschnuppen 2026 im Umkreis von 100 Kilometern je Monat, höchster Wert August mit 818',
                tabelle=tab(['Monat', 'Anzahl'], [[MONL[i], M[i]] for i in range(12)])))
b.append(P('Gezählt sind Leuchtspuren im Umkreis von 100 km, die mindestens zwei Kameras zugleich gefilmt haben.' + q(*GMN) + ' Der August liegt vorn, weil dann die Perseiden fallen: 459 Stück, davon 179 allein in der Nacht vom 12. auf den 13. August. '
           'In bewölkten Nächten fehlt fast alles, die wahre Zahl ist also viel höher.'))
b.append(P('Die hellste im Umkreis von 10 km kam am <b>19. August 2026 um 1:34 Uhr</b>: eine Feuerkugel, heller als die Venus. Sie leuchtete in 112 km Höhe auf, erlosch in 81 km Höhe und kam der Alm auf der Karte bis auf 8 km nahe.'))
b.append(H3('Polarlicht: im Schnitt zwei bis drei Chancen im Jahr'))
J = [D['kp8'][str(y)] for y in range(1932, 2027)]; J9 = D['kp9']
b.append(balken(J, [str(y) if y % 20 == 0 else '' for y in range(1932, 2027)], [f'{1932 + i}: {v} ' + ('Nacht' if v == 1 else 'Nächte') + ' mit sehr starkem Sonnensturm' + (', davon ' + str(J9[str(1932 + i)]) + ' extrem' if J9[str(1932 + i)] else '') for i, v in enumerate(J)],
                ('#0f766e', '#0f766e'), 14, (0, 5, 10), '', luecke=.8, beschrift={28: '13'}, titel='Nächte mit sehr starkem Sonnensturm (Kp mindestens 8 minus) je Jahr seit 1932',
                tabelle=tab(['Jahr', 'Nächte ab Kp 8−', 'davon ab Kp 9−'], [[y, D['kp8'][str(y)], J9[str(y)]] for y in range(2026, 1999, -1)], 'Zahlen seit 2000')))
b.append(P('Nächte mit einem Kp-Wert von mindestens 8−. So stark muss der Sonnensturm ungefähr sein, damit Polarlicht bis Bayern reicht.' + q(*KP) + ' Mehr dazu: <a href="/content/sternenhimmel/index.html">Sternenhimmel</a>. In 28 von 94 Jahren gab es keine einzige solche Nacht. Von 2009 bis 2019 waren es in elf Jahren nur fünf, seit 2023 schon neun, darunter der 10. Mai 2024.'))
if D.get('polar_text'): b.append(P(D['polar_text']))

# ---------------- Wandern
b.append(H2('wandern', '🥾 Wandern: Wann bleibt es trocken?'))
b.append(H3('Die Regenuhr: vormittags ist es am sichersten'))
R = D['regen_jja']['ab01']; R5 = D['regen_jja']['ab5']
b.append(balken(R, [str(h) if h % 3 == 0 else '' for h in range(24)], [f'{h} bis {h + 1} Uhr: an {Z(R[h], 0)} von 100 Tagen Regen' for h in range(24)], ('#0369a1', '#7dd3fc'), 20, (0, 5, 10, 15, 20), ' %',
                hell=[h for h in range(24) if 9 <= h <= 13], beschrift={10: '13 %', 20: '19 %'}, titel='Anteil der Stunden mit Regen an der Oberen Firstalm, Juni bis August, nach Uhrzeit',
                tabelle=tab(['Uhrzeit', 'Regen', 'kräftig (ab 5 mm)'], [[f'{h}–{h + 1} Uhr', pz(R[h], 1), pz(R5[h], 1)] for h in range(24)])))
F4 = D['fenster4']
b.append(P('Gemessen direkt an der Alm, alle 10 Minuten, in 20 Sommern (Juni bis August 2007 bis 2026).' + q(*DWD) + ' Hellblau sind die trockensten Stunden.'))
b.append(UL([f'<b>Vier Stunden trocken am Stück:</b> Wer um 9 Uhr losgeht, hat das an {Z(F4["9"], 0)} von 100 Sommertagen. Bei Start um 16 Uhr sind es {Z(F4["16"], 0)}.',
             '<b>Trockener Vormittag ist ein gutes Zeichen:</b> Danach blieb auch der Nachmittag in 81 von 100 Fällen trocken.',
             '<b>Kräftiger Regen</b> (ab 5 mm in einer Stunde) kommt vor allem um 16 Uhr und zwischen 19 und 22 Uhr. Rekord: 33,8 mm in einer Stunde am 7. August 2008.']))
b.append(H3('Die Gewitteruhr: ab 14 Uhr wird es ernst'))
G = D['gewitter']['anteil']; Gn = D['gewitter']['n']
st0 = list(range(5, 24)); g = [G[h] for h in st0]
b.append(balken(g, [str(h) if h % 3 == 0 else '' for h in st0], [f'{h} Uhr: {Z(G[h], 1)} von 100 Beobachtungen mit Gewitter' for h in st0], ('#b45309', '#fcd34d'), 5, (0, 1, 2, 3, 4, 5), ' %',
                hell=[i for i, h in enumerate(st0) if h < 13], beschrift={st0.index(19): '4,8 %', st0.index(10): '0,3 %'}, titel='Anteil der stündlichen Beobachtungen mit Gewitter am Wendelstein, Mai bis August, nach Uhrzeit',
                tabelle=tab(['Uhrzeit', 'Gewitter', 'Beobachtungen'], [[f'{h} Uhr', pz(G[h], 1), f'{Gn[h]:,}'.replace(',', '.')] for h in st0])))
b.append(P('Beobachtet am Wendelstein von Mai bis August, 1981 bis 2011.' + q(*DWD) + ' Vor 13 Uhr sind Gewitter selten, am häufigsten sind sie zwischen 17 und 21 Uhr. Dieses Muster ist in allen drei Jahrzehnten gleich; wie hoch die Werte genau sind, ist unsicherer, weil die Beobachter ab 1990 anders gemeldet haben. Im Mittel gibt es dort im Juli 6,9 Gewittertage, im August 6,7, im Juni 5,7 und im Mai 5,4 (1981 bis 2010). '
           '<b>Das ist Statistik, keine Vorhersage:</b> Vor der Tour zählen die amtlichen Warnungen.'))
b.append(P('<b>Hagel:</b> Seit Juli 2020 haben Nutzer der WarnWetter-App im Umkreis von 15 km an 56 Tagen Hagel gemeldet, 33 davon von Juni bis August, meist zwischen 16 und 22 Uhr.' + q(*CRO) + ' Großer Hagel ab 5 cm kam an zwei Tagen vor: am 27. Juni 2022 und am 26. August 2023. Die Meldungen stammen von Laien und sind nicht geprüft.'))
b.append(H3('Ab wann ist der Weg schneefrei?'))
SF = D['schneefrei']; HN = lambda h: 'ab 1.650 m' if h == 1750 else f'{h:,} m'.replace(',', '.'); tag = lambda s: (dt.date(2023, int(s[3:5]), int(s[:2])) - dt.date(2023, 4, 1)).days
x0, x1 = 80, B - 12; X = lambda d: x0 + (x1 - x0) * d / 75; hh = 34 + 32 * len(SF)
o = ''
for d, l in ((0, '1. Apr'), (30, '1. Mai'), (61, '1. Jun')): o += f'<line x1="{X(d):.1f}" x2="{X(d):.1f}" y1="16" y2="{hh - 20}" stroke="#e2e8f0"/>' + T(X(d), hh - 4, l, 'start' if d == 0 else 'middle')
for i, (h, md, fr, sp, n) in enumerate(reversed(SF)):
    y = 34 + i * 32; alm = h == 1400
    o += (f'<g data-t="{h:,} m: im Mittel ab {md} schneefrei, frühestens {fr}, spätestens {sp}">'.replace('1,750 m', 'Über 1.650 m').replace(',', '.', 1) + T(x0 - 8, y + 4, HN(h), 'end', 12, '#111827', 700 if alm else 400)
          + f'<line x1="{X(tag(fr)):.1f}" x2="{X(tag(sp)):.1f}" y1="{y}" y2="{y}" stroke="{"#0369a1" if alm else "#7dd3fc"}" stroke-width="8" stroke-linecap="round"/><circle class="p" cx="{X(tag(md)):.1f}" cy="{y}" r="6.5" fill="#0c4a6e" stroke="#fff" stroke-width="2"/>'
          + f'<rect x="0" y="{y - 16}" width="{B}" height="32" fill="transparent"/></g>')
b.append(rahmen(hh + 4, o, 'Tag der Schneefreiheit nach Höhe, Balken vom frühesten zum spätesten Jahr, Punkt = mittleres Jahr', 'Tippe auf eine Zeile für das Datum.',
                tab(['Höhe', 'im Mittel', 'frühestens', 'spätestens'], [[HN(h), md, fr, sp] for h, md, fr, sp, n in SF])))
b.append(P('Der Punkt ist das mittlere Jahr, der Balken reicht vom frühesten bis zum spätesten. Auf Höhe der Alm (1.400 m) waren die offenen Flächen im Mittel ab <b>26. April</b> schneefrei, 2025 schon ab 14. April, 2019 erst ab 29. Mai.' + q(*S2)
           + ' Berechnet aus Sentinel-2-Bildern der Jahre 2018 bis 2026; 2023 fehlt wegen Wolken. Schneefrei heißt: weniger als ein Fünftel der Wiesen und Almen in dieser Höhe liegt noch unter Schnee. In Rinnen und im schattigen Wald bleibt er länger.'))
b.append(P('Dazu passt das Grün: Rund um die Alm beginnt es im Mittel am 24. April zu wachsen, am frühesten 2024 (27. März), am spätesten 2006 (7. Mai).' + q(*MCD)))
if D.get('modis_text'): b.append(P(D['modis_text']))

# ---------------- Gravel
b.append(H2('gravel', '🚵 Gravel: Meist war kein Auto im Spiel'))
b.append('<div class="kz"><div><b>574</b>Radunfälle mit Verletzten im Umkreis von 10 km um die Alm, 2016 bis 2025</div><div><b>63 %</b>davon nur mit Fahrrädern, ohne Auto, Motorrad oder Fußgänger</div><div><b>148</b>endeten mit schweren Verletzungen, einer tödlich</div></div>')
b.append(P('Gezählt sind Unfälle, die die Polizei aufgenommen hat.' + q(*UNF) + ' Bei „nur mit Fahrrädern“ sind Stürze ohne Gegner und Zusammenstöße zweier Räder zusammengezählt; die Statistik trennt das nicht. Viele Stürze werden nie gemeldet. An diesen Stellen gab es auf oder nahe den Gravel-Touren mehrere Unfälle:'))
b.append('<ul class="kl">' + ''.join(f'<li><b>{n}</b><br>{t}</li>' for n, t in [
    ('Suttenstraße bei Enterrottach', '7 Unfälle, davon 5 schwer. Kein einziges Auto war beteiligt.'),
    ('Spitzingstraße (St 2077), Nordseite', '5 Unfälle, davon 4 schwer. Dreimal war ein Auto beteiligt.'),
    ('Rottach-Egern, Ortsmitte', '11 Unfälle, davon 1 schwer. Viermal war ein Auto beteiligt.'),
    ('Wiesseer Straße (B 318) am Ringsee', '11 Unfälle, davon 3 schwer. Zweimal war ein Auto beteiligt.'),
    ('Seestraße in Tegernsee (B 307)', '10 Unfälle, davon 1 schwer. Zweimal war ein Auto beteiligt.')]) + '</ul>')
b.append(P('<b>Grenze der Zahlen:</b> Niemand zählt, wie viele Räder dort fahren. Eine Stelle mit vielen Unfällen kann einfach viel befahren sein.'))
b.append(P('Für die Planung gelten auch die Regenuhr und die Gewitteruhr oben. Wer Autos ausweichen will: Im Landkreis Miesbach fahren auf Bundesstraßen im Schnitt 8.927 Fahrzeuge am Tag, auf Staatsstraßen 4.807 und auf Kreisstraßen 2.297 (Zählung 2021).' + q(*SVZ)))

# ---------------- Klima
b.append(H2('klima', '🌡️ Klima: gut 2 Grad wärmer als um 1900'))
TE = {int(k): v for k, v in D['temp'].items()}; J0, J1 = 1881, 2025; x0, x1, y0, y1 = 34, B - 6, 176, 14
X = lambda y: x0 + (x1 - x0) * (y - J0) / (J1 - J0); Y = lambda t: y0 - (y0 - y1) * (t - 2) / 5.4
o = ''
for t in (2, 3, 4, 5, 6, 7): o += f'<line x1="{x0}" x2="{x1}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="#e2e8f0"/>' + T(x0 - 5, Y(t) + 4, f'{t}' + (' °C' if t == 7 else ''), 'end')
for y in (1900, 1925, 1950, 1975, 2000, 2025): o += T(X(y), y0 + 16, y, 'end' if y == 2025 else 'middle')
for y, t in sorted(TE.items()): o += f'<g data-t="{y}: {Z(t)} °C im Jahresmittel"><circle class="p" cx="{X(y):.1f}" cy="{Y(t):.1f}" r="2.6" fill="#fca5a5"/><rect x="{X(y) - 1.1:.1f}" y="{y1}" width="2.2" height="{y0 - y1}" fill="transparent"/></g>'
schild = []
for a, z in ((1881, 1910), (1961, 1990), (1991, 2020), (2016, 2025)):
    m = D['temp_mittel'][f'{a}-{z}']; o += f'<line x1="{X(a):.1f}" x2="{X(z):.1f}" y1="{Y(m):.1f}" y2="{Y(m):.1f}" stroke="#991b1b" stroke-width="2.5"/>' + ''
    schild.append(T((X(a) + X(z)) / 2 if z < 2025 else X(a) - 4, Y(m) - 6 if z != 2025 else Y(m) + 4, Z(m) + ' °C', 'middle' if z < 2025 else 'end', 11.5, '#111827', 700))
b.append(rahmen(198, o + ''.join(schild), 'Jahresmittel der Temperatur für den Platz der Alm seit 1881', 'Tippe auf einen Punkt für das Jahr.',
                tab(['Zeitraum', 'Mittel'], [[k.replace('-', ' bis '), Z(v) + ' °C'] for k, v in D['temp_mittel'].items()], 'Mittelwerte')))
b.append(P('Jahresmittel für den Quadratkilometer, auf dem die Alm steht: 3,9 °C um 1900, 6,1 °C im Mittel von 2016 bis 2025. Das wärmste Jahr war 2024 mit 6,9 °C.' + q(*DWD) + ' Das ist ein Raster des DWD, berechnet aus den Stationen der Umgebung, keine Messung an der Alm. Die roten Striche zeigen Mittelwerte über 30 Jahre, der letzte über zehn.'))
b.append(P('Ein zweiter Datensatz aus Österreich zeigt dasselbe Bild. Tage mit mindestens 25 °C gab es am Platz der Alm von 1961 bis 1990 im Mittel 4 im Jahr, von 2016 bis 2025 waren es 15. Die Frosttage gingen von 174 auf 144 zurück.' + q(*SPA)))
b.append(P('Beim Schnee zeigt die neue DWD-Rückschau SNOWRAS für die Alm: 148 Tage mit mindestens 30 cm in den Wintern 1950/51 bis 1979/80, 119 Tage in den Wintern 1988/89 bis 2017/18. '
           'Das ist ein Rückgang um rund 6 Tage je Jahrzehnt (Unsicherheitsbereich 1 bis 10 Tage). Mehr dazu: <a href="/content/klima/index.html">Klima am Spitzing</a>.'))

# ---------------- Wasser
b.append(H2('wasser', '💧 Seen: Ein Satellit misst auf 3 cm genau'))
PG = D['pegel']; t0 = dt.date.fromisoformat(PG[0][0]); t1 = dt.date.fromisoformat(PG[-1][0]); x0, x1, y0, y1 = 40, B - 6, 190, 40; lo, hi = 776.5, 777.7
X = lambda s: x0 + (x1 - x0) * (dt.date.fromisoformat(s) - t0).days / (t1 - t0).days; Y = lambda v: y0 - (y0 - y1) * (v - lo) / (hi - lo)
o = ''
for v in (776.8, 777.0, 777.2, 777.4, 777.6): o += f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#e2e8f0"/>' + T(x0 - 5, Y(v) + 4, Z(v), 'end', 10.5)
for y in (2024, 2025, 2026): o += T(X(f'{y}-01-01'), y0 + 16, y) + f'<line x1="{X(f"{y}-01-01"):.1f}" x2="{X(f"{y}-01-01"):.1f}" y1="{y0}" y2="{y0 + 4}" stroke="#94a3b8"/>'
o += '<path d="M' + ' L'.join(f'{X(d):.1f},{Y(v):.1f}' for d, v in PG) + '" fill="none" stroke="#0369a1" stroke-width="1.4"/>'
SW = D['swot']['schliersee']
for d, v, p in SW: o += f'<g data-t="{d[8:]}.{d[5:7]}.{d[:4]}: Satellit {Z(v, 2)} m, Pegel {Z(p, 2)} m"><circle class="p" cx="{X(d):.1f}" cy="{Y(v):.1f}" r="4.2" fill="#ea580c" stroke="#fff" stroke-width="1.2"/><circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="11" fill="transparent"/></g>'
o += f'<line x1="{x0}" x2="{x0 + 18}" y1="14" y2="14" stroke="#0369a1" stroke-width="2"/>' + T(x0 + 23, 18, 'Pegel (Meter über NN)', 'start', 11, '#1f2933') + f'<circle cx="{x0 + 168}" cy="14" r="4.2" fill="#ea580c"/>' + T(x0 + 177, 18, 'Satellit SWOT', 'start', 11, '#1f2933')
b.append(rahmen(210, o, 'Wasserstand des Schliersees: Pegel als Linie, Satellitenmessungen als Punkte', 'Tippe auf einen Punkt für den Vergleich.',
                tab(['Datum', 'Satellit', 'Pegel'], [[f'{d[8:]}.{d[5:7]}.{d[:4]}', Z(v, 2), Z(p, 2)] for d, v, p in SW])))
b.append(P('SWOT fliegt in rund 890 km Höhe und misst mit Radar, wie hoch das Wasser steht. Am Schliersee liegt er bei 37 Messungen im Mittel 3 cm neben dem amtlichen Pegel, am Tegernsee bei 44 Messungen 2 cm.' + q(*SWOT) + q(*LFU)
           + ' Für den kleinen Spitzingsee reicht es nicht: Dort schwanken die Werte um rund 26 cm. Damit der Vergleich gerecht ist, ist der feste Höhenunterschied zwischen beiden Messsystemen abgezogen.'))
b.append(P('Fund am Rande: Der Pegel Tegernsee reicht bis 1895 zurück. Der höchste Tageswert steht bei <b>727,84 m am 14. September 1899</b>, 46 cm höher als beim Hochwasser im Juni 2013.'))

# ---------------- Wald
b.append(H2('wald', '🌲 Wald: Zwei Satelliten-Kataloge, zwei Antworten'))
b.append(P('Der Atlas der TU München zählt im Umkreis von 10 km (deutsche Seite), wo Wald durch Sturm, Borkenkäfer oder Holzernte aufgelichtet wurde: 1985 bis 2024 traf es mindestens einmal rund 9 % der Fläche.' + q(*EFDA)
           + ' Ein zweiter Katalog aus den USA kommt in einzelnen Jahren auf ganz andere Zahlen: 2014 sind es 17 statt 377 Hektar.' + q(*HAN) + ' Beide werten Bilder der Landsat-Satelliten aus. Einig sind sie sich beim Jahr 2003 als großem Schadensjahr (234 und 154 Hektar). '
           'Eine Jahreskurve gibt es deshalb nicht.'))

# ---------------- Satelliten
b.append(H2('satelliten', '🛰️ Welche Satelliten es gibt und was sie bringen'))
SAT = [('an', 'Meteosat MTG-I1', 'Wolken, Nebel und Blitze alle 10 Minuten. Zu sehen unter <a href="/content/satellit/index.html">Satellit live</a>.'),
       ('an', 'Sentinel-2A, 2B, 2C', 'Farbbilder mit 10 m Auflösung für Schneegrenze, See-Eis und Wald. Neu daraus: ab wann die Wege schneefrei sind.'),
       ('an', 'Sentinel-1C, 1D', 'Radar, auch bei Nacht und durch Wolken. Sucht nassen Schnee; Probelauf bis zum Frühjahr.'),
       ('an', 'Landsat 8 und 9', 'Wärme der Oberfläche, hier die Temperatur der Seen.'),
       ('an', 'NOAA-20 und Aqua', 'Tägliche Schneekarte. Aqua soll noch bis September 2027 messen.' + q(*AQUA)),
       ('neu', 'SWOT', 'Höhe von Seen. Passt für Schliersee und Tegernsee.'),
       ('neu', 'Gaia', 'Ort und Helligkeit der Sterne. Der vierte Katalog ist am 2. Dezember 2026 erschienen.' + q(*GAIA)),
       ('konto', 'SDGSAT-1', 'Nachtlichter in Farbe, 10 bis 40 m genau. Für den Nachtschutz an der Alm der interessanteste Kandidat. Kostenlos nach Anmeldung, aber nur für Forschung.'),
       ('konto', 'NISAR', 'Radar mit langer Wellenlänge, Bodenfeuchte. Diese Werte sind noch nicht geprüft.'),
       ('konto', 'EnMAP', 'Über 200 Farben, zeigt gestresste Pflanzen. Aufnahmen muss man bestellen.'),
       ('nein', 'Suomi NPP und Terra', 'Nachtlicht und Schnee. Suomi NPP liefert seit 2. November 2026 nichts mehr, Terra seit 1. Dezember. Das Archiv bleibt.' + q(*NPP) + q(*TERRA))]
ST = {'an': 'im Einsatz', 'neu': 'neu getestet', 'offen': 'noch nicht ausgewertet', 'konto': 'mit Anmeldung', 'nein': 'ungeeignet'}
b.append('<ul class="kl">' + ''.join(f'<li><b>{n}</b> <span class="ks ks-{k}">{"beendet" if k == "nein" else ST[k]}</span><br>{t}</li>' for k, n, t in SAT) + '</ul>')

# ---------------- Verzeichnis
THEMEN = [('sterne', '⭐ Sterne'), ('wetter', '🌦️ Wetter'), ('wandern', '🥾 Wandern'), ('gravel', '🚵 Gravel'), ('schnee', '❄️ Schnee und Klima'), ('wasser', '💧 Seen'), ('natur', '🌲 Wald, Tiere, Pflanzen'), ('boden', '⛰️ Boden und Luft')]
b.append(H2('katalog', '🗂️ Das ganze Verzeichnis', f'{len(KAT)} Quellen. Manche stehen bei mehreren Themen, zum Beispiel der Regen bei Wandern und Gravel.'))
b.append('<div class="kf" role="group" aria-label="Nach Stand filtern"><button type="button" data-s="" aria-pressed="true">Alle</button>' + ''.join(f'<button type="button" data-s="{k}" aria-pressed="false">{v}</button>' for k, v in (('neu', 'Neu getestet'), ('an', 'Im Einsatz'), ('offen', 'Noch offen'), ('konto', 'Mit Anmeldung'), ('nein', 'Ungeeignet'))) + '</div>')
E = lambda t: html.escape(t, quote=False)
for t, name in THEMEN:
    X_ = sorted((k for k in KAT if t in k[0].split()), key=lambda k: ('neu', 'an', 'offen', 'konto', 'nein').index(k[1]))
    li = ''
    for k in X_:
        info = ' · '.join(x for x in (k[3], k[4], k[5], ('Lizenz: ' + k[6]) if k[6] else '') if x)
        txt = k[8]
        for p, v in D['platzhalter'].items(): txt = txt.replace('@@' + p + '@@', v)
        li += f'<li data-s="{k[1]}"><b>{E(k[2])}</b> <span class="ks ks-{k[1]}">{ST[k[1]]}</span><br>{txt.strip()}<small>{E(info)} · <a href="{k[7]}" target="_blank" rel="noopener">Zur Quelle</a></small></li>'
    b.append(f'<details class="kk" id="k-{t}"><summary>{name} (<span class="kn">{len(X_)}</span>)</summary><ul>{li}</ul></details>')

# ---------------- Methode
b.append(H2('methode', '🔬 So wurde geprüft'))
b.append(UL(['<b>Wirklich abgerufen, nicht nur gelesen:</b> Jede Quelle mit „neu getestet“ wurde für die Gegend der Alm (47,670° N, 11,854° O) abgefragt, die Werte wurden angesehen. Was nur gefunden wurde, heißt „noch nicht ausgewertet“.',
             '<b>Gegen eine Messung gehalten,</b> wo es eine gibt: SWOT gegen den Pegel, SNOWRAS gegen die Schneestation, das Radar gegen den Blick aus dem Fenster.',
             '<b>Nur freie Daten</b> ohne Kosten. Was ein Konto braucht, steht dabei und ist nicht getestet.',
             '<b>Auch Fehlschläge stehen hier.</b> Zwei eigene Fehler kamen dabei ans Licht, sie stehen im <a href="/content/methodik/index.html#fehler">Fehlerbuch</a>.']))
b.append(BOX('Das ist ein privates Projekt, keine begutachtete Forschung. Für die Sicherheit am Berg zählen die amtlichen Warnungen und der Lawinenlagebericht. Wer nachrechnen will: Alle Zahlen dieser Seite gibt es als <a href="/data/kompendium.json" download>Datei zum Herunterladen</a> (CC BY 4.0, bitte „alpenexperte.de“ und die Quelle nennen).', '#fef9c3', '#a16207'))
b.append(q.liste())
b.append('''<script>
(function(){
document.querySelectorAll('.kd').forEach(function(f){var w=f.querySelector('.kd-w');f.querySelectorAll('[data-t]').forEach(function(g){function z(){f.querySelectorAll('.an').forEach(function(x){x.classList.remove('an');});g.classList.add('an');w.classList.add('an');w.textContent=g.getAttribute('data-t');}g.addEventListener('click',z);g.addEventListener('mouseenter',z);});});
var K=document.querySelectorAll('.kf button');K.forEach(function(k){k.addEventListener('click',function(){var s=k.getAttribute('data-s');K.forEach(function(x){x.setAttribute('aria-pressed',x===k);});
document.querySelectorAll('.kk').forEach(function(d){var n=0;d.querySelectorAll('li').forEach(function(l){var an=!s||l.getAttribute('data-s')===s;l.hidden=!an;if(an)n++;});d.querySelector('.kn').textContent=n;d.hidden=!n;d.open=!!s;});});});
})();
</script>''')
os.makedirs('content/daten', exist_ok=True)
seite('content/daten/index.html', 'Daten-Kompendium: Satelliten und Messstationen rund um den Spitzingsee', '🛰️ Daten-Kompendium: Was Satelliten und Messstationen über die Berge am Spitzingsee verraten',
      'Wann ist der Himmel klar, wann bleibt es trocken, ab wann sind die Wege schneefrei? Antworten aus öffentlichen Daten für die Gegend um die Obere Firstalm.', '',
      [('sterne', 'Sterne'), ('wandern', 'Wandern'), ('gravel', 'Gravel'), ('klima', 'Klima'), ('wasser', 'Seen'), ('wald', 'Wald'), ('satelliten', 'Satelliten'), ('katalog', 'Verzeichnis'), ('methode', 'Methode'), ('quellen', 'Quellen')],
      ''.join(b), 'Daten-Kompendium für Spitzingsee, Schliersee und Tegernsee: klare Nächte, Regenuhr, Gewitteruhr, schneefreie Wege, Radunfälle und ein Verzeichnis freier Satelliten- und Messdaten.',
      'Daten-Kompendium', '← <a href="/content/methodik/index.html">So wird gemessen und gerechnet</a> · <a href="/content/satellit/index.html">Satellit live</a> · <a href="/content/klima/index.html">Klima am Spitzing</a>')
