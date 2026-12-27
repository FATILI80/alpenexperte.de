#!/usr/bin/env python3
"""Drei Eingänge nach Besucher: Gäste, Schulen, Behörden und Forschung -> content/eingang/*.html"""
import os, sys
sys.path.insert(0, 'routing')
from kern import seite
S = {
 'gaeste': ('Für Gäste', 'Heute am Spitzingsee unterwegs? Tipp auf die Frage, die passt.', 'Tour-Vorschläge, Rodelbahn, offene Hütten, letzter Bus und Sternenhimmel am Spitzingsee: sechs Fragen, jede führt direkt zur Antwort.', [
  ('Was machen wir heute?', 'Vier kurze Fragen, dann passende Touren', '/content/heute/index.html'),
  ('Ist die Rodelbahn offen?', 'Status, Zeiten und Preise', '/content/winter/firstalm-rodelbahn.html'),
  ('Welche Hütte hat heute offen?', 'Mit Ruhetagen und Betriebsurlaub', '/content/winter/index.html#huetten-heute'),
  ('Wie kommen wir abends heim?', 'Letzter Bus und Taxi-Nummern', '/content/heimweg/index.html'),
  ('Welcher Berg ist das?', 'Rundumblick zum Mitdrehen', '/content/panorama/index.html#blick'),
  ('Was ist heute am Himmel zu sehen?', 'Mond, Planeten und Sterne', '/content/sternenhimmel/index.html#heute')]),
 'schulen': ('Für Schulen', 'Sechs Fragen für den Unterricht, beantwortet mit Daten aus der Region.', 'Unterricht mit echten Daten vom Spitzingsee: Schnee, Wettervorhersage, Höhe und Temperatur, Bergwald, Eis auf dem See und dunkle Nächte.', [
  ('Wird der Schnee weniger?', 'Rechenaufgabe mit Lösung', '/content/schule/index.html#schnee'),
  ('Wie gut war die Wettervorhersage?', 'Rechenaufgabe mit Lösung', '/content/schule/index.html#vorhersage'),
  ('Wie viel kälter ist es oben?', 'Rechenaufgabe mit Lösung', '/content/schule/index.html#hoehe'),
  ('Ist der Bergwald krank?', 'Damals und heute verglichen', '/content/natur/index.html#waldkrank'),
  ('Wann friert der Spitzingsee zu?', 'Aus Satellitenbildern abgelesen', '/content/limnologie/index.html#eis'),
  ('Wie dunkel ist die Nacht hier?', 'Und wie man das misst', '/content/sternenhimmel/index.html#wie-dunkel')]),
 'behoerden': ('Für Behörden und Forschung', 'Auswertungen für die Region, mit Quelle, Rechenweg und Dateien.', 'Langzeitdaten für Spitzingsee und Region: Hochwasser, Starkregen, Winterregen, Messreihen mit Fehlern, Dateien und Zitierhinweis.', [
  ('Wann führen die Bäche Hochwasser?', 'Leitzach, Weißach und Rottach', '/content/klima/region.html#hochwasser'),
  ('Wie stark kann es an der Alm regnen?', 'Messung neben der amtlichen Statistik', '/content/klima/region.html#starkregen'),
  ('Fällt im Winter öfter Regen statt Schnee?', 'Auswertung der Langzeitreihe', '/content/klima/region.html#regen'),
  ('Wie zuverlässig sind die Messreihen?', 'Zeitraum, Fehler und Lücken je Reihe', '/content/methodik/index.html#reihen'),
  ('Wo gibt es die Dateien?', 'Zum Herunterladen', '/content/klima/region.html#dateien'),
  ('Wie werden die Daten zitiert?', 'Muster mit Quellenangabe', '/content/methodik/index.html#zitieren')])}
CSS = '<style>.eing{display:grid;gap:12px;margin:18px 0}.eing a{display:block;background:#f7f9f4;border:1px solid #b9c6b8;border-radius:6px;padding:16px 18px;text-decoration:none;color:#17352a}.eing b{display:block;font-size:1.15rem;line-height:1.3}.eing span{display:block;margin-top:4px;color:#46584c}@media(min-width:760px){.eing{grid-template-columns:1fr 1fr}}</style>'
os.makedirs('content/eingang', exist_ok=True)
for k, (t, i, d, L) in S.items():
    b = CSS + '<nav class="eing" aria-label="Fragen">' + ''.join(f'<a href="{u}"><b>{f}</b><span>{a}</span></a>' for f, a, u in L) + '</nav>'
    w = 'Auch hier: ' + ' · '.join(f'<a href="/content/eingang/{x}.html">{S[x][0]}</a>' for x in S if x != k) + ' · <a href="/content/werkzeuge/index.html">Alle Werkzeuge</a>'
    p = f'content/eingang/{k}.html'; seite(p, t, t, i, '', [], b, d, t, w)
    s = open(p, encoding='utf-8').read(); import re; s = re.sub(r'<nav class="kat-nav"[^>]*></nav>', '', s); open(p, 'w', encoding='utf-8').write(s)
