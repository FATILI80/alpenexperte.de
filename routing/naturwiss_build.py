#!/usr/bin/env python3
"""Naturwissenschaften: Geologie, Limnologie (Seen), Moore, Forstwirtschaft – kompakte, belegte Seiten. Meteorologie wird auf die Wetter-Seite geleitet."""
import sys; sys.path.insert(0, 'routing')
from kern import Q, CARD, seite, H2, P, BOX, GRID, FIG, UL, TAB

WEITER = 'Weiter: <a href="/content/natur/index.html">Natur am Spitzing</a> · <a href="/content/limnologie/index.html">Seen &amp; Baden</a> · <a href="/content/botanik/index.html">Pflanzen</a> · <a href="/content/fauna/index.html">Tiere</a> · <a href="/wetter-webcams.html">Wetter</a>'

# ---------------- GEOLOGIE ----------------
q = Q()
TUM = ('Nickmann & Thuro (TUM): Kössener Mergel als Schlüsselhorizont für Hangbewegungen im Spitzingseegebiet (PDF)', 'https://mediatum.ub.tum.de/download/1138103/1138103.pdf')
PLO = ('Plöchinger: Die Nördlichen Kalkalpen, in: Der geologische Aufbau Österreichs (1980, PDF)', 'https://opac.geologie.ac.at/ais312/dokumente/Oberhauser_1980_218_264.pdf')
DAC = ('Dacqué (1912): Geologische Aufnahme des Gebietes um den Schliersee und Spitzingsee (PDF)', 'https://opac.geologie.ac.at/ais312/dokumente/Dacque_1912_Schliersee.pdf')
KIR = ('Kirsch: Kalkgraben-Schichten vom Schliersee – Mitt. Bayer. Staatsslg. Paläont. 40 (PDF)', 'https://www.zobodat.at/pdf/Mitt-Bayer-Staatsslg-Pal-hist-Geol_40_0003-0079.pdf')
USP = ('unser-stadtplan.de – Schliersee (Geologie der Seeschwelle)', 'https://m.unser-stadtplan.de/Stadtplan/Schliersee/map/Stadtplan-Schliersee.map')
LFU35 = ('Bayer. Geologische Landesuntersuchung (1935) – Eiszeitliche Gletscher im Tegernseer Gebiet (PDF)', 'https://www.lfu.bayern.de/geologie/geo_karten_schriften/historische_schriften/doc/1935_18.pdf')
BNH = ('BN Miesbach – Deglaziationschronologie Raum Holzkirchen (PDF)', 'https://miesbach.bund-naturschutz.de/fileadmin/kreisgruppen/miesbach/Holzkirchen/dateien/gemeindeblatt/2005_gb-ergaenzung-Deglaziationschronologie_Raum_Holzkirchen.pdf')
GEO = ('Geologica Bavarica 73 – Die oberbayerische Pechkohle (1975, PDF)', 'https://www.stmwi.bayern.de/fileadmin/user_upload/stmwi/Energie/Bodensch%C3%A4tze/1975-Die_oberbayerische_Peckkohle_Geologica_Bavarica_Nr_73.pdf')
b = []
b.append(H2('zonen', '🪨 Drei Zonen auf wenigen Kilometern', 'Von Hausham bis zur Rotwand quert man drei völlig verschiedene Gesteinswelten.'))
b.append(TAB(['Zone', 'Wo', 'Was man wissen sollte'], [
    ('Faltenmolasse', 'Hausham, Miesbach', 'Hier lag die oberbayerische Pechkohle, die bis 1966 bzw. 1971 abgebaut wurde' + q(*GEO) + ' – siehe <a href="/content/kultur_geschichte/index.html#bergbau">Bergbau</a>'),
    ('Flysch', 'um den Schliersee', 'Die Kalkgraben-Schichten des Flysches am Schliersee stammen aus der Oberkreide (Campan)' + q(*KIR) + '; Seeschwelle und Insel Wörth bestehen aus diesem Material, Typlokalität ist der ehemalige Steinbruch Kalkgraben' + q(*USP)),
    ('Nördliche Kalkalpen', 'Spitzingsee, Rotwand, Brecherspitz', 'Typisch ist die Hauptdolomit-Fazies mit Hauptdolomit, Plattenkalk, Kössener Schichten und Oberrhätkalk' + q(*PLO)),
]))
b.append(GRID([
 CARD('koessen', 'Kössener Schichten', 'Trias · weit verbreitet am Spitzingsee',
      'Im Spitzingseegebiet steht die Kössen-Formation weit verbreitet an; vor allem die weichen Kössener Mergel sind eng mit Hangbewegungen verknüpft.' + q(*TUM),
      [('Für Wanderer', 'Wo die Mergel anstehen, sind Wege nach Regen oft rutschig und Hänge kriechen – nicht wegen schlechter Pflege, sondern wegen des Gesteins' + q(*TUM))], icon='⛰️'),
 CARD('dacque', 'Erste genaue Karte', '1912',
      'Edgar Dacqué veröffentlichte 1912 die geologische Aufnahme des Gebiets um Schliersee und Spitzingsee; er nutzte dafür auch Aufschlüsse, die beim Bau der Bahn Schliersee–Bayrischzell entstanden.' + q(*DAC), [], icon='🗺️'),
]))
b.append(H2('eiszeit', '🧊 Die Eiszeit hat die Seen geformt', 'In der Würm-Eiszeit lagen die Täler unter Eis – auch der Spitzingsattel.'))
b.append(P('Nach der Beschreibung der Bayerischen Geologischen Landesuntersuchung von 1935 floss in der Würm-Eiszeit ein Arm des Brandenberger Eises über den Spitzingsattel.' + q(*LFU35)
           + ' Beim Abschmelzen entstanden in einer Phase, als die Eisgrenze bei etwa 1.000 m lag, der Ur-Tegernsee und der Ur-Schliersee.' + q(*BNH)))
geologie = (b, q)

# ---------------- LIMNOLOGIE ----------------
q2 = Q()
SV = ('Bayer. Schlösserverwaltung – Spitzingsee', 'https://schloesser.bayern.de/englisch/lakes/objects/spitzing.htm')
WEN = ('Wikipedia – Spitzingsee', 'https://en.wikipedia.org/wiki/Spitzingsee')
WVS = ('Wikivoyage – Spitzingsee', 'https://de.wikivoyage.org/wiki/Spitzingsee')
LAU79 = ('Laufener Seminarbeiträge 3/1979 – Seensanierung in Bayern (PDF)', 'https://www.zobodat.at/pdf/Laufener-Spez-u-Seminarbeitr_3_1979_0044-0068.pdf')
LAU97 = ('Laufener Seminarbeiträge 3/1997 – Wasserwirtschaft und Gewässerökologie (PDF)', 'https://www.zobodat.at/pdf/Laufener-Spez-u-Seminarbeitr_3_1997_0011-0015.pdf')
MUC = ('muenchen.de – Tegernsee', 'https://www.muenchen.de/int/en/culture-leisure/sport-fitness/tegernsee.html')
b = []
b.append(H2('seen', '💧 Drei Seen, drei Charaktere', 'Höhe, Fläche und Tiefe im direkten Vergleich stehen auf der Region-Seite.'))
b.append(P('Der <a href="/content/regional/index.html#vergleich">Seen-Vergleich</a> zeigt Spitzingsee, Schliersee und Tegernsee nebeneinander – mit Quellen für jede Zahl. Hier geht es darum, wie die Seen funktionieren.'))
b.append(GRID([
 CARD('spitzingsee', 'Spitzingsee', '1.084 m · 28 ha',
      'Die Schlösserverwaltung nennt ihn mit 28 Hektar Bayerns größten Hochgebirgssee.' + q2('Bayer. Schlösserverwaltung – Spitzingsee', 'https://www.schloesser.bayern.de/deutsch/seen/objekte/spitzing.htm') + ' Er hat mit 7,51 km² ein vergleichsweise großes Einzugsgebiet; Zuflüsse sind Lochgraben und Firstgraben, der Abfluss ist die Rote Valepp.' + q2(*WEN),
      [('Winter', 'Durch die Höhe trägt er im Winter bald eine Eisdecke, auf der sich dann Schnee sammelt' + q2(*WVS)),
       ('Wasserscheide', 'Der Abfluss geht nach Süden zum Inn, nicht zur Mangfall – siehe <a href="/content/regional/index.html#vergleich">Region</a>')], icon='🏔️'),
 CARD('tegernsee', 'Tegernsee', 'Vorbild der Seensanierung',
      'Zu Beginn des 20. Jahrhunderts noch nährstoffarm, war der Tegernsee bis Mitte der 1950er durch Abwasser eutroph geworden. Die Antwort war eine Kanalisation, die als Ring um den ganzen See läuft – die erste dieser Art weltweit, 1965 fertig, mit einer Sammelkläranlage für 60.000 Einwohnerwerte; die Sanierung kostete rund 40 Mio. DM.' + q2(*LAU79),
      [('Schliersee', 'Nicht lange nach dem Tegernsee folgte auch der Schliersee mit einer Ringkanalisation' + q2(*LAU97)),
       ('Entstehung', 'Vor rund 18.000 Jahren füllte sich ein Gletscherbecken mit Wasser; heute ist der See 6,5 km lang und 1,5 km breit' + q2(*MUC))], icon='🌊'),
]))
b.append(BOX('<strong>Eis ist kein Weg:</strong> Dass der Spitzingsee früh zufriert, heißt nicht, dass das Eis trägt. Zuflüsse und Abfluss halten Stellen offen oder dünn – Eis nur betreten, wenn die Gemeinde es ausdrücklich freigibt.', '#fef2f2', '#b91c1c'))
# --- Eis vom Satelliten (data/seeeis.csv aus scripts/seeeis.py, Branch seeeis) ---
import csv as _csv, collections as _col
S2E = ('Copernicus – Sentinel-2 (ESA), Szenenklassifikation L2A', 'https://sentiwiki.copernicus.eu/web/s2-processing')
ESE = ('Element 84 – Earth Search: frei abrufbarer Sentinel-2-Katalog', 'https://element84.com/earth-search/')
def _eis_tabelle():
    try:
        R = [r for r in _csv.DictReader(open('data/seeeis.csv', encoding='utf-8')) if r['gueltig'] == '1']
    except FileNotFoundError:
        return ''
    W = _col.defaultdict(list)
    for r in R:
        y, m = int(r['datum'][:4]), int(r['datum'][5:7])
        W[y + 1 if m >= 11 else y].append((r['datum'], int(r['eis_prozent'])))
    fmt = lambda d: f'{int(d[8:10])}.{int(d[5:7])}.'
    zeilen = ''
    for w in sorted(W):
        L = W[w]
        if w < 2018 or not L:
            continue
        eis = [d for d, e in L if e >= 90]
        if not eis:
            continue
        nach = [d for d, e in L if d > eis[-1] and e <= 10]
        zeilen += (f'<tr><td style="padding:6px 8px;">{w-1}/{str(w)[2:]}</td><td style="padding:6px 8px;text-align:right;">{fmt(eis[0])}</td>'
                   f'<td style="padding:6px 8px;text-align:right;">{fmt(eis[-1])}</td><td style="padding:6px 8px;text-align:right;">{fmt(nach[0]) if nach else "–"}</td>'
                   f'<td style="padding:6px 8px;text-align:right;">{len(L)}{" *" if len(L) < 12 else ""}</td></tr>')
    return ('<div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;font-size:.92rem;background:#fff;border:1px solid #cbd5e1;border-radius:10px;">'
            '<thead><tr style="background:#e0f2fe;"><th style="padding:6px 8px;text-align:left;">Winter</th><th style="padding:6px 8px;text-align:right;">erstmals weiß</th>'
            '<th style="padding:6px 8px;text-align:right;">zuletzt weiß</th><th style="padding:6px 8px;text-align:right;">wieder offen</th><th style="padding:6px 8px;text-align:right;">klare Aufnahmen</th></tr></thead>'
            f'<tbody>{zeilen}</tbody></table></div>'
            '<p style="font-size:.8rem;color:#4b5563;margin:4px 0 0;">„Weiß“ = mindestens 90 % der Seefläche als Eis oder Schnee erkannt; „wieder offen“ = höchstens 10 %. * wenige klare Aufnahmen in diesem Winter (2017/18 flog erst ein Teil der Satelliten).</p>')
b.append(H2('eis', '❄️ Wann der Spitzingsee zufriert – vom Satelliten', 'Neun Winter, ausgewertet aus allen klaren Satellitenbildern.'))
b.append(P('Für jede wolkenfreie Aufnahme des Satelliten Sentinel-2 seit 2017 ist ausgewertet, welcher Anteil der Seefläche als Eis oder Schnee erkannt wird und welcher als offenes Wasser. Die Seefläche selbst stammt aus den klaren Sommerbildern.' + q2(*S2E) + q2(*ESE)))
b.append('<div id="eis-jetzt" style="background:#f0f9ff;border:1px solid #7dd3fc;border-radius:10px;padding:10px 14px;margin:8px 0 12px;font-size:.95rem;">Aktueller Winter: lade die letzte klare Aufnahme …</div>'
         '<script>fetch("/api/messlog?reihe=seeeis").then(function(r){return r.text()}).then(function(t){'
         'var z=t.trim().split("\\n").slice(1).map(function(l){return l.split(",")}).filter(function(c){return (c[6]||"").trim()==="1"});var l=z[z.length-1];if(!l)throw 0;'
         'var d=l[0].split("-"),e=+l[5],txt=e>=90?"als weiß (Eis mit Schnee) erkannt":(e<=10?"als offenes Wasser erkannt":"teils weiß, teils offen ("+e+" % weiß)");'
         'document.getElementById("eis-jetzt").innerHTML="<b>Letzte klare Satellitenaufnahme: "+(+d[2])+"."+(+d[1])+"."+d[0]+"</b> – der See wurde "+txt+". Das sagt nichts darüber, ob das Eis trägt."'
         '}).catch(function(){document.getElementById("eis-jetzt").textContent="Die aktuelle Aufnahme konnte gerade nicht geladen werden.";});</script>')
b.append(_eis_tabelle())
b.append(P('<b>Was man daraus ablesen kann:</b> In den letzten neun Wintern war der See vom Satelliten aus zwischen Anfang Dezember und Ende Januar erstmals ganz weiß, und wieder offen zwischen Anfang März und Ende April. Mittendrin gab es mehrmals offene oder halb offene Tage, etwa im Februar 2020 oder im Januar 2024.'))
b.append(UL(['<b>Die Daten sind Momentaufnahmen:</b> Der Satellit kommt alle paar Tage und sieht nur bei klarem Himmel. Der See kann also einige Tage früher zugefroren oder offen gewesen sein.',
             '<b>Weiß heißt Schnee auf dem Eis.</b> Dünnes, dunkles Eis ohne Schnee erkennt der Satellit oft als Wasser.',
             '<b>Nichts davon sagt, ob das Eis trägt.</b> Siehe oben: Eis nur betreten, wenn die Gemeinde es freigibt.']))
# --- Seetemperatur vom Satelliten (data/seetemp.csv aus scripts/seetemp_landsat.py, Branch seetemp) ---
import seetemp_grafik as _stg
_st_html, _st_n = _stg.grafik()
LANDSAT = ('USGS – Landsat Collection 2, Oberflächentemperatur (Level 2, ST_B10)', 'https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature')
PCL = ('Microsoft Planetary Computer – Landsat Collection 2 Level 2', 'https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2')
b.append(H2('seetemp', '🌡️ Wie warm die Seen sind – vom Satelliten', 'Landsat 8 und 9 messen die Wärme der Wasseroberfläche – seit 2013.'))
b.append(P('Die Landsat-Satelliten haben eine Wärmekamera an Bord. Aus jeder klaren Aufnahme wird die Temperatur der Wasseroberfläche von Schliersee und Spitzingsee berechnet – '
           'nur aus der Seemitte, damit das Ufer nicht mitzählt. Jeder Punkt ist ein Vormittag gegen 11 Uhr.' + q2(*LANDSAT) + q2(*PCL)))
b.append(_st_html)
b.append(UL(['<b>Gemessen wird die oberste Wasserhaut.</b> An sonnigen Sommertagen ist sie oft wärmer als das Wasser einen Meter tiefer, wo die Messstationen messen; in klaren Nächten kühlt sie stärker ab.',
             '<b>Der Spitzingsee ist für die Wärmekamera klein.</b> Sie löst nur etwa 100 Meter auf – über dem See bleiben wenige Bildpunkte. Die Werte sind deshalb gröber als am Schliersee.',
             '<b>Werte um 0 °C und darunter im Winter</b> zeigen meist Eis oder Schnee auf dem See, nicht Wasser.',
             f'<b>Neue Aufnahmen werden täglich geprüft.</b> Ein Satellit kommt alle 8 Tage vorbei, mit Landsat 8 und 9 im Wechsel alle 4 Tage – aber nur bei klarem Himmel gibt es einen Wert. Bisher {_st_n} Werte.']))
GS_SEE = ('Markt Schliersee – Unsere Seen', 'https://www.schliersee.de/sommer/schliersee-erleben/unsere-seen/')
MUC_SP = ('muenchen.de – Spitzingsee', 'https://www.muenchen.de/freizeit/seen/spitzingsee')
MT_SL = ('muenchen.travel – Schliersee', 'https://www.muenchen.travel/pois/berge-seen/schliersee')
HU_TE = ('Tegernseer Tal Tourismus – Hundestrände', 'https://www.tegernsee.com/familie/praktische-infos/urlaub-mit-hund/hundestraende')
MUC_TE = ('muenchen.de – Tegernsee', 'https://www.muenchen.de/freizeit/seen/tegernsee')
SV_TE = ('Servus Tegernsee – Badeplätze am Tegernsee', 'https://servus-tegernsee.de/en/magazine/12-spots-for-bathing-and-swimming-around-lake-tegernsee')
LGL = ('LGL Bayern – Linkliste der EU-Badegewässer', 'https://www.lgl.bayern.de/gesundheit/hygiene/wasserhygiene/badeseen/eu_badestellen_bayern_links.htm')
LGL2 = ('LGL Bayern – Badegewässerqualität und Hochwasser', 'https://www.lgl.bayern.de/gesundheit/hygiene/wasserhygiene/badeseen/badwasserqualitaet_hochwasser.htm')
LRA_MB = ('Landratsamt Miesbach – Schutzzonen an Tegernsee, Schliersee, Spitzingsee (PDF)', 'https://www.landkreis-miesbach.de/media/custom/221_590_1.PDF')
b.append(H2('baden', '🏊 Baden: Wo, wie warm, wie sauber', 'Im Sommer die häufigste Frage der Gäste auf der Alm.'))
b.append(TAB(['See', 'Kennzahlen', 'Baden'], [
    ('<b>Spitzingsee</b>', '950 m lang, 300 m breit, bis 16,3 m tief' + q2(*MUC_SP), 'wird im Sommer bis zu etwa 18 °C warm' + q2(*MUC_SP) + ' – kühler als der Schliersee, weil er rund 300 m höher liegt. Badeplatz am Ostufer beim Alpenhotel, dazu Bootsverleih' + q2(*GS_SEE) + '.'),
    ('<b>Schliersee</b>', '2,2 km², an der tiefsten Stelle knapp 40 m' + q2('Statistisches Jahrbuch für die Bundesrepublik Deutschland 1989 – Seen (Uni Mannheim, PDF)', 'https://digi.bib.uni-mannheim.de/fileadmin/statjahrb/514402342_1989/pdf/514402342_0013.pdf'), 'Parkstrandbad mit Nichtschwimmerbereich und Badeaufsicht, Aquapark, Sprungturm und Spielplatz' + q2(*MT_SL) + '. Offizielle EU-Badestellen: Strandbad, Fischhausen und Westerberg' + q2(*LGL) + '.'),
    ('<b>Tegernsee</b>', '8,9 km², bis 72 m tief' + q2('Statistisches Jahrbuch für die Bundesrepublik Deutschland 1989 – Seen (Uni Mannheim, PDF)', 'https://digi.bib.uni-mannheim.de/fileadmin/statjahrb/514402342_1989/pdf/514402342_0013.pdf'), 'Strandbäder in Gmund, Bad Wiessee und Rottach-Egern, Sandstrand an der Point in Tegernsee. Familienfreundlich, weil flach: Seeglas und Kaltenbrunn in Gmund' + q2(*MUC_TE) + '.'),
]))
b.append(UL([
    '<b>Wasserqualität:</b> Die offiziellen EU-Badestellen werden in der Badesaison vom 15. Mai bis 15. September einmal im Monat bakteriologisch untersucht' + q2(*LGL2) + '. Die aktuellen Ergebnisse je Badestelle findest du über die Linkliste des LGL' + q2(*LGL) + '.',
    '<b>Mit Hund:</b> Am Tegernsee gibt es mehrere Hundestrände: an der Mangfallbrücke in Gmund, in Abwinkl (Bad Wiessee) neben dem Medical Park, an der Weissachmündung am Ringsee und an der Badewiese in Rottach-Egern. Auf vielen anderen Liegewiesen sind Hunde nicht erlaubt' + q2(*HU_TE) + '. Am Badeplatz am Spitzingsee sind Hunde willkommen' + q2(*GS_SEE) + '.',
    '<b>Gelbe Bojen:</b> An Tegernsee, Schliersee und Spitzingsee sind Teile von Wasserfläche und Ufer als Schutzzonen ausgewiesen und mit gelben Bojen markiert' + q2(*LRA_MB) + ' – dort nicht baden oder anlanden.',
    '<b>Kostenlos baden am Tegernsee:</b> mehrere freie Badeplätze, z. B. an der Point (Überfahrtweg 1) oder der Badeplatz Seerose in Bad Wiessee' + q2(*SV_TE) + '.',
]))
b.append(BOX('<b>Tipp:</b> Der Spitzingsee bleibt auch im Hochsommer eher kühl (siehe oben). Langsam reingehen statt erhitzt hineinspringen – und mit Kindern im flachen Bereich bleiben.'))
limno = (b, q2)

# ---------------- MOORE ----------------
q3 = q
LTM = ('Bayerischer Landtag – Drucksache 18/4536: Moore und Moorrenaturierung in Oberbayern (PDF)', 'https://www1.bayern.landtag.de/www/ElanTextAblage_WP18/Drucksachen/Schriftliche%20Anfragen/18_0004536.pdf')
LFUM = ('LfU Bayern – Moore', 'https://www.lfu.bayern.de/natur/moore/index.htm')
LTA = ('Bayerischer Landtag – Schriftliche Anfrage zu Mooren, Drucksache 19/9645 (PDF)', 'https://www.bayern.landtag.de/www/ElanTextAblage_WP19/Drucksachen/Schriftliche%20Anfragen/19_0009645.pdf')
BNM = ('Bund Naturschutz – Pressemitteilung Moorrenaturierung im Alpenraum (PDF)', 'https://bund-naturschutz.de/fileadmin/_migrated/news_uploads/PM_FA_39_08_Moore_Alpenvorland_ccalps.pdf')
LRA = ('Landkreis Bad Tölz-Wolfratshausen – Tölzer Moorachse: Moore renaturieren', 'https://www.lra-toelz.de/de/buergerservice/themen-a-z/toelzer-moorachse/')
ANLM = ('ANL – Moorrenaturierungen im Klimaschutzprogramm Bayern 2050 (Anliegen Natur 42/1, 2020, PDF)', 'https://www.anl.bayern.de/publikationen/anliegen/doc/an42121demartin_et_al_2020_klip_moore.pdf')
WAT = ('Regierung von Oberbayern – FFH-Gebiet Wattersdorfer Moor (PDF)', 'https://www.regierung.oberbayern.bayern.de/mam/dokumente/bereich5/sg51/natura2000/mpl-entwuerfe/8137_301_n_wattersdorf_rt.pdf')
b = []
b.append(H2('moore', '🌿 Moore im Landkreis Miesbach', 'Klein, aber wichtig – fürs Klima und für Spezialisten unter Pflanzen und Tieren.'))
b.append(P('Laut Moorbodenkarte des LfU gibt es im Landkreis Miesbach 33 Hochmoore mit zusammen 238 Hektar. Entwässerte Moore verursachen rund 6 Prozent der klimarelevanten Emissionen Bayerns.' + q3(*LTM)))
b.append(GRID([
 CARD('renaturierung', 'Wiedervernässung', 'so funktioniert Renaturierung',
      'Der erste Schritt ist, das Wasser im Moor zu halten: Entwässerungsgräben werden verschlossen oder verfüllt, damit die Flächen wieder nass werden.' + q3(*LRA) + q3(*ANLM),
      [('Klima', 'Ein intaktes Moor wächst nur etwa einen Millimeter im Jahr und hält den Kohlenstoff im Torf fest' + q3(*LFUM) + '. Wird es entwässert, setzt jeder Hektar Hochmoor im Jahr etwa so viel CO₂ frei wie ein Mittelklasseauto auf 20.000 Kilometern' + q3(*LTA)),
       ('Vor Ort', 'Der BN Miesbach arbeitet u. a. in den Mariensteiner Mooren' + q3(*BNM))], icon='💧'),
 CARD('wattersdorf', 'Wattersdorfer Moor', 'FFH-Gebiet · Landkreis Miesbach',
      'Im Hügelland vor den Bergen sind diese Wälder etwas Besonderes: Sie sind gut ausgeprägt und gehen fast unberührt ineinander über.' + q3(*WAT), [], icon='🌲'),
]))
LSG = ('Landkreis Miesbach: Entwurf Verordnung LSG „Spitzingsee und Umgebung“ (2. Auslegung, PDF)', 'https://www.landkreis-miesbach.de/media/custom/2823_6641_1.PDF?1763630337')
LSGB = ('Landkreis Miesbach: Gebietsbeschreibung LSG „Schutz des Spitzingsee und Umgebung“ (PDF)', 'https://www.landkreis-miesbach.de/media/custom/2823_6168_1.PDF?1751557274')
SPI = ('waldwissen.net: Die Spirke – eine bedrohte Moorspezialistin (Latschen- und Spirkenfilze)', 'https://www.waldwissen.net/de/lebensraum-wald/baeume-und-waldpflanzen/nadelbaeume/die-spirke-eine-bedrohte-moorspezialistin')
b.append(H2('spitzing', '💧 Moore direkt am Spitzingsee', 'Man läuft oft daran vorbei, ohne es zu merken.'))
b.append(P('Am Nordwestufer des Spitzingsees, an der Mündung des Firstgrabens, nennt der Verordnungsentwurf zum Landschaftsschutzgebiet als schutzwürdige Biotope Uferröhricht, Großseggenriede mit Zwischenmoorarten, Braunseggensumpf und Hochmoor.' + q3(*LSG)))
b.append(P('Als landesweit bedeutsam beschreibt der Landkreis die Rote Valepp südlich des Sees mit den angrenzenden Flach- und Hochmoorlebensräumen.' + q3(*LSGB) + q3(*LSG)))
b.append(P('Typisch für Moore in den Bergen sind Latschen- und Spirkenfilze: Die Spirke kann mit Adventivwurzeln mit dem wachsenden Hochmoor mitwachsen; Spirkenfilze gelten als Endstadium naturnaher Moore.' + q3(*SPI)))
b.append(BOX('Moore sind trittempfindlich: auf Wegen und Stegen bleiben, Hunde anleinen. Welche Pflanzen in feuchten Lagen am Spitzing wachsen, steht in der <a href="/content/botanik/index.html">Pflanzenwelt</a>.'))
moore = (b, q3)

# ---------------- FORST ----------------
q4 = q
BWP = ('Bergwaldprojekt – Dossier Schliersee (PDF)', 'https://www.bergwaldprojekt.de/sites/default/files/2026-03/Dossier_Schliersee_Bergwaldprojekt.pdf')
N2K = ('BaySF – Natura-2000-Gebiete im Forstbetrieb Schliersee (Stand 01.12.2025, PDF)', 'https://www.baysf.de/index.php/system/files/doc/natura-2000-schliersee.pdf')
BWR = ('LWF aktuell 1/2019 – Die Bergwaldrichtlinie der BaySF (PDF)', 'https://lfl.bayern.de/mam/cms04/waldbau-bergwald/dateien/a120_bergwaldrichtlinie_baysf.pdf')
JVS = ('Jahrbuch Verein zum Schutz der Bergwelt 72 (2007): Staatswald im Hochgebirge (PDF)', 'https://www.zobodat.at/pdf/Jb-Verein-Schutz-Bergwelt_72_2007_0133-0140.pdf')
KTM = ('Merkur – Landschaftsschutz: Kreistag schlägt gemeinsam neuen Weg ein (21.10.2026)', 'https://www.merkur.de/lokales/region-miesbach/miesbach-ort29062/landschaftsschutz-kreistag-schlaegt-gemeinsam-neuen-weg-ein-94552401.html')
LSG = ('Landkreis Miesbach – Verordnung LSG „Spitzingsee und Umgebung“ (Entwurf, PDF)', 'https://www.landkreis-miesbach.de/media/custom/2823_6641_1.PDF?1763630337')
b = []
b.append(H2('bergwald', '🌲 Bergwald ist Schutzwald', 'Am Spitzing geht es im Wald weniger um Holz als um Schutz vor Lawinen, Steinschlag und Erosion.'))
b.append(P('Im Hochgebirge ist mehr als zwei Drittel des Staatswalds per Gesetz Schutzwald – er hält Lawinen, Steinschlag und Muren von Dörfern, Straßen und Menschen ab.' + q4(*BWR)
           + ' Der Hochgebirgswald liefert nur gut 7 % des geplanten Holzeinschlags der BaySF.' + q4(*JVS)))
b.append(GRID([
 CARD('forstbetrieb', 'Forstbetrieb Schliersee', 'Bayerische Staatsforsten',
      'Der Forstbetrieb reicht vom Voralpenland bis in die Kalkalpen und ist vor allem mit der Sanierung der Schutzwälder betraut.' + q4(*BWP),
      [('Natura 2000', 'Er ist an 10 FFH-Gebieten und einem Vogelschutzgebiet mit rund 14.680 ha beteiligt – etwa 43 % seiner Fläche' + q4(*N2K)),
       ('Bergwaldprojekt', 'Freiwillige arbeiten seit 2006 im Forstbetrieb, bauen Steige und pflegen den Wald' + q4(*BWP))], icon='🌲'),
 CARD('lsg', 'Landschaftsschutzgebiet', '„Spitzingsee und Umgebung“',
      'Der Landkreis Miesbach ordnet seine Landschaftsschutzgebiete neu. Im Entwurf von Ende 2025 umfasst dieses Gebiet rund 3.234 ha mit Spitzingsee, Roter Valepp und den Bergen und Almen ringsum.' + q4(*LSG) + ' Im Oktober 2026 hat der Kreistag entschieden, die Gebiete neu zuzuschneiden und in Zonen zu teilen.' + q4(*KTM), [], icon='📜'),
]))
b.append(P('Welche Baumarten den Bergmischwald bilden, steht in der <a href="/content/botanik/index.html#bergwald">Pflanzenwelt</a>; welche Tiere darin leben, in der <a href="/content/fauna/index.html">Tierwelt</a>.'))

# ---- Der Wald ist krank – damals und heute (17.12.2026) ----
import wald_daten
UBA80 = ('Umweltbundesamt – Umweltgeschichte: 1980, Waldsterben', 'https://www.umweltbundesamt.de/geschichte-umwelt/1980?parent=81789')
LWFS = ('LWF aktuell – Stoffeinträge an den Waldklimastationen (Wachtveitl, PDF)', 'https://www.lwf.bayern.de/mam/cms04/boden-klima/dateien/a155_s4-7_wachtveitl.pdf')
WZE = ('StMELF – Waldzustandserhebung und Waldbericht 2026: Ergebnisse im Vergleich zum Vorjahr', 'https://www.stmelf.bayern.de/wald/waldschutz/waldbericht-und-kronenzustandserhebung-waldzustand-in/index.html')
EPD = ('Sonntagsblatt (epd) – Waldbericht 2026: Jeder zweite Baum in Bayern deutlich geschädigt (09.12.2026)', 'https://www.sonntagsblatt.de/artikel/epd/waldbericht-naturschuetzer-fordern-mehr-foerster-bayern')
WZW = ('waldwissen.net – Waldzustandserhebung 2025 in Bayern', 'https://www.waldwissen.net/de/technik-und-planung/waldinventur/waldzustandserhebung-2025')
BKS = ('LWF kompakt – Buchdrucker-Schadgeschehen wandert gen Süden (PDF)', 'https://lwf.bayern.de/mam/cms04/wissenstransfer/dateien/a157_s28_kompakt-kiesel+fruehbrodt.pdf')
BKD = ('Schwäbische Zeitung (dpa) – Mit Duft-Fallen den Borkenkäfer aufspüren', 'https://www.schwaebische.de/regional/bayern/mit-duft-fallen-den-borkenkaefer-aufspueren-4504736')
FGM = ('AELF Holzkirchen – Forstliches Gutachten 2024, Hochwild-Hegegemeinschaft Miesbach (PDF)', 'https://aelf-hk.bayern.de/mam/cms10/aelf-hk/forstwirtschaft/dateien/hg_87__hhg_806__miesbach_-_gutachten_2024.pdf')
FGP = ('Bayerische Staatsregierung – Pressemitteilung zum Forstlichen Gutachten 2024 (27.11.2024)', 'https://www.bayern.de/pdf/printpdf.php?id=163746')
b.append(H2('waldkrank', '🩺 „Der Wald ist krank“ – damals und heute', 'Eine alte Tafel – und was davon heute noch gilt.'))
b.append('<figure style="margin:10px 0 14px;"><img src="/images/wald-ist-krank-tafel.jpg" alt="Alte Infotafel „Der Wald ist krank“ des Naturparks Rothaargebirge mit Schaubild zur Entstehung neuartiger Waldschäden" loading="lazy" width="1186" height="722" style="width:100%;height:auto;border-radius:12px;display:block;border:1px solid #e5e7eb;">'
         '<figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Infotafel des Naturparks Rothaargebirge, im Wald bei Winterberg (Sauerland) fotografiert. Foto: Fatih Özhan. Die Tafel stammt nicht vom Spitzing, das Thema betrifft aber jeden Bergwald.</figcaption></figure>')
b.append(P('Die Tafel spricht von „neuartigen Waldschäden“, die seit Mitte der 1970er in ganz Mitteleuropa auffielen. Bei der Fichte nennt sie eine lichte Krone („Lametta-Effekt“) und Angsttriebe, bei der Buche vergilbte Blätter und frühen Laubfall. Als Belastung zählt sie nicht nur Luftschadstoffe auf, sondern auch Trockenheit, Hitze, Sturm, Frost, Insekten und Pilze.'))
b.append(P('Damals stand die Luft im Mittelpunkt: Anfang der 1980er galten säurebildende Abgase, die als „saurer Regen“ niedergingen, als Hauptursache.' + q4(*UBA80)
           + ' Danach wurde gehandelt. Die Bayerische Landesanstalt für Wald und Forstwirtschaft (LWF) stellt heute fest, dass Luft und Regen deutlich sauberer sind als vor 35 Jahren, Stoffeinträge aber weiter eine Rolle spielen.' + q4(*LWFS)
           + ' Das Waldsterben von damals ist also nicht einfach „ausgefallen“ – Warnen und Handeln haben gewirkt.'))
b.append(P('<b>Heute</b> stehen die anderen Punkte der Tafel vorne: Trockenheit, Hitze und Schädlinge. 2026 ging es dem Wald in Bayern deutlich schlechter als im Jahr davor: Der mittlere Nadel- und Blattverlust stieg von 26,2 auf 29,3 %, bei den Laubbäumen von 23,2 auf 29,2 %.' + q4(*WZE)
           + ' Jeder zweite Baum gilt als deutlich geschädigt, auch Fichte und Tanne haben mehr Nadeln verloren.' + q4(*EPD) + ' Das Schaubild zeigt die beiden Jahre davor: Von 2024 auf 2025 sank der Anteil deutlich geschädigter Fichten leicht, bei der Tanne, der wichtigsten Mischbaumart im Bergwald, stieg er stark.' + q4(*WZW)))
b.append(wald_daten.KRONEN)
b.append(P('Beim <b>Borkenkäfer</b> war 2023 ein Katastrophenjahr mit rund 6,3 Millionen Festmetern Schadholz in Bayern; 2025 waren es um die 1,9 Millionen.' + q4(*BKD)
           + ' Die LWF beobachtet aber, dass sich die Hauptschadgebiete nach Süden verlagern.' + q4(*BKS)))
b.append(P('<b>Im Landkreis Miesbach</b> kommt ein zweites Problem hinzu: Wild frisst die jungen Bäume. Im Gebiet der Hochwild-Hegegemeinschaft Miesbach sind rund 62 % des Waldes Schutzwald. Damit er seine Aufgabe erfüllt, braucht es einen Bergmischwald aus Fichte, Tanne, Buche und Bergahorn. Das Forstliche Gutachten 2024 stuft den Verbiss als „zu hoch“ ein und empfiehlt, deutlich mehr zu schießen.' + q4(*FGM)
           + ' Auch die Forstministerin nannte den Bergwald bei der Vorstellung der Gutachten ein Sorgenkind.' + q4(*FGP)))
b.append(wald_daten.VERBISS)
S2 = ('Copernicus – Sentinel-2 (ESA), Erdbeobachtung mit 10 m Auflösung', 'https://sentiwiki.copernicus.eu/web/sentinel-2')
ES = ('Element 84 – Earth Search: frei abrufbarer Sentinel-2-Katalog', 'https://element84.com/earth-search/')
OSMW = ('OpenStreetMap – eingetragene Waldflächen (© OpenStreetMap-Mitwirkende, ODbL)', 'https://www.openstreetmap.org/copyright')
b.append(P('<b>Und von oben?</b> Für vier Waldgebiete in der Umgebung – Brecherspitz, Bodenschneid, das Josefstal mit den Wasserfällen bis Neuhaus und die Hänge zwischen Rottach-Egern und Wallberg – sind alle wolkenfreien Sommeraufnahmen des Satelliten Sentinel-2 von 2018 bis 2026 ausgewertet. '
           'Gemessen wird der Grünwert NDVI: Gesunde, dicht benadelte oder belaubte Kronen werfen viel nahes Infrarot zurück und schlucken rotes Licht, der Wert ist dann hoch. Braune, kahle oder abgestorbene Kronen drücken ihn nach unten.' + q4(*S2) + q4(*ES)
           + ' Als Wald zählen nur Flächen, die in OpenStreetMap als Wald eingetragen sind; Almwiesen, Felsen und Wege fallen heraus.' + q4(*OSMW)))
b.append(wald_daten.satlinie())
b.append(P('<b>Was die Kurven zeigen:</b> In allen vier Gebieten liegt der Sommerwert zwischen 0,84 und 0,89, und das von 2018 bis 2026 ohne klaren Abwärtstrend. Die Schwankungen von Jahr zu Jahr sind klein, ähnlich groß wie das, was schon Aufnahmetag, Sonnenstand und Wetter ausmachen.'))
b.append(BOX('<b>Heißt das: alles gesund?</b> Nein. Der Satellit sieht ein Gebiet von mehreren Quadratkilometern als Mittelwert. Ein Käfernest mit ein paar Dutzend Fichten geht darin unter, und in dichtem Wald steigt der Grünwert ab einem Punkt kaum noch weiter („Sättigung“). '
             'Die Kurven sagen also: Großflächig ist der Bergwald von oben bisher nicht sichtbar braun geworden. Wie es den einzelnen Bäumen geht, zeigen die Erhebungen am Boden weiter oben.', '#f1f5f9', '#64748b'))
b.append(BOX('<b>Was du tun kannst</b><br>'
             '• Auf den Wegen bleiben und eingezäunte Pflanzflächen nicht betreten – dort wächst der Schutzwald von morgen.<br>'
             '• Wild in Ruhe lassen, vor allem im Winter, und Hunde an die Leine nehmen. Mehr dazu in der <a href="/content/fauna/index.html">Tierwelt</a>.<br>'
             '• Selbst anpacken: Beim Bergwaldprojekt arbeiten Freiwillige seit 2006 im Forstbetrieb Schliersee.' + q4(*BWP)))
forst = (b, q4)

for pfad, titel, h1, intro, hero, nav, (body, qq), desc, crumb in [
    ('content/limnologie/index.html', 'Wassertemperatur und Eis: Spitzingsee, Schliersee, Tegernsee', '💧 Seen: Baden, Wassertemperatur und Eis', 'Wo man baden kann, wie warm und wie sauber das Wasser ist – und wie die Seen funktionieren: warum der Spitzingsee früh zufriert und wie der Tegernsee mit der ersten Ringkanalisation der Welt gerettet wurde. Der aktuelle Messwert vom Schliersee steht bei den <a href="/content/werkzeuge/index.html#wz-seetemp">Werkzeugen</a>.',
     FIG('spitzingsee-perfekt.jpg', 'Spitzingsee', 'Der Spitzingsee auf 1.084 m.'),
     [('seen', '💧 Seen'), ('eis', '❄️ Eis'), ('seetemp', '🌡️ Temperatur'), ('baden', '🏊 Baden'), ('quellen', '📚 Quellen')], limno,
     'Wie warm Spitzingsee, Schliersee und Tegernsee werden, wann der Spitzingsee zufriert und wo man baden kann. Mit Messwerten, Wasserqualität und Quellen.', 'Seen & Baden'),
]:
    body.append(qq.liste())
    seite(pfad, titel, h1, intro, hero, nav, ''.join(body), desc, crumb, WEITER)

import affiliate_inject; affiliate_inject.main()

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()

# ---------- Natur am Spitzing: Geologie + Moore + Bergwald auf einer Seite ----------
gb, _ = geologie; mb, _ = moore; fb, _ = forst
body = list(gb) + list(mb) + list(fb) + [q.liste()]
seite('content/natur/index.html', 'Natur am Spitzing: Gestein, Moore & Bergwald', '🌿 Natur am Spitzing',
      'Drei Gesteinswelten auf wenigen Kilometern, die Moore am Spitzingsee und an der Roten Valepp, und warum der Wald hier vor allem Schutzwald ist – mit Fach- und Amtsquellen.',
      FIG('ausblick-von-der-obere-firstalm-auf-den-brecherspitz.jpg', 'Blick von der Oberen Firstalm auf den Brecherspitz', 'Blick von der Oberen Firstalm zum Brecherspitz.'),
      [('zonen', '🪨 Gestein'), ('eiszeit', '🧊 Eiszeit'), ('moore', '🌿 Moore'), ('spitzing', '💧 Am Spitzingsee'), ('bergwald', '🌲 Bergwald'), ('waldkrank', '🩺 Wald ist krank'), ('quellen', '📚 Quellen')],
      ''.join(body),
      'Natur am Spitzingsee mit Quellen: Molasse, Flysch, Kalkalpen und Kössener Mergel, Eiszeit, 33 Hochmoore im Landkreis Miesbach, Moore an der Roten Valepp, Schutzwald und Forstbetrieb Schliersee, Waldschäden damals und heute (Borkenkäfer, Verbiss).',
      'Natur am Spitzing', WEITER)
