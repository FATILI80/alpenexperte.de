#!/usr/bin/env python3
"""Kultur & Geschichte (content/kultur_geschichte/index.html) – Herrschaft, Kirchen, Bergbau, Bahn, Skigeschichte, Kunst. Nur belegte Angaben."""
import sys; sys.path.insert(0, 'routing')
from kern import Q, CARD, seite, H2, P, BOX, GRID, FIG

q = Q()
BW = ('Burgenwelt – Burg Hohenwaldeck (PDF)', 'https://www.burgenwelt.org/deutschland/hohenwaldeck/burgenwelt-hohenwaldeck-deutschland.pdf')
AHS = ('Ancient History Sites – Burg Hohenwaldeck', 'https://www.ancient-history-sites.com/sites/burg-hohenwaldeck/')
HAB = ('Historischer Atlas von Bayern – Landgericht Aibling und Reichsgrafschaft Hohenwaldeck (1967, PDF)', 'https://www.geschichte-bayerns.de/files/repo/kblg/hab-ai/kblg.hab.ai.17/HAB-AI-17_Andrelang_1967.pdf')
KOM = ('Komoot – Schloss Maxlrain (Geschichte)', 'https://www.komoot.com/ko-kr/highlight/4007895')
WZ = ('Wikipedia – Johann Baptist Zimmermann', 'https://en.wikipedia.org/wiki/Johann_Baptist_Zimmermann')
WS = ('Wikipedia – Schliersee', 'https://wikipedia.com/wiki/Schliersee')
GACS = ('Google Arts & Culture / ZI – Schliersee, St. Sixtus (Caspar Glasl, 1712/1714)', 'https://artsandculture.google.com/asset/schliersee-catholic-parish-church-st-sixtus-caspar-glasl/1gHRBS2ftEfqBw')
ADS = ('ADAC – St.-Sixtus-Kirche Schliersee', 'https://maps.adac.de/poi/st-sixtus-kirche-gemeinde-schliersee')
TBI = ('tourispo – Wallfahrtskapelle Birkenstein', 'https://tourispo.de/sehenswuerdigkeit/wallfahrtskapelle-maria-himmelfahrt.html')
WAR = ('Warburg Institute – Birkenstein, Geschichte der Wallfahrt', 'https://iconographic.warburg.sas.ac.uk/object-wpc-wid-ebbo')
IGW = ('ich-geh-wandern – Birkenstein (Weihe 1786)', 'https://www.ich-geh-wandern.de/breitensteiner-fensterl-runde-ueber-kesselalm-und-schwaigeralm')
RE = ('dewiki – Rottach-Egern', 'https://dewiki.de/Lexikon/Rottach-Egern')
ADL = ('ADAC – St. Laurentius Rottach-Egern', 'https://maps.adac.de/poi/st-laurentius-rottach-egern')
WVF = ('Wikivoyage – Friedhöfe in Deutschland (Egerner Friedhof)', 'https://de.wikivoyage.org/wiki/Friedh%C3%B6fe_in_Deutschland')
LPG = ('Literaturportal Bayern – Emil und Ludwig Ganghofer (PDF)', 'https://www.literaturportal-bayern.de/images/lpbplaces/2021/TELITO_Emil_und_Ludwig_Ganghofer.pdf')
HAU = ('Wikipedia – Hausham', 'https://en.wikipedia.org/wiki/Hausham')
BWH = ('dewiki – Bergwerk Hausham', 'https://dewiki.de/Lexikon/Bergwerk_Hausham')
GEO = ('Geologica Bavarica 73 – Die oberbayerische Pechkohle (1975, PDF)', 'https://www.stmwi.bayern.de/fileadmin/user_upload/stmwi/Energie/Bodensch%C3%A4tze/1975-Die_oberbayerische_Peckkohle_Geologica_Bavarica_Nr_73.pdf')
HKS = ('Wikipedia – Holzkirchen station', 'https://en.wikipedia.org/wiki/Holzkirchen_station')
WMS = ('Waymarking – Bahnhof Schliersee', 'https://www.waymarking.com/waymarks/wm10RKJ_Schliersee_Station_Schliersee_Bavaria_DE')
BYZ = ('Wikipedia – Bayrischzell', 'https://www.wikipedia.org/wiki/Sudelfeld')
WV = ('Wikivoyage – Schliersee', 'https://de.wikivoyage.org/wiki/Schliersee')
OGM = ('Tegernseer Tal Tourismus – Olaf Gulbransson Museum', 'https://www.tegernsee.com/en/a-olaf-gulbransson-museum-tegernsee')
MIB = ('museen-in-bayern.de – Olaf Gulbransson Museum', 'https://museen-in-bayern.de/en/museums/museum-details/olaf-gulbransson-museum-tegernsee')
ADG = ('ADAC – Olaf Gulbransson Museum', 'https://maps.adac.de/poi/olaf-gulbransson-museum-stadt-tegernsee')
DLS = ('Bayerisches Landesamt für Denkmalpflege – Denkmalliste Markt Schliersee (D-1-82-131-17, PDF)', 'https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_182131.pdf')
WVS = ('Wikivoyage – Schliersee (Markt seit 1919)', 'https://de.wikivoyage.org/wiki/Schliersee')
ITB = ('Italia.it – Barberino Tavarnelle (Zusammenlegung 2019)', 'https://www.italia.it/de/toskana/florenz/barberino-tavarnelle')
ITA = ('inItaly – Barberino Tavarnelle und Schliersee: 40 Jahre Partnerschaft (19.05.2026)', 'https://www.initaly.it/en/articolo/barberino-tavarnelle-e-schliersee-40-anni-di-gemellaggio-celebrati-15669')

# ---- Vorzeit bis 1504 (17.12.2026, von Fatih freigegeben) ----
KUP1 = ('Land Tirol – Tiroler Bergbau- und Hüttenmuseum Brixlegg (Fachartikel 2022, PDF)', 'https://tirol.gv.at/fileadmin/themen/kunst-kultur/museum/Museen_in_Tirol/Fachartikel_A-Z_2010-2022/Brixlegg-TirolerBergbauHuettenmuseum_OdM_08-2022_TB.pdf')
KUP2 = ('Universität Innsbruck – Ausflug in vorgeschichtliche Bergwerke (2017)', 'https://www.uibk.ac.at/de/newsroom/2017/ausflug-in-vorgeschichtliche-bergwerke/')
FEN = ('Wikipedia – Fentbach-Schanze (Bodendenkmal D-1-8136-0028)', 'https://de.wikipedia.org/wiki/Fentbach-Schanze')
FEN2 = ('Fassbinder & Irlinger: Die Fentbachschanze – Keltisches Oppidum im Voralpenland (BLfD 1996)', 'https://www.geophysik.uni-muenchen.de/en/research/publications/1489')
GMU = ('Hoppe: Ein bronzezeitlicher Gefäßfund von Finsterwald, Gmund (Das archäologische Jahr in Bayern)', 'https://journals.ub.uni-heidelberg.de/index.php/blfdajb/article/view/107197/102485')
HOF = ('Gemeinde Aying – Ein raetischer Meilenstein der Römer im Hofoldinger Forst (PDF)', 'https://aying.de/wp-content/uploads/2018/05/Raetischer-Meilenstein.pdf')
PON = ('Wikipedia – Rosenheim (Pons Aeni)', 'https://en.wikipedia.org/wiki/Rosenheim')
LFU56 = ('LfU – Kulturlandschaftsraum Tegernseer Tal und Isarwinkel (PDF)', 'https://www.lfu.bayern.de/natur/kulturlandschaft/gliederung/doc/56.pdf')
KTG = ('Abtei Tegernsee (Lexikonartikel, nach Wikipedia)', 'https://de-academic.com/dic.nsf/dewiki/25992')
KTL = ('University of Leeds Library – Tegernsee Abbey', 'https://library.leeds.ac.uk/special-collections/collection/1949')
RUO = ('Bayerische Staatsbibliothek – Clm 19486, Ruodlieb (Beschreibung)', 'https://biblissima.demo.logilab.fr/en/ark:/43093/mdata0ca99dae1afc6c4bdd7d381a263c986cbe78492f')
LIE = ('bavarikon – Ludus de Antichristo / Tegernseer Liebesgruß (Clm 19411, Digitalisat)', 'https://www.bavarikon.de/object/bav:BSB-CMS-0000000000004601')
LIE2 = ('bavarikon – BSB Clm 19411 (Handschrift)', 'https://www.bavarikon.de/object/bav:BSB-HSS-00000BSB00008249?lang=en')
LIE3 = ('Wikipedia – Tegernsee love letters', 'https://en.wikipedia.org/wiki/Tegernsee_love_letters')
OEL1 = ('Literaturportal Bayern / TELITO – Tegernsee: St. Quirinus (PDF)', 'https://relaunch.literaturportal-bayern.de/images/lpbplaces/2021/TELITO_StQuirinus.pdf')
OEL2 = ('Krumm: Beziehungen südbayerischer Klöster zum Bergbau (GeoSphere Austria, PDF)', 'https://opac.geologie.ac.at/ais312/dokumente/BR0041_129_A.pdf')
OEL3 = ('v. Kobell: Ueber das Erdöl von Tegernsee (Bayer. Akademie der Wissenschaften, 1835, PDF)', 'https://publikationen.badw.de/de/003082746/003082746.pdf')
T1504 = ('Tiroler Landesarchiv – Tirol und die Ereignisse des Jahres 1504 (PDF)', 'https://www.tirol.gv.at/fileadmin/themen/kunst-kultur/landesarchiv/downloads/tirol-1504.PDF')
GLZ = ('Literaturportal Bayern / TELITO – Tegernsee: Poetische Glanzlichter (PDF)', 'https://relaunch.literaturportal-bayern.de/images/lpbplaces/2021/TELITO_Poetische_Glanzlichter.pdf')
UWI = ('Universität Wien – Masterarbeit Urgeschichte zum Tegernsee (PDF)', 'https://services.phaidra.univie.ac.at/api/object/o:1352162/download')
WBS = ('Wikipedia – Brecherspitz (erste Erwähnung 1078–1080)', 'https://de.wikipedia.org/wiki/Brecherspitz')
GRZ = ('Archivportal-D – Grenzstreitigkeiten zwischen Tirol und Bayern wegen Almen des Klosters Tegernsee (BayHStA)', 'https://www.archivportal-d.de/item/PXEXXMLPIC2CLC65KABHPYBLEFTFERSU')
b = []
b.append(H2('vorzeit', '📜 Von der Steinzeit bis 1504', 'Was man wirklich weiß – mit Fundberichten, Handschriften und Archivakten.'))
b.append(P('Eines vorweg: Der Landkreis Miesbach gilt als archäologisch wenig erforscht' + q(*UWI) + ', und unsere Berge lagen meist am Rand der großen Geschichte. Umso spannender sind die Spuren, die es gibt.'))
b.append(GRID([
 CARD('steinzeit', 'Steinzeit-Jäger an der Rotwand', 'frühe Mittelsteinzeit',
      'Am Sattel zwischen Tanzeck und Rauhkopf und am Soinsee fanden sich drei Steingeräte aus der ältesten Phase der Mittelsteinzeit. Mehr in der <a href="/content/kultur_geschichte/spitzing-chronik.html#zeitleiste">Spitzing-Chronik</a>.', [], icon='🪨'),
 CARD('kupfer', 'Kupfer aus dem Inntal', 'ab etwa 2200 v. Chr.',
      'Gleich hinter unseren Bergen, bei Brixlegg und Schwaz, wurde schon in der frühen Bronzezeit Kupfer abgebaut; die erste Blütezeit lag zwischen 1200 und 700 v. Chr.' + q(*KUP1)
      + ' Archäologen der Uni Innsbruck sprechen von einem regelrechten „Industriegebiet“, manche Gruben sind bis heute erhalten.' + q(*KUP2), [], icon='⛏️'),
 CARD('kelten', 'Eine Keltenstadt im Landkreis', 'Fentbach-Schanze bei Weyarn',
      'Zwischen Mangfall und Moosbach liegt ein keltisches Oppidum. Als Bodendenkmal ist es als „Oppidum der Spätlatènezeit sowie Siedlung der Bronzezeit“ eingetragen.' + q(*FEN) + q(*FEN2)
      + ' Auch bei Finsterwald (Gmund) kamen 1988/89 Scherben eines bronzezeitlichen Gefäßes zutage.' + q(*GMU), [], icon='🛡️'),
 CARD('roemer', 'Die Römer: knapp vorbei', '1.–5. Jahrhundert n. Chr.',
      'Durch den Hofoldinger Forst zieht sich auf rund sieben Kilometern eine römische Reichsstraße, an der ein Meilenstein die Entfernung nach Augsburg angab.' + q(*HOF)
      + ' Am Inn bei Rosenheim sicherte die Station „Pons Aeni“ eine wichtige Straßenkreuzung.' + q(*PON)
      + ' Im Tegernseer Tal selbst gibt es nur wenige Römerfunde.' + q(*LFU56), [], icon='🏛️'),
 CARD('kloster', 'Kloster Tegernsee', '8.–10. Jahrhundert',
      'Um die Mitte des 8. Jahrhunderts gründeten die Brüder Adalbert und Otkar das Kloster; Schutzpatron ist der römische Märtyrer Quirinus. Ungarneinfälle und die Enteignungen unter Herzog Arnulf (907–937) setzten ihm schwer zu; 978 wurde es unter Kaiser Otto II. als Reichsabtei neu gegründet.' + q(*KTG)
      + ' Danach wurde es zu einem Zentrum von Bildung und Kultur.' + q(*KTL), [], icon='⛪'),
 CARD('handschriften', 'Die Schreibstube', '11.–12. Jahrhundert',
      'In Tegernsee entstand um die Mitte des 11. Jahrhunderts der lateinische Versroman „Ruodlieb“ – die erhaltene Handschrift ist vermutlich das korrigierte Original des Dichters.' + q(*RUO)
      + ' In der Handschrift Clm 19411 stehen das Drama vom Antichrist und die Zeilen „Dû bist mîn, ich bin dîn … verlorn ist das slüzzelîn“, das älteste bekannte deutsche Liebesgedicht.' + q(*LIE) + q(*LIE3) + q(*GLZ),
      [('Selbst ansehen', 'Die Seiten sind bei der Bayerischen Staatsbibliothek digitalisiert' + q(*LIE2))], icon='📜'),
 CARD('spizzinch', '1078: Der „Berg Spitzing“', '11. Jahrhundert',
      'Zwischen 1078 und 1080 taucht in einer Grenzbeschreibung des Hochstifts Freising ein „mons Spizzinch“ auf – so hieß damals die heutige Brecherspitz. Von ihr hat das ganze Spitzinggebiet seinen Namen.' + q(*WBS), [], icon='🏔️'),
 CARD('erdoel', 'Erdöl am Tegernsee', '15. Jahrhundert',
      'Der Legende nach bemerkte 1430 (oder 1441) ein Mönch im Boot bei St. Quirin einen schlierigen Streifen auf dem Wasser.' + q(*OEL1)
      + ' Das Kloster nutzte das „Quirinus-Öl“ aus natürlichen Erdölaustritten seit 1441 als Heilmittel.' + q(*OEL2)
      + ' 1835 untersuchte der Mineraloge Franz von Kobell das Öl für die Akademie der Wissenschaften.' + q(*OEL3), [], icon='🛢️'),
 CARD('grenze', '1504: Die Grenze rückt heran', 'Unterinntal',
      '1504 wurden die Gerichte Kitzbühel, Kufstein und Rattenberg im Unterinntal von Bayern abgetrennt und kamen zu Tirol.' + q(*T1504)
      + ' Auch um Almen des Klosters Tegernsee gab es Grenzstreit zwischen Bayern und Tirol – die Akten liegen im Bayerischen Hauptstaatsarchiv.' + q(*GRZ), [], icon='🗺️'),
]))
b.append(BOX('<b>Fund entdeckt?</b> Nichts ausgraben oder mitnehmen. Fundstelle fotografieren, Lage notieren und dem Bayerischen Landesamt für Denkmalpflege melden.'))
b.append(H2('herrschaft', '🏰 Herrschaft Hohenwaldeck', 'Schliersee war über Jahrhunderte keine bayerische Gemeinde, sondern Teil einer eigenen Reichsherrschaft.'))
b.append(GRID([
 CARD('hohenwaldeck', 'Burgruine Hohenwaldeck', 'über Fischhausen · 209 m über dem See',
      'Die Burg ist eine Gründung der Waldecker, deren Stammburg Altenwaldeck bei Irschenberg war; sie liegt 209 m über dem Schliersee.' + q(*BW),
      [('Zugang', 'Wanderweg W6 ab der Minigolfanlage, etwa 45 Minuten; von Fischhausen steil in rund 20 Minuten' + q(*BW)),
       ('Ende', 'Die Herrschaft bestand als eigene Einheit bis 1734 und kam dann an Kurbayern' + q(*AHS))], icon='🏰'),
 CARD('reichsgrafschaft', 'Reichsgrafschaft', 'bis 1734',
      'Die Reichsgrafschaft Hohenwaldeck umfasste mit dem Gericht Miesbach auch das Gebiet um Schliersee; der Historische Atlas von Bayern behandelt sie als eigenen Band.' + q(*HAB),
      [('Maxlrainer', 'Nach dem Tod des letzten Maxlrainers 1734 ging dessen Eigenbesitz an den Reichsgrafen Max von Rheinstein-Tattenbach' + q(*KOM)),
       ('Mehr', 'Klostergründung 779 und Umzug des Stifts nach München 1495: siehe <a href="/content/regional/index.html#schliersee">Region</a>')], icon='📜'),
]))

b.append(H2('kirchen', '⛪ Kirchen & Wallfahrten', 'Barock, Rokoko und eine Loreto-Kapelle – drei Kirchen, die man gesehen haben sollte.'))
b.append(GRID([
 CARD('sixtus', 'St. Sixtus, Schliersee', '1712–1714 · Caspar Glasl',
      'Die Pfarrkirche wurde 1712–1714 von Caspar Glasl neu gebaut.' + q(*GACS) + ' Stuck und Fresken schuf 1714 Johann Baptist Zimmermann.' + q(*WZ),
      [('Ausstattung', 'Gnadenstuhl von Erasmus Grasser, Werke von Jan Polack' + q(*WS)),
       ('Bei Schliersee', 'Gotische Kapelle St. Georg auf dem Weinberg aus dem 14. Jahrhundert mit Barockaltar von 1624' + q(*WS))], icon='⛪'),
 CARD('birkenstein', 'Wallfahrt Birkenstein', 'Fischbachau · 1710',
      'Die Wallfahrtskapelle ist eine Nachbildung des „Heiligen Hauses“ von Nazareth bzw. Loreto und wurde 1710 erbaut; seit 1673 wird hier eine spätmittelalterliche Marienstatue verehrt.' + q(*TBI),
      [('Grundstein', '1710 durch den Propst von Fischbachau' + q(*WAR)),
       ('Weihe', '1786 durch Fürstbischof Ludwig Joseph von Welden' + q(*IGW))], icon='🕯️'),
 CARD('laurentius', 'St. Laurentius, Egern', 'Rottach-Egern · 1466',
      'Die Kirche wurde 1111 erstmals erwähnt, 1466 spätgotisch erweitert und ab 1670 barock ausgestaltet.' + q(*RE),
      [('Friedhof', 'Auf dem Friedhof liegen Ludwig Thoma und Ludwig Ganghofer' + q(*ADL) + ' – mehr unter <a href="#kunst">Kunst & Literatur</a>')], icon='🔔'),
]))
b.append(P('Zu den Leonhardifahrten in Kreuth und Fischhausen siehe <a href="/content/almkultur/index.html#jahreslauf">Almkultur & Brauchtum</a>.'))

b.append(H2('ortsrundgang', '🏛️ Rathaus und Post – ein kurzer Gang durch Schliersee', 'Was man im Ortskern an Inschriften findet – fotografiert von uns im Dezember 2026.'))
b.append(GRID([
 CARD('rathaus', 'Rathaus – das alte Richterhaus', 'Rathausstraße 1 · Baudenkmal',
      'Das Rathaus ist das ehemalige Richterhaus. Die Denkmalliste datiert den Kern per Holzaltersbestimmung auf 1460–1484, den Dachstuhl auf 1564–1570 und die heutige Gestalt auf einen Umbau 1919/20 durch Carl Wegele.' + q(*DLS) + ' Im selben Jahr 1919 wurde Schliersee zum Markt erhoben.' + q(*WVS),
      [('In der Halle', 'Eine gemalte Inschrift nennt als Baujahr 1477 – das passt in den Zeitraum der Denkmalliste.'),
       ('Bauinschrift außen', '„Umbau des Richterhauses zu einem Rathaus durch Carl Wegele, Architekt, Miesbach, Anno Domini 1919–1920“. Das Zeichen in der Mitte deuten wir als Zirkel, Winkel und Lot – die Werkzeuge der Baumeister.'),
       ('Foto', 'Fatih Özhan, Dezember 2026')],
      img='schliersee-rathaus-bauinschrift.jpg', alt='Bauinschrift am Rathaus Schliersee: Umbau des Richterhauses zu einem Rathaus durch Carl Wegele, Architekt, Miesbach, 1919–1920', icon='🏛️'),
 CARD('wappenstein', 'Alter Wappenstein am Rathaus', 'gotische Inschrift',
      'In die Wand ist eine Steinplatte aus rotem Marmor eingelassen: oben mehrere Zeilen in gotischer Schrift, darunter ein Wappenschild mit einem schreitenden Tier.',
      [('Was steht drauf?', 'Die stark verwitterte Inschrift konnten wir bisher nicht sicher lesen. Wer weiß, wen der Stein nennt, schreibt uns gern – wir ergänzen es mit Quelle.'),
       ('Foto', 'Fatih Özhan, Dezember 2026')],
      img='schliersee-rathaus-wappenstein.jpg', alt='Rote Marmorplatte mit gotischer Inschrift und Wappen mit schreitendem Tier am Rathaus Schliersee', icon='🪨'),
 CARD('post-festsaal', 'Post-Festsaal mit Lüftlmalerei', 'Ortsmitte Schliersee',
      'Über dem Eingang zum Festsaal: ein Mann und eine Frau in Tracht, dazwischen das bayerische Rautenwappen mit Posthorn.',
      [('Inschrift links', '„Oberer Tafernwirt 1495, später Partenhauser, Fischerliesl ‚Zur Post‘“ – so steht es an der Fassade; eine zweite Quelle für 1495 haben wir noch nicht.'),
       ('Inschrift rechts', 'Renovierung und Neubau 1978, Architekt F. Wegmann'),
       ('Foto', 'Fatih Özhan, Dezember 2026 – von der Straße aus')],
      img='schliersee-post-festsaal-fassade.jpg', alt='Fassade des Post-Festsaals in Schliersee mit Lüftlmalerei: Mann und Frau in Tracht, Rautenwappen mit Posthorn', icon='📯'),
 CARD('barberino', 'Partnergemeinde Barberino', 'Toskana · seit 1986',
      'Schliersee ist mit Barberino Val d’Elsa in der Toskana verschwistert.' + q(*WS) + ' Die Partnerschaftsurkunde im Rathaus trägt das Datum 6. September 1986.',
      [('40 Jahre', 'Im Mai 2026 feierte Barberino Tavarnelle das 40-jährige Jubiläum der Partnerschaft.' + q(*ITA)),
       ('Heute', 'Barberino Val d’Elsa gehört seit 2019 zur Gemeinde Barberino Tavarnelle.' + q(*ITB))], icon='🤝'),
]))
b.append(P('<small style="color:#4b5563;">Nicht gezeigt: die Gemälde im Rathaus (Richterhaus, Seebild mit Kühen, Porträts) und die handgeschriebene Ortschronik – die Rechte der Maler bzw. von Text und Schrift liegen nicht bei uns. Die Fakten oben stammen aus den genannten Quellen oder sind als Inschrift gekennzeichnet.</small>'))

b.append(H2('bergbau', '⛏️ Bergbau in Hausham', 'Über hundert Jahre prägte die Pechkohle das Tal zwischen Miesbach und Schliersee.'))
b.append(GRID([
 CARD('hausham', 'Kohlenbergwerk Hausham', '1860–1966',
      'Das Bergwerk wurde 1860 eröffnet, konnte gegen billigeres Öl und Steinkohle nicht bestehen und schloss 1966.' + q(*HAU),
      [('Denkmal', 'Das 1934–1935 errichtete Fördergerüst des Klenze-Schachts (Architekten Schupp und Kremmer) steht noch' + q(*BWH)),
       ('Ende der Pechkohle', 'Die Stilllegungen begannen 1966; die letzte Tonne oberbayerischer Pechkohle wurde am 31.3.1971 in Peißenberg gefördert' + q(*GEO))], icon='⛏️'),
]))
b.append(P('<a href="/content/kultur_geschichte/bergbau-hausham.html" style="font-weight:700;">→ Ausführlich: Bergwerk Hausham – Geschichte, Schächte, Grubenbrand 1921 und was heute zu sehen ist</a>'))

b.append(H2('verkehr', '🚂 Bahn & Wege', 'Die Bahn kam wegen der Kohle – und brachte die Sommerfrischler.'))
b.append(GRID([
 CARD('bahn', 'Bahn nach Schliersee', 'seit 1. August 1869',
      'Die Strecke Holzkirchen–Miesbach wurde 1868 bis Hausham und 1869 bis Schliersee verlängert.' + q(*HKS) + ' Der Bahnhof Schliersee ist seit dem 1. August 1869 in Betrieb; der Ausbau bis Hausham hing am Bergwerk.' + q(*WMS),
      [('Bayrischzell', 'Der Abschnitt Schliersee–Bayrischzell ging am 1. Oktober 1911 in Betrieb' + q(*BYZ)),
       ('Spitzkehre', 'Schliersee blieb ein Kopfbahnhof, in dem die Züge Richtung Bayrischzell wenden' + q(*WMS)),
       ('Heute', 'Anreise mit RB 55 und Bussen: <a href="/content/regional/index.html#anreise">Region – Anreise</a>')], icon='🚂'),
 CARD('ski', 'Wiege des Skisports', 'Fischhausen · ab 1891',
      'Der Münchner Buchhändler August Finsterlin kaufte 1891 den Högerhof in Fischhausen; 1902 gab es dort den ersten Skikurs, 1904 das erste Skirennen.' + q(*WV),
      [('Bockerlbahn', 'Die Waldbahn über den Spitzingsattel 1919/20: <a href="/content/regional/index.html#bockerlbahn">Region</a>')], icon='⛷️'),
]))

b.append(H2('kunst', '🎨 Kunst & Literatur', 'Am Tegernsee lebten und liegen einige der bekanntesten bayerischen Künstler.'))
b.append(GRID([
 CARD('gulbransson', 'Olaf Gulbransson', 'Karikaturist · 1873–1958',
      'Der Norweger wurde als Zeichner des Münchner „Simplicissimus“ bekannt; ihm ist seit 1966 das Museum in Tegernsee gewidmet.' + q(*OGM),
      [('Am Tegernsee', '1929 erwarb er den Schererhof' + q(*ADG)),
       ('Museum', 'Pavillon von Sep Ruf (1966), Kurgarten 5, Tegernsee' + q(*MIB))], icon='✏️'),
 CARD('egern', 'Egerner Friedhof', 'Rottach-Egern',
      'Hier ruhen u. a. Ludwig Thoma, Ludwig Ganghofer, Heinrich und Alexander Spoerl, Leo Slezak mit Familie und der Volksliedsammler Kiem Pauli.' + q(*WVF),
      [('Im Kurpark', 'Bronzegruppe von Ganghofer (1855–1920) und Thoma (1867–1921)' + q(*LPG))], icon='📚'),
]))

b.append(H2('personen', '👤 Köpfe der Region', 'Weitere Persönlichkeiten haben wir dort beschrieben, wo sie hingehören:'))
b.append(P('Wildschütz <a href="/content/regional/index.html#jennerwein">Georg Jennerwein</a>, Alpenvereinsgründer <a href="/content/regional/index.html#trautwein">Theodor Trautwein</a> (mit unserem Foto der Gedenktafel), Olympiasieger <a href="/content/regional/index.html#wasmeier">Markus Wasmeier</a>, Volksliedsammler <a href="/content/almkultur/index.html#kiem-pauli">Kiem Pauli</a> und der Gründer des ersten Trachtenvereins <a href="/content/almkultur/index.html#trachtenverein">Josef Vogl</a>.'))
b.append(q.liste())

seite('content/kultur_geschichte/index.html', 'Kultur & Geschichte rund um Schliersee und Tegernsee',
      '🏛️ Kultur & Geschichte',
      'Reichsgrafschaft Hohenwaldeck, Barockkirchen, Bergbau in Hausham, die Bahn von 1869, die Anfänge des Skisports und die Künstler am Tegernsee – mit Quellen. Neu: <a href="/content/kultur_geschichte/spitzing-chronik.html">Chronik Spitzingsee – wann die Hütten gebaut wurden</a> und die <a href="/content/kultur_geschichte/firstalm-geschichte.html">Geschichte der Firstalm</a>.',
      FIG('schliersee-see.jpg', 'Blick über den Schliersee', 'Der Schliersee – hier begann mit der Klostergründung 779 die Geschichte des Ortes.'),
      [('vorzeit', '📜 Bis 1504'), ('herrschaft', '🏰 Hohenwaldeck'), ('kirchen', '⛪ Kirchen'), ('ortsrundgang', '🏛️ Rathaus & Post'), ('bergbau', '⛏️ Bergbau'), ('verkehr', '🚂 Bahn & Ski'), ('kunst', '🎨 Kunst'), ('personen', '👤 Köpfe'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Kultur & Geschichte mit Quellen: Reichsgrafschaft Hohenwaldeck, St. Sixtus mit Zimmermann-Fresken, Birkenstein, Bergwerk Hausham 1860–1966, Bahn 1869, Skigeschichte Fischhausen, Gulbransson, Egerner Friedhof.',
      'Kultur & Geschichte', 'Weiter: <a href="/content/regional/index.html">Region</a> · <a href="/content/almkultur/index.html">Almkultur</a> · <a href="/content/almwirtschaft/index.html">Almwirtschaft</a>')

import affiliate_inject; affiliate_inject.main()

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
