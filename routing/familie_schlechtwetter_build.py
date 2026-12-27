#!/usr/bin/env python3
"""Neue Seiten: Mit Kindern (content/familie/) und Schlechtwetter-Tipps (content/schlechtwetter/). Nur belegte Angaben."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL


def TAB(kopf, zeilen):
    """Karten statt Tabelle – lesbar auf dem Handy."""
    return ('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:8px 0 14px;">'
            + ''.join('<div style="background:#fff;border:1px solid #d1e7d6;border-left:5px solid #2e7d32;border-radius:10px;padding:11px 13px;line-height:1.5;">'
                      f'<div style="font-size:1.02rem;margin-bottom:4px;">{z[0]}</div>'
                      + ''.join(f'<div style="font-size:.9rem;color:#1f2933;margin-top:3px;"><span style="color:#4b5563;font-size:.8rem;font-weight:700;">{k}</span><br>{v}</div>' for k, v in zip(kopf[1:], z[1:]))
                      + '</div>' for z in zeilen) + '</div>')

# ---------- Mit Kindern ----------
q = Q('Stand: 27. Dezember 2026.')
SEE = ('Alpenregion Tegernsee Schliersee – barrierefreier Weg um den Spitzingsee: 2,8 km, 18 Hm, für Kinderwagen geeignet', 'https://web.destination.one/en/tour/accessible-hiking-trail-around-spitzingsee')
SEE2 = ('Bayern Tourismus, Reisen für Alle – Breite, Steigung und Belag des Wegs um den Spitzingsee', 'https://erlebe.bayern/urlaub-fuer-alle/wanderweg-um-den-spitzingsee')
MSW = ('Markt Schliersee – Wandern: Obere Firstalm auch mit dem Kinderwagen, Schliersbergalm', 'https://www.schliersee.de/sommer/schliersee-erleben/wandern-und-berge/')
EIG = ('Eigene Messung vom 27.12.2026 mit BRouter, Karten von OpenStreetMap', 'https://www.openstreetmap.org/copyright')
ALH = ('Alpenverein München & Oberland – Albert-Link-Hütte', 'https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/albert-link-huette')
KLH = ('Alpenregion Tegernsee Schliersee – Berggasthof Klausenhütte', 'https://www.tegernsee-schliersee.de/a-berggasthof-klausenhuette')
SV_SP = ('Servus Schliersee – Spitzingsee-Rundweg', 'https://servus-schliersee.de/en/hiking/spitzingsee-loop-trail/')
MT = ('muenchen.travel – Schliersee', 'https://www.muenchen.travel/pois/berge-seen/schliersee')
GS = ('Markt Schliersee – Spielplätze, Erlebnispfad, Schliersbergalm', 'https://www.schliersee.de/sommer/schliersee-erleben/erlebenswert/')
TTS_SB = ('Alpenregion Tegernsee Schliersee – Schliersbergalm: Seilbahn, Sommerrodelbahn, Golf, Pool', 'https://www.tegernsee-schliersee.de/a-schliersbergalm1')
SV_SB = ('Servus Schliersee – Schliersbergalm', 'https://servus-schliersee.de/?p=6742')
BAHN = ('bahn.de – Obere Firstalm am Spitzingsee', 'https://www.bahn.de/angebot/urlaub/bahnreisen/summerrail/obere-firstalm-am-spitzingsee')
BO = ('bergtour-online – Kinderwagen-Wanderungen Spitzingsee', 'https://www.bergtour-online.de/beschreibungen/wanderungen-spitzingsee/mit-kinderwagen/')
ADAC = ('ADAC Maps – Schliersee', 'https://maps.adac.de/ort/schliersee-1')
SV_WM = ('Servus Schliersee – Markus Wasmeier Freilichtmuseum', 'https://servus-schliersee.de/en/sightseeing/markus-wasmeier-open-air-museum/')

b = []
b.append(BOX('Mit kleinen Kindern sind der <b>Spitzingsee-Rundweg</b> (rund 3 km, eben) und der <b>Schliersee-Rundweg</b> (rund 7 km) die sicheren Klassiker – beide gehen mit dem Kinderwagen. '
             'Für ein Ausflugsziel mit Spielplatz, Rodelbahn und Bergbahn ist die <b>Schliersbergalm</b> kaum zu schlagen.'))
b.append(H2('kinderwagen', '👶 Mit dem Kinderwagen'))
b.append(TAB(['Weg', 'Länge / Höhe', 'Gut zu wissen'], [
    ('<b>Spitzingsee-Rundweg</b>', 'rund 3 km, 18 Hm' + q(*SEE), 'kinderwagentauglich und ohne Stufen, Einkehr am Weg' + q(*SEE) + '. Am Westufer stellenweise nur 1,40 m breit, einzelne kurze Stücke bis 23 % steil' + q(*SEE2) + '; im Winter ist der Weg am Ostufer meist gut geräumt, am West- und Nordufer gewalzt' + q(*SV_SP)),
    ('<b>Spitzingsee &amp; Albert-Link-Hütte</b>', 'rund 5 km, 60 Hm' + q(*EIG), 'erst der Uferweg, dann auf Asphalt weiter zur Hütte mit großem Spielplatz' + q(*ALH) + '. Am Südufer liegt die Klausenhütte, im Winter am Wochenende und in den bayerischen Ferien ab 11:30 Uhr offen' + q(*KLH)),
    ('<b>Schliersee-Rundweg mit Baumerlebnispfad</b>', 'rund 7,3 km, ca. 2 Std.' + q(*MT), 'hoher Asphaltanteil, ganzjährig gut begehbar' + q(*MT) + '; dazu ein Erlebnispfad' + q(*GS)),
    ('<b>Bahnhof Schliersee → Schliersbergalm</b>', '2,2 km, 270 Hm' + q(*EIG), 'befestigt, erst Asphalt, dann Schotter und Rasengitter, aber im Schnitt gut 12 % steil – mit dem Kinderwagen anstrengend' + q(*EIG) + '. Bequemer geht es mit der Seilbahn' + q(*TTS_SB)),
]))
b.append(H2('ausflugsziele', '🎠 Ausflugsziele mit Programm'))
b.append(UL([
    '<b>Schliersbergalm (1.061 m):</b> oben Spielplatz, Minigolf' + q(*MSW) + ', Sommerrodelbahn (nur bei trockenem Wetter) und Pool mit Ticket' + q(*TTS_SB) + '. Hoch und runter geht es auch mit der Seilbahn.',
    '<b>Parkstrandbad Schliersee:</b> Nichtschwimmerbereich mit Badeaufsicht, Aquapark, Sprungturm, Spielplatz und Restaurant' + q(*MT) + '. Weitere Spielplätze gibt es am Kurpark, schräg gegenüber dem Strandbad, in Neuhaus und an der Seepromenade am Spitzingsee' + q(*GS) + '.',
    '<b>Obere Firstalm:</b> Oben wartet ein Spielplatz mit Barfußpfad' + q(*BAHN) + '. Der Weg vom Spitzingsattel (2,5 km, rund 245 Hm) geht auch mit dem Kinderwagen' + q(*MSW)
    + '. Hunde sind ausdrücklich willkommen – Wasser und Leckerli stehen immer bereit.',
    '<b>Rotwandhaus (1.737 m):</b> für größere Kinder mit Kondition. Oben warten ein Spielplatz und Bücher für Kinder – das Haus ist auf junge Gäste vorbereitet' + q(*ADAC) + '.',
    '<b>Markus Wasmeier Freilichtmuseum:</b> altes Dorf zum Anfassen – im Winter geschlossen, außer zum Weihnachtsmarkt Mitte Dezember' + q(*SV_WM) + '. Mehr unter <a href="/content/schlechtwetter/index.html">Schlechtwetter-Tipps</a>.',
]))
b.append(H2('winter', '🛷 Im Winter'))
b.append(UL([
    '<b>Rodeln:</b> Die <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn an der Oberen Firstalm</a> mit rund 1000 Leihschlitten – und über 30 weitere Bahnen mit Schwierigkeit und Länge auf der Seite <a href="/content/winter/rodeln-familie.html">Rodeln mit der Familie</a>.',
    '<b>Spitzingsee im Winter:</b> Am Ostufer ist der Weg meist gut geräumt, am West- und Nordufer gewalzt – wasserdichte Schuhe helfen' + q(*SV_SP) + '.',
    '<b>Schneelage vorher prüfen:</b> <a href="/wetter-webcams.html#schnee">Schneelage &amp; Webcams</a>.',
]))
b.append(H2('tipps', '🎒 Tipps für den Ausflug'))
b.append(UL([
    'An schönen Wochenenden ist am Spitzingsattel viel los – früh kommen oder mit Bahn und Bus anreisen: <a href="/anreise.html">Anreise &amp; Parken</a>.',
    'Wetter am Berg wechselt schnell: Wechselkleidung und Regenschutz für die Kinder gehören in den Rucksack. Packliste: <a href="/packlisten.html">Packlisten</a>.',
    'Weidevieh: Abstand halten, Kinder nicht zu Kälbern laufen lassen, Hunde an die Leine. Mehr dazu auf <a href="/content/wandern/mit-hund.html">Wandern mit Hund</a>.',
]))
b.append(q.liste())
seite('content/familie/index.html', 'Mit Kindern am Spitzingsee & Schliersee: Kinderwagen-Wege, Spielplätze, Rodeln',
      '👨‍👩‍👧 Mit Kindern am Spitzingsee &amp; Schliersee',
      'Kinderwagentaugliche Rundwege, Ausflugsziele mit Spielplatz und Sommerrodelbahn, Rodeln im Winter – jede Angabe mit Quelle.',
      '', [('kinderwagen', 'Kinderwagen'), ('ausflugsziele', 'Ausflugsziele'), ('winter', 'Winter'), ('tipps', 'Tipps'), ('quellen', 'Quellen')],
      ''.join(b),
      'Spitzingsee und Schliersee mit Kindern: kinderwagentaugliche Wege (3–7 km), Schliersbergalm mit Sommerrodelbahn, Spielplätze, Rodeln im Winter – mit Quellen.',
      'Familie', '→ <a href="/content/freizeit/index.html">Freizeit &amp; Ausflüge</a> · <a href="/content/schlechtwetter/index.html">Schlechtwetter-Tipps</a> · <a href="/content/winter/rodeln-familie.html">Rodeln mit der Familie</a> · <a href="/content/entdecker/index.html">Entdeckerpass</a> · <a href="/content/sternenhimmel/sternenjagd.html">Sternenjagd</a> · <a href="/entdecken.html">Quiz</a>')

# ---------- Schlechtwetter ----------
q = Q('Stand: 27. Dezember 2026. Öffnungszeiten ändern sich – bitte vor dem Besuch beim Anbieter prüfen.')
TS_WM = ('Markus Wasmeier Freilichtmuseum – Öffnungszeiten und Eintritt', 'https://www.wasmeier.de/informationen/oeffnungszeiten/')
ADAC_WM = ('ADAC Maps – Wasmeier Freilichtmuseum', 'https://maps.adac.de/poi/markus-wasmeier-freilichtmuseum-gemeinde-schliersee')
SLY = ('SLYRS – Anfahrt', 'https://slyrs.com/en/whisky-world/')
SLE = ('SLYRS Erlebniswelt – täglich 10–18 Uhr, 365 Tage im Jahr', 'https://slyrs.com/erlebniswelt/')
MTS = ('muenchen.travel – Whiskybrennerei SLYRS', 'https://www.muenchen.travel/artikel/kongressbuero/news-highlights-2023/die-whiskybrennerei-slyrs')
LH = ('LANTENHAMMER – Erlebnisdestillerie, Öffnungszeiten', 'https://lantenhammer.de/pages/erlebnis-destillerie')
HM = ('Markt Schliersee – Museen', 'https://www.schliersee.de/sommer/kultur-lebensart/museen/')
MTT = ('Museum Tegernseer Tal – Öffnung und Preise', 'https://www.museumtegernseertal.de/oeffnung.html')
MM = ('monte mare Tegernsee – Preise und Zeiten', 'https://www.monte-mare.de/tegernsee/preise-zeiten')
MM2 = ('monte mare Tegernsee – Saunaschiff Irmingard', 'https://www.monte-mare.de/tegernsee/saunaschiff-irmingard')
BM = ('Gemeinde Hausham – Bergbaumuseum', 'https://www.hausham.de/de/freizeit/museen/bergbaumuseum/')
AD = ('ADAC Maps – Tegernsee', 'https://maps.adac.de/ort/schliersee-1')

b = []
b.append(BOX('<b>Ganzjährig:</b> SLYRS (täglich, auch an Feiertagen), Lantenhammer und die monte mare Seesauna. <b>Nur im Sommerhalbjahr:</b> Wasmeier-Freilichtmuseum, Heimatmuseum Schliersee und Museum Tegernseer Tal.'))
b.append(H2('destillerien', '🥃 Destillerien'))
b.append(TAB(['', 'Adresse', 'Gut zu wissen'], [
    ('<b>SLYRS Whisky</b>, Neuhaus', 'Bayrischzeller Straße 13, 83727 Neuhaus/Schliersee' + q(*SLY), 'das ganze Jahr täglich 10–18 Uhr, auch sonn- und feiertags; auf eigene Faust mit Film und Verkostung, Einlass bis 17 Uhr' + q(*SLE) + '. Führung mit Guide online buchbar' + q(*MTS) + '. Vom Bahnhof Fischhausen-Neuhaus rund 1 km zu Fuß' + q(*SLY) + '.'),
    ('<b>LANTENHAMMER Erlebnisdestillerie</b>, Hausham', 'Josef-Lantenhammer-Platz 1, 83734 Hausham', 'täglich 10–18 Uhr, an Feiertagen geschlossen; am 31. Dezember 2026 nur 9–12 Uhr' + q(*LH) + '.'),
]))
b.append(H2('museen', '🏛️ Museen'))
b.append(TAB(['', 'Adresse', 'Öffnungszeiten'], [
    ('<b>Markus Wasmeier Freilichtmuseum</b>', 'Brunnbichl 5, 83727 Schliersee', 'Di–So 10–17 Uhr, Mo Ruhetag außer an Feiertagen; Saison 26. März bis 7. November 2027, im Winter geschlossen' + q(*TS_WM) + '. Mehr als 22 historische Gebäude, darunter vier Bauernhöfe' + q(*ADAC_WM) + '.'),
    ('<b>Heimatmuseum Schliersee</b>', 'Lautererstraße 8, 83727 Schliersee', 'Mai bis Oktober Mi–Sa 14–16 Uhr' + q(*HM)),
    ('<b>Museum Tegernseer Tal</b>', 'Seestraße 17, 83684 Tegernsee', 'Mitte Mai bis Anfang Oktober: Mi–Sa 10–13, So 13–16 Uhr; Erwachsene 5 €, bis 16 Jahre frei (Stand 2026)' + q(*MTT)),
    ('<b>Bergbaumuseum Hausham</b>', 'einzelne Stücke im Rathaus, Schlierseer Straße 18, 83734 Hausham', '<b>Das Museum ist geschlossen:</b> Die Sammlung ist eingelagert, ein neues Museum ist in Planung' + q(*BM) + '. Zur Geschichte des Bergwerks: <a href="/content/kultur_geschichte/bergbau-hausham.html">Bergwerk Hausham 1860–1966</a>.'),
]))
b.append(P('In Tegernsee lohnt außerdem das Olaf-Gulbransson-Museum, ein Tipp der ADAC-Redaktion' + q(*AD) + '.'))
b.append(H2('wellness', '🧖 Sauna &amp; Wellness'))
b.append(UL(['<b>monte mare Seesauna Tegernsee</b>, Hauptstraße 63: Mo–Sa 10–22:30, So 10–21 Uhr; am 24., 25. und 31. Dezember geschlossen. Zutritt ab 16 Jahren; an Wochenenden, Feiertagen und in den Weihnachtsferien nur mit Onlineticket' + q(*MM)
             + '. Besonderheit ist das Saunaschiff „Irmingard“ von 1925' + q(*MM2) + '.']))
b.append(H2('auf-der-alm', '☕ Und wenn es nur nieselt'))
b.append(UL(['Auch bei Nieselwetter ist der <a href="/content/familie/index.html">Spitzingsee-Rundweg</a> gut zu gehen – flach und kurz.',
             'Live-Wetter, Webcams und Regenradar-Links: <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>.',
             'Gemütlich einkehren im Tal: siehe <a href="/restaurants.html">Restaurants &amp; Cafés</a>.']))
b.append(q.liste())
seite('content/schlechtwetter/index.html', 'Schliersee bei Regen: Museen, Sauna, Destillerien',
      '🌧️ Schliersee bei Regen: Museen, Sauna, Destillerien',
      'Was tun, wenn es regnet? Destillerien mit Führung, Museen, Sauna am See – mit Adressen, Öffnungszeiten und Quellen. Und was davon auch im Winter geht.',
      '', [('destillerien', 'Destillerien'), ('museen', 'Museen'), ('wellness', 'Sauna'), ('quellen', 'Quellen')],
      ''.join(b),
      'Was tun am Schliersee bei Regen? Museen, Sauna am See und Destillerien am Schliersee und Tegernsee, mit Adressen, Öffnungszeiten und Quellen.',
      'Schlechtwetter-Tipps', '→ <a href="/content/freizeit/index.html">Freizeit &amp; Ausflüge</a> · <a href="/content/familie/index.html">Mit Kindern</a> · <a href="/restaurants.html">Restaurants &amp; Cafés</a>')
import affiliate_inject; affiliate_inject.main()
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
