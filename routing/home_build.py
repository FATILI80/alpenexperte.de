#!/usr/bin/env python3
"""Startseite: Saison-Block, Aus erster Hand, Touren-Teaser, Neu auf der Seite.
Idempotent zwischen <!--HOME-START--> und <!--HOME-END--> nach dem Abschnitt „Heute am Berg“."""
import re
import sys
sys.path.insert(0, 'routing')

P = 'routing/alte_startseite.html'  # bisherige Startseite, seit 26.12.2026 nur noch Ablage; die neue baut routing/startseite_build.py
W = 'max-width:1100px;margin:26px auto;padding:0 16px;'
H2 = lambda i, t, sub='': (f'<h2 id="{i}" style="color:#14532d;font-size:1.45rem;margin:0 0 4px;">{t}</h2>'
                           + (f'<p style="margin:0 0 12px;color:#4b5563;">{sub}</p>' if sub else ''))
GRID = 'display:grid;grid-template-columns:repeat(auto-fit,minmax(195px,1fr));gap:14px;'


def bildkarte(href, img, alt, titel, text, badge=''):
    return (f'<a href="{href}" style="display:block;background:#fff;border:1px solid #d1e7d6;border-radius:14px;overflow:hidden;text-decoration:none;color:#0f2942;box-shadow:0 2px 8px rgba(0,0,0,.05);">'
            f'<div style="position:relative;"><img src="/images/{img}" alt="{alt}" loading="lazy" style="width:100%;height:150px;object-fit:cover;display:block;">'
            + (f'<span style="position:absolute;left:8px;top:8px;background:#ea580c;color:#fff;font-size:.72rem;font-weight:700;padding:3px 8px;border-radius:999px;">{badge}</span>' if badge else '')
            + f'</div><div style="padding:11px 13px;"><strong style="color:#14532d;font-size:1.02rem;">{titel}</strong>'
            f'<p style="margin:5px 0 0;font-size:.9rem;line-height:1.45;">{text}</p></div></a>')


def sternkarte():
    """Karte Sternenhimmel mit eigenem Nachtfoto von der Alm."""
    punkte = [(12, 30, 2), (24, 66, 1), (33, 18, 1), (41, 48, 2), (52, 78, 1), (58, 24, 1), (67, 58, 2), (74, 14, 1), (83, 40, 1), (91, 70, 2), (8, 80, 1), (47, 10, 1)]
    sterne = ','.join(f'radial-gradient(circle at {x}% {y}%,#fff 0,#fff {r}px,transparent {r + 1}px)' for x, y, r in punkte)
    return ('<a href="/content/sternenhimmel/index.html#heute" style="display:block;background:#fff;border:1px solid #d1e7d6;border-radius:14px;overflow:hidden;text-decoration:none;color:#0f2942;box-shadow:0 2px 8px rgba(0,0,0,.05);"><div style="position:relative;"><img src="/images/nebelmeer-mondnacht-firstalm-2026-12-900.webp" alt="Mondnacht an der Oberen Firstalm: verschneites Hüttendach, Nebel über dem Spitzingsee, Berge und Sterne" width="900" height="507" loading="lazy" style="display:block;width:100%;height:auto;"><span style="position:absolute;left:8px;top:8px;background:#ea580c;color:#fff;font-size:.72rem;font-weight:700;padding:3px 8px;border-radius:999px;">Heute Nacht</span></div><div style="padding:11px 13px;"><strong style="color:#14532d;font-size:1.02rem;">🌌 Sternenhimmel: Geh nachts raus</strong><p style="margin:5px 0 0;font-size:.9rem;line-height:1.45;">Du übernachtest hier? Warm anziehen, vor die Tür, Kopf hoch: In klaren, mondlosen Nächten steht die Milchstraße über dir. Was heute zu sehen ist, steht auf der Seite.</p><p style="margin:8px 0 0;font-size:.82rem;color:#4b5563;">Foto: Fatih Özhan, Mondnacht an der Alm, 22.12.2026 · <span style="color:#15803d;font-weight:700;">Heute am Himmel →</span></p></div></a>')


def tourkarte(href, art, titel, km, hm, zeit=''):
    farbe = '#2563eb' if art == 'Gravel' else '#2e7d32'
    return (f'<a href="{href}" style="display:block;background:#fff;border:1px solid #e5e7eb;border-left:5px solid {farbe};border-radius:10px;padding:11px 13px;text-decoration:none;color:#0f2942;">'
            f'<span style="font-size:.74rem;font-weight:700;color:{farbe};">{"🚴" if art == "Gravel" else "🥾"} {art}</span><br>'
            f'<strong style="color:#14532d;">{titel}</strong><br>'
            f'<span style="font-size:.86rem;color:#374151;">{km} km · ↑ {hm} Hm' + (f' · {zeit}' if zeit else '') + '</span></a>')


teile = []
import alm_notizen
# Kachel "Heute an der Alm" auf Fatihs Wunsch (15.12.2026) von der Startseite genommen; bleibt im Winter-Guide.
# if alm_notizen.NOTIZEN:
#     teile.append(f'<section aria-label="Heute an der Alm" style="{W}">' + alm_notizen.kachel() + '</section>')
# 0) Schnell zu den Werkzeugen (20.12.2026, von Fatih freigegeben) – je Modus 6 Knöpfe + "Alle Werkzeuge"
import werkzeug_liste as _WL
def _schnell(modus):
    knoepfe = ''.join(f'<a href="{_WL.LINK[n]}" style="display:inline-flex;align-items:center;min-height:44px;box-sizing:border-box;background:#e8f5e9;color:#14532d;border:1px solid #a5d6a7;border-radius:999px;padding:8px 14px;text-decoration:none;font-weight:600;font-size:.95rem;">{n}</a>' for n in _WL.SCHNELL[modus])
    return (f'<div class="modus-block" data-m="{modus}"><section aria-label="Schnell zu den Werkzeugen" style="{W}">'
            '<div style="background:#fff;border:1px solid #cbd5e1;border-radius:14px;padding:14px 16px;">'
            '<h2 style="color:#14532d;margin:0 0 10px;font-size:1.25rem;">🧰 Schnell zu</h2>'
            '<div style="display:flex;flex-wrap:wrap;gap:8px;">' + knoepfe +
            '<a href="/content/werkzeuge/index.html#alle" style="display:inline-flex;align-items:center;min-height:44px;box-sizing:border-box;background:#14532d;color:#fff;border-radius:999px;padding:8px 16px;text-decoration:none;font-weight:700;font-size:.95rem;">Alle Werkzeuge →</a>'
            '</div></div></section></div>')
for _m in ('winter', 'sommer', 'nacht'):
    teile.append(_schnell(_m))
# 1) Saison-Block Winter (Schalter Winter/Sommer/Nacht, siehe HERO unten)
teile.append('<div class="modus-block" data-m="winter">' + f'<section aria-labelledby="saison" style="{W}">' + H2('saison', '❄️ Winter am Spitzing', 'Was jetzt geht – direkt von der Oberen Firstalm aus.')
             + f'<div style="{GRID}">'
             + bildkarte('/content/winter/firstalm-rodelbahn.html', 'obere-firstalm-schnee-nov-2026.jpg', 'Obere Firstalm im Schnee', '🛷 Rodelbahn Obere Firstalm',
                         'Rund 1000 Leihschlitten, Tickets an der Kasse oder an zwei QR-Automaten. Mondscheinrodeln mit Öffnungszeiten.', 'Aus erster Hand')
             + sternkarte()
             + bildkarte('/content/winter/rodeln-familie.html', 'rodelpiste.jpg', 'Rodelbahn im Winter', '🗺️ Rodelbahnen der Region',
                         'Über 30 Bahnen von Spitzing bis Tirol – mit Schwierigkeit, Länge, Höhenmetern und Mini-Karten.')
             + bildkarte('/wetter-webcams.html#schnee', 'AusblickWinterunterfirst.jpg', 'Winterlandschaft unter der Firstalm', '🌨️ Schneelage &amp; Webcams',
                         'Messstation Spitzingsee, Schneeberichte, Live-Wetter und die Webcams rund um den Sattel.')
             + bildkarte('/content/skigebiete/index.html', 'rotwand-ausblick-im-winter.jpg', 'Winterblick Richtung Rotwand', '⛷️ Skigebiet Spitzingsee',
                         'Pisten am Stümpfling und Taubenstein, Lifte und Einkehr im Skigebiet.')
             + bildkarte('/content/winter/schneeschuh/index.html', 'rotwand-ausblick-im-winter.jpg', 'Schneeschuhwanderer im Wald', '🥾 Schneeschuh ab der Firstalm',
                         'Ruhige Wintertouren abseits der Pisten – mit Routen und Ausrüstungstipps.')
             + bildkarte('/huetten.html#lyra-alm', 'lyra-alm-terrasse.jpg', 'Terrasse der Lyra Alm Schirmbar', '☂️ Lyra Alm Schirmbar',
                         'Gehört zur Oberen Firstalm: direkt am Pistenende am Lyralift, nur im Winter – Pizza, Germknödel und Chili con carne.')
             + '</div></section></div>')
teile.append('<div class="modus-block" data-m="sommer">' + f'<section aria-labelledby="saison-sommer" style="{W}">' + H2('saison-sommer', '🥾 Sommer am Spitzing', 'Touren ab der Oberen Firstalm – mit Karte und GPX.')
             + f'<div style="{GRID}">'
             + bildkarte('/content/wandern/index.html', 'wandern-brecherspitz.jpg', 'Wanderweg zum Brecherspitz', '🥾 Wandern', 'Brecherspitz, Rotwand, Bodenschneid und mehr – selbst gegangen, mit Höhenprofil.')
             + bildkarte('/gravel.html', 'gravel-biking-wald.jpg', 'Gravelbike im Wald', '🚴 Gravel', 'Eigene Runden rund um Schliersee und Spitzing.')
             + bildkarte('/huetten.html', 'obere-firstalm-terrasse.jpg', 'Terrasse der Oberen Firstalm', '🏠 Hütten &amp; Almen', 'Wo es was gibt, und wann offen ist.')
             + '</div></section></div>')
teile.append('<div class="modus-block" data-m="nacht">' + f'<section aria-labelledby="saison-nacht" style="{W}">' + H2('saison-nacht', '🌌 Nacht am Spitzing', 'Was am Himmel los ist – und was hier selbst gesehen wurde.')
             + f'<div style="{GRID}">'
             + bildkarte('/content/sternenhimmel/index.html#heute', 'sternenhimmel-eigen-2026-12-13-1.jpg', 'Sternenhimmel über der Oberen Firstalm', '🔭 Heute am Himmel', 'Mond, Planeten, Sternschnuppen – berechnet für die Alm.')
             + bildkarte('/content/sternenhimmel/index.html#unsere-naechte', 'sternenhimmel-eigen-2026-12-13-3.jpg', 'Eigene Nachtaufnahme von der Oberen Firstalm', '📷 Nächte an der Alm', 'Eigene Aufnahmen von der Oberen Firstalm.', 'Aus erster Hand')
             + bildkarte('/content/winter/firstalm-rodelbahn.html', 'rodelpiste.jpg', 'Rodelbahn im Winter', '🛷 Mondscheinrodeln', 'Rodeln am Abend – mit Öffnungszeiten.')
             + '</div></section></div>')

# 2) Aus erster Hand
# Für unterwegs (19.12.2026, von Fatih freigegeben)
def werkzeug(href, icon, titel, text):
    return (f'<a href="{href}" style="display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid #d1e7d6;border-left:5px solid #ea580c;border-radius:12px;padding:12px 14px;text-decoration:none;color:#0f2942;">'
            f'<span style="font-size:1.9rem;line-height:1;" aria-hidden="true">{icon}</span><span><strong style="color:#14532d;font-size:1.02rem;">{titel}</strong>'
            f'<span style="display:block;margin-top:3px;font-size:.88rem;line-height:1.4;color:#374151;">{text}</span></span></a>')
teile.append(f'<section aria-labelledby="unterwegs" style="{W}">' + H2('unterwegs', '🎒 Für unterwegs', 'Kleine Helfer für deinen Tag an der Oberen Firstalm.')
             + f'<div style="{GRID}">'
             + werkzeug('/content/heute/index.html', '🤔', 'Was machen wir heute?', 'Vier Fragen – passende Touren mit dem Wetter von heute.')
             + werkzeug('/content/panorama/index.html', '🏔️', 'Welcher Berg ist das?', 'Rundumblick von der Alm mit allen sichtbaren Gipfeln.')
             + werkzeug('/content/postkarte/index.html', '💌', 'Alm-Postkarte', 'Bild wählen, Gruß schreiben, per WhatsApp teilen.')
             + werkzeug('/content/entdecker/index.html', '🔎', 'Entdeckerpass für Kinder', 'Zwölf Dinge finden – mit Urkunde zum Ausdrucken.')
             + werkzeug('/content/werkzeuge/index.html', '🧰', 'Werkzeugkasten', 'Lawinenlage, Mondschein-Planer, Höhenmesser, ISS und mehr.')
             + '</div></section>')

teile.append(f'<section aria-labelledby="erste-hand" style="{W}">' + H2('erste-hand', '⭐ Aus erster Hand', 'Das hier kommt nicht aus dem Reiseführer.')
             + f'<div style="{GRID}">'
             + bildkarte('/restaurants.html', 'klosterhof-zur-post-spareribs.jpg', 'Spareribs mit Pommes auf der Terrasse des Klosterhofs zur Post in Bayrischzell', '🍽️ Meine Lieblingslokale im Tal',
                         'Vom Augustiner im Ratskeller über Döner mit echtem Kalbfleisch bis zum besten Käsekuchen – 27 Tipps mit Adresse.')
             + bildkarte('/content/kultur_geschichte/firstalm-geschichte.html', 'firstalmen.jpg', 'Obere und Untere Firstalm', '📜 Geschichte der Firstalm',
                         'Das alte Unterkunftshaus auf Ansichtskarten, der berühmte Skifasching und die Sanierung 2018.')
             + bildkarte('/content/ausruestung/index.html', 'wandern-brecherspitz.jpg', 'Wanderweg zur Brecherspitz', '🎒 Aus der Praxis an der Alm',
                         'Meine Ausrüstung für Sommer und Winter – und worauf es auf den Wegen hier wirklich ankommt.')
             + '</div></section>')

# 3) Touren-Teaser
teile.append(f'<section aria-labelledby="touren-teaser" style="{W}">' + H2('touren-teaser', '🧭 Touren mit Höhenprofil', '63 Tourenseiten mit Karte, Höhenprofil und GPX – hier ein paar Klassiker.')
             + f'<div style="{GRID}">'
             + tourkarte('/content/wandern/touren/w26.html', 'Wandern', 'Stümpfling &amp; Suttenstein', '3,4', '237', 'ca. 1:40 h')
             + tourkarte('/content/wandern/touren/w02.html', 'Wandern', 'Bodenschneid (1.669 m)', '3,4', '296', 'ca. 2:00 h')
             + tourkarte('/content/wandern/touren/w01.html', 'Wandern', 'Brecherspitz (1.683 m)', '3,6', '373', 'ca. 2:25 h')
             + tourkarte('/content/gravel/touren/f02.html', 'Gravel', 'Schliersee: Bahnhof &amp; Seeufer', '14,4', '61')
             + tourkarte('/content/gravel/touren/f14.html', 'Gravel', 'Bayrischzell &amp; Ursprungtal', '18,9', '78')
             + tourkarte('/content/gravel/touren/f04.html', 'Gravel', 'Tegernsee: Bahnhof &amp; Ostufer', '21,0', '396')
             + '</div><p style="margin:12px 0 0;"><a href="/content/wandern/index.html" style="font-weight:700;color:#14532d;">Alle 36 Wanderrouten →</a> &nbsp;·&nbsp; '
             '<a href="/gravel.html" style="font-weight:700;color:#1d4ed8;">Alle 71 Gravel-Touren →</a> &nbsp;·&nbsp; '
             '<a href="/content/gravel/tour-einreichen.html" style="font-weight:700;color:#c2410c;">Eigene Tour einreichen →</a></p>'
             '<p style="margin:8px 0 0;">🎡 <a href="/content/freizeit/index.html" style="font-weight:700;color:#14532d;">Freizeit &amp; Ausflüge</a> &nbsp;·&nbsp; 👨‍👩‍👧 <a href="/content/familie/index.html" style="font-weight:700;color:#14532d;">Mit Kindern unterwegs</a> &nbsp;·&nbsp; 🌧️ <a href="/content/schlechtwetter/index.html" style="font-weight:700;color:#14532d;">Schlechtwetter-Tipps</a></p></section>')

# 4) Neu auf der Seite
NEU = [('2.1.2027', '/content/winter/firstalm-rodelbahn.html#film', 'Rodelbahn Obere Firstalm: berechneter Film zum Mitfahren durch den Winterwald'),
       ('1.1.2027', '/', 'Neue Startseite mit 3D-Karte: letzter Bus, Weg zum Spitzingsattel und nachts der Stern über der Alm'),
       ('31.12.2026', '/content/tr/index.html', 'Türkisch und Englisch: Anreise, Rodelbahn, Sterne und Sicherheit als eigene Seiten'),
       ('31.12.2026', '/content/wandern/index.html', 'Tourenseiten lassen sich mit einem Tipp offline speichern'),
       ('31.12.2026', '/content/sternenhimmel/index.html#himmel-heute', 'Sterne heute Nacht: wann Mond, Planeten und helle Sterne wirklich über den Berg kommen, berechnet mit der Bergkante der Oberen Firstalm'),
       ('31.12.2026', '/wetter-webcams.html#niederschlag', 'Regenradar und Schneekarte: gemessener Regen der letzten 2 Stunden und Vorhersage für 48 Stunden zum Abspielen, ganz oben auf der Wetterseite'),
       ('29.12.2026', '/content/schliersee/index.html', 'Ein Tag am Schliersee: Wetter, Wasser und Sonne am Ufer, Karte mit Toiletten und Parkplätzen, Parkpreise, Rundweg, Hütten, Schiff, Bahn und Bus'),
       ('29.12.2026', '/content/tegernsee/index.html', 'Ein Tag am Tegernsee: Wetter, Wasser und Sonne am Ufer, Karte mit Toiletten und Parkplätzen, Parkpreise, Schiff, Wallbergbahn, Hütten, Bus und Bahn'),
       ('28.12.2026', '/content/schule/index.html', 'Für Schulen: vier Schätzfragen und vier fertige Unterrichtsstunden mit Messwerten vom Spitzingsee'),
       ('27.12.2026', '/content/winter/index.html#huetten-heute', 'Welche Hütte hat heute offen: Betriebsurlaub und geänderte Zeiten bis Anfang Januar sind jetzt eingetragen'),
       ('27.12.2026', '/content/klima/region.html', 'Was sich am Spitzingsee verändert hat: elf Auswertungen zu Schnee, Frost, Blühterminen, Bächen, Starkregen, Lawinen und Satelliten'),
       ('27.12.2026', '/content/obere-firstalm/index.html#anreise', 'Zur Oberen Firstalm: Anreise mit Bahn, Bus und Auto auf einen Blick'),
       ('27.12.2026', '/wetter-webcams.html#schnee', 'Schnee und Wetter: was gemessen und was gerechnet ist'),
       ('26.12.2026', '/', 'Neues Design und neue Startseite „Heute am Spitzingsee“: Warnungen, Wetter, Lawinenlage, Rodelbahn und letzter Bus auf einen Blick'),
       ('25.12.2026', '/content/winter/schneeschuh/index.html#guide', 'Schneeschuhwandern mit Guide: geführte Touren von Wildpfade rund um Schliersee, Spitzingsee und Tegernsee'),
       ('25.12.2026', '/content/obere-firstalm/index.html', 'Zur Oberen Firstalm wandern: fünf Wege hinauf, Öffnungszeiten und Speisekarte'),
       ('25.12.2026', '/content/winter/skitouren/index.html#aktuell', 'Skitouren am Spitzingsee: aktuelle Verhältnisse mit Lawinenstufe, Schneehöhe und Wind auf einen Blick'),
       ('25.12.2026', '/content/heimweg/index.html', 'So kommst du abends heim: letzter Bus ab Spitzingsattel und Taxi-Nummern zum Antippen'),
       ('25.12.2026', '/content/methodik/index.html#guete', 'Wie gut ist die Wettervorhersage? Laufende Auswertung, Stationsblätter und Erklärung aller Datenspalten'),
       ('25.12.2026', '/content/status/index.html', 'Datenstatus: Sind die Messwerte und Vorhersagen gerade aktuell?'),
       ('24.12.2026', '/content/sternenhimmel/index.html#ausblick', 'Sternatlas für die Obere Firstalm: 53 Sternbilder und über 800 Sterne mit Helligkeit und Entfernung, dazu ein Handy-Modus'),
       ('24.12.2026', '/content/wandern/index.html#tagesuhr', 'Wandern und Gravel: Welche Tageszeit ist im Sommer am besten? Regen und Gewitter nach Uhrzeit'),
       ('24.12.2026', '/content/daten/index.html', 'Daten-Kompendium: Regenuhr, Gewitteruhr, klarste Sternenabende, schneefreie Wege und 70 freie Datenquellen für die Berge'),
       ('24.12.2026', '/content/wandern/touren/w35.html', 'Neue Wandertour: von der Oberen Firstalm über die Freudenreichalm hinunter nach Rottach-Egern – eine Lieblingswanderung für den Sommer'),
       ('23.12.2026', '/content/methodik/index.html', 'So wird gemessen und gerechnet: Methoden, Fehlerbuch, fünf feste Fragen für den Winter und alle Messreihen zum Herunterladen'),
       ('23.12.2026', '/wetter-webcams.html#spanne', 'Neuschnee mit Spanne: 20 Vorhersagen nebeneinander zeigen, wie sicher die Prognose ist'),
       ('23.12.2026', '/wetter-webcams.html#jetzt', 'Jetzt an der Alm: Regenradar für die nächsten 2 Stunden, amtliche Warnungen und Saharastaub'),
       ('23.12.2026', '/content/winter/schneekarte.html#schneegrenze', 'Schneegrenze vom Satelliten: wie weit der Schnee rund um die Firstalm hinunterreicht – mit früheren Wintern'),
       ('23.12.2026', '/content/limnologie/index.html#seetemp', 'Wie warm sind Schliersee und Spitzingsee? Wassertemperatur vom Satelliten'),
       ('23.12.2026', '/content/sternenhimmel/index.html#ueberfluege', 'Helle Satelliten und Starlink-Ketten: wann sie heute Nacht über die Alm ziehen'),
       ('23.12.2026', '/wetter-webcams.html#live', 'Eigene Wettervorhersage: Die Vorhersage rechnet jetzt direkt mit den Modelldaten des Deutschen Wetterdienstes – mit einem Rechenpunkt 100 m neben der Alm'),
       ('23.12.2026', '/wetter-webcams.html#webcams', 'Mehr Farbe: jede Rubrik hat ihre eigene Farbe – Wetter blau, Lawinen und Sicherheit orange-rot, Winter eisblau, Nacht indigo'),
       ('23.12.2026', '/content/winter/index.html#alm-notiz', 'An der Alm beobachtet: Mondnacht mit Nebel über dem Spitzingsee und Blick zum Sonnwendjoch (22.12.)'),
       ('22.12.2026', '/#highlights', 'Startseite: „Handy hochhalten“ – Sternkarte und Rundumblick ganz oben, mit eigenen Fotos von der Alm'),
       ('22.12.2026', '/content/gravel/touren/f09.html#flug3d', 'Touren in 3D (Gravel, Wandern, MTB, Nordic Walking, Klettern, Rodeln): Strecke über dem echten Gelände, blau bergauf, orange bergab – mit Tourenflug'),
       ('22.12.2026', '/content/limnologie/index.html#eis', 'Eis auf dem Spitzingsee vom Satelliten: wann der See in den letzten neun Wintern zugefroren war – mit aktuellem Stand'),
       ('22.12.2026', '/content/satellit/index.html', 'Satellit live: Wolken, Nebel und Blitze über den Alpen alle 10 Minuten – plus Übersicht aller genutzten Satelliten'),
       ('22.12.2026', '/content/sternenhimmel/index.html#ueberfluege', 'Sternenhimmel: ISS-Überflüge über der Oberen Firstalm für die nächsten 5 Tage'),
       ('22.12.2026', '/content/sternenhimmel/index.html#satellit', 'Lichtverschmutzung vom Satelliten: NASA-Nachtlicht 2012 bis 2025 für Alm, Schliersee, Miesbach und München'),
       ('22.12.2026', '/suche.html', 'Neue Navigation „🧭 Wohin?“ auf jeder Seite: Suche über alle Abschnitte, Vorschläge passend zu Tageszeit und Jahreszeit'),
       ('21.12.2026', '/content/natur/index.html#waldkrank', 'Wald von oben: Sommer-Grünwert von vier Waldgebieten 2018 bis 2026 aus Sentinel-2'),
       ('21.12.2026', '/content/winter/schneekarte.html', 'Schneekarte vom Satelliten: Schnee rund um den Spitzingsee, Tag für Tag und im Vergleich bis 2003'),
       ('21.12.2026', '/content/kultur_geschichte/firstalm-geschichte.html', 'Geschichte der Oberen Firstalm überarbeitet: Postkarten, Fasching, Lifte – und ein Foto von 1941'),
       ('20.12.2026', '/content/klima/index.html', 'Klima am Spitzing: alle Messreihen auf einer Seite – neu mit 48 Jahren Wendelstein-Gipfel und Niederschlag im Stationsvergleich'),
       ('20.12.2026', '/wetter-webcams.html#gemessen', 'Wetter: Inversion jetzt gemessen – Spitzingsee gegen Brecherspitz, stündlich'),
       ('20.12.2026', '/content/winter/wissen.html', 'Winter-Wissen: Spuren, Fotolicht, Schneelast, Akku und Winter-Labor auf eigener Seite'),
       ('19.12.2026', '/content/heute/index.html', 'Neu für unterwegs: Was machen wir heute?, Welcher Berg ist das?, Alm-Postkarte und Entdeckerpass für Kinder'),
       ('19.12.2026', '/content/skigebiete/index.html#umgebung', 'Skigebiete in der Umgebung: Wendelstein, Kreuth, Hocheck Oberaudorf und Christlum ergänzt'),
       ('19.12.2026', '/content/winter/rodeln-familie.html#wildkogel', 'Rodeln: Wildkogel selbst gefahren – Eindruck, Preise 2026/27, Anfahrt von der Firstalm, eigenes Foto'),
       ('17.12.2026', '/content/kultur_geschichte/index.html#vorzeit', 'Geschichte: Von der Steinzeit bis zur ersten Landkarte – Kupfer, Kelten, Römer, Handschriften, Apians Karte von 1568'),
       ('17.12.2026', '/content/natur/index.html#waldkrank', 'Natur: „Der Wald ist krank“ – Waldsterben damals, Borkenkäfer und Verbiss heute, mit amtlichen Zahlen'),
       ('14.12.2026', '/content/klima/index.html', 'Wetter: 20 Winter Schnee am Spitzingsee, Schliersee-Temperatur und Nebelmeer – ausgewertet aus Messreihen'),
       ('14.12.2026', '/', 'Startseite: Schalter Winter / Sommer / Nacht'),
       ('12.12.2026', '/wetter-webcams.html#gemessen', 'Wetter & Webcams: Messwerte vom Brecherspitz und Spitzingsee vor der Prognose'),
       ('11.12.2026', '/content/winter/index.html#k-erleben', 'Winter: Spuren im Schnee bestimmen, Fotolicht, Wildtier-Ruhezeiten, Winterabend an der Firstalm planen'),
       ('11.12.2026', '/content/winter/index.html#wetter-plus', 'Winter: Föhn-Check, Tauwetter-Warnung'),
       ('11.12.2026', '/content/winter/index.html#k-sicher', 'Winter: Kälte-Notfallkarte zum Drucken, Hangneigung und Schneedecke zum Anschauen'),
       ('11.12.2026', '/content/winter/index.html#heute', 'Winter-Guide: Heute am Spitzing – Messwerte Brecherspitz, Ampel, Schneefallgrenze, Neuschnee, Inversions-Check'),
       ('11.12.2026', '/content/winter/index.html#rechner', 'Winter-Rechner: Kälte, Aufstieg, Umkehrzeit, Packliste, welche Hütte heute offen hat'),
       ('11.12.2026', '/content/winter/index.html#labor', 'Winter-Labor: Schneekristall, 28 Rodelbahnen im Vergleich'),
       ('11.12.2026', '/content/winter/wildschutzgebiete.html#karte', 'Karte der amtlichen Schutzgebiete am Spitzingsee'),
       ('10.12.2026', '/content/sternenhimmel/index.html', 'Sternenhimmel neu gegliedert: 7 Kapitel, die Nacht Stunde für Stunde, heute/morgen/übermorgen im Vergleich, Satellitendaten, gutes Außenlicht, Projektstand'),
       ('10.12.2026', '/content/winter/firstalm-rodelbahn.html#abend', 'Winterabend an der Oberen Firstalm planen – mit Menü-Tipp'),
       ('10.12.2026', '/suche.html', 'Suche über alle Seiten'),
       ('10.12.2026', '/gravel.html#werkzeuge', 'Gravel: Tour-Finder, Wetter-Ampel, Karte aller Touren und Fahrzeit bis Sonnenuntergang'),
       ('10.12.2026', '/content/mtb/index.html#werkzeuge', 'MTB: 31 Touren mit Finder, Ampel und Karte'),
       ('10.12.2026', '/content/wandern/index.html#werkzeuge', 'Wandern: Tour-Finder, Gehzeit-Rechner, Gewitter-Check, alle GPX als ZIP'),
       ('10.12.2026', '/wetter-webcams.html#gemessen', 'Bergwetter-Check: über dem Nebel? Wind am Gipfel? Dazu Neuschnee für 7 Tage'),
       ('10.12.2026', '/content/winter/firstalm-rodelbahn.html#rodelwetter', 'Rodelwetter für den Abend, mit Mondlicht'),
       ('10.12.2026', '/content/sicherheit/index.html#notfall-karte', 'Notfall-Kärtchen zum Ausdrucken'),
       ('10.12.2026', '/bildnachweis.html', 'Bildnachweis: alle Fotos mit Quelle und Lizenz'),
       ('9.12.2026', '/content/sternenhimmel/index.html', 'Sternenhimmel: Sternkarte mit Handy-Modus, Meteor-Kalender, Mondphasen, Kamera-Rechner und eigene Nachtfotos')]
# Mini-Bilder für „Neu auf der Seite“ (23.12.2026, Fatihs Wunsch); ohne eigenes Bild ein Symbol
NEU_BILD = {'/content/schliersee/index.html': 'Schliersbergalmausblickschliersee-400.webp', '/content/tegernsee/index.html': 'tegernsee-see-400.webp', '/#highlights': 'sonnwendjoch-firstalm-2026-12-900.webp', '/content/gravel/touren/f09.html#flug3d': 'neu-3d-flug-f09.webp',
            '/content/winter/index.html#alm-notiz': 'alm-notiz-2026-12-22-sterne-400.webp', '/content/sternenhimmel/index.html': 'sternennacht-firstalm-2026-12-22-900.webp'}
NEU_SYM = [('türkisch', '🌍'), ('offline', '📥'), ('farbe', '🎨'), ('lawin', '⚠️'), ('notfall', '🆘'), ('satellit', '🛰️'), ('iss', '🛰️'), ('stern', '🌌'), ('nacht', '🌙'), ('mond', '🌙'),
           ('rodel', '🛷'), ('schnee', '❄️'), ('winter', '❄️'), ('eis', '🧊'), ('wetter', '⛅'), ('gewitter', '⛈️'), ('gravel', '🚴'), ('mtb', '🚵'),
           ('wander', '🥾'), ('tour', '🥾'), ('hütte', '🏠'), ('kind', '🧒'), ('familie', '🧒'), ('wald', '🌲'), ('see', '🌊'), ('natur', '🌿'),
           ('foto', '📸'), ('bild', '📸'), ('karte', '🗺️'), ('geschichte', '📜'), ('licht', '💡'), ('suche', '🔎'), ('kompass', '🧭')]
def _neu_li(d, u, t):
    import re as _re
    b = NEU_BILD.get(u)
    if b:
        mini = f'<img src="/images/{b}" alt="" loading="lazy" style="width:56px;height:56px;object-fit:cover;border-radius:10px;flex:none;">'
    else:
        tl = t.lower()
        sym = next((e for w, e in NEU_SYM if (_re.search(r'\beis', tl) if w == 'eis' else w in tl)), '🆕')  # „Parkpreise“ ist kein Eis
        mini = f'<span aria-hidden="true" style="width:56px;height:56px;border-radius:10px;flex:none;background:#e8f5e9;display:flex;align-items:center;justify-content:center;font-size:1.6rem;">{sym}</span>'
    return (f'<li style="padding:9px 12px;border-top:1px solid #f1f5f9;display:flex;gap:12px;align-items:center;">{mini}<div style="min-width:0;">'
            f'<span style="display:block;color:#6b7280;font-size:.8rem;">{d}</span>'
            f'<a href="{u}" style="color:#14532d;font-weight:600;">{t.replace("&", "&amp;")}</a></div></li>')
NEU_QUELLE = '<p style="margin:6px 2px 0;font-size:.72rem;color:#64748b;">Vorschaubild 3D: Gelände Mapterhorn (Bayerische Vermessungsverwaltung, CC BY 4.0), Strecke © OpenStreetMap-Mitwirkende. Fotos: Fatih Özhan.</p>'
teile.append(f'<section aria-labelledby="neu" style="{W}">' + H2('neu', '🆕 Neu auf der Seite')
             + '<ul style="list-style:none;padding:0;margin:0;background:#fff;border:1px solid #e5e7eb;border-radius:12px;">'
             + ''.join(_neu_li(d, u, t) for d, u, t in NEU[:8])
             + '</ul>' + NEU_QUELLE + '<p style="margin:10px 0 0;"><a href="/neuigkeiten.html" style="color:#14532d;font-weight:700;">Alle Neuigkeiten →</a></p></section>')

# Volle Liste auf eigener Seite (19.12.2026, von Fatih freigegeben: Startseite zeigt nur die 8 neuesten)
def _neuigkeiten_seite():
    from kern import seite as _seite
    _alt = open('neuigkeiten.html', encoding='utf-8').read()
    _ul = ('<ul style="list-style:none;padding:0;margin:0;background:#fff;border:1px solid #e5e7eb;border-radius:12px;">'
           + ''.join(_neu_li(d, u, t) for d, u, t in NEU) + '</ul>' + NEU_QUELLE)
    _seite('neuigkeiten.html', 'Neu auf alpenexperte.de', '🆕 Neu auf der Seite',
           'Alle neuen und überarbeiteten Seiten der letzten Wochen, das Neueste oben.', '',
           [('liste', '🆕 Liste')], '<section id="liste">' + _ul + '</section>',
           'Alle Neuigkeiten auf alpenexperte.de: neue Seiten, Werkzeuge und Überarbeitungen rund um Spitzingsee, Schliersee und Tegernsee.',
           'Neuigkeiten', 'Zurück zur <a href="/">Startseite</a>')
    # Kopfdaten (SEO, Vorschaubild, Datum) der bestehenden Seite behalten, nur die Liste tauschen
    if _alt.count('<section id="liste">') == 1:
        _i = _alt.index('<section id="liste">'); _j = _alt.index('</section>', _i) + len('</section>')
        open('neuigkeiten.html', 'w', encoding='utf-8').write(_alt[:_i] + '<section id="liste">' + _ul + '</section>' + _alt[_j:])


# HERO mit Schalter Winter/Sommer/Nacht (14.12.2026, von Fatih freigegeben)
MODI = [
    ('winter', 'Winter', '<img class="modus-bild" data-m="winter" src="/images/hero-winter-sonnwendjoch.webp" srcset="/images/hero-winter-sonnwendjoch-400.webp 400w, /images/hero-winter-sonnwendjoch-800.webp 800w, /images/hero-winter-sonnwendjoch.webp 1600w" sizes="(max-width: 820px) 100vw, 1000px" style="object-position:38% 40%" alt="Blick von der Oberen Firstalm zum verschneiten Hinteren Sonnwendjoch, darunter Nebel über dem Spitzingsee (Foto: Fatih Özhan, 22.12.2026)">',
     '❄️ Winter am Spitzing', 'Rodeln, Schneeschuh und Skitouren ab der Oberen Firstalm – mit Messwerten vom Berg.', [('/content/winter/index.html', 'Winter-Guide', 'primary'), ('/wetter-webcams.html', 'Schnee &amp; Wetter', 'secondary')]),
    ('sommer', 'Sommer', '<img class="modus-bild" data-m="sommer" loading="lazy" src="/images/spitzingsee-luft-cc.webp" srcset="/images/spitzingsee-luft-cc-400.webp 400w, /images/spitzingsee-luft-cc-800.webp 800w, /images/spitzingsee-luft-cc.webp 1400w" sizes="(max-width: 820px) 100vw, 1000px" alt="Der Spitzingsee aus der Luft">',
     '🥾 Sommer am Spitzing', 'Wandern, Gravel und Hütten – alle Touren ab der Oberen Firstalm, mit Karte.', [('/content/wandern/index.html', 'Wanderrouten', 'primary'), ('/gravel.html', 'Gravel-Touren', 'secondary')]),
    ('nacht', 'Nacht', '<img class="modus-bild" data-m="nacht" loading="lazy" src="/images/sternenhimmel-eigen-2026-12-13-2.webp" srcset="/images/sternenhimmel-eigen-2026-12-13-2-400.webp 400w, /images/sternenhimmel-eigen-2026-12-13-2.webp 738w" sizes="(max-width: 820px) 100vw, 1000px" alt="Sternenhimmel über der Oberen Firstalm, eigene Aufnahme">',
     '🌌 Nacht am Spitzing', 'Sternenhimmel über der Oberen Firstalm – was heute zu sehen ist, und warum Dunkelheit schützenswert ist.', [('/content/sternenhimmel/index.html#heute', 'Heute am Himmel', 'primary'), ('/content/sternenhimmel/index.html#unsere-naechte', 'Nächte an der Alm', 'secondary')]),
]
HERO_CSS = ('<style>.modus-schalter{display:none;gap:4px;background:rgba(15,23,42,.45);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);border-radius:999px;padding:4px;margin:0 0 14px}'
            '.modus-an .modus-schalter{display:inline-flex}'
            '.modus-schalter button{border:0;background:transparent;color:#fff;font:600 .95rem var(--font-body,system-ui),sans-serif;padding:8px 16px;border-radius:999px;cursor:pointer;min-height:40px}'
            '.modus-schalter button[aria-pressed="true"]{background:#fff;color:#0f2942}.modus-schalter button:focus-visible{outline:2px solid #fff;outline-offset:2px}'
            '.hero-img-wrap .modus-bild~.modus-bild{display:none}.modus-text~.modus-text{display:none}'
            '.modus-an .hero-img-wrap .modus-bild,.modus-an .modus-text,.modus-an .modus-block{display:none}'
            '.modus-an .hero-img-wrap .modus-bild.an,.modus-an .modus-text.an,.modus-an .modus-block.an{display:block}</style>')
HERO_JS = ("<script>(function(){document.documentElement.classList.add('modus-an');var m=new Date().getMonth()+1,s=(m==12||m<=3)?'winter':'sommer';"
           "function setz(k){s=k;document.querySelectorAll('[data-m]').forEach(function(e){e.classList.toggle('an',e.getAttribute('data-m')===k)});"
           "document.querySelectorAll('.modus-schalter button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-modus')===k?'true':'false')})}"
           "document.querySelectorAll('.modus-schalter button').forEach(function(b){b.addEventListener('click',function(){setz(b.getAttribute('data-modus'))})});"
           "setz(s);document.addEventListener('DOMContentLoaded',function(){setz(s)});})();</script>")
HERO = ('<section class="hero" aria-label="Alpen-Panorama">' + HERO_CSS + '<div class="hero-img-wrap">' + ''.join(m[2] for m in MODI) + '</div>'
        '<div class="hero-overlay"><div class="container"><div class="modus-schalter" role="group" aria-label="Jahreszeit wählen">'
        + ''.join(f'<button type="button" data-modus="{m[0]}" aria-pressed="false">{m[1]}</button>' for m in MODI) + '</div>'
        + '<h1 class="hero-title">alpenexperte.de</h1>'
        + ''.join(f'<div class="modus-text" data-m="{k}"><span class="hero-badge">{b}</span><p class="hero-subtitle">{t}</p><div class="hero-ctas">'
                  + ''.join(f'<a href="{u}" class="btn btn--{c}">{x}</a>' for u, x, c in ctas) + '</div></div>' for k, n, img, b, t, ctas in MODI)
        + '</div></div>' + HERO_JS + '</section>')

# Highlights ganz oben (22.12.2026, Fatihs Wunsch): die beiden Handy-Werkzeuge mit eigenen Fotos; QR-Code nur am Computer
def _qr_svg(url):
    import qrcode
    q = qrcode.QRCode(border=2, box_size=1); q.add_data(url); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = ''.join(f'M{x},{y}h1v1h-1z' for y, r in enumerate(m) for x, v in enumerate(r) if v)
    return f'<svg viewBox="0 0 {n} {n}" width="96" height="96" shape-rendering="crispEdges" aria-hidden="true"><rect width="{n}" height="{n}" fill="#fff"/><path d="{d}" fill="#0f172a"/></svg>'

def _highlight(href, img, w, h, alt, marke, titel, text, knopf, foto):
    return (f'<a href="{href}" class="hl-karte">'
            f'<div style="position:relative;"><img src="/images/{img}" alt="{alt}" width="{w}" height="{h}" loading="eager" style="display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;">'
            f'<span style="position:absolute;left:10px;top:10px;background:#fde047;color:#0f172a;font-size:.78rem;font-weight:800;padding:4px 10px;border-radius:999px;">{marke}</span>'
            f'<span class="hl-qr" style="position:absolute;right:10px;bottom:10px;background:#fff;border-radius:8px;padding:4px;">{_qr_svg("https://alpenexperte.de" + href)}</span></div>'
            f'<div style="padding:12px 14px 14px;"><strong style="display:block;font-size:1.2rem;color:#0f172a;line-height:1.25;">{titel}</strong>'
            f'<p style="margin:6px 0 10px;font-size:.95rem;line-height:1.45;color:#334155;">{text}</p>'
            f'<span style="display:inline-block;background:#14532d;color:#fff;font-weight:800;border-radius:10px;padding:10px 16px;">{knopf}</span>'
            f'<p style="margin:8px 0 0;font-size:.75rem;color:#64748b;">{foto}</p></div></a>')

HIGHLIGHTS = ('<section id="highlights" aria-labelledby="hl-titel" style="max-width:1100px;margin:22px auto 8px;padding:0 16px;">'
    '<style>.hl-grid{display:grid;grid-template-columns:1fr;gap:14px}@media(min-width:760px){.hl-grid{grid-template-columns:1fr 1fr}}'
    '.hl-karte{display:block;background:#fff;border:1px solid #cbd5e1;border-radius:16px;overflow:hidden;text-decoration:none;box-shadow:0 4px 14px rgba(15,23,42,.08)}'
    '.hl-qr{display:none}@media(min-width:900px) and (hover:hover){.hl-qr{display:block}}</style>'
    '<h2 id="hl-titel" style="margin:0 0 4px;color:#14532d;font-size:1.5rem;">📱 Handy hochhalten</h2>'
    '<p style="margin:0 0 12px;color:#334155;">Zwei Werkzeuge, gerechnet für genau diesen Standort an der Oberen Firstalm – ohne App, ohne Anmeldung.</p>'
    '<div class="hl-grid">'
    + _highlight('/content/sternenhimmel/index.html#ausblick', 'sternennacht-firstalm-2026-12-22-900.webp', 900, 675,
                 'Verschneite Fichten an der Oberen Firstalm unter dem Sternenhimmel in einer Mondnacht', 'Sterne',
                 '🔭 Welcher Stern ist das?', 'Halte das Handy zum Himmel: Die Karte zeigt, wohin du zeigst, und nennt Stern, Planet oder Mond im Fadenkreuz.',
                 'Sternkarte öffnen →', 'Foto: Fatih Özhan, Obere Firstalm, 22.12.2026')
    + _highlight('/content/panorama/index.html#blick', 'sonnwendjoch-firstalm-2026-12-900.webp', 900, 507,
                 'Blick von der Oberen Firstalm zum verschneiten Hinteren Sonnwendjoch, darunter Nebel', 'Berge',
                 '🏔️ Welcher Berg ist das?', 'Halte das Handy auf einen Gipfel: Der Rundumblick von der Alm nennt seinen Namen, die Höhe und wie weit er weg ist.',
                 'Rundumblick öffnen →', 'Foto: Fatih Özhan, Blick zum Hinteren Sonnwendjoch, 22.12.2026')
    + '</div><p class="hl-qr" style="margin:10px 2px 0;font-size:.85rem;color:#475569;">Am Computer? Code mit dem Handy scannen – Kompass und Lagesensor hat nur das Handy.</p></section>')

# „Du bist hier …“ nach Besuchergruppen (22.12.2026, Fatihs Wunsch; Hund folgt später)
GRUPPEN = [
    ('👨‍👩‍👧', 'Mit Kindern', 'rodelpiste.webp', 'Rodelbahn im Schnee', '', [
        ('🛷 Rodeln mit Familie', '/content/winter/rodeln-familie.html'), ('🔍 Entdeckerpass', '/content/entdecker/index.html'),
        ('🐾 Spuren im Schnee', '/content/winter/wissen.html#spuren'), ('⭐ Sternenjagd', '/content/sternenhimmel/sternenjagd.html'),
        ('💌 Alm-Postkarte', '/content/postkarte/index.html'), ('👨‍👩‍👧 Familien-Seite', '/content/familie/index.html')]),
    ('🥾', 'Wandern &amp; Rad', 'wandern-brecherspitz.webp', 'Blick von oben auf den Spitzingsee im Sommer', '', [
        ('📍 Wohin heute?', '/content/heute/index.html'), ('🥾 Wanderrouten', '/content/wandern/index.html'),
        ('🚴 Gravel', '/gravel.html'), ('🚵 MTB', '/content/mtb/index.html'),
        ('🏔️ Touren in 3D', '/content/gravel/touren/f09.html#flug3d'), ('⛈️ Gewitter-Check', '/content/wandern/index.html#gewitter-check')]),
    ('🌌', 'Über Nacht an der Alm', 'mondnacht-baenke-2026-12-22-900.webp', 'Verschneite Bänke und Fichten in einer Mondnacht, dahinter Berge', 'Foto: Fatih Özhan, Mondnacht 22.12.2026', [
        ('🔭 Heute am Himmel', '/content/sternenhimmel/index.html#heute'), ('🧭 Welcher Stern ist das?', '/content/sternenhimmel/index.html#ausblick'),
        ('🏔️ Welcher Berg ist das?', '/content/panorama/index.html#blick'), ('🌅 Sonne &amp; Licht', '/content/sternenhimmel/sonne-licht.html'),
        ('🛰️ ISS über der Alm', '/content/werkzeuge/index.html#wz-iss'), ('🛏 Übernachten', '/content/uebernachten/index.html')]),
]
def _gruppe(sym, titel, img, alt, foto, links):
    chips = ''.join(f'<a href="{u}" class="gr-chip">{t}</a>' for t, u in links)
    return (f'<div class="gr-karte"><img src="/images/{img}" alt="{alt}" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;object-fit:cover;">'
            f'<div style="padding:12px 14px 14px;"><strong style="display:block;font-size:1.15rem;color:#0f172a;">{sym} {titel}</strong>'
            f'<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;">{chips}</div>'
            + (f'<p style="margin:8px 0 0;font-size:.72rem;color:#64748b;">{foto}</p>' if foto else '') + '</div></div>')
GRUPPEN_HTML = ('<section id="du-bist" aria-labelledby="gr-titel" style="max-width:1100px;margin:22px auto 8px;padding:0 16px;">'
    '<style>.gr-grid{display:grid;grid-template-columns:1fr;gap:14px}@media(min-width:760px){.gr-grid{grid-template-columns:repeat(3,1fr)}}'
    '.gr-karte{background:#fff;border:1px solid #cbd5e1;border-radius:16px;overflow:hidden;box-shadow:0 4px 14px rgba(15,23,42,.06)}'
    '.gr-chip{display:inline-flex;align-items:center;min-height:40px;box-sizing:border-box;background:#e8f5e9;color:#14532d;border:1px solid #a5d6a7;border-radius:999px;padding:7px 12px;text-decoration:none;font-weight:700;font-size:.88rem}</style>'
    '<h2 id="gr-titel" style="margin:0 0 4px;color:#14532d;font-size:1.5rem;">🧭 Du bist hier …</h2>'
    '<p style="margin:0 0 12px;color:#334155;">Such dir aus, wer du heute bist – darunter das Passende.</p>'
    '<div class="gr-grid">' + ''.join(_gruppe(*g) for g in GRUPPEN) + '</div></section>')

BLOCK = '<!--HOME-START-->\n' + '\n'.join(teile) + '\n<!--HOME-END-->'

s = open(P, encoding='utf-8').read()
s = re.sub(r'\n?<!--HOME-START-->.*?<!--HOME-END-->', '', s, flags=re.S)
i = s.index('<section id="heute"')
j = s.index('</section>', i) + len('</section>')
s = s[:j] + '\n' + BLOCK + s[j:]
a = s.index('<section class="hero"'); b = s.index('<!-- ===== TOUREN-FINDER', a)
# Gruß (Weihnachten, Neujahr …) aus routing/gruss.html: bleibt beim Bauen erhalten und fällt nach dem Tag „BIS JJJJ-MM-TT“ von selbst weg
def _gruss():
    import datetime, os
    g = open('routing/gruss.html', encoding='utf-8').read() if os.path.exists('routing/gruss.html') else ''
    m = re.match(r'<!-- BIS (\d{4}-\d{2}-\d{2})[^>]*-->\n', g)
    return g[m.end():].strip() + '\n' if m and datetime.date.today().isoformat() <= m[1] else ''
s = s[:a] + HERO + '\n' + _gruss() + HIGHLIGHTS + '\n' + GRUPPEN_HTML + '\n\n    ' + s[b:]
# Newsletter-Platzhalter entfernen (leeres Versprechen)
s = re.sub(r'<section class="newsletter section" aria-labelledby="newsletter-title">.*?</section>\s*', '', s, flags=re.S)
open(P, 'w', encoding='utf-8').write(s)
print('home ok')
_neuigkeiten_seite()
import webp_inject; webp_inject.main()


# News-Ticker automatisch aus "Neu auf der Seite" (main.js blendet Meldungen älter als 14 Tage aus)
import html as _h
_li=''.join(f'<li class="news-ticker-item news-info"><span class="news-badge" aria-hidden="true">🆕</span><span class="news-text"><a href="{u}">{_h.escape(t)}</a></span><span class="news-date">{d}</span></li>' for d,u,t in NEU[:8])
open('_news_ticker.html','w',encoding='utf-8').write('<!-- automatisch erzeugt von routing/home_build.py aus NEU – nicht von Hand bearbeiten -->\n<div id="news-ticker" class="news-ticker" aria-label="Neu auf der Seite"><div class="news-ticker-header"><span class="news-ticker-icon" aria-hidden="true">🆕</span><h3 class="news-ticker-title">Neu auf der Seite</h3></div><ul class="news-ticker-list">'+_li+'</ul></div>\n')
