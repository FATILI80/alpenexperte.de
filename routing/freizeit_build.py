#!/usr/bin/env python3
"""Freizeit & Ausflüge rund um Schliersee, Spitzingsee und Tegernsee (content/freizeit/).
Nur belegte Angaben; Preise bewusst weggelassen (ändern sich jährlich) – dafür Link zum Betreiber."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, FIG

q = Q('Stand: 3. Dezember 2026. Öffnungszeiten und Preise ändern sich – vor dem Besuch beim Betreiber prüfen.')

SCHIFF_W = ('Bayerische Seenschifffahrt – Fahrplan Tegernsee Winter 2026/27 (PDF)', 'https://www.seenschifffahrt.de/fileadmin/user_upload/Fahrplaene/TS/TS_timetable_winter_2026-27.pdf')
SCHIFF_P = ('Bayerische Seenschifffahrt – Prospekt', 'https://www.seenschifffahrt.de/de/header/prospekt')
MUC_S = ('muenchen.de – Bayerische Seenschifffahrt', 'https://www.muenchen.de/freizeit/seenschifffahrt')
SCHL_SEE = ('Bayerische Schlösserverwaltung – Schliersee', 'https://www.schloss.bayern.de/englisch/lakes/objects/schliers.htm')
WARMBAD = ('servus-tegernsee – Badestellen am Tegernsee', 'https://servus-tegernsee.de/?p=1439')
WARMBAD2 = ('Tegernseer Tal Tourismus – See- und Warmbad Rottach-Egern', 'https://tegernsee.com/en/a-lake-and-warm-bath-in-rottach-egern')
KREUTH = ('Tegernseer Tal Tourismus – Warmfreibad Kreuth, Öffnungszeiten', 'https://www.tegernsee.com/pois/warmfreibad-kreuth')
KREUTH2 = ('Tegernseer Tal Tourismus – Warmfreibad Kreuth', 'https://tegernsee.com/en/a-warm-outdoor-pool-kreuth')
WALL = ('Wallbergbahn (über Urban Sports Club)', 'https://urbansportsclub.com/de/venues/wallbergbahn-1')
PARA = ('Tegernseer Tal Tourismus – Startplatz am Wallberg-Kircherl', 'https://www.tegernsee.com/pois/startplatz-fuer-drachen-und-gleitschirmflieger')
PARA_TT = ('Tegernseer Tal Tourismus – Paragliding: Tandemflüge, Startplatz, Landeplatz', 'https://www.tegernsee.com/aktiv/sonstiges/paragliding')
KLW = ('Tegernseer Tal Tourismus – Kletterwald Tegernsee', 'https://tegernsee.com/en/a-tegernsee-climbing-forest')
BTP = ('muenchen.de – BergTierPark Blindham', 'https://www.muenchen.de/freizeit/ausflugsziele/bergtierpark-blindham')
BTP2 = ('muenchen.de – BergTierPark Blindham: Tiere & Grillen', 'https://www.muenchen.de/freizeit/bergtierpark-blindham')
BTP3 = ('in-muenchen.de – BergTierPark Blindham', 'https://www.in-muenchen.de/orte/bergtierpark-blindham.html')
FISCH = ('Wikipedia – Fischbachau Priory', 'https://en.wikipedia.org/wiki/Fischbachau_Priory')
GSOTT = ('Tegernseer Tal Tourismus – Museen', 'https://www.tegernsee.com/kultur-tradition/museen')
GSOTT2 = ('Tegernseer Tal Tourismus – Museum im Gsotthaber Hof', 'https://www.tegernsee.com/en/a-museum-in-the-gsotthaber-hof')
GSOTT3 = ('museen-in-bayern.de – Museum im Gsotthaber Hof', 'https://museen-in-bayern.de/en/museums/museum-details/museum-im-gsotthaber-hof')
GOLF1 = ('ADAC Maps – Tegernseer Golf-Club Bad Wiessee', 'https://maps.adac.de/poi/tegernseer-golf-club-bad-wiessee-bad-wiessee')
GOLF2 = ('1golf.eu – Margarethenhof Golfclub am Tegernsee', 'https://www.1golf.eu/club/der-margarethenhof-golf-hotel-am-tegernsee')
GOLF3 = ('Althoff Seehotel Überfahrt – Golfplätze am Tegernsee', 'https://www.althoffcollection.com/en/althoff-seehotel-ueberfahrt/the-hotel/golf-holidays-at-lake-tegernsee')
JOS = ('tourentipp.com – Josefstaler Wasserfälle (PDF)', 'https://www.tourentipp.com/portal/touren/1830/pdf/get')
SOIN = ('Bayerische Schlösserverwaltung – Soinsee', 'https://schloesser.bayern.de/englisch/lakes/objects/soinsee.htm')
ADAC_W = ('ADAC Südbayern – Winterliche Ausflugstipps', 'https://www.adac.de/der-adac/regionalclubs/suedbayern/news/ausflugstipps-weihnachtsferien-bayern-2025/')


def KARTEN(liste):
    """liste: (titel, wetter, ort, text). wetter: 'sonne' | 'regen' | 'beides'"""
    W = {'sonne': ('☀️ Schönwetter', '#fef3c7', '#92400e'), 'regen': ('🌧️ auch bei Regen', '#dbeafe', '#1e3a8a'),
         'beides': ('☀️🌧️ bei jedem Wetter', '#dcfce7', '#14532d')}
    out = []
    for titel, wetter, ort, text in liste:
        lab, bg, fg = W[wetter]
        out.append(f'<div data-wetter="{wetter}" class="fz-karte" style="background:#fff;border:1px solid #d1e7d6;border-left:5px solid #2e7d32;border-radius:10px;padding:12px 14px;line-height:1.55;">'
                   f'<div style="display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:4px;"><b style="font-size:1.03rem;color:#14532d;">{titel}</b>'
                   f'<span style="background:{bg};color:{fg};font-size:.74rem;font-weight:700;padding:2px 8px;border-radius:999px;">{lab}</span></div>'
                   f'<div style="font-size:.82rem;color:#4b5563;margin-bottom:5px;">📍 {ort}</div>'
                   f'<div style="font-size:.93rem;color:#1f2933;">{text}</div></div>')
    return '<div class="fz-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:12px;margin:8px 0 16px;">' + ''.join(out) + '</div>'


FILTER = ('<div id="fz-filter" style="display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 4px;" role="group" aria-label="Nach Wetter filtern">'
          + ''.join(f'<button type="button" data-f="{k}" style="cursor:pointer;border:1px solid #2e7d32;background:{"#14532d" if k == "alle" else "#fff"};color:{"#fff" if k == "alle" else "#14532d"};'
                    f'font-weight:700;padding:7px 14px;border-radius:999px;font-size:.9rem;">{t}</button>'
                    for k, t in [('alle', 'Alle'), ('sonne', '☀️ Schönwetter'), ('regen', '🌧️ Regenwetter')])
          + '</div><p id="fz-status" aria-live="polite" style="margin:4px 0 10px;font-size:.9rem;color:#14532d;font-weight:700;min-height:1.2em;"></p><script>(function(){var f=document.getElementById("fz-filter");if(!f)return;f.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var k=b.getAttribute("data-f");'
          'f.querySelectorAll("button").forEach(function(x){var on=x===b;x.style.background=on?"#14532d":"#fff";x.style.color=on?"#fff":"#14532d";});'
          'document.querySelectorAll(".fz-karte").forEach(function(c){var w=c.getAttribute("data-wetter");c.style.display=(k==="alle"||w==="beides"||w===k)?"":"none";});document.querySelectorAll(".fz-grid").forEach(function(g){var v=[].some.call(g.children,function(c){return c.style.display!=="none";});var h=g.previousElementSibling;g.style.display=v?"":"none";if(h&&h.tagName==="H2")h.style.display=v?"":"none";});var n=[].filter.call(document.querySelectorAll(".fz-karte"),function(c){return c.style.display!=="none";}).length;var st=document.getElementById("fz-status");if(st)st.textContent=k==="alle"?"":(k==="sonne"?"☀️ ":"🌧️ ")+n+" Ziele passen – die Liste unten ist gefiltert.";if(k!=="alle"){var g=[].filter.call(document.querySelectorAll(".fz-grid"),function(x){return x.style.display!=="none";})[0];var hh=g&&g.previousElementSibling;if(hh&&hh.scrollIntoView)hh.scrollIntoView({behavior:"smooth",block:"start"});}});})();</script>')

b = []
b.append(BOX('Hier steht, was es rund um Schliersee, Spitzingsee und Tegernsee außer Wandern und Radeln gibt – mit Adresse, Wetter-Hinweis und Quelle. '
             'Mit den Knöpfen unten blendest du nur die Ziele für Sonne oder Regen ein. Badestellen und Wasserqualität stehen auf <a href="/content/limnologie/index.html">Seen &amp; Baden</a>, '
             'Ziele für Kleine auf <a href="/content/familie/index.html">Mit Kindern</a>, Museen und Destillerien auf <a href="/content/schlechtwetter/index.html">Schlechtwetter-Tipps</a>.'))
b.append(FILTER)

b.append(H2('wasser', '🚢 Auf und am Wasser'))
b.append(KARTEN([
    ('Schifffahrt Tegernsee', 'beides', 'Anlegestellen in Gmund, Bad Wiessee, Tegernsee und Rottach-Egern',
     'Fünf Schiffe' + q(*MUC_S) + ', die Tradition reicht bis 1894 zurück' + q(*SCHIFF_P) + '. Gefahren wird ganzjährig, außer wenn der See zugefroren ist und am 24. Dezember' + q(*SCHIFF_W)
     + ' – im Winter mit eigenem Fahrplan. Eine Rundfahrt ist bei Regen die bequemste Art, den See zu sehen.'),
    ('Schliersee-Schifffahrt &amp; Insel Wörth', 'sonne', 'Schliersee, Seepromenade',
     'Rundfahrten auf dem Schliersee. An der kleinen Insel Wörth hält das Schiff nur, wenn sie für Tagesgäste offen ist, das steht dann am Steg der Vitalwelt' + q('Schliersee Schifffahrt – Häufige Fragen', 'https://www.schlierseeschifffahrt.de/häufige-fragen') + '. Laut Tourist-Info wird sie derzeit nicht angefahren' + q('Alpenregion Tegernsee Schliersee – Insel Wörth', 'https://www.tegernsee-schliersee.de/a-insel-im-see') + '. Sie gehört seit 1971 dem Freistaat Bayern' + q(*SCHL_SEE) + '. Auskunft: 08026 922786' + q('Schliersee Schifffahrt – Häufige Fragen', 'https://www.schlierseeschifffahrt.de/häufige-fragen') + '.'),
    ('See- und Warmbad Rottach-Egern', 'sonne', 'Nördliche Hauptstraße 35, Rottach-Egern',
     'Bad direkt am Tegernsee-Ufer mit Sandstrand und Wassertemperaturen bis 33 °C' + q(*WARMBAD2) + ', laut Servus Tegernsee ein besonders kinderfreundliches Freibad mit Wiese, Kiosk und Duschen' + q(*WARMBAD) + '.'),
    ('Warmfreibad Kreuth', 'sonne', 'Nördliche Hauptstraße 3, Kreuth',
     'Von Mitte Mai bis Mitte September geöffnet – aber nur bei schönem Wetter: Bei Regen oder unter 20 Grad bleibt es zu' + q(*KREUTH) + '. Mai bis August 9–19 Uhr, im September bis 18 Uhr.'),
]))

b.append(H2('natur', '🌊 Wasserfälle &amp; Bergseen'))
b.append(KARTEN([
    ('Josefsthaler Wasserfälle', 'sonne', 'Ende der Josefstaler Straße, Neuhaus',
     'Kurze Runde, 3,5 km und rund 150 Hm, etwa 1:30 h – vorbei an Kaskaden und Gumpen, an heißen Tagen schattig und gut für Kinder, aber nicht für den Kinderwagen' + q(*JOS)
     + '. Unterwegs keine Einkehr. An der Josefstaler Straße gibt es kaum legale Parkplätze; besser der Wanderparkplatz an der Abzweigung zum Spitzingsee oder mit der Bahn bis Fischhausen-Neuhaus' + q(*JOS) + '.'),
    ('Soinsee', 'sonne', 'östlich der Rotwand, nur zu Fuß',
     'Kleiner Bergsee in einem vom Gletscher geformten Becken, rund 5 Hektar groß und etwa 12 m tief; er ist sechs bis acht Monate im Jahr zugefroren' + q(*SOIN)
     + '. Keine Straße, keine Bahn – Zustieg vom Spitzingsee oder von Bayrischzell' + q(*SOIN) + '. Touren zur Rotwand: <a href="/content/wandern/index.html">Wandern</a>.'),
]))

b.append(H2('action', '🪂 Bergbahnen &amp; Action'))
b.append(KARTEN([
    ('Gleitschirm-Tandemflug vom Wallberg', 'sonne', 'Talstation Wallbergbahn, Rottach-Egern',
     'Der Wallberg gilt wegen seiner Thermik als Eldorado für Gleitschirm- und Drachenflieger' + q(*WALL) + '. Gestartet wird oben am Wallberg-Kircherl, gelandet auf der Wiese nördlich der Talstation' + q(*PARA)
     + '; ob geflogen wird, entscheidet das Wetter am Tag. Anbieter listet die Tourist-Info' + q(*PARA_TT) + '.'),
    ('Kletterwald Tegernsee', 'beides', 'Oedberg, Angerlweber 3, Gmund',
     'Hochseilgarten mit sechs Parcours' + q(*KLW) + '. Kinder klettern ab 5 bzw. 8 Jahren mit erwachsener Begleitung, die genauen Altersregeln stehen beim Betreiber' + q(*KLW)
     + '. Der Betrieb wird nur bei Gewitter, Sturm oder Hagel eingestellt' + q(*KLW) + '.'),
    ('Schliersbergalm &amp; Sommerrodelbahn', 'sonne', 'Schliersee, Bergbahn ab Dekan-Maier-Weg',
     'Seilbahn, Sommerrodelbahn, Spielplatz und Minigolf über dem Schliersee – alles Weitere auf <a href="/content/familie/index.html#ausflugsziele">Mit Kindern</a>.'),
    ('Bergbahnen am Spitzingsee', 'sonne', 'Taubensteinbahn &amp; Stümpflingbahn, Spitzingsee',
     'Im Sommer bequem nach oben zum Wandern, im Winter ins Skigebiet: <a href="/content/skigebiete/index.html">Skigebiet Spitzingsee</a>. Klettersteige und Grate: <a href="/content/klettern/index.html">Klettern</a>.'),
]))

b.append(H2('tiere', '🦌 Tiere'))
b.append(KARTEN([
    ('BergTierPark Blindham', 'beides', 'Blindham 3, Aying (Richtung München)',
     'Offen an jedem Tag im Jahr, Feiertage eingeschlossen' + q(*BTP) + '. Mufflons, Damwild, Rotwild und Wildschweine in großen Gehegen, dazu Grillstellen' + q(*BTP2)
     + '. Ein 2,2 km langer Rundweg führt durch den Wald, für Regentage gibt es den Indoorspielplatz „Spielstadl“' + q(*BTP3) + '.'),
    ('Wildtiere vor der Haustür', 'sonne', 'rund um den Spitzingsee',
     'Gams, Rothirsch, Murmeltier und Bergvögel – was hier lebt und wie man sie nicht stört: <a href="/content/fauna/index.html">Tiere am Spitzing</a>.'),
]))

b.append(H2('kultur', '⛪ Kirchen &amp; Museen'))
b.append(KARTEN([
    ('Klosterkirche St. Martin', 'regen', 'Fischbachau',
     'Gegründet 1087 als Priorat der Abtei Hirsau; nach der Säkularisation 1803 blieb nur die Kirche erhalten' + q(*FISCH)
     + '. Gleich daneben: das <a href="/restaurants.html">Klosterstüberl Fischbachau</a>.'),
    ('Museum im Gsotthaber Hof', 'regen', 'Feldstraße 16, Rottach-Egern',
     'Kutschen, Wagen, Schlitten und bäuerliches Brauchtum' + q(*GSOTT) + q(*GSOTT3) + '. Der Hof war bis 1803 ein Lehen des Klosters Tegernsee, 1960 kaufte ihn die Gemeinde' + q(*GSOTT2) + '.'),
    ('Weitere Museen', 'regen', 'Schliersee, Tegernsee, Hausham',
     'Markus Wasmeier Freilichtmuseum, Heimatmuseum Schliersee, Museum Tegernseer Tal, Bergbaumuseum Hausham, dazu SLYRS und Lantenhammer: <a href="/content/schlechtwetter/index.html">Schlechtwetter-Tipps</a>.'),
]))

b.append(H2('golf', '⛳ Golf'))
b.append(KARTEN([
    ('Tegernseer Golf-Club Bad Wiessee', 'sonne', 'Rohbognerhof, Bad Wiessee',
     '18-Loch-Platz oberhalb des Tegernsees mit altem Baumbestand und Alpenblick' + q(*GOLF1) + '.'),
    ('Margarethenhof Golfclub', 'sonne', 'Gut Steinberg, Marienstein/Waakirchen',
     '18 Loch, weitgehend naturbelassen; mit 950 m einer der höchstgelegenen Abschläge Deutschlands' + q(*GOLF2) + '.'),
    ('Für Einsteiger', 'sonne', 'Tegernseer Tal',
     'Ohne Platzreife: der 6-Loch-Kurzplatz BIRDIE Golf Tegernsee und das Golf-Center Wiesseegolf in Bad Wiessee' + q(*GOLF3) + '.'),
]))

b.append(H2('winter', '❄️ Im Winter'))
b.append(KARTEN([
    ('Eislaufen &amp; Eisstockschießen', 'sonne', 'Spitzingsee',
     'Der Spitzingsee friert schnell zu und wird dann zum Eislaufen, Eishockeyspielen und Eisstockschießen genutzt' + q(*ADAC_W)
     + '. Ob das Eis trägt, prüft niemand für dich – bitte vorher <a href="/content/sicherheit/index.html#spitzing">Sicherheit am Spitzing</a> lesen.'),
    ('Rodeln', 'sonne', 'Obere Firstalm und über 30 Bahnen in der Region',
     '<a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn Obere Firstalm</a> · <a href="/content/winter/rodeln-familie.html">Alle Rodelbahnen</a>'),
    ('Ski, Langlauf, Schneeschuh', 'sonne', 'Spitzingsee',
     '<a href="/content/skigebiete/index.html">Skigebiet</a> · <a href="/content/winter/langlauf/index.html">Langlauf</a> · <a href="/content/winter/schneeschuh/index.html">Schneeschuh</a> · <a href="/content/winter/skitouren/index.html">Skitouren</a>'),
]))

b.append(q.liste())

seite('content/freizeit/index.html', 'Freizeit & Ausflugsziele am Schliersee, Spitzingsee & Tegernsee',
      '🎡 Freizeit &amp; Ausflüge rund um Schliersee, Spitzingsee &amp; Tegernsee',
      'Schifffahrt, Warmbäder, Tandemflug vom Wallberg, Kletterwald, Tierpark, Museen, Golf und Winterspaß – jeweils mit Adresse, Schön- oder Schlechtwetter-Hinweis und Quelle.',
      FIG('Schliersee.jpg', 'Blick über den Schliersee', 'Der Schliersee – Ausgangspunkt für viele Ausflüge.'),
      [('wasser', '🚢 Wasser'), ('natur', '🌊 Natur'), ('action', '🪂 Action'), ('tiere', '🦌 Tiere'), ('kultur', '⛪ Kultur'), ('golf', '⛳ Golf'), ('winter', '❄️ Winter'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Ausflugsziele am Schliersee, Spitzingsee und Tegernsee: Schifffahrt, See- und Warmbad Rottach-Egern, Warmfreibad Kreuth, Tandemflug Wallberg, Kletterwald Tegernsee, BergTierPark Blindham, Museen, Golf.',
      'Freizeit & Ausflüge',
      '→ <a href="/content/familie/index.html">Mit Kindern</a> · <a href="/content/schlechtwetter/index.html">Schlechtwetter-Tipps</a> · <a href="/content/limnologie/index.html">Seen &amp; Baden</a>')
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
