#!/usr/bin/env python3
"""Geschichte der Oberen und Unteren Firstalm -> content/kultur_geschichte/firstalm-geschichte.html
Nur belegte Angaben. Die jüngeren Vorbesitzer werden nie namentlich genannt (Wunsch des Betreibers);
die Wirtsleute von heute nur mit deren Zustimmung.
Faktenprüfung 21.12.2026: jede Aussage gegen die Quelle gelesen; nicht mehr prüfbare Angaben entfernt."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG

q = Q('Stand: 27. Dezember 2026.')
WIKI = ('Wikipedia – Firstalm', 'https://de.wikipedia.org/wiki/Firstalm')
GAMS = ('gamssteig.de – Bodenschneid vom Spitzingsattel', 'https://www.gamssteig.de/touren/bodenschneid-spitzingsattel')
AW = ('Franziska Baumann: Von Skinarren und Brettlhelden – eine kleine Geschichte des Münchner Skisports, alpinwelt 4/2007 (Themenheft „100 Jahre Faszination Skisport“), S. 10 (PDF)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/zWwB6aFz9CwqcHVg0ku79g/aw_4_07_thema.pdf')
KOEGL = ('Kögl Schliersee – Wiege des bayerischen Wintersports', 'https://www.koegl-schliersee.de/wiege-des-bayer-wintersports/')
MAGC = ('Schliersee Magazin – Beiträge zur Firstalm, u. a. mit Zitat aus der Schlierseer Chronik', 'https://magazin.schliersee.de/tag/firstalm/')
MAGF = ('Schliersee Magazin – Fasching in Schliersee (mit Verweis auf die Schlierseer Chronik)', 'https://magazin.schliersee.de/tag/kinderfasching/')
MAG23 = ('Schliersee Magazin – Faschingsgaudi im Skigebiet Spitzingsee am „rußigen Freitag“, 17. Februar 2023', 'https://magazin.schliersee.de/faschingsgaudi-im-skigebiet-spitzingsee-am-russigen-freitag-17-februar-2023/')
WV = ('Wikivoyage – Wintersport in den Bayerischen Alpen', 'https://de.wikivoyage.org/wiki/Wintersport_in_den_Bayerischen_Alpen')
SA38 = ('Stadtarchiv München, Fotosammlung Nachlass Hermann Schlott: „Ski-Fasching auf der Firstalm beim Schliersee“, März 1938 (online-Katalog, ID 699583)', '')
BAV56 = ('bavarikon / Bayerische Staatsbibliothek, Fotoarchiv Felicitas Timpe: „Skirennen Fasching 12. Februar 1956“, Schliersee, Firstalm', 'https://www.bavarikon.de/object/bav:BSB-BAR-0000000000217369?lang=de')
BR58 = ('Schliersee Magazin – Fasching (Hinweis auf den BR-Film „Damals im Narrentreiben“ mit Aufnahmen vom Firstalm-Fasching 1958)', 'https://magazin.schliersee.de/tag/fasching/')
AKV = ('ansichtskartenversand.com – Kartentitel „Obere Firstalm, Unterkunftshaus von Joh. u. Theresia Ehrensberger“', 'https://www.ansichtskartenversand.com/ak/91-Ansichtskarten-Deutschland/24367-weitere-Ansichten-Schliersee/?lang=1')
AKP = ('akpool.de – Kartentitel „Obere Firstalm geg. Rotwand, Winter – Bes. Joh. Ehrensberger“, gelaufen 1941', 'https://www.akpool.de/kategorien/3789-ansichtskarten-83727-schliersee/list?per_page=100')
HSA = ('heimatsammlung.de – Fotokarte „Obere Firstalm – Rotwand“, Verlag Georg Eitzenberger Schliersee', 'https://www.heimatsammlung.de/topo_unter/83_ab_02/83_02/83_unter_05.htm')
KARTEN = ('Ansichtskarten aus dem Kartenhandel, Vorder- und Rückseiten am 21.12.2026 gesichtet: Verlag Georg Eitzenberger Nr. 925 (gelaufen 22.6.1939), 1664, 1892, 3187, 3208, 3344 (gelaufen 1956, Farbfassung 1959); Lotte Süssmihl Nr. 142; Alpiner Verlag Werner Nicolai; Wanderplakette „Obere Firstalm 1350 Meter“', '')
EBAY = ('eBay (Angebot beendet): Kartentitel „Obere Firstalm 1345 m gegen Sonnwendjoch“', 'https://www.ebay.de/itm/237177182343')
FOTO41 = ('Deutsche Digitale Bibliothek / Deutsche Fotothek: Rudolf Reinhard, „Obere Firstalm – Blick auf die Almhütte“, 1941 (Public Domain Mark 1.0)', 'https://www.deutsche-digitale-bibliothek.de/item/2UJNY4QZNLQQY4FDOT7NJ62FWLLM3JO6')
SAN = ('Judith Weber: Obere Firstalm am Spitzingsee – Neuer Glanz in uriger Berghütte, Schliersee Magazin, 2018', 'https://magazin.schliersee.de/obere-firstalm-am-spitzingsee-neuer-glanz-in-uriger-berghuette/')
BUCH = ('Buchungsportal Alpenregion Tegernsee Schliersee – Berggasthof Obere Firstalm', 'https://booking.tegernsee-schliersee.de/de/berggasthof-obere-firstalm?id=93739')
SAISON = ('Schliersee Magazin – Start in die Almsaison 2018', 'https://magazin.schliersee.de/tag/blecksteinhaus/page/2/')
UF = ('Untere Firstalm – Berggasthof am Spitzingsee', 'https://unterefirstalm.de/')
DGM = ('Bayerische Vermessungsverwaltung – Geländemodell DGM1 (offene Daten), eigene Abfrage vom 27.12.2026: Untere Firstalm 1.318 m', 'https://geodaten.bayern.de/opengeodata/OpenDataDetail.html?pn=dgm1')
OF = ('Alpenregion Tegernsee Schliersee – Berggasthof Obere Firstalm: 1.375 m', 'https://www.tegernsee-schliersee.de/a-berggasthof-obere-firstalm')
ALM = ('Angaben der Oberen Firstalm, Stand 30.11.2026 (Hüttenführer auf dieser Seite)', '/huetten.html#untere-firstalm')
SUMMIT = ('summitpost.org – Ski ascent from Spitzingsattel (Foto des alten Skilifts an der Oberen Firstalm)', 'https://summitpost.org/ski-ascent-from-spitzingsattel/191386')
BB1 = ('Bergbahnen.org Seilbahndatenbank – 1-SLE Untere Firstalm–Obere Firstalm (SEBA, 1969–1997)', 'https://www.bergbahnen.org/de/datenbank/seilbahn/4514/')
BB2 = ('Bergbahnen.org Seilbahndatenbank – Schlepplift Brecherspitz (Heuss, 1970–1997)', 'https://www.bergbahnen.org/de/datenbank/seilbahn/4504/')
WIKIB = ('Wikipedia – Brecherspitz', 'https://de.wikipedia.org/wiki/Brecherspitz')
HDBG = ('Haus der Bayerischen Geschichte, Medienarchiv gs-020.06.2: Fasching auf dem Berggasthof „Firstalm“, Fotografie Februar 1934 (Foto: E. Groth-Schmachtenberger)', 'https://hdbg.eu/medienarchiv/detail/gs-020062/429')
AKE = ('Datenbank AgrarKulturerbe – Freudenreichalm (Steig entlang einer Skischneise zur Oberen Firstalm)', 'https://www.agrarkulturerbe.de/organisation1.php?id=5860')

b = []
b.append(FIG('firstalmen.jpg', 'Obere und Untere Firstalm im Almkessel unter der Bodenschneid', 'Die beiden Firstalmen im Almkessel – Foto: alpenexperte.de'))
b.append(H2('kurz', '🏔️ Auf einen Blick'))
b.append(TAB(['', ''], [
    ('Lage', 'Almgelände am Ende des Tals zwischen Brecherspitz und Stümpfling, rund 2,5 km vom Spitzingsee' + q(*WIKI)),
    ('Talboden', '1.325 m, etwa 240 m über dem Spitzingsee; hier entspringt der Firstgraben' + q(*WIKI)),
    ('Fläche', '32 ha Almlichte und 51 ha Waldweide, Privatalm; bestoßen (mit Vieh beweidet) und bewirtet' + q(*WIKI)),
    ('Untere Firstalm', '1.318 m' + q(*DGM) + ', Berggasthof im Talboden' + q(*UF) + '; wird heute von der Oberen Firstalm mitbewirtschaftet, dort gibt es auch eine Ferienwohnung' + q(*ALM)),
    ('Obere Firstalm', '1.375 m, etwa 400 m nordöstlich und rund 50 m höher, Berggasthof mit Zimmern' + q(*WIKI) + q(*OF)),
]))

b.append(H2('name', '🏠 Woher der Name kommt'))
b.append(P('„First“ ist der Dachfirst. Das Gebiet hat seinen Namen von der dachartigen Form der Bodenschneid, die den Almkessel im Westen begrenzt.' + q(*WIKI)
           + ' Von der Oberen Firstalm aus sieht man, was gemeint ist: Aus dieser Richtung erinnert der Berg an einen Dachfirst.' + q(*GAMS)
           + ' Auf alten Ansichtskarten und Hüttenstempeln steht übrigens auch „Fürstalm“.' + q(*KARTEN)))

b.append(H2('unterkunftshaus', '📮 Das Unterkunftshaus Obere Firstalm'))
b.append(P('Wann das erste Gasthaus auf der Oberen Firstalm entstand, ist nicht sauber belegt. Im Buchungsportal der Alpenregion Tegernsee Schliersee steht als Baujahr 1850.' + q(*BUCH)
           + ' Eine unabhängige Quelle dafür ist bisher nicht bekannt.'))
b.append(P('Gut belegt ist die Zeit ab den 1930er-Jahren, und zwar durch alte Ansichtskarten. Viele stammen vom Schlierseer Photographen und Verleger Georg Eitzenberger; auf der Bildseite steht klein sein Monogramm „GE“.' + q(*KARTEN) + q(*HSA)
           + ' Was die Rückseiten verraten:'))
b.append(UL([
    '<b>1939:</b> Eine Karte, gelaufen im Juni 1939, nennt das Haus „Obere Fürstalm“, Besitzer Joh. Ehrensberger. Geöffnet war damals von Oktober bis Mai, also in der Skisaison, mit Betten, Matratzenlager und „Herrliches Skigelände“.' + q(*KARTEN),
    '<b>1941:</b> Eine Winterkarte mit Blick zur Rotwand, gelaufen 1941, nennt ebenfalls „Bes. Joh. Ehrensberger“.' + q(*AKP)
    + ' Auf einer anderen Karte heißt es „Unterkunftshaus von Joh. u. Theresia Ehrensberger“.' + q(*AKV),
    '<b>Ganzjährig:</b> Andere Eitzenberger-Karten werben mit „Ganzjährig bewirtschaftet“, Zentralheizung und „Telefon: Schliersee 405“. Eine davon nennt als Besitzer Johann und Therese Ehrensberger und zählt 38 Betten und 30 Matratzenlager.' + q(*KARTEN),
    '<b>Pächter oder Besitzer?</b> Auf einem Hüttenstempel steht „Unterkunftshütte Fürstalm 1345 m, Pächter Hans Ehrensberger“, auf den gedruckten Karten dagegen „Besitzer“. Was wann galt, lässt sich aus den Karten allein nicht klären.' + q(*KARTEN),
    '<b>1950er-Jahre:</b> Die Eitzenberger-Karte „Obere Firstalm geg. Rotwand“ wurde 1956 in Spitzingsee abgestempelt, eine farbige Fassung 1959.' + q(*KARTEN),
    '<b>Weitere Verlage:</b> Auch die Fotomeisterin Lotte Süssmihl aus Neuhaus am Schliersee brachte eine Karte heraus, „Obere Firstalm gegen Sonnwendjoch“ (undatiert).' + q(*KARTEN),
    '<b>Berggasthaus:</b> Auf einer Karte des Alpinen Verlags Werner Nicolai aus Neuhaus heißt es „Berggasthaus“ mit „Sommer-Autozufahrt“, Besitzer J. u. E. Ehrensberger.' + q(*KARTEN),
]))
b.append(P('Auch die Höhe hat sich auf dem Papier verändert: Auf den alten Karten und Stempeln stehen 1.340, 1.345, 1.350 und 1.370 m, eine alte Wanderplakette trägt „1350 Meter“.' + q(*KARTEN) + q(*EBAY)
           + ' Heute gelten 1.375 m.' + q(*OF)
))
b.append(FIG('obere-firstalm-1941.jpg', 'Die Obere Firstalm im Jahr 1941, Holzhaus mit Balkon und Schindelfassade', 'Die Obere Firstalm 1941. Foto: Rudolf Reinhard, Deutsche Fotothek (Public Domain Mark 1.0)' + q(*FOTO41)))
b.append(BOX('<b>Hast du alte Karten oder Fotos von den Firstalmen?</b> Hier wird die Geschichte des Hauses gesammelt. '
             'Schreib an <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a>. Veröffentlicht wird nur, was du selbst fotografiert hast oder wofür du die Rechte hast.', '#fff7ed', '#ea580c'))

b.append(H2('fasching', '🎭 Der Firstalm-Skifasching'))
b.append(P('Der Skifasching an den Firstalmen gilt als einer der ältesten in Oberbayern.' + q(*WIKI)
           + ' Wann genau er begann, erzählen die Quellen unterschiedlich:'))
b.append(UL([
    '<b>1925</b> – so datiert Wikivoyage den ersten Skifasching auf der Firstalm.' + q(*WV),
    '<b>1928</b> – laut alpinwelt (Alpenverein München &amp; Oberland) wollte eine Geburtstagsgesellschaft maskiert zur Firstalm hinaufziehen. In den Jahren danach trafen sich am Faschingssonntag Hunderte Verkleidete auf Ski an der Unteren Firstalm, überwiegend Münchner. Weitergefeiert wurde abends auf der Heimfahrt, in vollen Zügen.' + q(*AW)
    + ' Kögl Schliersee nennt ebenfalls 1928 und den Schlierseer Bildschnitzer Ernstl Roth als Begründer.' + q(*KOEGL),
    '<b>um 1930</b> – das Schliersee Magazin beruft sich auf die Schlierseer Chronik: Angefangen habe es mit ein paar Freunden rund um Willy Finsterlin, Wirt des Hotels Finsterlin in Fischhausen.' + q(*MAGF),
]))
b.append(P('Lifte gab es damals nicht. Wer mitfeiern wollte, fuhr mit dem Zug aus München an und ging schon verkleidet zu Fuß hinauf.' + q(*MAGC)
           + ' Am Faschingssonntag kamen laut Schlierseer Chronik „Tausende maskierte Skifahrer und oft über zehntausend Zuschauer und Gäste“.' + q(*MAGC)
           + ' Bilder davon liegen in Archiven: Das Haus der Bayerischen Geschichte hat ein Foto vom Februar 1934, verkleidete Skifahrer bei der Abfahrt von der Firstalm ins Tal.' + q(*HDBG)
           + ' Das Stadtarchiv München verwahrt Aufnahmen vom „Ski-Fasching auf der Firstalm“ aus dem März 1938,' + q(*SA38)
           + ' die Bayerische Staatsbibliothek Fotos vom Faschings-Skirennen am 12. Februar 1956,' + q(*BAV56)
           + ' und der BR zeigte Filmaufnahmen vom Firstalm-Fasching 1958.' + q(*BR58)))
b.append(P('Später schlief der Fasching am Spitzingsee etwas ein. 2023 holten ihn die Alpenbahnen Spitzingsee als Faschingsgaudi am „rußigen Freitag“ zurück ins Skigebiet; die Idee dazu kam vom Wirt der Oberen Firstalm.' + q(*MAG23)))

b.append(H2('skigebiet', '⛷️ Skilifte an den Firstalmen'))
b.append(P('Schon eine Karte von 1939 wirbt mit „Herrliches Skigelände“.' + q(*KARTEN)
           + ' Die Firstalmen liegen am Südrand des Skigebiets Spitzingsee. Der Nordhanglift beginnt etwa 100 m von der Unteren Firstalm.' + q(*WIKI)
           + ' Bis Ende der 1990er-Jahre gab es außerdem einen Tellerlift zur Oberen Firstalm und Schlepplifte auf den Brecherspitz-Vorgipfel sowie von der Freudenreichalm hinauf zum Plateau über der Oberen Firstalm.' + q(*WIKI)
           + ' Laut Seilbahndatenbank lief der Einer-Schlepplift von der Unteren zur Oberen Firstalm von 1969 bis 1997. Er stammte von der Münchner Firma SEBA, überwand 68 Höhenmeter und hatte vorher am Hirschgrohrkopf bei Schliersee gestanden.' + q(*BB1)
           + ' Der Schlepplift auf den Brecherspitz-Vorgipfel lief von 1970 bis 1997' + q(*BB2) + ' und wurde 2010 endgültig abgetragen.' + q(*WIKIB)
           + ' Die alten Trassen sieht man im Gelände noch.' + q(*SUMMIT) + q(*AKE)
           + ' Heute führt hier im Winter die <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a> zum Spitzingsattel hinunter.'))

b.append(H2('sanierung', '🔨 2018: Kernsanierung statt Neubau'))
b.append(P('2018 war die Obere Firstalm wegen Renovierung bis September geschlossen.' + q(*SAISON)
           + ' Statt eines Neubaus fiel die Entscheidung für eine umfassende Sanierung des Bestands: neues Dach, neue Böden und Decken, neue Haustechnik und eine neue Küche.' + q(*SAN)
           + ' Aus 17 Zimmern mit 90 Betten wurden 15 Zimmer mit 48 Betten, jedes mit eigenem Bad.' + q(*SAN)))

b.append(H2('heute', '📍 Heute'))
b.append(UL([
    'Die <b>Obere Firstalm</b> ist ganzjährig geöffnet, mit Zimmern und Platz für Feiern. Aktuelle Infos: <a href="https://www.firstalm.de" target="_blank" rel="noopener">firstalm.de</a>.',
    'Die <b>Untere Firstalm</b> wird heute von der Oberen Firstalm mitbewirtschaftet: ein Berggasthof im Talboden, im Winter mitten im Skibetrieb.' + q(*UF) + q(*ALM),
    'Mehr zur Alm heute steht im <a href="/huetten.html#obere-firstalm">Hüttenführer</a> und auf der Seite zur <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a>.',
]))
b.append(H2('weiter', '🔗 Weiterlesen'))
b.append(UL(['<a href="/content/kultur_geschichte/spitzing-chronik.html">Chronik Spitzingsee</a> – vom Saumweg zum Skigebiet.',
             '<a href="/content/kultur_geschichte/index.html">Kultur &amp; Geschichte</a> der Region.']))
b.append(q.liste())

seite('content/kultur_geschichte/firstalm-geschichte.html', 'Geschichte der Firstalm: Unterkunftshaus, Skifasching & Sanierung',
      '📜 Geschichte der Oberen und Unteren Firstalm',
      'Woher der Name kommt, was alte Ansichtskarten über das Unterkunftshaus verraten, wie der berühmte Firstalm-Skifasching entstand und warum die Obere Firstalm 2018 saniert statt neu gebaut wurde. Alles mit Quellen, aufgeschrieben von der Oberen Firstalm.',
      '', [('kurz', 'Überblick'), ('name', 'Name'), ('unterkunftshaus', 'Unterkunftshaus'), ('fasching', 'Skifasching'), ('skigebiet', 'Lifte'), ('sanierung', '2018'), ('quellen', 'Quellen')],
      ''.join(b),
      'Geschichte der Firstalm am Spitzingsee: Name, Unterkunftshaus auf alten Ansichtskarten, Firstalm-Skifasching seit den 1920ern, alte Lifte und die Kernsanierung 2018 – mit Quellen.',
      '<a href="/content/kultur_geschichte/index.html">Kultur &amp; Geschichte</a> › Firstalm-Geschichte',
      '← <a href="/content/kultur_geschichte/spitzing-chronik.html">Chronik Spitzingsee</a> · <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn Obere Firstalm</a>')
import affiliate_inject; affiliate_inject.main()
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
