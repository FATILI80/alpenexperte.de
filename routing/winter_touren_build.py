#!/usr/bin/env python3
"""Baut die Winter-Tourenseiten (Skitouren + Schneeschuh) neu auf.

Kopf (Meta, CSS, Navigation) und Footer der bestehenden Seiten bleiben erhalten.
Der Inhalt von <main> wird durch verifizierte Tourendaten mit Quellen ersetzt.
Alle Zahlen stammen aus den unten je Tour verlinkten Quellen; Höhenmeter ab der
Oberen Firstalm (1.375 m) sind Gipfelhöhe minus 1.375 m (reine Differenz).
"""
import re, html

FIRSTALM = 1375

LAWINE = ('<div style="background:#fef2f2;border-left:5px solid #b91c1c;padding:14px 16px;border-radius:10px;margin:0 0 24px;color:#1f2933;">'
          '<strong style="color:#991b1b;">Lawinen: vor jeder Tour den aktuellen Lagebericht lesen.</strong> '
          'Kein Hang ist „lawinensicher“ – die Gefahr hängt von Neuschnee, Wind, Temperatur und Exposition des Tages ab. '
          'LVS-Gerät, Sonde und Schaufel gehören bei jeder Skitour und jeder Schneeschuhtour abseits geräumter Wege in den Rucksack. '
          '<a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">Lawinenwarndienst Bayern</a> · '
          'Notruf <strong>112</strong> (Bergwacht).</div>')

SKITOUR_AFF = ('Tourenski & Felle', 'https://www.amazon.de/s?k=Tourenski+Felle&linkCode=ll2&tag=bb8ozi-21')
SCHNEESCHUH_AFF = ('Schneeschuhe', 'https://www.amazon.de/s?k=Schneeschuhe+Wandern&linkCode=ll2&tag=bb8ozi-21')

TOUREN = {
 'content/winter/skitouren/taubenstein.html': dict(
  title='Taubenstein (1.692 m) – Skitour vom Spitzingsee',
  desc='Taubenstein-Skitour vom Spitzingsee: rund 510 Hm über die ehemalige Piste zum Taubensteinsattel, rund 600 Hm bis zum Gipfel. Daten mit Quellen.',
  crumb=('Skitouren','/content/winter/skitouren/index.html'), name='Taubenstein', icon='🏔️',
  lead='Seit die Taubensteinbahn im Winter nicht mehr fährt (Skibetrieb am Taubenstein 2015 eingestellt), gehört die alte Piste den Tourengehern. Leichte, beliebte Tour – der Gipfel selbst ist ein kleiner Felskopf, im Winter bleibt man meist am Sattel.',
  fakten=[('Gipfel','Taubenstein 1.692 m'),('Start','Spitzingsee, Parkplatz Taubensteinbahn (1.086 m)'),
          ('Höhenmeter','rund 510 Hm bis zum Taubensteinsattel (1.592 m), rund 600 Hm bis zum Gipfel'),
          ('Aufstieg','rund 1:30 h bis zum Sattel'),('Schwierigkeit','leicht bis zum Sattel; der Gipfelaufbau ist eine steile Felsrinne mit Drahtseil, nur zu Fuß'),
          ('Einkehr','Obere Maxlraineralm (täglich offen), Schönfeldhütte (bis 10. Januar 2027 täglich, danach Donnerstag bis Sonntag). Das Taubensteinhaus hat im Winter zu und keinen Winterraum'),
          ('Ab Oberer Firstalm','Gipfel liegt 317 m über der Alm; Zustieg über Spitzingsattel/Spitzingsee')],
  route=['Vom Parkplatz an der Talstation der Taubensteinbahn der ehemaligen Piste nach; ein Stück geht es steil an den Liftmasten durch den Wald.',
         'Flach weiter in den Lochgraben und den steileren Hang hinauf zum Taubensteinsattel (1.592 m) zwischen Rauhkopf und Taubenstein.',
         'Der Gipfelaufbau ist eine kurze, drahtseilgesicherte Felsrinne. Im Winter meist Skidepot am Sattel und nur bei sicheren, griffigen Verhältnissen zu Fuß hinauf – sonst ist der Sattel das Ziel.',
         'Abfahrt über die alte Piste durch den Lochgraben; im flachen Mittelteil muss man schieben.'],
  hinweis='Die Taubensteinbahn fährt nur im Sommer. An Rauhkopf und Lämpersberg liegen Schutzgebiete: auf der Route bleiben, mehr unter <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>. Über den Taubensteinsattel führt auch das letzte Stück der <a href="/content/winter/skitouren/rotwand.html">Rotwand-Reibn</a>.',
  aff=SKITOUR_AFF,
  quellen=[('DAV München & Oberland, alpinwelt 4/2015 – Skitouren auf den aufgelassenen Pisten am Taubenstein (PDF): Start 1.086 m, 520 Hm, 1,5 h, leicht','https://www.alpenverein-muenchen-oberland.de/uploads/images/quXDtdW8KTYAmijoMd1CJQ/pistentouren_taubenstein.pdf'),
           ('DAV München & Oberland – Taubensteinhaus: kein Winterbetrieb, kein Winterraum, nächste Saison ab Mai 2027','https://www.alpenverein-muenchen-oberland.de/taubensteinhaus'),
           ('DAV – Natürlich auf Tour: Karte der empfohlenen Ski- und Schneeschuhrouten Spitzingsee-Rotwand (PDF)','https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf'),
           ('DAV München & Oberland – Taubenstein: Felsrinne mit Drahtseil zum Gipfel','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/taubenstein_bikehike'),
           ('Obere Maxlraineralm – täglich offen','https://www.obere-maxlraineralm.com/'),
           ('DAV München & Oberland – Schönfeldhütte','https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/schoenfeldhuette')]),
 'content/winter/skitouren/rotwand.html': dict(
  title='Rotwand (1.884 m) – Skitour & Rotwand-Reibn',
  desc='Rotwand-Skitour vom Spitzingsee: rund 800 Hm zum Gipfel, als Rotwand-Reibn rund 1.200 Hm in 6 Stunden. Rotwandhaus 1.737 m. Daten mit Quellen.',
  crumb=('Skitouren','/content/winter/skitouren/index.html'), name='Rotwand', icon='⛰️',
  lead='Der höchste Gipfel im Landkreis Miesbach. Direkt über die Forststraße zum Rotwandhaus und auf den Gipfel – oder als Rotwand-Reibn, der große Skitourenklassiker am Spitzingsee mit mehrmaligem Auf- und Abfellen.',
  fakten=[('Gipfel','Rotwand 1.884 m'),('Start','Spitzingsee, Kirche (1.090 m), Bushaltestelle „Spitzingsee Kirche“'),
          ('Höhenmeter','direkt rund 800 Hm · Reibn rund 1.200 Hm'),
          ('Zeit','direkt rund 2:30 h über den Gipfel zum Rotwandhaus · Reibn rund 6 h gesamt'),
          ('Strecke Reibn','rund 14 km'),('Schwierigkeit','mittelschwer; Reibn mit Passagen über 35 Grad und Hängen in fast allen Richtungen, nur bei sicheren Lawinenverhältnissen'),
          ('Einkehr','Rotwandhaus 1.737 m. Das Taubensteinhaus hat im Winter zu'),
          ('Ab Oberer Firstalm','Gipfel liegt 509 m über der Alm; Zustieg über Spitzingsee')],
  route=['Von der Kirche in Spitzingsee Richtung Valepp, kurz darauf links auf die Forststraße (Wegweiser Rotwand). Bei der Bergwachthütte (1.205 m) rechts über die Brücke, weiter an der Wildfeldalm (1.607 m) vorbei und in einer langen Querung zum Rotwandhaus (1.737 m). In der Querung besonders auf die Lawinenlage achten.',
         'Vom Rotwandhaus rund 150 Hm über die steilere Südseite zum Gipfel; auch sie kann lawinengefährdet sein.',
         'Reibn: vom Rotwandhaus über die Kümpflscharte (1.695 m) oder den Auerspitz (1.811 m) zur Großtiefentalalm, Aufstieg zum Miesingsattel (1.703 m), Abfahrt zur Kleintiefentalalm, hinüber zum Taubensteinhaus und zum Taubensteinsattel (1.592 m), Abfahrt über die alte Piste zum Spitzingsee.',
         'Direkte Variante: Abfahrt wie Aufstieg.'],
  hinweis='Die Straße zum Rotwandhaus ist im Winter meist gewalzt; mit Fahrzeugen der Hütte und mit Rodlern rechnen. Beiderseits der Straße und am Lämpersberg liegen Schutzgebiete: auf der Route bleiben, mehr unter <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>.',
  aff=SKITOUR_AFF,
  quellen=[('DAV – Klassiker Rotwand-Reib’n (2026): Etappen mit zusammen 13,9 km, 1.230 Hm und 6 h, Hinweise zu Lawinen','https://www.alpenverein.de/artikel/klassiker-rotwand-reibn_bc7eb889-8a3c-4d7c-b38c-c0e48ee299d8'),
           ('DAV München & Oberland – Rotwandreibn, Skitour: 1.200 Hm, 6 h, mittelschwer','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/rotwandreibn_skitour'),
           ('DAV – Natürlich auf Tour: Karte der empfohlenen Ski- und Schneeschuhrouten Spitzingsee-Rotwand (PDF)','https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf'),
           ('DAV München & Oberland – Taubensteinhaus: kein Winterbetrieb','https://www.alpenverein-muenchen-oberland.de/taubensteinhaus')]),
 'content/winter/skitouren/brecherspitz.html': dict(
  title='Brecherspitz-Westgipfel – Skitour über die Firstalmen',
  desc='Skitour auf den Brecherspitz-Westgipfel (rund 1.630 m) vom Kurvenlift über Untere und Obere Firstalm: rund 520 Hm. Hauptgipfel 1.683 m nur zu Fuß über den Grat. Mit Quellen.',
  crumb=('Skitouren','/content/winter/skitouren/index.html'), name='Brecherspitz', icon='🗻',
  lead='Die kurze Hausrunde direkt an der Oberen Firstalm. Ziel ist im Winter der Westgipfel mit der Windmessstation des Lawinenwarndienstes; der ausgesetzte Grat zum Hauptgipfel wird selten begangen.',
  fakten=[('Ziel','Brecherspitz-Westgipfel rund 1.630 m; Hauptgipfel 1.683 m'),
          ('Start','Parkplatz Kurvenlift (1.110 m) oder Spitzingsattel (1.127 m)'),
          ('Höhenmeter','rund 520 Hm ab Kurvenlift, rund 500 Hm ab Spitzingsattel'),('Zeit','rund 3 h hin und zurück'),('Schwierigkeit','leicht bis mittel; der Grat zum Hauptgipfel ist ausgesetzt und bei Vereisung sehr gefährlich'),
          ('Einkehr','Untere Firstalm 1.318 m, Obere Firstalm 1.375 m'),
          ('Ab Oberer Firstalm','rund 255 Hm und 1,3 km bis zum Westgipfel – die kürzeste Skitour ab der Alm')],
  route=['Vom Parkplatz Kurvenlift auf dem geräumten Fahrweg zur Unteren Firstalm (1.318 m), erst etwas steiler durch den Wald, dann flacher.',
         'Rechts hinauf zur Oberen Firstalm (1.375 m). Vom Spitzingsattel führt alternativ der für Autos gesperrte Fahrweg (Trautweinweg) herauf – das ist auch die Rodelbahn, also auf Schlittenfahrer achten.',
         'Hinter der Oberen Firstalm durch eine Schneise auf den freien Südwesthang und in Kehren zum Westgipfel mit der Windmessstation; ganz oben wird es kurz steiler.',
         'Abfahrt über den Südwesthang, zurück zu den Firstalmen und zum Ausgangspunkt.'],
  hinweis='Der Westgipfel geht auch mit Schneeschuhen. Der Grat zum Hauptgipfel ist nichts für Einsteiger. Südlich und östlich des Grats liegt ein Wald-Wild-Schongebiet: dort bitte weder gehen noch fahren, mehr unter <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>.',
  aff=SKITOUR_AFF,
  quellen=[('Markt Schliersee – Skitour vom Kurvenlift zum Brecherspitz-Westgipfel: 3 h hin und zurück, mittel','https://www.schliersee.de/winter/schliersee-erleben/wintersport/'),
           ('DAV München & Oberland – Obere Firstalm und Brecherspitz im Winter: freier Südwesthang hinter der Alm, auch mit Schneeschuhen','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/obere-firstalm_winter-bergwanderung'),
           ('DAV München & Oberland – Brecherspitz-Westgipfel (1.630 m), Skitour ab Neuhaus: Grat bei Vereisung sehr gefährlich','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/brecherspitz-westgipfel_skitour'),
           ('DAV – Natürlich auf Tour: Karte der empfohlenen Routen und Schongebiete (PDF)','https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf'),
           ('Bayerische Vermessungsverwaltung – Geländemodell DGM1 (offene Daten): Westgipfel 1.632 m, Kurvenlift 1.110 m; eigene Abfrage vom 27.12.2026','https://geodaten.bayern.de/opengeodata/OpenDataDetail.html?pn=dgm1')]),
 'content/winter/skitouren/bodenschneid.html': dict(
  title='Bodenschneid (1.669 m) – Skitour',
  desc='Bodenschneid-Skitour: von Neuhaus über das Bodenschneidhaus rund 830 Hm oder vom Kurvenlift über Untere Firstalm und Suttenstein rund 560 Hm. Daten mit Quellen.',
  crumb=('Skitouren','/content/winter/skitouren/index.html'), name='Bodenschneid', icon='🌄',
  lead='Ruhiger als die Berge rund um den Spitzingsee. Zwei Anstiege, beide auf der Routenkarte des Alpenvereins: von Neuhaus durchs Dürnbachtal über das Bodenschneidhaus – und von der Unteren Firstalm über den Suttenstein und den langen Rücken.',
  fakten=[('Gipfel','Bodenschneid 1.669 m'),
          ('Variante A','Neuhaus, Parkplatz Dürnbachstraße (841 m) – Bodenschneidhaus (1.365 m) – Gipfel: rund 830 Hm. Bis zur Hütte leicht, rund 1:30 h; das Stück zum Gipfel nur für Geübte bei besten Verhältnissen'),
          ('Variante B','Spitzingsee, Parkplatz Kurvenlift (1.110 m) – Untere Firstalm (1.318 m) – Suttenstein (1.398 m) – Gipfel: rund 560 Hm'),
          ('Einkehr','Bodenschneidhaus 1.365 m (DAV, ganzjährig geöffnet) · Untere Firstalm'),
          ('Bahn','Variante A: 1,1 km zu Fuß ab Bahnhof Fischhausen-Neuhaus, 15 bis 20 Minuten bis zum Parkplatz'),
          ('Ab Oberer Firstalm','Gipfel liegt 294 m über der Alm; Variante B beginnt an der Unteren Firstalm')],
  route=['Variante A: Vom Wanderparkplatz im Dürnbachtal auf Fahrwegen durch den Wald zum Bodenschneidhaus.',
         'Vom Bodenschneidhaus über den steilen Nordhang zum Gipfel (rund 300 Hm). Der Alpenverein führt dieses Stück als „nur für Geübte bei besten Verhältnissen“, die Hütte warnt vor Lawinen. Sonst ist das Bodenschneidhaus das Ziel.',
         'Variante B: Vom Kurvenlift auf dem Fahrweg zur Unteren Firstalm, am Pistenrand zum Suttenstein (1.398 m) und nach Nordwesten über den teils bewaldeten Rücken zum Gipfel. Am Pistenrand gelten die Regeln des Skigebiets.',
         'Abfahrt jeweils wie Aufstieg. In den steilen Nord- und Nordosthängen Richtung Krettenburg und Bodenschneidhaus liegt im Frühjahr oft noch viel Schnee, dann rät der Alpenverein dringend von diesen Abstiegen ab.'],
  hinweis='Die Bodenschneid wird nicht mit einer Bahn erschlossen – Start ist immer im Tal bzw. am Spitzingsee. Das Bodenschneidhaus warnt: Der Sommerweg unterhalb des Gipfels ist im Winter nicht begehbar, er führt durch ein Lawinengebiet. An Rinnerspitz und Wasserspitz liegt ein Wald-Wild-Schongebiet, mehr unter <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>.',
  aff=SKITOUR_AFF,
  quellen=[('DAV – Natürlich auf Tour: Karte der empfohlenen Ski- und Schneeschuhrouten Spitzingsee-Rotwand (PDF)','https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf'),
           ('Bodenschneidhaus (DAV Sektion Bodenschneid) – Aufstiege ab Bahnhof und ab Spitzingsattel, Hinweise für den Winter','https://bodenschneidhaus.de/'),
           ('DAV München & Oberland – Bodenschneid ab Parkplatz Kurvenlift über den Suttenstein: 560 Hm','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/bodenschneid_bergwanderung'),
           ('DAV München & Oberland – Wanderparkplatz Dürnbachstraße: 841 m, 1,1 km und 15 Minuten vom Bahnhof','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/brecherspitz-westgipfel_skitour')]),
 'content/winter/schneeschuh/spitzingsee-runde.html': dict(
  title='Spitzingsee Rundweg: Länge, Dauer, im Winter', h1='Spitzingsee Rundweg im Winter',
  desc='Rundweg um den Spitzingsee: rund 3 km, fast eben, etwa eine Stunde. Wie er im Winter zu gehen ist, mit Start, Parken und Einkehr.',
  crumb=('Schneeschuh','/content/winter/schneeschuh/index.html'), name='Spitzingsee-Runde', icon='❄️',
  lead='Der Rundweg um den Spitzingsee ist rund 3 km lang, fast eben und dauert etwa eine Stunde. Er ist auch im Winter leicht und gut mit Kindern machbar – Schneeschuhe braucht es nur nach viel Neuschnee, sonst reichen Winterschuhe und Grödel.',
  fakten=[('Länge','rund 3 km (selbst gemessen 3,1 km; die Tourist-Info nennt je nach Startpunkt 2,8 und 3,4 km)'),('Höhenmeter','unter 30 Hm'),('Zeit','ca. 1 h, gemütlich mit Fotopausen 1,5 h'),
          ('Start','Ort Spitzingsee, z. B. Parkplatz Taubensteinbahn am Ostufer'),
          ('Schwierigkeit','leicht'),('Einkehr','u. a. Alte Wurzhütte, Albert-Link-Hütte (kurzer Abstecher)'),
          ('Ab Oberer Firstalm','Abstieg zum See ca. 290 Hm; die Runde selbst ist flach')],
  route=['Im Ort Spitzingsee starten und dem Uferweg rund um den See folgen.',
         'Am Südende Richtung Valepp liegt die Alte Wurzhütte; wer verlängern will, geht zur Albert-Link-Hütte weiter (Runde dann rund 5 km, 60 Hm).',
         'Auf der anderen Seeseite zurück zum Ausgangspunkt. Am Westufer ist der Weg stellenweise nur 1,40 m breit, einzelne kurze Stücke sind bis 23 % steil; im Winter kann es glatt sein.'],
  hinweis='Das Eis nur betreten, wenn die Gemeinde es ausdrücklich freigibt. Eine solche Freigabe ist nicht bekannt. Mehr unter <a href="/content/sicherheit/index.html#spitzing">Sicherheit am Spitzing</a>.',
  aff=SCHNEESCHUH_AFF, lawine=False,
  quellen=[('Alpenregion Tegernsee Schliersee – Rund um den Spitzingsee (Winterwandern): 3,4 km, 27 Hm, 1 h','https://www.tegernsee-schliersee.de/a-rund-um-den-spitzingsee'),
           ('Alpenregion Tegernsee Schliersee – barrierefreier Weg um den Spitzingsee: 2,8 km, 18 Hm, im Winter Rutschgefahr','https://web.destination.one/en/tour/accessible-hiking-trail-around-spitzingsee'),
           ('Bayern Tourismus, Reisen für Alle – Breite, Steigung und Belag des Wegs um den Spitzingsee','https://erlebe.bayern/urlaub-fuer-alle/wanderweg-um-den-spitzingsee'),
           ('Eigene Messung vom 27.12.2026 mit BRouter auf Karten von OpenStreetMap: Uferweg 3,1 km; mit Albert-Link-Hütte 4,9 km und 60 Hm; Uferlinie 2,8 km','https://www.openstreetmap.org/copyright')]),
 'content/winter/schneeschuh/firstalm.html': dict(
  title='Obere Firstalm im Winter – Schneeschuh- und Winterwanderung',
  desc='Winterwanderung zur Oberen Firstalm (1.375 m): rund 2,5 km und 245 Hm, 45 Minuten bis 1 Stunde ab Spitzingsattel. Verlängerung zum Brecherspitz-Westgipfel. Daten mit Quellen.',
  crumb=('Schneeschuh','/content/winter/schneeschuh/index.html'), name='Obere Firstalm', icon='🏡',
  lead='Die Obere Firstalm ist das Ziel der bekanntesten Rodelbahn am Spitzingsee. Hinauf geht es in 45 Minuten bis einer Stunde; mit Schneeschuhen lässt sich die Tour bis zum Brecherspitz-Westgipfel verlängern.',
  fakten=[('Ziel','Obere Firstalm 1.375 m'),('Start','Spitzingsattel (1.127 m, Bus 362) oder Parkplatz Kurvenlift (1.110 m)'),
          ('Länge','rund 2,5 km ab Spitzingsattel'),('Höhenmeter','rund 245 Hm'),('Zeit','45 min (Angabe der Alm) bis 1 h (Tourist-Info)'),('Schwierigkeit','leicht'),
          ('Verlängerung','Brecherspitz-Westgipfel rund 1.630 m: weitere 255 Hm und 1,3 km, rund 1 h, auch mit Schneeschuhen'),
          ('Einkehr','Obere Firstalm, Untere Firstalm 1.318 m')],
  route=['Vom Spitzingsattel auf dem für Autos gesperrten Fahrweg (Trautweinweg) zur Oberen Firstalm. Das ist zugleich die Rodelbahn – am Rand gehen und auf Schlittenfahrer achten.',
         'Alternative vom Parkplatz Kurvenlift: über die Untere Firstalm (1.318 m) weiter zur Oberen Firstalm.',
         'Mit Schneeschuhen: hinter der Oberen Firstalm über den freien Südwesthang zum Brecherspitz-Westgipfel; zurück wie Aufstieg. Dafür braucht es sichere Lawinenverhältnisse. Der Grat weiter zum Hauptgipfel ist ausgesetzt.'],
  hinweis='Obere Firstalm im Winter 2026/27: täglich 8–22 Uhr (Küche bis 21 Uhr), Frühstück 8–10 Uhr für 18,50 € pro Person. Mondscheinrodeln Dezember bis Mitte März, Bahn bis 22:30 Uhr beleuchtet, Schlitten 7 €. Parken am Spitzingsattel 8 €. Südlich und östlich des Brecherspitz-Grats liegt ein Wald-Wild-Schongebiet: dort bitte nicht gehen, mehr unter <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>.',
  aff=SCHNEESCHUH_AFF,
  quellen=[('Obere Firstalm – Wegbeschreibung: 2,4 km, rund 45 Minuten ab Spitzingsattel, Parken 8 €','https://firstalm.de/wegbeschreibung'),
           ('mondscheinrodeln.de – Seite der Oberen Firstalm: Zeiten, Beleuchtung, Schlittenverleih','https://mondscheinrodeln.de/'),
           ('Alpenregion Tegernsee Schliersee – Berggasthof Obere Firstalm: 2,6 km, 245 Hm, rund 1 h','https://www.tegernsee-schliersee.de/a-berggasthof-obere-firstalm'),
           ('DAV München & Oberland – Obere Firstalm und Brecherspitz im Winter, auch mit Schneeschuhen','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/obere-firstalm_winter-bergwanderung'),
           ('DAV – Natürlich auf Tour: Karte der empfohlenen Routen und Schongebiete (PDF)','https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf'),
           ('OpenStreetMap – Name und Verlauf des Trautweinwegs','https://www.openstreetmap.org/way/90235478')]),
 'content/winter/schneeschuh/rotwand.html': dict(
  title='Rotwand im Winter – Schneeschuh- und Winterwanderung',
  desc='Winterwanderung vom Spitzingsee zum Rotwandhaus (1.737 m), rund 650 Hm und 2:30 h, und auf die Rotwand (1.884 m), rund 800 Hm. Daten mit Quellen.',
  crumb=('Schneeschuh','/content/winter/schneeschuh/index.html'), name='Rotwand', icon='⛄',
  lead='Bis zum Rotwandhaus führt eine breite, meist gewalzte Forststraße – das schafft man mit Grödeln oder Schneeschuhen. Die letzten rund 150 Hm zum Gipfel folgen dem Sommerweg und sind deutlich anspruchsvoller.',
  fakten=[('Gipfel','Rotwand 1.884 m'),('Start','Spitzingsee, Kirche (1.090 m), Bushaltestelle „Spitzingsee Kirche“'),
          ('Höhenmeter','rund 650 Hm zum Rotwandhaus · rund 800 Hm zum Gipfel'),
          ('Zeit','rund 2:30 h zum Rotwandhaus · hin und zurück mit Gipfel rund 5:30 h'),
          ('Strecke','rund 13,5 km (Rotwandhaus) bzw. 15 km (Gipfel) hin und zurück'),
          ('Schwierigkeit','im Winter leicht bis mittelschwer; Grödel mitnehmen'),
          ('Einkehr','Rotwandhaus 1.737 m'),('Ab Oberer Firstalm','Gipfel liegt 509 m über der Alm; Zustieg über Spitzingsee')],
  route=['Vom Ort Spitzingsee an der Alten Wurzhütte vorbei kurz Richtung Valepp, dann links auf den breiten Fahrweg (Wegweiser Rotwand). Bei der Bergwachthütte (1.205 m) rechts halten.',
         'Weiter auf der Forststraße an der Wildfeldalm (1.607 m) vorbei und in einer langen Querung zum Rotwandhaus. In dieser Querung besonders auf die Lawinenlage achten.',
         'Vom Rotwandhaus auf dem Sommerweg zum Gipfel (rund 150 Hm). Die Südseite ist steiler und kann lawinengefährdet sein – bei Vereisung oder schlechter Sicht am Haus umkehren.',
         'Zurück wie Aufstieg. Die Forststraße ist keine präparierte Rodelbahn, mit eigenem Schlitten geht es nur bei guter Schneelage.'],
  hinweis='Auf der Forststraße mit Fahrzeugen der Hütte rechnen. Beiderseits der Straße liegen Schutzgebiete: auf dem Weg bleiben, mehr unter <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>.',
  aff=SCHNEESCHUH_AFF,
  quellen=[('Rotwandhaus – Aufstieg: Normalweg ab Alter Wurzhütte 2,5 h','https://www.rotwandhaus.de/Aufstieg'),
           ('DAV München & Oberland – Rotwand: 810 Hm, 5:30 h, im Winter leicht bis mittelschwer','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/rotwand_bergwanderung'),
           ('DAV – Klassiker Rotwand-Reib’n (2026): Wegverlauf, Lawinenhinweis zur Querung','https://www.alpenverein.de/artikel/klassiker-rotwand-reibn_bc7eb889-8a3c-4d7c-b38c-c0e48ee299d8'),
           ('DAV – Schlemmen und Rodeln: Forststraße zum Rotwandhaus nicht präpariert','https://www.alpenverein.de/artikel/schlemmen-und-rodeln_0248a1d2-9810-4987-8e1c-ad83a741c8e8'),
           ('DAV – Natürlich auf Tour: Karte der empfohlenen Routen und Schongebiete (PDF)','https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf'),
           ('Eigene Messung vom 27.12.2026 mit BRouter auf Karten von OpenStreetMap: Kirche – Rotwandhaus 6,7 km, Kirche – Gipfel 7,5 km','https://www.openstreetmap.org/copyright')]),
}

def esc(t): return html.escape(t, quote=False)

def build_main(d):
    out=['<main id="main">','<article class="container" style="max-width:860px;margin:0 auto;padding:24px 16px 48px;">',
         '<nav aria-label="Breadcrumb" style="font-size:.9rem;margin-bottom:12px;"><a href="/">Home</a> › <a href="/content/winter/index.html">Winter-Guide</a> › '
         f'<a href="{d["crumb"][1]}">{esc(d["crumb"][0])}</a> › <span aria-current="page">{esc(d["name"])}</span></nav>',
         f'<header style="margin-bottom:20px;"><h1 style="color:#14532d;margin:0 0 10px;">{d["icon"]} {esc(d.get("h1", d["title"]))}</h1>',
         f'<p style="font-size:1.08rem;color:#1f2933;margin:0;">{esc(d["lead"])}</p></header>']
    if d.get('lawine',True): out.append(LAWINE)
    out.append('<section style="margin-bottom:28px;"><h2 style="color:#14532d;">📋 Tourdaten</h2><table style="width:100%;border-collapse:collapse;font-size:.97rem;">')
    for k,v in d['fakten']:
        out.append(f'<tr><th style="text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid #e5e7eb;width:34%;color:#14532d;">{esc(k)}</th>'
                   f'<td style="padding:8px 10px;border-bottom:1px solid #e5e7eb;color:#1f2933;">{esc(v)}</td></tr>')
    out.append('</table><p style="font-size:.85rem;color:#4b5563;margin-top:6px;">Zahlen aus den unten genannten Quellen; Höhenangaben je nach Quelle ±10 m. „Ab Oberer Firstalm“ = Gipfelhöhe minus 1.375 m.</p></section>')
    out.append('<section style="margin-bottom:28px;"><h2 style="color:#14532d;">🗺️ Route</h2><ol style="color:#1f2933;line-height:1.6;">')
    out+= [f'<li style="margin-bottom:8px;">{esc(r)}</li>' for r in d['route']]
    out.append(f'</ol><p style="background:#f0fdf4;border-left:4px solid #2d8a56;padding:10px 14px;border-radius:8px;color:#1f2933;">{d["hinweis"]}</p></section>')
    n,u=d['aff']
    out.append(f'<aside style="border:1px solid #e5e7eb;border-radius:10px;padding:12px 16px;margin-bottom:28px;font-size:.95rem;color:#1f2933;">'
               f'<span style="font-size:.75rem;text-transform:uppercase;color:#6b7280;">Anzeige</span><br>Ausrüstung: <a href="{u}" target="_blank" rel="sponsored noopener">{esc(n)} bei Amazon ansehen</a>. '
               'Mehr in der <a href="/content/winter/ausruestung-winter.html">Winter-Ausrüstungsliste</a>.</aside>')
    out.append('<section style="margin-bottom:28px;"><h2 style="color:#14532d;">🔗 Weitere Wintertouren</h2><ul style="line-height:1.8;">'
               '<li><a href="/content/winter/skitouren/index.html">Alle Skitouren am Spitzingsee</a></li>'
               '<li><a href="/content/winter/schneeschuh/index.html">Schneeschuh-Touren</a></li>'
               '<li><a href="/content/winter/index.html">Winter-Guide</a> · <a href="/anreise.html">Anreise &amp; Parken</a></li></ul></section>')
    out.append('<section class="quellen-section"><h2 style="color:#14532d;">📚 Quellen</h2><ul style="line-height:1.7;font-size:.93rem;">')
    out+= [f'<li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t,u in d['quellen']]
    out.append('<li><a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">Lawinenwarndienst Bayern</a></li></ul>'
               '<p style="font-size:.82rem;color:#4b5563;">Stand: 27. Dezember 2026. Alle Angaben ohne Gewähr – Verhältnisse vor Ort prüfen.</p></section>')
    out.extend(['</article>','</main>'])
    return '\n'.join(out)

for f,d in TOUREN.items():
    s=open(f,encoding='utf-8').read()
    a=s.find('<main id="main">'); b=s.find('</main>')+len('</main>')
    head, tail = s[:a], s[b:]
    # Kopf: Titel/Beschreibung aktualisieren
    head=re.sub(r'<title>.*?</title>', f'<title>{esc(d["title"])} | alpenexperte.de</title>', head, count=1, flags=re.S)
    head=re.sub(r'(<meta name="description"\s+content=")[^"]*(")', lambda m: m.group(1)+html.escape(d['desc'])+m.group(2), head, count=1)
    head=re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1)+html.escape(d['title'])+m.group(2), head)
    head=re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1)+html.escape(d['desc'])+m.group(2), head)
    head=re.sub(r'"headline": "[^"]*"', '"headline": '+repr(d['title']).replace("'",'"'), head)
    head=re.sub(r'"description": "[^"]*"', '"description": '+repr(d['desc']).replace("'",'"'), head)
    head=re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-11-27"', head)
    # Nach </main>: BRB-Box, alte Quellen, Partner-Kommentare, Urwahn-Affiliate raus
    tail=re.sub(r'<!-- ===== BRB ECHTZEIT-FAHRPLAN.*?</div>\s*', '', tail, flags=re.S)
    tail=re.sub(r'<!-- ===== QUELLEN & EXPERTISE \(E-E-A-T\) ===== -->\s*', '', tail)
    tail=re.sub(r'<section class="quellen-section".*?</section>\s*', '', tail, flags=re.S)
    tail=re.sub(r'(<!-- ===== PARTNER-HUB-BOX \(Allgemein\) ===== -->)+', '', tail)
    tail=re.sub(r'<!-- URWAHN-AFFILIATE -->.*?<!-- /URWAHN-AFFILIATE -->\s*', '', tail, flags=re.S)
    open(f,'w',encoding='utf-8').write(head+build_main(d)+tail)
    print('ok',f)

import seo_inject; seo_inject.main()

import affiliate_inject; affiliate_inject.main()
import webp_inject; webp_inject.main()
