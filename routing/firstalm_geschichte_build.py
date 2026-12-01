#!/usr/bin/env python3
"""Geschichte der Oberen und Unteren Firstalm -> content/kultur_geschichte/firstalm-geschichte.html
Nur belegte Angaben. Frühere Eigentümerfamilien bewusst nicht namentlich (Wunsch des Betreibers)."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG

q = Q('Stand: 1. Dezember 2026.')
WIKI = ('Wikipedia – Firstalm', 'https://de.wikipedia.org/wiki/Firstalm')
GAMS = ('gamssteig.de – Bodenschneid vom Spitzingsattel', 'https://www.gamssteig.de/touren/bodenschneid-spitzingsattel')
AW = ('Franziska Baumann: 100 Jahre Faszination Skisport, alpinwelt 4/2007, S. 9–10 (PDF)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/zWwB6aFz9CwqcHVg0ku79g/aw_4_07_thema.pdf')
KOEGL = ('Kögl Schliersee – Wiege des bayerischen Wintersports', 'https://www.koegl-schliersee.de/wiege-des-bayer-wintersports/')
MAGF = ('Schliersee Magazin – Firstalmfasching (mit Verweis auf die Chronik Schliersee 779–1979)', 'https://magazin.schliersee.de/tag/firstalmfasching/')
MAGF2 = ('Schliersee Magazin – Firstalm-Faschingsgaudi am Spitzingsee', 'https://magazin.schliersee.de/firstalm-faschingsgaudi-am-spitzingsee/')
MAG23 = ('Schliersee Magazin – Faschingsgaudi am „rußigen Freitag“ 2023', 'https://magazin.schliersee.de/faschingsgaudi-im-skigebiet-spitzingsee-am-russigen-freitag-17-februar-2023/')
WV = ('Wikivoyage – Wintersport in den Bayerischen Alpen', 'https://de.wikivoyage.org/wiki/Wintersport_in_den_Bayerischen_Alpen')
AK1 = ('ansichtskartenversand.com – Ansichtskarten Schliersee (Kartentitel)', 'https://ansichtskartenversand.com/ak/91-Ansichtskarten-Deutschland/4570-83727-Schliersee/?showall=')
AK2 = ('ansichtskartenversand.com – weitere Ansichten Schliersee (Kartentitel)', 'https://www.ansichtskartenversand.com/ak/91-Ansichtskarten-Deutschland/24367-weitere-Ansichten-Schliersee/?lang=1')
SAN = ('Judith Weber: Obere Firstalm am Spitzingsee – Neuer Glanz in uriger Berghütte, Schliersee Magazin, 30.9.2018', 'https://magazin.schliersee.de/obere-firstalm-am-spitzingsee-neuer-glanz-in-uriger-berghuette/')
BUCH = ('Buchungsportal Alpenregion Tegernsee Schliersee – Berggasthof Obere Firstalm', 'https://booking.tegernsee-schliersee.de/de/berggasthof-obere-firstalm?id=93739')
SAISON = ('Schliersee Magazin – Start in die Almsaison 2018', 'https://magazin.schliersee.de/tag/blecksteinhaus/page/2/')
EBAY = ('eBay-Angebot: Ansichtskarte Obere Firstalm gegen Sonnwendjoch, Verlag Lotte Sussmihl (Rückseite mit Hüttenstempel)', 'https://www.ebay.de/itm/237177182343')
IG = ('Instagram – Ansichtskarte Obere Firstalm, gelaufen 1934', 'https://www.instagram.com/p/DblWEiDosSV/')
HR_U = ('hoehenrausch.de – Untere Firstalm', 'https://www.hoehenrausch.de/huetten/untere-firstalm/')
HR_O = ('hoehenrausch.de – Obere Firstalm', 'https://www.hoehenrausch.de/huetten/obere-firstalm/huettenbuch.php')

b = []
b.append(FIG('firstalmen.jpg', 'Obere und Untere Firstalm im Almkessel unter der Bodenschneid', 'Die beiden Firstalmen im Almkessel – Foto: alpenexperte.de'))
b.append(H2('kurz', '🏔️ Auf einen Blick'))
b.append(TAB(['', ''], [
    ('Lage', 'Almgelände am Ende des Tals zwischen Brecherspitz und Stümpfling, rund 2,5 km vom Spitzingsee' + q(*WIKI)),
    ('Talboden', '1.325 m, etwa 240 m über dem Spitzingsee; hier entspringt der Firstgraben' + q(*WIKI)),
    ('Fläche', '32 ha Almlichte und 51 ha Waldweide, Privatalm' + q(*WIKI)),
    ('Untere Firstalm', '1.318 m, Berggasthof im Talboden, ohne Übernachtung' + q(*HR_U)),
    ('Obere Firstalm', '1.375 m, etwa 400 m nordöstlich und rund 50 m höher, Berggasthof mit Zimmern' + q(*WIKI) + q(*HR_O)),
]))

b.append(H2('name', '🏠 Woher der Name kommt'))
b.append(P('„First“ ist der Dachfirst. Das Gebiet hat seinen Namen von der dachartigen Form der Bodenschneid, die den Almkessel im Westen begrenzt.' + q(*WIKI)
           + ' Wer von der Oberen Firstalm hinüberschaut, sieht es sofort: Von hier aus erinnert der Berg tatsächlich an einen Dachfirst.' + q(*GAMS)))

b.append(H2('unterkunftshaus', '📮 Das Unterkunftshaus Obere Firstalm'))
b.append(P('Wann das erste Gasthaus auf der Oberen Firstalm entstand, ist nicht sauber belegt. Im Buchungsportal der Alpenregion Tegernsee Schliersee steht als Baujahr 1850.' + q(*BUCH)
           + ' Eine unabhängige Quelle dafür habe ich bisher nicht gefunden.'))
b.append(P('Gut belegt sind die alten Ansichtskarten. Darauf heißt das Haus „Unterkunftshaus Obere Firstalm“, Besitzer waren <b>Johann und Theresia Ehrensberger</b>. Eine Karte zeigt das „Gasthaus Obere Firstalm mit neuer Glasveranda“ mit Blick zum Miesing.' + q(*AK1) + q(*AK2)
           + ' Eine Karte mit dem Haus im Winter ist 1934 gelaufen, mit Briefmarke des Deutschen Reichs.' + q(*IG)
           + ' Auf einer Karte aus den 1950er-Jahren ist der Hüttenstempel „Unterkunftshaus Obere Firstalm, Bes.: H. Ehrensberger, 1345 m“ zu sehen. Die Aufnahme stammt von der Fotomeisterin Lotte Sussmihl aus Neuhaus am Schliersee. Damals galten 1.345 m als Höhe, heute 1.375 m.' + q(*EBAY)
           + ' Auch der Schlierseer Photograph Georg Eitzenberger brachte in dieser Zeit Karten der Oberen Firstalm heraus, etwa „Obere Firstalm gegen Rotwand“.'))
b.append(BOX('<b>Hast du alte Karten oder Fotos von den Firstalmen?</b> Ich lebe und arbeite auf der Oberen Firstalm und sammle die Geschichte des Hauses. '
             'Schreib mir an <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a>. Veröffentlicht wird nur, was du selbst fotografiert hast oder wofür du die Rechte hast.', '#fff7ed', '#ea580c'))

b.append(H2('fasching', '🎭 Der Firstalm-Skifasching'))
b.append(P('Der Skifasching an den Firstalmen gilt als einer der ältesten in Oberbayern.' + q(*MAGF2)
           + ' Wann genau er begann, erzählen die Quellen unterschiedlich:'))
b.append(UL([
    '<b>1925</b> – so datiert Wikivoyage den ersten Skifasching auf der Firstalm.' + q(*WV),
    '<b>1928</b> – laut alpinwelt (Alpenverein München &amp; Oberland) wollte eine Geburtstagsrunde maskiert zur Firstalm aufsteigen. In den Jahren danach kamen Hunderte verkleidete Skifahrer, die meisten aus München, rund um die Untere Firstalm zusammen. Gefeiert wurde in den überfüllten Zügen bis in den Abend weiter.' + q(*AW)
    + ' Kögl Schliersee nennt ebenfalls 1928 und den Schlierseer Bildschnitzer Ernstl Roth als Begründer.' + q(*KOEGL),
    '<b>um 1930</b> – das Schliersee Magazin beruft sich auf die Schlierseer Chronik: Eine kleine Freundesgruppe um den Gastwirt Willy Finsterlin vom Hotel Finsterlin in Fischhausen habe den Fasching begonnen.' + q(*MAGF),
]))
b.append(P('Lifte gab es damals nicht. Die Narren kamen mit dem Zug aus München und stiegen schon im Kostüm zu Fuß zu den Firstalmen auf.' + q(*MAGF)
           + ' Später kamen am Faschingssonntag Tausende Maskierte und oft weit über 10.000 Zuschauer.' + q(*MAGF)
           + ' Seit den 1960er-Jahren findet der Fasching rund um die Untere Firstalm statt.' + q(*WIKI) + q(*MAGF2)
           + ' 2023 wurde er im Skigebiet neu belebt, auf Anregung des Wirts der Oberen Firstalm.' + q(*MAG23)))

b.append(H2('skigebiet', '⛷️ Skilifte an den Firstalmen'))
b.append(P('Die Firstalmen liegen am Südrand des Skigebiets Spitzingsee. Der Nordhanglift beginnt etwa 100 m von der Unteren Firstalm.' + q(*WIKI)
           + ' Bis Ende der 1990er-Jahre gab es außerdem einen Tellerlift zur Oberen Firstalm und Schlepplifte auf den Brecherspitz-Vorgipfel sowie vom Gebiet der Freudenreichalm hinauf zum Plateau über der Oberen Firstalm.' + q(*WIKI)
           + ' Die alten Trassen sieht man im Gelände noch. Heute führt hier im Winter die <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a> zum Spitzingsattel hinunter.'))

b.append(H2('sanierung', '🔨 2018: Kernsanierung statt Neubau'))
b.append(P('2018 war die Obere Firstalm wegen Renovierung bis September geschlossen.' + q(*SAISON)
           + ' Der Wirt hatte zuerst an einen Neubau gedacht. Er entschied sich dann für eine fünfmonatige Kernsanierung, um die alten Balken und die Hüttenatmosphäre zu erhalten.' + q(*SAN)
           + ' Neu sind seitdem Böden, Decken, Dach, Küche und die gesamte Haustechnik. Aus 17 Zimmern mit 90 Betten wurden 15 Zimmer mit 48 Betten, jedes mit eigenem Bad.' + q(*SAN)))

b.append(H2('heute', '📍 Heute'))
b.append(UL([
    'Die <b>Obere Firstalm</b> ist ganzjährig geöffnet, mit Zimmern und Platz für Feiern. Aktuelle Infos: <a href="https://www.firstalm.de" target="_blank" rel="noopener">firstalm.de</a>.',
    'Die <b>Untere Firstalm</b> ist ein Berggasthof ohne Übernachtung, im Winter mitten im Skibetrieb.' + q(*HR_U),
    'Wie ich die Alm im Alltag erlebe, steht im <a href="/huetten.html#obere-firstalm">Hüttenführer</a> und auf der Seite zur <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a>.',
]))
b.append(H2('weiter', '🔗 Weiterlesen'))
b.append(UL(['<a href="/content/kultur_geschichte/spitzing-chronik.html">Chronik Spitzingsee</a> – vom Saumweg zum Skigebiet.',
             '<a href="/content/kultur_geschichte/index.html">Kultur &amp; Geschichte</a> der Region.']))
b.append(q.liste())

seite('content/kultur_geschichte/firstalm-geschichte.html', 'Geschichte der Firstalm: Unterkunftshaus, Skifasching & Sanierung',
      '📜 Geschichte der Oberen und Unteren Firstalm',
      'Woher der Name kommt, wer das alte Unterkunftshaus führte, wie der berühmte Firstalm-Skifasching entstand und warum die Obere Firstalm 2018 saniert statt neu gebaut wurde. Alles mit Quellen, aufgeschrieben von der Oberen Firstalm.',
      '', [('kurz', 'Überblick'), ('name', 'Name'), ('unterkunftshaus', 'Unterkunftshaus'), ('fasching', 'Skifasching'), ('skigebiet', 'Lifte'), ('sanierung', '2018'), ('quellen', 'Quellen')],
      ''.join(b),
      'Geschichte der Firstalm am Spitzingsee: Name, Unterkunftshaus Ehrensberger, Firstalm-Skifasching seit den 1920ern, alte Lifte und die Kernsanierung 2018 – mit Quellen.',
      '<a href="/content/kultur_geschichte/index.html">Kultur &amp; Geschichte</a> › Firstalm-Geschichte',
      '← <a href="/content/kultur_geschichte/spitzing-chronik.html">Chronik Spitzingsee</a> · <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn Obere Firstalm</a>')
import affiliate_inject; affiliate_inject.main()
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
