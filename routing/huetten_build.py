#!/usr/bin/env python3
"""Baut huetten.html neu: Hüttenführer im Gravel-Schema (Sprungmenü, Bildkarten, Filter, Quellen).
Alm-Restaurants, Hütten-Karte, Wanderwege und alle Hütten-Unterseiten gehen hier auf.
Nur belegte Angaben: zuerst die Hütten selbst, dann DAV und Tourist-Informationen (geprüft 27.12.2026), Portale nur ergänzend;
Obere Firstalm und Lyra Alm: Angaben der Oberen Firstalm (Stand 11/2026).
"""
import re, html
F = 'huetten.html'
E = lambda t: html.escape(t, quote=False)
H2 = lambda i, t: f'<h2 id="{i}" style="color:#14532d;margin:34px 0 8px;scroll-margin-top:140px;">{t}</h2>'
P = lambda t: f'<p style="color:#1f2933;line-height:1.6;">{t}</p>'
TD = 'style="padding:6px 9px;border-bottom:1px solid #e5e7eb;color:#1f2933;vertical-align:top;overflow-wrap:anywhere;"'
MU = 'https://www.muenchen.de/freizeit/berge-uebersicht/berghuetten/'
TS, TT = 'https://www.tegernsee-schliersee.de/', 'https://www.tegernsee.com/'
# zu/auf je Hütte: Tage (von, bis), an denen sie trotz offener Saison zu bzw. trotz Ruhetag offen ist -> winter_huetten_daten.py
# unsicher=True: Quellen widersprechen sich für den Winter -> dort „Zeiten vorher prüfen“ statt grün
TAGTXT = {'e': '🍽️ Einkehr', 'u': '🛏 Übernachtung', 'w': '❄️ Winter offen', 's': '☀️ nur Sommer', 'b': '🚡 mit Bahn', 'r': '🛷 Rodelbahn'}

def kv(rows):
    return ('<table style="width:100%;border-collapse:collapse;font-size:.9rem;margin:6px 0 8px;table-layout:fixed;">'
            + ''.join(f'<tr><th style="text-align:left;padding:6px 9px;border-bottom:1px solid #e5e7eb;color:#14532d;width:36%;vertical-align:top;overflow-wrap:anywhere;hyphens:auto;">{E(k)}</th><td {TD}>{v}</td></tr>' for k, v in rows) + '</table>')

def bis(tag, text):
    """Satz, der nach dem Tag (JJJJ-MM-TT) von selbst verschwindet (js/main.js, data-bis)."""
    return f'<span data-bis="{tag}"> {text}</span>'

def tel(n, show):
    return f'<a href="tel:{n}">{show}</a>'


PLATZHALTER = {'huette-alm.jpg', 'huette-berg.jpg', 'huette-berg2.jpg', 'almwirtschaft.jpg', 'Grenze%20%C3%96sterreich.jpg', 'haeuschen-alpen.jpg', 'kleines-sennerhaeuschen.jpg', 'alm-weide.jpg', 'Alm-Restaurants.jpg'}
def kopfbild(h, img):
    """Statt doppelter Symbolfotos: gestalteter Kopf ohne Foto (ehrlich, keine fremde Hütte im Bild)."""
    at = 'Grenze' in img or h['kopf'].lstrip().startswith('AT')
    alm = 'alm' in h['name'].lower() or 'Alm' in h['kopf']
    if at:   farbe, icon = 'linear-gradient(135deg,#fef2f2,#fecaca)', '🏔️'
    elif alm: farbe, icon = 'linear-gradient(135deg,#f0fdf4,#bbf7d0)', '🐄'
    else:    farbe, icon = 'linear-gradient(135deg,#eff6ff,#bfdbfe)', '🏠'
    return (f'<div style="height:96px;background:{farbe};display:flex;align-items:center;gap:12px;padding:0 16px;">'
            f'<span style="font-size:2.3rem;line-height:1;">{icon}</span>'
            f'<span style="color:#14532d;font-weight:800;font-size:1.25rem;line-height:1.2;">{E(h["hoehe"])}'
            f'<br><span style="font-weight:500;font-size:.74rem;color:#4b5563;">noch kein eigenes Foto</span></span></div>')

def karte(h):
    img = h.get('bild', 'huette-alm.jpg')
    sym = h.get('symbol', img in ('huette-alm.jpg', 'huette-berg.jpg', 'huette-berg2.jpg', 'haeuschen-alpen.jpg', 'kleines-sennerhaeuschen.jpg',
                                  'alm-weide.jpg', 'almwirtschaft.jpg', 'Grenze%20%C3%96sterreich.jpg', 'tegernsee-see.jpg', 'spitzingsee-perfekt.jpg', 'Alm-Restaurants.jpg'))
    tags = h['tags']
    badge = ''.join(f'<span style="display:inline-block;font-size:.72rem;background:#e8f5e9;color:#14532d;border-radius:5px;padding:2px 6px;margin:0 4px 4px 0;">{TAGTXT[t]}</span>' for t in tags)
    q = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{E(n)}</a>' if u.startswith('http') else f'<a href="{u}">{E(n)}</a>' for n, u in h['q'])
    rand = '#c2410c' if h.get('top') else '#2e7d32'
    hinweis = f'<p style="margin:0 0 8px;font-size:.84rem;background:#fff7ed;border-left:3px solid #c2410c;padding:5px 8px;color:#7c2d12;">{h["hinweis"]}</p>' if h.get('hinweis') else ''
    return (f'<article id="{h["id"]}" data-tags="{" ".join(tags)}" class="hk" style="background:#fff;border:{"2px" if h.get("top") else "1px"} solid {rand};border-radius:12px;overflow:hidden;scroll-margin-top:140px;">'
            + (kopfbild(h, img) if img in PLATZHALTER else f'<div style="position:relative;"><img src="/images/{img}" alt="{E(h["name"]) + (" (Symbolbild)" if sym else "")}" loading="lazy" style="width:100%;height:150px;object-fit:cover;display:block;">' + ('<span style="position:absolute;right:6px;bottom:6px;background:rgba(0,0,0,.55);color:#fff;font-size:.68rem;padding:2px 6px;border-radius:4px;">Symbolbild</span>' if sym else '') + '</div>') + ''
            f'<div style="padding:11px 13px;"><div style="font-size:.78rem;color:#1d4ed8;font-weight:700;">{E(h["kopf"])}</div>'
            f'<h3 style="margin:3px 0 5px;color:#14532d;font-size:1.04rem;">{E(h["name"])} <span style="font-weight:400;color:#4b5563;font-size:.9rem;">· {h["hoehe"]}</span></h3>'
            f'<div>{badge}</div>{hinweis}<p style="margin:0 0 8px;font-size:.9rem;line-height:1.45;color:#0f2942;">{h["text"]}</p>'
            '<details style="background:#f8fafc;padding:7px 9px;border-radius:6px;cursor:pointer;"><summary style="color:#14532d;font-weight:600;font-size:.85rem;">🏠 Details &amp; Quellen</summary>'
            + kv(h['f']) + f'<p style="margin:4px 0 0;font-size:.76rem;color:#4b5563;">Quellen: {q}</p></details></div></article>')

GRID = '<div class="hgrid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:14px;">'

# ---------------- Daten ----------------
FIRSTALM = [
 dict(id='obere-firstalm', top=True, name='Obere Firstalm', hoehe='1.375 m', kopf='⭐ Berggasthof · Spitzingsee', bild='obere-firstalm-terrasse.jpg', tags='euwb',
      text='Der Berggasthof oberhalb des Spitzingsees, direkt an der beleuchteten 2,5-km-Rodelbahn. Bayerische Küche; für Gruppen gibt es auf Vorbestellung Reindl, Käsefondue und heißen Stein (Angabe der Alm, 12/2026). Übernachtung in Doppel- und Familienzimmern oder in der Ferienwohnung, im Winter Mondscheinrodeln bis 22:30 Uhr. <a href="/content/kultur_geschichte/firstalm-geschichte.html">Zur Geschichte der Firstalm →</a>',
      f=[('Geöffnet', 'täglich 8–22 Uhr (Frühstück 8–10 Uhr), ab 22 Uhr Hüttenruhe; Küche bis 21 Uhr'), ('Frühstück', '8–10 Uhr, 18,50 € pro Person; bei Übernachtung im Zimmerpreis enthalten'),
         ('Doppelzimmer', '159 € pro Nacht inkl. Frühstück; 30 % Ermäßigung als Einzelzimmer'),
         ('Vierbett- & Familienzimmer', 'ab 163 € pro Nacht inkl. Frühstück für 2 Personen; je weitere erwachsene Person 51,50 €, je weiteres Kind 33 €'),
         ('Ferienwohnung', 'an der Unteren Firstalm, ca. 200 m (5 min zu Fuß) unterhalb: 1 Schlafzimmer mit Doppelbett, Wohnküche, Dusche/WC; ab 110 € pro Nacht für 2 Personen, je weitere erwachsene Person 20 €, je weiteres Kind 15 €'),
         ('Zuschläge', 'Fremdenverkehrsbeitrag pro Person und Nacht 2 € (Erwachsene), 1 € (Kinder); Hund 15 € pro Nacht'),
         ('Hunde', 'ausdrücklich willkommen – Wasser und Leckerlis immer vorhanden (Stand 1.12.2026)'),
         ('Rodeln', 'rund 1.000 Leihschlitten; Tickets beim Kellner an der Kasse oder an zwei QR-Automaten (Schlittenausgabe, Liegeterrasse)'),
         ('Neu', 'Toiletten erneuert, eine zusätzliche Damentoilette'),
         ('Zimmer', 'Dusche/WC, Fernseher, WLAN'),
         ('Gruppen', 'ab 10 Personen Menü- und Buffetvorschläge zur Auswahl'),
         ('Hinweise', 'für Tagesgäste nicht mit dem Pkw erreichbar; Übernachtungsgäste können von Mai bis Oktober über den Parkplatz Kurvenlift an der HVB-Hütte vorbei bis zur Unteren Firstalm fahren; keine Zimmer für Junggesellenabschiede oder ähnliche Partys'),
         ('Buchen', '<a href="https://www.firstalm.de/" target="_blank" rel="noopener">direkt auf firstalm.de</a> · <a href="/content/uebernachten/index.html">alle Zimmer auf einer Seite</a>'), ('Zustieg', 'ca. 45 min ab Spitzingsattel, 2,4 km'),
         ('Winter', 'Rodelbahn bis 22:30 Uhr beleuchtet, Schlitten 7 €, Parken am Sattel 8 €/Tag'), ('Kontakt', tel('+4980267302', '08026 7302') + ' · info@firstalm.de')],
      q=[('firstalm.de (Zimmer & Preise), Stand 29.11.2026', 'https://www.firstalm.de/'), ('Angaben der Oberen Firstalm, Stand 27.11.2026', '/content/winter/firstalm-rodelbahn.html'), ('firstalm.de – Wegbeschreibung', 'https://www.firstalm.de/wegbeschreibung')]),
 dict(id='lyra-alm', top=True, name='Lyra Alm Schirmbar', hoehe='Talstation Stümpflingbahn', kopf='⭐ Gehört zur Oberen Firstalm · nur im Winter', bild='lyra-alm-kabine.jpg', tags='ew',
      text='Die Schirmbar am Lyralift direkt am Pistenende: Pizza, Flammkuchen, Leberkassemmel, Germknödel, Chili con carne und Après-Ski. Donnerstag und Freitag zum Nachtskilauf bis 23 Uhr.',
      f=[('Adresse', 'Lyraweg 6, 83727 Schliersee'), ('Geöffnet', 'nur in der Wintersaison; laut Google Sa–Mi 9–17, Do–Fr 9–23 Uhr'),
         ('Kontakt', tel('+4980263959390', '08026 3959390') + ' · info@firstalm.de')],
      q=[('Angaben der Oberen Firstalm', '/content/skigebiete/#lyra-alm')]),
 dict(id='untere-firstalm', top=True, name='Untere Firstalm', hoehe='1.318 m', kopf='⭐ Gehört zur Oberen Firstalm · Berggasthof · Firstgraben', bild='untere-firstalm.jpg', tags='euw',
      text='Wenige Minuten unterhalb der Oberen Firstalm im Firstgraben zwischen Brecherspitz, Bodenschneid und Suttenstein. Am schnellsten vom Parkplatz Kurvenlift.',
      f=[('Geöffnet', 'ganzjährig täglich 10–17 Uhr, kein Ruhetag. Rückfragen: <a href="tel:+4980267302">08026 7302</a>'), ('Übernachtung', 'Ferienwohnung (1 Schlafzimmer, Wohnküche, Dusche/WC), Buchung über <a href="https://www.firstalm.de/" target="_blank" rel="noopener">firstalm.de</a> – Preise <a href="#obere-firstalm">bei der Oberen Firstalm</a>'), ('Web', 'unterefirstalm.de')],
      q=[('Angaben der Oberen Firstalm, Stand 30.11.2026', 'https://www.firstalm.de/'), ('Untere Firstalm', 'https://unterefirstalm.de/'), ('mondscheinrodeln.de', 'https://mondscheinrodeln.de/')]),
]
SPITZING = [
 dict(id='jagahuettn', name="Jagahütt'n am Stümpfling", hoehe='ca. 1.485 m', kopf='Berghütte · Bergstation Stümpflingbahn', bild='jagahuettn-gaststube.jpg', tags='ewb',
      text='Die Hütte an der Bergstation der Stümpflingbahn – im Winter mitten im Skigebiet, im Sommer mit der Bahn oder zu Fuß erreichbar.',
      f=[('Lage', 'Bergstation Stümpflingbahn (Webcam-Standort 1.486 m, skiresort.info 1.484 m)'), ('Adresse', 'Am Stümpfling, 83727 Schliersee')],
      q=[('skiresort.info – Gastronomie', 'https://www.skiresort.info/ski-resort/spitzingsee-tegernsee/test-result/gastronomy'), ('snow-online Webcam', 'https://www.snow-online.com/ski-resort/spitzingsee/webcam/mountain-hut-jagahuettn-.htm')]),
 dict(id='albert-link-huette', name='Albert-Link-Hütte', hoehe='1.053 m', kopf='DAV Sektion München · Kategorie II', bild='albert-link-huette.jpg', tags='euw',
      text='Familien-Stützpunkt auf der Valepper Alm südlich des Spitzingsees, knapp 20 Minuten ab der Kirche. Eigenes Brot, Mitglied bei „So schmecken die Berge“, Langlaufzentrum nebenan.',
      f=[('Geöffnet', 'ganzjährig, Montag Ruhetag (außer Feiertage); Winter 2026/27 ab 26. Dezember'), ('Übernachtung', 'Zimmer und Lager, 64–65 Plätze'),
         ('Zustieg', 'knapp 20 min ab Kirche Spitzingsee'), ('Hüttenruhe', '23 Uhr, striktes Rauchverbot'), ('Kontakt', tel('+4980267126 4'.replace(' ', ''), '08026 71264'))],
      q=[('DAV – Geöffnete Hütten im Winter 2026/27', 'https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a'), ('Alpenverein München & Oberland', 'https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/albert-link-huette'), ('muenchen.de', MU + 'spitzingsee')]),
 dict(id='blecksteinhaus', name='Blecksteinhaus', hoehe='1.022 m', kopf='DAV Sektion Männer-Turnverein München', bild='Blecksteinhausfrontansicht.jpg', tags='euw', zu=[('2026-12-21', '2026-12-30')], unsicher=True,
      text='An der Roten Valepp, rund 2 km bzw. 30 Minuten vom Spitzingsee. Großer Biergarten; entstand nach dem Föhnsturm 1919 als Teil der Waldbahn.',
      f=[('Geöffnet', 'ab 11 Uhr, Dienstag Ruhetag.' + bis('2026-12-31', 'Betriebsurlaub bis 30. Dezember 2026, ab 31. Dezember wieder offen (DAV).') + ' Im Winter vorher anrufen: Die Tourist-Information nennt die Gastronomie von November bis März geschlossen'), ('Übernachtung', 'Zimmer mit 2 bis 8 Betten, dazu ein Lager mit 22 Plätzen'), ('Bezahlen', 'keine EC-Karte'), ('Zustieg', 'ca. 30 min ab Haltestelle und Parkplatz „Spitzingsee, Kirche“'),
         ('Kontakt', tel('+4980269246792', '08026 9246792') + ' · blecksteinhaus.com')],
      q=[('Blecksteinhaus', 'https://www.blecksteinhaus.com/'), ('Alpenregion Tegernsee Schliersee', TS + 'a-berggasthof-blecksteinhaus'), ('DAV – Geöffnete Hütten im Winter 2026/27', 'https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a')]),
 dict(id='rotwandhaus', name='Rotwandhaus', hoehe='1.737 m', kopf='DAV Sektion Turner-Alpenkränzchen · höchste Hütte der Gegend', bild='rotwandhaus.jpg', tags='euw',
      text='Unter dem Gipfel der Rotwand, von dort 30 Minuten zum Kreuz. Kürzester Zustieg über den Fahrweg ab der Alten Wurzhütte (2:30 h), bequemer mit der Taubensteinbahn.',
      f=[('Geöffnet', 'ganzjährig, täglich 7–22 Uhr; im November/Dezember eingeschränkt.' + bis('2026-12-31', 'Am 31. Dezember 2026 endet der Tagesbetrieb gegen 16 Uhr.')), ('Übernachtung', '69 Plätze in Zimmern und Lager, nur online buchbar'), ('Bezahlen', 'nur bar'), ('Zustieg', '2:30 h ab Wurzhütte (654 Hm); ab Bergstation Taubensteinbahn 1:30 h mit zwei steileren Anstiegen'),
         ('Kontakt', tel('+4980263959970', '08026 3959970') + ' · rotwandhaus.de')],
      q=[('Rotwandhaus', 'https://www.rotwandhaus.de/'), ('Rotwandhaus – Aufstieg', 'https://www.rotwandhaus.de/Aufstieg'), ('Alpenregion Tegernsee Schliersee', TS + 'a-rotwandhaus')]),
 dict(id='taubensteinhaus', name='Taubensteinhaus', hoehe='1.567 m', kopf='DAV Sektion München · Kategorie II', bild='taubensteinhaus.jpg', tags='eub',
      text='Aussichtsloge zwischen Aiplspitz und Rotwand, 15 Minuten von der Bergstation der Taubensteinbahn. Stützpunkt für Taubenstein, Jägerkamp, Hochmiesing und Rotwand. 2022 von der Sektion Bergbund an die Sektion München übergegangen.',
      f=[('Geöffnet', 'Sommersaison ab Mitte Mai; 2026 bis 7. November. Im Winter geschlossen, wieder ab Mai 2027; Mittwoch Ruhetag außerhalb der bayerischen Ferien'), ('Übernachtung', 'Mehrbettzimmer und Matratzenlager, nur online buchbar'), ('Zustieg', '15 min ab Bergstation; 1:30 h ab Spitzingsee'),
         ('Kontakt', tel('+4980269269039', '08026 9269039') + ' (nur im Sommer) · info@taubensteinhaus.de')],
      q=[('Alpenverein München & Oberland', 'https://www.alpenverein-muenchen-oberland.de/taubensteinhaus'),
         ('Saisonende 2026', 'https://www.alpenverein-muenchen-oberland.de/presse/medieninfos-2026/2026-09-10-saisonende-auf-den-huetten-des-alpenvereins-muenchen-oberland')]),
 dict(id='schoenfeldhuette', name='Schönfeldhütte', hoehe='1.410 m', kopf='DAV Sektion München · Kategorie II', bild='schoenfeldhuette.jpg', tags='euw', auf=[('2026-12-26', '2027-01-10')],
      text='„Basislager“ am Fuß des Jägerkamps, gut eine Stunde vom Spitzingsattel. Erste Nacht der Drei-Seen-Tour, ideal für Familien mit älteren Kindern.',
      f=[('Geöffnet', 'Mai bis Anfang November; im Winter 2026/27 offen, Mo/Di/Mi Ruhetag, Küche 11:30–16 Uhr.' + bis('2027-01-10', 'Bis 10. Januar 2027 täglich offen.')), ('Übernachtung', '26 Betten, 10 Lager'), ('Zustieg', 'ca. 1 h ab Spitzingsattel; im Sommer auch über die Taubensteinbahn'),
         ('Hinweis', 'kein Handyempfang, kein WLAN'), ('Kontakt', tel('+4980267496', '08026 7496'))],
      q=[('DAV – Geöffnete Hütten im Winter 2026/27', 'https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a'), ('Alpenverein München & Oberland', 'https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/schoenfeldhuette')]),
 dict(id='bodenschneidhaus', symbol=True, name='Bodenschneidhaus', hoehe='1.365 m', kopf='DAV Sektion Bodenschneid · Rettenbeck-Alm', bild='ausblickaufseevonfreundenreichalm.jpg', tags='euw',
      text='Auf der Rettenbeck-Alm zwischen Tegernsee und Spitzingsee unter der Bodenschneid. Ganzjährig offen, im Winter Ziel für Schneeschuh- und Skitourengeher. Von der Oberen Firstalm in rund 45 Minuten.',
      f=[('Geöffnet', 'täglich 9–22 Uhr, kein Ruhetag; Küche 11–16 und 18–19:30 Uhr.' + bis('2026-12-29', 'Am 27. und 28. Dezember 2026 nur bis 16 Uhr, am Folgetag jeweils ab 11 Uhr.')), ('Übernachtung', '48 Schlafplätze, davon 16 im Lager'), ('Zustieg', 'ca. 1,5 h ab Neuhaus, ca. 2 h ab Schliersee (Bahnhof oder Hennerer); im Winter ca. 2,5 h ab Spitzingsattel über die Obere Firstalm. Der Weg über den Gipfel führt durch Lawinengebiet'),
         ('Kontakt', tel('+491723735798', '0172 3735798'))],
      q=[('Bodenschneidhaus', 'https://www.bodenschneidhaus.de/'), ('muenchen.de', MU + 'spitzingsee')]),
 dict(id='obere-maxlraineralm', symbol=True, name='Obere Maxlraineralm', hoehe='1.520 m', kopf='Privat · am Taubenstein', bild='wandern-taubenstein.jpg', tags='euwb',
      text='Sonniger Wiesenboden unter dem Taubenstein, privat geführt. Im Sommer 10 Minuten von der Taubensteinbahn, sonst rund 1½ Stunden ab Spitzingsee.',
      f=[('Geöffnet', 'täglich, 365 Tage im Jahr'), ('Übernachtung', 'Zimmer mit drei oder fünf Betten und ein Schlaflager, mit Halbpension'), ('Zustieg', 'ca. 1:30 h ab Spitzingsee; im Sommer 10 min ab Bergstation Taubensteinbahn'), ('Kontakt', tel('+4980267382', '08026 7382') + ' · obere-maxlraineralm.com')],
      q=[('Obere Maxlraineralm', 'https://www.obere-maxlraineralm.com/'), ('Obere Maxlraineralm – Übernachten', 'https://www.obere-maxlraineralm.com/uebernachten/'), ('Alpenregion Tegernsee Schliersee', TS + 'a-obere-maxlraineralm-1')]),
 dict(id='dav-haus-spitzingsee', symbol=True, name='DAV-Haus Spitzingsee', hoehe='1.124 m', kopf='Selbstversorgerhaus · Alpenverein München & Oberland', bild='spitzingsee-perfekt.jpg', tags='uw',
      text='Leicht erhöht über dem Nordende des Sees, für Gruppen, Familien und Schulklassen. Selbstversorgung; Essen auf Wunsch von der Albert-Link-Hütte.',
      f=[('Geöffnet', 'ganzjährig; Hüttenruhe 1.3.–16.4.2027'), ('Übernachtung', '88 Plätze in Zwei-, Vier- und Sechsbettzimmern; Selbstversorgerhaus'), ('Kontakt', tel('+4980269209349', '08026 9209349'))],
      q=[('Alpenverein München & Oberland', 'https://www.alpenverein-muenchen-oberland.de/selbstversorgerhuetten/haus-spitzingsee')]),
 dict(id='wurzhuette', symbol=True, name='Alte Wurzhütte', hoehe='ca. 1.100 m', kopf='Gasthof · Südufer Spitzingsee', bild='wandern-brecherspitz.jpg', tags='euw',
      text='Der historische Gasthof am Südufer, 1720 errichtet und früher Enzianbrennerei – Ausgangspunkt für Rotwand, Maxlraineralm und die Valepp.',
      f=[('Adresse', 'Roßkopfweg 1, 83727 Spitzingsee'), ('Geöffnet', 'Stuben täglich 11–23 Uhr, warme Küche 11–21 Uhr, kein Ruhetag'), ('Übernachtung', 'Hotelzimmer'), ('Kontakt', tel('+49802660680', '08026 60680'))],
      q=[('Marriott – Geschichte Spitzingsee', 'https://www.marriott.com/hotels/travel/mucsb/'), ('Alte Wurzhütte', 'https://www.alte-wurzhuette.de/restaurant-spitzingsee')]),
 dict(id='forsthaus-valepp', name='Forsthaus Valepp', hoehe='ca. 880 m', kopf='Gasthaus · Valepp, nahe der Tiroler Grenze', bild='forsthaus-valepp.jpg', tags='eu',
      text='Das Forsthaus von 1841 zwischen Spitzingsee und Tiroler Grenze, nach Jahren Leerstand renoviert und seit August 2024 wieder offen. Beliebt bei Radlern im Valepptal.',
      f=[('Adresse', 'Valepp 1, 83727 Schliersee'), ('Geöffnet', '1. Mai bis 31. Dezember täglich ab 10 Uhr, warme Küche bis 18 Uhr. Vom 1. Januar bis 30. April geschlossen'), ('Übernachtung', '12 Doppel- und Familienzimmer; das Jägerhäusl als Selbstversorgerhaus auch im Winter'), ('Zustieg', 'ca. 1½–2 h ab Albert-Link-Hütte'),
         ('Kontakt', tel('+4980267809580', '08026 7809580'))],
      q=[('Forsthaus Valepp – Öffnungszeiten', 'https://www.forsthausvalepp.de/oeffnungszeiten.html'), ('komoot (Wiedereröffnung 2024)', 'https://www.komoot.com/highlight/820029')]),
]
SCHLIERSEE = [
 dict(id='schliersbergalm', name='Schliersbergalm', hoehe='1.061 m', kopf='Alpenhotel · Schliersee', bild='Schliersbergalmausblickschliersee.jpg', tags='euwb',
      text='Direkt über dem Schliersee, mit der Schliersbergbahn in rund 2 Minuten oder zu Fuß in unter einer Stunde ab Bahnhof. Sommerrodelbahn (rund 1 km), Spielplatz und Freibad.',
      f=[('Adresse', 'Schliersbergalm 1, 83727 Schliersee; Talstation Dekan-Maier-Weg 7'), ('Übernachtung', 'Hotelzimmer'), ('Bahn', 'November bis April täglich 8:30–18 Uhr, April bis Oktober 8:30–22 Uhr, jede Viertelstunde')],
      q=[('Schliersbergalm – Öffnungszeiten', 'https://www.schliersbergalm.de/offnungszeiten.html'), ('Anfahrt', 'https://www.schliersbergalm.de/anfahrt.html')]),
 dict(id='gindelalm', symbol=True, name='Gindelalm', hoehe='1.242 m', kopf='Drei bewirtschaftete Hütten · zwischen Schliersee und Tegernsee', bild='haeuschen-von-sennerin.jpg', tags='eus',
      text='Am Sattel zwischen Gindelalmschneid und Auerberg stehen drei Hütten, alle bewirtschaftet. Am Prinzenweg vom Schliersee zum Tegernsee; Kreuzbergalm und Neureuth in der Nähe.',
      f=[('Geöffnet', 'Almsaison ab 1. Mai bis Mitte oder Ende Oktober, bei schönem Wetter teils länger; Gindelalm 2 montags zu (ist Montag Feiertag: Dienstag). Im Winter geschlossen'), ('Übernachtung', 'Gindelalm 2: zurzeit nicht möglich (Personalmangel, Stand 26.12.2026)'), ('Bezahlen', 'nur bar'), ('Zustieg', 'ca. 1:30 h ab Hausham oder Schliersee (Hennererstraße)'), ('Kontakt', tel('+491739439384', '0173 9439384') + ' · gindelalm.de')],
      q=[('Gindelalm', 'https://www.gindelalm.de/'), ('Alpenregion Tegernsee Schliersee – Gindelalm 1', TS + 'a-gindelalm-1'), ('Gindelalm 3', TS + 'a-gindelalm-3')]),
 dict(id='kreuzbergalm', symbol=True, name='Kreuzbergalm', hoehe='1.223 m', kopf='Alm · zwischen Schliersee und Tegernsee', bild='kleinessennerhaeuschen.jpg', tags='es',
      text='Alm am Prinzenweg vom Schliersee zum Tegernsee, am schnellsten ab dem Hennerer.',
      f=[('Geöffnet', 'nur in der Almsaison: 1. Mai bis 18. Oktober, täglich 10–17 Uhr'), ('Zustieg', 'ca. 1:30 h ab Parkplatz Café Hennerer über den Prinzenweg'), ('Kontakt', tel('+49802591739', '08025 91739'))],
      q=[('Alpenregion Tegernsee Schliersee', TS + 'a-kreuzbergalm')]),
 dict(id='freudenreichalm', name='Freudenreichalm', hoehe='ca. 1.300 m', kopf='Alm · unter der Bodenschneid', bild='Freudenreich%20Alm.jpg', tags='es',
      text='Bewirtschaftete Alm mit Blick auf die Bodenschneid, beliebt bei Mountainbikern. Über den Freudenreichsattel (Schiebe- und Tragestück) geht es hinüber zur Oberen Firstalm.',
      f=[('Geöffnet', 'nur bei schönem Wetter: im Sommer bis Mitte September täglich, danach bis Mitte Oktober am Wochenende'), ('Zustieg', 'aus Richtung Fischhausen-Neuhaus/Josefsthal, Teil der Bodenschneid-Runden')],
      q=[('Alpenregion Tegernsee Schliersee', TS + 'a-freudenreich-alm'), ('komoot', 'https://www.komoot.com/highlight/997075')]),
 dict(id='ankelalm', name='Ankelalm', hoehe='1.285 m', kopf='Brotzeitalm · am Brecherspitz', bild='ankelalm-front.jpg', tags='es',
      text='Kleine Alm im Kessel unter dem Brecherspitz, 2019 neu aufgebaut. Brotzeiten, Kuchen, Käse und Milch von der Alm – gute Rast vor dem Gipfel.',
      f=[('Geöffnet', 'nur im Sommer in der Almsaison; der Markt Schliersee nennt Mo–Do 9–21, Fr 9–18 Uhr, Sa/So Ruhetag'), ('Zustieg', 'ca. 1:30 h ab Parkplatz Dürnbachstraße in Neuhaus (3,7 km, 450 Hm); ab Oberer Firstalm über den Brecherspitz 3,4 km, rund 2:30 h, nur mit Trittsicherheit'), ('Höhe', '1.285 m laut amtlichem Geländemodell; auf Schildern und in Führern steht meist 1.311 m')],
      q=[('Markt Schliersee – Gastronomie', 'https://www.schliersee.de/winter/ihre-gastgeber/gastronomie/'), ('servus-schliersee – Ankelalm', 'https://servus-schliersee.de/en/hiking/from-neuhaus-to-the-ankelalm/'), ('Bayerische Vermessungsverwaltung – Geländemodell DGM1, eigene Abfrage', 'https://geodaten.bayern.de/opengeodata/OpenDataDetail.html?pn=dgm1'), ('Eigene Messung mit BRouter, Karten von OpenStreetMap', 'https://www.openstreetmap.org/way/48821845')]),
 dict(id='almbad-huberspitz', symbol=True, name='Almbad Huberspitz', hoehe='1.050 m', kopf='Berggasthaus · über Hausham', bild='Schliersee.jpg', tags='ew',
      text='Über dem Schliersee mit Blick bis zum Wendelstein, barrierearm zertifiziert.',
      f=[('Geöffnet', 'für Tagesgäste Fr, Sa, So und feiertags 12–17 Uhr; Änderungen stehen auf almbad.de'), ('Übernachtung', '30 Betten, in der Regel nur für geschlossene Gruppen'), ('Zustieg', '35–40 min ab Tal-Parkplatz an der Gindelalmstraße in Hausham'), ('Adresse', 'Huberspitzweg 1, 83734 Hausham'), ('Kontakt', tel('+498026929676 0'.replace(' ', ''), '08026 9296760') + ' · almbad.de')],
      q=[('Almbad Huberspitz', 'https://www.almbad.de/huberspitz/'), ('Alpenregion Tegernsee Schliersee', TS + 'a-almbad-huberspitz-1'), ('Bayern Tourismus – Reisen für Alle', 'https://bavaria.travel/accessible-holidays/almbad-huberspitz/')]),
]
BAYRISCHZELL = [
 dict(id='wendelsteinhaus', symbol=True, name='Wendelsteinhaus', hoehe='1.724 m', kopf='Berggasthaus · an Zahnrad- und Seilbahn', bild='bodenschneid-cc.jpg', tags='ewb',
      text='Rund 100 m unter dem Gipfel, 1882/83 erbaut, direkt an beiden Bergstationen. Die höchste Einkehr der Region; übernachten ist aus Brandschutzgründen nicht mehr möglich.',
      f=[('Geöffnet', 'gekoppelt an die Bahnbetriebszeiten (wendelsteinbahn.de)'), ('Übernachtung', 'nein'), ('Kontakt', tel('+498023404', '08023 404'))],
      q=[('Wendelsteinbahn', 'https://www.wendelsteinbahn.de/'), ('muenchen.de', MU + 'berghuetten-am-wendelstein')]),
 dict(id='mitteralm', symbol=True, name='Mitteralm', hoehe='1.200 m', kopf='DAV Sektion Bergbund Rosenheim · Wendelstein', bild='kleines-haeuschen.jpg', tags='euwb',
      text='Zwischen Brannenburg und Wendelsteingipfel, mit eigener Bedarfshaltestelle der Zahnradbahn. Die einzige Wendelstein-Hütte mit Übernachtung.',
      f=[('Geöffnet', 'ganzjährig, im Winter 2026/27 ab 26. Dezember; Mo/Di Ruhetag, So ab 17 Uhr geschlossen'), ('Übernachtung', 'bis 55 Plätze in Zimmern und Lagern'), ('Zustieg', 'ca. 1:30 h ab Brannenburg-St. Margarethen'),
         ('Kontakt', tel('+4980342760', '08034 2760'))],
      q=[('DAV – Geöffnete Hütten im Winter 2026/27', 'https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a'), ('muenchen.de', MU + 'berghuetten-am-wendelstein')]),
 dict(id='wendelsteinalm', symbol=True, name='Wendelsteinalm', hoehe='ca. 1.420 m', kopf='Alm · privat', bild='wanderweg-mit-gipfelkreuz.jpg', tags='es',
      text='1923 erbaut, nur zur Almsaison bewirtschaftet; am kürzesten vom Sudelfeldpass.',
      f=[('Übernachtung', 'nein')], q=[('muenchen.de', MU + 'berghuetten-am-wendelstein')]),
 dict(id='walleralm', symbol=True, name='Walleralm', hoehe='1.412 m', kopf='Berggasthof · Oberes Sudelfeld', bild='haeuschen-in-den-alpen.jpg', tags='ew',
      text='Mitten im Wander- und Skigebiet Sudelfeld, ganzjährig offen; Ausgangspunkt für Kleinen und Großen Traithen.',
      f=[('Geöffnet', 'im Winter täglich 8:30–17 Uhr, mittwochs mit Skitourenabend bis 21:45 Uhr'), ('Zustieg', 'in der Skisaison nur mit dem Lift, spätestens um 15:30 Uhr'), ('Adresse', 'Oberes Sudelfeld 1, 83735 Bayrischzell'), ('Kontakt', tel('+498023722', '08023 722') + ' · walleralm.de')],
      q=[('Walleralm', 'https://www.walleralm.de/'), ('Bayrischzell – Berggasthof Walleralm', 'https://www.bayrischzell.de/a-berggasthof-walleralm'), ('Bayern Tourismus – Reisen für Alle', 'https://bavaria.travel/accessible-holidays/berggasthof-walleralm-restaurant/'), ('bergtour-online', 'https://www.bergtour-online.de/beschreibungen/wanderungen-bayrischzell/huettenwanderungen/')]),
 dict(id='kesselalm', symbol=True, name='Kesselalm', hoehe='1.285 m', kopf='Alm · am Breitenstein (Fischbachau)', bild='wohnen-in-den-alpen.jpg', tags='euw',
      text='Fast das ganze Jahr offen. Im Winter ist der Almweg von Birkenstein bei genug Schnee eine Naturrodelbahn, knapp 3 km lang und mit steileren Stücken.',
      f=[('Geöffnet', 'ganzjährig, Donnerstag Ruhetag (außer an Feiertagen); 10:30–17 Uhr, im Winter 11–16 Uhr. Bei schlechtem Wetter bleibt die Alm zu, das steht dann auf kesselalm.com'), ('Übernachtung', 'Schlaflager für rund 20 Personen und ein kleines Doppelzimmer'), ('Zustieg', 'ca. 1 h ab Birkenstein, rund 435 Hm'), ('Kontakt', tel('+4980282602', '08028 2602') + ' · kesselalm.com')],
      q=[('Kesselalm', 'https://kesselalm.com/'), ('Fischbachau – Winterwandern zur Kesselalm', 'https://www.fischbachau.de/a-zur-kesselalm')]),
]
TEGERNSEE = [
 dict(id='neureuth', name='Berggasthof Neureuth', hoehe='1.264 m', kopf='Berggasthof · Hausberg von Tegernsee', bild='tegernsee-see.jpg', tags='ew',
      text='Riesige Sonnenterrasse mit Blick über den ganzen Tegernsee; viele Aufstiege, auch für Kinder. Im Winter Rodeln.',
      f=[('Geöffnet', 'Di–So 8:30–18 Uhr, donnerstags bis 22 Uhr; Montag Ruhetag (ist Montag Feiertag, dann Dienstag). Betriebsurlaub im Spätherbst.' + bis('2026-12-31', 'Am 31. Dezember 2026 nur bis 17 Uhr.')), ('Übernachtung', 'nein'), ('Bezahlen', 'nur bar'), ('Zustieg', '1 h ab Parkplatz Neureuth, 1:30 h ab Bahnhof Tegernsee, 1:15 h ab Parkplatz Gmund-Gasse'), ('Kontakt', tel('+4980224408', '08022 4408') + ' · neureuth.com')],
      q=[('Berggasthof Neureuth – Öffnungszeiten', 'https://www.neureuth.com/de/oeffnungszeiten'), ('Berggasthof Neureuth – Anreise', 'https://www.neureuth.com/de/anreise')]),
 dict(id='riederstein', symbol=True, name='Berggasthaus Riederstein am Galaun', hoehe='1.060 m', kopf='Berggasthaus · unter der Riederstein-Kapelle', bild='abendblick-mangfallgebirge.jpg', tags='euw',
      text='Sonnenterrasse über dem Tegernsee. Zur Kapelle auf dem Riederstein geht es steil weiter, über mehr als 500 Stufen. Im Winter wird auf dem Weg nach Tegernsee gerodelt.',
      f=[('Geöffnet', 'Do–Mo 9–17 Uhr, Di/Mi Ruhetag'), ('Übernachtung', 'zwei Ferienwohnungen'), ('Bezahlen', 'nur bar'), ('Zustieg', 'ca. 1 h ab Tegernsee, 45 min ab Rottach-Egern'), ('Kontakt', tel('+498022273022', '08022 273022'))],
      q=[('Berggasthaus Riederstein', 'https://www.berggasthaus-riederstein-am-galaun.de/kontakt/'), ('Tegernseer Tal Tourismus', TT + 'gastronomie/berggasthaus-riederstein-am-galaun-1'), ('Tegernseer Tal Tourismus – Kapelle', TT + 'pois/riedersteinkapelle'), ('muenchen.de – Riederstein', 'https://www.muenchen.de/freizeit/ausflugsziele/riederstein')]),
 dict(id='aueralm', symbol=True, name='Aueralm', hoehe='1.266 m', kopf='Alm · über Bad Wiessee', bild='Bergaussicht.jpg', tags='ew', auf=[('2026-12-26', '2027-01-03')],
      text='Eine der bekanntesten Almen am Tegernsee, ganzjährig bewirtschaftet; im Winter Rodeln ins Söllbachtal.',
      f=[('Geöffnet', 'Di, Do–So 9–17 Uhr, Mi 10:30–22 Uhr; Montag Ruhetag außer an Feiertagen.' + bis('2027-01-06', 'Nach dem 25. Dezember 2026 vorerst auch montags offen.')), ('Übernachtung', 'nein'), ('Bezahlen', 'nur bar oder mit PayPal'), ('Zustieg', 'ca. 1:30 h ab Bad Wiessee (Parkplatz Sonnenbichl)'),
         ('Kontakt', tel('+49802283600', '08022 83600') + ' · aueralm.de')],
      q=[('muenchen.de', MU + 'tegernsee'), ('Aueralm', 'https://www.aueralm.de/')]),
 dict(id='hirschberghaus', symbol=True, name='Hirschberghaus', hoehe='1.511 m', kopf='Privat · unter dem Hirschberg', bild='rotwand-stufen-cc.jpg', tags='euw',
      text='Klassiker am Tegernsee unterhalb des Hirschbergs, von der Hütte sind es noch 30 Minuten zum Gipfel. Nach längerer Schließung wieder bewirtschaftet.',
      f=[('Geöffnet', '9:30–18 Uhr, freitags bis 22 Uhr, Dienstag Ruhetag (gilt bis 30. April 2027).' + bis('2027-01-01', 'Am 1. Januar 2027 von 10 bis 22 Uhr.')), ('Übernachtung', '26 bis 28 Plätze, nur Zimmer, kein Lager'), ('Zustieg', 'ca. 2 h ab Parkplatz Scharling'), ('Kontakt', tel('+4915563356500', '0155 63356500'))],
      q=[('Tegernseer Tal Tourismus', TT + 'gastronomie/hirschberg-berggasthaus')]),
 dict(id='altes-wallberghaus', symbol=True, name='Altes Wallberghaus', hoehe='1.512 m', kopf='Berghotel · Wallberg', bild='rotwand-weg-cc.jpg', tags='euwb', zu=[('2026-12-21', '2026-12-25'), ('2027-04-05', '2027-04-30')],
      text='Rund 120 Jahre alt, am Sattel zwischen Wallberg und Setzberg; mit der Wallbergbahn oder in 2½ Stunden zu Fuß.',
      f=[('Geöffnet', 'Mi–So 10–15:30 Uhr, Küche 11–15 Uhr; Mo/Di Ruhetag außer an Feiertagen.' + bis('2026-12-31', 'Am 31. Dezember 2026 nur bis 14 Uhr.') + bis('2027-04-30', 'Betriebsurlaub 5. bis 30. April 2027.')), ('Übernachtung', 'Einzel- bis Sechsbettzimmer und Bettenlager, mit Frühstück und Abendessen'), ('Zustieg', '2:30 h ab Talstation Wallbergbahn, rund 750 Hm; oder 15 min ab Bergstation'), ('Kontakt', tel('+4980227056979', '08022 7056979') + ' · wallberg-haus.de')],
      q=[('Altes Wallberghaus – Öffnungszeiten', 'https://wallberg-haus.de/oeffnungszeiten/'), ('Altes Wallberghaus – Anreise', 'https://wallberg-haus.de/anreise/'), ('Tegernseer Tal Tourismus', TT + 'gastronomie/altes-wallberghaus')]),
 dict(id='wallbergmoosalm', symbol=True, name='Wallbergmoosalm', hoehe='1.117 m', kopf='Berggasthaus · Wallberg', bild='wanderweg-mit-gipfelkreuz.jpg', tags='ew',
      text='An der Wallberg-Rodelbahn, eine der längsten Naturrodelbahnen Deutschlands (6,5 km).',
      f=[('Geöffnet', 'Mi/Do Ruhetag; Uhrzeiten vorher erfragen'), ('Zustieg', 'gut 1 h ab Talstation Wallbergbahn über den Winterweg; die Mautstraße ist nur im Sommer offen'), ('Kontakt', tel('+498022865546', '08022 865546'))], q=[('Tegernseer Tal Tourismus', TT + 'gastronomie/wallbergmoos-alm')]),
 dict(id='moni-alm', symbol=True, name='Moni-Alm', hoehe='1.002 m', kopf='Berggasthof · Sutten (Rottach-Egern)', bild='Alpen.jpg', tags='ew',
      text='Berggasthof mit Sonnenterrasse in der Sutten, zwischen Tegernsee und Spitzingsee. Von hier ist die Obere Firstalm zu Fuß in rund einer Stunde erreichbar.',
      f=[('Geöffnet', 'Sa–Do 9–18 Uhr, Freitag Ruhetag; feiertags geöffnet, bei schlechtem Wetter kürzer'), ('Adresse', 'Sutten 42, 83700 Rottach-Egern'), ('Anfahrt', 'Mautstraße Enterrottach; MVV-Regionalbus 360 (Tegernsee – Rottach-Egern – Moni-Alm) bis Haltestelle „Moni-Alm“'),
         ('Kontakt', tel('+498022664154', '08022 664154') + ' · moni-alm.de')],
      q=[('Moni Alm', 'https://www.moni-alm.de/'), ('DAV München & Oberland – Netz Oberland 05/2026 (Bus 360)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/mHHnkg3WjZkU16C84XpGng/netz-oberland-2026-05-03.pdf')]),
 dict(id='lukas-alm', symbol=True, name='Lukas-Alm', hoehe='1.190 m', kopf='Alm · Sutten (Rottach-Egern)', bild='valepper-almen-cc.jpg', tags='euw', auf=[('2026-12-25', '2027-01-03')],
      text='Gemütliche Alm oberhalb der Sutten mit Blick zu Wallberg und Risserkogel, mit vier Gästezimmern. Vom Parkplatz Moni-Alm steil auf Asphalt hinauf, Radler nehmen besser die Schotterauffahrt.',
      f=[('Geöffnet', 'Mi–So 10–18 Uhr, donnerstags bis 22 Uhr (nicht im Dezember); Mo/Di Ruhetag.' + bis('2027-01-03', 'Vom 25. Dezember 2026 bis 3. Januar 2027 durchgehend offen.')), ('Übernachtung', 'vier Gästezimmer mit Dusche und WC'), ('Bezahlen', 'nur bar'), ('Zustieg', 'ca. 1:15 h ab Mautstation Enterrottach bzw. kurz ab Parkplatz Moni-Alm'), ('Kontakt', tel('+49802267760', '08022 67760') + ' · lukas-alm.de')],
      q=[('Lukas-Alm', 'https://www.lukas-alm.de/'), ('Tegernseer Tal Tourismus', TT + 'gastronomie/lukasalm'), ('bergtour-online', 'https://www.bergtour-online.de/bergtouren/bergwanderungen/leicht/lukas-alm/')]),
 dict(id='schwaigeralm', symbol=True, name='Schwaigeralm', hoehe='Kreuth', kopf='Alm · Kreuth', bild='sonnenuntergang-obere.jpg', tags='ew',
      text='Almgasthof bei Kreuth, etwa zehn Gehminuten vom Wanderparkplatz; passt als Rast bei Touren im Langenautal Richtung Valepp.',
      f=[('Geöffnet', '11–22 Uhr, Mittwoch Ruhetag'), ('Adresse', 'Raineralmweg 85, 83708 Kreuth'), ('Kontakt', tel('+498029272', '08029 272'))], q=[('Tegernseer Tal Tourismus', TT + 'gastronomie/schwaigeralm-restaurant')]),
 dict(id='buchsteinhuette', symbol=True, name='Buchsteinhütte', hoehe='1.260 m', kopf='Hüttenverein Buchstein · unter Roß- und Buchstein', bild='wandern-brecherspitz.jpg', tags='euw', zu=[('2026-12-30', '2026-12-30')], auf=[('2026-12-28', '2026-12-29')],
      text='Ganzjährig bewirtschaftet, gehört dem Hüttenverein Buchstein (kein DAV). Im Winter Rodeln zur Winterstube; im Sommer Zwischenstation zur Tegernseer Hütte.',
      f=[('Geöffnet', 'im Winter Fr/Sa 10:30–21 Uhr, So 10:30–16 Uhr, Mi/Do 10:30–16 Uhr nur bei gutem Wetter; Mo/Di Ruhetag.' + bis('2026-12-31', 'Am 28. und 29. Dezember 2026 offen, am 30. geschlossen, am 31. bis 15 Uhr.')), ('Übernachtung', '40 Betten in Zimmern und Lagern, Anfrage nur per E-Mail; Hüttenschlafsack ist Pflicht'), ('Zustieg', 'ca. 1:30 h ab Parkplatz Klamm (Winterstube)'), ('Kontakt', tel('+498029244', '08029 244') + ' · buchsteinhuette.com')],
      q=[('Buchsteinhütte', 'https://www.buchsteinhuette.com/'), ('Tegernseer Tal Tourismus', TT + 'gastronomie/buchstein-huette')]),
 dict(id='tegernseer-huette', name='Tegernseer Hütte', hoehe='1.650 m', kopf='DAV Sektion Tegernsee · zwischen Roß- und Buchstein', bild='tegernseer-huette.jpg', tags='eus',
      text='Spektakulär in der Scharte zwischen Roßstein und Buchstein. Trittsicherheit nötig; kürzester Weg ab Bayerwald über die Sonnbergalm.',
      f=[('Geöffnet', 'Mitte Mai bis Anfang November; im Winter geschlossen'), ('Übernachtung', '21 Matratzenlager in zwei Räumen, Hüttenschlafsack mitbringen'), ('Zustieg', '2–3 h ab Parkplatz „Roß- und Buchstein“, 4,5 km und ca. 900 Hm'),
         ('Kontakt', tel('+491754115813', '0175 4115813'))],
      q=[('muenchen.de', MU + 'tegernsee'), ('Tegernseer Tal Tourismus', TT + 'gastronomie/tegernseer-huette'), ('Tegernseer Hütte – Kommen', 'https://tegernseerhuette.de/kommen'), ('Tegernseer Hütte – Bleiben', 'https://tegernseerhuette.de/bleiben')]),
 dict(id='siebenhuetten', symbol=True, name='Siebenhütten', hoehe='836 m', kopf='Jausenstation · Wildbad Kreuth', bild='wanderpfad-im-nebel.jpeg', tags='es',
      text='Von einst sieben Hütten stehen noch drei, in einer gibt es Brotzeit. 35–45 Minuten ab Wildbad Kreuth, ideal mit Kindern.',
      f=[('Geöffnet', 'je nach Schnee ab Ostern oder Mai bis Ende Oktober; Freitag Ruhetag außer an Feiertagen'), ('Übernachtung', 'nein'), ('Kontakt', tel('+4915112043909', '0151 12043909'))],
      q=[('Tegernseer Tal Tourismus', TT + 'gastronomie/siebenhuetten'), ('Alpenverein München & Oberland – Wanderung zu den Siebenhütten', 'https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/siebenhuetten_wanderung')]),
 dict(id='koenigsalm', symbol=True, name='Königsalm', hoehe='1.114 m', kopf='Alm · Kreuth', bild='ausblickschliersbergalm.jpg', tags='es',
      text='Mit 46 m langer Almhütte und dem Kavaliershaus von König Max I. Joseph. In der Weidezeit bewirtschaftet, hausgemachter Kuchen.',
      f=[('Geöffnet', 'in der Weidezeit ab etwa Mitte Juni, Dienstag Ruhetag; 2026 ging es bei schönem Wetter bis 19. Oktober'), ('Zustieg', 'ca. 1:30 h ab Parkplatz Klamm, auch ab Parkplatz Siebenhütten'), ('Kontakt', tel('+498029487', '08029 487'))],
      q=[('Tegernseer Tal Tourismus', TT + 'gastronomie/koenigsalm'), ('Alpenverein München & Oberland – Tourenblatt', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/AAXvRfWUuc01cpRmtKvPYw/koenigsalm.pdf')]),
]
LENGGRIES = [
 dict(id='lenggrieser-huette', symbol=True, name='Lenggrieser Hütte', hoehe='1.338 m', kopf='DAV Sektion Lenggries · am Seekarkreuz', bild='rotwand-ausblick-im-winter.jpg', tags='euw', zu=[('2026-12-04', '2026-12-27')],
      text='Hoch über Lenggries am Fuß des Seekarkreuzes, ganzjährig bewirtschaftet.',
      f=[('Geöffnet', 'ganzjährig; im Winter (November bis April) Mo/Di Ruhetag.' + bis('2026-12-27', 'Betriebsurlaub bis 27. Dezember 2026.')), ('Übernachtung', '48 Plätze in sieben Lagern, Hüttenschlafsack nötig'), ('Zustieg', 'ca. 2 h ab Lenggries-Hohenburg über den Grasleitensteig; im Winter ca. 3 h auf der präparierten Forststraße'),
         ('Kontakt', tel('+4980425633096', '08042 5633096') + ' · lenggrieserhuette.de')],
      q=[('Lenggrieser Hütte', 'https://www.lenggrieserhuette.de/'), ('Lenggrieser Hütte – Lage und Aufstieg', 'https://www.lenggrieserhuette.de/lage-aufstieg.html'), ('DAV – Geöffnete Hütten im Winter 2026/27', 'https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a')]),
 dict(id='brauneck-gipfelhaus', symbol=True, name='Brauneck-Gipfelhaus', hoehe='1.540 m', kopf='DAV Alpiner Ski-Club München · Brauneck', bild='AusblickWinterunterfirst.jpg', tags='euwb',
      text='Mit großer Panoramaterrasse über Lenggries, im Winter mitten im Skigebiet Brauneck.',
      f=[('Geöffnet', 'Mo/Di Ruhetag'), ('Übernachtung', 'ja, auf Anfrage'), ('Kontakt', tel('+4980428786', '08042 8786'))], q=[('Brauneck-Gipfelhaus', 'https://www.brauneckgipfelhaus.de/')]),
]
TIROL = [
 dict(id='blaubergalm', symbol=True, name='Blaubergalm', hoehe='1.540 m', kopf='🇦🇹 Alm · Südseite der Blauberge (Achenkirch)', bild='aussicht%20Vallepp.jpg', tags='eus',
      text='Kleine Alm knapp hinter der Grenze; Käse, Speck und Brot aus eigener Erzeugung. Aufstieg von Wildbad Kreuth durch die Wolfsschlucht, mit Drahtseilen gesichert (Trittsicherheit, Schwindelfreiheit).',
      f=[('Geöffnet', 'etwa Juni bis Anfang Oktober, vorher anrufen'), ('Übernachtung', 'nach Reservierung'), ('Zustieg', 'ca. 3 h ab Parkplatz Siebenhütten bei Wildbad Kreuth, 780 Hm'), ('Kontakt', tel('+436642306719', '+43 664 2306719'))],
      q=[('Alpenverein München & Oberland – Blaubergkamm und Halserspitz', 'https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/blaubergkamm-halserspitz_bergwanderung'), ('Alpenverein München & Oberland – Tourenblatt (2012, PDF)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/tcS7233ibeQMmade4jtI0A/blaubergalm.pdf')]),
 dict(id='kala-alm', symbol=True, name='Kala Alm', hoehe='1.365 m', kopf='🇦🇹 Thiersee · Pendling · mit Rodelbahn', bild='rotwand-ausblick-im-winter.jpg', tags='euw',
      text='Alm über Thiersee, südwestlich vom Pendling, seit drei Generationen in derselben Familie. Im Winter einer der Rodelklassiker im Raum Kufstein: beleuchtete Naturrodelbahn von rund 3 km ab dem Alpengasthof Schneeberg.',
      f=[('Geöffnet', 'Winter Mi–Sa 9–23, So 9–19 Uhr; Sommer Mi–Sa 9–22, So 9–18 Uhr; Mo/Di Ruhetag'), ('Rodelbahn', 'rund 3 km und 400 Hm laut Tourismusverband, die Alm selbst nennt 3,8 km. Aufstieg ca. 1 h auf der Bahn. Licht und Rodelverleih nur Mittwoch bis Sonntag; Einsitzer 5 €, Doppelsitzer 8 €'), ('Übernachtung', '36 Plätze in zwei Doppel- und vier Mehrbettzimmern'),
         ('Höhe', '1.365 m laut Laserscan-Höhenmodell; die Alm schreibt rund 1.400 m, der Tourismusverband 1.430 m'), ('Start', 'Alpengasthof Schneeberg, Schneeberg 50, 6335 Thiersee (Parkplatz kostenpflichtig)'), ('Ab Oberer Firstalm', 'mit dem Gravelbike über Valepp, Landl und Thiersee rund 49 km und 1.730 Hm (BRouter): <a href="/gravel.html#sec-tirol">Grenzgänger-Tour GG-AT-02</a>'), ('Adresse', 'Schneeberg 50a, 6335 Thiersee'), ('Kontakt', tel('+436642055358', '+43 664 2055358') + ' · kala-alm.at')],
      q=[('Kala Alm', 'https://www.kala-alm.at/'), ('Kala Alm – Rodelbahn', 'https://www.kala-alm.at/de/auffi-zu-fuss-owi-mit-schwung.html'), ('Kufsteinerland – Naturrodelbahn Kala Alm', 'https://www.kufstein.com/de/tours/naturrodelbahn-kala-alm.html'), ('Höhenservice Österreich – Abfrage für die Kala Alm: 1.364,9 m', 'https://voibos.rechenraum.com/voibos/voibos?name=hoehenservice&amp;Koordinate=12.0914573,47.5671406&amp;CRS=4326')]),
 dict(id='erzherzog-johann-klause', symbol=True, name='Erzherzog-Johann-Klause', hoehe='814 m', kopf='🇦🇹 Jausenstation · Brandenberger Ache', bild='schotterweg-ache-tirol.jpg', tags='s',
      hinweis='Geschlossen, keine Einkehr. Die Tourismusverbände Achensee und Alpbachtal haben ihre Seiten zur Klause gelöscht (Stand 27. Dezember 2026).',
      text='Historische Triftklause an der Brandenberger Ache, über die Valepp mit Rad oder zu Fuß erreichbar. Als Ziel lohnt sie sich weiter, Brotzeit und Wasser mitnehmen.',
      f=[('Zustieg', 'aus der Valepp bzw. von Brandenberg (Kaiserhaus) ca. 7,5 km')],
      q=[('Tiroler Tageszeitung (2019) – keine Betriebsgenehmigung, hohe Sanierungskosten', 'https://www.tt.com/artikel/15704696/beliebtes-ausflugsgasthaus-in-brandenberg-bleibt-heuer-geschlossen')]),
 dict(id='gufferthuette', symbol=True, name='Gufferthütte', hoehe='1.475 m', kopf='🇦🇹 DAV Sektion Mühldorf · Brandenberger Alpen', bild='Bergaussicht.jpg', tags='eus',
      text='Auf Almwiesen zwischen Blaubergen und Rofan, Umweltgütesiegel und „So schmecken die Berge“. Seit 2014 bzw. 2024 bei der Sektion Mühldorf.',
      f=[('Geöffnet', 'Mitte Mai bis Oktober'), ('Übernachtung', '38 Betten in Zimmern und 24 Lager; der Winterraum mit Ofen ist ohne Schlüssel offen'), ('Zustieg', 'ca. 2 h ab Parkplatz Köglboden (957 m) an der Straße Achenkirch–Steinberg; 3:30 h ab Kreuth'), ('Kontakt', tel('+436641272240', '+43 664 1272240') + ' (Mai bis Oktober)')],
      q=[('Gufferthütte', 'https://www.gufferthuette.at/'), ('Gufferthütte – Aufstieg', 'https://www.gufferthuette.at/aufstieg'), ('Tirol Werbung', 'https://www.tirol.at/aktivitaeten/sport/wandern/av-huetten/alle-huetten/gufferthuette')]),
 dict(id='erfurter-huette', symbol=True, name='Erfurter Hütte', hoehe='1.834 m', kopf='🇦🇹 DAV Sektion Ettlingen · Rofan', bild='wanderer-bayern.jpg', tags='euwb',
      text='Direkt an der Bergstation der Rofanseilbahn auf dem Mauritzköpfl, mit Blick auf Achensee und Karwendel. Stützpunkt am Adlerweg.',
      f=[('Geöffnet', 'Sommer und Winter, nach den Zeiten der Rofanseilbahn'), ('Übernachtung', '35 Betten und 40 Lager; im Winter außerhalb der Ferien nur Donnerstag bis Sonntag'), ('Zustieg', 'Rofanseilbahn ab Maurach oder ca. 2:15 h zu Fuß'),
         ('Kontakt', tel('+4352435517', '+43 5243 5517'))],
      q=[('Erfurter Hütte', 'https://www.erfurterhuette.at/'), ('Tirol Werbung', 'https://www.tirol.at/aktivitaeten/sport/wandern/av-huetten/alle-huetten/erfurter-huette')]),
 dict(id='dalfazalm', symbol=True, name='Dalfazalm', hoehe='1.693 m', kopf='🇦🇹 Alm · Rofan über dem Achensee', bild='spitzingsee-perfekt.jpg', tags='eus',
      text='Urige Alm mit Blick auf den Achensee, Kühe und Schafe rundherum; die Familie Moser führt sie bereits in der vierten Generation. Rund 45 Minuten von der Rofanseilbahn.',
      f=[('Geöffnet', '6. Mai bis 7. November 2027'), ('Übernachtung', 'Doppelzimmer und Lager'), ('Kontakt', tel('+436649159807', '+43 664 9159807'))],
      q=[('Dalfazalm', 'https://www.dalfazalm.at/'), ('Dalfazalm – Wanderziele', 'https://www.dalfazalm.at/bergtouren-und-wanderziele')]),
 dict(id='berggasthof-rofan', name='Berggasthof Rofan', hoehe='1.840 m', kopf='🇦🇹 Berggasthof · Bergstation Rofanseilbahn', bild='Grenze%20%C3%96sterreich.jpg', tags='eb',
      text='Familie Hollaus, große Terrasse direkt an der Bergstation; Tiroler Küche, Wildspezialitäten.',
      f=[], q=[('Achensee Tourismus', 'https://www.achensee.com/en/map-detail/berggasthof-rofan-1'), ('Tirol Werbung', 'https://www.tirol.at/aktivitaeten/kulinarik/gastronomie/berggasthof-rofan')]),
 dict(id='bayreuther-huette', name='Bayreuther Hütte', hoehe='1.576 m', kopf='🇦🇹 DAV Sektion Bayreuth · Rofan-Südseite', bild='Grenze%20%C3%96sterreich.jpg', tags='eus',
      text='Sonnige Aussichtslage über Inntal, Alpbachtal und Zillertal; familiengeeignet, kein Absturzgelände direkt an der Hütte.',
      f=[('Geöffnet', 'im Winter geschlossen; 15. Mai bis 8. Oktober 2027, am 9. Oktober bei schönem Wetter Tagesbetrieb'), ('Übernachtung', '24 Betten, 28 Lager'), ('Zustieg', 'ca. 3 h und 1.050 Hm ab Kramsach, ca. 2:30 h ab Münster. Die Sonnwendjochbahn fährt nicht mehr'), ('Kontakt', tel('+436643425103', '+43 664 3425103'))],
      q=[('Bayreuther Hütte', 'https://bayreuther-huette.de/unsere-huette/'), ('Achensee', 'https://www.achensee.com/en/map-detail/bayreuther-huette-122210954/')]),
 dict(id='ruebezahl-alm', name='Rübezahl-Alm', hoehe='1.172 m', kopf='🇦🇹 Alm · Ellmau am Wilden Kaiser', bild='Grenze%20%C3%96sterreich.jpg', tags='ew',
      text='1778 als Kuhstall erbaut, Blick auf den Wilden Kaiser, an der Hartkaiser-Abfahrt; Schnitzfiguren-Wanderweg.',
      f=[('Geöffnet', 'Winter 2026/27: 9–17:30 Uhr, ab 14. Januar 2027 donnerstags geschlossen. Sommer ab 6. Mai 2027: 9–17 Uhr, mittwochs und donnerstags geschlossen (außer feiertags)'), ('Übernachtung', 'nein'), ('Kontakt', tel('+4353582646', '+43 5358 2646'))],
      q=[('Rübezahl Alm', 'https://www.ruebezahlalm.at/')]),
]
WEITERE = [
 dict(id='priener-huette', name='Priener Hütte', hoehe='1.410 m', kopf='DAV Sektion Prien · Geigelstein (Chiemgau)', bild='huette-berg.jpg', tags='euw', auf=[('2026-12-24', '2027-01-08'), ('2027-02-08', '2027-02-12'), ('2027-03-22', '2027-04-02')],
      text='Im Naturschutzgebiet Geigelstein, ganzjährig bewirtschaftet.',
      f=[('Geöffnet', 'ganzjährig; von Mitte September bis Juni Mo/Di Ruhetag, außer in den bayerischen Schulferien'), ('Übernachtung', '74 Schlafplätze in Zimmern und Lagern, Hüttenschlafsack mitbringen'), ('Kontakt', tel('+498057428', '08057 428'))], q=[('DAV – Geöffnete Hütten im Winter 2026/27', 'https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a'), ('DAV Sektion Prien – Priener Hütte', 'https://www.alpenverein-prien.de/unsere-standorte/priener-huette')]),
 dict(id='hochrieshuette', name='Hochrieshütte', hoehe='1.569 m', kopf='DAV Sektion Rosenheim · Hochries (Chiemgau)', bild='huette-berg2.jpg', tags='euwb', zu=[('2026-11-06', '2026-12-27')],
      text='Auf dem Gipfel der Hochries, ganzjährig bewirtschaftet; Hochriesbahn von Ende März bis Anfang November.',
      f=[('Geöffnet', 'im Winter täglich ab 28. Dezember 2026, zunächst bis 14. Februar 2027'), ('Übernachtung', 'elf Mehrbettzimmer'), ('Kontakt', tel('+4980328210', '08032 8210'))], q=[('Hochrieshütte', 'https://www.hochrieshuette.de/'), ('DAV – Geöffnete Hütten im Winter 2026/27', 'https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a')]),
 dict(id='tutzinger-huette', name='Tutzinger Hütte', hoehe='1.327 m', kopf='DAV · Benediktenwand', bild='huette-alm.jpg', tags='eus',
      text='Moderner Neubau von 2000 unter der Benediktenwand-Nordwand, Steinböcke in den Felsen darüber.',
      f=[('Geöffnet', 'Ende April bis Ende Oktober. Im Winter 2026/27 geschlossen, wieder ab Ende April 2027'), ('Zustieg', 'ca. 2:30 h ab Benediktbeuern (Gschwend)')],
      q=[('Tutzinger Hütte', 'https://tutzinger-huette.de/')]),
]
SEKTIONEN = [('firstalm', '⭐ Obere Firstalm', FIRSTALM), ('spitzingsee', '🏔️ Spitzingsee & Valepp', SPITZING), ('schliersee', '🌊 Schliersee & Hausham', SCHLIERSEE),
             ('bayrischzell', '⛰️ Wendelstein & Sudelfeld', BAYRISCHZELL), ('tegernsee', '🏞️ Tegernsee & Kreuth', TEGERNSEE), ('lenggries', '🌲 Lenggries & Isarwinkel', LENGGRIES),
             ('tirol', '🇦🇹 Grenzgänger Tirol', TIROL), ('weitere', '🧭 Weiter weg', WEITERE)]
INTRO = {'firstalm': 'Die Alm über dem Spitzingsee – und die Schirmbar am Pistenende, die dazugehört.',
         'spitzingsee': 'Alles, was rund um den Spitzingsee und hinunter in die Valepp einkehren lässt.',
         'schliersee': 'Almen und Berggasthäuser zwischen Schliersee, Hausham und dem Brecherspitz.',
         'bayrischzell': 'Rund um Wendelstein und Sudelfeld.',
         'tegernsee': 'Von der Neureuth über die Sutten bis zu den Kreuther Almen.',
         'lenggries': 'Über Lenggries und am Brauneck.',
         'tirol': 'Knapp hinter der Grenze: über Valepp und Blauberge oder mit der Rofanseilbahn erreichbar.',
         'weitere': 'Beliebte Ziele außerhalb des Mangfallgebirges.'}
ALLE = [h for _, _, l in SEKTIONEN for h in l]
# Hütten mit Rodelbahn (abgeglichen mit content/winter/rodeln-familie.html; Untere Firstalm bewusst nicht)
RODEL = {'obere-firstalm', 'rotwandhaus', 'bodenschneidhaus', 'schliersbergalm', 'almbad-huberspitz', 'kesselalm', 'neureuth', 'riederstein',
         'aueralm', 'hirschberghaus', 'altes-wallberghaus', 'buchsteinhuette', 'kala-alm'}
for h in ALLE:
    if h['id'] in RODEL and 'r' not in h['tags']:
        h['tags'] += 'r'

# ---------------- Seite ----------------
b = ['<main id="main"><article class="container" style="max-width:1100px;margin:0 auto;padding:24px 16px 48px;">',
     '<nav aria-label="Breadcrumb" style="font-size:.9rem;margin-bottom:12px;"><a href="/">Home</a> › <span aria-current="page">Hüttenführer</span></nav>',
     f'<header style="margin-bottom:14px;"><h1 style="color:#14532d;margin:0 0 8px;">🏠 Hüttenführer Spitzingsee, Schliersee &amp; Tegernsee</h1>'
     f'<p style="font-size:1.08rem;color:#1f2933;margin:0;">{len(ALLE)} Hütten, Almen und Berggasthöfe – vom Spitzingsee über Schliersee, Wendelstein und Tegernsee bis zu den Grenzgängern in Tirol. Mit Höhe, Übernachtung, Öffnungszeiten und Zustieg, jede Angabe mit Quelle. Öffnungszeiten ändern sich: vor der Tour bei der Hütte prüfen.</p></header>',
     '<img src="/images/huetten-hero.jpg" alt="Berghütte in den Bayerischen Voralpen" style="width:100%;max-height:300px;object-fit:cover;border-radius:12px;display:block;margin:10px 0 14px;">',
     '<nav class="kat-nav" aria-label="Regionen" style="background:#e8f5e9;border:1px solid #2e7d32;border-radius:10px;padding:10px;margin:12px 0 10px;display:flex;flex-wrap:wrap;gap:8px;z-index:50;">'
     + ''.join(f'<a href="#{i}" style="background:#14532d;color:#fff;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:.84rem;font-weight:700;">{t}</a>' for i, t, _ in SEKTIONEN)
     + '<a href="#tipps" style="background:#14532d;color:#fff;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:.84rem;font-weight:700;">🎒 Hütten-Tipps</a></nav>',
     '<div id="hfilter" style="display:flex;flex-wrap:wrap;gap:6px;margin:0 0 6px;align-items:center;"><span style="font-size:.85rem;color:#4b5563;margin-right:4px;">Filter:</span>'
     + ''.join(f'<button type="button" data-f="{k}" style="border:1px solid #2e7d32;background:#fff;color:#14532d;border-radius:16px;padding:4px 10px;font-size:.82rem;cursor:pointer;">{v}</button>' for k, v in [('', 'Alle')] + [(k, TAGTXT[k]) for k in 'euwbr'])
     + '</div><p id="hcount" style="font-size:.8rem;color:#4b5563;margin:0 0 6px;"></p>']
for i, t, l in SEKTIONEN:
    b.append(f'<section class="hsek">{H2(i, t)}{P(INTRO[i])}{GRID}{"".join(karte(h) for h in l)}</div></section>')

b.append(H2('tipps', '🎒 Hütten-Tipps') + '<ul style="line-height:1.7;color:#1f2933;">'
         '<li><strong>Reservieren:</strong> Übernachtungen vorab buchen – viele Alpenvereinshütten über das Online-Reservierungssystem der AV-Hütten; kurzfristig hilft das „Last-Minute-Hüttenbett“ des DAV.</li>'
         '<li><strong>Mitglieder:</strong> Alpenvereinsmitglieder zahlen ermäßigte Übernachtung und haben Anspruch auf ein preiswertes Bergsteigeressen.</li>'
         '<li><strong>Hüttenschlafsack</strong> ist auf DAV-Hütten Pflicht, Hüttenruhe meist 22 oder 23 Uhr.</li>'
         '<li><strong>Bargeld</strong> mitnehmen – auf manchen Hütten ist keine Kartenzahlung möglich.</li>'
         '<li><strong>Rodeln:</strong> die Hütten mit Rodelbahn – allen voran die Obere Firstalm – im <a href="/content/winter/rodeln-familie.html">Rodel-Überblick</a>.</li>'
         '<li><strong>Touren zu den Hütten</strong> ab der Oberen Firstalm, mit BRouter nachgerechnet: <a href="/content/wandern/index.html">Wandern</a> · <a href="/content/mtb/index.html">MTB</a> · <a href="/content/winter/index.html">Winter</a> · <a href="/content/skigebiete/index.html">Skigebiete</a></li></ul>'
         '<aside style="border:1px solid #e5e7eb;border-radius:10px;padding:12px 16px;font-size:.95rem;color:#1f2933;margin-top:16px;"><span style="font-size:.75rem;text-transform:uppercase;color:#6b7280;">Anzeige</span><br>'
         '<a href="https://www.amazon.de/s?k=H%C3%BCttenschlafsack&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Hüttenschlafsäcke</a> · '
         '<a href="https://www.amazon.de/s?k=Stirnlampe&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Stirnlampen</a> bei Amazon</aside>')
b.append(H2('quellen', '📚 Quellen') + P('Die Quellen stehen bei jeder Hütte unter „Details &amp; Quellen“. Übergreifend genutzt: '
         f'<a href="{MU}spitzingsee" target="_blank" rel="noopener">muenchen.de Spitzingsee</a>, <a href="{MU}tegernsee" target="_blank" rel="noopener">Tegernsee</a>, '
         f'<a href="{MU}berghuetten-am-wendelstein" target="_blank" rel="noopener">Wendelstein</a>; <a href="{TS}" target="_blank" rel="noopener">Alpenregion Tegernsee Schliersee</a>; <a href="{TT}gastronomie" target="_blank" rel="noopener">Tegernseer Tal Tourismus</a>; '
         'Alpenverein München &amp; Oberland; '
         '<a href="https://www.alpenverein.de/artikel/oeffnungstermine-der-dav-huetten-im-sommer-2026_eb1fadf9-64a1-4733-89be-d70d47caa33b" target="_blank" rel="noopener">DAV-Öffnungstermine 2026</a>. '
         'Obere Firstalm und Lyra Alm: Angaben der Hütte. Fotos: eigene Aufnahmen oder freie Bilder von Wikimedia Commons (Urheber im Bildnachweis). Fotos ohne Hinweis zeigen die jeweilige Hütte; „Symbolbild“ heißt: Foto aus der Gegend, nicht von dieser Hütte.')
         + '<p style="font-size:.82rem;color:#4b5563;">Stand: 27. Dezember 2026. Alle Angaben ohne Gewähr.</p></article></main>')

JS = '''<script>
(function(){var bt=document.querySelectorAll('#hfilter button'),k=document.querySelectorAll('.hk'),c=document.getElementById('hcount');
function f(t){var n=0;k.forEach(function(e){var ok=!t||(' '+e.dataset.tags.split('').join(' ')+' ').indexOf(' '+t+' ')>-1;e.style.display=ok?'':'none';if(ok)n++;});
document.querySelectorAll('.hsek').forEach(function(s){var v=[].some.call(s.querySelectorAll('.hk'),function(e){return e.style.display!=='none'});s.style.display=v?'':'none';});
bt.forEach(function(b){var a=b.dataset.f===t;b.style.background=a?'#14532d':'#fff';b.style.color=a?'#fff':'#14532d';});c.textContent=n+' Hütten angezeigt';}
bt.forEach(function(b){b.addEventListener('click',function(){f(b.dataset.f);});});f('');})();
</script>
'''
s = open(F, encoding='utf-8').read()
a = s.find('<main'); z = s.find('</main>') + 7
head, tail = s[:a], s[z:]
DESC = f'Hüttenführer Spitzingsee, Schliersee, Tegernsee & Tirol: {len(ALLE)} Hütten und Almen mit Höhe, Übernachtung, Öffnungszeiten und Zustieg – jede Angabe mit Quelle. Mit Obere Firstalm und Lyra Alm.'
head = re.sub(r'<title>.*?</title>', '<title>Hüttenführer Spitzingsee, Schliersee &amp; Tegernsee – Hütten &amp; Almen mit Quellen | alpenexperte.de</title>', head, count=1, flags=re.S)
for prop in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    head = re.sub(r'(<meta ' + prop + r'\s+content=")[^"]*(")', lambda m: m.group(1) + html.escape(DESC) + m.group(2), head)
for pat in [r'<!-- URWAHN-AFFILIATE -->.*?<!-- /URWAHN-AFFILIATE -->\s*', r'<!-- DS24-AFFILIATE -->.*?<!-- /DS24-AFFILIATE -->\s*',
            r'<aside class="urwahn-affiliate".*?</aside>\s*', r'<aside class="ds24-affiliate".*?</aside>\s*', r'<section class="quellen-section".*?</section>\s*']:
    tail = re.sub(pat, '', tail, flags=re.S)
i = tail.find('<footer')
if re.search(r'amazon|awin|urwahn|lucky|digistore', tail[:i], re.I): tail = tail[:0] + tail[i:]
tail = re.sub(r"<script>\s*\(function\(\)\{var bt=document\.querySelectorAll\('#hfilter button'\).*?</script>\s*", '', tail, flags=re.S)
tail = tail.replace('</body>', JS + '</body>', 1)
open(F, 'w', encoding='utf-8').write(head + '\n'.join(b) + tail)
print('ok', len(ALLE))

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
