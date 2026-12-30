#!/usr/bin/env python3
"""Chronik Spitzingsee: Hütten, Almen, Bahnen -> content/kultur_geschichte/spitzing-chronik.html"""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, TAB, FIG

q = Q('Stand: 30. November 2026. Jahreszahlen nach den genannten Quellen; wo Quellen voneinander abweichen, steht es dabei.')
FV = q('servus-schliersee.de: Forsthaus Valepp (erbaut 1841 unter König Max II., Außenlager des KZ Dachau, neue Pächter)', 'https://servus-schliersee.de/en/eating-out/forsthaus-valepp-2/')
FV2 = q('servus-schliersee.de: Forsthaus Valepp – Erbpacht über 99 Jahre, geplante Wiedereröffnung', 'https://servus-schliersee.de/?p=8107')
ADAC = q('ADAC Maps: Valepp – Gastwirtschaft Forsthaus Valepp seit 1841', 'https://maps.adac.de/poi/valepp-bayern')
KR = q('Hüttenalbum kreiter.info: Rotwandhaus (Böcklein-Hütte 1882, Vorgängerbau 1891, Neubau 1906/07)', 'https://www.kreiter.info/huetten/photos/rotwandhaus.htm')
WRW = q('Wikipedia: Rotwandhaus – erbaut ab Mai 1906, eingeweiht 8. September 1907', 'https://de.wikipedia.org/wiki/Rotwandhaus')
TAK = q('DAV, 150 Jahre Alpenverein: Turner-Alpen-Kränzchen (gegründet 1872, Rotwandhaus 1906)', 'https://services.alpenverein.de/geschichte/blog/portrait/turner-alpenkraenzchen-e-v/')
IDB = q('indenbergen.de: Rotwandhaus – Modernisierung 2025', 'https://www.indenbergen.de/weblog/rotwandhaus-in-den-schlierseer-bergen/')
ALH = q('DAV München & Oberland: Geschichte der Albert-Link-Hütte (Kauf 1929, Neubau zehn Jahre später, Sanierung 2014)', 'https://www.alpenverein-muenchen-oberland.de/albert-link-huette/geschichte')
ALH2 = q('DAV München & Oberland: Albert-Link-Hütte – benannt nach Albert Link (1868–1944), Skiabteilung 1913', 'https://www.alpenverein-muenchen-oberland.de/ausbildung-und-jobs/albert-link-huette-zu-verpachten/lage-technische-ausstattung-und-pachtmodell-der-albert-link-huette')
SMG = q('100 Jahre Sektion München des DAV, Band 3 (1930–1965): Neubau der Albert-Link-Hütte 1939/1940 (PDF)', 'https://bibliothek.alpenverein.de/webOPAC/02_AV-Sektionsschriften/Sektion_Muenchen/Festschriften/SektionMuenchenGeschichteBand3-1930-1965-web.pdf')
SFH = q('DAV München & Oberland: Die Geschichte der Schönfeldhütte (1919, 1923, 1929, Neubau 1949)', 'https://www.alpenverein-muenchen-oberland.de/schoenfeldhuette/geschichte')
TSH = q('DAV München & Oberland: Die Geschichte des Taubensteinhauses (1936, 1965)', 'https://www.alpenverein-muenchen-oberland.de/taubensteinhaus/huettengeschichte-zum-taubensteinhaus')
TSH2 = q('DAV München & Oberland: Taubensteinhaus – 2022 von der Sektion München übernommen', 'https://www.alpenverein-muenchen-oberland.de/taubensteinhaus')
TB = q('remontees-mecaniques.net: Taubensteinbahn (PHB, 1972 in Betrieb, Skibetrieb bis 2015)', 'https://remontees-mecaniques.net/bdd/reportage-tcd4-taubensteinbahn-phb-9234.html')
SKR = q('skiresort.info: Taubensteinbahn – Baujahr 1971, als Skilift 2015 stillgelegt', 'https://skiresort.info/ski-resort/spitzingsee-tegernsee/ski-lifts/l1847')
KOM = q('skiresort.com: Winterbetrieb am Taubenstein seit 2015/16 eingestellt', 'https://www.skiresort.com/en/ski-resort/spitzingsee-tegernsee/innovations/')
USH = q('USHMM Encyclopedia of Camps and Ghettos: Valepp (Bauleitung der Waffen-SS und Polizei), aka Schliersee', 'https://muse.jhu.edu/document/1662')
WSC = q('Wikipedia: List of subcamps of Dachau (Eintrag Spitzingsee)', 'https://www.wikipedia.org/wiki/Subcamps_of_Dachau')
WSG = q('DAV München & Oberland: Wildschutzgebiet Rotwandgebiet (Verordnung vom 29.10.2021)', 'https://www.alpenverein-muenchen-oberland.de/umwelt/naturvertraeglicher-bergsport-im-winter/wildschutzgebiet-rotwandgebiet')
SPS = q('DAV-Pressemeldung 15.10.2026: Spitzingseegebiet als Pionierregion der Besucherlenkung („Skifahren und Natur schützen“ 1986)', 'https://www.alpenverein.de/verband/presse/pressemeldungen/spitzingsee-der-dav-unterstuetzt-birkhuhnschutz-lehnt-aber-sperrung-und-strassenbau-im-aurachtal-ab')

WRO = q('Wikipedia: Rotwand (Bayern) – Funde aus der Mittelsteinzeit, nach P. Wischenbarth, Bayerische Vorgeschichtsblätter 66 (2001), S. 157–159', 'https://de.wikipedia.org/wiki/Rotwand_(Bayern)')
WBS = q('Wikipedia: Brecherspitz – erste Erwähnung 1078–1080 als „mons Spizzinch“', 'https://de.wikipedia.org/wiki/Brecherspitz')
GAM = q('gamssteig.de: Spitzingsee und Valepp – Exkurs zum Namen Spitzing (Landtafel 1568)', 'https://www.gamssteig.de/touren/regionen/spitzingsee')
APC = q('Wikimedia Commons – Philipp Apian, Bairische Landtafeln von 1568, Tafel 22', 'https://commons.wikimedia.org/wiki/File:Philipp_Apian_-_Bairische_Landtafeln_von_1568_-_Tafel_22.jpg')
WSP = q('Wikipedia: Spitzingsee – alte Namen „Stump See“ und „Stümpfsee“', 'https://de.wikipedia.org/wiki/Spitzingsee')
b = []
b.append(P('Vom Forsthaus des Königs über die ersten Skihütten bis zum Wildschutzgebiet: Wie das Gebiet um den Spitzingsee zu dem wurde, was es heute ist. Die ältere Geschichte – Kloster Tegernsee, die „Zelle am Slyrse“ von 779 und die Herrschaft Hohenwaldeck – steht auf den Seiten <a href="/content/regional/index.html">Region</a> und <a href="/content/kultur_geschichte/index.html">Kultur &amp; Geschichte</a>.'))

b.append(H2('zeitleiste', '🕰️ Zeitleiste', 'Hütten, Almen und Bahnen rund um Spitzingsee, Valepp und Rotwand.'))
b.append(TAB(['Jahr', 'Was geschah', 'Quelle'], [
    ['Mittelsteinzeit', 'Nördlich der Rotwand (Sattel zwischen Tanzeck und Rauhkopf) und östlich des Soinsees werden drei Steingeräte aus Radiolarit und Feuerstein gefunden. Sie stammen aus der ältesten Phase der Mittelsteinzeit – Jäger und Sammler waren also schon damals hier oben unterwegs, vermutlich im Sommer. Bitte dort nichts suchen oder graben: Bodenfunde sind geschützt.', WRO],
    ['1078–1080', 'Eine Grenzbeschreibung des Hochstifts Freising nennt einen „mons Spizzinch“, den Berg Spitzing – gemeint ist die heutige Brecherspitz. Erst später ging der Name auf Sattel, Alm und See über.', WBS + GAM],
    ['1568', 'Auf Philipp Apians „Bairischer Landtafel“ 22 steht „Spitzing“ noch an einem Berg, der See darunter heißt „Stümpfsee“. Den Kartenausschnitt gibt es unter <a href="/content/kultur_geschichte/index.html#apian">Kultur &amp; Geschichte</a>.', APC + WSP],
    ['1841', 'Unter König Max II. entsteht das Forsthaus Valepp, wo Rote und Weiße Valepp zusammenfließen. Es ist heute denkmalgeschützt.', FV + ADAC],
    ['1872', 'In München gründet sich der Alpenklub „Turner-Alpen-Kränzchen“ – später Bauherr des Rotwandhauses.', TAK],
    ['1882', 'Die Kranzler bauen an der Rotwand ihre erste Schutzhütte, die „Böcklein-Hütte“.', KR],
    ['1891', 'Das erste Rotwandhaus entsteht.', KR],
    ['1906–1907', 'Weil der Vorgängerbau zu klein wird, entsteht das heutige Rotwandhaus; eingeweiht am 8. September 1907. Auslöser waren laut DAV auch die neuen Bahnlinien, etwa nach Bayrischzell.', WRW + TAK],
    ['1913', 'Die Sektion München gründet eine Skiabteilung; Leiter wird Albert Link (1868–1944), nach dem später die Hütte in der Valepp benannt wird.', ALH2],
    ['1919', 'Die Schönfeldalm wird im Winter pachtweise von Skifahrern genutzt.', SFH],
    ['1923', 'Willi Jokers mietet die damalige Kellerbaueralm und betreut sie viele Jahre ehrenamtlich.', SFH],
    ['1929', 'Die Sektion München kauft von der Familie Rettenböck aus Fischhausen („Kellerbauer“) zwei Almen: die Valepperalm und die Schönfeldalm.', SFH + ALH],
    ['1936', 'Die Wehrmacht errichtet das Taubensteinhaus als Offiziersheim über dem Spitzingsee.', TSH],
    ['1939/40', 'Auf der Valepperalm entsteht die heutige Albert-Link-Hütte.', SMG + ALH],
    ['NS-Zeit', 'In der Valepp besteht ein Außenlager des KZ Dachau („Bauleitung der Waffen-SS und Polizei“), einige hundert Meter oberhalb des Forsthauses.', USH + WSC + FV],
    ['1949', 'Neubau der Schönfeldhütte mit 45 Schlafplätzen, beschlossen 1948.', SFH],
    ['1965', 'Die Sektion Bergbund München übernimmt das Taubensteinhaus.', TSH],
    ['1971/72', 'Die Taubensteinbahn wird gebaut (Viererkabinen). Die Quellen nennen 1971 als Baujahr und 1972 als Betriebsbeginn.', TB + SKR],
    ['1986', 'Mit der Aktion „Skifahren und Natur schützen“ wird das Spitzinggebiet laut DAV zur Pionierregion der Besucherlenkung im Wintersport.', SPS],
    ['2014', 'Generalsanierung der Albert-Link-Hütte.', ALH],
    ['2015', 'Ende des Skibetriebs am Taubenstein; im Sommer fährt die Bahn weiter.', TB + KOM],
    ['2021', 'Das Landratsamt Miesbach weist am 29. Oktober das Wildschutzgebiet im Rotwandgebiet aus.', WSG],
    ['2022', 'Die Sektion München übernimmt das Taubensteinhaus von der Sektion Bergbund.', TSH2],
    ['2025', 'Das Rotwandhaus wird umfassend modernisiert.', IDB],
]))
b.append(BOX(f'<strong>Forsthaus Valepp heute:</strong> Laut servus-schliersee.de haben Manuel Neuer und Johannes Rabl das jahrelang leerstehende Haus in Erbpacht über 99 Jahre übernommen; geplant ist eine Wiedereröffnung als Berggasthaus.{FV2} Den aktuellen Stand bitte vor dem Besuch prüfen.', '#fff7ed', '#ef6c00'))
b.append(BOX('<strong>Und die Firstalmen?</strong> Ihre Geschichte – vom alten Unterkunftshaus über den Firstalm-Skifasching bis zur Sanierung 2018 – steht auf einer eigenen Seite: <a href="/content/kultur_geschichte/firstalm-geschichte.html">Geschichte der Oberen und Unteren Firstalm</a>.'))
b.append(q.liste())

seite('content/kultur_geschichte/spitzing-chronik.html',
      'Chronik Spitzingsee: Rotwandhaus, Albert-Link-Hütte, Taubensteinhaus, Valepp',
      '🕰️ Chronik Spitzingsee: Hütten, Almen, Bahnen',
      'Wann wurden Rotwandhaus, Albert-Link-Hütte, Schönfeldhütte und Taubensteinhaus gebaut? Vom Forsthaus Valepp 1841 bis zum Wildschutzgebiet 2021 – eine Zeitleiste mit Quellen.',
      FIG('rotwandhaus-winter.jpg', 'Rotwandhaus im Winter', 'Das Rotwandhaus (1.737 m), eingeweiht 1907.'),
      [('zeitleiste', '🕰️ Zeitleiste'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Chronik Spitzingsee mit Quellen: Forsthaus Valepp 1841, Rotwandhaus 1906/07, Skiabteilung Albert Link 1913, Albert-Link-Hütte 1939/40, Taubensteinhaus 1936, Taubensteinbahn 1971/72, Wildschutzgebiet 2021.',
      'Chronik Spitzingsee', 'Weiter: <a href="/content/kultur_geschichte/index.html">Kultur &amp; Geschichte</a> · <a href="/content/regional/index.html">Region</a> · <a href="/huetten.html">Hüttenführer</a>')

import affiliate_inject; affiliate_inject.main()

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
