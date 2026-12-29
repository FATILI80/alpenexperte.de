"""Seite „Ein Tag am Schliersee“ (/content/schliersee/). Aufruf: python3 routing/schliersee_build.py
Einmal im Jahr prüfen: Saison von Schiff und Schliersbergbahn (auch in js/schliersee.js), Bus 362. Hüttenzeiten stehen nur in huetten.html, Museen nur unter Schlechtwetter."""
import sys; sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, FIG
from tegernsee_build import CSS, TAG, HU
q = Q('Stand: 29. Dezember 2026. Fahrpläne und Öffnungszeiten vor dem Losfahren beim Betreiber prüfen.')
SB = ('Schliersbergalm – Seilbahn, Fahrtzeiten und Fragen', 'https://schliersbergalm.com/kontakt/')
SCH = ('Alpenregion Tegernsee Schliersee – Schliersee Schifffahrt', 'https://www.tegernsee-schliersee.de/a-schliersee-schifffahrt')
RUND = ('Alpenregion Tegernsee Schliersee – Rundweg um den Schliersee', 'https://barrierefrei.tegernsee-schliersee.de/aktiv-sein/rundweg-um-den-schliersee')
FAQ = ('Schliersee Schifffahrt – Häufige Fragen', 'https://www.schlierseeschifffahrt.de/häufige-fragen')
INSEL = ('Alpenregion Tegernsee Schliersee – Insel Wörth', 'https://www.tegernsee-schliersee.de/a-insel-im-see')
B362 = ('MVV – Fahrplan Bus 362 Schliersee – Neuhaus – Spitzingsee, gültig 13.12.2026 bis 31.10.2027 (PDF)', 'https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27_1.pdf')
DAV = ('Alpenverein München & Oberland – Bahn und Bus im Oberland, Winter 2026/27 (PDF)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/bNwTvBzKKrd1lPjvRbvmAg/netz-oberland-winter-2026-12-13.pdf')
NETZ = ('MVV – Netzplan 2027, Gesamtnetz (PDF)', 'https://www.mvv-muenchen.de/fileadmin/mediapool/downloads/plaene/netzplaene/2027/2027_layout_MVV_Regio_A0_GESAMT_SCREEN.pdf')
LFU = ('Bayerisches Landesamt für Umwelt, Gewässerkundlicher Dienst – Messstelle Schliersee (CC BY 4.0)', 'https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/schliersee-18222008/messwerte')
JETZT = '''<div class="ts-j" id="jetzt"><div><span>Wasser im Schliersee</span><b id="ts-w">…</b><p id="ts-w2">wird geladen</p></div><div><span>Schliersbergbahn</span><b id="ts-b">Zeiten</b><p id="ts-b2"><a href="https://schliersbergalm.com/">beim Betreiber</a></p></div><div><span>Schiff ab Vitalwelt</span><b id="ts-s">Mai bis September</b><p id="ts-s2">täglich ab 11 Uhr</p></div></div>'''
b = [CSS, JETZT, f'<p style="font-size:.9rem;margin:4px 0 0">Wassertemperatur gemessen{q(*LFU)}, Bahn und Schiff nach den üblichen Zeiten{q(*SB)}{q(*SCH)}.</p>',
 H2('tage', 'Vier Ideen für einen Tag'),
 TAG('Einmal um den See', 'Fast eben und das ganze Jahr machbar, auch mit dem Kinderwagen.', [
   f'Start an der Vitalwelt oder am Kurpark. Die Runde ist rund 7 km lang{q(*RUND)}, das sind etwa 2 Stunden.', 'Am Weg liegt der Baumerlebnispfad für Kinder.',
   'Einkehr am Schluss: Cafés und Wirtshäuser im Ort stehen unter <a href="/restaurants.html">Restaurants</a>.']),
 TAG('Hinauf zur Schliersbergalm', 'Der schnellste Blick von oben auf den See.', [
   f'Mit der Seilbahn in 4 bis 5 Minuten, spätestens alle Viertelstunde. Zu Fuß rund eine Stunde ab Dekan-Maier-Weg.{q(*SB)}', 'Oben: Einkehr, Spielplatz und Minigolf.',
   f'Die Sommerrodelbahn fährt nur, wenn es trocken ist und kein Schnee liegt.{q(*SB)}']),
 TAG('Wenn es regnet', 'Drei Ziele in Neuhaus, Schliersee und Hausham.', [
   'Whisky-Destillerie SLYRS in Neuhaus, das ganze Jahr täglich offen, rund 1 km vom Bahnhof Fischhausen-Neuhaus.', 'Lantenhammer in Hausham, an Feiertagen zu.', 'Wasmeier-Freilichtmuseum: im Winter geschlossen, wieder ab 26. März 2027.'],
   '<p><a href="/content/schlechtwetter/index.html">Adressen und Öffnungszeiten</a></p>'),
 TAG('Von der Oberen Firstalm hinunter', 'Drei Wege ins Tal, zurück geht es mit Bahn und Bus. Nur in der schneefreien Zeit.', [
   '<a href="/content/wandern/touren/w33.html">Zu den Josefsthaler Wasserfällen</a>: 4,6 km, rund 1:40 Stunden, nur bergab.', '<a href="/content/wandern/touren/w29.html">Über das Bodenschneidhaus nach Neuhaus</a>: 7 km, rund 2:40 Stunden bis zum Bahnhof.',
   '<a href="/content/wandern/touren/w31.html">Über die Schliersbergalm nach Schliersee</a>: 13,7 km, knapp 5 Stunden.'], '<p>Karte, Höhenprofil und GPX sind bei jeder Tour dabei.</p>'),
 H2('zufuss', 'Zu Fuß vom See zur Hütte'), '<h3 style="margin:14px 0 0;font-size:1.05rem">Auch im Winter offen</h3><ul class="ts-w">',
 HU('schliersbergalm', 'Schliersbergalm, 1.061 m', 'rund 1 Stunde ab Schliersee, oder mit der Seilbahn'), HU('almbad-huberspitz', 'Almbad Huberspitz, 1.050 m', '35 bis 40 Minuten ab Hausham, nur Freitag bis Sonntag und feiertags'), HU('bodenschneidhaus', 'Bodenschneidhaus, 1.365 m', '1:30 Stunden ab Neuhaus, 2 Stunden ab Schliersee'),
 '</ul><h3 style="margin:14px 0 0;font-size:1.05rem">Nur in der Almsaison</h3><ul class="ts-w">', HU('gindelalm', 'Gindelalm, 1.242 m', '1:30 Stunden ab Schliersee oder Hausham'), HU('kreuzbergalm', 'Kreuzbergalm, 1.223 m', '1:30 Stunden ab Parkplatz Hennerer'), HU('ankelalm', 'Ankelalm, 1.285 m', '1:30 Stunden ab Neuhaus'), '</ul>',
 P('Ruhetage und wo es nur mit Bargeld geht, stehen im <a href="/huetten.html">Hüttenführer</a>. Im Winter vorher die <a href="/content/winter/index.html">Lage am Berg</a> ansehen.'),
 H2('schiff', 'Schiff und Insel'),
 P(f'Von Mai bis September fährt das Schiff täglich zwischen 11 und 17 Uhr, jede Stunde ab Vitalwelt. Eine Rundfahrt dauert 45 Minuten. Es fährt ab 10 Personen, im April und Oktober nur bei schönem Wetter.{q(*SCH)}'),
 P(f'An der Insel Wörth mitten im See hält das Schiff nur, wenn sie für Tagesgäste offen ist. Das steht dann am Steg der Vitalwelt.{q(*FAQ)} Laut Tourist-Info wird sie derzeit nicht angefahren.{q(*INSEL)} Auskunft gibt die Schifffahrt unter <a href="tel:+498026922786">08026 922786</a>.'),
 H2('bus', 'Bahn und Bus'),
 P('Ein Fahrschein gilt für Bahn und Bus, der Landkreis gehört zum MVV. Mehr dazu unter <a href="/anreise.html">Anreise</a>.'),
 '<ul class="ts-w">' + f'<li><strong>RB 55</strong>München – Miesbach – Hausham – Schliersee – Fischhausen-Neuhaus – Bayrischzell, jede Stunde.{q(*DAV)}</li><li><strong>362</strong>Schliersee – Neuhaus – Spitzingsattel – Spitzingsee. Vom Bahnhof Schliersee zum Sattel braucht er rund 15 bis 20 Minuten.{q(*B362)}</li><li><strong>355</strong>Schliersee – Gmund – Tegernsee: verbindet die beiden Seen ohne Umweg über Holzkirchen.{q(*NETZ)}</li></ul>',
 P('Genaue Zeiten für den eigenen Tag: <a href="https://www.mvv-muenchen.de/" target="_blank" rel="noopener">MVV-Auskunft</a>. Wann abends der letzte Bus vom Berg fährt, steht unter <a href="/content/heimweg/index.html">Heimweg</a>.'),
 H2('sommer', 'Baden im Sommer'),
 P('Strandbad, freie Badestellen und Wasserqualität: <a href="/content/limnologie/index.html">Seen und Baden</a>.'),
 P('Zum Nachbarn: <a href="/content/tegernsee/index.html">Ein Tag am Tegernsee</a>.'),
 q.liste().replace('📚 ', ''), '<script src="/js/schliersee.js?v=20261229a" defer></script>']
if __name__ == '__main__':
    seite('content/schliersee/index.html', 'Ein Tag am Schliersee: Rundweg, Schliersbergalm, Schiff, Bus und Bahn', 'Ein Tag am Schliersee', 'Um den See, hinauf zur Alm, und was bei Regen geht.',
          FIG('Schliersbergalmausblickschliersee.webp', 'Blick von der Schliersbergalm über den Schliersee', 'Blick von der Schliersbergalm, eigene Aufnahme.'),
          [('jetzt', 'Heute'), ('tage', 'Ideen'), ('zufuss', 'Hütten'), ('schiff', 'Schiff'), ('bus', 'Bahn & Bus')], ''.join(b),
          'Schliersee an einem Tag: Wassertemperatur jetzt, Rundweg um den See, Schliersbergbahn, Hütten mit Gehzeiten, Schiffsrundfahrt, Regentipps und Bus 362 und 355.', 'Schliersee', '← <a href="/content/regional/index.html">Die Region</a> · <a href="/content/wandern/index.html">Wandern</a>')
