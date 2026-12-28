# Verzeichnis aller Werkzeuge der Seite (20.12.2026). Wird vom Werkzeugkasten (werkzeuge_build.py),
# von der Startseite (home_build.py, Zeile "Schnell zu") und vom Linkcheck genutzt.
# Format: (Gruppe, Name, kurzer Satz, Link)
WK = '/content/werkzeuge/index.html'
W = '/content/winter/index.html'
S = '/content/sternenhimmel/index.html'
LISTE = [
    ('📡 Jetzt & Wetter', '📡 Gemessen jetzt', 'Temperatur, Wind, Schnee und Inversion an Brecherspitz und Spitzingsee', '/wetter-webcams.html#gemessen'),
    ('📡 Jetzt & Wetter', '🌡️ Wetter-Prognose', 'Für Obere Firstalm, Rotwand und Schliersee', '/wetter-webcams.html#live'),
    ('📡 Jetzt & Wetter', '🌨️ Neuschnee 7 Tage', 'Wie viel Schnee an der Alm erwartet wird', '/wetter-webcams.html#neuschnee'),
    ('📡 Jetzt & Wetter', '🌧️ Fällt gerade was an der Alm?', 'Niederschlag der DWD-Station Obere Firstalm, alle 10 Minuten', WK + '#wz-niederschlag'),
    ('📡 Jetzt & Wetter', '🌨️ Regen oder Schnee an der Alm?', 'Schneefallgrenze der nächsten 48 Stunden', WK + '#wz-regenschnee'),
    ('📡 Jetzt & Wetter', '📊 Wie gut war die Prognose?', 'Die Mitschrift: Schnee, Temperatur, Niederschlag, Inversion, Lawinenstufen', WK + '#wz-prognose'),
    ('📡 Jetzt & Wetter', '🧭 Höhenmesser einstellen', 'Aktueller Luftdruck vom Wetterdienst', WK + '#wz-hoehenmesser'),
    ('📡 Jetzt & Wetter', '🔭 Fernsicht heute', 'Gemessene Sichtweite und welche Gipfel man sieht', WK + '#wz-fernsicht'),
    ('📡 Jetzt & Wetter', '😎 Sonnenbrand-Gefahr', 'UV-Index der nächsten Tage', WK + '#wz-uv'),
    ('📡 Jetzt & Wetter', '📹 Webcams', 'Spitzingsee, Firstalm und Umgebung', '/wetter-webcams.html#webcams'),
    ('📡 Jetzt & Wetter', '📊 Klima am Spitzing', 'Messreihen: Schnee seit 1961, Niederschlag seit 1951 und mehr', '/content/klima/index.html'),
    ('📡 Jetzt & Wetter', '📈 Was sich verändert hat', 'Regen, Schnee, Pflanzen und Bäche seit 1951, zum Antippen', '/content/klima/region.html#antippen'),
    ('❄️ Winter', '🚦 Winter-Ampel für heute', 'Einschätzung aus Messung und Modell, mit Inversions-Check', W + '#winter-heute'),
    ('❄️ Winter', '🏔️ Lawinenlage heute', 'Gefahrenstufe vom Lawinenwarndienst, verständlich erklärt', WK + '#wz-lawine'),
    ('❄️ Winter', '🌬️ Föhn-Check', 'Kommt Föhn – und was das für den Tag heißt', W + '#fo-box'),
    ('❄️ Winter', '💧 Tauwetter & Dachlawinen', 'Wann Schnee von Dächern rutscht', W + '#tw-box'),
    ('❄️ Winter', '🥶 Kälte-Rechner', 'Gefühlte Temperatur bei Wind', W + '#rechner'),
    ('❄️ Winter', '⛰️ Aufstiegs- und Umkehrzeit-Rechner', 'Wie lange hinauf – und wann umdrehen', W + '#rechner'),
    ('❄️ Winter', '🏠 Welche Hütte hat heute offen?', 'Hütten rund um den Spitzing', W + '#huetten-heute'),
    ('❄️ Winter', '🎒 Winter-Packliste', 'Zum Abhaken für den Wintertag', W + '#p-box'),
    ('❄️ Winter', '🌙 Rodelwetter heute Abend', 'Messwerte und Prognose für die Firstalm-Rodelbahn', W + '#rodelwetter'),
    ('❄️ Winter', '🌕 Mondschein-Planer fürs Rodeln', 'An welchen Abenden der Mond über den Bergen steht', WK + '#wz-mond'),
    ('❄️ Winter', '🌙 Winterabend planen', 'Aufstieg, Essen, Rodeln – passt der Zeitplan?', W + '#abendplan'),
    ('❄️ Winter', '🦊 Ruhezeiten der Wildtiere', 'Wann Rücksicht heute besonders wichtig ist', W + '#ruhezeiten'),
    ('❄️ Winter', '📐 Hangneigung & Schneedecke', 'Lawinenwissen zum Anschauen', W + '#lawinenwissen'),
    ('🥾 Touren', '📍 Wohin heute?', 'Tourenvorschläge passend zu Wetter und Zeit', '/content/heute/index.html'),
    ('🥾 Touren', '⛈️ Gewitter-Check', 'Gewitterrisiko für heute und morgen', '/content/wandern/index.html#gewitter-check'),
    ('🥾 Touren', '⏱️ Gehzeit-Rechner', 'Zurück vor der Dunkelheit?', '/content/wandern/index.html#gehzeit'),
    ('🥾 Touren', '🌅 Tageslicht auf jeder Wandertour', 'Späteste Startzeit mit 30 Minuten Reserve', '/content/wandern/index.html#firstalm-hub'),
    ('🥾 Touren', '🚦 Gravel: Heute fahrbar?', 'Wetter am höchsten Punkt der Tour', '/gravel.html#ampel'),
    ('🥾 Touren', '⏱️ Gravel: Fahrzeit-Rechner', 'Zurück vor der Dunkelheit?', '/gravel.html#fahrzeit'),
    ('🥾 Touren', '🗺️ Alle Gravel-Touren auf einer Karte', 'Alle Strecken ab der Oberen Firstalm', '/gravel.html#karte-alle'),
    ('🥾 Touren', '🏔️ 3D-Tourenflug', 'Strecke über echtem Gelände abfliegen', '/gravel.html#sec-firstalm20'),
    ('🥾 Touren', '🚦 MTB: Heute fahrbar?', 'Wetter am höchsten Punkt der Tour', '/content/mtb/index.html#ampel'),
    ('🥾 Touren', '⏱️ MTB: Fahrzeit-Rechner', 'Zurück vor der Dunkelheit?', '/content/mtb/index.html#fahrzeit'),
    ('🥾 Touren', '📈 Eigene GPX vergleichen', 'Deine Aufzeichnung neben die Touren hier legen', WK + '#wz-gpx'),
    ('🥾 Touren', '🥤 Trinken & Essen für die Tour', 'Wie viel Flüssigkeit und Energie', WK + '#wz-proviant'),
    ('🥾 Touren', '🌡️ Wie kalt ist es oben?', 'Temperatur und Windchill in der Höhe', '/content/layering/index.html#temperatur-rechner'),
    ('🥾 Touren', '✅ Packlisten zum Abhaken', 'Tagestour, Hütte, Winter, Gravel, Bikepacking', '/packlisten.html#pack-werkzeug'),
    ('🥾 Touren', '🏔️ Welcher Berg ist das?', 'Rundumblick von der Oberen Firstalm', '/content/panorama/index.html#blick'),
    ('🥾 Touren', '☀️ Sonne und Mond an der Alm', 'Wann die Sonne hinter den Bergen auf- und untergeht', '/content/panorama/index.html#sonne'),
    ('🥾 Touren', '🧲 Kompass-Abweichung', 'Wie weit die Nadel von Nord abweicht', WK + '#wz-kompass'),
    ('🌌 Nacht & Himmel', '🔭 Heute Nacht am Himmel', 'Mond, Wolken und was sichtbar ist', S + '#heute'),
    ('🌌 Nacht & Himmel', '🗺️ Sternkarte', 'Der Himmel über der Alm, jetzt', S + '#sternkarte'),
    ('🌌 Nacht & Himmel', '🧭 Blick in eine Himmelsrichtung', 'Handy hochhalten und Sterne finden', S + '#ausblick'),
    ('🌌 Nacht & Himmel', '🌌 Polarlicht', 'Wann es in Bayern möglich ist', S + '#polarlicht'),
    ('🌌 Nacht & Himmel', '🧮 Belichtungs-Rechner', 'Wie lange belichten, bevor Sterne zu Strichen werden', S + '#kamera-rechner'),
    ('🌌 Nacht & Himmel', '🛰️ ISS über der Alm', 'Wann die Raumstation sichtbar vorbeizieht', WK + '#wz-iss'),
    ('🌌 Nacht & Himmel', '✨ Helle Satelliten und Starlink-Ketten', 'Was heute Nacht über die Alm zieht', WK + '#wz-satelliten'),
    ('🆘 Sicherheit', '🆘 Notfall-Kärtchen', 'Zum Ausdrucken und Einstecken', '/content/sicherheit/index.html#notfall-karte'),
    ('🆘 Sicherheit', '🥶 Kälte-Notfall', 'Unterkühlung und Erfrierung erkennen', W + '#notfallkarte'),
    ('🆘 Sicherheit', '⚡ Wie weit ist das Gewitter?', 'Sekunden zwischen Blitz und Donner zählen', WK + '#wz-gewitter'),
    ('🌿 Natur & Wissen', '🗓️ Gerade jetzt in der Natur', 'Was Tiere und Pflanzen gerade tun', '/content/fauna/index.html#natur-jetzt'),
    ('🌿 Natur & Wissen', '🏊 Wassertemperatur Schliersee', 'Gemessen, alle 15 Minuten', WK + '#wz-seetemp'),
    ('🌿 Natur & Wissen', '🐾 Spuren im Schnee', 'Wer war das?', '/content/winter/wissen.html#spuren'),
    ('🌿 Natur & Wissen', '📸 Fotolicht', 'Goldene und blaue Stunde an der Alm', '/content/winter/wissen.html#fotolicht'),
    ('🌿 Natur & Wissen', '🧰 Schneelast, Akku & Wachs', 'Winter-Alltag zum Nachrechnen', '/content/winter/wissen.html#alltag'),
    ('🌿 Natur & Wissen', '🔬 Winter-Labor', 'Schnee-, Rodel- und Carving-Physik zum Ausprobieren', '/content/winter/wissen.html#labor'),
]
# Schnell-zu-Knöpfe auf der Startseite je Modus (Namen aus LISTE)
SCHNELL = {
    'winter': ['📡 Gemessen jetzt', '🏔️ Lawinenlage heute', '🌙 Rodelwetter heute Abend', '🥶 Kälte-Rechner', '🏠 Welche Hütte hat heute offen?', '🔭 Heute Nacht am Himmel'],
    'sommer': ['📡 Gemessen jetzt', '⛈️ Gewitter-Check', '⏱️ Gehzeit-Rechner', '🚦 Gravel: Heute fahrbar?', '📍 Wohin heute?', '🏔️ Welcher Berg ist das?'],
    'nacht': ['🔭 Heute Nacht am Himmel', '🗺️ Sternkarte', '🌕 Mondschein-Planer fürs Rodeln', '🛰️ ISS über der Alm', '🌌 Polarlicht', '🌙 Rodelwetter heute Abend'],
}
LINK = {n: u for _, n, _, u in LISTE}
for v in SCHNELL.values():
    for n in v: assert n in LINK, n


# Kurznamen für die QR-Adressen /q/<name> (qr_build.py, werkzeuge_build.py). Name geändert = neue Adresse: gedruckte Codes brauchen dann eine Weiterleitung.
import re
def ohne(t): return re.sub(r'^[^0-9A-Za-zÄÖÜäöü]+', '', t).strip()
def kurz(t):
    t = ohne(t).lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')): t = t.replace(a, b)
    w = [x for x in re.sub(r'[^a-z0-9]+', ' ', t).split() if x not in ('der', 'die', 'das', 'an', 'auf', 'in', 'fuer', 'fuers', 'am', 'was', 'wie', 'wann', 'ist', 'hat', 'und', 'oder', 'eine', 'einer', 'heute', 'alle')]
    return '-'.join(w[:3])
