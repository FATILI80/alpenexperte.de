#!/usr/bin/env python3
"""Wandern mit Hund am Spitzingsee -> content/wandern/mit-hund.html (nur belegte Regeln)."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG

q = Q('Stand: 30. November 2026. Keine Rechtsberatung – Ortsrecht der Gemeinde und Schilder vor Ort gehen vor.')
BP = q('BayernPortal: Hundehaltung – Leinenpflicht und Maulkorbzwang (Art. 18 LStVG)', 'https://www.bayernportal.de/dokumente/leistung/5888521793')
VGH = q('VGH München, Beschluss v. 29.09.2026 – 10 CS 26.1301 (Leinenzwang nach Art. 18 Abs. 2 LStVG braucht konkreten Anlass)', 'https://www.gesetze-bayern.de/Content/Document/Y-300-Z-BECKRS-B-2026-N-24626')
J40 = q('BayJG Art. 40 – Jagdschutz auch vor aufsichtslosen Hunden', 'https://www.gesetze-bayern.de/Content/Pdf/BayJG-40?all=False')
J42 = q('BayJG Art. 42 – Befugnisse der Jagdschutzberechtigten (wildernde Hunde)', 'https://www.gesetze-bayern.de/Content/Pdf/BayJG-42?all=False')
BML = q('BMLUK Österreich: 10 Regeln für sicheren Umgang mit Weidevieh auf Almen (2025)', 'https://www.bmluk.gv.at/service/presse/landwirtschaft/2025/10-regeln-fuer-sicheren-umgang-mit-weidevieh-auf-almen-beachten.html')
OEGV = q('oesterreich.gv.at: Wandern – Verhaltensregeln für den Umgang mit Weidevieh', 'https://www.oesterreich.gv.at/themen/reisen_und_freizeit/freizeit-in-der-natur/Sicheres-Verhalten-bei-Freizeitaktivit%C3%A4ten-Startseite/Wandern.html')
LKO = q('Landwirtschaftskammer Tirol: Verhaltensregeln für Besucher auf Almen (Tiroler Almschutzgesetz, LGBl. 103/2019)', 'https://tirol.lko.at/verhaltensregeln-für-besucher-auf-almen+2400+3418503')
LT = q('Bayerischer Landtag, Drucksache 18/3361 (2019): Antrag zu Verhaltensregeln auf Almen und Weiden', 'https://www.bayern.landtag.de/www/ElanTextAblage_WP18/Drucksachen/Basisdrucksachen/0000002000/0000002460.pdf')
BGD = q('Berchtesgadener Land Tourismus: Richtiges Verhalten auf der Alm (Warnsignale der Kühe)', 'https://www.berchtesgaden.de/verhalten-alm')

b = []
b.append(H2('kurz', '🐕 Kurz gesagt'))
b.append(TAB(['Frage', 'Antwort'], [
    ['Gilt in Bayern Leinenpflicht?', f'Nicht landesweit. Gemeinden können per Verordnung das freie Umherlaufen großer Hunde einschränken oder im Einzelfall eine Leinenpflicht anordnen.{BP}{VGH} Schilder und Ortsrecht vor Ort beachten.'],
    ['Und im Wald, im Jagdrevier?', f'Der Jagdschutz umfasst den Schutz des Wildes vor aufsichtslosen Hunden.{J40} Hunde, die im Revier erkennbar Wild nachstellen und es gefährden können, gelten als wildernd – Jagdschutzberechtigte dürfen sie töten.{J42}'],
    ['Auf der Alm mit Kühen?', f'Hund an die kurze Leine, Mutterkühe meiden. Wenn ein Weidetier angreift: Hund sofort ableinen.{BML}'],
    ['In Tirol (Grenzgänger)?', f'Dort ist das Pflicht: Während des Almbetriebs muss ein Hund unter Kontrolle und an der kurzen Leine sein; Begegnungen mit Weidevieh sind zu vermeiden.{LKO}'],
]))

b.append(H2('kuehe', '🐄 Kühe und Hunde: das eigentliche Risiko', 'Mutterkühe verteidigen ihre Kälber – und ein Hund sieht für sie aus wie ein Raubtier.'))
b.append(P(f'Der Bayerische Landtag hat 2019 festgehalten, dass bei Zwischenfällen zwischen Weidevieh und Wanderern häufig Hunde im Spiel sind – besonders in Verbindung mit Mutterkühen. Anlass war unter anderem ein Fall in Tirol, bei dem eine Wanderin mit ihrem Hund von Mutterkühen tödlich verletzt wurde.{LT}'))
b.append(P(f'Die österreichischen Behörden haben dazu zehn Verhaltensregeln veröffentlicht, die auch auf bayerischen Almen sinnvoll sind:{BML}{OEGV}'))
b.append(UL([
    'Abstand halten, Tiere nicht füttern und nicht streicheln.',
    'Ruhig bleiben, Weidevieh nicht erschrecken.',
    'Begegnung von Mutterkühen und Hunden vermeiden – Mutterkühe beschützen ihre Kälber.',
    'Hund unter Kontrolle und an der kurzen Leine. Ist ein Angriff absehbar: sofort ableinen.',
    'Markierte Wege auf Almen und Weiden nicht verlassen.',
    'Versperrt Weidevieh den Weg: mit großem Abstand umgehen.',
    'Kommt Weidevieh näher: ruhig bleiben, nicht den Rücken zukehren, ausweichen.',
]))
b.append(BOX(f'<strong>Warum ableinen?</strong> Der Hund ist schneller als du und kann flüchten – angeleint zieht er die Kuh direkt zu dir. Warnsignale der Kühe sind etwa Kopf senken, Scharren und Brüllen.{BGD}', '#fff7ed', '#ef6c00'))

b.append(H2('wild', '🦌 Wild, Winter und Brutzeit'))
DTB = q('Deutscher Tierschutzbund: Positionspapier Leinenpflicht für Hunde (Brut- und Setzzeit, Energiereserven der Wildtiere)', 'https://tierschutzbund.de/fileadmin/Seiten/tierschutzbund.de/Downloads/Berichte/Positionspapier_DTschB_Anordnung_Leinenpflicht_fuer_Hunde.pdf')
b.append(P(f'Eine landesweite Leinenpflicht für eine bestimmte Jahreszeit gibt es in Bayern nicht; geregelt wird das über die Gemeinden.{BP} Trotzdem: Ein frei laufender Hund, der Wild hetzt, gilt nach dem Jagdgesetz als wildernd.{J42} In der Brut- und Aufzuchtzeit und im Winter brauchen Wildtiere ihre Energiereserven; der Tierschutzbund empfiehlt, mit Hunden auf den Wegen zu bleiben.{DTB} Am Spitzing heißt das: im Winter und im Frühjahr an die Leine.'))

FA = q('firstalm.de – Übernachtung, Preise (Hund 15 € pro Nacht), Stand 29.11.2026', 'https://www.firstalm.de/')
b.append(H2('praxis', '🎒 Praxis am Spitzingsee', 'Eigene Hinweise, kein Gesetzestext.'))
b.append(UL([
    'Ob Hunde in einer Hütte, Gaststube oder zur Übernachtung erlaubt sind, regelt jedes Haus selbst – vorher anrufen.',
    f'Auf der Oberen Firstalm sind Hunde ausdrücklich willkommen – Wasser und Leckerlis stehen immer bereit (Angabe der Alm, Stand 1.12.2026). Übernachten kann der Hund auch; das kostet 15 € pro Nacht.{FA} <a href="/content/uebernachten/index.html">Übernachten auf der Firstalm →</a>',
    'Bergbahnen und Busse haben eigene Regeln zur Hundemitnahme; vor der Fahrt beim Betreiber nachsehen.',
    'Im Sommer werden viele Almen bestoßen: Weidegatter schließen, Hund vor dem Gatter anleinen.',
    'Wasser für den Hund mitnehmen – auf Kammwegen gibt es oft keinen Bach.',
    'Drahtseilversicherte Stellen und Leitern sind für die meisten Hunde nichts – Tour danach auswählen.',
    'Rodelbahn im Winter: Hunde auf der Bahn sind für Rodler ein Hindernis; besser auf dem Gehweg.',
]))
b.append(q.liste())

seite('content/wandern/mit-hund.html',
      'Wandern mit Hund am Spitzingsee: Leinenpflicht, Kühe, Regeln',
      '🐕 Wandern mit Hund am Spitzingsee',
      'Gilt Leinenpflicht? Was tun bei Mutterkühen? Was ist in Tirol anders? Die Regeln für Bayern und Tirol – mit Gesetzesquellen statt Hörensagen.',
      FIG('weg-zur-unteren-firstalm.jpg', 'Schotterweg über eine Almwiese zur Unteren Firstalm', 'Weg zur Unteren Firstalm: Almwiesen, auf denen im Sommer Vieh weiden kann.'),
      [('kurz', '🐕 Kurz gesagt'), ('kuehe', '🐄 Kühe'), ('wild', '🦌 Wild'), ('praxis', '🎒 Praxis'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Wandern mit Hund am Spitzingsee: Leinenpflicht in Bayern (Art. 18 LStVG), wildernde Hunde (BayJG), 10 Regeln für Weidevieh und Tiroler Almschutzgesetz – mit Quellen.',
      'Wandern mit Hund', 'Weiter: <a href="/content/wandern/index.html">Alle Wanderungen</a> · <a href="/content/almwirtschaft/index.html">Almwirtschaft</a> · <a href="/content/sicherheit/index.html">Sicherheit</a>')

import affiliate_inject; affiliate_inject.main()

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
