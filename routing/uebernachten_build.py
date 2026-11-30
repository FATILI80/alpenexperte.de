#!/usr/bin/env python3
"""Übernachten (content/uebernachten/index.html): Obere Firstalm (direkt, nie über Booking) und Ferienwohnung Untere Firstalm.
Preise: firstalm.de, Stand 29.11.2026 (von Fatih übermittelt). Booking-Abschnitt für andere Orte folgt mit dem CJ-Link."""
import sys; sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, FIG, UL, TAB

q = Q('Stand: 30. November 2026. Preise und Zeiten können sich ändern – verbindlich sind die Angaben auf firstalm.de.')
FA = ('firstalm.de – Übernachtung, Preise, Hinweise (Stand 29.11.2026)', 'https://www.firstalm.de/')
FW = ('Ferienwohnung Untere Firstalm – Inserat (holidu)', 'https://www.holidu.de/d/43089336')
BW = ('bergwelten – Obere Firstalm (Zustieg)', 'https://www.bergwelten.com/h/obere-firstalm')
BTN = lambda t, u: f'<a href="{u}" target="_blank" rel="noopener" style="display:inline-block;background:#14532d;color:#fff;font-weight:700;padding:11px 20px;border-radius:9px;text-decoration:none;margin:6px 8px 6px 0;">{t}</a>'

b = []
b.append(BOX('<strong>Transparenz:</strong> Ich arbeite auf der Oberen Firstalm. Die Links zur Firstalm sind <strong>keine Werbelinks</strong> – gebucht wird direkt beim Haus, ohne Vermittler.', '#fff7ed', '#ef6c00'))

b.append(H2('obere-firstalm', '⭐ Obere Firstalm (1.375 m)', 'Wenn die Tagesgäste gegangen sind, wird es auf der Alm ruhig – und am Morgen gibt es das Frühstück mit Blick über den Spitzingsattel.'))
b.append(TAB(['Zimmer', 'Preis pro Nacht', 'Hinweis'], [
    ('Doppelzimmer', '159 € inkl. Frühstück', '30 % Ermäßigung bei Belegung als Einzelzimmer'),
    ('Vierbett- & Familienzimmer', 'ab 163 € inkl. Frühstück für 2 Personen', 'je weitere erwachsene Person 51,50 €, je weiteres Kind 33 €'),
    ('Ferienwohnung (Untere Firstalm)', 'ab 110 € für 2 Personen', 'je weitere erwachsene Person 20 €, je weiteres Kind 15 €'),
]) + P('Zuzüglich Fremdenverkehrsbeitrag pro Person und Nacht: 2 € für Erwachsene, 1 € für Kinder. Hund: 15 € pro Nacht.' + q(*FA)))
b.append(UL(['<strong>Ausstattung der Zimmer:</strong> Dusche/WC, Fernseher, WLAN.' + q(*FA),
             '<strong>Gruppen ab 10 Personen:</strong> Auswahl aus Menü- und Buffetvorschlägen.' + q(*FA),
             '<strong>Küche:</strong> täglich bis 21 Uhr, Haus bis 22 Uhr geöffnet.' + q(*FA),
             '<strong>Im Winter:</strong> Mondscheinrodeln auf der beleuchteten Rodelbahn bis 22:30 Uhr – <a href="/content/winter/firstalm-rodelbahn.html">Infos zur Rodelbahn</a>.']))
b.append(BOX('<strong>Wichtig vor der Buchung:</strong> Die Obere Firstalm ist <strong>nicht mit dem eigenen Pkw erreichbar</strong>. Zimmer für Junggesellenabschiede oder ähnliche Partys werden nicht vergeben.' + q(*FA), '#fef2f2', '#b91c1c'))
b.append(P(BTN('Direkt auf firstalm.de buchen', 'https://www.firstalm.de/') + BTN('Anrufen: 08026 7302', 'tel:+4980267302') + BTN('E-Mail: info@firstalm.de', 'mailto:info@firstalm.de')))

b.append(H2('untere-firstalm', '🏡 Ferienwohnung an der Unteren Firstalm', 'Die Untere Firstalm gehört zur Oberen Firstalm.'))
b.append(FIG('untere-firstalm.jpg', 'Die Untere Firstalm im Firstgraben', 'Die Untere Firstalm, gut 5 Minuten unterhalb der Oberen Firstalm.'))
b.append(UL(['Rund 200 m (5 Minuten zu Fuß) unterhalb der Oberen Firstalm.' + q(*FW),
             '1 Schlafzimmer mit Doppelbett, Wohnküche, Dusche/WC.' + q(*FW),
             'Ab 110 € pro Nacht für 2 Personen; je weitere erwachsene Person 20 €, je weiteres Kind 15 €.' + q(*FA),
             'Buchung ebenfalls direkt über <a href="https://www.firstalm.de/" target="_blank" rel="noopener">firstalm.de</a>.']))

b.append(H2('anreise', '🚶 So kommst du hin'))
b.append(UL(['Mit dem Auto bis zum Spitzingsattel (Parken ca. 8 € pro Tag), von dort zu Fuß ca. 40 Minuten und 246 Höhenmeter.' + q(*BW),
             'Ohne Auto: mit der BRB bis Schliersee oder Fischhausen-Neuhaus, weiter mit dem Bus 362 bis Spitzingsattel – Details auf <a href="/anreise.html">Anreise &amp; Parken</a>.',
             'Im Winter ist der Weg zugleich die Rodelbahn: Beim Aufstieg am Rand gehen.']))
b.append(q.liste())

seite('content/uebernachten/index.html', 'Übernachten auf der Oberen Firstalm',
      '🛏 Übernachten am Spitzingsee',
      'Zimmer und Ferienwohnung der Oberen Firstalm mit allen Preisen – gebucht wird direkt beim Haus.',
      FIG('obere-firstalm-terrasse.jpg', 'Obere Firstalm', ''),
      [('obere-firstalm', '⭐ Obere Firstalm'), ('untere-firstalm', '🏡 Ferienwohnung'), ('anreise', '🚶 Anreise'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Übernachten auf der Oberen Firstalm (1.375 m): Doppelzimmer 159 €, Familienzimmer ab 163 €, Ferienwohnung an der Unteren Firstalm ab 110 € – direkt buchen, ohne Vermittler.',
      'Übernachten', 'Weiter: <a href="/huetten.html">Hüttenführer</a> · <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a> · <a href="/gravel.html">Gravel ab der Firstalm</a>')
print('ok')
