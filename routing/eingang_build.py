#!/usr/bin/env python3
"""Drei Eingänge nach Besucher: Gäste, Schulen, Behörden und Forschung -> content/eingang/*.html"""
import os, sys
sys.path.insert(0, 'routing')
from kern import seite
S = {
 'gaeste': ('Heute hier', 'Heute am Spitzingsee unterwegs? Tipp auf die Frage, die passt.', 'Tour-Vorschläge, Rodelbahn, offene Hütten, letzter Bus und Sternenhimmel am Spitzingsee: sechs Fragen, jede führt direkt zur Antwort.', [
  ('Was machen wir heute?', 'Vier kurze Fragen, dann passende Touren', '/content/heute/index.html'),
  ('Ist die Rodelbahn offen?', 'Status, Zeiten und Preise', '/content/winter/firstalm-rodelbahn.html'),
  ('Welche Hütte hat heute offen?', 'Mit Ruhetagen und Betriebsurlaub', '/content/winter/index.html#huetten-heute'),
  ('Wie kommen wir abends heim?', 'Letzter Bus und Taxi-Nummern', '/content/heimweg/index.html'),
  ('Welcher Berg ist das?', 'Rundumblick zum Mitdrehen', '/content/panorama/index.html#blick'),
  ('Was ist heute am Himmel zu sehen?', 'Mond, Planeten und Sterne', '/content/sternenhimmel/index.html#heute')])}
CSS = '<style>.eing{display:grid;gap:12px;margin:18px 0}.eing a{display:block;background:#f7f9f4;border:1px solid #b9c6b8;border-radius:6px;padding:16px 18px;text-decoration:none;color:#17352a}.eing b{display:block;font-size:1.15rem;line-height:1.3}.eing span{display:block;margin-top:4px;color:#46584c}@media(min-width:760px){.eing{grid-template-columns:1fr 1fr}}</style>'
os.makedirs('routing/abgeschaltet', exist_ok=True)  # seit 28.12.2026 abgeschaltet
for k, (t, i, d, L) in S.items():
    b = CSS + '<nav class="eing" aria-label="Fragen">' + ''.join(f'<a href="{u}"><b>{f}</b><span>{a}</span></a>' for f, a, u in L) + '</nav>'
    w = 'Auch hier: <a href="/content/schule/index.html">Schätz mal</a> · <a href="/content/behoerden/index.html">Regen und Hochwasser</a> · <a href="/content/forschung/index.html">Berge in Zahlen</a> · <a href="/content/werkzeuge/index.html">Alle Werkzeuge</a>'
    p = f'routing/abgeschaltet/{k}.html'; seite(p, 'Heute am Spitzingsee: sechs Fragen für Gäste', t, i, '', [], b, d, t, w)
    s = open(p, encoding='utf-8').read(); import re; s = re.sub(r'<nav class="kat-nav"[^>]*></nav>', '', s); open(p, 'w', encoding='utf-8').write(s)
