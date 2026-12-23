#!/usr/bin/env python3
"""Sternenhimmel (content/sternenhimmel/index.html).
Himmelsdaten (Neumonde, Nachtlängen, Milchstraßen-Zentrum, Mond bei Meteorströmen, Sonnenfinsternis 2027)
werden hier mit PyEphem für die Obere Firstalm (47.6701 N, 11.8540 E, 1.375 m) berechnet – freier Horizont angenommen."""
import sys, math, re
from datetime import datetime, timedelta, timezone
import ephem
sys.path.insert(0, 'routing')
from kern import Q, CARD, seite, H2, P, BOX, GRID, FIG, UL, AFF, TAB

LAT, LON, HOEHE = '47.6701', '11.8540', 1375
def obs(datum, horizont='0'):
    o = ephem.Observer(); o.lat, o.lon, o.elevation, o.pressure, o.horizon = LAT, LON, HOEHE, 0, horizont; o.date = datum; return o
def lokal(d, nur_zeit=False):
    dt = ephem.Date(d).datetime().replace(tzinfo=timezone.utc)
    def letzter_so(m):
        x = datetime(dt.year, m, 31, 1, tzinfo=timezone.utc)
        while x.weekday() != 6: x -= timedelta(days=1)
        return x
    off = 2 if letzter_so(3) <= dt < letzter_so(10) else 1
    t = dt + timedelta(hours=off)
    return t.strftime('%H:%M') if nur_zeit else t.strftime('%d.%m.%Y, %H:%M') + (' MESZ' if off == 2 else ' MEZ')
WT = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']

# --- Neumonde Dez 2026 – Dez 2027
neumonde, d = [], ephem.Date('2026/12/01')
while True:
    d = ephem.next_new_moon(d)
    if d > ephem.Date('2027/12/31'): break
    neumonde.append(lokal(d)); d = ephem.Date(d + 1)

# --- Länge der astronomischen Nacht
sonne = ephem.Sun(); naechte = []
for tag, label in [('2026/12/21', '21. Dezember'), ('2027/03/20', '20. März'), ('2027/06/21', '21. Juni'), ('2027/08/12', '12. August'), ('2027/09/23', '23. September')]:
    o = obs(tag + ' 12:00', '-18')
    a, b = o.next_setting(sonne, use_center=True), o.next_rising(sonne, use_center=True)
    h = (b - a) * 24
    naechte.append((label, f'{lokal(a, True)} – {lokal(b, True)}', f'{int(h)} h {round((h - int(h)) * 60):02d} min'))


# --- Planeten-Kalender Dez 2026 – Dez 2027 (>10° Höhe, Sonne mehr als 6° unter dem Horizont)
def planeten_zeilen():
    import collections
    pls = [('Venus', ephem.Venus), ('Mars', ephem.Mars), ('Jupiter', ephem.Jupiter), ('Saturn', ephem.Saturn)]
    monate = [(2026, 12)] + [(2027, m) for m in range(1, 13)]
    MN = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']
    zeilen = []
    for (y, m) in monate:
        votes = {n: [] for n, _ in pls}
        for tag in (1, 8, 15, 22):
            o = obs(f'{y}/{m}/{tag} 12:00'); sun = ephem.Sun(); dunkel = []
            for i in range(0, 48):
                o.date = ephem.Date(ephem.Date(f'{y}/{m}/{tag} 12:00') + i / 48.0); sun.compute(o)
                if math.degrees(sun.alt) < -6: dunkel.append(o.date)
            if not dunkel:
                for n, _ in pls: votes[n].append('–')
                continue
            half = len(dunkel) // 2
            for n, cls in pls:
                pl = cls(); sehen = []
                for k, dd in enumerate(dunkel):
                    o.date = dd; pl.compute(o)
                    if math.degrees(pl.alt) > 10: sehen.append(k)
                a = any(k < half for k in sehen); mo = any(k >= half for k in sehen)
                votes[n].append('Nacht' if a and mo else 'Abend' if a else 'Morgen' if mo else '–')
        row = [f'{MN[m - 1]} {y}']
        for n, _ in pls:
            c = collections.Counter(votes[n]).most_common()
            top = [x for x in c if x[1] == c[0][1]]
            row.append(top[-1][0] if len(top) == 1 else ' / '.join(sorted({x[0] for x in top})))
        zeilen.append(row)
    return zeilen
PLANETEN = planeten_zeilen()

# --- Meteorströme (Maxima laut IMO, Mond berechnet) ---
IMO27 = ('IMO: Meteor Shower Calendar 2027 (J. Rendtel)', 'https://imo.net/files/meteor-shower/cal2027.pdf')
IMO26 = ('IMO: Meteor Shower Calendar 2026 (J. Rendtel)', 'https://www.imo.net/files/meteor-shower/cal2026.pdf')
NPF = ('PetaPixel: The NPF Rule – A Formula for Sharp Star Photos', 'https://petapixel.com/2017/04/07/npf-rule-formula-sharp-star-photos-every-time')
def _meteore():
    import datetime as _dt
    L = [('Geminiden', 2026, 12, 14, 14, 150, IMO26), ('Ursiden', 2026, 12, 22, 22, 10, IMO26),
         ('Quadrantiden', 2027, 1, 4, 3.4, 80, IMO27), ('Lyriden', 2027, 4, 23, 1.7, 18, IMO27),
         ('Eta-Aquariiden*', 2027, 5, 6, 9, 50, IMO27), ('Südliche Delta-Aquariiden*', 2027, 7, 31, None, 25, IMO27),
         ('Perseiden', 2027, 8, 13, 9, 110, IMO27), ('Draconiden', 2027, 10, 9, 7, 5, IMO27),
         ('Orioniden', 2027, 10, 22, None, 20, IMO27), ('Leoniden', 2027, 11, 18, 6, 15, IMO27),
         ('Geminiden', 2027, 12, 14, 20, 150, IMO27), ('Ursiden', 2027, 12, 23, 4, 10, IMO27)]
    o = ephem.Observer(); o.lat, o.lon, o.elevation = '47.6701', '11.854', 1375
    rows = []
    for n, y, m, d, h, zhr, src in L:
        t = _dt.datetime(y, m, d, 12) if h is None else _dt.datetime(y, m, d) + _dt.timedelta(hours=h)
        abend = (t.date() - _dt.timedelta(days=1)) if t.hour < 12 else t.date()
        off = 2 if 3 < m < 10 or (m == 3 and d >= 28) else 1
        up = 0; ill = None
        for hh in range(22, 30):
            lt = _dt.datetime(abend.year, abend.month, abend.day) + _dt.timedelta(hours=hh)
            o.date = lt - _dt.timedelta(hours=off); mo = ephem.Moon(o)
            if ill is None: ill = round(mo.phase)
            if mo.alt > 0: up += 1
        urteil = '🟢 gut' if ill <= 30 or up <= 2 else ('🔴 Mond stört' if ill >= 70 and up >= 5 else '🟡 teils Mond')
        folge = abend + _dt.timedelta(days=1)
        rows.append([n + q(*src), (f'{abend.day}./{folge.day}.{folge.month}.{folge.year}' if abend.month == folge.month else f'{abend.day}.{abend.month}./{folge.day}.{folge.month}.{folge.year}'), str(zhr), f'{ill} %', f'{up} von 8 h', urteil])
    return rows

def _mondphasen():
    import datetime as _dt
    out = []; d = ephem.Date('2026/12/01')
    MONATE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']
    def lt(x):
        u = ephem.Date(x).datetime(); m = u.month
        off = 2 if (3 < m < 10) or (m == 3 and u.day >= 28) or (m == 10 and u.day < 25) else 1
        return u + _dt.timedelta(hours=off)
    zeilen = {}
    for name, fn in (('🌑 Neumond', ephem.next_new_moon), ('🌓 erstes Viertel', ephem.next_first_quarter_moon), ('🌕 Vollmond', ephem.next_full_moon), ('🌗 letztes Viertel', ephem.next_last_quarter_moon)):
        x = d
        while True:
            x = fn(x)
            if x > ephem.Date('2027/12/31 23:59'): break
            t = lt(x); zeilen.setdefault((t.year, t.month), []).append((t, name)); x = ephem.Date(x + 1)
    for (y, m) in sorted(zeilen):
        e = sorted(zeilen[(y, m)])
        out.append([f'{MONATE[m-1]} {y}', ' · '.join(f'{n} {t.day}.{t.month}.' for t, n in e)])
    return out
# --- Milchstraßen-Zentrum (Sgr A*): höchster Stand während astronomischer Nacht, je Monatsmitte 2027
gz = ephem.FixedBody(); gz._ra, gz._dec, gz._epoch = '17:45:40', '-29:00:28', ephem.J2000
zentrum = []
for m in range(1, 13):
    o = obs(f'2027/{m:02d}/15 12:00', '-18')
    a, b = o.next_setting(sonne, use_center=True), o.next_rising(sonne, use_center=True)
    t, best = a, (-90, None)
    while t < b:
        o.date = t; gz.compute(o)
        if math.degrees(gz.alt) > best[0]: best = (math.degrees(gz.alt), t)
        t = ephem.Date(t + ephem.minute * 10)
    zentrum.append((m, best[0], lokal(best[1], True) if best[0] > 0 else '–'))
MON = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']

# --- Jahr auf einen Blick (Grafik): Neumond, Vollmond, Planeten, Sternschnuppen, Milchstraßen-Zentrum je Monat
def _jahr_html():
    import datetime as _dt
    MN = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']
    def lt(x):
        u = ephem.Date(x).datetime(); m = u.month
        off = 2 if (3 < m < 10) or (m == 3 and u.day >= 28) or (m == 10 and u.day < 25) else 1
        return u + _dt.timedelta(hours=off)
    phasen = {}
    for key, fn in (('neu', ephem.next_new_moon), ('voll', ephem.next_full_moon)):
        x = ephem.Date('2026/12/01')
        while True:
            x = fn(x)
            if x > ephem.Date('2027/12/31 23:59'): break
            t = lt(x); phasen.setdefault((t.year, t.month, key), []).append(t.day); x = ephem.Date(x + 1)
    STROEME = [('Geminiden', 2026, 12, 14), ('Ursiden', 2026, 12, 22), ('Quadrantiden', 2027, 1, 4), ('Lyriden', 2027, 4, 23),
               ('Eta-Aquariiden', 2027, 5, 6), ('Delta-Aquariiden', 2027, 7, 31), ('Perseiden', 2027, 8, 13), ('Draconiden', 2027, 10, 9),
               ('Orioniden', 2027, 10, 22), ('Leoniden', 2027, 11, 18), ('Geminiden', 2027, 12, 14), ('Ursiden', 2027, 12, 23)]
    GROSS = {'Geminiden', 'Quadrantiden', 'Perseiden'}
    PF = [('Venus', 'V', '#f5d27a'), ('Mars', 'M', '#f08a6b'), ('Jupiter', 'J', '#e9d8b4'), ('Saturn', 'S', '#c9c08a')]
    WANN = {'Abend': 'abends', 'Morgen': 'morgens', 'Nacht': 'die ganze Nacht'}
    SYM = {'Abend': '🌆', 'Morgen': '🌅', 'Nacht': '🌙'}
    zh = {m: h for m, h, z in zentrum}
    karten = []
    LEER = '<span style="font-size:.75rem;color:#818cf8;">keine hellen Planeten</span>'
    for idx, (y, m) in enumerate([(2026, 12)] + [(2027, mm) for mm in range(1, 13)]):
        row = PLANETEN[idx]
        chips = ''
        for k, (name, kurz, farbe) in enumerate(PF):
            w = row[k + 1]
            if w in ('–', '') or '–' == w.strip(): continue
            txt = ' / '.join(WANN.get(x.strip(), x.strip()) for x in w.split('/') if x.strip() != '–')
            if not txt: continue
            sym = ''.join(SYM.get(x.strip(), '') for x in w.split('/'))
            chips += (f'<span title="{name}: {txt}" aria-label="{name}: {txt}" style="display:inline-flex;align-items:center;gap:1px;height:22px;padding:0 6px;border-radius:11px;'
                      f'background:{farbe};color:#1e1b4b;font-weight:800;font-size:.74rem;margin:0 3px 3px 0;">{kurz}<span style="font-size:.7rem;">{sym}</span></span>')
        neu = ', '.join(f'{d}.' for d in phasen.get((y, m, 'neu'), []))
        voll = ', '.join(f'{d}.' for d in phasen.get((y, m, 'voll'), []))
        met = ''.join(f'<div style="font-size:.78rem;{"font-weight:700;color:#fde68a;" if n in GROSS else "color:#c7d2fe;"}">☄️ {n} {d}.</div>' for n, yy, mm, d in STROEME if (yy, mm) == (y, m))
        h = max(0.0, zh.get(m, 0)); ztxt = f'{h:.0f}°' if h > 0 else 'nicht sichtbar'
        balken = (f'<div title="Milchstraßen-Zentrum höchstens {h:.0f}° über dem Südhorizont" style="height:6px;border-radius:3px;background:rgba(255,255,255,.12);margin-top:6px;">'
                  f'<div style="height:6px;border-radius:3px;width:{min(100, h / 13 * 100):.0f}%;background:linear-gradient(90deg,#a78bfa,#f0abfc);"></div></div>'
                  f'<div style="font-size:.7rem;color:#a5b4fc;margin-top:2px;">🌌 Zentrum {ztxt}</div>')
        karten.append(f'<div class="jahr-monat" data-ym="{y}-{m:02d}" style="flex:0 0 150px;scroll-snap-align:start;background:linear-gradient(180deg,#1e1b4b,#111033);border:1px solid #312e81;border-radius:14px;padding:10px 11px;color:#e0e7ff;">'
                      f'<div style="font-weight:800;font-size:1rem;margin-bottom:6px;">{MN[m-1]} {y}</div>'
                      f'<div style="font-size:.82rem;">🌑 Neumond <strong>{neu or "–"}</strong></div>'
                      f'<div style="font-size:.82rem;margin-bottom:6px;">🌕 Vollmond {voll or "–"}</div>'
                      f'<div style="min-height:27px;">{chips or LEER}</div>'
                      f'<div style="min-height:18px;">{met}</div>' + balken + '</div>')
    legende = ('<div style="display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.8rem;color:#374151;margin:6px 0 0;">'
               '<span>🌑 Neumond = dunkelste Nächte</span><span>🌕 Vollmond = Mondschein</span>'
               + ''.join(f'<span><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:{f};vertical-align:-1px;margin-right:3px;border:1px solid #c7d2fe;"></span>{n}</span>' for n, k, f in PF)
               + '<span>🌆 abends · 🌅 morgens · 🌙 ganze Nacht</span><span>☄️ gelb = großer Strom</span><span>🌌 Balken = wie hoch das helle Milchstraßen-Zentrum steigt (max. ~13°)</span></div>')
    return ('<div id="jahr-ueberblick" style="margin:10px 0 4px;"><div style="display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 10px;">'
            + ''.join(karten) + '</div>' + legende +
            '<p style="font-size:.8rem;color:#4b5563;margin:6px 0 0;">Zum Wischen nach links. Der aktuelle Monat ist hervorgehoben, vergangene sind blasser. Planeten: über 10° Höhe bei dunklem Himmel. Alles eigene Berechnung (PyEphem); Sternschnuppen-Termine laut IMO.</p></div>'
            '<script>(function(){var n=new Date(),k=n.getFullYear()+"-"+("0"+(n.getMonth()+1)).slice(-2);[].forEach.call(document.querySelectorAll(".jahr-monat"),function(e){var y=e.getAttribute("data-ym");'
            'if(y<k)e.style.opacity=".45";if(y===k){e.style.outline="3px solid #fbbf24";e.style.outlineOffset="-3px";var p=e.parentNode;setTimeout(function(){p.scrollLeft=e.offsetLeft-p.offsetLeft-4;},50);}});})();</script>')
JAHR_HTML = _jahr_html()

# --- Mond bei den großen Meteorströmen
mond = ephem.Moon(); stroeme = []
for name, tag, nacht in [('Geminiden', '2026/12/13 15:00', '13./14. Dez. 2026'), ('Quadrantiden', '2027/01/03 15:00', '3./4. Jan. 2027'),
                         ('Lyriden', '2027/04/22 15:00', '22./23. Apr. 2027'), ('Perseiden', '2027/08/12 15:00', '12./13. Aug. 2027'),
                         ('Geminiden', '2027/12/13 15:00', '13./14. Dez. 2027')]:
    o = obs(tag); unter, auf = o.next_setting(mond), o.next_rising(mond)
    o = obs(ephem.Date(ephem.Date(tag) + 8 * ephem.hour)); mond.compute(o)
    stroeme.append((name, nacht, f'{mond.phase:.0f} %', f'Untergang {lokal(unter, True)}, Aufgang {lokal(auf, True)}'))

# --- partielle Sonnenfinsternis 2. August 2027
best, t = (9, None), ephem.Date('2027/08/02 08:00')
while t < ephem.Date('2027/08/02 13:00'):
    o = obs(t); sonne.compute(o); mond.compute(o)
    s = ephem.separation(sonne, mond)
    if s < best[0]: best = (s, t, sonne.size / 2, mond.size / 2, math.degrees(sonne.alt))
    t = ephem.Date(t + ephem.minute)
sep, tmax, rs, rm, salt = best; rs, rm = math.radians(rs / 3600), math.radians(rm / 3600)
a1 = math.acos((sep ** 2 + rs ** 2 - rm ** 2) / (2 * sep * rs)); a2 = math.acos((sep ** 2 + rm ** 2 - rs ** 2) / (2 * sep * rm))
flaeche = rs ** 2 * a1 + rm ** 2 * a2 - 0.5 * math.sqrt((-sep + rs + rm) * (sep + rs - rm) * (sep - rs + rm) * (sep + rs + rm))
bedeckung = round(100 * flaeche / (math.pi * rs ** 2))

q = Q('Stand: 28. November 2026. Himmelsdaten mit „berechnet“ sind eigene Berechnungen (PyEphem) für die Obere Firstalm mit freiem Horizont – Berge, Bäume und Wetter können die Sicht einschränken.')
RECHNER = 'eigene Berechnung (PyEphem, Obere Firstalm)'
AZL = ('Abendzeitung – Lichtverschmutzung: Auf der Suche nach der verlorenen Nacht', 'https://www.abendzeitung-muenchen.de/bayern/lichtverschmutzung-auf-der-sucher-nach-der-verlorenen-nacht-art-548521')
LEIT = ('Bayer. Umweltministerium – Leitfaden zur Eindämmung der Lichtverschmutzung (PDF)', 'https://regierung.oberfranken.bayern.de/mam/service/umwelt/natur/biodiversitaet/stmuv_leitfaden_beleuchtung_2020.pdf')
ANL = ('ANL Bayern – Interview mit Manuel Philipp zur Lichtverschmutzung (PDF)', 'https://www.anl.bayern.de/publikationen/anliegen/doc/an46106interview_2024_philipp.pdf')
ASTR = ('Astronomy.com – Dark adaptation', 'https://www.astronomy.com/observing/michaels-miscellany-dark-adaption')
DAEM = ('Sterngucker – Dämmerung: wann es richtig dunkel ist', 'https://www.sterngucker.de/wissen/daemmerung/')
MS = ('Sterngucker – Milchstraße fotografieren', 'https://www.sterngucker.de/astrofotografie/milchstrasse-fotografieren/')
FG = ('Sterngucker – Astronomie-Fernglas', 'https://www.sterngucker.de/astronomie-fernglas/')
SPF = ('Spektrum – Himmelsbeobachtung mit dem Fernglas', 'https://www.spektrum.de/ratgeber/himmelsbeobachtung-mit-dem-fernglas/2237998')
EINST = ('Sterngucker – Sterne fotografieren: Einstellungen', 'https://www.sterngucker.de/astrofotografie/sterne-fotografieren-einstellungen/')
ZR = ('Sterngucker – Zeitraffer-Rechner (500er- und NPF-Regel)', 'https://www.sterngucker.de/tools/zeitraffer-rechner/?seite=2')
GEM = ('EarthSky – Geminid meteor shower 2026', 'https://earthsky.org/astronomy-essentials/everything-you-need-to-know-geminid-meteor-shower/?ftag=YHF4eb9d17')
RMG = ('Royal Museums Greenwich – Geminids 2026', 'https://www.rmg.co.uk/discover/explore/geminid-meteor-shower-when-and-where-see-it-uk')
ZDF = ('ZDFheute – Nächste Sonnenfinsternis am 2. August 2027', 'https://www.zdfheute.de/panorama/sonnenfinsternis-naechstes-jahr-2027-wann-ort-100.html')
MOFI = ('Heidelberg24 (Daten: timeanddate) – Nächste Mondfinsternisse in Deutschland', 'https://www.heidelberg24.de/welt/naechste-mondfinsternis-in-deutschland-termine-und-ein-grosser-haken-zr-94463566.html')
IDA = ('DarkSky International – Winklmoosalm Dark Sky Park', 'https://darksky.org/places/winklmoosalm-dark-sky-park/')
RIW = ('Tourist-Info Reit im Winkl – Sternenpark Winklmoos-Alm', 'https://www.reitimwinkl.de/en/dark-sky-park-winklmoos-alm')
RUND = ('Tourist-Info Reit im Winkl – Sternenpark-Rundweg', 'https://www.reitimwinkl.de/en/sternenpark-rundweg')
VSW = ('muenchen.de – Bayerische Volkssternwarte', 'https://www.muenchen.de/sehenswuerdigkeiten/orte/120489.html')
VSW2 = ('muenchen.de – Himmelsbeobachtung in München', 'https://www.muenchen.de/freizeit/tipps-fuer-sternengucker-muenchen.html')

M33 = ('ESO – Messier 33 in the northern constellation of Triangulum', 'https://eso.org/public/images/eso1424b')
RODEL = ('bergtour-online.de – Obere Firstalm Rodeln: beleuchtet bis 22:30', 'https://www.bergtour-online.de/bergtouren/wintertouren/rodeltouren/obere-firstalm-rodeln/')


NASA_STS = ('NASA: Spot the Station – Sichtungen der ISS für deinen Ort', 'https://spotthestation.nasa.gov/')
NASA_FAQ = ('NASA: Spot the Station – häufige Fragen', 'https://www.nasa.gov/general/spot-the-station-frequently-asked-questions/')
KP1 = ('NOAA SWPC: Planetarer K-Index', 'https://www.swpc.noaa.gov/products/planetary-k-index')
KP2 = ('web.de: Polarlichter in Deutschland, Kp-Index 7 bis 8', 'https://web.de/magazine/wissen/weltraum/deutschland-polarlichter-41862758')
KP3 = ('Heidelberg24: Polarlichter beobachten, Kp 8 oder 9 in Süddeutschland', 'https://www.heidelberg24.de/welt/so-beobachten-und-fotografieren-sie-polarlicht-zr-94034873.html')
b = []
# 0 – Eigene Beobachtung + Live-Box
b.append(P('Obere Firstalm (1.375 m): <a href="https://www.firstalm.de" target="_blank" rel="noopener"><strong>firstalm.de</strong></a>'))
b.append('<p style="text-align:right;margin:4px 0 0;"><button id="rotlicht-knopf" type="button" style="padding:8px 14px;border-radius:8px;border:1px solid #7f1d1d;background:#fff;color:#7f1d1d;font-weight:600;cursor:pointer;">🔴 Rotlicht-Modus</button></p>'
         '<script src="/js/rotlicht.js?v=20261209" defer></script>')
b.append(H2('heute', '🔭 Heute Nacht am Himmel', 'Wird jeden Tag neu berechnet – Mond, Planeten, Sternschnuppen, Milchstraße.'))
b.append('<div id="himmel-heute" style="margin:6px 0 10px;"><noscript>Für die Live-Berechnung bitte JavaScript aktivieren.</noscript></div>'
         '<script src="/js/vendor/astronomy-2.1.19.min.js" defer></script><script src="/js/himmel-heute.js?v=20261223" defer></script>')
b.append(H2('sternkarte', '🗺️ Sternkarte: der Himmel über der Alm', 'Der ganze Himmel für den Moment, in dem du die Seite öffnest.'))
b.append(P('Die Mitte der Karte ist der Punkt senkrecht über der Oberen Firstalm, der Rand ist der Horizont. <strong>Norden ist oben, Süden unten, Osten links und Westen rechts.</strong> Die Karte ist fest und lässt sich nicht verschieben, damit sie beim Scrollen stehen bleibt. Sonne, Mond und Planeten sind nur ungefähr eingezeichnet; für genaue Zeiten gelten die Werte in der Übersicht oben.'))
b.append('<div id="sternenkarte" style="position:relative;max-width:720px;margin:10px auto;padding:22px 22px;background:#0b1230;border-radius:12px;color:#c9c9a0;font:600 14px Helvetica,Arial,sans-serif;">'
         '<span style="position:absolute;top:3px;left:50%;transform:translateX(-50%);">N</span>'
         '<span style="position:absolute;bottom:3px;left:50%;transform:translateX(-50%);">S</span>'
         '<span style="position:absolute;left:7px;top:50%;transform:translateY(-50%);">O</span>'
         '<span style="position:absolute;right:7px;top:50%;transform:translateY(-50%);">W</span>'
         '<div id="celestial-map"></div>'
         '<noscript><p style="color:#fff;">Für die Sternkarte bitte JavaScript aktivieren.</p></noscript></div>'
         '<p style="text-align:center;"><button id="sternenkarte-namen" type="button" style="padding:8px 14px;border-radius:8px;border:1px solid #1f5130;background:#fff;color:#1f5130;font-weight:600;cursor:pointer;">Sternbild-Namen einblenden</button></p>'
         '<style>#sternenkarte #celestial-map{min-width:0!important;width:100%!important;max-width:676px!important;margin:0 auto;overflow:hidden}#sternenkarte canvas{width:100%!important;max-width:100%!important;height:auto!important;display:block;margin:0 auto}</style><script src="/js/sternenkarte.js?v=20261209c" defer></script>')
b.append(P('<strong>So liest du die Karte</strong>'))
b.append(UL([
    '<b>Punkte</b> sind Sterne, größere sind heller. Gezeigt werden Sterne bis etwa 4,8 mag; schwächere fehlen.',
    '<b>Dünne Linien</b> verbinden die Sterne zu Sternbildern. Mit dem Knopf unter der Karte blendest du ihre Namen ein.',
    '<b>Das graue Band</b> ist die Milchstraße.',
    '<b>Die grüne Linie</b> ist die Ekliptik, die Bahn der Sonne am Himmel. Mond und Planeten stehen immer in ihrer Nähe.',
    '<b>Planetensymbole:</b> ☿ Merkur, ♀ Venus, ♂ Mars, ♃ Jupiter, ♄ Saturn. Was unter dem Horizont steht, ist nicht eingezeichnet.',
    '<b>Blick nach Süden:</b> Dann liegt der untere Kartenrand vor dir, die Kartenmitte ist senkrecht über dir.',
    '<b>Tagsüber</b> zeigt die Karte trotzdem alle Sterne, weil sie den Himmel in diesem Moment berechnet. Sehen kannst du sie dann nicht, denn die Sonne überstrahlt sie. Für die Nacht lohnt sich ein Blick nach Sonnenuntergang.']))
b.append(P('<small>Karte: <a href="https://github.com/ofrohn/d3-celestial" target="_blank" rel="noopener">D3-Celestial</a> von Olaf Frohn (BSD-3-Lizenz, <a href="/js/vendor/celestial/LICENSE" target="_blank">Lizenztext</a>; Hinweise zu d3 in der <a href="/js/vendor/celestial/NOTICE.txt" target="_blank">NOTICE</a>). Sterndaten nach XHIP (Hipparcos), Sternbild- und Planetendaten wie in D3-Celestial angegeben. Die Karte selbst rechnet vollständig in deinem Browser und fragt deinen Standort nicht ab. Nur der Polarlicht-Hinweis (NOAA) ruft Daten von außen ab; dabei wird technisch bedingt deine IP-Adresse übertragen (<a href="/datenschutz.html">Datenschutz</a>).</small>'))

b.append(H2('ausblick', '🧭 Ausblick: Blick in eine Himmelsrichtung', 'Wie der Himmel aussieht, wenn du nach Süden, Westen, Norden oder Osten schaust.'))
b.append(P('Die runde Karte oben zeigt den ganzen Himmel auf einmal. Hier siehst du nur einen Ausschnitt, wie mit dem Blick über die Berge: unten der Horizont, oben der Himmel. Sonne, Mond und Planeten werden für den Moment berechnet, in dem du die Seite öffnest; Sterne siehst du erst, wenn die Sonne weit genug unter dem Horizont steht.'))
b.append('<div id="ausblick-box" style="max-width:720px;margin:10px auto;">'
         '<div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-bottom:8px;">'
         '<button type="button" data-az="180" class="ausblick-knopf" style="padding:8px 14px;border-radius:8px;border:1px solid #1f5130;background:#1f5130;color:#fff;font-weight:600;cursor:pointer;">Süden</button>'
         '<button type="button" data-az="270" class="ausblick-knopf" style="padding:8px 14px;border-radius:8px;border:1px solid #1f5130;background:#fff;color:#1f5130;font-weight:600;cursor:pointer;">Westen</button>'
         '<button type="button" data-az="0" class="ausblick-knopf" style="padding:8px 14px;border-radius:8px;border:1px solid #1f5130;background:#fff;color:#1f5130;font-weight:600;cursor:pointer;">Norden</button>'
         '<button type="button" data-az="90" class="ausblick-knopf" style="padding:8px 14px;border-radius:8px;border:1px solid #1f5130;background:#fff;color:#1f5130;font-weight:600;cursor:pointer;">Osten</button></div>'
         '<canvas id="ausblick-canvas" style="width:100%;height:auto;display:block;border-radius:12px;background:#0b1230;" aria-label="Sternhimmel in der gewählten Himmelsrichtung"></canvas>'
         '<p id="ausblick-text" style="font-size:.86rem;color:#4b5563;margin:6px 2px 0;">Wird geladen …</p>'
         '<div style="text-align:center;margin-top:8px;"><button type="button" id="handy-start" style="padding:9px 16px;border-radius:8px;border:1px solid #1f5130;background:#fff;color:#1f5130;font-weight:600;cursor:pointer;">📱 Handy-Modus: Handy zum Himmel halten</button></div>'
         '<div id="handy-panel" style="display:none;margin-top:8px;padding:10px 12px;border:1px solid #cbd5e1;border-radius:10px;background:#f8fafc;font-size:.9rem;color:#1f2933;line-height:1.5;">'
         '<strong>So geht es:</strong> Halte die Rückseite des Handys zum Himmel, wie beim Fotografieren. Die Karte zeigt den Ausschnitt, auf den du zeigst. Der Handy-Kompass ist ungenau: Halte deshalb einmal ein Objekt, das du sicher erkennst (Mond, hellen Planeten oder Stern), ruhig ins Fadenkreuz. Die Leiste unten auf der Karte schlägt das Objekt im Fadenkreuz vor; stimmt es nicht, wähle das richtige aus. Dann „Eichen“ tippen – gemessen wird die Richtung kurz vor dem Tippen.'
         '<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:8px;align-items:center;"><select id="handy-ziel" style="padding:7px;border-radius:8px;border:1px solid #94a3b8;"></select>'
         '<button type="button" id="handy-eichen" style="padding:8px 14px;border-radius:8px;border:1px solid #1f5130;background:#1f5130;color:#fff;font-weight:600;cursor:pointer;">Eichen</button>'
         '<button type="button" id="handy-stop" style="padding:8px 14px;border-radius:8px;border:1px solid #94a3b8;background:#fff;color:#334155;cursor:pointer;">Beenden</button></div>'
         '<small style="display:block;margin-top:6px;color:#4b5563;">Die Sensordaten bleiben auf deinem Handy. Es wird kein Kamerabild verwendet. Auf dem iPhone fragt der Browser vorher nach der Erlaubnis. Abweichungen von einigen Grad sind normal.</small></div>'
         '<noscript><p>Für diese Ansicht bitte JavaScript aktivieren.</p></noscript></div>'
         '<script src="/js/ausblick.js?v=20261209b" defer></script><script src="/js/ausblick-handy.js?v=20261222d" defer></script>')
b.append(H2('eigene-fotos', '📷 Eigene Aufnahmen von der Firstalm', 'Dezember 2026, mit dem Smartphone. Zum Durchblättern nach links wischen.'))
b.append('<div style="display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;margin:10px 0;"><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2026-12-13-2.jpg" alt="Orion über der Oberen Firstalm, links das verschneite Hüttendach" width="738" height="1600" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Orion über der Alm, links das verschneite Hüttendach.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2026-12-13-1.jpg" alt="Sternenfeld über der Oberen Firstalm" width="738" height="1600" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenfeld über der Alm, 12. Dezember 2026, zwischen 23:30 und 0 Uhr.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2026-12-13-3.jpg" alt="Verschneiter Hang unter Sternen mit einem Lichtpunkt am Grat" width="738" height="1600" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Verschneiter Hang unter Sternen, oben am Grat ein Lichtpunkt.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2026-12-13-4.jpg" alt="Von einer Lampe beleuchtete verschneite Tannen unter Sternen, darüber ein heller Planet" width="738" height="1600" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Die Tannen beleuchtet unsere Lampe. Der helle Punkt ist nach Berechnung für diese Uhrzeit Jupiter, knapp darunter Regulus, links unten der rötliche Mars.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2026-12-13-5.jpg" alt="Gleicher Blick auf die verschneiten Tannen mit Jupiter und Mars" width="738" height="1600" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Gleicher Blick; der Lichtring rechts kommt von einer bewegten Lampe.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2026-12-13-6.jpg" alt="Sternenhimmel über dem verschneiten Hüttendach der Oberen Firstalm" width="738" height="1600" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenhimmel über dem verschneiten Hüttendach.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2026-12-13-7.jpg" alt="Hüttendach und verschneiter Hang unter Sternen" width="738" height="1600" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Hüttendach und Hang unter Sternen.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2026-12-13-8.jpg" alt="Verwackelte Nachtaufnahme: Sterne als kurze Striche, rote Linie eines Flugzeugs" width="738" height="1600" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Hier hat sich das Handy bewegt: Die Sterne ziehen kurze Striche. Die rote gestrichelte Linie ist ein Flugzeug; der dünne helle Strich in der Mitte kann eine Sternschnuppe oder ein Satellit sein.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-1.jpg" alt="Sternenhimmel über der Oberen Firstalm mit den Plejaden links oben" width="800" height="1732" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenfeld; links oben der Sternhaufen der Plejaden.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2.jpg" alt="Sternenfeld über der Oberen Firstalm mit einem hellen Stern" width="800" height="1732" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenfeld im Dezember 2026.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-3.jpg" alt="Sternenfeld über der Oberen Firstalm mit Sternhaufen" width="800" height="1732" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Weiteres Sternenfeld, gleiche Nacht-Serie.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-4.jpg" alt="Verschneiter Hang und Sternenhimmel mit Lichtschimmer am Horizont" width="800" height="1732" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Hang bei Nacht. Am Horizont ein Lichtschimmer; woher er kommt, habe ich nicht gemessen.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-5.jpg" alt="Sternenfeld über der Oberen Firstalm, Sterne leicht unscharf" width="800" height="1421" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenfeld mit hellem Stern in der Bildmitte, 8. Dezember 2026, gegen 0:11 Uhr.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-6.jpg" alt="Verschneiter Hang bei Nacht mit Sternen darüber" width="800" height="1421" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Verschneiter Hang, darüber Sterne; unten ein bläulicher Lichtfleck. 8. Dezember 2026, gegen 0:14 Uhr.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-7.jpg" alt="Sternenhimmel über Fichten und verschneitem Hang auf der Oberen Firstalm" width="800" height="1421" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenhimmel über Fichten und Schneehang, 8. Dezember 2026, gegen 0:14 Uhr.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-8.jpg" alt="Sternenfeld über der Oberen Firstalm mit hellem Stern" width="800" height="1421" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenfeld mit hellem Stern, 8. Dezember 2026, gegen 0:12 Uhr.</figcaption></figure></div>')
b.append(P('<small><strong>Alle Fotos auf dieser Seite: Aysel Özhan.</strong> Es sind Smartphone-Aufnahmen von der Oberen Firstalm. Die Aufnahmen vom 8. Dezember 2026 (gegen 0:11 bis 0:14 Uhr Ortszeit) entstanden bei Neumond: Mond und Sonne standen nach Berechnung für die Alm weit unter dem Horizont (Mond etwa 65° darunter), es gab kein Mondlicht; am Boden lag Schnee. Das Handy belichtet mehrere Sekunden und verstärkt Helligkeit und Farben: Die Bilder zeigen, was am Himmel zu sehen ist, aber nicht, wie hell er in Zahlen ist und was das Auge direkt sieht. Die Sterne sind teils unscharf, weil nicht auf unendlich scharf gestellt war.</small>'))

b.append(H2('tagebuch', '📓 Beobachtungstagebuch', 'Nur, was wir selbst notiert haben. Die Mondwerte sind berechnet, der Rest ist unsere Beobachtung.'))
b.append(TAB(['Datum', 'Uhrzeit', 'Mond (berechnet)', 'Notiert', 'Bilder'], [
    ['6. Dezember 2026', 'gegen 23:29 Uhr', '4 % beleuchtet, unter dem Horizont', 'Fünf Smartphone-Aufnahmen, sehr dunkel, kaum Sterne zu erkennen. Wetter: nicht notiert.', '–'],
    ['8. Dezember 2026', '0:11 bis 0:14 Uhr', '1 % beleuchtet (Neumond), unter dem Horizont', 'Sternenfeld über dem Hang, Schnee am Boden. Wetter: nicht notiert.', '<a href="#eigene-fotos">Galerie</a>'],
    ['12./13. Dezember 2026', '23:30 bis 0:00 Uhr', '13 % beleuchtet, unter dem Horizont (Monduntergang 19:18 Uhr)', 'Kurzes wolkenloses Fenster. Viele Geminiden-Sternschnuppen, eine mit rot-gelbem Schweif. Loss of the Night: Sterne bis Helligkeit 4,95 gesehen. Schnee am Boden.', '<a href="#eigene-fotos">Galerie</a>'],
]))
b.append(P('<small>Neue Einträge kommen mit Datum, Uhrzeit, Wetter und dem, was wir gesehen haben. Dinge, die wir nicht notiert haben, stehen hier nicht.</small>'))
RHOEN = ('DarkSky International: Rhön Dark Sky Reserve (anerkannt 2014)', 'https://darksky.org/places/rhon-dark-sky-reserve/')
BAYWALD = ('DarkSky International: Bavarian Forest – International Dark Sky Reserve (anerkannt 2025)', 'https://darksky.org/places/bavarian-forest-national-park/')
HYPER = ('HyperPhysics (Georgia State University): Visible Stars', 'https://hyperphysics.gsu.edu/hbase/starlog/start1.html')
b.append(H2('nachthimmel', '🌌 Der Nachthimmel über der Oberen Firstalm', 'Was ich hier oben in klaren Nächten sehe.'))
b.append(P('Auf der Oberen Firstalm gibt es nachts kaum künstliches Licht. Die Milchstraße ist hier in klaren Nächten kein besonderes Ereignis, sondern der Normalfall – man sieht sie, sobald man vor die Tür tritt.'))
b.append(P('Zum Vergleich: Am ganzen Himmel gibt es rund 6.000 Sterne, die hell genug fürs bloße Auge sind. Weil immer nur die halbe Himmelskugel über dem Horizont steht, sieht man davon gleichzeitig höchstens etwa 3.000 – und nur unter wirklich dunklem Himmel.' + q(*HYPER)))
b.append(P('Sternschnuppen gehören ebenso dazu. In jeder klaren Nacht zähle ich mindestens eine alle zehn Minuten, unabhängig von der Jahreszeit. Unter dunklem Himmel ist das die übliche Rate, auch ohne einen der bekannten Meteorströme. Im Dezember kommen die Geminiden hinzu, am stärksten in der Nacht vom 13. auf den 14.' + q(*GEM)))
b.append(P('Im Herbst 2026 sah ich einen grünen Feuerball, der über dem Brecherspitz in zwei Teile zerbrach und erlosch. Und einmal zog vom Gipfel aus eine Kette von Starlink-Satelliten über uns hinweg, eine halbe Minute lang, während wir zwischen den Kühen saßen und Tee tranken.'))
b.append(P('<strong>Was man im Winter mit bloßem Auge sieht</strong>'))
b.append(UL([
    '<b>Orion</b> steht ab dem späten Abend im Südosten – drei Gürtelsterne in einer Reihe. Darunter ein schwacher, verwaschener Fleck: der <b>Orionnebel</b>, eine Gaswolke, in der gerade Sterne entstehen, rund 1.350 Lichtjahre entfernt.',
    'Die Gürtelsterne nach links unten verlängert führen zu <b>Sirius</b>, dem hellsten Stern am Nachthimmel, 8,6 Lichtjahre entfernt. Tief über dem Horizont flackert er oft in allen Farben.',
    'Nach rechts oben führt die Linie zu den <b>Plejaden</b> – sechs bis sieben Sterne, eng beieinander wie eine winzige Schöpfkelle.',
    'Hoch im Nordosten liegt die <b>Andromedagalaxie</b> als länglicher Nebelfleck: 2,5 Millionen Lichtjahre entfernt und für die meisten das fernste Objekt, das man ohne Hilfsmittel sehen kann. Noch weiter weg ist die Dreiecksgalaxie M33 (rund 3 Millionen Lichtjahre) – mit bloßem Auge nur mit guten Augen unter außergewöhnlich dunklem Himmel.' + q(*M33),
    'Sirius, Rigel, Aldebaran, Kapella, Pollux und Prokyon bilden das <b>Wintersechseck</b>, das größte Sternmuster des Winterhimmels.',
    'Den <b>Polarstern</b> findet man über die hintere Kante des Großen Wagens. Er steht fast still, während sich alles andere um ihn dreht.',
    'Planeten erkennt man daran, dass sie ruhig leuchten, während Sterne funkeln – welche heute zu sehen sind, steht oben in der Live-Übersicht.']))
b.append(P('<strong>Im Sommer</strong> ist die Milchstraße heller, weil wir dann zum Zentrum der Galaxie blicken. Sie zieht als breites Band von Süden über den Himmel, mit dunklen Staubstreifen darin. Darüber steht das <b>Sommerdreieck</b> aus Wega, Deneb und Atair; im August kommen die Perseiden dazu.'))
b.append(P('<strong>Satelliten</strong> sind gleichmäßig ziehende Lichtpunkte ohne Schweif. Am hellsten ist die Internationale Raumstation ISS: Sie überquert den Himmel in wenigen Minuten und leuchtet heller als jeder Stern.'))
b.append(BOX('Wer das sehen will, braucht eine Nacht ohne Mond, eine halbe Stunde Zeit und keine Taschenlampe.', '#eef2ff', '#4338ca'))
# 1 – Warum hier

b.append(H2('sternbilder', '⭐ Sternbilder zum Finden', 'Schritt für Schritt, mit Richtung und Höhe für die Obere Firstalm (berechnet, jeweils am 15. des Monats).'))
b.append(P('<strong>Immer da: Polarstern, Großer Wagen, Kassiopeia</strong>'))
b.append(UL([
    '<b>Polarstern:</b> Er steht das ganze Jahr im Norden, etwa 48° über dem Horizont (so hoch wie die geografische Breite der Alm). Er bewegt sich kaum, alles andere dreht sich um ihn.',
    '<b>Großer Wagen:</b> Sieben helle Sterne in Form eines Wagens. Verlängere die hintere Kante des „Kastens“ (die beiden Sterne, die von der Deichsel am weitesten weg sind) etwa fünfmal: Dort steht der Polarstern.',
    '<b>Kassiopeia:</b> Ein „W“ aus fünf hellen Sternen, auf der anderen Seite des Polarsterns vom Großen Wagen aus gesehen. Wenn der Wagen tief steht, steht sie hoch, und umgekehrt.']))
b.append(P('<strong>Winter</strong> (Dezember, gegen 21 Uhr)'))
b.append(UL([
    '<b>Orion:</b> Drei Gürtelsterne in einer Reihe, im Südosten, noch tief (etwa 25° hoch). Er steigt im Lauf der Nacht und steht später im Süden.',
    '<b>Plejaden:</b> Sechs bis sieben Sterne eng beieinander, hoch im Südosten (etwa 60°). Oben rechts vom Orion-Gürtel zu finden.',
    '<b>Kassiopeia</b> steht im Dezember abends hoch im Nordwesten (etwa 70°).']))
b.append(P('<strong>Frühling</strong> (März, gegen 22 Uhr)'))
b.append(UL([
    '<b>Großer Wagen</b> steht jetzt hoch im Nordosten (etwa 70°): der beste Zeitpunkt, ihn und den Polarstern zu finden.',
    '<b>Löwe:</b> Der helle Stern Regulus steht im Süden-Südosten, etwa 50° hoch.',
    '<b>Arktur:</b> Folge dem Bogen der Wagen-Deichsel („Bogen zum Arktur“): Er steht im Osten, etwa 25° hoch (er steigt noch).']))
b.append(P('<strong>Sommer</strong> (Juni, gegen 23 Uhr)'))
b.append(UL([
    '<b>Sommerdreieck:</b> Wega steht im Osten (etwa 55° hoch), Deneb im Nordosten (etwa 40°), Atair im Osten, aber noch tief (etwa 20°). Wega ist der hellste der drei.',
    '<b>Arktur</b> steht hoch im Südwesten (etwa 60°).',
    '<b>Großer Wagen</b> steht im Nordwesten, mittelhoch.']))
b.append(P('<strong>Herbst</strong> (September, gegen 22 Uhr)'))
b.append(UL([
    '<b>Deneb</b> steht fast senkrecht über dir, Wega im Westen (etwa 70°), Atair im Süden (etwa 50°).',
    '<b>Pegasus-Viereck:</b> Ein großes Viereck im Osten bis Südosten, etwa 45° hoch.',
    '<b>Kassiopeia</b> steht im Nordosten, etwa 50° hoch.']))
b.append(P('<small>Die Höhen sind gerundet und gelten für freien Horizont; Berge im Süden verdecken tiefe Sterne. Genaue Werte für den Moment, in dem du die Seite öffnest, zeigt die Sternkarte oben.</small>'))

b.append(H2('ueberfluege', '🛰️ Satelliten und ISS', 'Gleichmäßig ziehende Lichtpunkte ohne Schweif.'))
b.append(P('Die Internationale Raumstation lässt sich nur kurz nach Sonnenuntergang oder vor Sonnenaufgang sehen, wenn sie vom Sonnenlicht getroffen wird und der Boden schon dunkel ist. Wie oft das passiert, hängt vom Ort ab: von einmal im Monat bis zu mehrmals pro Woche.' + q(*NASA_FAQ)
           + ' Die sichtbaren Überflüge über der Oberen Firstalm berechnet der Kasten unten; für andere Orte gibt es <a href="https://spotthestation.nasa.gov/" target="_blank" rel="noopener">Spot the Station</a> der NASA' + q(*NASA_STS) + '.'))
b.append('<div id="iss-box" style="background:#fff;border:1px solid #c7d2fe;border-radius:12px;padding:14px 16px;margin:10px 0 14px;">'
         '<p style="margin:0 0 8px;font-weight:700;color:#312e81;">🛰️ Wann die ISS über der Alm zu sehen ist</p>'
         '<button type="button" id="iss-knopf" style="border:0;background:#312e81;color:#fff;border-radius:10px;padding:10px 16px;font:700 .95rem system-ui,sans-serif;min-height:44px;cursor:pointer">▶ Überflüge der nächsten 5 Tage berechnen</button>'
         '<div id="iss-o" aria-live="polite" style="margin-top:6px;font-size:.93rem;line-height:1.55;"></div></div>'
         '<script>(function(){var b=document.getElementById("iss-knopf"),o=document.getElementById("iss-o");if(!b)return;b.addEventListener("click",function(){b.disabled=true;b.textContent="rechnet …";'
         'function lade(u){return new Promise(function(ok,f){var s=document.createElement("script");s.src=u;s.onload=ok;s.onerror=f;document.head.appendChild(s);});}'
         '(window.WZ?Promise.resolve():lade("/js/wz/_basis.js?v=20261223")).then(function(){return lade("/js/wz/iss.js?v=20261222a");}).then(function(){b.style.display="none";WZ.iss(o);}).catch(function(){b.disabled=false;b.textContent="Nochmal versuchen";});});})();</script>')
b.append(P('Neben der ISS ziehen jede Nacht weitere Satelliten über die Alm. Die hellsten sieht man mit bloßem Auge als ruhig wandernde Lichtpunkte. Besonders auffällig sind frisch gestartete Starlink-Satelliten: In den ersten Tagen nach dem Start fliegen sie noch tief und hintereinander, wie eine Perlenschnur.'))
b.append('<div id="sat-box" style="background:#fff;border:1px solid #c7d2fe;border-radius:12px;padding:14px 16px;margin:10px 0 14px;">'
         '<p style="margin:0 0 8px;font-weight:700;color:#312e81;">✨ Helle Satelliten und Starlink-Ketten über der Alm</p>'
         '<button type="button" id="sat-knopf" style="border:0;background:#312e81;color:#fff;border-radius:10px;padding:10px 16px;font:700 .95rem system-ui,sans-serif;min-height:44px;cursor:pointer">▶ Heute Nacht berechnen</button>'
         '<div id="sat-o" aria-live="polite" style="margin-top:6px;font-size:.93rem;line-height:1.55;"></div></div>'
         '<script>(function(){var b=document.getElementById("sat-knopf"),o=document.getElementById("sat-o");if(!b)return;b.addEventListener("click",function(){b.disabled=true;b.textContent="rechnet …";'
         'function lade(u){return new Promise(function(ok,f){var s=document.createElement("script");s.src=u;s.onload=ok;s.onerror=f;document.head.appendChild(s);});}'
         '(window.WZ?Promise.resolve():lade("/js/wz/_basis.js?v=20261223")).then(function(){return lade("/js/wz/satelliten.js?v=20261223b");}).then(function(){b.style.display="none";WZ.satelliten(o);}).catch(function(){b.disabled=false;b.textContent="Nochmal versuchen";});});})();</script>')
b.append(P('Auch eine Kette von Starlink-Satelliten haben wir hier oben schon gesehen. Wann die nächste frische Kette über die Alm zieht, rechnet der Kasten oben.'))
b.append(H2('polarlicht', '🌌 Polarlicht: wann es in Bayern möglich ist', 'Selten, und nur bei sehr starken Sonnenstürmen.'))
b.append(P('Bayern liegt weit südlich der üblichen Polarlichtzonen. Sichtbar wird es nur bei starken geomagnetischen Stürmen, etwa ab Kp 7 bis 8, in sehr starken Fällen bei Kp 8 bis 9.' + q(*KP2) + q(*KP3)
           + ' Der Kp-Index geht von 0 bis 9; die NOAA ordnet Kp 5 als Sturmstufe G1 ein.' + q(*KP1) + ' Dazu braucht es klaren Himmel und freie Sicht nach Norden; Smartphone-Kameras zeigen schwaches Licht oft früher als das Auge.'))
b.append('<div id="polarlicht-live" style="margin:8px 0;padding:10px 14px;border-radius:10px;background:#f3f4f6;color:#1f2933;font-size:.92rem;line-height:1.55;">Die Vorhersage wird geladen …</div>'
         '<script src="/js/polarlicht.js?v=20261209" defer></script>')
b.append(P('<small>Der Hinweis lädt die Kp-Vorhersage direkt von der NOAA (services.swpc.noaa.gov). Dabei erfährt die NOAA deine IP-Adresse. Er erscheint als Warnung nur, wenn die Vorhersage für die nächsten 48 Stunden Kp 7 oder mehr zeigt.</small>'))
KYBA = ('Kyba u. a. (2023), Science: Citizen scientists report global rapid reductions in the visibility of stars from 2011 to 2022', 'https://www.science.org/doi/10.1126/science.abq7781')
KYBA2 = ('Natural History Museum London: Zusammenfassung der Globe-at-Night-Studie (Werte für Europa und Nordamerika)', 'https://www.nhm.ac.uk/discover/news/2023/january/increasing-light-pollution-drowning-out-stars.html')
WUAW = ('Wiener Umweltanwaltschaft, M. Pendl (2010): Licht und Insekten (PDF)', 'https://www.wua-wien.at/images/stories/naturschutz_stadtoekologie/pendl.pdf')
GLUEH = ('Öko-Test: Studie der University of Sussex im Journal of Experimental Biology zu Glühwürmchen und Kunstlicht', 'https://www.oekotest.de/freizeit-technik/Lichtverschmutzung-Hellere-Naechte-schwindendes-Gluehwuermchenleuchten-_13885_1.html')
PDN22 = ('Initiative „22 Uhr – Licht aus“ (Paten der Nacht)', 'https://www.22uhr.net/')
EARTHN = ('Earth Night – Infoblatt der Paten der Nacht (PDF, über Stadt Wörgl)', 'https://www.woergl.at/de/content/download/138756/1558473/file/earth-night-2023-info.pdf')
b.append(H2('dunkel', '🌌 Wie dunkel ist es hier wirklich?', 'Ehrlich gesagt: dunkel genug für die Milchstraße – aber kein Sternenpark.'))
b.append(P('Über München liegt eine massive Lichtglocke; selbst vom Peißenberg aus sieht man sie deutlich, und auch Richtung Alpen ist dort viel künstliches Licht zu erkennen.' + q(*AZL)
           + ' Für den Spitzingsee heißt das: Der Blick nach Süden über die Berge ist der dunkelste, nach Norden Richtung Schliersee, Miesbach und München hellt der Horizont auf. Eine offizielle Messung der Himmelshelligkeit für den Spitzingsee haben wir nicht gefunden.'))
b.append(P('<strong>Meine Einschätzung, nicht gemessen:</strong> Nach meinem Seheindruck in klaren, mondlosen Nächten liegt der Himmel auf der Oberen Firstalm etwa bei <strong>Bortle-Klasse 3 bis 4</strong>. Die Bortle-Skala ist eine Sichtschätzung, keine Messung. Einen SQM-Wert in mag/arcsec² nenne ich bewusst nicht: Dafür braucht es ein kalibriertes Messgerät, und aus Smartphone-Fotos lässt er sich nicht ableiten. Ein Messgerät habe ich noch nicht; sobald es Messwerte gibt, stehen sie hier mit Datum und Bedingungen.'))
b.append(P('Laut bayerischem Umweltministerium kann inzwischen mehr als die Hälfte der Europäer die Milchstraße nicht mehr sehen; die Himmelshelligkeit nimmt in Europa um 5–6 % pro Jahr zu.' + q(*LEIT)
           + ' Bayern hat zwei Gesetze gegen Lichtverschmutzung, etwa zur Anstrahlung öffentlicher Gebäude.' + q(*ANL)))

WIN = ('DarkSky International: Antrag der Winklmoosalm (Reit im Winkl) als International Dark Sky Park, Januar 2018 (PDF)', 'https://darksky.org/app/uploads/2018/04/Winklmoosalm-IDSP-Application.pdf')
SAT_IGB = ('IGB Berlin: „Night Watch“ – Satellitenbeobachtung der Lichtverschmutzung (VIIRS-Sensor sieht kein blaues Licht)', 'https://igb-berlin.de/en/node/13137')
SAT_SQM = ('arXiv 2210.09177: Langzeittrends der Lichtverschmutzung aus SQM-Messungen – Vergleich mit VIIRS', 'https://arxiv.org/pdf/2210.09177')
SAT_ATLAS = ('Falchi u. a. (2016), Science Advances: The new world atlas of artificial night sky brightness', 'https://www.science.org/doi/10.1126/sciadv.1600377')
b.append(P('Eine weltweite Auswertung von über 50.000 Beobachtungen aus der Bürgerforschung (Globe at Night, 2011–2022) kommt sogar auf rund 9,6 % mehr Himmelshelligkeit pro Jahr, in Europa auf etwa 6,5 % – deutlich mehr, als Satelliten erkennen.' + q(*KYBA) + q(*KYBA2) + ' Bei 6,5 % im Jahr verdoppelt sich die Aufhellung nach rund elf Jahren, bei knapp 10 % schon nach etwa siebeneinhalb.'))
b.append(H2('satellit', '🛰️ Was Satelliten zeigen – und was nicht', 'Satellitenkarten sind ein guter erster Blick. Den Himmel über der Alm ersetzen sie nicht.'))
b.append(P('Nachts fotografiert der Sensor VIIRS auf Wettersatelliten von NASA und NOAA die Erde und misst, wie viel Licht nach oben ins All abstrahlt. '
           'Daraus rechnen Lichtverschmutzungskarten mit einem Modell der Atmosphäre hoch, wie hell der Himmel für jemanden am Boden sein müsste – das bekannteste Beispiel ist der Weltatlas der künstlichen Himmelshelligkeit von 2016.' + q(*SAT_ATLAS)))
b.append(UL([
    '<strong>Blaues Licht fehlt:</strong> Der Satellitensensor erfasst kein blaues Licht – gerade das strahlen weiße LEDs aber stark ab, und es streut in der Luft besonders gut.' + q(*SAT_IGB)
    + ' Ein Sky Quality Meter ist dagegen etwa zwischen 400 und 600 nm empfindlich, der Satellit zwischen 500 und 900 nm.' + q(*SAT_SQM),
    '<strong>Nur im Winterhalbjahr:</strong> Für Messstationen in Österreich liefert der Satellit nur von September bis März Daten aus der astronomischen Nacht, weil er sonst bei Dämmerung oder Tageslicht vorbeifliegt.' + q(*SAT_SQM),
    '<strong>Von oben statt von unten:</strong> Eine einzelne helle Lampe an einer Hütte, Blendung oder Licht, das vom Schnee zurückgeworfen wird, erscheint in der Karte nur als Teil eines großen Bildpunkts.',
    '<strong>Modell statt Messung:</strong> Die Werte auf solchen Karten sind gerechnet. Für eine Anerkennung zählen nur eigene Messungen am Boden.',
]))
b.append(P('<strong>Wofür die Karten trotzdem gut sind:</strong> Sie zeigen, aus welcher Richtung die Lichtglocken kommen – bei uns vor allem aus Norden (Miesbach, München) –, und sie liefern einen Vergleichswert. '
           'Sobald unsere eigenen Messreihen vorliegen, stellen wir sie hier neben den Modellwert. Liegt die Messung deutlich darüber oder darunter, ist das selbst ein Ergebnis.'))
BM = ('NASA Black Marble – Nachtlicht-Produkte aus VIIRS (Goddard Space Flight Center)', 'https://blackmarble.gsfc.nasa.gov/')
BM2 = ('Román u. a. (2018), Remote Sensing of Environment: NASA’s Black Marble nighttime lights product suite', 'https://doi.org/10.1016/j.rse.2018.03.017')
import nachtlicht_grafik
b.append(P('<strong>Unsere eigene Auswertung:</strong> Für die Alm und die Orte ringsum habe ich die Jahreswerte des NASA-Produkts „Black Marble“ von 2012 bis heute auswerten lassen. '
           'Es fasst alle wolkenfreien Nachtaufnahmen eines Jahres zusammen und rechnet Mondlicht, Schnee und Streulicht heraus.' + q(*BM) + q(*BM2)))
b.append(nachtlicht_grafik.grafik())
b.append(UL([
    '<strong>Obere Firstalm: in allen Jahren 0,0.</strong> Über der Alm misst der Satellit kein Licht, das nach oben abstrahlt – es liegt unter dem, was er erfassen kann. Das ist ein guter Ausgangswert, aber noch keine Aussage über den Himmel: Den hellen die Lichtglocken der Orte im Norden auf, und die sieht man nur von unten.',
    '<strong>Miesbach und Holzkirchen werden „dunkler“ – Vorsicht:</strong> Von oben sind beide Orte seit 2012 um rund ein Drittel schwächer geworden. Sehr wahrscheinlich liegt das zum großen Teil am Umstieg auf weiße LED-Straßenlampen: Ihr blaues Licht sieht der Satellit nicht.' + q(*SAT_IGB)
    + ' Der Himmel über den Orten muss deshalb nicht dunkler geworden sein; die Bürgerforschung (siehe oben) findet eher das Gegenteil.',
    '<strong>München</strong> strahlt rund hundertmal so hell ins All wie der Ort Spitzingsee – daher die Lichtglocke am Nordhorizont.',
]))
b.append(P('<strong>Ein Beispiel aus Bayern:</strong> Für die Winklmoosalm im Chiemgau sagte die Satellitenkarte rund 21,8 mag/arcsec² voraus. Gemessen wurden dort zwischen 2016 und 2018 Werte von 21,2 bis 21,8 – je nach Nacht, Jahreszeit, Luftfeuchte und Wolken. Das Modell lag also am oberen Ende; die Spanne zeigt erst eine Messreihe.' + q(*WIN)))
b.append(P('Selbst nachsehen: <a href="https://www.lightpollutionmap.info/#zoom=12.00&lat=47.6701&lon=11.8540" target="_blank" rel="noopener">Lichtverschmutzungskarte an der Oberen Firstalm</a> (Modell, Punkt anklicken für den Schätzwert) · '
           '<a href="https://lighttrends.lightpollutionmap.info/" target="_blank" rel="noopener">Radiance Light Trends</a> (Satellitenhelligkeit eines Orts seit 2012 als Kurve). Beim Öffnen dieser Links gelten die Datenschutzregeln der jeweiligen Anbieter.'))

b.append(BOX('<strong>Im Winter:</strong> Beim <a href="/content/winter/firstalm-rodelbahn.html">Mondscheinrodeln</a> ist die Rodelbahn von Dezember bis Mitte März täglich bis 22:30 Uhr beleuchtet.' + q(*RODEL) + ' Für den dunklen Himmel lohnt sich die Zeit danach.', '#eef2ff', '#4338ca'))

LON = ('ScienceDaily / Forschungsverbund Berlin: Counting stars 2.0 – App „Loss of the Night“ für Android und iOS (2014)', 'https://sciencedaily.com/releases/2014/11/141110083358.htm')
LON2 = ('wissenschaft.de: Handy misst Lichtverschmutzung – Daten gehen an GLOBE at Night (seit 2006)', 'https://wissenschaft.de/artikel/handy-misst-lichtverschmutzung')
GAN = ('Wikipedia: Globe at Night – Citizen-Science-Projekt, seit 2014 mit Daten aus Loss of the Night und Dark Sky Meter', 'https://en.wikipedia.org/wiki/Globe_at_Night')
SQM = ('astroshop.eu: Unihedron Sky Quality Meter (Version L)', 'https://www.astroshop.eu/p,20964')
b.append(H2('messen', '📱 Selbst messen – kostenlos', 'Wie hell der Himmel über deinem Standort ist, kannst du ohne teures Gerät schätzen.'))
b.append(P('Die kostenlose App „Loss of the Night“ (Android und iOS) wurde in einem deutschen Forschungsprojekt entwickelt.' + q(*LON)
           + ' Sie führt dich zu einzelnen Sternen und fragt, ob du sie siehst; die Ergebnisse gehen an das Projekt GLOBE at Night, das die Lichtverschmutzung seit 2006 weltweit erfasst.' + q(*LON2) + q(*GAN)))
b.append(BOX('<strong>So geht’s:</strong> In einer mondlosen, klaren Nacht mindestens 15 Minuten im Dunkeln warten, Handy-Helligkeit ganz herunter, dann die Sterne abfragen lassen. Am besten mehrmals messen – einmal mit und einmal ohne Beleuchtung der Rodelbahn. Wer genauer messen will, braucht ein Sky Quality Meter (Handgerät rund 200 €).' + q(*SQM)))
b.append(AFF([('Sky Quality Meter (Himmelshelligkeit messen)', 'sky+quality+meter+unihedron'), ('Rotlicht-Taschenlampe', 'rotlicht+taschenlampe+astronomie')]))
b.append(H2('nacht', '🕰️ Wann es richtig dunkel ist', 'Sonnenuntergang reicht nicht: Erst wenn die Sonne 18° unter dem Horizont steht, beginnt die astronomische Nacht.'))
b.append(P('Die astronomische Dämmerung dauert, bis die Sonne 18° unter dem Horizont steht.' + q(*DAEM) + ' Im Hochsommer bleibt dadurch auf unserer Breite nur eine kurze echte Nacht übrig:'))
b.append(TAB(['Datum', 'Astronomische Nacht (Ortszeit)', 'Dauer'], naechte) + '<p style="font-size:.84rem;color:#4b5563;margin-top:-6px;">Eigene Berechnung (PyEphem) für die Obere Firstalm.</p>')
b.append(BOX('<strong>Augen anpassen:</strong> Die ersten etwa 30 Minuten Dunkelanpassung sind entscheidend – die Empfindlichkeit der Augen steigt dabei um das Zehntausendfache. Wer Licht braucht, nimmt schwaches Rotlicht, kurz und gedimmt.' + q(*ASTR)
           + ' Sterngucker rechnet mit 20 bis 30 Minuten; wer am Ende der nautischen Dämmerung beginnt, ist zur astronomischen Nacht bereit.' + q(*DAEM)))

# 2 – Kalender
b.append(H2('kalender', '📅 Das Jahr auf einen Blick (Dez. 2026 – Dez. 2027)', 'Das ganze Jahr auf einen Blick: Neumond, Vollmond, Planeten, Sternschnuppen und Milchstraße – darunter die Einzelheiten. Alle Zeiten Ortszeit, berechnet für die Obere Firstalm.'))
b.append(JAHR_HTML)
b.append(GRID([
 CARD('sofi-2027', 'Partielle Sonnenfinsternis', '2. August 2027',
      'In Deutschland ist am 2. August 2027 eine partielle Sonnenfinsternis zu sehen, deutlich geringer als im August 2026; total ist sie in Teilen Spaniens, Nordafrikas und Arabiens.' + q(*ZDF),
      [('Obere Firstalm (berechnet)', f'Maximum gegen {lokal(tmax, True)} Uhr MESZ, rund {bedeckung} % der Sonnenfläche bedeckt, Sonne etwa {salt:.0f}° hoch'),
       ('Wichtig', 'Nie ohne zertifizierte Sonnenfinsternis-Brille oder Sonnenfilter in die Sonne schauen – auch nicht bei teilweiser Bedeckung')], icon='🌘'),
 CARD('mofi-2027', 'Halbschatten-Mondfinsternis', '20. Februar 2027',
      'Die nächste in Deutschland sichtbare Mondfinsternis am 20. Februar 2027 (Maximum 23:14 Uhr) ist nur eine Halbschattenfinsternis – mit bloßem Auge kaum zu bemerken. Die nächste totale folgt erst am 31. Dezember 2028.' + q(*MOFI),
      [], icon='🌕'),
]))


b.append(H2('planeten', '🪐 Planeten-Kalender Dezember 2026 – Dezember 2027', 'Wann welcher Planet am Nachthimmel steht (eigene Berechnung für die Alm).'))
b.append(TAB(['Monat', 'Venus', 'Mars', 'Jupiter', 'Saturn'], PLANETEN))
b.append(P('<small>Gezählt wird, wenn der Planet mehr als 10° über dem Horizont steht und die Sonne mehr als 6° darunter. „Abend“ heißt: in der ersten Hälfte der Nacht sichtbar, „Morgen“: in der zweiten, „Nacht“: beides, „–“: nicht sichtbar. Je Monat sind vier Tage ausgewertet (der 1., 8., 15. und 22.); wechseln die Werte, stehen beide da. Merkur steht nur tief in der Dämmerung und fehlt hier. Freier Horizont angenommen; Berge im Süden verdecken tiefe Planeten.</small>'))
b.append(H2('meteore', '☄️ Sternschnuppen-Kalender', 'Die großen Meteorströme bis Ende 2027: wann das Maximum ist und ob der Mond stört.'))
METEORE = _meteore()
b.append('<div data-zeitliste>' + TAB(['Strom', 'Beste Nacht', 'ZHR (IMO)', 'Mond beleuchtet', 'Mond über dem Horizont (22–6 Uhr)', 'Einschätzung'], METEORE) + '</div>')
b.append(P('Die Geminiden im Dezember 2026 haben gute Bedingungen: Der Mond ist eine zunehmende Sichel und geht früh am Abend unter.' + q(*GEM) + q(*RMG)
           + ' Bei den Perseiden 2027 stört der Mond in der ersten Nachthälfte; nach seinem Untergang bleiben bis zur Morgendämmerung gut zwei dunkle Stunden (berechnet). Die Geminiden 2027 fallen auf Vollmond – ein schlechtes Jahr für sie.'))
b.append(P('<small>Maximum und ZHR laut Kalender der International Meteor Organization. Die ZHR ist eine Rechengröße für ideale Bedingungen mit dem Radianten im Zenit; tatsächlich sieht man meist deutlich weniger. Mond: eigene Berechnung (PyEphem) für die Obere Firstalm, Beleuchtung um 22 Uhr. Bei einem Maximum am Tag ist die Nacht angegeben, die dem Maximum am nächsten liegt; die Nacht davor oder danach lohnt sich oft genauso. * Bei diesen Strömen steht der Radiant von hier aus tief im Süden, man sieht also nur wenige.</small>'))
b.append(H2('mondphasen', '🌙 Mondphasen bis Ende 2027', 'Rund um Neumond ist der Himmel am dunkelsten; um Vollmond lohnt sich eher eine Mondschein-Wanderung.'))
b.append('<div data-zeitliste>' + TAB(['Monat', 'Mondphasen (Datum, Ortszeit)'], _mondphasen()) + '</div>')
b.append(P('<small>Eigene Berechnung mit PyEphem; Daten in mitteleuropäischer Zeit bzw. Sommerzeit.</small>'))
# 3 – Milchstraße
b.append(H2('milchstrasse', '✨ Die Milchstraße über den Bergen', 'Das helle Zentrum der Milchstraße steht bei uns immer tief im Süden.'))
b.append(P('Unter dunklem Himmel zieht sich die Milchstraße in jeder Jahreszeit über den Himmel; ihren hellsten Teil, das Zentrum im Schützen, bekommt man aber nur zwischen Frühjahr und Herbst zu sehen.' + q(*MS)
           + ' Von der Oberen Firstalm aus steigt das galaktische Zentrum höchstens rund 13° über den Südhorizont – die Berge im Süden müssen also niedrig genug sein (berechnet):'))
b.append(TAB(['Monatsmitte 2027', 'Höchster Stand des Zentrums in der astronomischen Nacht', 'Uhrzeit'],
             [(MON[m - 1], (f'{h:.0f}°' if h > 0 else 'unter dem Horizont'), z) for m, h, z in zentrum]))

# 4 – Ausrüstung
b.append(H2('ausruestung', '🔭 Ausrüstung: weniger ist mehr', 'Das erste Instrument sollte ein Fernglas sein, kein Teleskop.'))
b.append(GRID([
 CARD('fernglas', 'Fernglas 10×50', 'der ehrliche Einstieg',
      'Wer ohne Stativ in den Himmel schauen will, greift am besten zum 10×50: Es bündelt viel Licht (Austrittspupille 5 mm), zeigt ein weites Feld von fast 7° und wiegt meist noch unter einem Kilo.' + q(*FG),
      [('Was du siehst', 'Andromedagalaxie als länglicher Fleck, Orionnebel als neblige Aufhellung um drei Sterne' + q(*FG)),
       ('Warum Fernglas', 'aufrechtes Bild, großes Gesichtsfeld, freihändig – ideal zum Aufsuchen am Himmel' + q(*SPF))], icon='🔭'),
 CARD('kleidung', 'Warm anziehen', 'auch im Sommer',
      'Wer still steht und nach oben schaut, kühlt am Berg schnell aus. Wie man dafür richtig schichtet, steht in unserem <a href="/content/layering/index.html">Layering-Ratgeber</a>.',
      [('Licht', 'Stirnlampe mit gedimmtem Rotlicht, damit die Dunkelanpassung erhalten bleibt' + q(*ASTR))], icon='🧥'),
]))
b.append(AFF([('Fernglas 10×50', 'fernglas+10x50'), ('Fernglas-Stativadapter', 'fernglas+stativadapter'), ('Stirnlampe mit Rotlicht', 'stirnlampe+rotlicht'), ('Drehbare Sternkarte', 'drehbare+sternkarte'), ('Sternatlas', 'sternatlas'), ('Campingstuhl mit Rückenlehne', 'campingstuhl+hohe+rueckenlehne'), ('Isolierflasche', 'isolierflasche+1+liter'), ('Handwärmer', 'handwaermer')]))

# 5 – Fotografieren
b.append(H2('foto', '📸 Milchstraße fotografieren', 'Kamera auf Stativ, lichtstarkes Weitwinkel, mondlose Nacht.'))
b.append(UL(['Belichtung 10 bis 20 Sekunden mit lichtstarkem Weitwinkel, in einer mondlosen Nacht fern der Städte' + q(*MS),
             'Weitwinkel 14–24 mm (Vollformat) bzw. 10–16 mm (APS-C), Blende f/2.8 oder offener' + q(*MS),
             'Manueller Modus, offene Blende, ISO 1600 bis 3200' + q(*EINST),
             '500er-Regel: 500 ÷ (Brennweite × Crop-Faktor) = maximale Belichtung in Sekunden – für heutige hochauflösende Sensoren meist zu großzügig; die NPF-Regel ist strenger. Bei 14 mm und f/2.8 sind meist 15 bis 20 Sekunden drin' + q(*ZR)]))

b.append('<div id="kamera-rechner" style="background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;margin:12px 0;"><strong style="color:#14532d;">🧮 Belichtungs-Rechner: Wie lange, bevor Sterne zu Strichen werden?</strong>'
         '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin-top:8px;">'
         '<label style="font-size:.82rem;color:#334155;">Sensor<br><select id="kr-sensor" style="width:100%;padding:7px;border-radius:8px;border:1px solid #94a3b8;"><option value="36|1|1.5">Vollformat</option><option value="23.5|1.5|1.5" selected>APS-C (Faktor 1,5)</option><option value="22.3|1.6|1.5">APS-C Canon (Faktor 1,6)</option><option value="17.3|2|1.333">Micro Four Thirds</option></select></label>'
         '<label style="font-size:.82rem;color:#334155;">Megapixel<br><input id="kr-mp" type="number" min="6" max="100" value="24" style="width:100%;padding:7px;border-radius:8px;border:1px solid #94a3b8;"></label>'
         '<label style="font-size:.82rem;color:#334155;">Brennweite (mm, am Objektiv)<br><input id="kr-f" type="number" min="7" max="200" value="16" style="width:100%;padding:7px;border-radius:8px;border:1px solid #94a3b8;"></label>'
         '<label style="font-size:.82rem;color:#334155;">Blende f/<br><input id="kr-n" type="number" min="1" max="8" step="0.1" value="2.8" style="width:100%;padding:7px;border-radius:8px;border:1px solid #94a3b8;"></label></div>'
         '<div id="kr-out" style="margin-top:8px;font-size:.95rem;color:#1f2933;"></div>'
         '<small style="color:#4b5563;">500er-Regel: 500 ÷ (Brennweite × Crop-Faktor). NPF-Regel in der vereinfachten Form (35 × Blende + 30 × Pixelgröße in µm) ÷ Brennweite; die Pixelgröße wird aus Sensorbreite und Megapixeln geschätzt.' + q(*NPF) + q(*ZR) + ' Gilt nicht für Handys mit Nachtmodus: die stapeln viele kurze Aufnahmen.</small></div>'
         '<script>(function(){function $(i){return document.getElementById(i)}function r(){var s=$("kr-sensor").value.split("|"),b=+s[0],c=+s[1],ar=+s[2],mp=+$("kr-mp").value,f=+$("kr-f").value,n=+$("kr-n").value;if(!(mp>0&&f>0&&n>0)){$("kr-out").textContent="";return}var px=Math.sqrt(mp*1e6*ar),p=b*1000/px,t5=500/(f*c),tn=(35*n+30*p)/f;$("kr-out").innerHTML="500er-Regel: <strong>"+t5.toFixed(0)+" s</strong> · NPF-Regel (strenger): <strong>"+tn.toFixed(0)+" s</strong> <span style=\\"color:#4b5563;font-size:.85rem\\">(Pixelgröße ca. "+p.toFixed(1).replace(".",",")+" µm)</span>"}["kr-sensor","kr-mp","kr-f","kr-n"].forEach(function(i){$(i).addEventListener("input",r)});r()})();</script>')
# 6 – Orte
b.append(AFF([('Stabiles Fotostativ', 'fotostativ+stabil'), ('Lichtstarkes Weitwinkel (z. B. 14 mm f/2.8)', 'weitwinkel+objektiv+14mm+f2.8'), ('Objektivheizung gegen Tau', 'objektivheizung+tauschutz'), ('Kabel-/Funkauslöser', 'fernausloeser+kamera'), ('Ersatzakkus', 'kamera+ersatzakku')]))
GPX = ('Google Store: Fotos von Mond und Sternen mit Night Sight (Pixel)', 'https://store.google.com/us/magazine/astrophotography-how-to-take-photos-of-the-moon-and-stars?hl=en-US&pli=1')
GPX2 = ('Google Store: Astrofotografie mit dem Pixel (Nachtsicht, ruhende Kamera)', 'https://store.google.com/intl/de/ideas/articles/astrophotography-with-pixel-fold/')
SAM1 = ('Samsung Support: Professionelle Fotografie mit der Expert RAW-App', 'https://www.samsung.com/sa_en/support/mobile-devices/professional-photography-with-galaxy-expert-raw-app/')
SAM2 = ('Samsung Community (CamCyclopedia): Astrophotography', 'https://r2.community.samsung.com/t5/CamCyclopedia/Astrophotography/ba-p/13150695')
b.append(H2('handy-foto', '📱 Nachtaufnahmen mit dem Handy', 'Was die Hersteller selbst empfehlen, und was bei meinen Bildern schiefging.'))
b.append(UL(['<b>Handy nicht in der Hand halten.</b> Stativ oder eine feste Fläche; die Hersteller beschreiben ihre Sternenmodi mit aufgestelltem Gerät' + q(*GPX) + q(*SAM2),
             '<b>Pixel:</b> Die Nachtsicht-Funktion schaltet den Astro-Modus automatisch ein, wenn die Kamera ruhig steht und es dunkel ist; die Aufnahme dauert mehrere Minuten' + q(*GPX2),
             '<b>Samsung Galaxy:</b> Mit der kostenlosen App Expert RAW aus dem Galaxy Store gibt es einen Astrofoto-Modus (ab Galaxy S20, laut Samsung nicht auf jedem Modell). Alternativ der Nachtmodus oder der Pro-Modus der Kamera-App' + q(*SAM1) + q(*SAM2),
             '<b>Vorher planen:</b> Wetter und Mondphase prüfen, einen dunklen Ort suchen und einen Vordergrund für den Maßstab einplanen' + q(*GPX),
             '<b>Mit Licht sparsam sein:</b> Für den Vordergrund reichen kleine Stirn- oder Campinglampen' + q(*GPX)]))
b.append(P('Bei einem Teil meiner Aufnahmen vom Dezember ziehen die Sterne Striche oder sind unscharf. Das deutet darauf hin, dass sich das Handy während der Belichtung bewegt hat oder die Belichtung zu lang war. Außerdem gilt: Eine Langzeitbelichtung zeigt mehr, als das Auge sieht' + q(*GPX) + '. Ein Foto ist deshalb kein Maß dafür, wie dunkel der Himmel wirklich ist.'))

DSP = ('DarkSky International & IES: Five Principles for Responsible Outdoor Lighting (2020, aktualisiert 2023)', 'https://darksky.org/resources/guides-and-how-tos/lighting-principles/')
BNS11A = ('Bayerisches Naturschutzgesetz, Art. 11a – Himmelstrahler und Beleuchtungsanlagen', 'https://www.gesetze-bayern.de/Content/Document/BayNatSchG-11a')
NBGL = ('Stadt Nürnberg, Umweltamt: Merkblatt Lichtverschmutzung (PDF)', 'https://www.nuernberg.de/imperia/md/umweltamt/dokumente/tiere_pflanzen/merkblatt_lichtverschmutzung_200124.pdf')
MSR = ('mondscheinrodeln.de – Seite der Oberen Firstalm: Öffnungszeiten und Regeln der Rodelbahn', 'https://mondscheinrodeln.de/')
SOSALP = ('DAV: Notfall-App SOS EU ALP', 'https://www.alpenverein.de/artikel/notfall-app-sos-eu-alp_69098d79-169b-40df-8bca-daa419eeced6')
b.append(H2('sicher-nachts', '🔦 Nachts unterwegs: Rückweg, Sicherheit, Packliste', 'Ein Sternenabend am Berg ist schön – und ein Ausflug ins Dunkle. Das gehört dazu.'))
b.append(UL([
    '<strong>Rodelbahn:</strong> Außerhalb der Öffnungszeiten ist Rodeln verboten, weil die Bahn dann präpariert wird – also auch zu Fuß am Rand gehen und auf Pistenfahrzeuge achten.' + q(*MSR),
    '<strong>Rückweg vorher klären:</strong> Wer nicht oben übernachtet, plant den Abstieg zum Spitzingsattel (rund 30–40 Minuten) vor dem Beobachten ein – nicht erst, wenn alle müde und durchgefroren sind.',
    '<strong>Auf den Wegen bleiben:</strong> Im Winter sind Teile des Rotwandgebiets <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiet</a>. Für den Himmel reicht ein Platz direkt an der Alm oder am Weg.',
    '<strong>Notruf 112</strong> funktioniert in jedem verfügbaren Netz. Die App „SOS EU ALP“ übermittelt in Bayern, Tirol und Südtirol beim Notruf deinen Standort.' + q(*SOSALP),
    '<strong>Kälte:</strong> Beim Stehen kühlt man schnell aus, auch nach einem warmen Aufstieg. Handy und Ersatzakku am Körper tragen – Kälte leert Akkus.',
]))
b.append(BOX('<strong>🎒 Packliste für einen Sternenabend:</strong> Stirnlampe mit Rotlicht · Grödel für die vereiste Bahn · warme Jacke, Mütze, Handschuhe zum Wechseln · Isomatte oder Sitzkissen · Thermoskanne mit heißem Tee · Fernglas (10×50) · Stativ oder Handy-Halterung · Ersatzakku · Rettungsdecke. '
             'Die Rotlicht-Lampe schont die Dunkelanpassung der Augen – auch die der anderen.', '#eef2ff', '#4338ca'))

b.append(H2('licht', '💡 Gutes Außenlicht – was jede Hütte und jedes Haus tun kann', 'Ein klarer Himmel ist noch kein dunkler Himmel. Ob die Sterne sichtbar bleiben, entscheidet auch die Beleuchtung vor Ort.'))
b.append(P('DarkSky International und der Verband der Lichtplaner IES haben fünf Grundsätze für verantwortungsvolles Außenlicht formuliert.' + q(*DSP) + ' Sinngemäß:'))
b.append(TAB(['Grundsatz', 'Was das konkret heißt'], [
    ['1. Nur wenn nötig', 'Jede Lampe braucht einen klaren Zweck. Was niemand braucht, bleibt aus.'],
    ['2. Gezielt', 'Abgeschirmte Leuchten, die nur nach unten strahlen – kein Licht in den Himmel oder ins Nachbargrundstück.'],
    ['3. So schwach wie möglich', 'Die niedrigste Helligkeit, die ausreicht. Helle Flächen wie Schnee werfen zusätzlich Licht nach oben.'],
    ['4. Gesteuert', 'Zeitschaltuhr oder Bewegungsmelder: an, wenn jemand da ist, sonst gedimmt oder aus.'],
    ['5. Warmes Licht', 'Warmweiße Leuchtmittel mit möglichst wenig Blauanteil.'],
]))
b.append(P('<strong>Was in der Praxis schon viel bringt</strong> – oft mit wenig Geld, so wurde es zum Beispiel bei einem Sternenpark-Antrag in den Bayerischen Alpen Haus für Haus gemacht:' + q(*WIN)))
b.append(UL([
    'Strahler so neigen, dass sie waagrecht oder nach unten zeigen – nicht schräg in die Landschaft.',
    'In unten offene Laternen LED-Reflektorlampen oder Lampen mit verspiegelter Kuppe schrauben: Dann fällt das Licht nach unten statt zur Seite.',
    'Helle Leuchtmittel gegen warmweiße LED mit höchstens 3000 K und unter 500 Lumen tauschen; was heller ist, sollte voll abgeschirmt sein.',
    'Seitlich strahlende Gläser teilweise lichtdicht abkleben, beleuchtete Schaukästen dimmen.',
    'Bewegungsmelder kürzer und weniger empfindlich einstellen – und Lampen, die niemand braucht, abschalten oder abbauen.',
]))
b.append(BOX('<strong>Mitmachen:</strong> Bei der Aktion <a href="https://www.22uhr.net/" target="_blank" rel="noopener">„22 Uhr – Licht aus“</a> schalten Betriebe ihre Werbe- und Schaufensterbeleuchtung spätestens um 22 Uhr ab.' + q(*PDN22)
             + ' Einmal im Jahr ruft dieselbe Initiative zur „Earth Night“ auf: eine Nacht lang alles Außenlicht aus, das nicht der Sicherheit dient – drinnen reicht es, Rollos und Vorhänge zu schließen.' + q(*EARTHN)
             + ' Für zu Hause gilt das Einfachste zuerst: Gartenbeleuchtung, die niemand braucht, gar nicht erst einschalten.', '#ecfdf5', '#047857'))
b.append(P('🎧 <strong>Zum Hören:</strong> Bayern 1, „Blaue Couch“ vom 1. April 2025 (37 Min.) – der Physiker Manuel Philipp über Sterne und Lichtverschmutzung. <a href="https://www.ardsounds.de/sendung/blaue-couch/urn:ard:show:a42d1ea0b4a07053/" target="_blank" rel="noopener">Blaue Couch in ARD Sounds</a>'))
b.append(P('In Bayern gibt es dazu klare Regeln: Himmelstrahler sind verboten, und künstliches Licht im Außenbereich soll Insekten nicht schaden.' + q(*BNS11A)
           + ' Fassaden öffentlicher Gebäude dürfen nach 23 Uhr nicht mehr angestrahlt werden.' + q(*LEIT)
           + ' Weniger Licht hilft nicht nur dem Himmel, sondern auch nachtaktiven Tieren wie Insekten, Fledermäusen und Zugvögeln.' + q(*NBGL)))
b.append(P('Wie groß der Effekt sein kann, zeigt eine viel zitierte Schätzung: An einer einzigen Straßenlaterne sterben in einer Sommernacht im Schnitt rund 150 Insekten – hochgerechnet auf die knapp sieben Millionen Straßenlampen in Deutschland wären das über eine Milliarde pro Nacht. Das ist eine Hochrechnung, keine Zählung.' + q(*WUAW)
           + ' Auch Glühwürmchen leiden: In einem Laborversuch fanden die Männchen die leuchtenden Weibchen bei weißem Licht in Straßenlaternen-Helligkeit deutlich schlechter.' + q(*GLUEH) + ' Rund um die Obere Firstalm gibt es noch reichlich Glühwürmchen – eigene Beobachtung von uns, die hier leben und arbeiten.'))
b.append(P('Wie hell der Himmel laut Satellitenmodell ist und wo die Grenzen solcher Karten liegen: <a href="#satellit">Was Satelliten zeigen</a>.'))

b.append(H2('projekt', '🔭 Unser Weg zu einem geschützten Nachthimmel', 'Was wir vorhaben, was schon passiert ist – und was (noch) nicht.'))
b.append(P('Langfristig möchten wir den Nachthimmel an der Oberen Firstalm schützen und das auch nachweisen können. Eine Website allein reicht dafür nicht: Entscheidend sind Messwerte, gute Beleuchtung vor Ort und Partner in der Region. Hier steht der ehrliche Stand.'))
b.append(P('Wie so ein Weg aussehen kann, zeigt ein öffentlich einsehbarer Antrag aus Bayern: Zuerst stimmten die Grundeigentümer (eine Almgenossenschaft) zu, danach beschloss die Gemeinde Lichtregeln. Rund eineinhalb Jahre lang wurde regelmäßig gemessen, alle 240 Außenleuchten wurden Haus für Haus erfasst und großteils mit einfachen Mitteln umgerüstet – am Ende entsprachen mindestens 92 % den Vorgaben. Dazu kamen regelmäßige Sternführungen und Unterstützerbriefe aus der Region.' + q(*WIN)))
b.append(TAB(['Schritt', 'Stand'], [
    ['✅ Idee und Informationsseite', 'Diese Seite, das Infoblatt und die Sternenjagd für Kinder gibt es.'],
    ['⏳ Messen', 'Ein Messgerät für die Himmelshelligkeit (Sky Quality Meter) ist beschafft bzw. unterwegs. Danach messen wir regelmäßig nach einem festen Protokoll – immer mit Datum, Uhrzeit, Mond und Bewölkung.'],
    ['⏳ Licht an der Alm erfassen', 'Alle Außenleuchten aufnehmen und prüfen, was sich nach den fünf Grundsätzen oben verbessern lässt.'],
    ['⏳ Austausch mit Fachleuten', 'Erste Kontakte zu Fachleuten für Lichtverschmutzung gibt es; einen Zwischenstand mit Messwerten wollen wir im März 2027 vorlegen.'],
    ['○ Messung und Modell vergleichen', 'Unsere Messreihen neben den Satellitenmodell-Wert stellen (siehe <a href="#satellit">Was Satelliten zeigen</a>).'],
    ['○ Programm wählen', 'Ob und welche Anerkennung passt – zum Beispiel ein Programm für einzelne Unterkünfte oder für ein ganzes Gebiet –, entscheiden erst die Messwerte.'],
    ['○ Antrag / Anerkennung', 'Gibt es noch nicht. Ein Antrag und eine Auszeichnung sind zwei verschiedene Dinge – wir schreiben hier nur, was tatsächlich erreicht ist.'],
]))
b.append(P('<small>Die Messwerte veröffentlichen wir hier, sobald es genug davon gibt – einzelne Messungen sagen wenig, erst eine Reihe über viele Nächte ist aussagekräftig.</small>'))

from abend_box import ABEND
b.append(ABEND('sterne'))
b.append(H2('zum-mitnehmen', '🖨️ Zum Mitnehmen', 'Für die Zimmer und den Rucksack.'))
b.append(UL(['<a href="/downloads/sternenhimmel-infoblatt.pdf">Infoblatt als PDF</a>: wann, wohin, was anziehen, Rücksicht auf Wildtiere, mit QR-Code zu dieser Seite.',
             '<a href="/content/sternenhimmel/sternenjagd.html">Sternenjagd für Kinder</a>: Suchaufgaben zum Ausdrucken.']))
b.append(H2('orte', '📍 Wo man in Bayern noch mehr sieht', 'Drei Gebiete in Bayern sind von DarkSky International als Sternenpark anerkannt – dazu eine Sternwarte in München.'))
b.append(GRID([
 CARD('winklmoos', 'Sternenpark Winklmoos-Alm', 'Reit im Winkl · Chiemgau',
      'Seit 2018 International Dark Sky Park – der erste in den Alpen und der vierte in Deutschland.' + q(*IDA) + q(*RIW),
      [('Führungen', 'im Sommer öffentliche Sternführungen mit dem Physiker Manuel Philipp, Termine bei der Tourist-Info Reit im Winkl' + q(*RIW)),
       ('Rundweg', 'Sternenpark-Rundweg ab Parkplatz Winklmoos-Alm, 1,6 km' + q(*RUND))], icon='🌌'),
 CARD('rhoen', 'Sternenpark Rhön', 'Biosphärenreservat Rhön · Bayern, Hessen, Thüringen',
      'Seit 2014 International Dark Sky Reserve, eines der ersten in Deutschland. Die dunkle Kernzone besteht aus drei getrennten Gebieten.' + q(*RHOEN), [], icon='🌌'),
 CARD('bayerischer-wald', 'Sternenpark Bayerischer Wald', 'Naturpark und Nationalpark Bayerischer Wald',
      'Seit 2025 International Dark Sky Reserve, rund 940 km² an der Grenze zu Tschechien.' + q(*BAYWALD), [], icon='🌌'),
 CARD('volkssternwarte', 'Bayerische Volkssternwarte', 'München, Rosenheimer Str. 145h',
      'Mit zwei Spiegel- und zwei Linsenteleskopen, Planetarium und regelmäßigen Abendführungen – geöffnet nur zu Führungen und Sonderveranstaltungen.' + q(*VSW) + q(*VSW2),
      [], icon='🏛️'),
]))
b.append(BOX('<strong>Rücksicht in der Nacht:</strong> Im Winter sind Wildtiere wie die Raufußhühner auf Ruhe angewiesen – nachts bitte auf Wegen und freien Flächen bleiben. Mehr dazu auf unserer Seite <a href="/content/fauna/index.html#raufusshuehner">Tierwelt</a>. Und vor jeder Nacht am Berg: <a href="/wetter-webcams.html">Wetter prüfen</a>.', '#eef2ff', '#4338ca'))
b.append(q.liste())

# ---- Gliederung in aufklappbare Kapitel (nichts entfernt, nur gruppiert) ----
# Abschnitte (Sprungmarken der alten Abschnitte bleiben als Unterüberschriften erhalten)
ABSCHNITTE = {
    'himmelskarte': ('🗺️ Himmelskarten: ganzer Himmel und Blick in eine Richtung', 'Zwei Karten für jetzt: rund den ganzen Himmel, darunter der Blick über die Berge.', ['sternkarte', 'ausblick']),
    'unsere-naechte': ('📷 Unsere Nächte an der Firstalm', 'Eigene Fotos und unser Beobachtungstagebuch – nur, was wir selbst gesehen haben.', ['eigene-fotos', 'tagebuch']),
    'kalender-details': ('📋 Die Einzelheiten zum Kalender', 'Alle Tabellen zum Aufklappen – für alle, die es genau wissen wollen.', ['mondphasen', 'planeten', 'meteore', 'nacht']),
    'was-man-sieht': ('⭐ Was man hier oben sieht', 'Erst mit bloßem Auge, dann Schritt für Schritt die Sternbilder.', ['nachthimmel', 'sternbilder', 'milchstrasse', 'ueberfluege', 'polarlicht']),
    'ausruestung-fotos': ('📸 Ausrüstung &amp; Fotos', 'Weniger ist mehr: erst Fernglas und Handy, dann Kamera.', ['ausruestung', 'handy-foto', 'foto']),
    'unterwegs': ('🔦 Nachts unterwegs', 'Rückweg, Sicherheit, Packliste – und was du mitnehmen kannst.', ['sicher-nachts', 'zum-mitnehmen']),
    'wie-dunkel': ('🌌 Wie dunkel ist es hier – und wie misst man das?', 'Unsere ehrliche Einschätzung, was Satelliten zeigen, und wie du selbst misst.', ['dunkel', 'satellit', 'messen']),
    'licht-projekt': ('💡 Gutes Licht und unser Ziel', 'Was jede Hütte tun kann – und wo wir mit dem Nachtschutz stehen.', ['licht', 'projekt']),
}
KAPITEL = [
    ('k-unsere', '📷 Unsere Nächte', 'Eigene Fotos und Beobachtungstagebuch von der Alm', ['unsere-naechte'], True),
    ('k-heute', '🔭 Heute Nacht', 'Live-Prognose Stunde für Stunde, Himmelskarten', ['heute', 'himmelskarte'], True),
    ('k-planen', '📅 Kalender', 'Das Jahr auf einen Blick: Mond, Planeten, Sternschnuppen, Milchstraße, Finsternisse', ['kalender', 'kalender-details'], False),
    ('k-sehen', '⭐ Beobachten &amp; fotografieren', 'Was man sieht, Sternbilder, Milchstraße, ISS, Polarlicht, Fernglas, Handy- und Kamerafotos', ['was-man-sieht', 'ausruestung-fotos'], False),
    ('k-unterwegs', '🔦 Unterwegs', 'Rückweg und Packliste, Abend an der Alm, Infoblatt, Sternenparks in Bayern', ['unterwegs', 'abend', 'orte'], False),
    ('k-dunkel', '🌌 Nachtschutz an der Firstalm', 'Wie dunkel es ist, Satellitendaten, selbst messen, gutes Licht, unser Ziel', ['wie-dunkel', 'licht-projekt'], False),
]
_kopf, _chunks, _akt = [], {}, None
for _x in b:
    _m = re.match(r'<h2 id="([^"]+)"', _x)
    if _m: _akt = _m.group(1); _chunks[_akt] = [_x]; continue
    if 'id="abend"' in _x: _chunks['abend'] = [_x]; continue
    (_chunks[_akt] if _akt else _kopf).append(_x)
def _zu_h3(chunk):
    h = chunk[0]
    m = re.match(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>(.*)', h, re.S)
    if not m: return chunk
    sub = re.sub(r'^<p style="[^"]*">', '<p style="color:#4b5563;margin:0 0 10px;line-height:1.55;font-size:.93rem;">', m.group(3))
    return [f'<h3 id="{m.group(1)}" style="color:#1e1b4b;margin:30px 0 6px;scroll-margin-top:140px;font-size:1.13rem;border-left:4px solid #6366f1;padding-left:10px;">{m.group(2)}</h3>' + sub] + chunk[1:]
for _neu, (_t, _sub, _alt) in ABSCHNITTE.items():
    _pills = []
    for _i in _alt:
        _m3 = re.match(r'<h2 id="[^"]+"[^>]*>(.*?)</h2>', (_chunks.get(_i) or [''])[0])
        if _m3: _pills.append(f'<a href="#{_i}" style="display:inline-block;background:#fff;color:#3730a3;border:1px solid #c7d2fe;border-radius:999px;padding:4px 10px;margin:3px 4px 3px 0;font-size:.8rem;text-decoration:none;">{_m3.group(1)}</a>')
    _neuchunk = [H2(_neu, _t, _sub) + ('<div style="margin:0 0 6px;">' + ''.join(_pills) + '</div>' if len(_pills) > 1 and _neu != 'kalender-details' else '')]
    for _i in _alt:
        assert _i in _chunks, f'fehlt: {_i}'
        _teil = _zu_h3(_chunks.pop(_i))
        if _neu == 'kalender-details':
            _mh = re.match(r'<h3 id="([^"]+)"[^>]*>(.*?)</h3>(.*)', _teil[0], re.S)
            _teil = [f'<details class="unter" id="{_mh.group(1)}" style="margin:10px 0;border:1px solid #c7d2fe;border-radius:12px;background:#fafaff;scroll-margin-top:140px;">'
                     f'<summary style="cursor:pointer;padding:11px 14px;font-weight:700;color:#1e1b4b;">{_mh.group(2)}</summary><div style="padding:0 12px 10px;">' + _mh.group(3)] + _teil[1:] + ['</div></details>']
        _neuchunk += _teil
    _chunks[_neu] = _neuchunk
_alle = [i for k in KAPITEL for i in k[3]]
_rest = [k for k in _chunks if k not in _alle]
assert set(_rest) <= {'quellen'}, f'Nicht zugeordnete Abschnitte: {_rest}'
_html = list(_kopf)
_html.append('<div style="display:flex;justify-content:flex-end;gap:8px;margin:8px 0 4px;">'
             '<button type="button" id="k-alle" style="padding:6px 12px;border-radius:8px;border:1px solid #1e3a8a;background:#fff;color:#1e3a8a;font-weight:700;cursor:pointer;font-size:.85rem;">Alle Kapitel aufklappen</button></div>')
for _id, _t, _inhalt, _ids, _offen in KAPITEL:
    _html.append(f'<details class="kapitel" id="{_id}"{" open" if _offen else ""} style="margin:12px 0;border:1px solid #c7d2fe;border-radius:14px;background:#fff;scroll-margin-top:140px;">'
                 f'<summary style="cursor:pointer;list-style:none;padding:14px 16px;background:#1e1b4b;color:#fff;border-radius:13px;display:flex;align-items:center;gap:10px;">'
                 f'<span style="flex:1;"><span style="font-size:1.15rem;font-weight:800;display:block;">{_t}</span><span style="font-size:.84rem;color:#c7d2fe;">{_inhalt}</span></span>'
                 f'<span class="k-pfeil" aria-hidden="true" style="font-size:1.2rem;">▾</span></summary><div style="padding:0 14px 14px;">')
    _sprung = []
    for _i in _ids:
        _m2 = re.match(r'<h2 id="[^"]+"[^>]*>(.*?)</h2>', (_chunks.get(_i) or [''])[0])
        if _m2: _sprung.append(f'<a href="#{_i}" style="display:inline-block;background:#eef2ff;color:#1e1b4b;border:1px solid #c7d2fe;border-radius:999px;padding:5px 11px;margin:3px 4px 3px 0;font-size:.84rem;font-weight:600;text-decoration:none;">{_m2.group(1)}</a>')
    if len(_sprung) > 1: _html.append('<div style="margin:12px 0 0;"><span style="font-size:.8rem;color:#4b5563;margin-right:4px;">In diesem Kapitel:</span>' + ''.join(_sprung) + '</div>')
    for _i in _ids: _html.extend(_chunks.get(_i, []))
    _html.append('</div></details>')
for _i in _rest: _html.extend(_chunks[_i])
_html.append('<style>details.kapitel>summary::-webkit-details-marker{display:none}details.kapitel:not([open])>summary{border-radius:13px}details.kapitel>div>h2:first-child{margin-top:16px!important}'
             'details.kapitel:not([open]) .k-pfeil{transform:rotate(-90deg)}@media print{details.kapitel>div{display:block!important}}</style>'
             '<script>(function(){function oeffne(h){if(!h)return;var el=document.getElementById(decodeURIComponent(h.slice(1)));if(!el)return;var d=el.tagName==="DETAILS"?el:el.closest("details");'
             'while(d){d.open=true;d=d.parentElement&&d.parentElement.closest("details");}setTimeout(function(){el.scrollIntoView({block:"start"});},30);}'
             'window.addEventListener("hashchange",function(){oeffne(location.hash);});'
             'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href^=\\"#\\"]");if(a&&a.getAttribute("href").length>1){oeffne(a.getAttribute("href"));}});'
             'var k=document.getElementById("k-alle");if(k)k.addEventListener("click",function(){var ds=document.querySelectorAll("details.kapitel"),zu=[].some.call(ds,function(d){return!d.open});'
             '[].forEach.call(ds,function(d){d.open=zu;});k.textContent=zu?"Alle Kapitel zuklappen":"Alle Kapitel aufklappen";});'
             'window.addEventListener("beforeprint",function(){[].forEach.call(document.querySelectorAll("details.kapitel"),function(d){d.open=true;});});'
             'if(location.hash){oeffne(location.hash);var bew=0;["touchstart","wheel","keydown","mousedown"].forEach(function(e){addEventListener(e,function(){bew=1},{passive:true,once:true})});addEventListener("load",function(){[400,1500].forEach(function(ms){setTimeout(function(){if(!bew)oeffne(location.hash)},ms)})});}})();</script>')
b = _html
KNAV = [(k[0], k[1].replace('&amp;', '&')) for k in KAPITEL]

seite('content/sternenhimmel/index.html', 'Sternenhimmel über Spitzingsee und Mangfallgebirge',
      '🌌 Sternenhimmel über dem Spitzingsee',
      'Wie dunkel es hier wirklich ist, wann die Milchstraße steht, welche Nächte 2027 lohnen und was du dafür brauchst – mit Quellen und eigenen Berechnungen für die Obere Firstalm.',
      FIG('sternenhimmel-titel-1210.jpg', 'Sterne über einem verschneiten Hang auf der Oberen Firstalm', 'Sterne über dem Hang bei der Oberen Firstalm, 8. Dezember 2026, gegen 0:13 Uhr (Smartphone, mehrere Sekunden belichtet).'),
      KNAV + [('quellen', '📚 Quellen')],
      ''.join(b),
      'Sternenhimmel am Spitzingsee: Lichtverschmutzung ehrlich eingeordnet, Neumonde und Meteorströme 2027, Milchstraßen-Zentrum, Sonnenfinsternis 2.8.2027, Fernglas statt Teleskop, Sternenpark Winklmoos.',
      'Sternenhimmel', 'Weiter: <a href="/content/sternenhimmel/sonne-licht.html">Sonnenzeiten &amp; Alpenglühen</a> · <a href="/wetter-webcams.html">Wetter &amp; Webcams</a> · <a href="/content/layering/index.html">Layering</a> · <a href="/content/fauna/index.html">Tierwelt</a>')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
