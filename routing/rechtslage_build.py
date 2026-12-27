#!/usr/bin/env python3
"""Gravel/MTB-Rechtslage Bayern und Tirol im Vergleich -> content/gravel/rechtslage-bayern-tirol.html"""
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG
import os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))

q = Q('Stand: 27. Dezember 2026. Keine Rechtsberatung – verbindlich sind die Gesetze und die Auskunft der zuständigen Behörden.')
BNS28 = q('BayNatSchG Art. 28 – Benutzung von Wegen (gesetze-bayern.de)', 'https://www.gesetze-bayern.de/Content/Document/BayNatSchG-28')
BNS30 = q('BayNatSchG Art. 30 – Wald, Radfahren nur auf Straßen und geeigneten Wegen', 'https://www.gesetze-bayern.de/Content/Pdf/BayNatSchG-30?all=False')
VB = q('Vollzugsbekanntmachung „Erholung in der freien Natur“ vom 16.12.2020, Nr. 1.3.3 (gesetze-bayern.de)', 'https://www.gesetze-bayern.de/Content/Document/BayVV_7912_5_U_11632-0')
LT = q('Bayerischer Landtag, Drucksache 18/19388 (Antwort zur Haftung und Beschilderung)', 'https://www.bayern.landtag.de/ElanTextAblage_WP18/Drucksachen/Schriftliche%20Anfragen/18_0019388.pdf')
VG = q('VG Bayreuth, Urteil v. 13.07.2023 – B 4 K 21.888 (Radfahrverbot per Allgemeinverfügung)', 'https://www.gesetze-bayern.de/Content/Document/Y-300-Z-BECKRS-B-2023-N-42208')
BML = q('BMLUK Österreich: Ist das Radfahren oder Mountainbiken im Wald erlaubt?', 'https://www.bmluk.gv.at/themen/wald/wald-freizeit/verhalten_wald/radfahrenimwald.html')
OEGV = q('oesterreich.gv.at: Radfahren und Mountainbiken im Wald', 'https://www.oesterreich.gv.at/themen/reisen_und_freizeit/freizeit-in-der-natur/freizeit_im_wald/Seite.3750060.html')
TIR = q('Land Tirol: Mountainbike – Tiroler MTB-Modell, Nutzungsübereinkommen, Versicherung, Leitsystem', 'https://tirol.gv.at/umwelt/wald/foerderung/erholung-und-erlebnis/foerdermassnahmen/mountainbike')
TIRW = q('Land Tirol: Wald und Recht', 'https://tirol.gv.at/umwelt/wald/wald-und-recht')
TIRP = q('Land Tirol, Presse: Mountainbike-Saison startet mit erhöhter Abgeltung für Wegehalter (630 Routen, 6.600 km, 1. April – 31. Oktober)', 'https://www.tirol.gv.at/presse/meldungen/meldung/mountainbike-saison-startet-mit-erhoehter-abgeltung-fuer-wegehalter/')
TIRP2 = q('Land Tirol, Presse: Sicher unterwegs auf Tirols Mountainbike-Routen (7.200 km Routen, 400 km Singletrails)', 'https://www.tirol.gv.at/presse/meldungen/meldung/auch-im-heurigen-sommer-sicher-unterwegs-auf-tirols-mountainbike-routen/')
RR = q('radrouting.tirol – offizielles Routenangebot des Landes Tirol', 'https://radrouting.tirol/')
STD = q('Der Standard: Wo man im Winter mountainbiken darf (Schild „ausgenommen Radfahrer vom 1.4. bis 31.10.“)', 'https://www.derstandard.at/story/3000000294373/wo-man-im-winter-mountainbiken-darf')

b = []
b.append(H2('kurz', '⚖️ Der Unterschied',
            'Auf derselben Forststraße kann man in Bayern legal fahren und hundert Meter hinter der Grenze nicht mehr. Der Grund: Die beiden Länder gehen vom entgegengesetzten Grundsatz aus.'))
b.append(TAB(['', '🇩🇪 Bayern', '🇦🇹 Tirol / Österreich'], [
    ['Grundsatz', f'Radfahren auf Privatwegen in der freien Natur ist <strong>erlaubt</strong>, soweit sich die Wege dafür eignen.{BNS28} Im Wald nur auf Straßen und geeigneten Wegen.{BNS30}',
     f'Im Wald und auf Forststraßen ist das Rad <strong>tabu</strong>, solange Eigentümer oder Wegerhalter es nicht ausdrücklich erlauben.{BML}{OEGV}'],
    ['Welche Wege?', f'„Geeignet“ ist kein fester Wert: Untergrund, Breite, Steigung, Kurven, Übersicht und Fußgängerverkehr zählen. Über die Eignung entscheiden die unteren Naturschutzbehörden.{VB}',
     f'Nur vertraglich freigegebene Strecken mit der einheitlichen Tiroler MTB-Beschilderung.{TIR}{TIRW}'],
    ['Vorrang', f'Fußgänger haben Vorrang.{BNS28}', 'Rücksicht auf Fußgänger, Forstbetrieb und Weidevieh; Forststraßen sind Arbeitsflächen.' + BML],
    ['Saison', f'Ganzjährig – außer wo eine Schutzgebietsregelung das Radfahren einschränkt.{VG}',
     f'Freigegebene Routen gelten vom 1. April bis 31. Oktober.{TIRP}{STD}'],
    ['Pedelec', f'Pedelecs mit höchstens 250 W, deren Unterstützung bei 25 km/h endet, dürfen geeignete Wege befahren. S-Pedelecs und E-Bikes, die ohne Treten fahren, sind keine „Fahrzeuge ohne Motorkraft“.{VB}',
     'Keine eigene Landesregel gefunden – Beschilderung vor Ort beachten.'],
    ['Netz', 'Kein eigenes Routennetz nötig, das Recht gilt auf allen geeigneten Wegen.',
     f'Rund 7.200 km freigegebene Mountainbike-Routen und 400 km Singletrails.{TIRP2}'],
]))

b.append(H2('bayern', '🇩🇪 Bayern: Betretungsrecht mit Bedingung „geeignet“'))
b.append(P(f'Grundlage ist das in der Bayerischen Verfassung verankerte Recht auf Naturgenuss. Das Naturschutzgesetz erlaubt jedermann, auf Privatwegen zu wandern und, soweit sich die Wege eignen, mit Fahrzeugen ohne Motorkraft zu fahren.{BNS28} Für den Wald gilt zusätzlich: Radfahren nur auf Straßen und geeigneten Wegen.{BNS30}'))
b.append(P(f'Was „geeignet“ heißt, regelt die Vollzugsbekanntmachung von 2020. Eine Mindestbreite gibt es nicht. Ein treppenartiger Weg kann ungeeignet sein, ebenso Wege mit Erosionsgefahr im Steilgelände. Ein Weg ist nur geeignet, wenn er ohne Gefährdung oder unzumutbare Behinderung von Fußgängern befahren werden kann; starker Ausflugsverkehr kann einen Weg ungeeignet machen. Wege, die erst durch Querfeldeinfahren entstanden sind, sind in der Regel nicht geeignet.{VB}'))
b.append(BOX(f'<strong>Almwege bei Nacht:</strong> Die Eignung kann im alpinen Gelände auf Tageszeiten beschränkt sein – die Vollzugsbekanntmachung nennt als Beispiel Almwege mit Weidetieren in der Nacht.{VB}', '#fff7ed', '#ef6c00'))
b.append(P(f'Schilder von Grundeigentümern wirken nur, wenn sie auf den gesetzlichen Grund verweisen, also auf einen ungeeigneten Weg nach Art. 28 BayNatSchG.{LT} Behörden können das Radfahren zusätzlich einschränken – das Verwaltungsgericht Bayreuth hat 2023 etwa ein per Allgemeinverfügung erlassenes Radfahrverbot außerhalb von Forststraßen und markierten Strecken geprüft.{VG}'))

LKM = q('Landkreis Miesbach: Unterlagen zweite Auslegung der Landschaftsschutzgebiete (Entwurf von Ende 2025, nicht beschlossen)', 'https://www.landkreis-miesbach.de/Bauen-Sicherheit-Umwelt/Umwelt-und-Naturschutz/Ausweisungsverfahren-Landschaftsschutzgebiete/Unterlagen-2-Auslegung/')
DAVLSG = q('DAV: Massive Einschränkungen zum Radfahren in Landschaftsschutzgebieten im Landkreis Miesbach vorgesehen', 'https://www.alpenverein.de/verband/natur-und-klima/natur/naturschutzverfahren-und-raumordnung/massive-einschraenkungen-zum-radfahren-in-landschaftsschutzgebieten-im-landkreis-miesbach-vorgesehen')
SN = q('DAV-Stellungnahme vom 11.08.2025 zu den LSG-Verordnungen im Landkreis Miesbach (PDF)', 'https://www.alpenverein.de/files/250811-sn-dav-lsg-miesbach.pdf')
KTM = q('Merkur: Landschaftsschutz – Kreistag schlägt gemeinsam neuen Weg ein (21.10.2026)', 'https://www.merkur.de/lokales/region-miesbach/miesbach-ort29062/landschaftsschutz-kreistag-schlaegt-gemeinsam-neuen-weg-ein-94552401.html')
LKG = q('Landkreis Miesbach: Ausweisungsverfahren Landschaftsschutzgebiete, mit Rechtsgutachten vom Juli 2026', 'https://www.landkreis-miesbach.de/Bauen-Sicherheit-Umwelt/Umwelt-und-Naturschutz/Ausweisungsverfahren-Landschaftsschutzgebiete/')
b.append(H2('miesbach', '⚠️ Landkreis Miesbach: Regel für schmale Wege offen', 'Betrifft auch den Spitzingsee. Stand 27. Dezember 2026.'))
b.append(P(f'Eine 1,5-Meter-Regel ist <strong>nicht beschlossen</strong>. Der Landkreis Miesbach ordnet seine Landschaftsschutzgebiete neu, darunter „Spitzingsee und Umgebung“, „Schliersee und Umgebung“, „Tegernsee und Umgebung“ und das Weißachtal.{SN} Der Entwurf von Ende 2025 hätte das Radfahren auf Wegen unter 1,5 m Breite eingeschränkt: in bestimmten Zonen oder, ohne Zonen, ab 1. April 2027 im ganzen Schutzgebiet.{LKM} In den bisherigen Verordnungen aus den 1950er-Jahren steht keine eigene Regel zum Radfahren.{DAVLSG}'))
b.append(P(f'Am 21. Oktober 2026 hat der Kreistag einen neuen Weg eingeschlagen: Die Gebiete werden neu zugeschnitten und in Zonen mit passenden Regeln geteilt, wo nötig auch für die Freizeitnutzung. Die Verwaltung schreibt dafür neue Verordnungen, einen Termin gibt es noch nicht.{KTM} Zu abgestuften Zonen hatte ein Rechtsgutachten geraten.{LKG} DAV und DIMB lehnen eine pauschale Mindestbreite ab, weil sie kein geeignetes Schutzkriterium sei und sich im Gelände kaum erkennen lasse.{SN}'))
b.append(BOX('<strong>Was das für die Touren hier heißt:</strong> Die Gravel-Touren dieser Seite laufen fast durchweg auf Forststraßen, Almwegen und Radwegen, die breiter als 1,5 m sind. Eine Regel für schmale Wege träfe vor allem Pfade und Trails – etwa die Schiebe- und Tragepassage über den Freudenreichsattel auf dem Rückweg von Rosenheim. Schilder vor Ort gehen immer vor.', '#fff7ed', '#ef6c00'))

b.append(H2('tirol', '🇦🇹 Tirol: Verbot mit Freigabe per Vertrag'))
b.append(P(f'Zu Fuß ist der Wald in Österreich für alle zur Erholung offen – mit dem Rad aber nicht: Wer im Wald oder auf einer Forststraße fahren will, braucht das Okay des Eigentümers oder dessen, der die Straße erhält.{BML} Wer auf einer erkennbar gesperrten Forststraße fährt, handelt unbefugt.{OEGV}'))
b.append(P(f'Tirol löst das mit dem <strong>Tiroler Mountainbike-Modell</strong>: Grundeigentümer bzw. Wegerhalter geben eine Forststraße oder einen Singletrail per Nutzungsübereinkommen mit der Gemeinde oder dem Tourismusverband frei. Das Land zahlt dafür eine Abgeltung und hat eine subsidiäre Wegerhalter-Haftpflichtversicherung abgeschlossen. Was freigegeben ist, erkennst du an den einheitlichen Tiroler MTB-Schildern.{TIR}'))
b.append(BOX(f'<strong>Winter:</strong> Die freigegebenen Tiroler Routen gelten vom 1. April bis 31. Oktober.{TIRP} Von November bis März ist eine Grenzgänger-Tour auf Tiroler Forststraßen deshalb in der Regel nicht legal – auch wenn kein Schnee liegt.{STD}', '#fdecea', '#c62828'))

b.append(H2('touren', '🚴 Was das für die Grenzgänger-Touren heißt'))
b.append(UL([
    'Auf bayerischer Seite – Firstalm, Spitzingsee, Valepp – führen die Touren über Forststraßen und Radwege. Einschränkungen durch Schilder oder Schutzgebiete vor Ort gehen vor.',
    f'Ab der Grenze zählen nur freigegebene Routen. Vor jeder Tour auf <a href="https://radrouting.tirol/" target="_blank" rel="noopener">radrouting.tirol</a> prüfen, ob die Strecke im offiziellen Netz liegt.{RR}',
    'Die 11 Tirol-Touren sind für die Saison April bis Oktober gedacht.',
    'Forststraßen sind Arbeitsflächen: Holz auf der Fahrbahn, Forstfahrzeuge und Weidevieh sind normal – auf Sicht fahren.' + BML,
]))
A342 = q('Alpbachtal Tourismus: MTB-Route 342 Erzherzog-Johann-Tour (Anschluss an Route 325 Richtung Ackernalm/Valepp)', 'https://www.alpbachtal.at/de/suchen-buchen/touren/Erzherzog-Johann-Tour-342_tour_10446')
b.append(BOX(f'<strong>Beispiel GG-AT-01 (Firstalm – Innsbruck):</strong> Auf Tiroler Seite liegt der Abschnitt Valepp – Erzherzog-Johann-Klause im offiziellen Netz: Die MTB-Route 325 führt rund ums Sonnwendjoch Richtung Ackernalm und Valepp, die Route 342 „Erzherzog-Johann-Tour“ zur Klause, mit Abzweig auf die Route 344 zum Kaiserhaus und zur Gufferthütte.{A342} Sperrungen wegen Holzarbeiten gehen trotzdem vor. <a href="/gravel.html#sec-tirol">Zu den Grenzgänger-Touren →</a>'))

b.append(H2('checkliste', '✅ Checkliste vor der Grenzgänger-Tour', 'Eigene Empfehlung, kein Gesetzestext.'))
b.append(UL([
    'Datum prüfen: zwischen 1. April und 31. Oktober?',
    'Strecke auf radrouting.tirol gegenprüfen; die GPX-Dateien sind mit BRouter berechnet und kennen keine Freigaben.',
    'Pedelec: nur Klasse bis 25 km/h und 250 W – S-Pedelecs gehören in Bayern nicht auf Forstwege.',
    'Weidegatter schließen, Fußgängern Vorrang geben, nicht in der Dämmerung durchs Wild fahren.',
    'Rückweg planen: Bahn ab Innsbruck, Kufstein oder Jenbach statt Nachtfahrt über den Pass.',
]))
b.append(q.liste())

seite('content/gravel/rechtslage-bayern-tirol.html',
      'Gravel & MTB: Rechtslage Bayern und Tirol im Vergleich',
      '⚖️ Radfahren auf Forststraßen: Bayern und Tirol im Vergleich',
      'In Bayern ist Radfahren auf geeigneten Wegen erlaubt, in Tirol auf Forststraßen grundsätzlich verboten – außer auf freigegebenen Routen. Was das für Touren über die Grenze heißt, mit Gesetzesquellen.',
      FIG('oebf-malerschlag-valeppstrasse.jpg', 'Forststraße der Österreichischen Bundesforste bei der Valepp', 'Schranken an der Malerschlag-Valeppstraße der Österreichischen Bundesforste: „Forststraße – gilt nicht für Radfahrer“. Das Fahrverbot gilt hier also nicht fürs Rad (eigenes Foto, Juli 2026).'),
      [('kurz', '⚖️ Der Unterschied'), ('bayern', '🇩🇪 Bayern'), ('miesbach', '⚠️ 1,5-m-Regel'), ('tirol', '🇦🇹 Tirol'), ('touren', '🚴 Die Touren'), ('checkliste', '✅ Checkliste'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Gravel und Mountainbike auf Forststraßen: Bayern (Art. 28, 30 BayNatSchG) und Tirol (Forstgesetz, Tiroler MTB-Modell, Saison 1.4.–31.10.) im Vergleich – mit Quellen.',
      'Rechtslage Gravel Bayern/Tirol', 'Weiter: <a href="/gravel.html">Gravel ab der Firstalm</a> · <a href="/content/mtb/index.html">Mountainbike</a> · <a href="/content/sicherheit/index.html">Sicherheit</a>')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
