#!/usr/bin/env python3
"""Häufige Fragen zum Spitzingsee -> content/faq/index.html (mit FAQPage-JSON-LD, jede Antwort mit Quelle)."""
import html, json, os, re, sys
sys.path.insert(0, 'routing')
from kern import seite, FIG

os.makedirs('content/faq', exist_ok=True)
Q = lambda t, u: f' <span style="font-size:.85rem;color:#4b5563;">(Quelle: <a href="{u}" target="_blank" rel="noopener">{t}</a>)</span>'

FRAGEN = [
 ('lage', 'Wie hoch liegt der Spitzingsee und wie groß ist er?',
  'Der See liegt auf rund 1.084 m.' + Q('Wikivoyage', 'https://de.wikivoyage.org/wiki/Spitzingsee') +
  ' Er ist etwa 950 m lang, 300 m breit und bis zu 16,3 m tief.' + Q('muenchen.de', 'https://www.muenchen.de/freizeit/seen/spitzingsee') +
  ' Mit 28 Hektar bezeichnet ihn die Bayerische Schlösserverwaltung als größten Bergsee Bayerns.' + Q('Bayerische Schlösserverwaltung', 'https://schloesser.bayern.de/englisch/lakes/objects/spitzing.htm')),
 ('gemeinde', 'Zu welcher Gemeinde gehört der Spitzingsee?',
  'Spitzingsee ist ein Ortsteil des Marktes Schliersee im Landkreis Miesbach, mit rund 200 Einwohnern.' + Q('Wikivoyage', 'https://de.wikivoyage.org/wiki/Spitzingsee') +
  ' Der See selbst gehört – wie Tegernsee und Schliersee – dem Freistaat Bayern und wird von der Bayerischen Schlösserverwaltung betreut.' + Q('Landratsamt Miesbach', 'https://www.landkreis-miesbach.de/media/custom/221_590_1.PDF')),
 ('baden', 'Darf man im Spitzingsee baden?',
  'Ja. Baden in öffentlichen Gewässern ist in Bayern im Rahmen des Gemeingebrauchs erlaubt (Art. 18 Bayerisches Wassergesetz). Eine Badeaufsicht gibt es nicht. '
  'Rechne mit kühlem Wasser: Der Spitzingsee liegt rund 300 m höher als der Schliersee und ist immer kälter.' + Q('Markt Schliersee', 'https://www.schliersee.de/sommer/schliersee-erleben/unsere-seen/') +
  ' Teile der Wasser- und Uferflächen sind Schutzzonen und mit gelben Bojen markiert – dort bitte nicht hinein.' + Q('Landratsamt Miesbach', 'https://www.landkreis-miesbach.de/media/custom/221_590_1.PDF')),
 ('rundweg', 'Wie lang ist der Rundweg um den Spitzingsee – und geht er mit Kinderwagen?',
  'Die Runde ist rund 3 km lang, fast eben und kinderwagentauglich. Plane knapp eine Stunde ein.' + Q('Alpenregion Tegernsee Schliersee', 'https://web.destination.one/en/tour/accessible-hiking-trail-around-spitzingsee') +
  ' Am Westufer ist der Weg stellenweise nur 1,40 m breit, einzelne kurze Stücke sind bis 23 % steil.' + Q('Bayern Tourismus, Reisen für Alle', 'https://erlebe.bayern/urlaub-fuer-alle/wanderweg-um-den-spitzingsee') +
  ' Im Winter ist der Weg am Ostufer meist gut geräumt, am West- und Nordufer gewalzt.' + Q('servus-schliersee.de', 'https://servus-schliersee.de/en/hiking/spitzingsee-loop-trail/') +
  ' Mehr dazu: <a href="/content/winter/schneeschuh/spitzingsee-runde.html">Spitzingsee-Runde im Winter</a>.'),
 ('oepnv', 'Wie komme ich ohne Auto zum Spitzingsee?',
  'Mit der Bahn (RB 55) bis Schliersee oder Fischhausen-Neuhaus, dann mit dem MVV-Regionalbus 362 zum Spitzingsattel, zur Taubensteinbahn oder zur Kirche Spitzingsee.' + Q('Alpenregion Tegernsee Schliersee', 'https://www.tegernsee-schliersee.de/a-berggasthof-obere-firstalm') +
  ' Den aktuellen Fahrplan gibt es beim MVV.' + Q('MVV-Fahrplan Linie 362', 'https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27_1.pdf') +
  ' Alles Weitere: <a href="/anreise.html">Anreise &amp; Parken</a>.'),
 ('parken', 'Was kostet das Parken am Spitzingsee?',
  'Am Spitzingsattel kostet der Tag 8 € (Stand November 2026, Angabe der Oberen Firstalm). Für die Parkplätze unten im Ort nennt die Obere Firstalm 5 € am Tag.' + Q('Obere Firstalm', 'https://firstalm.de/wegbeschreibung') +
  ' Preise ändern sich – an schönen Wochenenden sind die Plätze oft früh voll. Mehr auf <a href="/anreise.html">Anreise &amp; Parken</a>.'),
 ('voll', 'Wann ist am Spitzingsee viel los?',
  'An Wochenenden und bei schönem Wetter ist viel los – auf der Oberen Firstalm ist die Stimmung dann super, ruhiger wird es unter der Woche. Schlitten zum Leihen gibt es dort rund tausend, die gehen auch an vollen Tagen nicht aus (Angaben der Alm, Stand 1.12.2026). '
  'Wie voll es typischerweise zu welcher Uhrzeit ist, zeigt Google Maps beim jeweiligen Ort unter „Stoßzeiten“. Tipp: früh anreisen oder mit Bahn und Bus 362 kommen – siehe <a href="/anreise.html">Anreise &amp; Parken</a>.'),
 ('eis', 'Kann man im Winter auf den zugefrorenen Spitzingsee?',
  'Nur, wenn die Gemeinde das Eis ausdrücklich freigibt. Eine solche Freigabe ist nicht bekannt, und niemand prüft für dich, ob das Eis trägt. '
  'Bei geschlossener, tragfähiger Eisdecke werden zusätzliche Langlaufloipen auf dem See gespurt.' + Q('Wikivoyage', 'https://en.wikivoyage.org/wiki/Schliersee') +
  ' Loipen und Langlauf: <a href="/content/winter/langlauf/index.html">Langlauf</a>.'),
 ('rodeln', 'Wo kann man am Spitzingsee rodeln – auch abends?',
  'Die beleuchtete Rodelbahn an der Oberen Firstalm (ca. 2,5 km) ist von Dezember bis Mitte März bis 22:30 Uhr beleuchtet; Schlitten gibt es an der Alm zu leihen. '
  'Details und weitere Bahnen: <a href="/content/winter/firstalm-rodelbahn.html">Mondscheinrodeln</a> · <a href="/content/winter/rodeln-familie.html">alle Rodelbahnen der Region</a>.'),
 ('wild', 'Darf man im Winter überall am Spitzingsee unterwegs sein?',
  'Nein. Im Rotwandgebiet gelten Wildschutzgebiete mit Betretungsverbot abseits der markierten Wege vom 1. Dezember bis 14. Juli. Karte und Regeln: <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete am Spitzingsee</a>.'),
 ('rad', 'Darf man am Spitzingsee mit dem Mountainbike oder Gravelbike fahren?',
  'In Bayern ja, aber nur auf Wegen, die dafür geeignet sind; im angrenzenden Tirol nur auf freigegebenen Mountainbike-Routen. Für den Landkreis Miesbach steht eine 1,5-Meter-Regel im Raum. '
  'Ausführlich mit Quellen: <a href="/content/gravel/rechtslage-bayern-tirol.html">Rechtslage Bayern &amp; Tirol</a>.'),
 ('hund', 'Kann ich meinen Hund mitnehmen?',
  'Ja. Auf der Oberen Firstalm sind Hunde ausdrücklich willkommen, Wasser und Leckerlis stehen immer bereit. Unterwegs gilt Rücksicht: Auf Almen weidet im Sommer Vieh, im Winter gelten die Wildschutzgebiete. Leinenpflicht, Kühe und Regeln: <a href="/content/wandern/mit-hund.html">Wandern mit Hund</a>.'),
 ('uebernachten', 'Kann man am Spitzingsee auf einer Hütte übernachten?',
  'Ja, zum Beispiel auf der Oberen Firstalm (1.375 m) mit Zimmern und Ferienwohnung; dort sind Hunde für 15 € pro Nacht willkommen. '
  'Mehr: <a href="/content/uebernachten/index.html">Übernachten auf der Oberen Firstalm</a> · <a href="/huetten.html">Hüttenführer</a>.'),
]

body = ''
for i, frage, antwort in FRAGEN:
    body += (f'<section id="{i}" style="scroll-margin-top:120px;border-bottom:1px solid #e5e7eb;padding:4px 0 14px;">'
             f'<h2 style="color:#14532d;font-size:1.2rem;margin:20px 0 8px;">{frage}</h2>'
             f'<p style="color:#1f2933;line-height:1.65;margin:0;">{antwort}</p></section>')
body += '<p style="margin-top:18px;color:#4b5563;font-size:.9rem;">Stand: 27. Dezember 2026. Fehlt eine Frage? Schreib über die <a href="/kontakt.html">Kontaktseite</a>.</p>'

pfad = 'content/faq/index.html'
seite(pfad, 'Spitzingsee: Häufige Fragen – Baden, Parken, Bus, Rodeln',
      '❓ Spitzingsee – häufige Fragen',
      'Kurze Antworten auf das, was Gäste auf der Oberen Firstalm am häufigsten fragen – jede mit Quelle oder Link zur ausführlichen Seite.',
      FIG('spitzingsee-perfekt.jpg', 'Blick über den Spitzingsee', 'Der Spitzingsee – Foto: alpenexperte.de'),
      [(i, f.split(' ')[0] + ' …' if False else {'lage': 'Lage', 'gemeinde': 'Gemeinde', 'baden': 'Baden', 'rundweg': 'Rundweg', 'oepnv': 'Bus & Bahn', 'parken': 'Parken',
        'voll': 'Wann voll?', 'eis': 'Eis', 'rodeln': 'Rodeln', 'wild': 'Wildschutz', 'rad': 'Rad', 'hund': 'Hund', 'uebernachten': 'Übernachten'}[i]) for i, f, _ in FRAGEN],
      body,
      'Spitzingsee – häufige Fragen mit Quellen: Höhe und Größe, Baden, Rundweg mit Kinderwagen, Bus 362, Parken, wann es voll ist, Eis, Rodeln, Wildschutz, Rad, Hund, Übernachten.',
      'Häufige Fragen',
      '← <a href="/">Startseite</a> · <a href="/content/regional/index.html">Region</a> · <a href="/anreise.html">Anreise</a>')

ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': f, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', a))).strip()}} for _, f, a in FRAGEN]}
s = open(pfad, encoding='utf-8').read()
s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>', 1)
open(pfad, 'w', encoding='utf-8').write(s)
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
