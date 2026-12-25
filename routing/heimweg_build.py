#!/usr/bin/env python3
"""Heimweg am Abend -> content/heimweg/index.html (letzter Bus, Taxis) und content/status/index.html (Datenstatus).
Bus: MVV-Fahrplan 362, gültig 13.12.2026 bis 31.10.2027; Zeiten stehen auch in js/blick.js. Beim Fahrplanwechsel beides ändern."""
import sys, os
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL
from schule_build import TAFEL
STAND = '25. Dezember 2026'
MVV = ('MVV / Regionalverkehr Oberbayern – Fahrplan Linie 362 (PDF, gültig 13.12.2026 bis 31.10.2027)', 'https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27_1.pdf')
LK = ('Landkreis Miesbach – Taxiunternehmen im Landkreis', 'https://www.landkreis-miesbach.de/hoibehoibe-taxi/')
GEM = ('Markt Schliersee – Gäste-Information, Taxi', 'https://www.schliersee.de/winter/service-information/gaeste-information/')
SEE = ('Taxi am See – eigene Webseite', 'https://taxiamsee.de/')
GS = ('Gelbe Seiten – Taxi in Hausham', 'https://www.gelbeseiten.de/branchen/taxi/hausham')
# Name, Ort, Anzeige, tel, Zusatz, Quelle
NAH = [('Taxi Leitner', 'Spitzingsattel', '08026 920246', '+498026920246', 'Mobil: 0173 8786693', GEM), ('Taxi Huber', 'Schliersee', '08026 4607', '+4980264607', '', LK), ('Taxi am See', 'Hausham', '08026 9298393', '+4980269298393', 'Großraumtaxi, bis 7 Fahrgäste. Mobil: 0160 3389761', SEE),
       ('Taxi Sepp', 'Hausham', '0178 6352666', '+491786352666', '', LK), ('Taxi Wullinger', 'Hausham', '0178 7120715', '+491787120715', '', LK),
       ('Taxi Lotte', 'Hausham', '0170 4450505', '+491704450505', '', LK), ('Taxi Melzer', 'Hausham', '08026 58761', '+49802658761', '', GEM)]
MB = [('Taxi Oberland', 'Miesbach', '08025 6637', '+4980256637', 'laut Gelbe Seiten rund um die Uhr', GS), ('Taxi Pektas', 'Miesbach', '08025 9936911', '+4980259936911', '', LK), ('Taxi Stegmayer', 'Miesbach', '08025 995095', '+498025995095', '', LK),
      ('Taxi Lämmer', 'Miesbach', '08025 4266', '+4980254266', '', LK), ('Taxi Bal', 'Miesbach', '015566 824075', '+4915566824075', '', LK)]
TEG = [('Taxi Tegernsee', 'Rottach-Egern', '08022 7047272', '+4980227047272', '', LK), ('Taxi Jasinski', 'Rottach-Egern', '08022 95099', '+49802295099', '', LK), ('Smiley Taxi', 'Rottach-Egern', '0170 3132800', '+491703132800', '', LK), ('Alpentaxi', 'Kreuth', '08022 670067', '+498022670067', '', LK), ('Taxi Sam', 'Gmund', '08022 3030', '+4980223030', '', LK)]
def karten(l, q): return '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:10px;margin:8px 0 14px;">' + ''.join(
    f'<div style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:12px 14px;color:#1f2933;line-height:1.5;"><div style="font-weight:700;color:#14532d;font-size:1.08rem;">{n}{q(*s)}</div><div>{o}{" · " + z if z else ""}</div>'
    f'<a href="tel:{t}" style="display:block;margin-top:8px;background:#14532d;color:#fff;text-align:center;font-weight:800;font-size:1.1rem;padding:11px;border-radius:8px;text-decoration:none;">📞 {a}</a></div>' for n, o, a, t, z, s in l) + '</div>'
def heimweg():
    q = Q(f'Stand: {STAND}. Fahrpläne und Nummern können sich ändern.')
    b = [f'<div id="hw-jetzt" aria-live="polite" style="background:#14532d;color:#fff;border-radius:12px;padding:14px 18px;margin:12px 0;line-height:1.55;">Letzter Bus ab Spitzingsattel: Montag bis Freitag 17:32 Uhr, Wochenende und Feiertag 18:02 Uhr.</div>',
         BOX('<b>Mein Tipp:</b> Ruf das Taxi eine halbe bis eine Stunde vorher an, am besten noch von der Alm. Die meisten Autos müssen erst aus dem Tal herauf, und so steht es pünktlich am Spitzingsattel.', '#fef9c3', '#a16207'),
         H2('bus', '🚌 Der letzte Bus', 'Linie 362 vom Spitzingsattel nach Neuhaus und Schliersee.'),
         TAFEL(['', 'Ab Sattel', 'Schliersee Bahnhof', 'Zug nach München'], [['Montag bis Freitag', '<b>17:32</b>', '17:52', '17:59'], ['Samstag, Sonntag, Feiertag', '<b>18:02</b>', '18:22', '18:30']]),
         P(f'Der Fahrplan gilt vom 13. Dezember 2026 bis 31. Oktober 2027.{q(*MVV)} Geh oben spätestens 45 Minuten vor der Abfahrt los. Verspätungen und Ausfälle zeigt die <a href="https://www.mvv-muenchen.de/" target="_blank" rel="noopener">MVV-Auskunft</a>.'),
         H2('taxi', '🚕 Taxi rufen', 'Danach geht es nur noch mit dem Taxi oder zu Fuß ins Tal. Antippen zum Anrufen.'),
         '<h3 style="color:#14532d;margin:14px 0 4px;">Spitzingsattel, Schliersee und Hausham</h3>', karten(NAH, q), '<h3 style="color:#14532d;margin:14px 0 4px;">Miesbach</h3>', karten(MB, q),
         '<h3 style="color:#14532d;margin:14px 0 4px;">Tegernsee, falls du dort hinunter willst</h3>', karten(TEG, q),
         P('<small>Reihenfolge nach Entfernung, keine Werbung und keine Provision. Die Nummern stehen so beim Landkreis, bei der Gemeinde oder beim Unternehmen. Angerufen haben wir sie nicht. Stimmt eine nicht mehr, sag mir bitte Bescheid.</small>'),
         H2('sagen', '🗣️ Das solltest du am Telefon sagen'),
         UL(['<b>Treffpunkt:</b> Spitzingsattel, am Parkplatz. Dort endet der Weg von der Oberen Firstalm.', '<b>Uhrzeit:</b> wann ihr unten am Sattel seid, nicht wann ihr oben losgeht', '<b>Wie viele Leute</b> und ob Schlitten, Ski oder ein Hund dabei sind', '<b>Wohin:</b> zum Beispiel Bahnhof Schliersee oder deine Unterkunft', '<b>Deine Handynummer</b>, falls es später wird']),
         P('Der Hinweg, Parkplätze und Züge stehen auf <a href="/anreise.html">Anreise &amp; Parken</a>. Bis wann abends gerodelt wird, steht bei der <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a>.'),
         '<p><a href="/downloads/aushang-heimweg.pdf" style="display:inline-block;background:#14532d;color:#fff;padding:11px 16px;border-radius:8px;text-decoration:none;font-weight:700;">🖨️ Aushang zum Ausdrucken (PDF)</a></p>', q.liste(), '<script src="/js/blick.js?v=20261225" defer></script>']
    os.makedirs('content/heimweg', exist_ok=True)
    seite('content/heimweg/index.html', 'Heimweg am Abend: letzter Bus und Taxi am Spitzingsattel', '🚕 So kommst du abends heim', 'Letzter Bus und Taxi-Nummern für den Spitzingsattel und die Obere Firstalm.', '', [('bus', 'Letzter Bus'), ('taxi', 'Taxi'), ('sagen', 'Am Telefon'), ('quellen', 'Quellen')], ''.join(b),
          'Letzter Bus ab Spitzingsattel: werktags 17:32, am Wochenende und an Feiertagen 18:02 Uhr. Danach Taxi: Telefonnummern vom Spitzingsattel, aus Schliersee, Hausham, Miesbach und vom Tegernsee.', 'Heimweg am Abend', '← <a href="/anreise.html">Anreise &amp; Parken</a> · <a href="/content/uebernachten/index.html">Oder oben übernachten</a>')
def status():
    b = ['<div id="status-box"><p>Frage die Quellen ab …</p></div><script src="/js/status.js?v=20261225" defer></script>', H2('bedeutung', '🚦 Was heißt das?'),
         UL(['<b>Aktuell:</b> Der neueste Wert ist so frisch, wie er bei dieser Quelle sein soll.', '<b>Verzögert:</b> Die Quelle antwortet, der Wert ist aber älter als üblich.', '<b>Kein Wert:</b> Die Quelle antwortet, liefert aber nichts. Beim Lawinenbericht ist das außerhalb der Saison normal.', '<b>Nicht erreichbar:</b> Unsere Abfrage ist fehlgeschlagen. Auf den anderen Seiten steht dann ein Hinweis statt einer Zahl.']),
         P('<b>Messung</b> heißt: Ein Gerät hat es gemessen. <b>Modell</b> heißt: Es ist berechnet. Wie wir rechnen und wo die Grenzen liegen, steht auf der <a href="/content/methodik/index.html">Methodenseite</a>.'),
         BOX('Für Entscheidungen am Berg gelten der <a href="https://lawinenwarndienst.bayern.de/" target="_blank" rel="noopener">Lawinenlagebericht</a> und die amtlichen Warnungen, nicht diese Seite.', '#fef9c3', '#a16207')]
    os.makedirs('content/status', exist_ok=True)
    seite('content/status/index.html', 'Datenstatus: Wie aktuell sind unsere Werte?', '🚦 Sind unsere Daten gerade aktuell?', 'Diese Seite fragt beim Öffnen jede Quelle ab und zeigt, von wann der neueste Wert ist.', '', [('bedeutung', 'Was heißt das?')], ''.join(b),
          'Datenstatus von alpenexperte.de: Messwerte, Wettervorhersage und Lawinenbericht rund um die Obere Firstalm mit Zeitpunkt des neuesten Werts.', 'Datenstatus', '← <a href="/wetter-webcams.html">Wetter &amp; Webcams</a> · <a href="/content/methodik/index.html">Methoden und Daten</a>')
if __name__ == '__main__': heimweg(); status()
