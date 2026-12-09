#!/usr/bin/env python3
"""Sternenhimmel (content/sternenhimmel/index.html).
Himmelsdaten (Neumonde, Nachtlängen, Milchstraßen-Zentrum, Mond bei Meteorströmen, Sonnenfinsternis 2027)
werden hier mit PyEphem für die Obere Firstalm (47.6701 N, 11.8540 E, 1.375 m) berechnet – freier Horizont angenommen."""
import sys, math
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

b = []
# 0 – Eigene Beobachtung + Live-Box
b.append(P('Obere Firstalm (1.375 m): <a href="https://www.firstalm.de" target="_blank" rel="noopener"><strong>firstalm.de</strong></a>'))
b.append(H2('heute', '🔭 Heute Nacht am Himmel', 'Wird jeden Tag neu berechnet – Mond, Planeten, Sternschnuppen, Milchstraße.'))
b.append('<div id="himmel-heute" style="margin:6px 0 10px;"><noscript>Für die Live-Berechnung bitte JavaScript aktivieren.</noscript></div>'
         '<script src="/js/vendor/astronomy-2.1.19.min.js" defer></script><script src="/js/himmel-heute.js" defer></script>')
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
b.append(P('<small>Karte: <a href="https://github.com/ofrohn/d3-celestial" target="_blank" rel="noopener">D3-Celestial</a> von Olaf Frohn (BSD-3-Lizenz, <a href="/js/vendor/celestial/LICENSE" target="_blank">Lizenztext</a>; Hinweise zu d3 in der <a href="/js/vendor/celestial/NOTICE.txt" target="_blank">NOTICE</a>). Sterndaten nach XHIP (Hipparcos), Sternbild- und Planetendaten wie in D3-Celestial angegeben. Die Karte rechnet vollständig in deinem Browser, es werden keine Daten an Dritte gesendet und dein Standort wird nicht abgefragt.</small>'))
b.append(H2('eigene-fotos', '📷 Eigene Aufnahmen von der Firstalm', 'Dezember 2026, mit dem Smartphone. Zum Durchblättern nach links wischen.'))
b.append('<div style="display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;margin:10px 0;"><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-1.jpg" alt="Sternenhimmel über der Oberen Firstalm mit den Plejaden links oben" width="800" height="1732" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenfeld; links oben der Sternhaufen der Plejaden. Foto: Aysel Özhan.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-2.jpg" alt="Sternenfeld über der Oberen Firstalm mit einem hellen Stern" width="800" height="1732" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenfeld im Dezember 2026. Foto: Aysel Özhan.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-3.jpg" alt="Sternenfeld über der Oberen Firstalm mit Sternhaufen" width="800" height="1732" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Weiteres Sternenfeld, gleiche Nacht-Serie. Foto: Aysel Özhan.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-4.jpg" alt="Verschneiter Hang und Sternenhimmel mit Lichtschimmer am Horizont" width="800" height="1732" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Hang bei Nacht. Am Horizont ein Lichtschimmer; woher er kommt, habe ich nicht gemessen. Foto: Aysel Özhan.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-5.jpg" alt="Sternenfeld über der Oberen Firstalm, Sterne leicht unscharf" width="800" height="1421" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenfeld mit hellem Stern in der Bildmitte, 8. Dezember 2026, gegen 0:11 Uhr. Foto: Aysel Özhan.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-6.jpg" alt="Verschneiter Hang bei Nacht mit Sternen darüber" width="800" height="1421" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Verschneiter Hang, darüber Sterne; unten ein bläulicher Lichtfleck. 8. Dezember 2026, gegen 0:14 Uhr. Foto: Aysel Özhan.</figcaption></figure><figure style="margin:0;flex:0 0 min(78%,320px);scroll-snap-align:start;"><img src="/images/sternenhimmel-eigen-7.jpg" alt="Sternenhimmel über Fichten und verschneitem Hang auf der Oberen Firstalm" width="800" height="1421" loading="lazy" style="width:100%;height:auto;aspect-ratio:3/5;object-fit:cover;border-radius:10px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Sternenhimmel über Fichten und Schneehang, 8. Dezember 2026, gegen 0:14 Uhr. Foto: Aysel Özhan.</figcaption></figure></div>')
b.append(P('<small>Alle Bilder in dieser Reihe und das Titelbild sind Smartphone-Aufnahmen von Aysel Özhan von der Oberen Firstalm. Die Aufnahmen vom 8. Dezember 2026 (gegen 0:11 bis 0:14 Uhr Ortszeit) entstanden bei Neumond: Mond und Sonne standen nach Berechnung für die Alm weit unter dem Horizont (Mond etwa 65° darunter), es gab kein Mondlicht; am Boden lag Schnee. Das Handy belichtet mehrere Sekunden und verstärkt Helligkeit und Farben: Die Bilder zeigen, was am Himmel zu sehen ist, aber nicht, wie hell er in Zahlen ist und was das Auge direkt sieht. Die Sterne sind teils unscharf, weil nicht auf unendlich scharf gestellt war.</small>'))
b.append(H2('nachthimmel', '🌌 Der Nachthimmel über der Oberen Firstalm', 'Was ich hier oben in klaren Nächten sehe.'))
b.append(P('Auf der Oberen Firstalm gibt es nachts kaum künstliches Licht. Die Milchstraße ist hier in klaren Nächten kein besonderes Ereignis, sondern der Normalfall – man sieht sie, sobald man vor die Tür tritt.'))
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
b.append(FIG('sternenhimmel-banner-1.jpg','Sternenfeld über der Oberen Firstalm','Sternenfeld, 8. Dezember 2026, gegen 0:12 Uhr. Foto: Aysel Özhan.'))
b.append(H2('dunkel', '🌌 Wie dunkel ist es hier wirklich?', 'Ehrlich gesagt: dunkel genug für die Milchstraße – aber kein Sternenpark.'))
b.append(P('Über München liegt eine massive Lichtglocke; selbst vom Peißenberg aus sieht man sie deutlich, und auch Richtung Alpen ist dort viel künstliches Licht zu erkennen.' + q(*AZL)
           + ' Für den Spitzingsee heißt das: Der Blick nach Süden über die Berge ist der dunkelste, nach Norden Richtung Schliersee, Miesbach und München hellt der Horizont auf. Eine offizielle Messung der Himmelshelligkeit für den Spitzingsee haben wir nicht gefunden.'))
b.append(P('<strong>Meine Einschätzung, nicht gemessen:</strong> Nach meinem Seheindruck in klaren, mondlosen Nächten liegt der Himmel auf der Oberen Firstalm etwa bei <strong>Bortle-Klasse 3 bis 4</strong>. Die Bortle-Skala ist eine Sichtschätzung, keine Messung. Einen SQM-Wert in mag/arcsec² nenne ich bewusst nicht: Dafür braucht es ein kalibriertes Messgerät, und aus Smartphone-Fotos lässt er sich nicht ableiten. Ein Messgerät habe ich noch nicht; sobald es Messwerte gibt, stehen sie hier mit Datum und Bedingungen.'))
b.append(P('Laut bayerischem Umweltministerium kann inzwischen mehr als die Hälfte der Europäer die Milchstraße nicht mehr sehen; die Himmelshelligkeit nimmt in Europa um 5–6 % pro Jahr zu.' + q(*LEIT)
           + ' Bayern hat zwei Gesetze gegen Lichtverschmutzung, etwa zur Anstrahlung öffentlicher Gebäude.' + q(*ANL)))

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
b.append(H2('kalender', '📅 Himmelskalender Dezember 2026 – Dezember 2027', 'Neumond ist die beste Zeit für Milchstraße und Deep-Sky. Alle Zeiten in Ortszeit.'))
b.append(TAB(['Neumond (berechnet)', '', ''], [neumonde[i:i + 3] + [''] * (3 - len(neumonde[i:i + 3])) for i in range(0, len(neumonde), 3)]))
b.append(P('<strong>Sternschnuppen – und was der Mond dazu sagt</strong>'))
b.append(TAB(['Strom', 'Nacht', 'Mond beleuchtet (gegen Mitternacht)', 'Mond (berechnet)'], stroeme))
b.append(P('Die Geminiden im Dezember 2026 haben gute Bedingungen: Der Mond ist eine zunehmende Sichel und geht früh am Abend unter.' + q(*GEM) + q(*RMG)
           + ' Bei den Perseiden 2027 stört der Mond in der ersten Nachthälfte; nach seinem Untergang bleiben bis zur Morgendämmerung gut zwei dunkle Stunden (berechnet). Die Geminiden 2027 fallen auf Vollmond – ein schlechtes Jahr für sie.'))
b.append(GRID([
 CARD('sofi-2027', 'Partielle Sonnenfinsternis', '2. August 2027',
      'In Deutschland ist am 2. August 2027 eine partielle Sonnenfinsternis zu sehen, deutlich geringer als im August 2026; total ist sie in Teilen Spaniens, Nordafrikas und Arabiens.' + q(*ZDF),
      [('Obere Firstalm (berechnet)', f'Maximum gegen {lokal(tmax, True)} Uhr MESZ, rund {bedeckung} % der Sonnenfläche bedeckt, Sonne etwa {salt:.0f}° hoch'),
       ('Wichtig', 'Nie ohne zertifizierte Sonnenfinsternis-Brille oder Sonnenfilter in die Sonne schauen – auch nicht bei teilweiser Bedeckung')], icon='🌘'),
 CARD('mofi-2027', 'Halbschatten-Mondfinsternis', '20. Februar 2027',
      'Die nächste in Deutschland sichtbare Mondfinsternis am 20. Februar 2027 (Maximum 23:14 Uhr) ist nur eine Halbschattenfinsternis – mit bloßem Auge kaum zu bemerken. Die nächste totale folgt erst am 31. Dezember 2028.' + q(*MOFI),
      [], icon='🌕'),
]))

# 3 – Milchstraße
b.append(FIG('sternenhimmel-banner-2.jpg','Sterne am Nachthimmel über der Oberen Firstalm','Sterne über dem Hang, 8. Dezember 2026, gegen 0:13 Uhr. Foto: Aysel Özhan.'))
b.append(H2('milchstrasse', '✨ Die Milchstraße über den Bergen', 'Das helle Zentrum der Milchstraße steht bei uns immer tief im Süden.'))
b.append(P('Das Band der Milchstraße ist bei dunklem Himmel das ganze Jahr zu sehen, das helle Zentrum im Sternbild Schütze aber nur im Sommerhalbjahr.' + q(*MS)
           + ' Von der Oberen Firstalm aus steigt das galaktische Zentrum höchstens rund 13° über den Südhorizont – die Berge im Süden müssen also niedrig genug sein (berechnet):'))
b.append(TAB(['Monatsmitte 2027', 'Höchster Stand des Zentrums in der astronomischen Nacht', 'Uhrzeit'],
             [(MON[m - 1], (f'{h:.0f}°' if h > 0 else 'unter dem Horizont'), z) for m, h, z in zentrum]))

# 4 – Ausrüstung
b.append(H2('ausruestung', '🔭 Ausrüstung: weniger ist mehr', 'Das erste Instrument sollte ein Fernglas sein, kein Teleskop.'))
b.append(GRID([
 CARD('fernglas', 'Fernglas 10×50', 'der ehrliche Einstieg',
      'Für den Sternenhimmel aus der Hand ist 10×50 die richtige Größe: 5 mm Austrittspupille, knapp 7° Bildfeld, unter einem Kilogramm.' + q(*FG),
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
b.append(FIG('sternenhimmel-banner-3.jpg','Sterne in einer dunklen Nacht auf der Oberen Firstalm','Dunkler Himmel, 8. Dezember 2026, gegen 0:11 Uhr. Foto: Aysel Özhan.'))
b.append(H2('orte', '📍 Wo man in der Nähe noch mehr sieht', 'Wer den wirklich dunklen Himmel erleben will, fährt in den Chiemgau.'))
b.append(GRID([
 CARD('winklmoos', 'Sternenpark Winklmoos-Alm', 'Reit im Winkl · Chiemgau',
      'Seit 2018 International Dark Sky Park – der erste in den Alpen und der vierte in Deutschland.' + q(*IDA) + q(*RIW),
      [('Führungen', 'im Sommer öffentliche Sternführungen mit dem Physiker Manuel Philipp, Termine bei der Tourist-Info Reit im Winkl' + q(*RIW)),
       ('Rundweg', 'Sternenpark-Rundweg ab Parkplatz Winklmoos-Alm, 1,6 km' + q(*RUND))], icon='🌌'),
 CARD('volkssternwarte', 'Bayerische Volkssternwarte', 'München, Rosenheimer Str. 145h',
      'Mit zwei Spiegel- und zwei Linsenteleskopen, Planetarium und regelmäßigen Abendführungen – geöffnet nur zu Führungen und Sonderveranstaltungen.' + q(*VSW) + q(*VSW2),
      [], icon='🏛️'),
]))
b.append(BOX('<strong>Rücksicht in der Nacht:</strong> Im Winter sind Wildtiere wie die Raufußhühner auf Ruhe angewiesen – nachts bitte auf Wegen und freien Flächen bleiben. Mehr dazu auf unserer Seite <a href="/content/fauna/index.html#raufusshuehner">Tierwelt</a>. Und vor jeder Nacht am Berg: <a href="/wetter-webcams.html">Wetter prüfen</a>.', '#eef2ff', '#4338ca'))
b.append(q.liste())

seite('content/sternenhimmel/index.html', 'Sternenhimmel über Spitzingsee und Mangfallgebirge',
      '🌌 Sternenhimmel über dem Spitzingsee',
      'Wie dunkel es hier wirklich ist, wann die Milchstraße steht, welche Nächte 2027 lohnen und was du dafür brauchst – mit Quellen und eigenen Berechnungen für die Obere Firstalm.',
      FIG('sternenhimmel-hero-eigen.jpg', 'Sternenhimmel über Fichten und verschneitem Hang auf der Oberen Firstalm', 'Sternenhimmel über der Oberen Firstalm, 8. Dezember 2026, gegen 0:14 Uhr (Smartphone, mehrere Sekunden belichtet). Foto: Aysel Özhan.'),
      [('heute', '🔭 Heute Nacht'), ('sternkarte', '🗺️ Sternkarte'), ('nachthimmel', '🌌 Was man sieht'), ('dunkel', '🌌 Wie dunkel?'), ('messen', '📱 Selbst messen'), ('nacht', '🕰️ Nachtlänge'), ('kalender', '📅 Kalender 2027'), ('milchstrasse', '✨ Milchstraße'),
       ('ausruestung', '🔭 Ausrüstung'), ('foto', '📸 Foto'), ('handy-foto', '📱 Handy-Fotos'), ('orte', '📍 Orte'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Sternenhimmel am Spitzingsee: Lichtverschmutzung ehrlich eingeordnet, Neumonde und Meteorströme 2027, Milchstraßen-Zentrum, Sonnenfinsternis 2.8.2027, Fernglas statt Teleskop, Sternenpark Winklmoos.',
      'Sternenhimmel', 'Weiter: <a href="/content/sternenhimmel/sonne-licht.html">Sonnenzeiten &amp; Alpenglühen</a> · <a href="/wetter-webcams.html">Wetter &amp; Webcams</a> · <a href="/content/layering/index.html">Layering</a> · <a href="/content/fauna/index.html">Tierwelt</a>')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
