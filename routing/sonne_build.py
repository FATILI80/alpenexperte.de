#!/usr/bin/env python3
"""Sonne & Licht an der Oberen Firstalm -> content/sternenhimmel/sonne-licht.html
Sonnenauf-/untergang, bürgerliche Dämmerung, Alpenglühen (Sonne 4° unter Horizont), Tageslänge
mit PyEphem für 47.6701 N, 11.8540 E, 1.375 m – freier (mathematischer) Horizont."""
import sys
from datetime import datetime
from zoneinfo import ZoneInfo
import ephem
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG, FIGV

LAT, LON, HOEHE = '47.6701', '11.8540', 1375
TZ = ZoneInfo('Europe/Berlin')
sonne = ephem.Sun()

def obs(datum, horizont):
    o = ephem.Observer(); o.lat, o.lon, o.elevation = LAT, LON, HOEHE
    o.pressure, o.horizon, o.date = 0, horizont, datum
    return o

def lok(d):
    return ephem.Date(d).datetime().replace(tzinfo=ZoneInfo('UTC')).astimezone(TZ)

def tag(datum):
    mittag = datum + ' 11:00'
    o = obs(mittag, '-0:50')
    auf, unter = lok(o.previous_rising(sonne)), lok(o.next_setting(sonne))
    o6 = obs(mittag, '-6')
    hell, dunkel = lok(o6.previous_rising(sonne, use_center=True)), lok(o6.next_setting(sonne, use_center=True))
    o4 = obs(mittag, '-4')
    glut = lok(o4.next_setting(sonne, use_center=True))
    d = unter - auf
    h, m = divmod(round(d.total_seconds() / 60), 60)
    return auf, unter, hell, dunkel, glut, f'{h} h {m:02d} min'

f = lambda t: t.strftime('%H:%M')
zeilen = []
MON = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']
for jahr, monat in [(2026, 12)] + [(2027, m) for m in range(1, 13)]:
    for t in (1, 15):
        auf, unter, hell, dunkel, glut, laenge = tag(f'{jahr}/{monat}/{t}')
        zone = 'MESZ' if auf.utcoffset().total_seconds() == 7200 else 'MEZ'
        zeilen.append([f'{t}. {MON[monat-1]} {jahr}', f(hell), f(auf), f(unter), f(glut), f(dunkel), laenge, zone])

# Extremwerte 2027
kurz = tag('2027/12/21'); lang = tag('2027/6/21')

q = Q('Stand: 30. November 2026. Zeiten berechnet mit PyEphem für die Obere Firstalm (47,670° N, 11,854° E, 1.375 m).')
EPH = q('PyEphem – astronomische Berechnungsbibliothek (Rhodes Mill)', 'https://rhodesmill.org/pyephem/')
DAE = q('wetter.de Wetterlexikon: Dämmerung (bürgerliche, nautische, astronomische Dämmerung)', 'https://www.wetter.de/cms/wetterlexikon-daemmerung-2398537.html')
ALP = q('wetter.net Lexikon: Alpenglühen (am deutlichsten bei rund 4° Sonnentiefe)', 'https://www.wetter.net/lexikon/alpengluehen.html')
WMO = q('WMO International Cloud Atlas: Alpenglühen', 'https://cloudatlas.wmo.int/en/alpengluhen.html')
SPK = q('Spektrum Lexikon der Geographie: Alpenglühen (Rayleigh-Streuung)', 'https://www.spektrum.de/lexikon/geographie/alpengluehen/273')
INV = q('wetterdienst.de Thema des Tages: Inversionswetterlage', 'https://www.wetterdienst.de/Deutschlandwetter/Thema_des_Tages/4733/inversionswetterlage')
HN = q('Spektrum Lexikon der Geowissenschaften: Hochnebel', 'https://www.spektrum.de/lexikon/geowissenschaften/hochnebel/6955')
HN2 = q('wetter.de Wetterlexikon: Hochnebel', 'https://www.wetter.de/cms/wetterlexikon-hochnebel-2399621.html')

b = []
b.append(BOX('<strong>Wichtig vorab:</strong> Alle Zeiten gelten für einen <em>freien Horizont</em>. An der Firstalm stehen Berge rundum – die Sonne verschwindet hinter den Kämmen also früher und taucht später auf, als die Tabelle sagt. Für die Frage „Wann wird es dunkel?“ ist das egal: Die Dämmerung hängt vom Sonnenstand unter dem Horizont ab, nicht von den Bergen.', '#fff7ed', '#ef6c00'))

b.append(H2('tabelle', '📅 Sonnenzeiten Dezember 2026 – Dezember 2027', 'Je zum 1. und 15. des Monats, Ortszeit (MEZ bzw. MESZ).'))
b.append(TAB(['Datum', 'Hell ab', 'Aufgang', 'Untergang', 'Alpenglühen ca.', 'Dunkel ab', 'Tageslänge', 'Zeit'], zeilen))
b.append(P(f'<strong>Hell ab / Dunkel ab</strong> = Beginn bzw. Ende der bürgerlichen Dämmerung: Die Sonne steht 6° unter dem Horizont.{DAE} <strong>Aufgang/Untergang</strong> = oberer Sonnenrand am Horizont, mit Lichtbrechung. <strong>Alpenglühen</strong> = Zeitpunkt, zu dem die Sonne abends rund 4° unter dem Horizont steht.{ALP} Berechnung: PyEphem.{EPH}'))
b.append(P(f'Kürzester Tag 2027 (21. Dezember): {kurz[5]}, Sonnenuntergang {f(kurz[1])} Uhr. Längster Tag (21. Juni): {lang[5]}, Sonnenuntergang {f(lang[1])} Uhr.'))

b.append(H2('wandern', '🔦 Wann muss ich zurück sein?', 'Eigene Faustregel aus der Tabelle, kein Ersatz für eine Stirnlampe im Rucksack.'))
b.append(UL([
    'Nach Sonnenuntergang bleibt rund eine halbe Stunde bürgerliche Dämmerung – im Wald und in Nordhängen deutlich weniger.',
    'Im Dezember wird es an der Firstalm schon gegen 17 Uhr dunkel (siehe Tabelle). Wer um 13 Uhr noch am Gipfel steht, sollte den Abstieg nicht trödeln.',
    'Rodeln am Abend: Ohne Beleuchtung ist die Bahn nach „Dunkel ab“ nicht sicher – Stirnlampe mitnehmen.',
    'Unsere Gehzeiten sind ohne Pausen gerechnet. Pausen dazurechnen und mit „Dunkel ab“ vergleichen.',
]))

b.append(H2('gluehen', '🌄 Alpenglühen: wann und warum', 'Rote Gipfel, wenn die Sonne schon weg ist.'))
b.append(P(f'Alpenglühen ist eine Dämmerungserscheinung: Kalk- und Schneewände werden vom roten Licht der tief stehenden Sonne angestrahlt.{ALP} Physikalisch steckt die Streuung des Lichts dahinter: Blaues Licht wird in der Luft viel stärker gestreut als rotes. Bei tiefer Sonne ist der Weg durch die Atmosphäre lang, übrig bleibt das Rot.{SPK}'))
b.append(P(f'Es verschwindet nach einer kurzen bläulichen Phase, sobald der Erdschatten die Gipfel erreicht; manchmal folgt ein zweites, schwächeres Glühen. Auch am Morgen kann man es sehen.{WMO} Am deutlichsten ist es bei einer Sonnentiefe von etwa 4° – das ist die Spalte „Alpenglühen ca.“ in der Tabelle.{ALP} Gut sichtbar ist es an hellen, nach Westen gerichteten Felswänden und bei klarem Himmel.'))

b.append(H2('nebelmeer', '☁️ Über dem Nebelmeer', 'Unten grau, oben Sonne: die Inversionswetterlage.'))
b.append(P(f'Normalerweise wird es mit der Höhe kälter. Bei einer <strong>Inversion</strong> liegt warme, trockene Luft über kalter, feuchter Luft. Wo die beiden Schichten aufeinandertreffen, staut sich häufig eine Nebeldecke – von der Firstalm aus ragen dann nur noch die Gipfel aus dem grauen Meer.{INV} Das passiert vor allem im Winterhalbjahr bei windarmem Hochdruck; im Winter reicht die Sonne tagsüber oft nicht, um die kalte Schicht aufzulösen.{INV}{HN2} Solcher Hochnebel kann sich tage- und wochenlang halten.{HN}'))
b.append(FIGV('nebelmeer-mondnacht-firstalm-2026-12.jpg', 'Nachtaufnahme im Mondlicht: Nebeldecke über dem Spitzingsee, darüber verschneite Berge und einzelne Sterne', 'Nebel über dem Spitzingsee, die Alm darüber im Klaren: Blick von der Oberen Firstalm nach Südosten am 22.12.2026 gegen 19:45 Uhr im Licht des fast vollen Mondes (97 % beleuchtet, berechnet). Die Sterne oben links zeigen, dass es kein Tagfoto ist. Die Messstationen des Landesamts für Umwelt zeigten an diesem Tag die Inversion: Um 14 Uhr war es am Brecherspitz (ca. 1.625 m) 2,0 °C wärmer als am Spitzingsee (1.100 m); am Abend war der Unterschied fast verschwunden (19 Uhr: +0,3 °C) – der Nebel lag trotzdem noch im Kessel. Foto: Fatih Özhan.'))
b.append(BOX('<strong>Woran man es erkennt:</strong> Hochdruck, kaum Wind, im Tal tagelang grau und kalt – und die Webcams in der Höhe zeigen Sonne. Ob die Firstalm (1.375 m) über oder im Nebel liegt, hängt davon ab, wie hoch die Inversion reicht. Das lässt sich nicht pauschal berechnen; die Webcams zeigen es am zuverlässigsten. <a href="/wetter-webcams.html">Zu Wetter &amp; Webcams →</a>'))
b.append(q.liste())

seite('content/sternenhimmel/sonne-licht.html',
      'Sonnenaufgang, Sonnenuntergang & Alpenglühen an der Firstalm 2027',
      '🌅 Sonne & Licht an der Oberen Firstalm',
      'Wann geht die Sonne auf, wann wird es dunkel, wann glühen die Gipfel? Berechnete Zeiten für Dezember 2026 bis Dezember 2027 – dazu Alpenglühen und Nebelmeer, mit Quellen.',
      FIG('sonnenuntergang-obere.jpg', 'Abendsonne über dem Bergkamm an der Oberen Firstalm', 'Abendsonne an der Oberen Firstalm: Hier verschwindet die Sonne hinter dem Kamm, bevor sie rechnerisch untergeht.'),
      [('tabelle', '📅 Sonnenzeiten'), ('wandern', '🔦 Zurück sein'), ('gluehen', '🌄 Alpenglühen'), ('nebelmeer', '☁️ Nebelmeer'), ('quellen', '📚 Quellen')],
      ''.join(b),
      f'Sonnenaufgang und -untergang an der Oberen Firstalm (1.375 m) für 2027: Dämmerung, Tageslänge, Alpenglühen und Inversion/Nebelmeer – berechnet und mit Quellen.',
      'Sonne & Licht', 'Weiter: <a href="/content/sternenhimmel/index.html">Sternenhimmel</a> · <a href="/wetter-webcams.html">Wetter &amp; Webcams</a> · <a href="/content/wandern/index.html">Wandern</a>')

import affiliate_inject; affiliate_inject.main()

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
