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
b.append(P('Die Links zur Firstalm sind <strong>keine Werbelinks</strong> – gebucht wird direkt beim Haus, ohne Vermittler.'))

b.append(H2('obere-firstalm', '⭐ Obere Firstalm (1.375 m)', 'Wenn die Tagesgäste gegangen sind, wird es auf der Alm ruhig – und am Morgen gibt es das Frühstück mit Blick über den Spitzingsattel.'))
b.append(TAB(['Zimmer', 'Preis pro Nacht', 'Hinweis'], [
    ('Doppelzimmer', '159 € inkl. Frühstück', '30 % Ermäßigung bei Belegung als Einzelzimmer'),
    ('Vierbett- & Familienzimmer', 'ab 163 € inkl. Frühstück für 2 Personen', 'je weitere erwachsene Person 51,50 €, je weiteres Kind 33 €'),
    ('Ferienwohnung (Untere Firstalm)', 'ab 110 € für 2 Personen', 'je weitere erwachsene Person 20 €, je weiteres Kind 15 €'),
]) + P('Zuzüglich Fremdenverkehrsbeitrag pro Person und Nacht: 2 € für Erwachsene, 1 € für Kinder. Hund: 15 € pro Nacht.' + q(*FA)))
b.append(UL(['<strong>Ausstattung der Zimmer:</strong> Dusche/WC, Fernseher, WLAN.' + q(*FA),
             '<strong>Gruppen ab 10 Personen:</strong> Auswahl aus Menü- und Buffetvorschlägen.' + q(*FA),
             '<strong>Küche:</strong> täglich bis 21 Uhr, Haus bis 22 Uhr geöffnet.' + q(*FA),
             '<strong>Im Winter:</strong> Mondscheinrodeln auf der beleuchteten Rodelbahn bis 22:30 Uhr, ab Januar montags Livemusik – <a href="/content/winter/firstalm-rodelbahn.html">Infos zur Rodelbahn</a> · aktueller Bahnstatus auf <a href="https://mondscheinrodeln.de/" target="_blank" rel="noopener">mondscheinrodeln.de</a>.']))
b.append(BOX('<strong>Wichtig vor der Buchung:</strong> Die Obere Firstalm ist <strong>nicht mit dem eigenen Pkw erreichbar</strong>. Ausnahme für Übernachtungsgäste: Von Mai bis Oktober kann man vom Parkplatz Kurvenlift an der HVB-Hütte vorbei bis zur Unteren Firstalm fahren; von dort sind es noch rund 200 m zu Fuß.' + q('Ferienwohnung Untere Firstalm – Inserat (holidu), Zufahrt Mai bis Oktober für Übernachtungsgäste', 'https://www.holidu.de/d/43089336') + ' Zimmer für Junggesellenabschiede oder ähnliche Partys werden nicht vergeben.' + q(*FA), '#fef2f2', '#b91c1c'))
b.append(P(BTN('Direkt auf firstalm.de buchen', 'https://www.firstalm.de/') + BTN('Anrufen: 08026 7302', 'tel:+4980267302') + BTN('E-Mail: info@firstalm.de', 'mailto:info@firstalm.de')))

from abend_box import ABEND
b.append(ABEND('uebernachten'))
b.append(H2('untere-firstalm', '🏡 Ferienwohnung an der Unteren Firstalm', 'Die Untere Firstalm gehört zur Oberen Firstalm.'))
b.append(FIG('untere-firstalm.jpg', 'Die Untere Firstalm im Firstgraben', 'Die Untere Firstalm, gut 5 Minuten unterhalb der Oberen Firstalm.'))
b.append(UL(['Rund 200 m (5 Minuten zu Fuß) unterhalb der Oberen Firstalm.' + q(*FW),
             '1 Schlafzimmer mit Doppelbett, Wohnküche, Dusche/WC.' + q(*FW),
             'Ab 110 € pro Nacht für 2 Personen; je weitere erwachsene Person 20 €, je weiteres Kind 15 €.' + q(*FA),
             'Buchung ebenfalls direkt über <a href="https://www.firstalm.de/" target="_blank" rel="noopener">firstalm.de</a>.']))

FE = ('firstalm.de – Firmenveranstaltungen, Tagungen, Hochzeiten, Hütten- und Weihnachtsfeiern (Stand 30.11.2026)', 'https://www.firstalm.de/')
b.append(H2('feiern', '🎉 Feiern, Tagen, Heiraten', 'Gruppen, Firmen und Familien – geplant und ausgerichtet von der Oberen Firstalm.'))
b.append(TAB(['Anlass', 'Was die Firstalm anbietet'], [
    ('🎄 Weihnachtsfeier', 'Empfang am Lagerfeuer mit hausgemachtem Punsch, Glühwein oder Jagatee, dazu Maronen, Lebkuchen und Weihnachtsgebäck. Programm nach Wunsch – etwa mit Nikolaus oder Krampus, Musik, Rodeln, Schneeschuhwandern oder Fackellauf. Essen als bayerisches Buffet oder weihnachtliches Menü.' + q(*FE)),
    ('💼 Tagung & Seminar', 'Neu gestalteter Tagungsraum für bis zu 25 Personen mit Beamer, Leinwand, Flipchart, Pinnwand und WLAN. Größere Gruppen bis 50 Personen in abgetrennten Gasträumen. Tagungspauschalen auf Anfrage.' + q(*FE)),
    ('🫕 Gruppen-Essen', 'Für Gruppen auf Vorbestellung: Reindl, Käsefondue oder heißer Stein – beliebt bei Firmen- und Weihnachtsfeiern (Angabe der Alm, 12/2026).'),
    ('🏢 Firmenevent', 'Produktpräsentation, Mitarbeiter- oder Kundenevent – Planung, Organisation und Durchführung auf der Alm.' + q(*FE)),
    ('💍 Hochzeit', 'Feier in der Alm oder im Biergarten; die Firstalm übernimmt die Organisation der Hochzeitsfeier.' + q(*FE)),
    ('🪕 Hüttenabend', 'Mit zünftiger Musik; dazu Brotzeit, bayerische Buffets oder Spanferkel mit Krautsalat und hausgemachten Knödeln. Bier auf Wunsch aus dem Holzfass zum Selberzapfen.' + q(*FE)),
    ('🎂 Geburtstag & Familienfeier', 'Zu jeder Jahreszeit, mit passendem Angebot.' + q(*FE)),
]))
b.append(BOX('<strong>Gut zu wissen für die Planung:</strong> Für Tagesgäste ist die Alm nicht mit dem Pkw erreichbar – vom Parkplatz Spitzingsattel sind es zu Fuß rund 40 Minuten. Übernachtungsgäste können von Mai bis Oktober bis zur Unteren Firstalm fahren. Im Winter führt der Weg über die Rodelbahn. Für Gruppen ab 10 Personen gibt es Menü- und Buffetvorschläge; Übernachtung in den Zimmern ist möglich (siehe oben). Junggesellenabschiede werden nicht aufgenommen.' + q(*FA), '#fff7ed', '#ef6c00'))
b.append(P('Individuelles Angebot direkt bei der Firstalm anfragen: ' + BTN('Anfrage per E-Mail', 'mailto:info@firstalm.de?subject=Anfrage%20Veranstaltung') + BTN('Anrufen: 08026 7302', 'tel:+4980267302')))

b.append(H2('anreise', '🚶 So kommst du hin'))
b.append(UL(['Mit dem Auto bis zum Spitzingsattel (Parken ca. 8 € pro Tag), von dort zu Fuß ca. 40 Minuten und 246 Höhenmeter.' + q(*BW),
             'Ohne Auto: mit der BRB bis Schliersee oder Fischhausen-Neuhaus, weiter mit dem Bus 362 bis Spitzingsattel – Details auf <a href="/anreise.html">Anreise &amp; Parken</a>.',
             'Im Winter ist der Weg zugleich die Rodelbahn: Beim Aufstieg am Rand gehen.']))
b.append(q.liste())

# --- Booking.com über CJ (Anzeige) – Firstalm bleibt immer oben und direkt
from urllib.parse import quote
CJ = 'https://www.anrdoezrs.net/click-101928035-13011924?sid=uebernachten&url='
ORTE = ['Spitzingsee', 'Schliersee', 'Neuhaus (Schliersee)', 'Bayrischzell', 'Fischbachau', 'Miesbach', 'Tegernsee', 'Rottach-Egern', 'Bad Wiessee', 'Kreuth']
def blink(ort):
    return CJ + quote('https://www.booking.com/searchresults.de.html?ss=' + quote(ort + ', Bayern'), safe='')
WIDGET = """<div id="bookingAffiliateWidget_9afaba33-a14f-401d-bfb3-83611e96d760" style="margin:12px 0;">
<div style="background:#f8fafc;border:1px dashed #94a3b8;border-radius:12px;padding:14px 16px;color:#1f2933;">
<p style="margin:0 0 10px;font-size:.92rem;line-height:1.5;">Die Suchmaske von Booking.com wird erst nach deinem Klick geladen. Dabei werden Daten (u. a. deine IP-Adresse) an Booking.com übertragen – siehe <a href="/datenschutz.html#booking">Datenschutz</a>.</p>
<button type="button" id="bookingLaden" style="background:#003580;color:#fff;border:0;border-radius:8px;padding:10px 16px;font-weight:700;cursor:pointer;">Booking.com-Suche laden</button></div></div>
<script>document.getElementById('bookingLaden').addEventListener('click',function(){var b=this;b.disabled=true;b.textContent='Lädt …';var s=document.createElement('script');s.src='https://www.booking.com/affiliate/prelanding_sdk';s.onload=function(){try{document.getElementById('bookingAffiliateWidget_9afaba33-a14f-401d-bfb3-83611e96d760').innerHTML='';new Booking.AffiliateWidget({"iframeSettings":{"selector":"bookingAffiliateWidget_9afaba33-a14f-401d-bfb3-83611e96d760","responsive":true},"widgetSettings":{"destinationurloverride":"https://www.jdoqocy.com/click-101928035-17319656?sid=uebernachten-widget"}});}catch(e){b.textContent='Konnte nicht geladen werden';}};document.body.appendChild(s);});</script>"""
b.insert(len(b)-1, H2('region', '🏘 Weitere Unterkünfte in der Region', 'Falls die Firstalm ausgebucht ist oder du lieber im Tal wohnst.')
 + BOX('<span style="background:#6c757d;color:#fff;padding:2px 7px;border-radius:4px;font-size:.75rem;font-weight:700;">Anzeige</span> Die folgenden Links führen zu Booking.com (Partnerprogramm über CJ). Buchst du darüber, erhalten wir eine Provision; der Preis ändert sich für dich nicht. Die Obere Firstalm buchst du bitte immer direkt.', '#f8fafc', '#94a3b8')
 + '<div style="display:flex;flex-wrap:wrap;gap:8px;margin:10px 0;">'
 + ''.join(f'<a href="{blink(o)}" target="_blank" rel="sponsored noopener nofollow" style="background:#003580;color:#fff;padding:8px 13px;border-radius:8px;text-decoration:none;font-weight:600;font-size:.9rem;">{o} →</a>' for o in ORTE)
 + '</div>'
 + WIDGET)


seite('content/uebernachten/index.html', 'Übernachten, Tagen & Feiern auf der Oberen Firstalm',
      '🛏 Übernachten & Feiern am Spitzingsee',
      'Zimmer und Ferienwohnung der Oberen Firstalm mit allen Preisen, dazu Tagungen, Weihnachtsfeiern, Hochzeiten und Hüttenabende – gebucht wird direkt beim Haus.',
      FIG('obere-firstalm-terrasse.jpg', 'Obere Firstalm', ''),
      [('obere-firstalm', '⭐ Obere Firstalm'), ('untere-firstalm', '🏡 Ferienwohnung'), ('feiern', '🎉 Feiern & Tagen'), ('anreise', '🚶 Anreise'), ('region', '🏘 Weitere Unterkünfte'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Übernachten auf der Oberen Firstalm (1.375 m): Doppelzimmer 159 €, Familienzimmer ab 163 €, Ferienwohnung ab 110 €. Tagungsraum bis 25 Personen, Weihnachtsfeiern, Hochzeiten, Hüttenabende – direkt anfragen.',
      'Übernachten', 'Weiter: <a href="/huetten.html">Hüttenführer</a> · <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a> · <a href="/gravel.html">Gravel ab der Firstalm</a>')
print('ok')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
