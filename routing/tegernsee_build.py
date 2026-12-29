"""Seite „Ein Tag am Tegernsee“ (/content/tegernsee/). Aufruf: python3 routing/tegernsee_build.py
Einmal im Jahr prüfen: Schiffsfahrplan (SCHIFF in js/tegernsee.js und Tabelle), Wallbergbahn-Saison, Bus 360. Hüttenzeiten stehen nur in huetten.html."""
import sys; sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, UL, FIG
q = Q('Stand: 29. Dezember 2026. Fahrpläne und Öffnungszeiten vor dem Losfahren beim Betreiber prüfen.')
SCH = ('Bayerische Seenschifffahrt – Fahrplan Tegernsee 5.10.2026 bis 30.4.2027 (PDF)', 'https://www.seenschifffahrt.de/fileadmin/user_upload/Fahrplaene/TS/TS_timetable_winter_2026-27.pdf')
WAL = ('Wallbergbahn – Betriebszeiten im Winter', 'https://www.wallbergbahn.de/winter/betriebszeiten/')
DAV = ('Alpenverein München & Oberland – Bahn und Bus im Oberland, Winter 2026/27 (PDF)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/bNwTvBzKKrd1lPjvRbvmAg/netz-oberland-winter-2026-12-13.pdf')
B360 = ('MVV – Fahrplan Bus 360 Tegernsee – Moni-Alm, gültig 13.12.2026 bis 31.10.2027 (PDF)', 'https://efa.mvv-muenchen.de/ttb2/mvv_19360___H_s27_1.pdf')
NETZ = ('MVV – Netzplan 2027, Gesamtnetz (PDF)', 'https://www.mvv-muenchen.de/fileadmin/mediapool/downloads/plaene/netzplaene/2027/2027_layout_MVV_Regio_A0_GESAMT_SCREEN.pdf')
LFU = ('Bayerisches Landesamt für Umwelt, Gewässerkundlicher Dienst – Messstelle Gmund (CC BY 4.0)', 'https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/gmund_tegernsee-18201303/messwerte')
CSS = '''<style>.ts-j{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:10px;margin:16px 0 6px}.ts-j>div{background:#17352a;color:#fff;border-radius:8px;padding:16px}.ts-j b{display:block;font-size:1.45rem;line-height:1.2;color:#fff}.ts-j span{display:block;font-size:.95rem;color:#dce8de;margin-bottom:4px}.ts-j p{margin:6px 0 0;font-size:.98rem;line-height:1.45;color:#fff}.ts-j a{color:#fff!important;text-decoration:underline!important}
.ts-t{border-top:1px solid #b9c6b8;padding:16px 0 6px}.ts-t h3{margin:0 0 4px;color:#17352a;font-size:1.15rem;line-height:1.3}.ts-t ol{margin:8px 0 10px;padding-left:1.4em;line-height:1.55}.ts-t li{margin:0 0 5px}.ts-t>p{margin:0 0 6px;line-height:1.55}
.ts-w{list-style:none;margin:10px 0;padding:0}.ts-w li{border-top:1px solid #b9c6b8;padding:12px 0;line-height:1.5}.ts-w strong{display:block;font-size:1.08rem}
.ts-f{width:100%;border-collapse:collapse;margin:10px 0}.ts-f th,.ts-f td{text-align:left;padding:9px 6px;border-bottom:1px solid #b9c6b8;vertical-align:top;line-height:1.35}.ts-f td+td,.ts-f th+th{white-space:nowrap;text-align:right}</style>'''
JETZT = '''<div class="ts-j" id="jetzt"><div><span>Wasser bei Gmund</span><b id="ts-w">…</b><p id="ts-w2">wird geladen</p></div><div><span>Schiff ab Bräustüberl</span><b id="ts-s">Fahrplan</b><p id="ts-s2"><a href="#schiff">Zeiten weiter unten</a></p></div><div><span>Wallbergbahn</span><b id="ts-b">Zeiten</b><p id="ts-b2"><a href="https://www.wallbergbahn.de/">beim Betreiber</a></p></div></div>'''
def TAG(t, satz, schritte, ende=''): return f'<section class="ts-t"><h3>{t}</h3><p>{satz}</p><ol>' + ''.join(f'<li>{s}</li>' for s in schritte) + f'</ol>{ende}</section>'
def HU(a, n, t): return f'<li><strong><a href="/huetten.html#{a}">{n.replace(' m', chr(160) + 'm')}</a></strong>{t}</li>'
def T(kopf, zeilen): return '<table class="ts-f"><thead><tr>' + ''.join(f'<th scope="col">{k}</th>' for k in kopf) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in zeilen) + '</tbody></table>'
b = [CSS, JETZT, f'<p style="font-size:.9rem;margin:4px 0 0">Wassertemperatur gemessen{q(*LFU)}, Schiff und Bahn nach Fahrplan{q(*SCH)}{q(*WAL)}.</p>',
 H2('tage', 'Vier Ideen für einen Tag'),
 TAG('Ohne Auto: Aussicht und Bräustüberl', 'Alles zu Fuß ab dem Bahnhof Tegernsee. Montags hat die Neureuth zu.', [
   f'Mit der RB 57 von München nach Tegernsee, gut eine Stunde.{q(*DAV)}', 'Zu Fuß hinauf zur <a href="/huetten.html#neureuth">Neureuth</a> (1.264 m), rund 1:30 Stunden. Dort nur Bargeld.',
   'Zurück hinunter in den Ort und ins <a href="/restaurants.html">Bräustüberl</a> im Schloss.', f'Der letzte Zug nach München fährt um 22:52 Uhr.{q(*DAV)}']),
 TAG('Mit der Bahn auf den Wallberg', 'Viel Aussicht mit wenig Gehen, auch im Winter.', [
   f'Bus 356 ab Bahnhof Tegernsee bis Wallbergbahn, etwa jede Stunde.{q(*DAV)}', f'Die Gondel fährt bis 29. März 2027 täglich von 8:45 bis 16:30 Uhr.{q(*WAL)}',
   'Von der Bergstation sind es 15 Minuten zum <a href="/huetten.html#altes-wallberghaus">Alten Wallberghaus</a>. Montag und Dienstag ist dort zu.'],
   f'<p>Die Rodelbahn ist 6,5 km lang und steil, nichts für kleine Kinder. Sie öffnet nur bei genug Naturschnee.{q(*WAL)} <a href="https://www.wallbergbahn.de/" target="_blank" rel="noopener">Heutiger Stand beim Betreiber</a>.</p>'),
 TAG('Über den See und zurück', 'Mit dem Schiff hinüber nach Bad Wiessee, mit dem Bus heim. Geht nur, wenn das Schiff fährt.', [
   'Am Bräustüberl oder am Rathaus einsteigen. Nach gut 20 Minuten ist Bad Wiessee, Ortsmitte erreicht.', f'Einmal aussteigen und später weiterfahren ist auf der Südrunde erlaubt.{q(*SCH)}',
   f'Zurück geht es auch ohne Schiff: Der Ringbus 359 verbindet Tegernsee, Rottach-Egern, Bad Wiessee und Gmund.{q(*DAV)}'],
   '<p><b>Bis 10. Januar:</b> Wer eine ganze Runde fahren will, muss am Bräustüberl spätestens um 15:44 Uhr einsteigen. Das Schiff um 16:44 Uhr endet in Abwinkl auf der anderen Seite.</p>'),
 TAG('Von der Oberen Firstalm hinunter zum See', 'Nur in der schneefreien Zeit.', [
   'Von der Alm über den Freudenreichsattel zur Freudenreichalm.', 'Weiter an der Kühzaglalm vorbei bis Rottach-Egern: 9,5 km, fast nur bergab.', 'Selbst gegangen in rund 2,5 Stunden.'],
   '<p><a href="/content/wandern/touren/w35.html">Karte, Höhenprofil und GPX zur Tour</a></p>'),
 '<p>Regen? Museen, Bäder und Brennereien stehen unter <a href="/content/schlechtwetter/index.html">Schlechtwetter</a>.</p>',
 H2('zufuss', 'Zu Fuß vom See zur Hütte'), '<ul class="ts-w">',
 HU('neureuth', 'Neureuth, 1.264 m', '1:30 Stunden ab Bahnhof Tegernsee, 1:15 ab Gmund-Gasse'), HU('riederstein', 'Riederstein am Galaun, 1.060 m', '1 Stunde ab Tegernsee, 45 Minuten ab Rottach-Egern'),
 HU('aueralm', 'Aueralm, 1.266 m', '1:30 Stunden ab Bad Wiessee, Parkplatz Sonnenbichl'), HU('hirschberghaus', 'Hirschberghaus, 1.511 m', '2 Stunden ab Parkplatz Scharling'), HU('altes-wallberghaus', 'Altes Wallberghaus, 1.512 m', '2:30 Stunden ab Talstation Wallbergbahn'), '</ul>',
 P('Öffnungszeiten, Ruhetage und wo es nur mit Bargeld geht, stehen bei jeder Hütte im <a href="/huetten.html">Hüttenführer</a>. Im Winter vorher die <a href="/content/winter/index.html">Lage am Berg</a> ansehen.'),
 H2('schiff', 'Schiff: wann es fährt'),
 P(f'Diesen Winter fährt es vom 25. Dezember bis 10. Januar stündlich auf der Südrunde, danach wieder ab 20. März 2027.{q(*SCH)} Eine Runde dauert eine Stunde. Karten gibt es an Bord. Bei Nebel, Sturm oder Eis kann es ausfallen.'),
 '<h3 style="margin:18px 0 0;font-size:1.05rem">25. Dezember bis 10. Januar</h3>',
 T(['Anlegestelle', 'erste', 'letzte'], [('Rottach-Egern, Überfahrt', '11:26', '16:26'), ('Rottach-Egern, Strandbad', '11:34', '16:34'), ('Tegernsee, Bräustüberl', '11:44', '16:44'), ('Tegernsee, Rathaus Steg 2', '11:50', '16:50'), ('Bad Wiessee, Ortsmitte', '12:06', '17:06'), ('Bad Wiessee, Abwinkl', '12:16', '16:16')]),
 H2('bus', 'Bahn und Bus'),
 P(f'Ein Fahrschein gilt für Bahn und Bus, der Landkreis gehört zum MVV. Mehr dazu unter <a href="/anreise.html">Anreise</a>.'),
 '<ul class="ts-w">' + f'<li><strong>RB 57</strong>München – Holzkirchen – Gmund – Tegernsee. Am Wochenende jede halbe Stunde, werktags jede Stunde.{q(*DAV)}</li><li><strong>359, Ringbus</strong>Tegernsee – Rottach-Egern – Bad Wiessee – Gmund.{q(*DAV)}</li><li><strong>356</strong>Tegernsee – Rottach-Egern – Wallbergbahn – Kreuth.{q(*DAV)}</li><li><strong>360</strong>Tegernsee – Rottach-Egern – Moni-Alm. Letzte Rückfahrt ab Moni-Alm um 17 Uhr.{q(*B360)}</li><li><strong>355</strong>Tegernsee – Gmund – Schliersee – Neuhaus: verbindet die beiden Seen ohne Umweg über Holzkirchen.{q(*NETZ)}</li></ul>',
 P('Genaue Zeiten für den eigenen Tag: <a href="https://www.mvv-muenchen.de/" target="_blank" rel="noopener">MVV-Auskunft</a>.'),
 H2('rueber', 'Hinüber zum Spitzingsee'),
 P('Die <a href="/huetten.html#moni-alm">Moni-Alm</a> liegt zwischen beiden Seen. Bis dorthin fährt der Bus 360, von dort ist die Obere Firstalm zu Fuß in rund einer Stunde erreichbar. Zwischen Moni-Alm und Valepp gibt es keinen Bus.'),
 H2('sommer', 'Baden im Sommer'),
 P('Freie Badeplätze, Strandbäder, Hundestrände und Wasserqualität: <a href="/content/limnologie/index.html">Seen und Baden</a>.'),
 P('Zum Nachbarn: <a href="/content/schliersee/index.html">Ein Tag am Schliersee</a>.'),
 q.liste().replace('📚 ', ''), '<script src="/js/tegernsee.js?v=20261229a" defer></script>']
if __name__ == '__main__':
    seite('content/tegernsee/index.html', 'Ein Tag am Tegernsee: Schiff, Wallberg, Wandern, Bus und Bahn', 'Ein Tag am Tegernsee', 'Was heute fährt, wohin es zu Fuß geht und wie es ohne Auto klappt.',
          FIG('tegernsee-see.webp', 'Blick über den Tegernsee mit Schilf am Ufer und Schnee auf den Bergen', 'Eigene Aufnahme.'),
          [('jetzt', 'Heute'), ('tage', 'Ideen'), ('zufuss', 'Hütten'), ('schiff', 'Schiff'), ('bus', 'Bahn & Bus')], ''.join(b),
          'Tegernsee ohne Auto oder mit: Wassertemperatur jetzt, Schiffsfahrplan Winter 2026/27, Wallbergbahn, Hütten mit Gehzeiten und die Buslinien 355, 356, 359, 360.', 'Tegernsee', '← <a href="/content/regional/index.html">Die Region</a> · <a href="/content/wandern/index.html">Wandern</a>')
