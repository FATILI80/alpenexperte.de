#!/usr/bin/env python3
"""Startseite: Saison-Block, Aus erster Hand, Touren-Teaser, Neu auf der Seite.
Idempotent zwischen <!--HOME-START--> und <!--HOME-END--> nach dem Abschnitt „Heute am Berg“."""
import re
import sys
sys.path.insert(0, 'routing')

P = 'index.html'
W = 'max-width:1100px;margin:26px auto;padding:0 16px;'
H2 = lambda i, t, sub='': (f'<h2 id="{i}" style="color:#14532d;font-size:1.45rem;margin:0 0 4px;">{t}</h2>'
                           + (f'<p style="margin:0 0 12px;color:#4b5563;">{sub}</p>' if sub else ''))
GRID = 'display:grid;grid-template-columns:repeat(auto-fit,minmax(195px,1fr));gap:14px;'


def bildkarte(href, img, alt, titel, text, badge=''):
    return (f'<a href="{href}" style="display:block;background:#fff;border:1px solid #d1e7d6;border-radius:14px;overflow:hidden;text-decoration:none;color:#0f2942;box-shadow:0 2px 8px rgba(0,0,0,.05);">'
            f'<div style="position:relative;"><img src="/images/{img}" alt="{alt}" loading="lazy" style="width:100%;height:150px;object-fit:cover;display:block;">'
            + (f'<span style="position:absolute;left:8px;top:8px;background:#ea580c;color:#fff;font-size:.72rem;font-weight:700;padding:3px 8px;border-radius:999px;">{badge}</span>' if badge else '')
            + f'</div><div style="padding:11px 13px;"><strong style="color:#14532d;font-size:1.02rem;">{titel}</strong>'
            f'<p style="margin:5px 0 0;font-size:.9rem;line-height:1.45;">{text}</p></div></a>')


def sternkarte():
    """Karte ohne Foto: gezeichneter Nachthimmel, bis eigene Sternenfotos da sind."""
    punkte = [(12, 30, 2), (24, 66, 1), (33, 18, 1), (41, 48, 2), (52, 78, 1), (58, 24, 1), (67, 58, 2), (74, 14, 1), (83, 40, 1), (91, 70, 2), (8, 80, 1), (47, 10, 1)]
    sterne = ','.join(f'radial-gradient(circle at {x}% {y}%,#fff 0,#fff {r}px,transparent {r + 1}px)' for x, y, r in punkte)
    return ('<a href="/content/sternenhimmel/index.html#heute" style="display:block;background:#fff;border:1px solid #d1e7d6;border-radius:14px;overflow:hidden;text-decoration:none;color:#0f2942;box-shadow:0 2px 8px rgba(0,0,0,.05);"><div style="position:relative;"><img src="/images/sternenhimmel-aushang-motiv.webp" alt="Nachthimmel mit Milchstraße und Sternschnuppe über der Almhütte, zwei Gäste schauen hinauf" width="1167" height="617" loading="lazy" style="display:block;width:100%;height:auto;"><span style="position:absolute;left:8px;top:8px;background:#ea580c;color:#fff;font-size:.72rem;font-weight:700;padding:3px 8px;border-radius:999px;">Heute Nacht</span></div><div style="padding:11px 13px;"><strong style="color:#14532d;font-size:1.02rem;">🌌 Sternenhimmel: Geh nachts raus</strong><p style="margin:5px 0 0;font-size:.9rem;line-height:1.45;">Du übernachtest hier? Warm anziehen, vor die Tür, Kopf hoch: In klaren, mondlosen Nächten steht die Milchstraße über dir. Was heute zu sehen ist, steht auf der Seite.</p><p style="margin:8px 0 0;font-size:.82rem;color:#4b5563;">Grafik KI-generiert · <span style="color:#15803d;font-weight:700;">Heute am Himmel →</span></p></div></a>')


def tourkarte(href, art, titel, km, hm, zeit=''):
    farbe = '#2563eb' if art == 'Gravel' else '#2e7d32'
    return (f'<a href="{href}" style="display:block;background:#fff;border:1px solid #e5e7eb;border-left:5px solid {farbe};border-radius:10px;padding:11px 13px;text-decoration:none;color:#0f2942;">'
            f'<span style="font-size:.74rem;font-weight:700;color:{farbe};">{"🚴" if art == "Gravel" else "🥾"} {art}</span><br>'
            f'<strong style="color:#14532d;">{titel}</strong><br>'
            f'<span style="font-size:.86rem;color:#374151;">{km} km · ↑ {hm} Hm' + (f' · {zeit}' if zeit else '') + '</span></a>')


teile = []
# 1) Saison-Block Winter
teile.append(f'<section aria-labelledby="saison" style="{W}">' + H2('saison', '❄️ Winter am Spitzing', 'Was jetzt geht – direkt von der Oberen Firstalm aus.')
             + f'<div style="{GRID}">'
             + bildkarte('/content/winter/firstalm-rodelbahn.html', 'obere-firstalm-schnee-nov-2026.jpg', 'Obere Firstalm im Schnee', '🛷 Rodelbahn Obere Firstalm',
                         'Rund 1000 Leihschlitten, Tickets an der Kasse oder an zwei QR-Automaten. Mondscheinrodeln mit Öffnungszeiten.', 'Aus erster Hand')
             + sternkarte()
             + bildkarte('/content/winter/rodeln-familie.html', 'rodelpiste.jpg', 'Rodelbahn im Winter', '🗺️ Rodelbahnen der Region',
                         'Über 30 Bahnen von Spitzing bis Tirol – mit Schwierigkeit, Länge, Höhenmetern und Mini-Karten.')
             + bildkarte('/wetter-webcams.html#schnee', 'AusblickWinterunterfirst.jpg', 'Winterlandschaft unter der Firstalm', '🌨️ Schneelage &amp; Webcams',
                         'Messstation Spitzingsee, Schneeberichte, Live-Wetter und die Webcams rund um den Sattel.')
             + bildkarte('/content/skigebiete/index.html', 'rotwand-ausblick-im-winter.jpg', 'Winterblick Richtung Rotwand', '⛷️ Skigebiet Spitzingsee',
                         'Pisten am Stümpfling und Taubenstein, Lifte und Einkehr im Skigebiet.')
             + bildkarte('/content/winter/schneeschuh/index.html', 'rotwand-ausblick-im-winter.jpg', 'Schneeschuhwanderer im Wald', '🥾 Schneeschuh ab der Firstalm',
                         'Ruhige Wintertouren abseits der Pisten – mit Routen und Ausrüstungstipps.')
             + bildkarte('/huetten.html#lyra-alm', 'lyra-alm-terrasse.jpg', 'Terrasse der Lyra Alm Schirmbar', '☂️ Lyra Alm Schirmbar',
                         'Gehört zur Oberen Firstalm: direkt am Pistenende am Lyralift, nur im Winter – Pizza, Germknödel und unser Chili con carne.')
             + '</div></section>')

# 2) Aus erster Hand
teile.append(f'<section aria-labelledby="erste-hand" style="{W}">' + H2('erste-hand', '⭐ Aus erster Hand', 'Das hier kommt nicht aus dem Reiseführer.')
             + f'<div style="{GRID}">'
             + bildkarte('/restaurants.html', 'klosterhof-zur-post-spareribs.jpg', 'Spareribs mit Pommes auf der Terrasse des Klosterhofs zur Post in Bayrischzell', '🍽️ Meine Lieblingslokale im Tal',
                         'Vom Augustiner im Ratskeller über Döner mit echtem Kalbfleisch bis zum besten Käsekuchen – 27 Tipps mit Adresse.')
             + bildkarte('/content/kultur_geschichte/firstalm-geschichte.html', 'firstalmen.jpg', 'Obere und Untere Firstalm', '📜 Geschichte der Firstalm',
                         'Unterkunftshaus Ehrensberger, alte Ansichtskarten, der berühmte Skifasching und die Sanierung 2018.')
             + bildkarte('/content/ausruestung/index.html', 'wandern-brecherspitz.jpg', 'Wanderweg zur Brecherspitz', '🎒 Was ich selbst trage',
                         'Meine Ausrüstung für Sommer und Winter – und worauf es auf den Wegen hier wirklich ankommt.')
             + '</div></section>')

# 3) Touren-Teaser
teile.append(f'<section aria-labelledby="touren-teaser" style="{W}">' + H2('touren-teaser', '🧭 Touren mit Höhenprofil', '62 Tourenseiten mit Karte, Höhenprofil und GPX – hier ein paar Klassiker.')
             + f'<div style="{GRID}">'
             + tourkarte('/content/wandern/touren/w26.html', 'Wandern', 'Stümpfling &amp; Suttenstein', '3,4', '237', 'ca. 1:40 h')
             + tourkarte('/content/wandern/touren/w02.html', 'Wandern', 'Bodenschneid (1.669 m)', '3,4', '296', 'ca. 2:00 h')
             + tourkarte('/content/wandern/touren/w01.html', 'Wandern', 'Brecherspitz (1.683 m)', '3,6', '373', 'ca. 2:25 h')
             + tourkarte('/content/gravel/touren/f02.html', 'Gravel', 'Schliersee: Bahnhof &amp; Seeufer', '14,4', '61')
             + tourkarte('/content/gravel/touren/f14.html', 'Gravel', 'Bayrischzell &amp; Ursprungtal', '18,9', '78')
             + tourkarte('/content/gravel/touren/f04.html', 'Gravel', 'Tegernsee: Bahnhof &amp; Ostufer', '21,0', '396')
             + '</div><p style="margin:12px 0 0;"><a href="/content/wandern/index.html" style="font-weight:700;color:#14532d;">Alle 35 Wanderrouten →</a> &nbsp;·&nbsp; '
             '<a href="/gravel.html" style="font-weight:700;color:#1d4ed8;">Alle 71 Gravel-Touren →</a> &nbsp;·&nbsp; '
             '<a href="/content/gravel/tour-einreichen.html" style="font-weight:700;color:#c2410c;">Eigene Tour einreichen →</a></p>'
             '<p style="margin:8px 0 0;">🎡 <a href="/content/freizeit/index.html" style="font-weight:700;color:#14532d;">Freizeit &amp; Ausflüge</a> &nbsp;·&nbsp; 👨‍👩‍👧 <a href="/content/familie/index.html" style="font-weight:700;color:#14532d;">Mit Kindern unterwegs</a> &nbsp;·&nbsp; 🌧️ <a href="/content/schlechtwetter/index.html" style="font-weight:700;color:#14532d;">Schlechtwetter-Tipps</a></p></section>')

# 4) Neu auf der Seite
NEU = [('11.12.2026', '/content/winter/index.html#k-erleben', 'Winter: Spuren im Schnee bestimmen, Abendhimmel über der Alm, Fotolicht, Wildtier-Ruhezeiten'),
       ('11.12.2026', '/content/winter/index.html#k-familie', 'Winter: Winterabend an der Firstalm planen, Schneemann-Rechner, Winter-Bingo'),
       ('11.12.2026', '/content/winter/index.html#wetter-plus', 'Winter: Föhn-Check, bester Tag der Woche, Tauwetter-Warnung, Schneehöhen im Vergleich, Messwerte vom Brecherspitz'),
       ('11.12.2026', '/content/winter/index.html#k-sicher', 'Winter: Kälte-Notfallkarte zum Drucken, Hangneigung und Schneedecke zum Anschauen'),
       ('11.12.2026', '/content/winter/index.html#heute', 'Winter-Guide: Heute am Spitzing – Ampel, Schneefallgrenze, Neuschnee 7 Tage, Inversions-Check'),
       ('11.12.2026', '/content/winter/index.html#rechner', 'Winter-Rechner: Kälte, Aufstieg, Umkehrzeit, Packliste, welche Hütte heute offen hat'),
       ('11.12.2026', '/content/winter/index.html#labor', 'Winter-Labor: Schneekristall, Kunstschnee, Carving, 28 Rodelbahnen im Vergleich, Schneewinter seit 2010'),
       ('11.12.2026', '/content/winter/wildschutzgebiete.html#karte', 'Karte der amtlichen Schutzgebiete am Spitzingsee'),
       ('10.12.2026', '/content/sternenhimmel/index.html', 'Sternenhimmel neu gegliedert: 7 Kapitel, die Nacht Stunde für Stunde, heute/morgen/übermorgen im Vergleich, Satellitendaten, gutes Außenlicht, unser Projektstand'),
       ('10.12.2026', '/content/winter/firstalm-rodelbahn.html#abend', 'Winterabend an der Oberen Firstalm planen – mit Menü-Tipp'),
       ('10.12.2026', '/content/winter/index.html#schaufuetterung', 'Rotwild-Schaufütterung am Spitzingsee: Termine und Treffpunkt'),
       ('10.12.2026', '/suche.html', 'Suche über alle Seiten'),
       ('10.12.2026', '/gravel.html#werkzeuge', 'Gravel: Tour-Finder, Wetter-Ampel, Karte aller Touren und Fahrzeit bis Sonnenuntergang'),
       ('10.12.2026', '/content/mtb/index.html#werkzeuge', 'MTB: 31 Touren mit Finder, Ampel und Karte'),
       ('10.12.2026', '/content/wandern/index.html#werkzeuge', 'Wandern: Tour-Finder, Gehzeit-Rechner, Gewitter-Check, alle GPX als ZIP'),
       ('10.12.2026', '/wetter-webcams.html#bergwetter-check', 'Bergwetter-Check: über dem Nebel? Wind am Gipfel? Dazu Neuschnee für 7 Tage'),
       ('10.12.2026', '/content/winter/firstalm-rodelbahn.html#rodelwetter', 'Rodelwetter für den Abend, mit Mondlicht'),
       ('10.12.2026', '/content/sicherheit/index.html#notfall-karte', 'Notfall-Kärtchen zum Ausdrucken'),
       ('10.12.2026', '/bildnachweis.html', 'Bildnachweis: alle Fotos mit Quelle und Lizenz'),
       ('9.12.2026', '/content/sternenhimmel/index.html', 'Sternenhimmel: Sternkarte mit Handy-Modus, Meteor-Kalender, Mondphasen, Kamera-Rechner und eigene Nachtfotos')]
teile.append(f'<section aria-labelledby="neu" style="{W}">' + H2('neu', '🆕 Neu auf der Seite')
             + '<ul style="list-style:none;padding:0;margin:0;background:#fff;border:1px solid #e5e7eb;border-radius:12px;">'
             + ''.join(f'<li style="padding:9px 14px;border-top:1px solid #f1f5f9;"><span style="display:inline-block;min-width:92px;color:#6b7280;font-size:.86rem;">{d}</span>'
                       f'<a href="{u}" style="color:#14532d;font-weight:600;">{t.replace("&", "&amp;")}</a></li>' for d, u, t in NEU)
             + '</ul></section>')

BLOCK = '<!--HOME-START-->\n' + '\n'.join(teile) + '\n<!--HOME-END-->'

s = open(P, encoding='utf-8').read()
s = re.sub(r'\n?<!--HOME-START-->.*?<!--HOME-END-->', '', s, flags=re.S)
i = s.index('<section id="heute"')
j = s.index('</section>', i) + len('</section>')
s = s[:j] + '\n' + BLOCK + s[j:]
# Newsletter-Platzhalter entfernen (leeres Versprechen)
s = re.sub(r'<section class="newsletter section" aria-labelledby="newsletter-title">.*?</section>\s*', '', s, flags=re.S)
open(P, 'w', encoding='utf-8').write(s)
print('home ok')
import webp_inject; webp_inject.main()


# News-Ticker automatisch aus "Neu auf der Seite" (main.js blendet Meldungen älter als 14 Tage aus)
import html as _h
_li=''.join(f'<li class="news-ticker-item news-info"><span class="news-badge" aria-hidden="true">🆕</span><span class="news-text"><a href="{u}">{_h.escape(t)}</a></span><span class="news-date">{d}</span></li>' for d,u,t in NEU[:8])
open('_news_ticker.html','w',encoding='utf-8').write('<!-- automatisch erzeugt von routing/home_build.py aus NEU – nicht von Hand bearbeiten -->\n<div id="news-ticker" class="news-ticker" aria-label="Neu auf der Seite"><div class="news-ticker-header"><span class="news-ticker-icon" aria-hidden="true">🆕</span><h3 class="news-ticker-title">Neu auf der Seite</h3></div><ul class="news-ticker-list">'+_li+'</ul></div>\n')
