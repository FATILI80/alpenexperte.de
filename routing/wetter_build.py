#!/usr/bin/env python3
"""Baut wetter-webcams.html: Live-Wetter (DWD ICON über /api/wetter, CC BY 4.0) für Obere Firstalm, Rotwand und Schliersee,
verifizierte Webcams, Lawinenlage und offizielle Wetterdienste. Kopf/Fuß von restaurants.html."""
import re, html
SRC, F = 'restaurants.html', 'wetter-webcams.html'
E = lambda t: html.escape(t, quote=False)
# Jede Rubrik hat eine eigene Farbe (23.12.2026), damit man die Bereiche auseinanderhält
FARBE = {'niederschlag': '#1d4ed8', 'jetzt': '#b91c1c', 'gemessen': '#0f766e', 'live': '#1d4ed8', 'neuschnee': '#0369a1', 'spanne': '#0369a1', 'schnee': '#0369a1', 'webcams': '#7c3aed',
         'langzeit': '#475569', 'dienste': '#c2410c', 'tipps': '#15803d', 'foehn': '#b45309'}
H2 = lambda i, t: (f'<h2 id="{i}" style="color:#fff;background:{FARBE.get(i, "#14532d")};margin:38px 0 10px;padding:10px 14px;border-radius:12px;'
                   f'font-size:1.25rem;line-height:1.3;scroll-margin-top:140px;">{t}</h2>')
MINI = {'Obere Firstalm – Blick zur Brecherspitz': 'obere-firstalm-schnee-nov-2026.webp', 'Obere Firstalm – Terrasse': 'obere-firstalm-terrasse-400.webp',
        'Untere Firstalm – Nordhanglift': 'untere-firstalm.webp', 'Schliersee – Café Milchhäusl': 'cafe-milchhaeusl-schliersee-400.webp',
        'Mondscheinrodeln Obere Firstalm': 'obere-firstalm-400.webp'}
def faerben(karten, c, sym):
    aus = []
    for k in karten:
        k = (k.replace('background:#fff;border:1px solid #2e7d32;border-radius:12px', f'background:{c}0f;border:1px solid {c}66;border-left:7px solid {c};border-radius:12px')
              .replace('background:#fff;border:2px solid #c2410c;border-radius:12px', f'background:{c}0f;border:2px solid {c};border-left:7px solid {c};border-radius:12px')
              .replace('color:#1d4ed8;font-weight:700;">', f'color:{c};font-weight:800;text-transform:uppercase;letter-spacing:.03em;">', 1))
        titel = html.unescape(re.search(r'<h3[^>]*>(.*?)</h3>', k).group(1))
        bild = MINI.get(titel)
        mini = (f'<img src="/images/{bild}" alt="" loading="lazy" style="width:64px;height:64px;object-fit:cover;border-radius:10px;flex:none;">' if bild else
                f'<div aria-hidden="true" style="width:64px;height:64px;border-radius:10px;flex:none;background:{c};display:flex;align-items:center;justify-content:center;font-size:1.9rem;">{sym}</div>')
        i = k.index('>') + 1
        k = k[:i] + '<div style="display:flex;gap:12px;align-items:flex-start;">' + mini + '<div style="min-width:0;">' + k[i:-len('</div>')] + '</div></div></div>'
        aus.append(k)
    return aus
P = lambda t: f'<p style="color:#1f2933;line-height:1.6;">{t}</p>'
GRID = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;">'
def box(titel, kopf, text, url, link='Webcam öffnen →', top=False):
    return (f'<div style="background:#fff;border:{"2px solid #c2410c" if top else "1px solid #2e7d32"};border-radius:12px;padding:12px 14px;">'
            f'<div style="font-size:.78rem;color:#1d4ed8;font-weight:700;">{E(kopf)}</div><h3 style="margin:3px 0 6px;color:#14532d;font-size:1rem;">{E(titel)}</h3>'
            f'<p style="margin:0 0 8px;font-size:.88rem;color:#0f2942;line-height:1.45;">{text}</p>'
            f'<a href="{url}" target="_blank" rel="noopener" style="font-weight:700;color:#c2410c;font-size:.88rem;">{link}</a></div>')

PUNKTE = [('firstalm', 'Obere Firstalm', 47.6701, 11.8540, 1375), ('rotwand', 'Rotwand (Gipfelbereich)', 47.6497, 11.9283, 1884), ('schliersee', 'Schliersee (Ort)', 47.7360, 11.8600, 784)]
CAMS = [
 box('Obere Firstalm – Blick zur Brecherspitz', '⭐ 1.375 m · Berggasthof', 'Live-Bild mit Archiv: Rodelbahn, Brecherspitz und das Wetter direkt an der Alm.', 'https://www.skiresort.info/ski-resort/spitzingsee-tegernsee/webcams/wcn59687', top=True),
 box('Obere Firstalm – Terrasse', '⭐ 1.375 m · Berggasthof', 'Blick von der Terrasse über das Skigebiet Richtung Spitzingsee.', 'https://www.skiresort.info/ski-resort/spitzingsee-tegernsee/webcams/wcn59688', top=True),
 box('Untere Firstalm – Nordhanglift', '1.317 m · Skigebiet', 'Blick von der Unteren Firstalm auf den Nordhang-Schlepplift und den Snowpark-Bereich.', 'https://www.snow-online.com/ski-resort/spitzingsee/webcam/spitzingsee--ski-lift-nordhang.htm'),
 box("Jagahütt'n am Stümpfling", '1.486 m · Bergstation Stümpflingbahn', 'An der Bergstation der Stümpflingbahn.', 'https://www.snow-online.com/ski-resort/spitzingsee/webcam/mountain-hut-jagahuettn-.htm'),
 box('Talstation Stümpflingbahn', '1.125 m · Spitzingsee', 'Blick von der Talstation – zeigt, wie viel Schnee unten liegt.', 'https://www.snow-online.com/webcam/base-station-stuempflingbahn.htm'),
 box('Alle Webcams im Skigebiet', 'Roßkopf 1.540 m · Sutten · Ostufer', 'Übersicht mit Roßkopf-Bergstation, Stümpfling- und Suttenabfahrt und dem Ostufer des Spitzingsees.', 'https://www.snow-online.com/webcams/ski-resort/spitzingsee.html', 'Übersicht öffnen →'),
 box('Bergstation Taubensteinbahn', '1.651 m', 'Blick von der Bergstation der Taubensteinbahn.', 'https://tourispo.de/webcam/bergstation-der-taubensteinbahn.htm'),
 box('Obere Maxlraineralm', '1.520 m · am Taubenstein', 'Hochfläche unter dem Taubenstein, Fernblick bis in die Zillertaler Alpen.', 'https://en.addicted-sports.com/webcam/spitzingsee/oberemaxlraineralm'),
 box('Schliersee – Café Milchhäusl', 'Seeufer Schliersee', 'Blick vom Südufer über den Schliersee.', 'https://www.windy.com/webcams/1599573286'),
]
SCHNEE = [
 box('Messstation Spitzingsee', 'Gewässerkundlicher Dienst Bayern · ca. 1.100 m', 'Amtlich gemessene Schneehöhe und Wasseräquivalent am Spitzingsee – laut Landesamt für Umwelt die Referenzstation für die tiefen Lagen der bayerischen Alpen.', 'https://www.gkd.bayern.de/de/meteo/schnee/isar/spitzingsee-freiland-1-42712000/jahreswerte', 'Messwerte öffnen →', top=True),
 box('Schneebericht Skigebiet Spitzingsee-Tegernsee', 'schneehoehen.de', 'Schneehöhe an Berg- und Talstation, Neuschnee, geöffnete Lifte und Pisten.', 'https://www.schneehoehen.de/skigebiete/schneebericht/spitzingsee-stuempfling-taubenstein', 'Schneebericht öffnen →'),
 box('Lifte & Pisten', 'Alpenbahnen Spitzingsee (Betreiber)', 'Betriebszeiten und welche Lifte laufen – direkt beim Betreiber des Skigebiets.', 'https://www.alpenbahnen-spitzingsee.de/', 'Zum Betreiber →'),
 box('Mondscheinrodeln Obere Firstalm', 'Obere Firstalm', 'Ob die Rodelbahn an der Oberen Firstalm offen und beleuchtet ist – aus erster Hand von der Alm.', 'https://mondscheinrodeln.de/', 'Zur Alm-Seite →'),
 box('Zustand der Rodelbahnen', 'rodelfuehrer.de', 'Zustandsmeldungen von Rodlern für die Naturrodelbahnen in Bayern und Tirol.', 'https://www.rodelfuehrer.de/', 'Meldungen ansehen →'),
]
DIENSTE = [
 box('Lawinenlagebericht Bayern', 'Lawinenwarndienst Bayern (LfU)', 'Täglicher Lagebericht im Winter, Region „Bayerische Voralpen Mitte“. Dazu Messdaten von rund 20 automatischen Stationen im 10-Minuten-Takt – eine davon am Spitzingsee (1.100 m). Telefonansage: +49 89 9214-1210.', 'https://www.lawinenwarndienst.bayern.de/', 'Lagebericht öffnen →', top=True),
 box('DAV-Bergwetter', 'Deutscher Alpenverein', 'Bergwetter für die Region „Bayerische Alpen Ost, Österreich Nord“ – mit Gipfelwind, Nullgradgrenze und Gewitterrisiko.', 'https://www.alpenverein.de/bergwetter', 'Bergwetter öffnen →'),
 box('Wetterwarnungen', 'Deutscher Wetterdienst', 'Amtliche Unwetter- und Gewitterwarnungen – auf dwd.de den Landkreis Miesbach wählen.', 'https://www.dwd.de/', 'Warnungen öffnen →'),
 box('Messstationen & Schneehöhen', 'bergfex', 'Aktuelle Temperaturen der Stationen Spitzingsee und Brecherspitze direkt neben der Firstalm-Webcam.', 'https://www.bergfex.com/sommer/schliersee-neuhaus-spitzingsee/webcams/c17608/', 'Stationen öffnen →'),
]

CAMS = faerben(CAMS, FARBE['webcams'], '📹'); SCHNEE = faerben(SCHNEE, FARBE['schnee'], '❄️'); DIENSTE = faerben(DIENSTE, FARBE['dienste'], '⚠️')
b = ['<main id="main"><article class="container" style="max-width:1100px;margin:0 auto;padding:24px 16px 48px;">',
     '<nav aria-label="Breadcrumb" style="font-size:.9rem;margin-bottom:12px;"><a href="/">Home</a> › <span aria-current="page">Wetter &amp; Webcams</span></nav>',
     '<header style="margin-bottom:14px;"><h1 style="color:#14532d;margin:0 0 8px;">⛅ Spitzingsee: Webcams, Wetter und Schnee</h1>'
     '<p style="font-size:1.08rem;color:#1f2933;margin:0;">Live-Wetter für die Obere Firstalm, die Rotwand und den Schliersee, die Webcams rund um Spitzingsee und Firstalm und die offiziellen Dienste für Bergwetter und Lawinen – alles auf einer Seite.</p></header>',
     H2('niederschlag', '🗺️ Regen und Schnee auf der Karte') + '<div id="nk-box" style="min-height:560px;"><noscript>Für die Karte wird JavaScript gebraucht.</noscript></div><script src="/js/niederschlag.js?v=20261231" defer></script>',
     '<section class="wx-kopf" style="background:#17352a;color:#fff;border-radius:10px;padding:18px 18px 16px;margin:28px 0 16px;">'
     '<h2 style="color:#fff;margin:0 0 8px;font-size:1.4rem;line-height:1.25;">75 Jahre Bergwetter an einem Ort</h2>'
     '<p style="color:#fff;margin:0 0 10px;line-height:1.55;">Regen seit 1951. Schnee seit 1961. Der Wendelstein-Gipfel seit 48 Jahren. Dazu jede Stunde frische Messwerte von Brecherspitz und Spitzingsee und eine Vorhersage direkt aus den Rohdaten des Deutschen Wetterdienstes.</p>'
     '<p style="color:#fff;margin:0 0 12px;line-height:1.55;">Alles aufgezeichnet, ausgewertet und für jeden offen. Und wenn die Vorhersage danebenliegt, steht das auch hier.</p>'
     '<p style="margin:0;line-height:1.9;"><a href="/content/klima/index.html" style="color:#fff;font-weight:700;text-decoration:underline;">Alle Messreihen</a><br><a href="/content/methodik/index.html#guete" style="color:#fff;font-weight:700;text-decoration:underline;">Wie gut die Vorhersage trifft</a></p></section>',
     '<nav class="kat-nav" style="background:#e8f5e9;border:1px solid #2e7d32;border-radius:10px;padding:10px;margin:12px 0 16px;display:flex;flex-wrap:wrap;gap:8px;z-index:50;">'
     + ''.join(f'<a href="#{i}" style="background:#14532d;color:#fff;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:.84rem;font-weight:700;">{t}</a>' for i, t in
               [('niederschlag', '🗺️ Regen und Schnee'), ('jetzt', '⏱️ Jetzt'), ('gemessen', '📡 Gemessen jetzt'), ('live', '🌡️ Live-Wetter'), ('neuschnee', '🌨️ Neuschnee 7 Tage'), ('spanne', '🎲 Spanne'), ('schnee', '❄️ Schneelage'), ('webcams', '📹 Webcams'), ('langzeit', '📊 Klima'), ('dienste', '⚠️ Lawine & Bergwetter'), ('tipps', '🧭 Wetter lesen'), ('foehn', '🌬️ Föhn')]) + '</nav>',
     H2('jetzt', '⏱️ Jetzt an der Alm – Radar und Warnungen') + '<div id="jetzt-box" style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:12px 14px;color:#1f2933;min-height:260px;">Lade Radar und Warnungen …</div><script src="/js/jetzt.js?v=20261223" defer></script>',
     '<a href="/content/satellit/index.html" style="display:block;background:#fff;border:2px solid #0c4a6e;border-radius:12px;padding:14px 16px;margin:18px 0 0;text-decoration:none;color:#1f2933;"><strong style="color:#0c4a6e;font-size:1.08rem;">🛰️ Satellit live: Wolken, Nebel, Blitze →</strong><br><span style="font-size:.92rem;">Das Meteosat-Bild der Alpen alle 10 Minuten. Liegt Nebel im Tal und oben scheint die Sonne? Ziehen Gewitter heran?</span></a>',
     H2('gemessen', '📡 Gemessen jetzt – Brecherspitz und Spitzingsee') + '<div id="ms-box" style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:12px 14px;"><div id="ms-out" style="font-size:.9rem;">Lade Messwerte …</div><div id="ms-tage" style="margin-top:14px;"></div></div>' + '<p style="font-size:.78rem;color:#4b5563;">Echte Messwerte des Lawinenwarndienstes Bayern: Station Brecherspitz (ca. 1.625 m, nahe dem Westgipfel) sowie Temperatur und Schneehöhe Spitzingsee Freiland (1.100 m), stündlich, ungeprüfte Rohdaten. Datenquelle: Bayerisches Landesamt für Umwelt, <a href="https://www.gkd.bayern.de/de/meteo/wind/bayern/brecherspitz-42711000/messwerte" target="_blank" rel="noopener">www.lfu.bayern.de / Gewässerkundlicher Dienst</a> (CC BY 4.0). Darunter folgen die Modellwerte.</p>',
     H2('live', '🌡️ Live-Wetter – Modellprognose') + '<div id="wx" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;">'
     + ''.join(f'<div class="wxk" data-lat="{la}" data-lon="{lo}" data-ele="{el}" style="background:#fff;border:{"2px solid #c2410c" if i == "firstalm" else "1px solid #2e7d32"};border-radius:12px;padding:12px 14px;">'
               f'<div style="font-size:.78rem;color:#1d4ed8;font-weight:700;">{el:,} m'.replace(',', '.') + f'</div><h3 style="margin:3px 0 6px;color:#14532d;font-size:1rem;">{E(n)}</h3><div class="wxb" style="font-size:.9rem;color:#1f2933;">lädt …</div></div>'
               for i, n, la, lo, el in PUNKTE)
     + '</div><p style="font-size:.78rem;color:#4b5563;">Wetterdaten: <a href="https://www.dwd.de/" target="_blank" rel="noopener">Deutscher Wetterdienst</a> (ICON, CC BY 4.0), eigene Auswertung, Modellwerte für die angegebene Höhe – keine Messung vor Ort. Die Rohdaten kommen direkt vom DWD: für die ersten zwei Tage das Modell ICON-D2 mit rund 2 km Maschenweite (sein Rechenpunkt für die Alm liegt rund 100 m neben dem Haus auf 1.362 m), danach ICON-EU und die Stationsvorhersage MOSMIX. Beim Niederschlag gilt das Mittel im Umkreis von 5 km. Für Touren immer zusätzlich Bergwetter und Lawinenlagebericht prüfen.</p>',
     H2('neuschnee', '🌨️ Neuschnee an der Oberen Firstalm – nächste 7 Tage')
     + '<div id="ns-box" style="background:#fff;border:2px solid #1d4ed8;border-radius:12px;padding:14px 16px;">'
     '<div id="ns-sum" style="font-size:1.05rem;color:#1f2933;margin-bottom:8px;">lädt …</div>'
     '<div id="ns-bars" style="min-height:150px;"></div>'
     '</div>'
     '<p style="font-size:.78rem;color:#4b5563;">Modellrechnung, Datenbasis: <a href="https://www.dwd.de/" target="_blank" rel="noopener">Deutscher Wetterdienst</a> (ICON, CC BY 4.0), eigene Auswertung für 1.375 m, keine Messung vor Ort. „Heute“ zählt den ganzen Tag, auch das, was schon gefallen ist. 1 mm Regen ist 1 Liter pro Quadratmeter. Fällt am selben Tag Regen dazu, sackt der Neuschnee zusammen oder taut teilweise wieder weg. Neuschnee-Prognosen schwanken stark. Bei Nordstau fällt an der Alm oft deutlich mehr als vorhergesagt. Ob es schneit oder regnet, entscheidet oft die Nullgradgrenze um wenige hundert Meter. Den echten Stand zeigt die <a href="#webcams">Webcam an der Alm</a>.</p>',
     H2('spanne', '🎲 Wie sicher ist das? Neuschnee mit Spanne') + '<div id="spanne-box" style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:14px 16px;color:#1f2933;min-height:220px;">Lade die Spanne …</div><script src="/js/spanne.js?v=20261226w" defer></script>',
     H2('schnee', '❄️ Schneelage aktuell') + P('Der Schnee wird hier nicht selbst gemessen – hier sind die Stellen, die ihn täglich messen oder melden. Den schnellsten Eindruck gibt die <a href="#webcams">Webcam an der Oberen Firstalm</a>.') + '<div style="background:#eef6ff;border-left:5px solid #1d4ed8;border-radius:10px;padding:12px 16px;margin:10px 0 14px;color:#1f2933;line-height:1.6;"><b>Gemessen oder gerechnet?</b> Schneehöhe und Temperatur vom Spitzingsee und von der Brecherspitz sind <a href="#jetzt">Messwerte</a>. Der Neuschnee der nächsten Tage ist gerechnet und kann danebenliegen: Am 12. Dezember 2026 sagte das damals genutzte Wettermodell etwa 1 cm, gefallen sind 5 bis 8 cm. <a href="/content/methodik/index.html#guete">So gut trifft die Vorhersage</a></div>' + GRID + ''.join(SCHNEE) + '</div>',
     H2('webcams', '📹 Webcams') + P('Die Bilder liegen bei den Betreibern bzw. Portalen – ein Klick öffnet die aktuelle Aufnahme samt Archiv.') + GRID + ''.join(CAMS) + '</div>',
     H2('langzeit', '📊 Gemessen über die Jahre') + '<a href="/content/klima/index.html" style="display:block;background:#fff;border:2px solid #14532d;border-radius:12px;padding:14px 16px;text-decoration:none;color:#1f2933;"><strong style="color:#14532d;font-size:1.08rem;">Klima am Spitzing – alle Messreihen →</strong><br><span style="font-size:.92rem;">Schnee seit 1961, Niederschlag seit 1951 und im Vergleich mit den Nachbarstationen, der Schliersee, 48 Jahre Wendelstein-Gipfel und das Nebelmeer. Echte Messungen mit Quellen.</span></a>',
     H2('dienste', '⚠️ Lawinenlage, Bergwetter &amp; Warnungen') + GRID + ''.join(DIENSTE) + '</div>'
     + '<div style="background:#fef2f2;border-left:5px solid #b91c1c;padding:12px 16px;border-radius:10px;margin:16px 0;color:#1f2933;"><strong>Notruf 112</strong> – Bergwacht, Rettungsdienst und Feuerwehr. Wichtig: Standort, was passiert ist, wie viele Verletzte.</div>',
     '<figure style="margin:18px 0 6px;max-width:520px;"><img src="/images/gravelbike-schnee-firstalm-nov-2026.jpg" alt="Gravelbike unter dem Holzdach an der Oberen Firstalm, dahinter Schnee und ein Raupenquad" width="1040" height="1300" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block;"><figcaption style="font-size:.78rem;color:#4b5563;margin-top:6px;">Obere Firstalm (1.375 m), November 2026. Auf der Höhe kann es schneien, während es im Tal noch regnet.</figcaption></figure>' +
     H2('tipps', '🧭 Wetter in den Bergen lesen') + '<ul style="line-height:1.7;color:#1f2933;">'
     '<li><strong>Höhe zählt:</strong> Vergleiche die drei Punkte oben – zwischen Schliersee (784 m) und Rotwand (1.884 m) liegen gut 1.100 Höhenmeter.</li>'
     '<li><strong>Webcam vor Wetterkarte:</strong> Das Bild von der Firstalm zeigt Nebel, Schnee und Rodelbahn-Zustand, bevor ein Modell es tut.</li>'
     '<li><strong>Lawinenlagebericht</strong> gilt im Winter für jede Tour abseits gesicherter Pisten – mehr dazu in den <a href="/content/winter/lawinenkunde-grundlagen.html">Lawinen-Grundlagen</a>.</li>'
     '<li>Gewitter und Wetterumschwung: Verhaltensregeln im <a href="/content/sicherheit/index.html#wetter">Sicherheits-Ratgeber</a>.</li></ul>'
     + H2('foehn', '🌬️ Föhn')
     + '<ul style="line-height:1.7;color:#1f2933;">'
     '<li>Föhn nennt man den Wind, der warm, trocken und meist in Böen auf der windabgewandten Seite eines hohen Gebirges herunterfällt – hier kommt er als Südföhn über den Alpenhauptkamm.<sup><a href="https://www.spektrum.de/lexikon/geowissenschaften/foehn/5103" target="_blank" rel="noopener">[Spektrum]</a></sup></li>'
     '<li>Über dem Alpenhauptkamm ist dann oft die „Föhnmauer“ zu sehen; sinkt die Luft auf der Nordseite ab, lösen sich die Wolken rasch auf.<sup><a href="https://www.wetterdienst.de/Deutschlandwetter/Thema_des_Tages/774/foehnlage" target="_blank" rel="noopener">[wetterdienst.de]</a></sup></li>'
     '<li>In Föhntälern kann er Sturmstärke erreichen, auf den Gipfeln Orkanstärke – am Grat also mit kräftigem Wind rechnen, auch wenn es im Tal mild und sonnig ist.<sup><a href="https://14-tage-wettervorhersage.de/news/thema/191120/" target="_blank" rel="noopener">[DWD-Thema]</a></sup></li>'
     '<li>Im Winter kann Föhn Gleitschneerutsche und Lawinen auslösen.<sup><a href="https://www.wetterdienst.de/Service/Lexikon/Foehn" target="_blank" rel="noopener">[wetterdienst.de]</a></sup></li>'
     '<li>Die Schulbuch-Erklärung „im Süden regnet es sich aus“ stimmt nicht immer: Föhn kann auch ohne Niederschlag auf der Südseite entstehen.<sup><a href="https://www.srf.ch/meteo/meteo-stories/foehn-fuenf-fakten-zum-warmen-fallwind" target="_blank" rel="noopener">[SRF Meteo]</a></sup></li></ul>'
     '<p style="font-size:.82rem;color:#4b5563;">Stand: 28. November 2026.</p></article></main>']

JS3 = r"""<script>
(function(){var o=document.getElementById('ms-out');if(!o)return;
function z(n,d){return(+n).toLocaleString('de-DE',{minimumFractionDigits:d||0,maximumFractionDigits:d||0});}
function inv(B,A){var a=null,b=null;for(var i=0;i<A.length&&!b;i++)for(var j=0;j<B.length;j++)if(B[j].zeit===A[i].zeit){a=A[i];b=B[j];break;}
if(!a||Date.now()-new Date(a.zeit).getTime()>4*3600e3)return '';var df=b.wert-a.wert,t;
if(df>0.3)t='🔁 <strong>Inversion:</strong> Am Brecherspitz ist es gerade '+z(df,1)+' °C <em>wärmer</em> als am Spitzingsee, obwohl er 525 m höher liegt. Normal wäre es oben rund 3,4 °C kälter. Kalte Luft sammelt sich dann unten im Kessel um den See.';
else if(df>-1.5)t='➖ <strong>Kaum Abkühlung nach oben</strong> ('+z(df,1).replace('-','−')+' °C auf 525 m): stabile Luft. Normal wären rund −3,4 °C.';
else t='↘️ <strong>Normale Schichtung:</strong> oben '+z(-df,1)+' °C kälter als am See (normal rund 3,4 °C auf 525 m).';
return '<p style="font-size:.88rem;background:#ecfeff;border:1px solid #a5f3fc;border-radius:8px;padding:7px 10px;margin:10px 0 0;">'+t+' <span style="color:#64748b;">Vergleich der Messwerte von '+a.zeit.slice(11)+' Uhr.</span></p>';}
function k(t,w,s){return '<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:10px 12px;"><div style="font-size:.8rem;color:#475569;">'+t+'</div><div style="font-size:1.5rem;font-weight:800;color:#0f172a;">'+w+'</div><div style="font-size:.76rem;color:#64748b;">'+s+'</div></div>';}
fetch('/api/brecherspitz').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){var T=d.temperatur||[],W=d.wind||[],F=d.feuchte||[],S=d.schnee||[],TS=d.temp_see||[];if(!T.length&&!W.length)throw 0;
var s0=null;if(S.length){var v=S.slice(0,4).map(function(x){return x.wert;}),ok=v[0]>=0&&v[0]<500;for(var i=1;i<v.length;i++)if(Math.abs(v[i]-v[i-1])>30)ok=false;if(ok)s0=S[0];}
var vereist=W.length>=3&&W.slice(0,3).every(function(x){return x.wert===0;})&&F[0]&&F[0].wert>=95&&T[0]&&T[0].wert<=0;
o.innerHTML='<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;">'+
(T[0]?k('🌡️ Temperatur Brecherspitz',z(T[0].wert,1)+' °C','um '+T[0].zeit.slice(11)+' Uhr'):'')+
(TS[0]?k('🌡️ Temperatur Spitzingsee',z(TS[0].wert,1)+' °C','1.100 m, um '+TS[0].zeit.slice(11)+' Uhr'):'')+
(W[0]?(function(){var e=W[0].wert===0&&T[0]&&T[0].wert<=0.5&&F[0]&&F[0].wert>=95;return k('💨 Wind am Brecherspitz-Grat (1.625 m)',e?'–':z(W[0].wert*3.6)+' km/h',(e?'Messer vermutlich vereist':'um '+W[0].zeit.slice(11)+' Uhr')+' · Gipfelwert – an der Alm meist schwächer');})():'')+
(s0?k('❄️ Schneehöhe Spitzingsee',z(s0.wert)+' cm','1.100 m, '+s0.zeit.slice(11)+' Uhr'):'')+
(F[0]?k('💧 Luftfeuchte',z(F[0].wert)+' %',F[0].wert>=97?'Gipfel vermutlich in Wolken':'relative Feuchte'):'')+'</div>'+(d.aus_aufzeichnung?'<p style="font-size:.85rem;margin:8px 0 0;">Das Landesamt antwortet gerade nicht. Das sind die zuletzt aufgezeichneten Werte.</p>':'')+
inv(T,TS)+(vereist?'<p style="font-size:.85rem;background:#fef3c7;border-radius:8px;padding:6px 10px;margin:8px 0 0;">⚠️ Seit Stunden 0 km/h bei Frost und fast 100 % Feuchte: Der Windmesser ist dann oft vereist – der echte Wind kann stärker sein.</p>':'');
var G=d.tage||[];if(G.length>=3){var tg=document.getElementById('ms-tage');G=G.slice().reverse();
var t0=new Date(G[0].datum),n=Math.round((new Date(G[G.length-1].datum)-t0)/864e5)+1,W=560,H=170,pl=30,pb=24,mx=10;G.forEach(function(g){mx=Math.max(mx,g.wert);});mx=Math.ceil(mx/10)*10;
var X=function(i){return pl+i*(W-pl-12)/Math.max(1,n-1);},Y=function(v){return 10+(H-pb-10)*(1-v/mx);},by={};G.forEach(function(g){by[Math.round((new Date(g.datum)-t0)/864e5)]=g.wert;});
var sv='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto;display:block" role="img" aria-label="Gemessene Schneehöhe Spitzingsee, Tageswerte">';
for(var v=0;v<=mx;v+=10)sv+='<line x1="'+pl+'" x2="'+(W-8)+'" y1="'+Y(v)+'" y2="'+Y(v)+'" stroke="#e5e7eb"/><text x="'+(pl-6)+'" y="'+(Y(v)+4)+'" text-anchor="end" font-size="11" fill="#6b7280">'+v+'</text>';
var seg='',pkt='',neu=true;for(var i=0;i<n;i++){var w=by[i],dt=new Date(t0.getTime()+i*864e5);
if(i%2===(n-1)%2)sv+='<text x="'+X(i).toFixed(1)+'" y="'+(H-6)+'" text-anchor="middle" font-size="10.5" fill="#6b7280">'+dt.getDate()+'.'+(dt.getMonth()+1)+'.</text>';
if(w==null){neu=true;continue;}seg+=(neu?' M':' L')+X(i).toFixed(1)+' '+Y(w).toFixed(1);neu=false;
pkt+='<circle cx="'+X(i).toFixed(1)+'" cy="'+Y(w).toFixed(1)+'" r="3" fill="#fff" stroke="#0369a1" stroke-width="1.8"><title>'+dt.getDate()+'.'+(dt.getMonth()+1)+'.: '+w+' cm</title></circle>';}
sv+='<path d="'+seg.trim()+'" fill="none" stroke="#0369a1" stroke-width="2.2" stroke-linejoin="round"/>'+pkt+'</svg>';
tg.innerHTML='<div style="font-size:.85rem;font-weight:700;color:#334155;margin-bottom:4px;">❄️ Schneehöhe Spitzingsee, letzte Tage (gemessen, Tageswerte)</div>'+sv+'<div style="font-size:.75rem;color:#64748b;">Tage ohne Wert in der LfU-Tabelle bleiben leer – die Linie hat dort eine Lücke.</div>';}

}).catch(function(){o.innerHTML='Die Messwerte sind gerade nicht abrufbar. <a href="https://www.gkd.bayern.de/de/meteo/wind/bayern/brecherspitz-42711000/messwerte" target="_blank" rel="noopener">Direkt beim Gewässerkundlichen Dienst ansehen</a>.';});})();
</script>
"""
JS2 = r'''<script>
(function(){var T=['So','Mo','Di','Mi','Do','Fr','Sa'],box=document.getElementById('ns-box');if(!box)return;
function ST(v){return v<0.5?'–':v<2?'wenig':v<5?'2–5 cm':v<10?'5–10 cm':v<20?'10–20 cm':'über 20 cm';}
var u='/api/wetter?latitude=47.6701&longitude=11.854&elevation=1375&daily=snowfall_sum,rain_sum,temperature_2m_max,temperature_2m_min&forecast_days=7&timezone=Europe%2FBerlin';
function zeig(d){var dd=d.daily,n=dd.time.length,max=1,sum=0,luecke=0,i,h='';
for(i=0;i<n;i++){var w=dd.snowfall_sum[i];if(w==null){luecke++;continue;}sum+=w;if(w>max)max=w;}
for(i=0;i<n;i++){var v=dd.snowfall_sum[i],r=dd.rain_sum[i],lo=dd.temperature_2m_min[i],hi=dd.temperature_2m_max[i],dt=new Date(dd.time[i]+'T12:00'),z=[];
if(v>=0.5)z.push('<div style="flex:1 1 100%;color:#1d4ed8;font-weight:700;">❄️ Neuschnee '+(v<2?'unter 2 cm':ST(v)).replace(' cm','&nbsp;cm')+'<div aria-hidden="true" style="height:8px;width:'+Math.max(3,Math.round(v/max*100))+'%;background:#1d4ed8;border-radius:4px;margin:3px 0 5px;"></div></div>');
if(r>=1)z.push('<span style="color:#0369a1;font-weight:700;">💧 Regen ca. '+Math.round(r)+'&nbsp;mm</span>');
if(v==null||r==null)z=['<span style="color:#4b5563;">keine Daten</span>'];
else if(!z.length)z.push('<span style="color:#4b5563;">kein nennenswerter Niederschlag</span>');
h+='<li style="padding:9px 0;border-top:1px solid #cbd5e1;color:#1f2933;"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 12px;"><strong>'+(i==0?'Heute':T[dt.getDay()]+', '+dt.getDate()+'.'+(dt.getMonth()+1)+'.')+'</strong><span style="color:#4b5563;">'+(lo==null||hi==null?'':Math.round(lo)+' bis '+Math.round(hi)+' °C')+'</span></div><div style="display:flex;flex-wrap:wrap;gap:2px 16px;">'+z.join('')+'</div></li>';}
document.getElementById('ns-bars').innerHTML='<ul style="list-style:none;margin:0;padding:0;font-size:.95rem;line-height:1.45;">'+h+'</ul>';
document.getElementById('ns-sum').innerHTML=luecke===n?'Für die nächsten Tage liegen gerade keine Schneedaten vor.':(sum>=0.5?'<strong style="font-size:1.4rem;color:#1d4ed8;">'+(sum<2?'unter 2 cm':ST(sum))+'</strong> Neuschnee in den nächsten 7 Tagen (Modell, grobe Stufe).':'In den nächsten 7 Tagen erwartet das Modell <strong>keinen nennenswerten Neuschnee</strong>.')+(luecke?' Für '+(luecke===1?'einen Tag':luecke+' Tage')+' fehlen Daten.':'');
}
function lade(n){fetch(u).then(function(r){if(!r.ok)throw 0;return r.json()}).then(zeig).catch(function(){if(!n){setTimeout(function(){lade(1)},2500);return;}document.getElementById('ns-sum').innerHTML='Die Vorhersage konnte gerade nicht geladen werden. Alternativ: <a href="https://www.bergfex.de/spitzingsee-tegernsee/wetter/prognose/" target="_blank" rel="noopener">Bergfex-Prognose Spitzingsee</a> · <a href="#webcams">Webcams</a>';});}
lade(0);})();
</script>
'''
JS = r'''<script>
(function(){var h=location.hash;if(/^#langzeit-/.test(h))location.replace('/content/klima/index.html'+h);else if(h==='#bergwetter-check')location.replace('#gemessen');})();
</script>
<script>
(function(){var W={0:'☀️ klar',1:'🌤️ überwiegend klar',2:'⛅ teils bewölkt',3:'☁️ bedeckt',45:'🌫️ Nebel',48:'🌫️ Reifnebel',51:'🌦️ leichter Niesel',53:'🌦️ Niesel',55:'🌧️ starker Niesel',61:'🌧️ leichter Regen',63:'🌧️ Regen',65:'🌧️ starker Regen',66:'🧊 gefrierender Regen',67:'🧊 gefrierender Regen',71:'🌨️ leichter Schneefall',73:'🌨️ Schneefall',75:'❄️ starker Schneefall',77:'🌨️ Schneegriesel',80:'🌦️ Schauer',81:'🌧️ Schauer',82:'⛈️ heftige Schauer',85:'🌨️ Schneeschauer',86:'❄️ starke Schneeschauer',95:'⛈️ Gewitter',96:'⛈️ Gewitter mit Hagel',99:'⛈️ Gewitter mit Hagel'};
var T=['So','Mo','Di','Mi','Do','Fr','Sa'];
function ST(v){return v<0.5?'–':v<2?'wenig':v<5?'2–5 cm':v<10?'5–10 cm':v<20?'10–20 cm':'über 20 cm';}
function lade(k){var u='/api/wetter?latitude='+k.dataset.lat+'&longitude='+k.dataset.lon+'&elevation='+k.dataset.ele+'&current=temperature_2m,apparent_temperature,weather_code,wind_speed_10m,wind_gusts_10m&daily=weather_code,temperature_2m_max,temperature_2m_min,snowfall_sum,rain_sum&forecast_days=3&timezone=Europe%2FBerlin';
fetch(u).then(function(r){return r.json()}).then(function(d){var c=d.current,h='<div style="font-size:1.6rem;font-weight:700;color:#14532d;">'+Math.round(c.temperature_2m)+' °C</div><div>'+(W[c.weather_code]||'')+' · gefühlt '+Math.round(c.apparent_temperature)+' °C</div><div>Wind '+Math.round(c.wind_speed_10m)+' km/h, Böen '+Math.round(c.wind_gusts_10m)+' km/h</div>';
h+='<table style="width:100%;margin-top:6px;font-size:.84rem;border-collapse:collapse;">';d.daily.time.forEach(function(t,i){var D=d.daily,dt=new Date(t+'T12:00'),s=D.snowfall_sum[i],r=D.rain_sum[i],lo=D.temperature_2m_min[i],hi=D.temperature_2m_max[i],n=[];if(s>=0.5)n.push('❄️ '+ST(s));if(r>=1)n.push('💧 ca. '+Math.round(r)+' mm');h+='<tr><td style="padding:3px 6px 3px 0;">'+(i==0?'Heute':T[dt.getDay()])+'</td><td>'+(W[D.weather_code[i]]||'').split(' ')[0]+'</td><td>'+(lo==null||hi==null?'k. A.':Math.round(lo)+' / '+Math.round(hi)+' °C')+'</td><td>'+(s==null||r==null?'k. A.':n.join('<br>')||'–')+'</td></tr>'});
k.querySelector('.wxb').innerHTML=h+'</table>';}).catch(function(){if(!k.dataset.retry){k.dataset.retry=1;setTimeout(function(){lade(k);},2500);return;}k.querySelector('.wxb').innerHTML='Aktuelle Werte direkt bei: <a href="https://www.alpenverein.de/bergwetter" target="_blank" rel="noopener">DAV-Bergwetter</a> · <a href="https://www.dwd.de/" target="_blank" rel="noopener">DWD</a> · <a href="#webcams">Webcams</a>';});}document.querySelectorAll('.wxk').forEach(lade);})();
</script>
'''
s = open(SRC, encoding='utf-8').read()
a = s.find('<main'); z = s.find('</main>') + 7
head, tail = s[:a], s[z:]
DESC = 'Live-Wetter für Obere Firstalm, Rotwand und Schliersee, Webcams vom Spitzingsee und der Firstalm, Lawinenlagebericht Bayern und DAV-Bergwetter auf einen Blick.'
head = re.sub(r'<title>.*?</title>', '<title>Wetter, Webcams &amp; Lawinenlage Spitzingsee – Obere Firstalm live | alpenexperte.de</title>', head, count=1, flags=re.S)
for prop in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    head = re.sub(r'(<meta ' + prop + r'\s+content=")[^"]*(")', lambda m: m.group(1) + html.escape(DESC) + m.group(2), head)
head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r'\1https://alpenexperte.de/wetter-webcams.html\2', head)
head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r'\1https://alpenexperte.de/wetter-webcams.html\2', head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
tail = tail.replace('</body>', JS3 + JS + JS2 + '</body>', 1)
open(F, 'w', encoding='utf-8').write(head + '\n'.join(b) + tail)
print('ok')

import affiliate_inject; affiliate_inject.main()

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
