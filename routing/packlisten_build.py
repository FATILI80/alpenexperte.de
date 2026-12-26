#!/usr/bin/env python3
"""Packlisten (packlisten.html): Listen nach DAV-Empfehlungen + eigene Gravel-/Winterlisten, Amazon-Suchlinks (Anzeige)."""
import sys
from urllib.parse import quote_plus
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, FIG

q = Q('Stand: 30. November 2026. Packlisten sind Empfehlungen – was du wirklich brauchst, hängt von Tour, Wetter und Jahreszeit ab.')
DAV1 = q('DAV: Das ist der richtig gepackte Wanderrucksack', 'https://www.alpenverein.de/artikel/das-ist-der-richtig-gepackte-wanderrucksack_633664a0-ba50-4eb1-8251-470355129173')
DAV2 = q('DAV: Was gehört bei einer Hüttenübernachtung in den Rucksack?', 'https://www.alpenverein.de/artikel/packliste-fur-die-huettenuebernachtung_cd3016db-6a2d-44c0-a5d5-90a750eaa056')
DAV3 = q('DAV: Checkliste für die erfolgreiche Planung einer Hüttentour', 'https://www.alpenverein.de/artikel/huettentour-checkliste-planung_31b06530-dd42-4d29-ad37-527ef742a2e9')
DAVMO = q('DAV-Sektion München & Oberland: Packliste Hüttenübernachtung (Hüttenschlafsack ist Pflicht, Kartenzahlung nicht möglich)', 'https://www.alpenverein-muenchen-oberland.de/dav-ausruestungsverleih-in-muenchen/dav-packlisten/packliste-huettenuebernachtung')
DAV4 = q('DAV: Packliste für Wanderungen im Frühjahr', 'https://www.alpenverein.de/artikel/packliste-fur-wanderungen-im-fruhjahr_c1c01d77-76a2-49bf-84f0-e5784bc546d9')

AMZ = lambda s: f'https://www.amazon.de/s?k={quote_plus(s)}&amp;linkCode=ll2&amp;tag=bb8ozi-21'

def liste(titel, zeilen, quelle=''):
    tr = ''.join(
        f'<tr><td style="padding:8px 9px;border-bottom:1px solid #e5e7eb;vertical-align:top;"><label style="display:flex;gap:8px;align-items:flex-start;cursor:pointer;"><input type="checkbox" style="margin-top:4px;width:18px;height:18px;"> <span><strong>{was}</strong><br><span style="color:#4b5563;font-size:.9rem;">{warum}</span></span></label></td>'
        f'<td style="padding:8px 9px;border-bottom:1px solid #e5e7eb;vertical-align:top;white-space:nowrap;">'
        + (f'<a href="{AMZ(such)}" target="_blank" rel="sponsored noopener nofollow" style="color:#b45309;font-weight:600;font-size:.88rem;">Amazon →</a>' if such else '') + '</td></tr>'
        for was, warum, such in zeilen)
    return (f'<div style="border:1px solid #2e7d32;border-radius:12px;overflow:hidden;margin:12px 0 18px;"><div style="background:#e8f5e9;padding:9px 12px;font-weight:700;color:#14532d;">{titel}{quelle}</div>'
            f'<table style="width:100%;border-collapse:collapse;font-size:.95rem;color:#1f2933;table-layout:fixed;"><colgroup><col><col style="width:92px"></colgroup>{tr}</table></div>')

b = []
b.append(BOX('<span style="background:#6c757d;color:#fff;padding:2px 7px;border-radius:4px;font-size:.75rem;font-weight:700;">Anzeige</span> Die „Amazon →“-Links sind Partnerlinks zu einer Suche in der jeweiligen Kategorie. Kaufst du darüber, erhält alpenexperte.de eine Provision; der Preis ändert sich nicht. Bestimmte Marken werden hier nicht empfohlen – die Listen selbst stammen vom Alpenverein oder aus eigener Erfahrung, das steht jeweils dabei. Zum Abhaken einfach die Kästchen antippen.', '#f8fafc', '#94a3b8'))

b.append(H2('tagestour', '🥾 Tageswanderung', 'Die Grundausstattung für jede Bergwanderung – auch für die „kurze“ Runde zur Firstalm.'))
b.append(liste('Ausrüstung', [
    ('Rucksack 20–30 Liter mit Regenhülle', 'Reicht für Tagestouren.' + DAV4, 'wanderrucksack 25 liter regenhülle'),
    ('Wanderschuhe mit Profilsohle', 'Auf Forstwegen und Bergpfaden rund um den Spitzingsee unverzichtbar.', 'wanderschuhe'),
    ('Regenjacke', 'Wasserdicht und atmungsaktiv.' + DAV4, 'regenjacke wandern'),
    ('Wechselwäsche, Mütze und Handschuhe', 'Oben ist es oft kälter und windiger als im Tal.' + DAV1, 'funktionsshirt merino'),
    ('Trinkflasche, mindestens 1 Liter pro Person', DAV1, 'trinkflasche 1 liter'),
    ('Proviant', 'Belegte Brote, Obst – und etwas Leichtes extra.' + DAV1, ''),
    ('Sonnenschutz', 'Kopfbedeckung, Sonnenbrille, Sonnencreme – auch im Winter.' + DAV1, 'sonnenbrille bergsport kategorie 3'),
    ('Handy (geladen) und Karte/App', 'Notruf 112; Offline-Karte, falls kein Netz.' + DAV1, 'powerbank klein'),
]))
b.append(liste('Notfall', [
    ('Erste-Hilfe-Set', 'Heft- und Blasenpflaster, Mullbinde, Desinfektion, Pinzette.' + DAV1, 'erste hilfe set outdoor'),
    ('Rettungsdecke bzw. Biwaksack', DAV1, 'biwaksack'),
    ('Stirnlampe', 'Im Herbst und Winter wird es früh dunkel – im Dezember an der Firstalm gegen 17 Uhr.', 'stirnlampe wandern'),
    ('Persönliche Medikamente', DAV1, ''),
]))

b.append(H2('huette', '🛖 Hüttenübernachtung', 'Zusätzlich zur Tagestour-Liste.'))
b.append(liste('Für die Nacht auf der Hütte', [
    ('Hüttenschlafsack', 'Auf Alpenvereinshütten Pflicht – aus Hygienegründen.' + DAVMO, 'hüttenschlafsack'),
    ('Bargeld', 'Kartenzahlung ist auf vielen Hütten nicht möglich.' + DAVMO, ''),
    ('Alpenvereinsausweis', 'Mitglieder zahlen weniger für die Übernachtung.' + DAV2, ''),
    ('Hüttenschuhe', DAV2, 'hüttenschuhe leicht'),
    ('Stirn- oder kleine Taschenlampe', 'Falls man nachts aufstehen muss.' + DAV2, 'stirnlampe rotlicht'),
    ('Ohrstöpsel', 'Für eine ruhige Nacht im Lager.' + DAV2, 'ohrstöpsel schlafen'),
    ('Kleines Handtuch (Mikrofaser)', 'Klein, leicht, trocknet schnell.' + DAV2, 'mikrofaser handtuch'),
    ('Waschbeutel', 'Zahnbürste, Zahnpasta, Seife, Deo – klein halten.' + DAV3, 'kulturbeutel klein'),
    ('Powerbank', DAV3, 'powerbank 10000'),
]))
b.append(P('Auf der Oberen Firstalm schläfst du im Zimmer mit Bettwäsche – dort brauchst du keinen Hüttenschlafsack. <a href="/content/uebernachten/index.html">Übernachten auf der Firstalm →</a>'))

b.append(H2('winter', '❄️ Winterwandern, Rodeln, Schneeschuh', 'Eigene Liste aus dem Alltag an der Firstalm; Lawinenausrüstung nach DAV.'))
b.append(liste('Zusätzlich im Winter', [
    ('Grödel (Schuhspikes)', 'Für vereiste Wege und den Aufstieg auf der Rodelbahn.', 'grödel spikes'),
    ('Gamaschen', 'Halten Schnee aus dem Schuh.', 'gamaschen wandern'),
    ('Warme Handschuhe und Mütze, Ersatzhandschuhe', 'Beim Rodeln werden Handschuhe nass.', 'winterhandschuhe wasserdicht'),
    ('Thermoskanne', 'Warmer Tee bei der Pause.', 'thermoskanne 0,5 liter'),
    ('Stirnlampe', 'Für den Rückweg nach dem Mondscheinrodeln oder späten Touren.', 'stirnlampe'),
    ('Schlitten', 'Oder vor Ort an der Oberen Firstalm leihen (7 €).', 'rodel holzschlitten'),
    ('Schneeschuhe und Stöcke mit Schneetellern', 'Nach Neuschnee abseits geräumter Wege.', 'schneeschuhe'),
    ('LVS-Gerät, Sonde, Schaufel', 'Bei jeder Skitour und jeder Schneeschuhtour abseits geräumter Wege – plus Übung im Umgang.', 'lawinenverschütteten suchgerät set'),
]))
b.append(P('Vor jeder Wintertour: <a href="/content/winter/lawinenkunde-grundlagen.html">Lawinenlagebericht lesen</a> und die <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a> beachten.'))

b.append(H2('gravel', '🚴 Gravel-Tagestour', 'Eigene Liste aus rund 1.500 km Gravel ab der Firstalm.'))
b.append(liste('Am Rad und im Trikot', [
    ('Ersatzschlauch oder Tubeless-Reparaturset', 'Auf Schotter sind Platten häufiger als auf Asphalt.', 'tubeless reparaturset'),
    ('Minipumpe oder CO₂-Kartuschen', '', 'minipumpe fahrrad'),
    ('Multitool mit Kettennieter, Kettenschloss', '', 'multitool fahrrad kettennieter'),
    ('Reifenheber', '', 'reifenheber'),
    ('Zwei Flaschen', 'Zwischen Valepp und Brandenberg gibt es lange Abschnitte ohne Einkehr.', 'trinkflasche fahrrad 750'),
    ('Windweste oder leichte Jacke', 'Für Abfahrten vom Spitzingsattel und über die Pässe.', 'windweste radsport'),
    ('Licht vorne und hinten', 'Für Tunnel, Dämmerung und Straßenabschnitte.', 'fahrradlicht set stvzo'),
    ('Riegel oder Gels', '', 'energieriegel'),
    ('Ausweis und Bargeld', 'Für Grenzgänger-Touren nach Tirol und kleine Almen.', ''),
]))
b.append(P('Die Touren dazu: <a href="/gravel.html">71 Gravel-Touren ab der Firstalm</a> · Regeln in Tirol: <a href="/content/gravel/rechtslage-bayern-tirol.html">Rechtslage Bayern &amp; Tirol</a>.'))

b.append(H2('bikepacking', '🏕 Bikepacking (mehrere Tage)', 'Zusätzlich zur Gravel-Liste; eigene Liste.'))
b.append(liste('Taschen und Übernachtung', [
    ('Rahmen-, Lenker- und Satteltasche', 'Schweres nah an den Rahmen, Leichtes nach außen.', 'bikepacking taschen set'),
    ('Hüttenschlafsack oder Schlafsack', 'Je nach Übernachtung – auf Alpenvereinshütten Pflicht.' + DAVMO, 'hüttenschlafsack'),
    ('Ladekabel und Powerbank', 'Für Navi und Handy.', 'powerbank 20000'),
    ('Ersatzbremsbeläge', 'Lange Abfahrten mit Gepäck fressen Beläge.', 'bremsbeläge scheibenbremse'),
    ('Kettenöl', '', 'kettenöl'),
]))
b.append(q.liste())

seite('packlisten.html', 'Packlisten zum Abhaken: Wandern, Hütte, Winter, Gravel',
      '🎒 Packlisten zum Abhaken',
      'Was in den Rucksack gehört – für Tageswanderung, Hüttenübernachtung, Winter und Rodeln, Gravel und Bikepacking. Die Wander- und Hüttenlisten folgen den Empfehlungen des Alpenvereins, die Winter- und Rad-Listen stammen aus dem Alltag an der Oberen Firstalm.',
      FIG('Gravel%20Pause.jpg', 'Gravelbike bei einer Pause', 'Pause auf einer Gravel-Tour ab der Oberen Firstalm.'),
      [('tagestour', '🥾 Tagestour'), ('huette', '🛖 Hütte'), ('winter', '❄️ Winter'), ('gravel', '🚴 Gravel'), ('bikepacking', '🏕 Bikepacking'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Packlisten zum Abhaken für Tageswanderung, Hüttenübernachtung (Hüttenschlafsack, Bargeld), Winter und Rodeln, Gravel und Bikepacking – nach DAV-Empfehlungen und eigener Erfahrung.',
      'Packlisten', 'Weiter: <a href="/shopping.html">Shop &amp; Deals</a> · <a href="/content/wandern/index.html">Wandern</a> · <a href="/gravel.html">Gravel</a>')

import seo_inject; seo_inject.main()

import affiliate_inject; affiliate_inject.main()
import webp_inject; webp_inject.main()
