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
q = Q('Stand: 2. Dezember 2026.')
HR_SP = ('hoehenrausch.de – Rund um den Spitzingsee', 'https://www.hoehenrausch.de/wandern/kinder/spitzingsee/')
BW = ('bergwelten – Spitzingsee & Albert-Link-Hütte', 'https://www.bergwelten.com/t/w/6241')
PT = ('phototravellers – Spitzingsee im Winter', 'https://phototravellers.de/wanderung-spitzingsee/')
SV_SP = ('Servus Schliersee – Spitzingsee-Rundweg', 'https://servus-schliersee.de/en/hiking/spitzingsee-loop-trail/')
MT = ('muenchen.travel – Schliersee', 'https://www.muenchen.travel/pois/berge-seen/schliersee')
FU = ('familienurlaub-info – Schliersee mit Kindern', 'https://www.familienurlaub-info.com/sommer/deutschland/bayern/schliersee-mit-kindern/')
HR_SB = ('hoehenrausch.de – Schliersbergalm', 'https://www.hoehenrausch.de/wandern/kinder/schliersbergalm/')
FI = ('freizeitinsider – Schliersbergalm', 'https://freizeitinsider.de/angebot/schliersbergalm/')
SV_SB = ('Servus Schliersee – Schliersbergalm', 'https://servus-schliersee.de/?p=6742')
BAHN = ('bahn.de – Obere Firstalm am Spitzingsee', 'https://www.bahn.de/angebot/urlaub/bahnreisen/summerrail/obere-firstalm-am-spitzingsee')
BO = ('bergtour-online – Kinderwagen-Wanderungen Spitzingsee', 'https://www.bergtour-online.de/beschreibungen/wanderungen-spitzingsee/mit-kinderwagen/')
ADAC = ('ADAC Maps – Schliersee', 'https://maps.adac.de/ort/schliersee-1')
SV_WM = ('Servus Schliersee – Markus Wasmeier Freilichtmuseum', 'https://servus-schliersee.de/en/sightseeing/markus-wasmeier-open-air-museum/')

b = []
b.append(BOX('<b>Kurz gesagt:</b> Mit kleinen Kindern sind der <b>Spitzingsee-Rundweg</b> (rund 3 km, eben) und der <b>Schliersee-Rundweg</b> (rund 7 km) die sicheren Klassiker – beide gehen mit dem Kinderwagen. '
             'Für ein Ausflugsziel mit Spielplatz, Rodelbahn und Bergbahn ist die <b>Schliersbergalm</b> kaum zu schlagen.'))
b.append(H2('kinderwagen', '👶 Mit dem Kinderwagen'))
b.append(TAB(['Weg', 'Länge / Höhe', 'Gut zu wissen'], [
    ('<b>Spitzingsee-Rundweg</b>', 'knapp 3 km, 28 Hm' + q(*HR_SP), 'kinderwagentauglich, Einkehr z. B. in der Lyraalm oder der Wurzhütte' + q(*HR_SP) + '; im Winter hält die Gemeinde den Rundweg geräumt' + q(*PT)),
    ('<b>Spitzingsee &amp; Albert-Link-Hütte</b>', '4 km, 60 Hm' + q(*BW), 'auch mit dem Kinderwagen machbar; wer die holprige Stelle am Seeanfang meiden will, geht nur bis zur Klausenalm' + q(*BW)),
    ('<b>Schliersee-Rundweg mit Baumerlebnispfad</b>', 'rund 7,3 km, ca. 2 Std.' + q(*MT), 'hoher Asphaltanteil, ganzjährig gut begehbar' + q(*MT) + '; Erlebnispfad mit Spielstationen am Westufer' + q(*FU)),
    ('<b>Bahnhof Schliersee → Schliersbergalm</b>', 'ca. 3 km, 277 Hm' + q(*HR_SB), 'breiter Weg, erst Teer, dann Schotter – gut mit dem Kinderwagen befahrbar' + q(*HR_SB)),
]))
b.append(H2('ausflugsziele', '🎠 Ausflugsziele mit Programm'))
b.append(UL([
    '<b>Schliersbergalm (1.061 m):</b> oben Spielplatz, Alpenroller, Minigolf und ein Schwimmbecken' + q(*HR_SB) + '. Die Sommerrodelbahn ist rund 950 m lang' + q(*FI)
    + ' und fährt nur bei trockenem Wetter' + q(*SV_SB) + '. Hoch und runter geht es auch mit der Seilbahn.',
    '<b>Parkstrandbad Schliersee:</b> Nichtschwimmerbereich mit Badeaufsicht, Aquapark, Sprungturm, Spielplatz und Restaurant' + q(*MT) + '. Am Seeufer im Ort gibt es außerdem einen großen, kostenlosen Spielplatz' + q(*FU) + '.',
    '<b>Obere Firstalm:</b> Oben wartet ein Spielplatz mit Barfußpfad' + q(*BAHN) + '. Der Weg über den Spitzingsee-Rundweg gilt mit rund 300 Hm als leichte Kinderwagen-Tour' + q(*BO)
    + '. Und Hunde sind bei uns ausdrücklich willkommen – Wasser und Leckerli stehen immer bereit.',
    '<b>Rotwandhaus (1.737 m):</b> für größere Kinder mit Kondition. Oben warten ein Spielplatz und Bücher für Kinder – das Haus ist auf junge Gäste vorbereitet' + q(*ADAC) + '.',
    '<b>Markus Wasmeier Freilichtmuseum:</b> altes Dorf zum Anfassen – im Winter geschlossen, außer zum Weihnachtsmarkt Mitte Dezember' + q(*SV_WM) + '. Mehr unter <a href="/content/schlechtwetter/index.html">Schlechtwetter-Tipps</a>.',
]))
b.append(H2('winter', '🛷 Im Winter'))
b.append(UL([
    '<b>Rodeln:</b> Die <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn an der Oberen Firstalm</a> mit rund 1000 Leihschlitten – und über 30 weitere Bahnen mit Schwierigkeit und Länge auf der Seite <a href="/content/winter/rodeln-familie.html">Rodeln mit der Familie</a>.',
    '<b>Spitzingsee im Winter:</b> Der Rundweg ist geräumt' + q(*PT) + ', am Spielplatz kann man im Schnee toben' + q(*SV_SP) + '.',
    '<b>Hirsche beim Füttern zuschauen:</b> Bei der Rotwild-Schaufütterung der Staatsforsten am Spitzingsee kommen rund 50 Tiere ans Futter, ab 15 Uhr – laut Faltblatt der Staatsforsten vom 22. Dezember bis 6. Januar täglich, danach bis zur Faschingswoche donnerstags bis sonntags und in der Faschingswoche (2027: etwa 4.–9. Februar) wieder täglich' + q('BaySF – Schaufütterung Spitzingsee (Faltblatt, PDF)', 'https://www.baysf.de/system/files/doc/schaufuetterung-spitzingsee.pdf') + '. Treffpunkt an der Roten Valepp südlich des Sees; Termine vorher beim Forstbetrieb Schliersee erfragen (08026 9293-0).',
    '<b>Schneelage vorher prüfen:</b> <a href="/wetter-webcams.html#schnee">Schneelage &amp; Webcams</a>.',
]))
b.append(H2('tipps', '🎒 Tipps aus dem Alltag auf der Alm'))
b.append(UL([
    'An schönen Wochenenden ist am Spitzingsattel viel los – früh kommen oder mit Bahn und Bus anreisen: <a href="/anreise.html">Anreise &amp; Parken</a>.',
    'Wetter am Berg wechselt schnell: Wechselkleidung und Regenschutz für die Kinder gehören in den Rucksack. Packliste: <a href="/packlisten.html">Packlisten</a>.',
    'Weidevieh: Abstand halten, Kinder nicht zu Kälbern laufen lassen, Hunde an die Leine. Mehr dazu auf <a href="/content/wandern/mit-hund.html">Wandern mit Hund</a>.',
]))
b.append(q.liste())
seite('content/familie/index.html', 'Mit Kindern am Spitzingsee & Schliersee: Kinderwagen-Wege, Spielplätze, Rodeln',
      '👨‍👩‍👧 Mit Kindern am Spitzingsee &amp; Schliersee',
      'Kinderwagentaugliche Rundwege, Ausflugsziele mit Spielplatz und Sommerrodelbahn, Rodeln im Winter – zusammengestellt von der Oberen Firstalm, jede Angabe mit Quelle.',
      '', [('kinderwagen', 'Kinderwagen'), ('ausflugsziele', 'Ausflugsziele'), ('winter', 'Winter'), ('tipps', 'Tipps'), ('quellen', 'Quellen')],
      ''.join(b),
      'Spitzingsee und Schliersee mit Kindern: kinderwagentaugliche Wege (3–7 km), Schliersbergalm mit Sommerrodelbahn, Spielplätze, Rodeln im Winter – mit Quellen.',
      'Familie', '→ <a href="/content/freizeit/index.html">Freizeit &amp; Ausflüge</a> · <a href="/content/schlechtwetter/index.html">Schlechtwetter-Tipps</a> · <a href="/content/winter/rodeln-familie.html">Rodeln mit der Familie</a>')

# ---------- Schlechtwetter ----------
q = Q('Stand: 2. Dezember 2026. Öffnungszeiten ändern sich – bitte vor dem Besuch beim Anbieter prüfen.')
TS_WM = ('tourispo – Wasmeier Freilichtmuseum, Öffnungszeiten', 'https://tourispo.de/museum/markus-wasmeier-freilichtmuseum-schliersee_preise-und-oeffnungszeiten.html')
ADAC_WM = ('ADAC Maps – Wasmeier Freilichtmuseum', 'https://maps.adac.de/poi/markus-wasmeier-freilichtmuseum-gemeinde-schliersee')
SLY = ('SLYRS – Anfahrt', 'https://slyrs.com/en/whisky-world/')
MTS = ('muenchen.travel – Whiskybrennerei SLYRS', 'https://www.muenchen.travel/artikel/kongressbuero/news-highlights-2023/die-whiskybrennerei-slyrs')
LH = ('selection – LANTENHAMMER Erlebnisdestillerie', 'https://selection-magazin.de/en/lantenhammer-adventure-distillery/')
HM = ('alpen-guide – Heimatmuseum Schliersee', 'https://www.alpen-guide.de/reisefuehrer/poi/heimatmuseum-schliersee')
MTT = ('alpen-guide – Museum Tegernseer Tal', 'https://www.alpen-guide.de/reisefuehrer/poi/museum-tegernseer-tal-tegernsee')
MM = ('tourispo – monte mare Tegernsee', 'https://tourispo.de/therme/monte-mare-seesauna-tegernsee_preise-und-oeffnungszeiten.html')
MM2 = ('tourispo – monte mare Seesauna, Bilder', 'https://www.tourispo.de/therme/monte-mare-seesauna-tegernsee_bilder.html')
BM = ('familienausflug.info – Bergbaumuseum Hausham', 'https://familienausflug.info/ausflugsziel/bergbaumuseum-4')
AD = ('ADAC Maps – Tegernsee', 'https://maps.adac.de/ort/schliersee-1')

b = []
b.append(BOX('<b>Ganzjährig:</b> Lantenhammer (täglich) und die monte mare Seesauna; SLYRS-Führungen online buchen. <b>Nur im Sommerhalbjahr:</b> Wasmeier-Freilichtmuseum, Heimatmuseum Schliersee und Museum Tegernseer Tal.'))
b.append(H2('destillerien', '🥃 Destillerien'))
b.append(TAB(['', 'Adresse', 'Gut zu wissen'], [
    ('<b>SLYRS Whisky</b>, Neuhaus', 'Bayrischzeller Straße 13, 83727 Neuhaus/Schliersee' + q(*SLY), 'Führung mit Film, Rundgang mit Guide und Verkostung, online buchbar' + q(*MTS) + '. Vom Bahnhof Fischhausen-Neuhaus rund 1 km zu Fuß' + q(*SLY) + '.'),
    ('<b>LANTENHAMMER Erlebnisdestillerie</b>, Hausham', 'Josef-Lantenhammer-Platz 1, 83734 Hausham' + q(*LH), 'täglich 10–18 Uhr, an Feiertagen geschlossen' + q(*LH) + '.'),
]))
b.append(H2('museen', '🏛️ Museen'))
b.append(TAB(['', 'Adresse', 'Öffnungszeiten'], [
    ('<b>Markus Wasmeier Freilichtmuseum</b>', 'Brunnbichl 5, 83727 Schliersee', 'Di–So 10–17 Uhr, Mo Ruhetag außer an Feiertagen; von Ende März bis Anfang November' + q(*TS_WM) + '. Mehr als 22 historische Gebäude, darunter vier Bauernhöfe' + q(*ADAC_WM) + '.'),
    ('<b>Heimatmuseum Schliersee</b>', 'Lautererstraße 6, 83727 Schliersee', 'Mai bis Oktober Di–Sa 14–16 Uhr; Erwachsene 2 €, Kinder 1 €' + q(*HM)),
    ('<b>Museum Tegernseer Tal</b>', 'Seestraße 17, 83684 Tegernsee', 'Mitte Mai bis Anfang Oktober: Mi–Sa 10–13, So 13–16 Uhr; unter 16 Jahren frei' + q(*MTT)),
    ('<b>Bergbaumuseum Hausham</b>', 'Rathausstraße 2, 83734 Hausham' + q(*BM), 'Zur Geschichte des Bergwerks: <a href="/content/kultur_geschichte/bergbau-hausham.html">Bergwerk Hausham 1860–1966</a>.'),
]))
b.append(P('In Tegernsee lohnt außerdem das Olaf-Gulbransson-Museum, ein Tipp der ADAC-Redaktion' + q(*AD) + '.'))
b.append(H2('wellness', '🧖 Sauna &amp; Wellness'))
b.append(UL(['<b>monte mare Seesauna Tegernsee</b>, Hauptstraße 63: Mo–Sa 10–22:30, So 10–21 Uhr; am 24., 25. und 31. Dezember geschlossen' + q(*MM)
             + '. Besonderheit ist das Saunaschiff „Irmingard“ von 1925' + q(*MM2) + '.']))
b.append(H2('auf-der-alm', '☕ Und wenn es nur nieselt'))
b.append(UL(['Auch bei Nieselwetter ist der <a href="/content/familie/index.html">Spitzingsee-Rundweg</a> gut zu gehen – flach und kurz.',
             'Live-Wetter, Webcams und Regenradar-Links: <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>.',
             'Gemütlich einkehren im Tal: meine Tipps auf <a href="/restaurants.html">Restaurants &amp; Cafés</a>.']))
b.append(q.liste())
seite('content/schlechtwetter/index.html', 'Schlechtwetter-Tipps Schliersee, Spitzingsee & Tegernsee: Museen, Destillerien, Sauna',
      '🌧️ Schlechtwetter-Tipps rund um Schliersee &amp; Tegernsee',
      'Was tun, wenn es regnet? Destillerien mit Führung, Museen, Sauna am See – mit Adressen, Öffnungszeiten und Quellen. Und was davon auch im Winter geht.',
      '', [('destillerien', 'Destillerien'), ('museen', 'Museen'), ('wellness', 'Sauna'), ('quellen', 'Quellen')],
      ''.join(b),
      'Regenwetter am Schliersee und Tegernsee: SLYRS, Lantenhammer, Wasmeier-Museum, Heimatmuseum, monte mare Seesauna – Adressen, Öffnungszeiten, Quellen.',
      'Schlechtwetter-Tipps', '→ <a href="/content/freizeit/index.html">Freizeit &amp; Ausflüge</a> · <a href="/content/familie/index.html">Mit Kindern</a> · <a href="/restaurants.html">Restaurants &amp; Cafés</a>')
import affiliate_inject; affiliate_inject.main()
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
