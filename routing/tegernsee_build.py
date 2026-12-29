"""Seite „Ein Tag am Tegernsee“ (/content/tegernsee/). Aufruf: python3 routing/tegernsee_build.py
Einmal im Jahr prüfen: Schiffsfahrplan und Preise (SCHIFF in js/tegernsee.js, Tabelle, PREIS), Wallbergbahn (WALLBERG in js/tegernsee.js, ende unter ZEIT), Bus 360, Parkgebühren, Überführer, Gästekarte.
Hüttenzeiten stehen nur in huetten.html; die Ruhetage unter ZEIT werden beim Bauen dagegen geprüft. Bausteine, Karte, Sonne und Wasser: routing/seen_teile.py, js/seetag.js."""
import re, sys; sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, FIG
from seen_teile import CSS, HEUTE, IDEE, HU, LI, PL, MEHR, T, ZEIT, KARTEN, SONNE, BERGE, WASSER, DATEN, SATELLIT, FEST_LEER
q = Q('Stand: 29. Dezember 2026. Fahrpläne, Preise und Öffnungszeiten vor dem Losfahren beim Betreiber prüfen.')
SCH = ('Bayerische Seenschifffahrt – Fahrplan Tegernsee 5.10.2026 bis 30.4.2027 (PDF)', 'https://www.seenschifffahrt.de/fileadmin/user_upload/Fahrplaene/TS/TS_timetable_winter_2026-27.pdf')
PREIS = ('Bayerische Seenschifffahrt – Preise Tegernsee ab 1.12.2026 (PDF, englisch)', 'https://www.seenschifffahrt.de/fileadmin/user_upload/Preislisten/TS_prices.pdf')
WAL = ('Wallbergbahn – Betriebszeiten im Winter', 'https://www.wallbergbahn.de/winter/betriebszeiten/')
DAV = ('Alpenverein München & Oberland – Bahn und Bus im Oberland, Winter 2026/27 (PDF)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/bNwTvBzKKrd1lPjvRbvmAg/netz-oberland-winter-2026-12-13.pdf')
B360 = ('MVV – Fahrplan Bus 360 Tegernsee – Moni-Alm, gültig 13.12.2026 bis 31.10.2027 (PDF)', 'https://efa.mvv-muenchen.de/ttb2/mvv_19360___H_s27_1.pdf')
NETZ = ('MVV – Netzplan 2027, Gesamtnetz (PDF)', 'https://www.mvv-muenchen.de/fileadmin/mediapool/downloads/plaene/netzplaene/2027/2027_layout_MVV_Regio_A0_GESAMT_SCREEN.pdf')
LFU = ('Bayerisches Landesamt für Umwelt, Gewässerkundlicher Dienst – Messstelle Gmund (CC BY 4.0)', 'https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/gmund_tegernsee-18201303/messwerte')
TT = lambda n, u: ('Tegernseer Tal Tourismus – ' + n, 'https://www.tegernsee.com/' + u)
UEB, GK, TC = TT('Ruderfähre von der Point zur Überfahrt', 'pois/der-ueberfuehrer-ruderfaehre-von-der-point-zur-ueberfahrt'), TT('Gästekarte', 'services/gaestekarten/gaestekarte'), TT('Tegernsee Card', 'services/gaestekarten/tegernsee-card')
NOT = TT('Notrufsäule an der Point', 'pois/notrufsaeule-freizeitgelaende-point')
STU = ('Bayerisches Innenministerium – Sturmwarndienst auf bayerischen Seen', 'https://www.gesetze-bayern.de/Content/Document/BayVwV239433/true')
LRA = ('Landratsamt Miesbach – Merkblatt zur Benutzung der Seen (PDF)', 'https://www.landkreis-miesbach.de/media/custom/221_590_1.PDF')
SVO = ('Bayerische Schifffahrtsverordnung, § 55 Verhalten an Anlegestellen', 'https://www.gesetze-bayern.de/Content/Document/BaySchiffO-55')
S2 = ('Copernicus – Sentinel-2 (ESA), Szenenklassifikation L2A', 'https://sentiwiki.copernicus.eu/web/s2-processing')
OSM = ('OpenStreetMap-Mitwirkende (ODbL)', 'https://www.openstreetmap.org/copyright')
PSAUNA, PPOINT, PSEE = TT('Parkplatz Strandbad/Seesauna', 'pois/parkplatz-strandbadseesauna'), TT('Parkplatz Point', 'pois/parkplatz-freizeitanlage-point'), TT('Parkplatz Seestraße', 'pois/parkplatz-seestrasse-1')
PGMUND, PWIES, PSTOOP = TT('Parkplatz Seeglas', 'pois/parkplatz-gmund-seeglas'), TT('Parkplatz Aquadome', 'pois/parkplatz-aquadome'), TT('Parkplatz Adrian-Stoop-Straße', 'pois/parkplatz-am-haus-des-gastes-bad-wiessee')
PROT, PWALL, PFELD = TT('Tiefgarage Fürstenstraße', 'pois/parkplatz-tiefgarage-fuerstenstrasse'), TT('Parkplatz Wallberg', 'pois/parkplatz-wallberg'), TT('Parkplatz Feldstraße', 'pois/parkplatz-feldstrasse')
H = open('huetten.html', encoding='utf-8').read(); hut = lambda i: re.sub(r'<[^>]+>', ' ', H[H.index(f'id="{i}"'):][:3800])
assert 'Montag Ruhetag' in hut('neureuth') and 'Di/Mi Ruhetag' in hut('riederstein'), 'Ruhetage in huetten.html geändert: ZEIT anpassen'
ROLL, FREI2, TAG8, TAG10, KURZ = 'rollstuhlgerecht', '2 Stunden frei, ganzer Tag 8 €', '1 Stunde frei, ganzer Tag 8 €', '30 Minuten frei, ganzer Tag 10 €', 'werktags höchstens 3 Stunden'
PUNKTE = {
 'wc': [('Gmund, Bahnhof', 47.74999, 11.73546, ROLL), ('Gmund, Parkplatz am See', 47.74786, 11.73808, ROLL), ('Gmund, Strandbad Seeglas', 47.74264, 11.73705, ROLL), ('Gmund, Parkplatz Gasse', 47.73697, 11.75116, 'am Weg zur Neureuth'),
        ('Strandbad Kaltenbrunn', 47.74662, 11.73036, ''), ('Tegernsee, Bahnhof', 47.71420, 11.75725, ROLL), ('Tegernsee, Seesauna', 47.71491, 11.75336, ROLL), ('Tegernsee, Kurgarten', 47.71012, 11.75387, ROLL + ', mit Wickeltisch'),
        ('Tegernsee, Rathaus', 47.70943, 11.75255, ROLL + ', mit Wickeltisch'), ('Tegernsee, Point', 47.70185, 11.76059, ''), ('Rottach-Egern, Seeforum', 47.69361, 11.77055, ROLL), ('Rottach-Egern, Kißlingerstraße', 47.69502, 11.76187, ROLL),
        ('Rottach-Egern, Kobellstraße', 47.69674, 11.74960, 'beim Badeplatz'), ('Rottach-Egern, Ringseebad', 47.69484, 11.74299, ''), ('Bad Wiessee, Aquadome in Abwinkl', 47.70513, 11.73925, ROLL + ' mit EU-Schlüssel'), ('Bad Wiessee, Waldfestplatz in Abwinkl', 47.70516, 11.73556, ROLL + ', mit Trinkbrunnen'),
        ('Bad Wiessee, Seepromenade', 47.71276, 11.72737, ROLL), ('Trinkbrunnen Gmund, Seeuferanlage', 47.74482, 11.73732, '', 'wasser'), ('Trinkbrunnen Bad Wiessee, Lindenplatz', 47.71286, 11.72555, '', 'wasser')],
 'p': [('Gmund, Seeglas', 47.74219, 11.73731, FREI2), ('Gmund, Parkplatz am See', 47.74800, 11.73750, FREI2), ('Gmund, Wiesseer Straße', 47.74817, 11.73049, FREI2), ('Tegernsee, Bahnhofplatz', 47.71360, 11.75760, TAG8), ('Tegernsee, Klosterwachtstraße', 47.71551, 11.75681, TAG8),
       ('Tegernsee, Lärchenwaldstraße', 47.70970, 11.75870, TAG8), ('Tegernsee, Point', 47.70220, 11.76020, TAG8), ('Tegernsee, Seestraße', 47.70830, 11.75530, KURZ), ('Tegernsee, Rathausplatz', 47.70960, 11.75295, KURZ),
       ('Tegernsee, Strandbad und Seesauna', 47.71500, 11.75360, '8 € je angefangene Stunde, nur die erste halbe ist frei'), ('Rottach-Egern, Tiefgarage Fürstenstraße', 47.69350, 11.76069, '1 Stunde frei, ganzer Tag 5 €'), ('Bad Wiessee, Adrian-Stoop-Straße', 47.71510, 11.72570, '90 Minuten frei, ganzer Tag 5 €'),
       ('Bad Wiessee, Strandbad', 47.72110, 11.72580, TAG10), ('Bad Wiessee, Aquadome in Abwinkl', 47.70510, 11.73930, TAG10), ('Bad Wiessee, Bayersäge', 47.73750, 11.71820, TAG10)],
 'bad': [('Gmund, Strandbad Seeglas', 47.74309, 11.73650, 'flacher Einstieg, Steg und Spielplatz'), ('Liegewiese Kaltenbrunn', 47.74615, 11.73016, 'Schatten unter großen Bäumen, seichter Einstieg'), ('Bayersäge', 47.73714, 11.71884, 'direkter Zugang zum See, beliebt zum Paddeln'),
         ('Rottach-Egern, Ringseebad', 47.69563, 11.74157, 'flaches Ufer, Kiosk, daneben ein Hundestrand'), ('Rottach-Egern, Badewiese Kobellstraße', 47.69778, 11.75175, 'mit Spielplatz und Toilette'), ('Rottach-Egern, See- und Warmbad', 47.69457, 11.76940, 'mit Eintritt'),
         ('Tegernsee, Point', 47.70237, 11.75910, 'frei, mit Sandstrand'), ('Tegernsee, Strandbad an der Seesauna', 47.71520, 11.75350, 'Juni bis September, Eintritt 3,50 €')],
 'spiel': [('Gmund, Seeglas', 47.74327, 11.73694, ''), ('Kaltenbrunn', 47.74443, 11.72375, ''), ('Bad Wiessee, Spiele-Arena', 47.71941, 11.72256, ''), ('Bad Wiessee, Seepromenade', 47.71204, 11.72932, ''), ('Bad Wiessee, Abwinkl', 47.70331, 11.73467, ''), ('Rottach-Egern, Ringseebad', 47.69512, 11.74247, ''),
           ('Rottach-Egern, Kobellstraße', 47.69767, 11.74984, ''), ('Tegernsee, Point', 47.69968, 11.75886, 'an der Ruderfähre'), ('Tegernsee, Schwaighof', 47.69569, 11.77238, ''), ('Tegernsee, Kurgarten', 47.70992, 11.75432, '')],
 'boot': [('Gmund, Segelschule Stickl', 47.74213, 11.73688, 'Segelboote, Surfbretter und SUP'), ('Bad Wiessee, Grieblinger', 47.71226, 11.72700, 'Ruder-, Tret- und Elektroboote, Mai bis Mitte Oktober'), ('Tegernsee, Marina', 47.71230, 11.75211, 'Elektroboote, Kajaks und SUP'),
          ('Tegernsee, Rixner am Rathaus', 47.70810, 11.75390, 'Ruder-, Tret- und Elektroboote'), ('Tegernsee, Seewirt', 47.70420, 11.75960, 'Tret- und Elektroboote'), ('Rottach-Egern, Reiffenstuel', 47.69558, 11.76060, 'SUP, Ruder-, Tret-, Elektro- und Segelboote'),
          ('Rottach-Egern, Malerwinkel', 47.69590, 11.76140, 'Ruder-, Tret- und Elektroboote')],
 'fahrt': [('Bahnhof Gmund', 47.74961, 11.73500, 'RB 57', 'bahn'), ('Bahnhof Tegernsee', 47.71437, 11.75690, 'RB 57', 'bahn'), ('Gmund Seeglas', 47.74392, 11.73606, 'große Rundfahrt', 'schiff'), ('Gmund Kaltenbrunn', 47.74341, 11.72677, 'große Rundfahrt', 'schiff'), ('Bad Wiessee Ortsmitte', 47.71325, 11.72726, 'beide Rundfahrten', 'schiff'),
           ('Bad Wiessee Abwinkl', 47.70492, 11.74080, 'südliche Rundfahrt', 'schiff'), ('Rottach-Egern Überfahrt', 47.69666, 11.75904, 'südliche Rundfahrt', 'schiff'), ('Rottach-Egern Strandbad', 47.69529, 11.76796, 'beide Rundfahrten', 'schiff'), ('Tegernsee Bräustüberl', 47.70653, 11.75612, 'südliche Rundfahrt', 'schiff'),
           ('Tegernsee Rathaus', 47.70890, 11.75300, 'beide Rundfahrten', 'schiff'), ('Tegernsee Seesauna', 47.71389, 11.75268, 'südliche Rundfahrt', 'schiff'), ('Ruderfähre Überführer', 47.69954, 11.75948, 'Mai bis Oktober', 'boot')]}
NAMEN = [('Gmund', 47.7515, 11.7435, 'start'), ('Kaltenbrunn', 47.7475, 11.7060, 'start'), ('Bad Wiessee', 47.7170, 11.7068, 'start'), ('Abwinkl', 47.7012, 11.7215, 'start'), ('Rottach-Egern', 47.6893, 11.7510, 'start'), ('Tegernsee', 47.7185, 11.7610, 'start'), ('St. Quirin', 47.7335, 11.7440, 'start')]
b = [CSS, HEUTE([('wx', 'Wetter in Tegernsee', '…', 'wird geladen'), ('so', 'Sonne am Ufer', '…', 'wird gerechnet'), ('w', 'Wasser bei Gmund', '…', 'wird geladen'),
                 ('s', 'Schiff ab Bräustüberl', 'Fahrplan', '<a href="#schiff">Zeiten weiter unten</a>'), ('b', 'Wallbergbahn', 'Zeiten', '<a href="https://www.wallbergbahn.de/">beim Betreiber</a>')]),
 f'<p class="kl" style="margin:4px 0 0">Vorhersage: Deutscher Wetterdienst, eigene Auswertung. Wasser: gemessen{q(*LFU)}. Schiff und Bahn: laut Fahrplan{q(*SCH)}{q(*WAL)}.</p>',
 H2('zeit', 'Was sich heute noch ausgeht'), P('<span id="st-satz">Gehzeiten hin und zurück, ohne Einkehr.</span>'),
 ZEIT([dict(t='Rathaus, Bräustüberl, Point und zurück', x='2,9 km am Ufer, eben', min=45, href='#karte'), dict(t='Am Ufer nach Rottach-Egern', x='3 km, zurück mit dem Bus 359', min=45, href='#rundweg'),
       dict(t='Riederstein am Galaun', x='ab Tegernsee, hin und zurück', min=105, href='/huetten.html#riederstein', zu=[2, 3]), dict(t='Neureuth', x='ab Bahnhof Tegernsee, hin und zurück', min=155, href='/huetten.html#neureuth', zu=[1]),
       dict(t='Wallberg mit der Bahn', x='sie fährt bis 16:30 Uhr', bis='15:15', ende='2027-03-29', href='/huetten.html#altes-wallberghaus'), dict(t='Einmal ganz um den See', x='21 km, eben', min=315, href='#rundweg')]),
 P('Im Schnee dauert alles länger. Vor Bergtouren im Winter die <a href="/content/winter/index.html">Lage am Berg</a> ansehen.'),
 H2('tage', 'Fünf Ideen für einen Tag'),
 IDEE('Ohne Auto: Aussicht und Bräustüberl', 'Alles zu Fuß ab dem Bahnhof Tegernsee.', [
   f'Mit der RB 57 von München nach Tegernsee, gut eine Stunde.{q(*DAV)}', 'Zu Fuß hinauf zur <a href="/huetten.html#neureuth">Neureuth</a> (1.264 m), rund 1:30 Stunden. Dort nur Bargeld, montags zu.',
   'Zurück hinunter in den Ort und ins <a href="/restaurants.html">Bräustüberl</a> im Schloss.', f'Der letzte Zug nach München fährt um 22:52 Uhr.{q(*DAV)}']),
 IDEE('Über den See und zu Fuß zurück', 'Ein halber Tag am Wasser, wenn das Schiff fährt.', [
   f'Mit dem Schiff von Tegernsee, Rathaus, nach Bad Wiessee, Ortsmitte: 16 Minuten{q(*SCH)}, 6,60 €{q(*PREIS)}.', 'Zu Fuß am Ufer über Abwinkl und Rottach-Egern zurück nach Tegernsee: 9,7 km, knapp 2:30 Stunden, fast eben.',
   f'Zu weit? Der Ringbus 359 hält in jedem Ort am See.{q(*DAV)}'], '<p>Im Winter spätestens das Schiff um 12:50 Uhr nehmen, sonst wird es unterwegs dunkel.</p>'),
 IDEE('Mit dem Ruderboot über die Bucht', 'Von Mai bis Oktober, bei schönem Wetter.', [
   'Vom Bräustüberl am Ufer zur Point, gut 1 km.', f'Dort die Glocke läuten: Der Überführer rudert hinüber nach Rottach-Egern. Er fährt von 10 bis 18 Uhr und kostet 3,10 €, für Kinder 1,40 €.{q(*UEB)}',
   'Zurück zu Fuß um die Bucht, rund 3 km, oder mit dem Bus 359.'], f'<p>So ließ sich schon König Max I. Joseph zu seinem Wirtshaus bringen.{q(*UEB)}</p>'),
 IDEE('Mit der Bahn auf den Wallberg', 'Viel Aussicht mit wenig Gehen, auch im Winter.', [
   f'Bus 356 ab Bahnhof Tegernsee bis Wallbergbahn, etwa jede Stunde.{q(*DAV)}', f'Die Gondel fährt bis 29. März 2027 täglich von 8:45 bis 16:30 Uhr, hinauf dauert es rund 15 Minuten.{q(*WAL)}',
   'Von der Bergstation sind es 15 Minuten zum <a href="/huetten.html#altes-wallberghaus">Alten Wallberghaus</a>. Montag und Dienstag ist dort zu.'],
   f'<p>Die Rodelbahn ist 6,5 km lang und steil, nichts für kleine Kinder. Sie öffnet nur bei genug Naturschnee.{q(*WAL)} <a href="https://www.wallbergbahn.de/" target="_blank" rel="noopener">Heutiger Stand beim Betreiber</a>.</p>'
   f'<p>Im Sommer spart die Kombikarte: Wallberg hin und zurück und dazu die große Schiffsrunde für 45 €, vom 1. Mai bis 7. November.{q(*PREIS)}</p>'),
 IDEE('Von der Oberen Firstalm hinunter zum See', 'Nur in der schneefreien Zeit.', [
   'Von der Alm über den Freudenreichsattel zur Freudenreichalm.', 'Weiter an der Kühzaglalm vorbei bis Rottach-Egern: 9,5 km, fast nur bergab.', 'Selbst gegangen in rund 2,5 Stunden.'],
   '<p><a href="/content/wandern/touren/w35.html">Karte, Höhenprofil und GPX zur Tour</a></p>'),
 '<p style="margin-top:14px">Regen? Museen, Bäder und Brennereien stehen unter <a href="/content/schlechtwetter/index.html">Schlechtwetter</a>.</p>',
 H2('karte', 'Karte: Toiletten, Parken, Baden'), KARTEN('tegernsee', PUNKTE, NAMEN, 'Karte des Tegernsees'),
 f'<p class="kl">Grün: der Weg um den See. Karte gezeichnet nach OpenStreetMap{q(*OSM)}, Orte mit den Angaben der Tourist-Info abgeglichen. Einzelne Toiletten und Brunnen können im Winter zu sein.</p>',
 H2('sonne', 'Wo die Sonne am längsten bleibt'), P('<span id="so-satz">Die Berge werfen früh Schatten, aber nicht überall gleich.</span>'), SONNE(),
 '<p class="kl">Gerechnet aus Sonnenstand und Gelände (Copernicus GLO-30), auf etwa 10 Minuten genau. Wolken, Häuser und Bäume direkt am Platz zählen nicht mit.</p>',
 H2('rundweg', 'Rund um den See, auch in Etappen'), P('Die ganze Runde hat 21 km, das sind gut fünf Stunden. Am Stück muss sie niemand gehen: In jedem Ort hält der Bus, in der Saison auch das Schiff.'),
 MEHR('Die sechs Etappen', PL([('Gmund – Tegernsee', 'Seeglas bis Rathaus', '4,4 km<br>1:05 Std.'), ('Tegernsee – Rottach-Egern', 'Rathaus bis Strandbad', '3,0 km<br>45 Min.'), ('Rottach-Egern – Abwinkl', 'um den Ringsee herum', '5,0 km<br>1:15 Std.'), ('Abwinkl – Bad Wiessee', 'bis Ortsmitte', '1,7 km<br>25 Min.'),
    ('Bad Wiessee – Kaltenbrunn', '', '5,3 km<br>1:20 Std.'), ('Kaltenbrunn – Gmund', 'bis Seeglas', '1,6 km<br>25 Min.')])),
 f'<p class="kl">Eigene Messung auf dem Uferweg{q(*OSM)}, gerechnet mit 4 km in der Stunde.</p>',
 H2('berge', 'Welcher Berg ist das?'), P('Der Blick von Bad Wiessee über den See nach Osten und Süden. Das Foto lässt sich zur Seite schieben.'),
 BERGE('tegernsee-berge.webp', 'Blick von Bad Wiessee über den Tegernsee, von der Neureuth bis zum Wallberg', 1200, 260, 900,
       [('Gassler Berg', '1.178', 289, 85), ('Vorberg der Neureuth', '1.179', 421, 68), ('Baumgartenschneid', '1.448', 679, 100), ('Pfliegeleck', '1.065', 748, 104), ('Bodenschneid', '1.669', 822, 108), ('Wallberg', '1.722', 961, 92), ('Setzberg', '1.706', 1068, 98), ('Halserspitz', '1.862', 1180, 112)],
       'Eigene Aufnahme. Standort und Gipfel aus dem Geländemodell berechnet. Von oben gibt es den <a href="/content/panorama/index.html">Rundumblick von der Oberen Firstalm</a>.'),
 H2('wasser', 'Wie warm ist der See?'), P(f'Der Tegernsee bleibt frisch. Im Juli und August liegt er meist zwischen 18 und 22 °C, auf 20 °C kommt er an knapp jedem zweiten Tag. Der <a href="/content/schliersee/index.html#wasser">Schliersee</a> ist im Hochsommer rund 2 °C wärmer. Wärmster Messwert: 24,8 °C am 5. August 2018.{q(*LFU)}'),
 WASSER('tegernsee', 'Tegernsee', 'schliersee', 'Schliersee'), '<p class="kl">Eigene Auswertung der Tageswerte von 2016 bis 2026, gemessen am Ufer in Gmund. In flachen Buchten ist es oft wärmer.</p>',
 P('Freie Badeplätze, Strandbäder, Hundestrände und Wasserqualität: <a href="/content/limnologie/index.html">Seen und Baden</a>.'),
 '<h3 id="eis" style="margin:22px 0 4px;font-size:1.2rem;scroll-margin-top:140px">Friert der See zu?</h3>',
 P(f'Selten. In den acht Wintern von 2018/19 bis 2025/26 kein einziges Mal: Auf den klaren Satellitenbildern war höchstens der Rand weiß.{q(*S2)} Am 30. Januar 2026 lag er offen da, während der Schliersee zugefroren war. Der Tegernsee ist viermal so groß und fast doppelt so tief, darum kühlt er langsamer aus.'),
 SATELLIT(), '<p class="kl">Beide Seen am 30. Januar 2026, gleicher Maßstab. Enthält veränderte Copernicus-Sentinel-Daten 2026, eigene Auswertung. Dünnes, klares Eis ist auf solchen Bildern kaum zu erkennen.</p>',
 H2('parken', 'Parken: was es kostet'), P('Für einen ganzen Tag, die günstigsten zuerst:'),
 PL([('Rottach-Egern, Feldstraße', f'1,5 km vom See, beim Museum im Gsotthaber Hof{q(*PFELD)}', 'frei'), ('Rottach-Egern, Tiefgarage Fürstenstraße', f'erste Stunde frei, ab 22 Uhr nur noch Ausfahrt{q(*PROT)}', '5&nbsp;€'), ('Bad Wiessee, Adrian-Stoop-Straße', f'90 Minuten frei, zwei Minuten zur Promenade{q(*PSTOOP)}', '5&nbsp;€'),
     ('Gmund, Seeglas und Parkplatz am See', f'zwei Stunden frei{q(*PGMUND)}', '8&nbsp;€'), ('Tegernsee, Bahnhofplatz, Klosterwachtstraße, Lärchenwaldstraße und Point', f'erste Stunde frei, keine Höchstdauer{q(*PPOINT)}', '8&nbsp;€'), ('Bad Wiessee, die übrigen Plätze am See', f'halbe Stunde frei{q(*PWIES)}', '10&nbsp;€')]),
 P(f'An der Wallbergbahn kostet der Tag mit Bergbahnkarte 4 €, ohne 8 €.{q(*PWALL)}'),
 P('<strong>Hier aufpassen:</strong>'),
 PL([('Tegernsee, Strandbad und Seesauna', f'Nur die erste halbe Stunde ist frei. Das Kennzeichen wird erfasst, wer nicht zahlt, bekommt 45 € Vertragsstrafe. Von 21 bis 9 Uhr kostet es nichts.{q(*PSAUNA)}', '8&nbsp;€ je<br>Stunde', 1),
     ('Tegernsee, Seestraße, Rathausplatz und andere Plätze im Ort', f'Das gilt werktags. Für die Neureuth mit Einkehr ist das zu kurz.{q(*PSEE)}', 'höchstens<br>3 Std.', 1)]),
 H2('zufuss', 'Zu Fuß vom See zur Hütte'), '<ul class="ts-w">',
 HU('neureuth', 'Neureuth, 1.264 m', '1:30 Stunden ab Bahnhof Tegernsee, 1:15 ab Gmund-Gasse'), HU('riederstein', 'Riederstein am Galaun, 1.060 m', '1 Stunde ab Tegernsee, 45 Minuten ab Rottach-Egern'),
 HU('aueralm', 'Aueralm, 1.266 m', '1:30 Stunden ab Bad Wiessee, Parkplatz Sonnenbichl'), HU('hirschberghaus', 'Hirschberghaus, 1.511 m', '2 Stunden ab Parkplatz Scharling'), HU('altes-wallberghaus', 'Altes Wallberghaus, 1.512 m', '2:30 Stunden ab Talstation Wallbergbahn'), '</ul>',
 P('Öffnungszeiten, Ruhetage und wo es nur mit Bargeld geht, stehen bei jeder Hütte im <a href="/huetten.html">Hüttenführer</a>.'),
 H2('schiff', 'Schiff: Zeiten und Preise'),
 P(f'Diesen Winter fährt es vom 25. Dezember bis 10. Januar stündlich auf der Südrunde, danach wieder ab 20. März 2027. Eine Runde dauert eine Stunde, einmal darf man unterwegs aussteigen und später weiterfahren.{q(*SCH)} Karten gibt es an Bord. Bei Nebel, Sturm oder Eis kann es ausfallen.'),
 P('Wer bis 10. Januar eine ganze Runde fahren will, steigt am Bräustüberl spätestens um 15:44 Uhr ein. Das Schiff um 16:44 Uhr endet in Abwinkl auf der anderen Seite.'),
 MEHR('Alle Anlegestellen bis 10. Januar', T(['Anlegestelle', 'erste', 'letzte'], [('Rottach-Egern, Überfahrt', '11:26', '16:26'), ('Rottach-Egern, Strandbad', '11:34', '16:34'), ('Tegernsee, Bräustüberl', '11:44', '16:44'), ('Tegernsee, Rathaus Steg 2', '11:50', '16:50'), ('Bad Wiessee, Ortsmitte', '12:06', '17:06'), ('Bad Wiessee, Abwinkl', '12:16', '16:16')])),
 PL([('Südliche Rundfahrt, 1 Stunde', 'Kinder von 6 bis 17 Jahren 7,70 €', '15,30&nbsp;€'), ('Große Rundfahrt, 1:30 Stunden', 'Kinder von 6 bis 17 Jahren 10,30 €', '20,50&nbsp;€')]),
 P(f'Bis 5 Jahre fahren Kinder frei. Zahlt ein Elternteil voll, kostet das erste Kind den Kinderpreis und jedes weitere nur 1 €. Hund oder Rad: 4 €. Mit einer MVV-Fahrkarte ist es 5 % billiger.{q(*PREIS)}'),
 H2('bus', 'Bus und Bahn'),
 P(f'<strong>Mit Gästekarte fahren die Busse umsonst.</strong> Wer im Tal übernachtet, bekommt sie vom Gastgeber. Sie gilt in den Bussen der MVV-Zonen 6 bis 9 und im Zug zwischen Tegernsee und Moosrain, auf dem Schiff nicht.{q(*GK)}'),
 P(f'Manche Häuser geben die TegernseeCard aus. Damit sind zusätzlich zwei Schifffahrten am Tag frei, und bei über 40 Partnern zahlt man meist nur die Hälfte.{q(*TC)}'),
 P('Alle anderen brauchen einen Fahrschein für Bahn und Bus zusammen, der Landkreis gehört zum MVV. Mehr dazu unter <a href="/anreise.html">Anreise</a>.'),
 '<ul class="ts-w">' + LI('RB 57', f'München – Holzkirchen – Gmund – Tegernsee. Am Wochenende jede halbe Stunde, werktags jede Stunde.{q(*DAV)}') + LI('359, Ringbus', f'Tegernsee – Rottach-Egern – Bad Wiessee – Gmund.{q(*DAV)}') + LI('356', f'Tegernsee – Rottach-Egern – Wallbergbahn – Kreuth.{q(*DAV)}')
 + LI('360', f'Tegernsee – Rottach-Egern – Moni-Alm. Letzte Rückfahrt ab Moni-Alm um 17 Uhr.{q(*B360)}') + LI('355', f'Tegernsee – Gmund – Schliersee – Neuhaus: verbindet die beiden Seen ohne Umweg über Holzkirchen.{q(*NETZ)}') + '</ul>',
 P('Genaue Zeiten für den eigenen Tag: <a href="https://www.mvv-muenchen.de/" target="_blank" rel="noopener">MVV-Auskunft</a>.'),
 '<h3 id="rueber" style="margin:20px 0 4px;font-size:1.2rem;scroll-margin-top:140px">Hinüber zum Spitzingsee</h3>',
 P('Die <a href="/huetten.html#moni-alm">Moni-Alm</a> liegt zwischen beiden Seen. Bis dorthin fährt der Bus 360, von dort ist die Obere Firstalm zu Fuß in rund einer Stunde erreichbar. Zwischen Moni-Alm und Valepp gibt es keinen Bus.'),
 H2('sicher', 'Sicher auf dem Wasser'),
 '<ul class="ts-w">' + LI('Orange Blitze am Ufer', f'40 in der Minute heißt: starker Wind kommt. 90 heißt Sturm, dann sofort ans Ufer. Die Leuchten laufen vom 1. April bis 31. Oktober, 7 bis 22 Uhr.{q(*STU)}')
 + LI('Gelbe Bojen', f'Dahinter liegen Schutzzonen für Tiere und Pflanzen. Bitte draußen bleiben.{q(*LRA)}') + LI('Rund um die Schiffsstege', f'Im Umkreis von 100 Metern darf niemand das Schiff behindern, auch nicht beim Baden. Boote dürfen dort nicht festmachen.{q(*SVO)}')
 + LI('Eigenes Boot', f'Ruderboote und Segelboote bis 9,20 Meter ohne Motor sind frei. Motorboote, Elektro-Foils und das Übernachten auf dem See sind verboten.{q(*LRA)}') + LI('Eis', 'Nur betreten, wenn die Gemeinde es ausdrücklich freigibt.')
 + LI('Notruf', f'<a href="tel:112">112</a>. In Tegernsee stehen außerdem Notrufsäulen an der Point, am Schwaighof, an der Länd und bei der DLRG. Ein Knopfdruck genügt, die Leitstelle sieht den Standort.{q(*NOT)}') + '</ul>',
 P('Zum Nachbarn: <a href="/content/schliersee/index.html">Ein Tag am Schliersee</a>.'),
 q.liste().replace('📚 ', ''), DATEN('tegernsee', 47.7072, 11.7565, 731), '<script src="/js/seetag.js?v=20261229a" defer></script><script src="/js/tegernsee.js?v=20261229b" defer></script>']
if __name__ == '__main__':
    seite('content/tegernsee/index.html', 'Ein Tag am Tegernsee: Schiff, Wallberg, Wandern, Bus und Bahn', 'Ein Tag am Tegernsee', 'Was heute fährt, wo die Sonne bleibt, was Parken kostet und wie es ohne Auto klappt.',
          FIG('tegernsee-see.webp', 'Blick über den Tegernsee mit Schilf am Ufer und Schnee auf den Bergen', 'Eigene Aufnahme.'),
          [('jetzt', 'Heute'), ('zeit', 'Noch Zeit?'), ('tage', 'Ideen'), ('karte', 'Karte'), ('sonne', 'Sonne'), ('rundweg', 'Rundweg'), ('berge', 'Berge'), ('wasser', 'Wasser'), ('parken', 'Parken'), ('zufuss', 'Hütten'), ('schiff', 'Schiff'), ('bus', 'Bus & Bahn'), ('sicher', 'Sicherheit')], FEST_LEER(''.join(b)),
          'Tegernsee heute: Wetter, Sonne am Ufer, Wassertemperatur, Schiff und Wallbergbahn. Dazu Karte mit Toiletten und Parkplätzen samt Preisen, Rundweg in Etappen, Hütten, Bus und Bahn.', 'Tegernsee', '← <a href="/content/regional/index.html">Die Region</a> · <a href="/content/wandern/index.html">Wandern</a>')
