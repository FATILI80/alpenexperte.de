#!/usr/bin/env python3
"""Bausteine für die Methodenseite: Prognosegüte, Stationsblätter, Spaltenerklärung, Zitieren."""
import sys
sys.path.insert(0, 'routing')
from kern import H2, P, BOX, UL, TAB
def KLAPP(titel, inhalt, offen=False):
    return (f'<details{" open" if offen else ""} style="background:#fff;border:1px solid #2e7d32;border-radius:10px;padding:10px 14px;margin:0 0 10px;color:#1f2933;">'
            f'<summary style="cursor:pointer;color:#14532d;font-weight:700;line-height:1.5;">{titel}</summary>{inhalt}</details>')
def ZEILEN(z): return '<dl style="margin:10px 0 4px;line-height:1.55;font-size:.95rem;">' + ''.join(f'<dt style="font-weight:700;color:#14532d;margin-top:7px;">{a}</dt><dd style="margin:0;color:#1f2933;">{b}</dd>' for a, b in z) + '</dl>'

def fachleute():
    return BOX('<b>Für Fachleute, Behörden und Schulen:</b> Niemand Unabhängiges hat diese Auswertungen geprüft. Für amtliche Zwecke gelten die Originaldaten von DWD und Landesamt für Umwelt. '
               'Direkt zu: <a href="#guete">Prognosegüte</a> · <a href="#stationen">Stationsblätter</a> · <a href="#spalten">Spalten</a> · <a href="#zitieren">Zitieren</a>', '#fef9c3', '#a16207')

def guete():
    return (H2('guete', '🎯 Wie gut ist die Vorhersage bisher?', 'Temperatur an der Brecherspitz (1.625 m): vorhergesagt gegen gemessen. Rechnet sich mit jeder neuen Stunde selbst neu.')
            + '<div id="guete-box"><p>Messreihen werden geladen …</p></div><script src="/js/guete.js?v=20261225" defer></script>'
            + KLAPP('Was bedeuten die Zahlen?', UL(['<b>Mittlerer Fehler (MAE):</b> So viele Grad lag die Vorhersage im Schnitt daneben, egal in welche Richtung.',
                '<b>RMSE:</b> Wie der mittlere Fehler, aber große Ausreißer zählen stärker. Liegt der RMSE deutlich höher, gab es einzelne grobe Fehler.',
                '<b>Tendenz (Bias):</b> Plus heißt im Schnitt zu warm vorhergesagt, minus zu kalt.',
                '<b>Faustregel „wie gestern“:</b> Man nimmt einfach die Temperatur von gestern um dieselbe Zeit. Eine Vorhersage lohnt sich nur, wenn sie besser ist.']))
            + P('<small>ICON-D2 ist auf 1.625 m umgerechnet. MOSMIX rechnet der DWD für einen Punkt auf 1.600 m; die 25 m machen etwa 0,2 °C aus. Eine Zeile erscheint ab 72 Stundenpaaren. Als belastbar gilt das Ergebnis erst ab 1.500, mit Unsicherheitsbereich im Winterbericht.</small>'))

def stationen(q, DWD, LFU):
    return (H2('stationen', '📍 Stationsblätter', 'Wo gemessen wird, seit wann und was sich geändert hat. Wer lange Reihen vergleicht, muss die Brüche kennen.')
        + KLAPP('Obere Firstalm (DWD 04617), bis 2006 Schwarzenkopfhütte', ZEILEN([
            ('Betreiber', 'Deutscher Wetterdienst' + q(*DWD)),
            ('Misst', 'Niederschlag, Schneehöhe und Neuschnee. Keine Temperatur.'),
            ('Ort und Höhe', 'bis Oktober 2006 Schwarzenkopfhütte, 1.336 m (47,6612° N, 11,9069° O)<br>November 2006 bis Juli 2022 Obere Firstalm, 1.367,5 m (47,6701° N, 11,8544° O)<br>seit 22. Juli 2022 Obere Firstalm, 1.373 m (47,6705° N, 11,8539° O)'),
            ('Tageswerte seit', 'Niederschlag 1951, Schneehöhe 1961'),
            ('Geräte', 'Niederschlag: bis 2006 von Hand (Hellmann), danach elektronisch (Pluvio), seit Juni 2019 mit Waage (rain[e]). Schneehöhe: durchgehend von Hand am Schneepegel.'),
            ('Größte Lücken', 'Oktober 1999 bis Mai 2000 und April bis Juni 2004'),
            ('Bekannte Brüche', '<b>2006:</b> Umzug an einen anderen Berg, neues Messgerät. <b>Seit dem Winter 2018/19</b> passen die Schneehöhen nicht mehr zu den Nachbarstationen, die Ursache ist nicht bekannt. <b>2022:</b> kleiner Umzug an der Alm.')]))
        + KLAPP('Spitzingsee Freiland 1 (42712000)', ZEILEN([
            ('Betreiber', 'Lawinenwarndienst Bayern, Daten über das Landesamt für Umwelt' + q(*LFU)),
            ('Misst', 'Schneehöhe und Lufttemperatur, automatisch'),
            ('Ort und Höhe', '1.100 m, UTM 32: 717020 / 5282781'),
            ('Tageswerte seit', 'April 2005 (Schneehöhe)'),
            ('Bekannte Fehler', 'Der Schneesensor springt manchmal für einen Tag. Sieben solche Tage sind entfernt. Einige Winter sind lückenhaft, zum Beispiel 2007/08.')]))
        + KLAPP('Brecherspitz (42711000)', ZEILEN([
            ('Betreiber', 'Lawinenwarndienst Bayern, Daten über das Landesamt für Umwelt' + q(*LFU)),
            ('Misst', 'Lufttemperatur, Luftfeuchte und Wind, automatisch'),
            ('Ort und Höhe', '1.625 m, UTM 32: 715002 / 5284190'),
            ('Tageswerte', '2005 bis 2018 und wieder 2026, mit Lücken'),
            ('Bekannte Fehler', 'Der Windmesser kann vereisen und zeigt dann 0. Sonne auf dem Fühler kann die Temperatur erhöhen.')]))
        + KLAPP('Wendelstein (DWD 05467), geschlossen', ZEILEN([
            ('Betreiber', 'Deutscher Wetterdienst' + q(*DWD)), ('Ort und Höhe', '1.832 m, 12 km östlich der Alm'),
            ('Reihe', 'Verwendet werden Jahresmittel der Temperatur von 1964 bis 2011. Vorher wurde die Station mehrmals versetzt.'),
            ('Bekannte Brüche', '1990 elektronischer Fühler statt Thermometer. September 2012 geschlossen.')])))

SP = [
 ('messlog', 'Messung an Brecherspitz und Spitzingsee', [('abruf_utc', 'Zeitpunkt des Abrufs, Weltzeit'), ('mess_…_zeit', 'Zeit der Messung, Winterzeit (MEZ)'), ('mess_schnee', 'Schneehöhe Spitzingsee, cm'), ('mess_temperatur', 'Lufttemperatur Brecherspitz, °C'), ('mess_wind', 'Wind Brecherspitz, m/s (mal 3,6 ergibt km/h)'), ('mess_feuchte', 'Luftfeuchte Brecherspitz, %'), ('…_modell_…', 'Modell von Open-Meteo, nur bis 23.12.2026')]),
 ('modelllog', 'Vorhersage ICON-D2 für drei Orte', [('abruf_utc', 'Zeitpunkt des Abrufs, Weltzeit'), ('lauf_utc', 'Start der Modellrechnung, Weltzeit'), ('…_temp', 'Temperatur zur Abrufzeit, °C, auf die Höhe des Ortes umgerechnet'), ('…_temp_24h', 'Temperatur 24 Stunden <b>nach</b> dem Abruf. Mit der Messung des Folgetags vergleichen!'), ('…_nied_1h_mm', 'Niederschlag der letzten Stunde, mm'), ('…_nied_24h_mm', 'Summe der nächsten 24 Stunden, mm'), ('…_schnee_…_mm', 'davon als Schnee, in mm Wasser'), ('…_schneehoehe_cm', 'Schneehöhe im Modell, cm'), ('…_boe_kmh', 'Böen, km/h'), ('…_schneefallgrenze_m', 'Schneefallgrenze, m')]),
 ('dwdlog', 'Vorhersage MOSMIX und Niederschlag an der Alm', [('mess_firstalm_nied_1h', 'gemessener Niederschlag an der Alm in einer Stunde, mm; leer, wenn die Station nichts meldet'), ('dwd_firstalm_nied_1h', 'MOSMIX: Niederschlag derselben Stunde, mm'), ('mess_brecherspitz_temp', 'gemessene Temperatur, °C; Zeit daneben in MEZ'), ('dwd_…_temp', 'MOSMIX zur Abrufzeit, °C'), ('dwd_…_temp_24h', 'MOSMIX für 24 Stunden nach dem Abruf, °C'), ('dwd_…_nied_24h', 'MOSMIX: Niederschlag in der einen Stunde 24 Stunden nach dem Abruf, mm'), ('om_…', 'Open-Meteo, nur bis 23.12.2026')]),
 ('spanne', 'Spanne aus 20 Vorhersagen (ICON-D2-EPS)', [('lauf_utc', 'Start der Rechnung, Weltzeit'), ('tag', 'Tag, für den die Vorhersage gilt'), ('…_p10, …_p50, …_p90', 'unterer Wert, Mitte, oberer Wert: 80 % der Vorhersagen liegen zwischen p10 und p90'), ('schnee_cm', 'Neuschnee, cm'), ('nied_mm', 'Niederschlag, mm'), ('tmin, tmax', 'tiefste und höchste Temperatur, °C'), ('n', 'Zahl der Vorhersagen')]),
 ('inversion', 'Temperatur See gegen Gipfel', [('zeit_mez', 'Winterzeit'), ('spitzingsee_temp', '1.100 m, °C'), ('brecherspitz_temp', '1.625 m, °C'), ('differenz_oben_minus_unten', 'über 0 heißt: oben wärmer')]),
 ('schneewasser', 'Wasser im Schnee (SNOW4)', [('datum', 'Tag'), ('hoehe_cm', 'Schneehöhe im Raster, cm'), ('wasser_mm', 'Wasser im Schnee, mm')]),
 ('sonne', 'Sonnenstunden im Modell', [('…_sonne_h', 'Sonnenstunden am Tag, ohne Bergschatten'), ('tageslaenge_h', 'Zeit zwischen Auf- und Untergang, Stunden'), ('quelle', 'Modell; hat im Dezember 2026 gewechselt')]),
 ('schneegrenze', 'Schneegrenze aus Sentinel-2', [('klar_prozent', 'wolkenfreier Anteil'), ('gueltig', '1 = brauchbar, 0 = nicht verwenden'), ('schneegrenze_m', '„&lt;750“ heißt: Schnee bis unter 750 m'), ('stufen', 'Höhe : Anteil der Fläche mit Schnee in %')]),
 ('seetemp', 'Seetemperatur aus Landsat', [('uhrzeit_utc', 'Weltzeit'), ('gueltig', '1 = brauchbar, 0 = nicht verwenden'), ('temp_c', 'Temperatur der obersten Wasserhaut, °C'), ('seepixel', 'Zahl der Bildpunkte im See')]),
 ('seeeis', 'Eis auf dem Spitzingsee', [('eis_schnee, wasser', 'Zahl der Bildpunkte'), ('eis_prozent', 'Anteil Eis oder Schnee an den klaren Punkten'), ('gueltig', '1 = brauchbar, 0 = nicht verwenden')]),
]
def spalten():
    return (H2('spalten', '🧾 Was steht in den Dateien?', 'Drei Punkte stehen für den Ort oder den Messwert. Leere Felder heißen „kein Wert“, nicht null.')
            + ''.join(KLAPP(f'{t} <span style="font-weight:400;color:#4b5563;">({n}.csv)</span>', ZEILEN([(f'<code style="overflow-wrap:anywhere;">{a}</code>', b) for a, b in z]) + f'<p style="margin:8px 0 2px;"><a href="/api/messlog?reihe={n}" download="alpenexperte-{n}.csv">CSV laden</a></p>') for n, t, z in SP))
def zitieren():
    return (H2('zitieren', '✍️ So zitierst du die Daten')
            + '<blockquote style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:10px;padding:12px 16px;margin:8px 0;color:#1f2933;line-height:1.6;">Özhan, F. (2026): Messreihen rund um die Obere Firstalm, Datei „inversion“. alpenexperte.de, abgerufen am TT.MM.JJJJ. CC BY 4.0. Ursprüngliche Daten: Bayerisches Landesamt für Umwelt.</blockquote>'
            + P('Dateiname und ursprüngliche Quelle bitte anpassen. Die Dateien wachsen weiter: Das Abrufdatum gehört dazu, und wer später nachrechnen will, speichert seine Datei mit ab. Eine dauerhafte Kennung (DOI) gibt es nicht.'))
