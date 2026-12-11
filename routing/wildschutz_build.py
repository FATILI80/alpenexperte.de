#!/usr/bin/env python3
"""Wildschutzgebiete & Wald-Wild-Schongebiete am Spitzingsee -> content/winter/wildschutzgebiete.html"""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG

q = Q('Stand: 30. November 2026. Grenzen und Zeiträume können sich durch die neue Verordnung ändern – verbindlich sind Landratsamt Miesbach und die Tafeln vor Ort.')
SEK = q('DAV-Sektion München & Oberland: Wildschutzgebiet Rotwandgebiet (Gebiete, 1.12.–14.7., Bußgeld, Ranger)', 'https://www.alpenverein-muenchen-oberland.de/umwelt/naturvertraeglicher-bergsport-im-winter/wildschutzgebiet-rotwandgebiet')
SEK2 = q('DAV-Sektion München & Oberland: Wildschutzgebiete im Landkreis Miesbach – Betretungsverbot 1. Dezember bis 14. Juli', 'https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/bergwissen/natur-umwelt/wald-wild-schongebiete-und-schutzgebiete-in-den-bergen-erkennen/wildschutzgebiet-rotwandgebiet')
JK = q('Landratsamt Miesbach: Infotafel Wildschutzgebiet Jägerkamp (Ausnahme Weg 642)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/Kt0U4tsdl108xPDfZqjfMQ/wsg_rotwandgebiet_schild_2021_tafel_jaegerkamp.pdf')
LB = q('Landratsamt Miesbach: Infotafel Wildschutzgebiet Lämpersberg', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/HMAyL3EuanNIpLa0PpvbEw/wsg_rotwandgebiet_schild_2021_tafel_laempersberg.pdf')
WWS = q('DAV: Wald-Wild-Schongebiete – Einhaltung freiwillig', 'https://www.alpenverein.de/natur/naturvertraeglicher-bergsport/natuerlich-auf-tour/informationen-zu-wald-wild-schongebiete_aid_14584.html')
NAT = q('DAV: Natürlich auf Tour im Mangfallgebirge (Karten Spitzingsee/Rotwand)', 'https://www.alpenverein.de/artikel/naturvertraegliche-skitouren-mangfallgebirge_0a714d73-463f-49b8-8415-cd6a96c22d34')
FLY = q('DAV-Flyer: Naturverträglich Skitouren- und Schneeschuhgehen im Spitzingsee-Rotwand-Gebiet (PDF)', 'https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf')
TRI = q('DAV-Sektion München & Oberland: Wildschutzgebiete – Trichterregel, Planung mit alpenvereinaktiv.com', 'https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/bergwissen/natur-umwelt/wald-wild-schongebiete-und-schutzgebiete-in-den-bergen-erkennen/wildschutzgebiete')
AVA = q('DAV-Sektion München & Oberland: Layer „Hinweise & Sperrungen“ in alpenvereinaktiv.com', 'https://www.alpenverein-muenchen-oberland.de/umwelt/naturvertraeglicher-bergsport-im-winter/rueckzugsraeume-fuer-wildtiere-in-den-alpen-wald-wild-schongebiete-und-wildschutzgebiete-bitte-nicht-betreten')
PM = q('DAV-Pressemeldung 15.10.2026: Spitzingsee – DAV unterstützt Birkhuhnschutz, lehnt Sperrung und Straßenbau im Aurachtal ab', 'https://www.alpenverein.de/verband/presse/pressemeldungen/spitzingsee-der-dav-unterstuetzt-birkhuhnschutz-lehnt-aber-sperrung-und-strassenbau-im-aurachtal-ab')

b = []
b.append(BOX(f'<span data-zeit-von="12-01" data-zeit-bis="07-14"><strong>🔴 Jetzt gilt das Betretungsverbot</strong> in den Wildschutzgebieten im Rotwandgebiet – noch bis 14. Juli.</span><span data-zeit-ausser="12-01:07-14"><strong>Ab 1. Dezember gilt wieder das Betretungsverbot</strong> in den Wildschutzgebieten im Rotwandgebiet – bis 14. Juli.</span>{SEK2} Die üblichen Ski- und Schneeschuhrouten und die Hauptwanderwege sind davon nicht betroffen.{SEK}', '#fdecea', '#c62828'))

b.append(H2('unterschied', '⚖️ Zwei Arten von Schutzgebieten'))
b.append(TAB(['', 'Wildschutzgebiet', 'Wald-Wild-Schongebiet'], [
    ['Verbindlich?', f'<strong>Ja</strong> – Verordnung des Landratsamts Miesbach vom 29.10.2021.{SEK}', f'<strong>Nein</strong> – Empfehlung, die Einhaltung ist freiwillig.{WWS}'],
    ['Zeitraum', f'1. Dezember bis 14. Juli (Winter, Balz- und Aufzuchtzeit).{SEK}', 'im Winter (siehe Karten der Kampagne „Natürlich auf Tour“)' + NAT],
    ['Folgen', f'Verstoß: Geldbuße bis 5.000 €. Seit Sommer 2021 kontrollieren zwei hauptamtliche Ranger im Landkreis.{SEK}', f'keine Strafe – solange sich alle daran halten, soll es laut DAV bei der Freiwilligkeit bleiben.{FLY}'],
]))

b.append(H2('gebiete', '📍 Die Wildschutzgebiete im Rotwandgebiet', 'Rund 320 Hektar in den Gemeinden Fischbachau, Schliersee und Bayrischzell.'))
b.append(TAB(['Gebiet', 'Betretungsverbot', 'Hinweis'], [
    ['Lämpersberg', '1.12. – 14.7.', f'Lebensraum des Birkhuhns zwischen Latschen und Almweide.{LB}'],
    ['Benzingspitz, Wildes Fräulein & Jägerkamp', '1.12. – 14.7.', f'Ausgenommen sind der Weg 642 (Nordanstieg Jägerbauernalm – Jägerkamp) und der Weg vom Jägerkamp-Gipfel Richtung Westen, jeweils vom 31.3. bis 14.7.{JK}'],
    ['Maroldschneid', '1.12. – 14.7.', f'Teil desselben Wildschutzgebiets.{SEK}'],
]))
b.append(P(f'Hauptart ist das <strong>Birkhuhn</strong>. Ende 2021 wurden im Gebiet rund 25 Birkhühner gezählt; der Lebensraum könnte laut der Sektion bis zu 150 Tiere tragen. Auch das stark gefährdete Auerhuhn lebt hier.{SEK} Die genauen Grenzen zeigen die Karte der Sektion und der Layer „Hinweise &amp; Sperrungen“ auf alpenvereinaktiv.com.{AVA}'))

b.append(H2('karte', '🗺️ Karte: amtliche Schutzgebiete', 'Naturschutz-, FFH- und Vogelschutzgebiete aus den offenen Geodaten des Landesamts für Umwelt.'))
b.append(P('Die Karte zeigt die amtlichen Naturschutzgebiete und Natura-2000-Gebiete rund um Spitzingsee und Rotwand – aus den offenen Geodaten des Bayerischen Landesamts für Umwelt. <strong>Wichtig:</strong> Die jagdrechtlichen <strong>Wildschutzgebiete</strong> mit Betretungsverbot und die Wald-Wild-Schongebiete stehen <strong>nicht</strong> in diesen offenen Daten. Ihre Grenzen findest du im Layer „Hinweise &amp; Sperrungen“ auf <a href="https://www.alpenvereinaktiv.com" target="_blank" rel="noopener">alpenvereinaktiv.com</a> und auf der Alpenvereinskarte BY 15. Rechtsverbindlich sind nur die Grenzen bei der zuständigen Naturschutzbehörde.'))
b.append('<button type="button" id="sg-laden" style="padding:10px 16px;border:0;border-radius:8px;background:#14532d;color:#fff;font-weight:700;cursor:pointer;">🗺️ Karte laden</button>'
         '<p style="font-size:.82rem;color:#475569;margin:6px 0;">Beim Laden ruft dein Browser Kartenkacheln von OpenStreetMap und Schutzgebietsflächen vom Landesamt für Umwelt ab (siehe Datenschutzerklärung). Auf eine Fläche tippen, um beim LfU nachzusehen, welches Gebiet es ist.</p>'
         '<div id="sg-karte" style="display:none;height:460px;border-radius:12px;border:1px solid #cbd5e1;margin:8px 0 18px;"></div>'
         '<script src="/js/schutzgebiete-karte.js?v=20261211" defer></script>')
b.append(H2('neu', '📝 Neue Verordnung in Arbeit', 'Stand: Entwurf, noch nicht beschlossen.'))
b.append(P(f'Das Landratsamt Miesbach arbeitet an einer neuen Verordnung.{SEK} Laut DAV sieht der Entwurf vor, die Wildschutzgebiete im Spitzingseegebiet zu erweitern; im Raum steht eine Sperrung des gesamten Aurachtals für den Wintersport, die Verordnung soll 15 Jahre gelten. Der DAV unterstützt den Birkhuhnschutz, hält die Sperrung des Aurachtals aber für unverhältnismäßig und kritisiert, dass im selben Tal eine Almerschließungsstraße geplant ist.{PM} Wir aktualisieren diese Seite, sobald die neue Verordnung gilt.'))

b.append(H2('planen', '🧭 So planst du deine Wintertour', 'Regeln mit Quelle, dazu zwei eigene Hinweise.'))
b.append(UL([
    f'Ski- und Schneeschuhrouten der Kampagne „Natürlich auf Tour“ nutzen – sie stehen in den Alpenvereinskarten der Serie BY und auf alpenvereinaktiv.com.{TRI}',
    f'<strong>Trichterregel:</strong> Oberhalb der Waldgrenze ist die Routenwahl in verschneiten Hängen grundsätzlich frei; im Wald im Korridor bleiben – Skirouten, Wege und offene Schneisen.{TRI}',
    'Nicht in der Dämmerung durch Wald und Latschen gehen – dann sind Raufußhühner und Wild aktiv.',
    'Die Tafeln an den Zugängen beachten; sie zeigen Grenzen und Ausnahmen.',
    '<a href="/content/winter/lawinenkunde-grundlagen.html">Lawinenlagebericht lesen</a> – Naturschutz ersetzt keine Lawinenkunde.',
]))
b.append(q.liste())

seite('content/winter/wildschutzgebiete.html',
      'Wildschutzgebiete am Spitzingsee: Betretungsverbot 1.12.–14.7.',
      '🐦 Wildschutzgebiete am Spitzingsee und an der Rotwand',
      'Ab 1. Dezember sind Lämpersberg, Jägerkamp, Benzingspitz, Wildes Fräulein und Maroldschneid gesperrt – bis 14. Juli. Was verboten ist, was freiwillig gilt und welche Wege offen bleiben, mit Quellen.',
      FIG('obere-firstalm-schnee-nov-2026.jpg', 'Winterlandschaft an der Oberen Firstalm', 'Winter an der Oberen Firstalm, November 2026.'),
      [('unterschied', '⚖️ Zwei Arten'), ('gebiete', '📍 Gebiete'), ('karte', '🗺️ Karte'), ('neu', '📝 Neue Verordnung'), ('planen', '🧭 Planen'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Wildschutzgebiete im Rotwandgebiet (Lämpersberg, Jägerkamp, Benzingspitz, Wildes Fräulein, Maroldschneid): Betretungsverbot 1.12.–14.7., Bußgeld bis 5.000 €, Ausnahmen, neue Verordnung – mit Quellen.',
      'Wildschutzgebiete', 'Weiter: <a href="/content/winter/skitouren/index.html">Skitouren</a> · <a href="/content/winter/schneeschuh/index.html">Schneeschuh</a> · <a href="/content/winter/index.html">Winter-Guide</a>')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
