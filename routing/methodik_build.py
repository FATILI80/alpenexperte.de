#!/usr/bin/env python3
"""Methodenseite -> content/methodik/index.html: Messreihen, Fehler, feste Fragen, Korrekturen, Daten zum Herunterladen."""
import sys, os
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB
import methodik_daten as MD
q = Q('Stand: 25. Dezember 2026.')
DWD = ('Deutscher Wetterdienst – Open Data (Modelle, Messwerte, CC BY 4.0)', 'https://opendata.dwd.de/')
LFU = ('Bayerisches Landesamt für Umwelt – Gewässerkundlicher Dienst (CC BY 4.0)', 'https://www.gkd.bayern.de/')
SPICE = ('Kochendorfer u. a. (2018): Transfer functions for weighing precipitation gauges in WMO-SPICE, Hydrology and Earth System Sciences 22, 1437–1452', 'https://hess.copernicus.org/articles/22/1437/2018/')
SNOW = ('Deutscher Wetterdienst – das Schneedeckenmodell SNOW4', 'https://www.dwd.de/DE/leistungen/snow/snow.html')
HP = ('Hedstrom & Pomeroy (1998): Measurements and modelling of snow interception in the boreal forest, Hydrological Processes 12, 1611–1625 (Dichte von Neuschnee)', None)
DL = lambda n: f'<a href="/api/messlog?reihe={n}" download="alpenexperte-{n}.csv">CSV laden</a>'
b = []
b.append(BOX('Hier wird aufgezeichnet, was Messstationen, Wettermodelle und Satelliten rund um die Obere Firstalm liefern, und gegeneinander geprüft. Hier steht, woher die Zahlen kommen, wie genau sie sind, welche Fragen offen sind und welche Fehler es gab. '
             'Das ist ein privates Projekt, keine begutachtete Forschung.', '#e0f2fe', '#0369a1'))
b.append(MD.fachleute())
b.append(H2('regeln', '📏 Die Regeln'))
b.append(UL(['<b>Gemessen geht vor gerechnet.</b> Gibt es eine Messung, steht sie zuerst. Modellwerte heißen hier immer „Modell“.',
             '<b>Erst die Frage, dann die Daten.</b> Was geprüft wird, steht unten fest, bevor die Ergebnisse da sind.',
             '<b>Spannen statt Scheingenauigkeit.</b> Bei Vorhersagen steht ein Bereich, bei Auswertungen die Zahl der Messungen.',
             '<b>Auch schlechte Ergebnisse kommen auf die Seite.</b> Und Fehler stehen im <a href="#fehler">Fehlerbuch</a>.']))
b.append(H2('fragen', '❓ Fünf feste Fragen für diesen Winter', 'Festgelegt am 23. Dezember 2026. Auswertung im Mai 2027 mit den Daten vom 1. Januar bis 30. April 2027.'))
b.append(TAB(['Frage', 'So wird geprüft', 'Wann gilt sie als beantwortet?'], [
    ['<b>1. Wie weit liegt die Temperatur-Vorhersage daneben?</b>', 'Vorhersage 24 Stunden vorher gegen die Messung an der Brecherspitz (1.625 m), zwei Modelle des DWD: ICON-D2 und MOSMIX. Mittlerer Fehler und Richtung (zu warm, zu kalt).', 'ab 1.500 Stundenpaaren'],
    ['<b>2. Stimmt die vorhergesagte Niederschlags-Spanne?</b>', 'Die Spanne aus 20 Vorhersagen soll 80 % der Tage enthalten. Gezählt wird, wie oft der gemessene Niederschlag an der Alm wirklich darin lag.', 'ab 60 Tagen, davon 20 mit Niederschlag'],
    ['<b>3. Wie viel Schnee übersieht das Modell am Stau?</b>', 'Summe des vorhergesagten gegen den gemessenen Niederschlag der DWD-Station an der Alm, nur Stunden mit Frost am Berg.', 'ab 100 mm gemessenem Niederschlag'],
    ['<b>4. Wie oft ist es oben wärmer als am See?</b>', 'Anteil der Stunden, in denen die Brecherspitz (1.625 m) wärmer misst als der Spitzingsee (1.100 m).', 'ab 2.000 Stunden'],
    ['<b>5. Ab welcher Schneefallgrenze schneit es an der Alm wirklich?</b>', 'Eigene Beobachtung (Schnee, Schneeregen, Regen) gegen die Schneefallgrenze im Modell.', 'ab 30 Tagen mit Beobachtung; sonst steht hier, dass es nicht gereicht hat'],
]))
b.append(P('Zu jedem Ergebnis gehört ein Unsicherheitsbereich. Weil aufeinanderfolgende Stunden sich ähneln, wird er aus ganzen Tagen (Blöcken) und nicht aus einzelnen Stunden berechnet; sonst sähe das Ergebnis genauer aus, als es ist.'))
b.append(MD.guete())
b.append(H2('reihen', '🗂️ Die Messreihen – mit Fehlern und Download'))
b.append(TAB(['Reihe', 'Woher', 'Seit', 'Wie genau?', 'Daten'], [
    ['<b>Schnee, Temperatur, Wind, Feuchte</b>', 'Stationen Brecherspitz und Spitzingsee' + q(*LFU), '12.12.2026, stündlich', 'Ungeprüfte Rohdaten. Der Windmesser kann vereisen und zeigt dann 0.', DL('messlog')],
    ['<b>Vorhersage ICON-D2</b>', 'Wettermodell des DWD, Rechenpunkt rund 100 m neben der Alm' + q(*DWD), '23.12.2026, stündlich', 'Genau darum geht es (Fragen 1 bis 3).', DL('modelllog')],
    ['<b>Spanne aus 20 Vorhersagen</b>', 'ICON-D2-EPS des DWD', '23.12.2026, zweimal am Tag', 'Solche Spannen fallen erfahrungsgemäß eher zu schmal aus. Das wird nachgezählt (Frage 2).', DL('spanne')],
    ['<b>Vorhersage MOSMIX, Niederschlag an der Alm</b>', 'DWD; Niederschlag von der Station Obere Firstalm (1.373 m)', '20.12.2026, stündlich', 'Bei Schnee und Wind weht ein Teil am Messgefäß vorbei; der wahre Wert liegt höher.' + q(*SPICE), DL('dwdlog')],
    ['<b>Inversion</b>', 'Temperatur See gegen Gipfel, gleiche Stunde', '20.12.2026, stündlich', 'Zwei Stationen, 525 m Höhenunterschied; Sonne auf den Fühler kann einzelne Werte verfälschen.', DL('inversion')],
    ['<b>Wasser im Schnee</b>', 'SNOW4 des DWD: Messungen, auf ein 1-km-Raster übertragen' + q(*SNOW), '23.12.2026, täglich', 'Mittelwert für einen Quadratkilometer, kein Wert für einen einzelnen Hang. Springt manchmal von einem Tag zum nächsten stark.', DL('schneewasser')],
    ['<b>Sonnenstunden und Saharastaub</b>', 'Modelle des DWD', '21.12. und 23.12.2026, täglich', 'Reine Modellwerte. Der Schatten der Berge fehlt.', DL('sonne') + '<br>' + DL('staub')],
    ['<b>Schneegrenze</b>', 'Sentinel-2, 20 m Auflösung', '2018, bei klarem Himmel', 'In 50-m-Stufen. Im Wald sieht der Satellit nur die Baumkronen.', DL('schneegrenze')],
    ['<b>Seetemperatur</b>', 'Landsat 8 und 9', '2013, bei klarem Himmel', 'Oberste Haut des Wassers. Der Spitzingsee ist für die Kamera klein, der Wert ist gröber.', DL('seetemp')],
    ['<b>Eis auf dem Spitzingsee</b>', 'Sentinel-2', '2016, bei klarem Himmel', 'Tage mit Wolken fehlen; der Zeitpunkt des Zufrierens ist nur eingegrenzt.', DL('seeeis')],
]))
b.append(P('<b>Noch mehr Daten:</b> Welche öffentlichen Quellen es für die Gegend gibt und was sie zeigen, steht im <a href="/content/daten/index.html">Daten-Kompendium</a>. Zwölf lange Reihen seit 1951 stehen unter <a href="/content/klima/region.html">Was sich am Spitzingsee verändert hat</a>.'))
b.append(P('<b>Verwenden erlaubt:</b> Die Auswertungen stehen unter der Lizenz <a href="https://creativecommons.org/licenses/by/4.0/deed.de" target="_blank" rel="noopener">CC BY 4.0</a>. Bitte nenne „alpenexperte.de“ und die ursprüngliche Quelle aus der Tabelle. In den Reihen bis 23.12.2026 stehen auch Modellwerte von Open-Meteo (CC BY 4.0). Alle Quellenvermerke, Ausnahmen und Bedingungen: <a href="/rechtliches/datennutzung.html">Nutzung der Daten</a>. '
           'Leere Felder heißen: kein Wert, nicht null. Zeiten mit „utc“ im Namen sind Weltzeit, die übrigen Messzeiten Winterzeit.'))
b.append(MD.spalten())
b.append(MD.stationen(q, DWD, LFU))
b.append(MD.zitieren())
b.append(H2('rechnen', '🧮 So wird gerechnet'))
b.append(UL(['<b>Temperatur auf andere Höhe:</b> 0,65 °C je 100 m. Bei Inversion stimmt das nicht.',
             '<b>Neuschnee:</b> Das Modell liefert Wasser in Millimetern. Die Dichte von frischem Schnee ist aus der Temperatur geschätzt, bei 0 °C etwa 119 kg/m³, bei −10 °C etwa 69 kg/m³.' + q(*HP) + ' Am Boden setzt sich Schnee sofort, gemessen wird deshalb weniger.',
             '<b>Niederschlag:</b> Mittel aller Rechenpunkte im Umkreis von 5 km. Ein einzelner Punkt kann im Windschatten liegen.',
             '<b>Schneehöhe:</b> Modellwerte sind an die Messung am Spitzingsee angeglichen.',
             '<b>Schneefallgrenze:</b> direkt aus dem Modell; 100 m darüber und darunter gilt als Schneeregen.']))
b.append(H2('schnee', '📉 Beispiel: Wird der Schnee weniger?', 'An dieser Frage sieht man, warum die Methode zählt.'))
b.append(P('An der <b>Schwarzenkopfhütte</b> (1.336 m) hat der DWD von 1961 bis 2006 jeden Tag die Schneehöhe abgelesen. Im Mittel der Monate Dezember bis März nahm sie um <b>rund 14 cm je Jahrzehnt</b> ab; der Unsicherheitsbereich reicht von 5 bis 24 cm (44 Winter, Theil-Sen-Schätzer, 95 %; Mann-Kendall-Test p = 0,004).' + q(*DWD)))
b.append(UL(['<b>Dafür spricht:</b> eine lange Reihe am selben Ort, und der Rückgang ist größer als das Rauschen.',
             '<b>Vorsicht:</b> Es ist eine einzige Station. Die Reihe beginnt in den schneereichen 1960er-Jahren, das macht den Rückgang steiler. Für heute sagt sie nichts, sie endet 2006.',
             '<b>Warum nicht einfach mit der Firstalm weiterrechnen?</b> Anderer Ort, anderes Gelände. Außerdem passen die Werte dort seit einigen Jahren nicht mehr: Bis 2018/19 lag die größte Schneehöhe im Winter im Mittel beim 1,3-Fachen des Spitzingsees, seit 2019/20 nur noch beim 0,6-Fachen – obwohl die Alm 270 m höher liegt. Dass das Zufall ist, ist sehr unwahrscheinlich (p < 0,001). Diese Jahre werden deshalb nicht verwendet.']))
b.append(P('Alle langen Reihen mit Grafiken: <a href="/content/klima/index.html">Klima am Spitzing</a>.'))
b.append(H2('fehler', '🔧 Fehlerbuch', 'Was falsch war oder übersehen und dann korrigiert wurde.'))
b.append(TAB(['Datum', 'Was war falsch', 'Was geändert wurde'], [
    ['1.1.2027', 'Wasser im Schnee: Die Wetterseite zeigte nur den letzten Tageswert des DWD-Produkts SNOW4. Der sprang vom 27. auf den 28.12. von 154 auf 57 Liter je m² und am 31.12. zurück auf 159, ohne dass so viel Schnee taute oder fiel.', 'Bei solchen Sprüngen stehen dort jetzt die Spanne der letzten Tage und ein Hinweis. Die Ursache liegt in den Daten der Quelle und ist nicht geklärt. Die Reihe schneewasser bleibt unverändert.'],
    ['31.12.2026', 'Im Protokoll dwdlog stand seit 20.12.2026 als „gemessener Niederschlag an der Alm“ in Wirklichkeit die Vorhersage MOSMIX: Die Schnittstelle liefert für die laufenden Stunden dieser Station keine Messwerte. Auch der Vergleich von Vorhersage und Messung beim Niederschlag war damit bis heute wertlos.', 'Alle Stunden durch die 10-Minuten-Messungen der DWD-Station ersetzt, 63 Stunden ohne Messung sind jetzt leer. Die alten Werte stehen unter richtigem Namen in der Spalte dwd_firstalm_nied_1h. Die Auswertung für den Winter beginnt erst am 1. Januar 2027 und ist nicht betroffen.'],
    ['30.12.2026', 'Quellen: 13 Seiten stützten sich noch auf Tourenportale. Zum Parken am Kurvenlift stand ein Preis aus einem Nutzerhinweis (6 €) da, und bei den Josefsthaler Wasserfällen fehlte der kurze Weg.', 'Quellen ersetzt oder gestrichen, Angaben zu Parken, Wasserfällen, Roß- und Buchstein und Leonhardstein danach angepasst. Auf fünf Seiten bleibt eine alte Quelle, weil es noch keine bessere gibt.'],
    ['29.12.2026', 'Schliersee: Die Telefonnummer der Schifffahrt war veraltet, und die Schliersbergbahn stand mit 2 Minuten Fahrzeit im Hüttenführer.', 'Richtig sind 08026 922786 und 4 bis 5 Minuten, jeweils laut Betreiber.'],
    ['29.12.2026', 'Schiff auf dem Schliersee: Auf drei Seiten klang es so, als fahre das Schiff zur Insel Wörth.', 'Es hält dort nur, wenn die Insel für Tagesgäste offen ist. Alle drei Seiten berichtigt.'],
    ['27.12.2026', 'Rechte an Daten: Lawinenstufen und Satellitenzahlen standen pauschal unter CC BY 4.0, obwohl ihre Quellen keine offene Lizenz nennen. Die Radiosondendaten der NOAA waren als „gemeinfrei“ bezeichnet.', 'Beide Dateien von der Lizenz ausgenommen und Bedingungen jeder Quelle auf einer eigenen Seite zusammengestellt.'],
    ['27.12.2026', 'Radfahren im Landkreis Miesbach: Hier stand, dass ab April 2027 eine 1,5-Meter-Regel kommen kann. Der Kreistag hat im Oktober 2026 einen anderen Weg beschlossen, der Entwurf dazu ist nicht in Kraft.', 'Rechtslage, MTB-Seite und Naturseite auf den Stand vom 27. Dezember 2026 gebracht.'],
    ['27.12.2026', 'Bus in die Valepp: Die Linie 365 stand mit Strecke bis Rottach-Egern da. Sie fährt nur zwischen Spitzingsee und Valepp, samstags, sonntags und an Feiertagen vom 1. Mai bis 31. Oktober.', 'Nach den MVV-Fahrplänen für 2027 berichtigt. Zur Moni-Alm fährt von der Tegernseer Seite die Linie 360, zwischen Moni-Alm und Valepp fährt kein Bus.'],
    ['27.12.2026', 'Quellen: 37 Links führten ins Leere, einer auf eine fremde Seite. Auf der Seen-Seite zeigten zwei Nummern auf die falsche Quelle. Die Leonhardifahrt in Kreuth stand als „seit 1442 nachgewiesen“ da, das Landesverzeichnis nennt 1599.', 'Alle rund 1.000 Quellenlinks geprüft, tote ersetzt oder entfernt, die Angaben nach den neuen Quellen angepasst.'],
    ['27.12.2026', 'Skitouren: Das Taubensteinhaus stand als im Winter geöffnet da, es hat aber bis Mai 2027 zu. Auf die Bodenschneid war ein Anstieg über das Bital beschrieben, den der Alpenverein nicht empfiehlt, und ab dem Bodenschneidhaus fehlte der Hinweis „nur für Geübte bei besten Verhältnissen“. Bei Rotwand und Rotwand-Reibn fehlten die lawinengefährdeten Stellen.', 'Alle vier Skitouren nach der Routenkarte „Natürlich auf Tour“ und den Tourenblättern des Alpenvereins neu beschrieben, Schutzgebiete genannt.'],
    ['27.12.2026', 'Ankelalm, Schliersbergalm, Erzherzog-Johann-Klause: Die Ankelalm liegt auf 1.285 m, nicht auf 1.311 m. Der Weg vom Bahnhof Schliersee zur Schliersbergalm ist 2,2 km lang und gut 12 % steil, „gut mit dem Kinderwagen“ stimmte nicht. Die Klause ist geschlossen, der Status stand als widersprüchlich da.', 'Höhe aus dem amtlichen Geländemodell, Weg neu gemessen. Ein Tourenportal, das auf 15 Seiten als Quelle stand, ist durch Originalquellen ersetzt: Alpenverein, Markt Schliersee, Tourist-Info, Hütten und eigene Messungen.'],
    ['27.12.2026', 'Hütten: Das Hirschberghaus stand als geschlossen da, ist aber wieder offen. Sechs Telefonnummern waren veraltet: Blecksteinhaus, Rotwandhaus, Taubensteinhaus, Altes Wallberghaus, Lenggrieser Hütte und Siebenhütten. Auf der Neureuth kann man nicht übernachten, und Ruhetag ist nur montags. Die Siebenhütten haben freitags zu. Die Kala Alm liegt auf 1.365 m, nicht auf 1.426 m.', 'Alle Angaben mit den Seiten der Hütten und der Tourist-Informationen abgeglichen, die Höhe mit dem Laserscan-Höhenmodell. Eine Zeitschrift, die auf 13 Seiten als Quelle stand, ist durch Originalquellen ersetzt.'],
    ['27.12.2026', 'Touren: Vom Bahnhof Neuhaus zum Ausgangspunkt für die Bodenschneid stand 10 Minuten da, es sind rund 20. Zu den Ruchenköpfen stand für den Weg vom Spitzingsee zum Rotwandhaus 1:30 Stunden da, es sind 2:30. Die Wanderskala T1 bis T6 war nach einer alten Fassung beschrieben.', 'Strecke neu gemessen (1,2 km), Skala nach der Fassung des Schweizer Alpen-Clubs vom Juni 2023 beschrieben.'],
    ['25.12.2026', 'Beim Vergleich der Temperatur-Vorhersage mit der Messung waren die Zeiten um eine Stunde versetzt: Die Station meldet in Winterzeit, die Vorhersage steht in Weltzeit.', 'Verglichen wird jetzt dieselbe Stunde. Die Mitschriften selbst waren richtig.'],
    ['25.12.2026', 'Stand ein Gerät auf einer anderen Zeitzone, zeigten einige Rechner den Sonnenuntergang in der falschen Uhrzeit.', 'Alle Uhrzeiten gelten jetzt für die Alm, egal wo das Gerät steht.'],
    ['24.12.2026', 'In der Grafik „20 Winter am Spitzingsee“ standen Messfehler als größte Schneehöhe, zum Beispiel 266 cm im Winter 2025/26. Der Sensor war für einen Tag von 44 auf 266 und zurück auf 40 cm gesprungen.', 'Sieben solche Tage sind entfernt. Die größte Schneehöhe 2025/26 war 87 cm, 2024/25 54 cm (statt 108) und 2011/12 201 cm (statt 255).'],
    ['24.12.2026', 'An 153 Tagen ohne Schneehöhe wurde versehentlich das Wasser im Schnee (Millimeter) als Schneehöhe gelesen.', 'Diese Tage sind jetzt leer. Der Winter 2020/21 zählt dadurch als lückenhaft (82 % der Tage gemessen). Die Zahl der Schneetage ändert sich um höchstens vier.'],
    ['23.12.2026', 'Der Rechenpunkt an der Alm zeigte für den 24.12. nur 17 mm Niederschlag, die Umgebung rund das Doppelte.', 'Niederschlag ist jetzt das Mittel im Umkreis von 5 km.'],
    ['26.12.2026', 'Ausflüge: Das Bergbaumuseum Hausham stand als Schlechtwetter-Tipp da, ist aber geschlossen und eingelagert. Beim Baden mit Hund am Tegernsee standen nur zwei erlaubte Stellen, eine davon falsch. Das Heimatmuseum Schliersee öffnet mittwochs bis samstags, nicht ab Dienstag.', 'Mit den Seiten der Gemeinden, Museen und Betreiber abgeglichen, Portale und Reiseblogs als Quellen ersetzt.'],
    ['26.12.2026', 'Hütten und Restaurants: Die Tutzinger Hütte stand als im Winter offen da, ist aber geschlossen. Beim Forsthaus Valepp fehlte die Winterpause von Januar bis April, beim Wirtshaus im Wasmeier-Museum die Winterpause bis Ende März. Die Schliersbergbahn fährt im Winter nur bis 18 Uhr, nicht bis 22 Uhr.', 'Zeiten mit den Seiten der Häuser und der Winterliste des Alpenvereins abgeglichen, Bewertungsportale als Quellen ersetzt.'],
    ['26.12.2026', 'Rodeln und Skigebiete: Für den Blomberg stand die ganze alte Strecke (5,5 km) als Familienabfahrt da. Offen ist nur der untere Teil, gut 2 km und für Geübte. Der Rodelverleih am Wallberg war an der Bergstation statt an der Talstation angegeben, am Oedberg das Flutlicht bis 21 statt 19 Uhr. Galaun und Riederstein standen als zwei Bahnen da, es ist dieselbe.', 'Angaben mit den Seiten der Betreiber abgeglichen und berichtigt, Portale als Quellen ersetzt.'],
    ['26.12.2026', 'Auf der Sternenseite dienten Shop- und Nachrichtenportale als Quellen. Die Mondfinsternis im Februar 2027 stand mit der Weltzeit statt der Ortszeit da, die Andromedagalaxie im Winter in der falschen Himmelsrichtung.', 'Quellen durch NASA, DLR, Spektrum-Lexikon und Fachorganisationen ersetzt, Zeiten und Richtungen neu gerechnet, die Milchstraße im Winter ergänzt.'],
    ['23.12.2026', 'Das Regenradar meldete „trocken“, während die Station an der Alm 0,6 mm in einer Stunde maß.', 'Der Kasten zeigt jetzt zusätzlich die Messung und weist auf den Unterschied hin.'],
    ['14.12.2026', 'Die Schneehöhen der Firstalm passen seit 2018/19 nicht mehr zu den Nachbarstationen.', 'Diese Jahre fehlen in der Klima-Grafik.'],
    ['12.12.2026', 'Das frühere Wettermodell sagte etwa 1 cm Neuschnee, gefallen sind 5 bis 8 cm.', 'Seitdem werden Modell und Messung stündlich aufgezeichnet.'],
]))
b.append(P('Du hast einen Fehler gefunden? Schreib an <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a>.'))
b.append(H2('grenzen', '⚠️ Was hier nicht geht'))
b.append(UL(['Ein Winter sagt nichts über das Klima. Dafür braucht es Jahrzehnte.', 'Die Werte gelten für die Gegend um die Alm, nicht für ganz Oberbayern.', 'Niemand Unabhängiges hat die Auswertung geprüft. Wer nachrechnen will: Die Daten stehen oben.', 'Für die Sicherheit am Berg zählen der <a href="https://lawinenwarndienst.bayern.de/" target="_blank" rel="noopener">Lawinenlagebericht</a> und die amtlichen Warnungen, nicht diese Seite.']))
b.append(BOX('<b>Winterbericht 2026/27:</b> Die Antworten auf die fünf Fragen erscheinen hier im Mai 2027.', '#fef9c3', '#a16207'))
b.append(q.liste())
os.makedirs('content/methodik', exist_ok=True)
seite('content/methodik/index.html', 'So wird gemessen und gerechnet: Methoden, Daten und Fehler', '🔬 So wird gemessen und gerechnet',
      'Woher die Zahlen kommen, wie genau sie sind, was diesen Winter geprüft wird – und alle Messreihen zum Herunterladen.', '',
      [('regeln', 'Regeln'), ('fragen', 'Fünf Fragen'), ('guete', 'Prognosegüte'), ('reihen', 'Daten'), ('spalten', 'Spalten'), ('stationen', 'Stationen'), ('zitieren', 'Zitieren'), ('rechnen', 'Rechnen'), ('schnee', 'Beispiel Schnee'), ('fehler', 'Fehlerbuch'), ('grenzen', 'Grenzen'), ('quellen', 'Quellen')],
      ''.join(b), 'Methodenseite von alpenexperte.de: Messreihen rund um die Obere Firstalm mit Quellen und Fehlern, fünf vorab festgelegte Fragen für den Winter 2026/27, Fehlerbuch und Daten als CSV (CC BY 4.0).',
      'Methoden und Daten', '← <a href="/content/klima/index.html">Klima am Spitzing</a> · <a href="/content/satellit/index.html">Satelliten</a> · <a href="/wetter-webcams.html">Wetter</a>')
import seo_inject; seo_inject.main()
