"""Seite „Ein Tag am Schliersee“ (/content/schliersee/). Aufruf: python3 routing/schliersee_build.py
Einmal im Jahr prüfen: Saison von Schiff und Schliersbergbahn (auch in js/schliersee.js), Schiffs- und Bootspreise, Parkgebühren, Gästekarte, Vitaltherme, Bus 362.
Hüttenzeiten stehen nur in huetten.html, Museen und Brennereien nur unter Schlechtwetter. Bausteine, Karte, Sonne und Wasser: routing/seen_teile.py, js/seetag.js."""
import sys; sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, FIG
from seen_teile import CSS, HEUTE, IDEE, HU, LI, PL, MEHR, ZEIT, KARTEN, SONNE, BERGE, WASSER, DATEN, SATELLIT, FEST_LEER
q = Q('Stand: 29. Dezember 2026. Fahrpläne, Preise und Öffnungszeiten vor dem Losfahren beim Betreiber prüfen.')
SB = ('Schliersbergalm – Seilbahn, Fahrtzeiten und Fragen', 'https://schliersbergalm.com/kontakt/')
AL = lambda n, u: ('Alpenregion Tegernsee Schliersee – ' + n, 'https://www.tegernsee-schliersee.de/' + u)
SCH, INSEL, SPIEL, EIS = AL('Schliersee Schifffahrt', 'a-schliersee-schifffahrt'), AL('Insel Wörth', 'a-insel-im-see'), AL('Spielplatz am Kurpark', 'a-spielplatz-am-kurpark'), AL('Natureisstadion am Freudenberg', 'a-natureisstadion-am-freudenberg')
GK, GKP = AL('Gästekarte', 'gaestekarte'), AL('Kostenfreies Parken mit der Gästekarte', 'kostenfreies-parken-1')
PKIR = AL('Parkplatz Kirche Westenhofen', 'a-parkplatz-frei-und-zeitlich-unbegrenzt-kirche-westenhofen')
PBHF, PMM, POST = AL('Parkplatz Bahnhof, Gartenstraße', 'a-parkplatz-bahnhof-zufahrt-gartenstrasse'), AL('Parkplatz monte mare', 'a-parkplatz-bahnhof-zufahrt-gartenstrasse-schranke'), AL('Parkplatz B 307, Ostufer', 'a-b307-schliersee-ostufer')
FAQ = ('Schliersee Schifffahrt – Häufige Fragen', 'https://www.schlierseeschifffahrt.de/häufige-fragen')
SPR = ('Schliersee Schifffahrt – Preise Rundfahrt und Teilstrecken, gültig ab 2024 (PDF)', 'https://www.schlierseeschifffahrt.de/_files/ugd/875fd7_c93962d72bad4bf5bc49a864e8c72398.pdf')
BPR = ('Schliersee Schifffahrt – Bootstarife, 2024 (PDF)', 'https://www.schlierseeschifffahrt.de/_files/ugd/875fd7_332eda122fa84059a37168ebdcbc6741.pdf')
MM = ('monte mare Schliersee – Preise und Zeiten', 'https://www.monte-mare.de/schliersee/preise-zeiten')
RUND = ('Alpenregion Tegernsee Schliersee – Rundweg um den Schliersee, geprüft auf Barrierefreiheit', 'https://barrierefrei.tegernsee-schliersee.de/aktiv-sein/rundweg-um-den-schliersee')
B362 = ('MVV – Fahrplan Bus 362 Schliersee – Neuhaus – Spitzingsee, gültig 13.12.2026 bis 31.10.2027 (PDF)', 'https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27_1.pdf')
DAV = ('Alpenverein München & Oberland – Bahn und Bus im Oberland, Winter 2026/27 (PDF)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/bNwTvBzKKrd1lPjvRbvmAg/netz-oberland-winter-2026-12-13.pdf')
NETZ = ('MVV – Netzplan 2027, Gesamtnetz (PDF)', 'https://www.mvv-muenchen.de/fileadmin/mediapool/downloads/plaene/netzplaene/2027/2027_layout_MVV_Regio_A0_GESAMT_SCREEN.pdf')
LFU = ('Bayerisches Landesamt für Umwelt, Gewässerkundlicher Dienst – Messstelle Schliersee (CC BY 4.0)', 'https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/schliersee-18222008/messwerte')
STU = ('Bayerisches Innenministerium – Sturmwarndienst auf bayerischen Seen', 'https://www.gesetze-bayern.de/Content/Document/BayVwV239433/true')
LRA = ('Landratsamt Miesbach – Merkblatt zur Benutzung der Seen (PDF)', 'https://www.landkreis-miesbach.de/media/custom/221_590_1.PDF')
SVO = ('Bayerische Schifffahrtsverordnung, § 55 Verhalten an Anlegestellen', 'https://www.gesetze-bayern.de/Content/Document/BaySchiffO-55')
S2 = ('Copernicus – Sentinel-2 (ESA), Szenenklassifikation L2A', 'https://sentiwiki.copernicus.eu/web/s2-processing')
OSM = ('OpenStreetMap-Mitwirkende (ODbL)', 'https://www.openstreetmap.org/copyright')
ROLL, STUFE = 'rollstuhlgerecht', '1 Stunde frei, ganzer Tag 12 €, mit Gästekarte frei'
PUNKTE = {
 'wc': [('Schliersee, Bahnhof', 47.73542, 11.86065, ROLL + ', mit Wickeltisch'), ('Schliersee, Vitalwelt', 47.73386, 11.86045, 'kostenlos, ' + ROLL + ', mit Wickeltisch'), ('Breitenbach', 47.72798, 11.85017, ''), ('Westerberg', 47.71961, 11.85748, 'beim Badeplatz'),
        ('Unterleiten', 47.72651, 11.87046, 'beim Waldfestplatz'), ('Fischhausen', 47.71304, 11.86940, ''), ('Neuhaus, Bahnhof', 47.70602, 11.87441, ROLL)],
 'p': [('Bahnhof, Gartenstraße', 47.73483, 11.86023, STUFE), ('Vitalwelt', 47.73372, 11.86137, STUFE), ('monte mare am Bahnhof', 47.73464, 11.86109, '2 € je angefangene Stunde, Tag und Nacht, ohne freie Zeit'), ('An der Schlierach', 47.73388, 11.85497, STUFE), ('Seepromenade', 47.73060, 11.86841, STUFE),
       ('Carl-Schwarz-Straße', 47.72890, 11.86855, STUFE), ('Unterleiten', 47.72793, 11.87122, STUFE), ('Waldfestplatz', 47.72663, 11.87048, STUFE), ('Ostufer an der B 307', 47.71869, 11.86980, 'kostenlos, ohne Zeitlimit, rund 30 Plätze'),
       ('Talstation Schliersbergbahn', 47.73770, 11.86640, 'kostenlos für Gäste der Alm, wenige Plätze'), ('Fischhausen', 47.71284, 11.87039, 'privat, Preis steht vor Ort'), ('Neuhaus, Bahnhof', 47.70568, 11.87513, STUFE)],
 'bad': [('Strandbad Schliersee', 47.72863, 11.86709, 'mit Eintritt'), ('Westerberg', 47.71990, 11.85787, 'frei, am Westufer'), ('Südufer bei Fischhausen', 47.71120, 11.86435, 'frei')],
 'spiel': [('Kurpark', 47.73313, 11.86182, '24 Meter lange Seilbahn, Wasserspiele, Sandkasten'), ('Waldfestplatz', 47.72652, 11.86988, ''), ('Westenhofen', 47.73494, 11.85248, ''), ('Seestraße', 47.72240, 11.86980, '')],
 'boot': [('Schifffahrt an der Vitalwelt', 47.73280, 11.86125, 'Ruder-, Tret- und Elektroboote'), ('Milchhäusl', 47.73374, 11.85765, 'Bootsverleih beim Café'), ('Stöger in Fischhausen', 47.71325, 11.86948, 'nach Absprache')],
 'fahrt': [('Bahnhof Schliersee', 47.73558, 11.85976, 'RB 55', 'bahn'), ('Bahnhof Fischhausen-Neuhaus', 47.70626, 11.87338, 'RB 55', 'bahn'), ('Schliersbergbahn, Talstation', 47.73798, 11.86585, 'Seilbahn zur Alm', 'seil'),
           ('Anlegestelle Vitalwelt', 47.73270, 11.86167, 'Start der Rundfahrt', 'schiff'), ('Anlegestelle Seestraße', 47.73050, 11.86791, '', 'schiff'), ('Anlegestelle Fischhausen', 47.71504, 11.86974, '20 Minuten ab Vitalwelt', 'schiff')]}
NAMEN = [('Schliersee', 47.7362, 11.8690, 'start'), ('Westenhofen', 47.7370, 11.8438, 'start'), ('Breitenbach', 47.7262, 11.8432, 'start'), ('Westerberg', 47.7182, 11.8478, 'start'), ('Fischhausen', 47.7128, 11.8722, 'start'), ('Neuhaus', 47.7046, 11.8762, 'start'), ('Insel Wörth', 47.7203, 11.8640, 'middle')]
b = [CSS, HEUTE([('wx', 'Wetter in Schliersee', '…', 'wird geladen'), ('so', 'Sonne am Ufer', '…', 'wird gerechnet'), ('w', 'Wasser im Schliersee', '…', 'wird geladen'),
                 ('b', 'Schliersbergbahn', 'Zeiten', '<a href="https://schliersbergalm.com/">beim Betreiber</a>'), ('s', 'Schiff ab Vitalwelt', 'Mai bis September', '<a href="#schiff">Zeiten weiter unten</a>')]),
 f'<p class="kl" style="margin:4px 0 0">Vorhersage: Deutscher Wetterdienst, eigene Auswertung. Wasser: gemessen{q(*LFU)}. Bahn und Schiff: übliche Zeiten{q(*SB)}{q(*SCH)}.</p>',
 H2('zeit', 'Was sich heute noch ausgeht'), P('<span id="st-satz">Gehzeiten hin und zurück, ohne Einkehr.</span>'),
 ZEIT([dict(t='Kurpark, Seestraße und zurück', x='2,9 km ab Bahnhof, eben', min=45, href='#karte'), dict(t='Halb um den See, zurück mit dem Zug', x='5,2 km, fast eben', min=80, href='#rundweg'), dict(t='Einmal ganz um den See', x='7,3 km, fast eben', min=110, href='#rundweg'),
       dict(t='Schliersbergalm zu Fuß', x='hin und zurück ab Talstation', min=105, href='/huetten.html#schliersbergalm'), dict(t='Schliersbergalm mit der Seilbahn', x='sie fährt im Winter bis 18 Uhr, im Sommer bis 22 Uhr', bis='16:30,20:30', href='/huetten.html#schliersbergalm'), dict(t='Bodenschneidhaus', x='ab Neuhaus, hin und zurück', min=165, href='/huetten.html#bodenschneidhaus')]),
 P('Im Schnee dauert alles länger. Vor Bergtouren im Winter die <a href="/content/winter/index.html">Lage am Berg</a> ansehen.'),
 H2('tage', 'Sechs Ideen für einen Tag'),
 IDEE('Halb um den See, zurück mit dem Zug', 'Rund 1:20 Stunden, weg von der Straße.', [
   'Vom Bahnhof Schliersee zum Kurpark und am Westufer entlang nach Süden.', 'Weiter zum Bahnhof Fischhausen-Neuhaus, zusammen 5,2 km.', f'Mit der RB 55 eine Station zurück, sie fährt jede Stunde.{q(*DAV)}'],
   f'<p>Der Seeweg ist zum größten Teil geteert und gut befahrbar, auch mit Kinderwagen und Rollstuhl. An ein paar kurzen Anstiegen hilft eine Begleitung.{q(*RUND)}</p>'),
 IDEE('Mit dem Schiff hinüber, zu Fuß zurück', 'Von Mai bis September, rund zwei Stunden.', [
   f'Ab Vitalwelt mit dem Schiff nach Fischhausen: 20 Minuten{q(*FAQ)}, 5 €{q(*SPR)}.', 'Am Ostufer zurück nach Schliersee: 2,7 km, 40 Minuten. Ruhiger ist das Westufer: 4,8 km, gut eine Stunde.'],
   f'<p>Von der Anlegestelle sind es auch nur 15 Minuten zum Wasmeier-Freilichtmuseum.{q(*FAQ)} Für Schiff und Museum gibt es ein gemeinsames Ticket.{q(*SCH)}</p>'),
 IDEE('Hinauf zur Schliersbergalm', 'Der schnellste Blick von oben auf den See.', [
   f'Mit der Seilbahn in 4 bis 5 Minuten, spätestens alle Viertelstunde. Zu Fuß rund eine Stunde ab Dekan-Maier-Weg.{q(*SB)}', 'Oben: Einkehr, Spielplatz und Minigolf.',
   f'Die Sommerrodelbahn fährt nur, wenn es trocken ist und kein Schnee liegt.{q(*SB)}'],
   f'<p>Zur Talstation sind es vom Bahnhof 10 bis 15 Minuten zu Fuß. Parken kostet dort nichts, es gibt aber nur wenige Plätze.{q(*SB)}</p>'),
 IDEE('Mit Kindern am See', 'Spielplatz, Boot und Schiff liegen direkt nebeneinander.', [
   f'Spielplatz am Kurpark: 24 Meter lange Seilbahn, Wasserspiele und ein Sandkasten für die Kleinen. Handtuch und Kleidung zum Wechseln einpacken.{q(*SPIEL)}', f'Nebenan Boote leihen: Tretboot ab 10 €, Ruderboot ab 8 € für die halbe Stunde.{q(*BPR)}',
   f'Toiletten gibt es kostenlos in der Vitalwelt.{q(*SPIEL)}'], '<p>Mehr davon unter <a href="/content/familie/index.html">Familie</a>.</p>'),
 IDEE('Bei Regen oder Frost', 'Therme, Eislaufen, Brennerei oder Museum.', [
   f'Vitaltherme monte mare: täglich 10 bis 20 Uhr, zwei Stunden 9 €, bis 17 Jahre 6 €, am Wochenende und feiertags 2,50 € mehr. Am 31. Dezember zu, am 1. Januar ab 12 Uhr.{q(*MM)}',
   f'Eislaufen am Freudenberg: nur nach längerem Frost, dann täglich 14 bis 17 Uhr, dienstags und freitags auch 19 bis 21:30 Uhr. 3 €, Kinder 2 €, Schlittschuhe 5 €.{q(*EIS)} <a href="https://tsv-schliersee-eishockey.de/Eisstadion-Schliersee/Aktuelles/" target="_blank" rel="noopener">Heute offen?</a>',
   'Whisky-Destillerie SLYRS in Neuhaus: das ganze Jahr täglich offen, rund 1 km vom Bahnhof Fischhausen-Neuhaus.', 'Lantenhammer in Hausham: an Feiertagen zu. Wasmeier-Freilichtmuseum: wieder ab 26. März 2027.'],
   '<p><a href="/content/schlechtwetter/index.html">Adressen und Öffnungszeiten</a></p>'),
 IDEE('Von der Oberen Firstalm hinunter', 'Drei Wege ins Tal, zurück mit Bahn und Bus. Nur in der schneefreien Zeit.', [
   '<a href="/content/wandern/touren/w33.html">Zu den Josefsthaler Wasserfällen</a>: 4,6 km, rund 1:40 Stunden, nur bergab.', '<a href="/content/wandern/touren/w29.html">Über das Bodenschneidhaus nach Neuhaus</a>: 7 km, rund 2:40 Stunden bis zum Bahnhof.',
   '<a href="/content/wandern/touren/w31.html">Über die Schliersbergalm nach Schliersee</a>: 13,7 km, knapp 5 Stunden.'], '<p>Karte, Höhenprofil und GPX sind bei jeder Tour dabei.</p>'),
 H2('karte', 'Karte: Toiletten, Parken, Baden'), KARTEN('schliersee', PUNKTE, NAMEN, 'Karte des Schliersees'),
 f'<p class="kl">Grün: der Weg um den See. Karte gezeichnet nach OpenStreetMap{q(*OSM)}, Parkplätze mit den Angaben der Tourist-Info abgeglichen. Einzelne Toiletten können im Winter zu sein.</p>',
 H2('sonne', 'Wo die Sonne am längsten bleibt'), P('<span id="so-satz">Die Berge werfen früh Schatten, aber nicht überall gleich.</span>'), SONNE(),
 '<p class="kl">Gerechnet aus Sonnenstand und Gelände (Copernicus GLO-30), auf etwa 10 Minuten genau. Wolken, Häuser und Bäume direkt am Platz zählen nicht mit.</p>',
 H2('rundweg', 'Rund um den See'), P('Die ganze Runde hat 7,3 km und dauert knapp zwei Stunden. Das Westufer liegt abseits der Straße, am Ostufer geht es ein Stück neben der Bundesstraße entlang.'),
 MEHR('Die fünf Etappen', PL([('Kurpark – Westerberg', 'Westufer', '2,5 km<br>40 Min.'), ('Westerberg – Südufer', '', '1,2 km<br>20 Min.'), ('Südufer – Fischhausen', '', '0,5 km<br>8 Min.'), ('Fischhausen – Strandbad', 'Ostufer, zum Teil an der Straße', '2,0 km<br>30 Min.'), ('Strandbad – Kurpark', 'Seestraße', '1,0 km<br>15 Min.')])),
 f'<p class="kl">Eigene Messung auf dem Seeweg{q(*OSM)}, gerechnet mit 4 km in der Stunde.</p>',
 H2('berge', 'Welcher Berg ist das?'), P('Der Blick vom Steg an der Vitalwelt nach Süden. Das Foto lässt sich zur Seite schieben.'),
 BERGE('schliersee-berge.webp', 'Blick vom Steg an der Vitalwelt über den Schliersee nach Süden, in der Mitte Jägerkamp und Brecherspitz', 1400, 450, 860,
       [('Hirschgröhrkopf', '1.272', 215, 68), ('Jägerkamp', '1.746', 518, 158), ('Brecherspitz', '1.683', 882, 145), ('Westerberg', '1.328', 1339, 103)],
       'Eigene Aufnahme. Standort und Gipfel aus dem Geländemodell berechnet. Die Obere Firstalm liegt auf der anderen Seite des Brecherspitz, von dort gibt es den <a href="/content/panorama/index.html">Rundumblick</a>.'),
 H2('wasser', 'Wie warm ist der See?'), P(f'Der Schliersee wird schnell warm. Von Mitte Juni bis Anfang September hat er meist 20 °C und mehr, im Juli an neun von zehn Tagen. Der <a href="/content/tegernsee/index.html#wasser">Tegernsee</a> bleibt im Hochsommer rund 2 °C kühler. Wärmster Messwert: 27,0 °C am 24. August 2023.{q(*LFU)}'),
 WASSER('schliersee', 'Schliersee', 'tegernsee', 'Tegernsee'), '<p class="kl">Eigene Auswertung der Tageswerte von 2016 bis 2026.</p>',
 P('Strandbad, freie Badestellen und Wasserqualität: <a href="/content/limnologie/index.html">Seen und Baden</a>.'),
 '<h3 id="eis" style="margin:22px 0 4px;font-size:1.2rem;scroll-margin-top:140px">Friert der See zu?</h3>',
 P(f'Manchmal. In den acht Wintern von 2018/19 bis 2025/26 war er zweimal zu: im Februar 2019 und Ende Januar 2026. Im Februar 2022 war gut die Hälfte weiß, in den anderen Wintern höchstens der Rand.{q(*S2)}'),
 P('<strong>Auf das Eis nur, wenn die Gemeinde es ausdrücklich freigibt.</strong> Von oben sieht man nicht, ob es trägt.'),
 SATELLIT(), '<p class="kl">Beide Seen am 30. Januar 2026, gleicher Maßstab. Enthält veränderte Copernicus-Sentinel-Daten 2026, eigene Auswertung. Dünnes, klares Eis ist auf solchen Bildern kaum zu erkennen.</p>',
 H2('parken', 'Parken: was es kostet'), P(f'Auf den Plätzen der Gemeinde rund um den See gilt seit September 2026 ein Preis, täglich von 8 bis 20 Uhr:{q(*PBHF)}'),
 PL([('bis 1 Stunde', '', 'frei'), ('bis 2 Stunden', '', '2&nbsp;€'), ('bis 3 Stunden', '', '4&nbsp;€'), ('bis 4 Stunden', '', '6&nbsp;€'), ('länger, ganzer Tag', '', '12&nbsp;€')]),
 P('E-Autos stehen auf den meisten dieser Plätze drei Stunden frei.'), P('<strong>Kostenlos geht es hier:</strong>'),
 PL([('Ostufer an der B 307', f'rund 30 Plätze ohne Zeitlimit, gut für die Seerunde{q(*POST)}', 'frei'), ('Talstation Schliersbergbahn', f'für Gäste der Alm, wenige Plätze{q(*SB)}', 'frei'), ('Kirche Westenhofen', f'höchstens 2 Stunden, mit Parkscheibe{q(*PKIR)}', 'frei'), ('Mit Gästekarte', f'auf allen Plätzen der Gemeinde, die Kartennummer in der Parkster-App als Rabattcode eingeben. Am Spitzingsee gilt das nicht.{q(*GKP)}', 'frei')]),
 P('<strong>Am Bahnhof aufpassen:</strong>'),
 PL([('Parkplatz monte mare', f'Liegt direkt neben dem Gemeindeplatz und kostet Tag und Nacht, ohne freie Stunde. Eine Kamera liest das Kennzeichen, ein Verstoß kostet 49,76 €. Nur Gäste von Bad und Restaurant bekommen die Gebühr erlassen.{q(*PMM)}', '2&nbsp;€ je<br>Stunde', 1)]),
 H2('zufuss', 'Zu Fuß vom See zur Hütte'), '<h3 style="margin:14px 0 0;font-size:1.05rem">Auch im Winter offen</h3><ul class="ts-w">',
 HU('schliersbergalm', 'Schliersbergalm, 1.061 m', 'rund 1 Stunde ab Schliersee, oder mit der Seilbahn'), HU('almbad-huberspitz', 'Almbad Huberspitz, 1.050 m', '35 bis 40 Minuten ab Hausham, nur Freitag bis Sonntag und feiertags'), HU('bodenschneidhaus', 'Bodenschneidhaus, 1.365 m', '1:30 Stunden ab Neuhaus, 2 Stunden ab Schliersee'),
 '</ul><h3 style="margin:14px 0 0;font-size:1.05rem">Nur in der Almsaison</h3><ul class="ts-w">', HU('gindelalm', 'Gindelalm, 1.242 m', '1:30 Stunden ab Schliersee oder Hausham'), HU('kreuzbergalm', 'Kreuzbergalm, 1.223 m', '1:30 Stunden ab Parkplatz Hennerer'), HU('ankelalm', 'Ankelalm, 1.285 m', '1:30 Stunden ab Neuhaus'), '</ul>',
 P('Ruhetage und wo es nur mit Bargeld geht, stehen im <a href="/huetten.html">Hüttenführer</a>.'),
 H2('schiff', 'Schiff und Boote'),
 P(f'Von Mai bis September fährt das Schiff täglich zwischen 11 und 17 Uhr{q(*SCH)}, immer 5 Minuten nach der vollen Stunde ab Vitalwelt{q(*FAQ)}. Die Runde dauert 45 Minuten, mit Halt in Fischhausen und an der Seestraße. Es fährt ab 10 Personen, im April und Oktober nur bei schönem Wetter.{q(*SCH)}'),
 PL([('Rundfahrt', 'Kinder von 6 bis 13 Jahren 5 €, jüngere frei', '9,50&nbsp;€'), ('Vitalwelt – Fischhausen', 'einfache Fahrt', '5&nbsp;€'), ('Ruderboot', 'eine Stunde 12 €', '½ Std. 8&nbsp;€'), ('Tretboot', 'eine Stunde 16 €', '½ Std. 10&nbsp;€'), ('Elektroboot', 'eine Stunde ab 26 €', '½ Std. ab 16&nbsp;€')]),
 P(f'Preislisten von 2024.{q(*SPR)}{q(*BPR)} Bezahlt wird bar. Hunde fahren kostenlos mit, die Gästekarte gilt auf dem Schiff nicht.{q(*FAQ)} Auskunft: <a href="tel:+498026922786">08026 922786</a>.'),
 P(f'<strong>Insel Wörth:</strong> Sie ist für Feiern vermietet, das Schiff fährt an ihr vorbei.{q(*INSEL)} Nur wenn sie für Tagesgäste offen ist, hält es dort. Das steht dann am Steg der Vitalwelt.{q(*FAQ)}'),
 H2('bus', 'Bahn und Bus'),
 P(f'<strong>Mit Gästekarte sind Bahn und Bus frei.</strong> Wer in Schliersee, Fischbachau oder Bayrischzell übernachtet, bekommt sie vom Gastgeber. Zusammen mit dem Ausweis gilt sie als Fahrkarte in allen Zügen und Bussen der MVV-Zonen 6 bis 9.{q(*GK)}'),
 P('Alle anderen brauchen einen Fahrschein für Bahn und Bus zusammen, der Landkreis gehört zum MVV. Mehr dazu unter <a href="/anreise.html">Anreise</a>.'),
 '<ul class="ts-w">' + LI('RB 55', f'München – Miesbach – Hausham – Schliersee – Fischhausen-Neuhaus – Bayrischzell, jede Stunde.{q(*DAV)}') + LI('362', f'Schliersee – Neuhaus – Spitzingsattel – Spitzingsee. Vom Bahnhof Schliersee zum Sattel braucht er rund 15 bis 20 Minuten.{q(*B362)}') + LI('355', f'Schliersee – Gmund – Tegernsee: verbindet die beiden Seen ohne Umweg über Holzkirchen.{q(*NETZ)}') + '</ul>',
 P('Genaue Zeiten für den eigenen Tag: <a href="https://www.mvv-muenchen.de/" target="_blank" rel="noopener">MVV-Auskunft</a>. Wann abends der letzte Bus vom Berg fährt, steht unter <a href="/content/heimweg/index.html">Heimweg</a>.'),
 H2('sicher', 'Sicher auf dem Wasser'),
 '<ul class="ts-w">' + LI('Orange Blitze am Ufer', f'40 in der Minute heißt: starker Wind kommt. 90 heißt Sturm, dann sofort ans Ufer. Die Leuchten laufen vom 1. April bis 31. Oktober, 7 bis 22 Uhr.{q(*STU)}')
 + LI('Gelbe Bojen', f'Dahinter liegen Schutzzonen für Tiere und Pflanzen. Bitte draußen bleiben.{q(*LRA)}') + LI('Rund um die Schiffsstege', f'Im Umkreis von 100 Metern darf niemand das Schiff behindern, auch nicht beim Baden. Boote dürfen dort nicht festmachen.{q(*SVO)}')
 + LI('Eigenes Boot', f'Ruderboote und Segelboote bis 9,20 Meter ohne Motor sind frei. Motorboote, Elektro-Foils und das Übernachten auf dem See sind verboten.{q(*LRA)}') + LI('Notruf', '<a href="tel:112">112</a>') + '</ul>',
 P('Zum Nachbarn: <a href="/content/tegernsee/index.html">Ein Tag am Tegernsee</a>.'),
 q.liste().replace('📚 ', ''), DATEN('schliersee', 47.7363, 11.8597, 784), '<script src="/js/seetag.js?v=20261229a" defer></script><script src="/js/schliersee.js?v=20261229b" defer></script>']
if __name__ == '__main__':
    seite('content/schliersee/index.html', 'Ein Tag am Schliersee: Rundweg, Schliersbergalm, Schiff, Bus und Bahn', 'Ein Tag am Schliersee', 'Um den See, hinauf zur Alm, wo die Sonne bleibt und was Parken kostet.',
          FIG('Schliersbergalmausblickschliersee.webp', 'Blick von der Schliersbergalm über den Schliersee', 'Blick von der Schliersbergalm, eigene Aufnahme.'),
          [('jetzt', 'Heute'), ('zeit', 'Noch Zeit?'), ('tage', 'Ideen'), ('karte', 'Karte'), ('sonne', 'Sonne'), ('rundweg', 'Rundweg'), ('berge', 'Berge'), ('wasser', 'Wasser'), ('parken', 'Parken'), ('zufuss', 'Hütten'), ('schiff', 'Schiff & Boote'), ('bus', 'Bahn & Bus'), ('sicher', 'Sicherheit')], FEST_LEER(''.join(b)),
          'Schliersee heute: Wetter, Sonne am Ufer, Wassertemperatur, Schliersbergbahn und Schiff. Dazu Karte mit Toiletten und Parkplätzen samt Preisen, Rundweg, Hütten, Bahn und Bus.', 'Schliersee', '← <a href="/content/regional/index.html">Die Region</a> · <a href="/content/wandern/index.html">Wandern</a>')
