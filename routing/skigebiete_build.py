#!/usr/bin/env python3
"""Baut content/skigebiete/index.html neu (Gravel-Schema, nur belegte Angaben mit Quelle).

Hauptgebiet Spitzingsee-Tegernsee, Einkehr (Lyra Alm Schirmbar, Angaben von Fatih/Obere Firstalm),
Skipass 2026/27, Anreise, umliegende Gebiete. Kopf und Footer der bestehenden Seite bleiben.
"""
import re, html, sys
sys.path.insert(0, 'routing')
from kern import TAB
F = 'content/skigebiete/index.html'
E = lambda t: html.escape(t, quote=False)
H2 = lambda i, t: f'<h2 id="{i}" style="color:#14532d;margin:34px 0 10px;scroll-margin-top:140px;">{t}</h2>'
P = lambda t: f'<p style="color:#1f2933;line-height:1.6;">{t}</p>'
TH = 'style="text-align:left;padding:7px 10px;background:#e8f5e9;color:#14532d;"'
TD = 'style="padding:7px 10px;border-bottom:1px solid #e5e7eb;color:#1f2933;vertical-align:top;overflow-wrap:anywhere;"'

def tab(kopf, rows):
    return ('<table style="width:100%;border-collapse:collapse;font-size:.94rem;margin:8px 0 14px;table-layout:fixed;">'
            + '<tr>' + ''.join(f'<th {TH}>{E(k)}</th>' for k in kopf) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td {TD}>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>')

def kv(rows):
    return ('<table style="width:100%;border-collapse:collapse;font-size:.94rem;margin:8px 0 14px;table-layout:fixed;">'
            + ''.join(f'<tr><th style="text-align:left;padding:7px 10px;border-bottom:1px solid #e5e7eb;color:#14532d;width:34%;vertical-align:top;overflow-wrap:anywhere;hyphens:auto;">{E(k)}</th><td {TD}>{v}</td></tr>' for k, v in rows) + '</table>')

def karte(id_, img, kopf, titel, text, fakten, quellen, extra=''):
    q = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{E(n)}</a>' for n, u in quellen)
    return (f'<article id="{id_}" style="background:#fff;border:1px solid #2e7d32;border-radius:12px;overflow:hidden;scroll-margin-top:140px;">'
            f'<img src="/images/{img}" alt="{E(titel)}" loading="lazy" style="width:100%;height:150px;object-fit:cover;display:block;">'
            f'<div style="padding:12px 14px;"><div style="font-size:.8rem;color:#1d4ed8;font-weight:700;">{E(kopf)}</div>'
            f'<h3 style="margin:4px 0 6px;color:#14532d;font-size:1.05rem;">{E(titel)}</h3>'
            f'<p style="margin:0 0 8px;font-size:.9rem;line-height:1.45;color:#0f2942;">{text}</p>'
            '<details style="background:#f8fafc;padding:7px 9px;border-radius:6px;cursor:pointer;"><summary style="color:#14532d;font-weight:600;font-size:.86rem;">⛷️ Details &amp; Quellen</summary>'
            + kv(fakten) + extra + f'<p style="margin:6px 0 0;font-size:.78rem;color:#4b5563;">Quellen: {q}</p></details></div></article>')

GRID = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px;">'
NAV = [('#hauptgebiet', '⛷️ Spitzingsee-Tegernsee'), ('#pisten', '🎿 Pisten & Parks'), ('#einkehr', '🍕 Einkehr'), ('#skipass', '💶 Skipass 2026/27'),
       ('#anreise', '🚌 Anreise'), ('#umgebung', '🗺️ Umliegende Gebiete'), ('#quellen', '📚 Quellen')]

b = []
b.append('<main id="main"><article class="container" style="max-width:1100px;margin:0 auto;padding:24px 16px 48px;">')
b.append('<nav aria-label="Breadcrumb" style="font-size:.9rem;margin-bottom:12px;"><a href="/">Home</a> › <a href="/content/winter/index.html">Winter-Guide</a> › <span aria-current="page">Skigebiete</span></nav>')
b.append('<header style="margin-bottom:14px;"><h1 style="color:#14532d;margin:0 0 8px;">⛷️ Skigebiete am Spitzingsee &amp; Tegernsee</h1>'
         '<p style="font-size:1.08rem;color:#1f2933;margin:0;">Das Hausgebiet Spitzingsee-Tegernsee direkt vor der Tür der Oberen Firstalm – mit Pisten, Snowpark, Nachtskilauf, Skipasspreisen 2026/27 und der Einkehr am Pistenende. Dazu die Gebiete in der Umgebung. Die Portale zählen unterschiedlich; wo Zahlen abweichen, steht die Spanne mit Quelle.</p></header>')
b.append('<img src="/images/AusblickWinterunterfirst.jpg" alt="Winterblick über das Skigebiet von der Unteren Firstalm" style="width:100%;max-height:300px;object-fit:cover;border-radius:12px;display:block;margin:10px 0 14px;">')
b.append('<nav class="kat-nav" aria-label="Skigebiete-Bereiche" style="background:#e8f5e9;border:1px solid #2e7d32;border-radius:10px;padding:10px;margin:12px 0 16px;display:flex;flex-wrap:wrap;gap:8px;z-index:50;">'
         + ''.join(f'<a href="{h}" style="background:#14532d;color:#fff;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:.84rem;font-weight:700;">{t}</a>' for h, t in NAV) + '</nav>')

# Hauptgebiet
b.append(H2('hauptgebiet', '⛷️ Das Hauptgebiet: Spitzingsee-Tegernsee') +
         P('Das Gebiet rund um Stümpfling und Roßkopf verbindet das Tal am Spitzingsee mit dem Tegernseer Tal. Zwei kuppelbare 4er-Sesselbahnen führen auf den Stümpfling – die Stümpflingbahn von Spitzingsee und die Suttenbahn von der Tegernseer Seite; dazu die 2er-Sesselbahn auf den Roßkopf. Die übrigen Anlagen sind Schlepplifte.') +
         kv([('Höhe', '983–1.570 m (Roßkopf-Gipfel 1.580 m)'),
             ('Lifte', '10–11 Anlagen je nach Zählung'),
             ('Pisten', 'rund 14 km (skiresort.de: 14,2 km – 12 % leicht, 58 % mittel, 30 % schwer); manche Portale nennen bis 20 km'),
             ('Saison 2026/27', 'geplant 28.11.2026 bis 04.04.2027 – schneeabhängig<br><strong id="saison-status"></strong><script>(function(){var h=new Date(),d=new Date(h.getFullYear(),h.getMonth(),h.getDate()),a=new Date(2026,10,28),b=new Date(2027,3,4),e=document.getElementById("saison-status"),t;if(d<a)t="⏳ Start in "+Math.round((a-d)/864e5)+" Tagen";else if(d<=b)t="🟢 Saison läuft – geplantes Ende in "+Math.round((b-d)/864e5)+" Tagen";else t="⚪ Saison 2026/27 vorbei";e.textContent=t+" (Liftbetrieb tagesaktuell bei den Alpenbahnen)";})();</script>'),
             ('Nachtskilauf', 'Donnerstag und Freitag 18:30–21:30 Uhr auf der Stümpfling-Abfahrt, von Ende Dezember/Anfang Januar bis Anfang März'),
             ('Taubenstein', 'Skibetrieb 2015 eingestellt, heute Tourengebiet – <a href="/content/winter/skitouren/taubenstein.html">Taubenstein-Skitour</a>')]) +
         '<p style="font-size:.88rem;"><a href="https://www.alpenbahnen-spitzingsee.de" target="_blank" rel="noopener">→ Liftstatus und Pistenplan bei den Alpenbahnen Spitzingsee</a></p>')

# Pisten & Parks
b.append(H2('pisten', '🎿 Pisten, Parks &amp; Kinderbereiche') + TAB(['Abfahrt / Angebot', 'Daten', 'Charakter'], [
    ['Grünsee-Abfahrt', '3,5 km · 530 Hm', 'lange, anspruchsvolle schwarze Abfahrt vom Roßkopf'],
    ['Roßkopf-Abfahrt', '0,5 km · 150 Hm', 'kurz, aber die schwierigste Piste im Gebiet'],
    ['Sutten-Abfahrt', 'ca. 3,2 km', 'abwechslungsreiche rote Abfahrt hinunter zur Suttenbahn (Tegernseer Seite)'],
    ['Stümpfling-Talabfahrt', 'über 2 km', 'mit Blick auf den See; donnerstags und freitags Flutlicht'],
    ['Snowpark Spitzingsee', 'Nordhang bei der Unteren Firstalm', 'Kicker, Rails und Boxen – laut Betreiber für Einsteiger wie für Könner'],
    ['Funslope', 'Osthang bei der Unteren Firstalm', 'Wellenbahnen, Steilkurven und Sprünge – für Einsteiger und Fortgeschrittene; Aufbau erst bei ausreichend Schnee, meist nicht gleich zum Saisonstart'],
    ['Kids-Parks', 'Lyralift und Bayernhanglift', 'Kinderbereiche für die ersten Schwünge']]) +
    '')

# Einkehr
LYRA = karte('lyra-alm', 'lyra-alm-kabine.jpg', '⭐ Gehört zur Oberen Firstalm · direkt am Pistenende · nur im Winter',
    'Lyra Alm Schirmbar', 'Die Schirmbar am Lyralift, gleich bei der Talstation der Stümpflingbahn: Einkehrschwung zum Schluss, Après-Ski und an den Nachtskilauf-Abenden bis spät geöffnet. Auf der Karte stehen unter anderem Pizza, Flammkuchen, Leberkassemmel, Germknödel – und das Chili con carne, auf das das Firstalm-Team schwört.',
    [('Adresse', 'Lyraweg 6, 83727 Schliersee (am Lyralift, nahe Talstation Stümpflingbahn)'),
     ('Telefon', '<a href="tel:+4980263959390">08026 3959390</a>'),
     ('E-Mail', '<a href="mailto:info@firstalm.de">info@firstalm.de</a> (Obere Firstalm)'),
     ('Öffnungszeiten', 'laut Google: Samstag bis Mittwoch 9–17 Uhr, Donnerstag und Freitag 9–23 Uhr (Nachtskilauf) – Betrieb nur in der Wintersaison'),
     ('Angebot', 'Getränke, warme Speisen, Sitzplätze im Freien, auch zum Mitnehmen'),
     ('Events', 'Après-Ski und Veranstaltungen – aktuelle Termine auf Instagram und Facebook der Schirmbar'),
     ('Ab Oberer Firstalm', 'zu Fuß oder auf Ski bergab, ca. 3,5 km (Google Maps)')],
    [('Angaben der Oberen Firstalm, Öffnungszeiten laut Google (Stand Nov. 2026)', '#quellen')],
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:8px 0;">'
     '<img src="/images/lyra-alm-terrasse.jpg" alt="Terrasse der Lyra Alm mit Blick auf Talstation, Piste und Kabine" loading="lazy" style="width:100%;height:120px;object-fit:cover;border-radius:6px;">'
     '<img src="/images/lyra-alm-innen.jpg" alt="Gastraum der Lyra Alm Schirmbar mit Panoramafenstern" loading="lazy" style="width:100%;height:120px;object-fit:cover;border-radius:6px;"></div>')
FIRST = karte('obere-firstalm', 'obere-firstalm-terrasse.jpg', 'Obere Firstalm · 1.375 m · täglich 8–22 Uhr',
    'Obere Firstalm', 'Die Alm oberhalb des Skigebiets: Küche 11–21 Uhr, Frühstück 8–10 Uhr, abends Mondscheinrodeln auf der beleuchteten Rodelbahn hinunter zum Spitzingsattel.',
    [('Öffnungszeiten', 'täglich 8–22 Uhr (Frühstück 8–10 Uhr), ab 22 Uhr Hüttenruhe; Küche bis 21 Uhr'),
     ('Frühstück', '8–10 Uhr, 18,50 € pro Person'),
     ('Rodeln', 'Mondscheinrodeln ab 27.11.2026, Bahn bis 22:30 Uhr beleuchtet, Schlitten 7 €'),
     ('Übernachtung', 'Doppelzimmer 159 € pro Nacht inkl. Frühstück, Familienzimmer ab 163 €, Ferienwohnung an der Unteren Firstalm ab 110 € (je 2 Personen) – alle Preise und Buchung <a href="/huetten.html#obere-firstalm">im Hüttenführer</a> und <a href="https://www.firstalm.de/" target="_blank" rel="noopener">auf firstalm.de</a>'),
     ('Telefon', '<a href="tel:+4980267302">08026 7302</a>')],
    [('Angabe der Hütte, Stand 27.11.2026', '/content/winter/firstalm-rodelbahn.html'), ('firstalm.de, Stand 29.11.2026', 'https://www.firstalm.de/')],
    '<p style="font-size:.84rem;margin:6px 0 0;"><a href="/content/winter/firstalm-rodelbahn.html">→ Rodelbahn Obere Firstalm</a></p>')
b.append(H2('einkehr', '🍕 Einkehr im Skigebiet') + GRID + LYRA + FIRST + '</div>' +
         P('Weitere Hütten rund um den Spitzingsee: <a href="/huetten.html">Hütten &amp; Almen</a>.'))

# Skipass
b.append(H2('skipass', '💶 Skipass 2026/27') + TAB(['Ticket', 'Erwachsene', 'Jugendliche', 'Kinder'], [
    ['Tageskarte Hauptsaison', '53 €', '46 €', '25 €'],
    ['Mittwochskracher (ab 13.01.2027, nicht am Aschermittwoch)', '39 €', '39 €', '25 €'],
    ['Happy-Hour-Skipass ab 14 Uhr', '24 €', '24 €', '12 €'],
    ['MVV-Skipass inkl. Bahn und Bus ab MVV-Netz', '67 €', '62 €', '32 €']]) +
    P('Alle Preise zzgl. 3 € Kartenpfand. Ab zwei Tagen gelten die Mehrtagespässe von <strong>Alpen Plus</strong> – gültig am Spitzingsee, am Sudelfeld, am Brauneck und am Wallberg. Preise ohne Gewähr, aktuell beim Betreiber prüfen.'))

# Anreise
b.append(H2('anreise', '🚌 Anreise &amp; Parken') +
         P('Mit dem MVV-Skipass ist die Fahrt enthalten: mit der Bahn im MVV-Netz bis Schliersee, dann mit dem Bustransfer zur Talstation. Parkplätze gibt es am Spitzingsattel (8 € pro Tag, Stand November 2026), am Kurvenlift und im Ort. <a href="/anreise.html">Alles zur Anreise</a>'))

# Umgebung
b.append(H2('umgebung', '🗺️ Umliegende Skigebiete') + P('Sortiert nach Luftlinie ab der Oberen Firstalm – vom nächsten zum entferntesten Gebiet. Saisonzeiten sind Planungen der Betreiber und hängen vom Schnee ab.') + TAB(['Gebiet', 'Ort', 'Kennzahlen', 'Besonderheit', 'Alpen Plus'], [
    ['Wallberg', 'Rottach-Egern', '1 Kabinenbahn, 3,2 km Skiroute, Bergstation 1.620 m', '6,5 km Naturrodelbahn, sportlich und nicht für Kleinkinder; Skiroute am Glaslhang für Freerider', 'ja'],
    ['Hirschberg- und Kirchberglifte', 'Kreuth', 'kleine Schlepplifte, rund 2 km Pisten; längster Schlepplift rund 1.100 m', 'Familiengebiet mit Beschneiung; Hirschberglifte bei Betrieb täglich 9–16 Uhr', 'nein'],
    ['Wendelstein', 'Bayrischzell-Osterhofen / Brannenburg', '788–1.704 m, 4 Anlagen (Seilbahn, Zahnradbahn, 2 Schlepplifte), rund 11 km', 'Naturschnee, nur rote und schwarze Pisten: 5 km lange Westabfahrt nach Osterhofen, 3,8 km lange schwarze Ostabfahrt. Laut Betreiber nichts für Ungeübte; vorher den Tagesfahrplan ansehen', 'nein'],
    ['Oedberg', 'Gmund-Ostin', 'Hauptpiste 1 km · 170 Hm', 'kleines Familiengebiet mit Doppelschlepplift, Kinderland, Schlittenhang und Snowtubingbahn; Nachtskilauf täglich bis 19 Uhr (Stand Dezember 2026)', 'nein'],
    ['Skiparadies Sudelfeld', 'Bayrischzell / Oberaudorf', '31 km: 7,7 km leicht, 18,6 km mittel, 4,8 km schwer; 13 Lifte, davon 5 Sesselbahnen', 'eines der größten zusammenhängenden Skigebiete Deutschlands, rund 70 % beschneibar', 'ja'],
    ['Christlum (Tirol)', 'Achenkirch, über den Achenpass', '950–1.800 m, 27 km (6 leicht / 16 mittel / 5 schwer)', 'Saison laut Tirol Werbung 27.11.2026–29.03.2027; eigener Skipass (Snow Card Tirol gilt)', 'nein'],
    ['Brauneck-Wegscheid', 'Lenggries', '716–1.712 m, 15 Lifte, knapp 31 km', 'Mischung aus Übungshängen, langen Abfahrten und der schwarzen Weltcupabfahrt; viele Hütten', 'ja'],
    ['Hocheck', 'Oberaudorf (Inntal)', 'fünf Anlagen, darunter eine 4er-Sesselbahn', 'Flutlicht Dienstag, Donnerstag, Freitag und Samstag 18:30–21 Uhr; 3 km lange, beschneite und beleuchtete Rodelbahn', 'nein']]) +
    P('<small><strong>Nicht mehr für alle:</strong> Das Skigebiet Sonnenbichl in Bad Wiessee ist heute ein Trainings- und Rennzentrum und nur noch für Gruppen und Skivereine buchbar. Am Skilift Raffelmoos in Elbach (Fischbachau) ist der Skibetrieb bis auf Weiteres eingestellt.</small>'))

b.append('<aside style="border:1px solid #e5e7eb;border-radius:10px;padding:12px 16px;font-size:.95rem;color:#1f2933;margin-top:22px;"><span style="font-size:.75rem;text-transform:uppercase;color:#6b7280;">Anzeige</span><br>'
         '<a href="https://www.amazon.de/s?k=Skihelm&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Skihelme</a> · '
         '<a href="https://www.amazon.de/s?k=Skibrille&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Skibrillen</a> · '
         '<a href="https://www.amazon.de/s?k=Skihandschuhe&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Skihandschuhe</a> bei Amazon</aside>')
QUELLEN = [('Alpenbahnen Spitzingsee – Aktionsangebote 2026/27 (Mittwochskracher, Happy Hour, MVV-Skipass, Kartenpfand)', 'https://www.alpenbahnen-spitzingsee.de/de/aktionsangebote.html'),
 ('skiresort.de – Spitzingsee-Tegernsee: Tageskarte, Pisten, Lifttypen, Kids-Parks, Snowpark, Grünsee-Abfahrt', 'https://www.skiresort.de/skigebiet/spitzingsee-tegernsee/'),
 ('schneehoehen.de – Saison, Höhe, Lifte, Osthang- und Nordhanglift', 'https://www.schneehoehen.de/skigebiete/info/spitzingsee-stuempfling-taubenstein'),
 ('Oberbayern.de – Funslope am Osthang', 'https://www.oberbayern.de/en/erleben/ski/winter-abenteuer'),
 ('Alpenbahnen Spitzingsee – Highlights im Skigebiet: Nachtskilauf, Funslope am Osthang, Snowpark am Nordhang', 'https://www.alpenbahnen-spitzingsee.de/de/highlights-im-skigebiet.html'),
 ('DAV München & Oberland, alpinwelt 4/2015 – Taubensteinbahn stellt den Winterbetrieb ein (PDF)', 'https://www.alpenverein-muenchen-oberland.de/uploads/images/quXDtdW8KTYAmijoMd1CJQ/pistentouren_taubenstein.pdf'),
 ('bahn.de – Nachtskilauf Stümpflingabfahrt', 'https://www.bahn.de/angebot/urlaub/bahnreisen/winterrail/deutschland/alpenregion-tegernsee-schliersee-by'),
 ('Sudelfeld – Alpen Plus Skipassverbund (vier Gebiete)', 'https://www.sudelfeld.de/?p=4491'),
 ('Sudelfeld (Betreiber) – Skigebiet: 31 km, 13 Lifte', 'https://www.sudelfeld.de/skigebiet-sudelfeld/'),
 ('schneehoehen.de – Brauneck', 'https://www.schneehoehen.de/skigebiete/info/brauneck'),
 ('skiresort.info – Brauneck Pisten, Weltcupabfahrt', 'https://www.skiresort.info/ski-resort/brauneck-lenggries-wegscheid/slope-offering/'),
 ('schneehoehen.de – Wallberg', 'https://www.schneehoehen.de/skigebiete/info/wallberg'),
 ('mountvacation – Wallberg Skiroute Glaslhang', 'https://mountvacation.co.uk/germany/wallberg'),
 ('schneehoehen.de – Oedberg: Hauptpiste', 'https://www.schneehoehen.de/skigebiete/info/oedberg'),
 ('Oedberg (Betreiber) – Öffnungszeiten, Nachtskilauf', 'https://oedberg.de/familien-ski-resort-oedberg/'),
 ('schneehoehen.de – Wendelstein (Höhe, Lifte, Pisten, Beschneiung)', 'https://www.schneehoehen.de/skigebiete/info/wendelstein'),
 ('Wendelsteinbahn – Skigebiet Wendelstein: West- und Ostabfahrt, Lifte, Naturschnee', 'https://www.wendelsteinbahn.de/skigebiet-wendelstein-2'),
 ('schneehoehen.de – Kreuth, Hirschberg- und Kirchberglifte', 'https://www.schneehoehen.de/skigebiete/info/kreuth-hirschberglifte-kirchberglifte'),
 ('Hirschberglifte (Betreiber) – Lifte und Betriebszeiten', 'https://www.hirschberglifte.de/hauptseite.html'),
 ('Tirol Werbung – Skigebiet Hochalmlifte Christlum: Höhe, Pisten, Saison', 'https://www.tirol.at/orte/a-achenkirch/skifahren'),
 ('muenchen.de – Skigebiet Hocheck Oberaudorf', 'https://www.muenchen.de/freizeit/skigebiete/skigebiet-hocheck-oberaudorf'),
 ('Hocheck Bergbahnen – Lifte, Flutlicht, Rodelbahn', 'https://www.hocheck.com/'),
 ('muenchen.de – Skigebiete im Tegernseer Tal (Sonnenbichl)', 'https://www.muenchen.de/freizeit/berge-uebersicht/skigebiete/tegernseer-tal.html'),
 ('schneehoehen.de – Fischbachau/Leitzachtal (Skilift Raffelmoos eingestellt)', 'https://www.schneehoehen.de/skigebiete/info/fischbachau-leitzachtal'),]
b.append(H2('quellen', '📚 Quellen') + '<ul style="line-height:1.7;font-size:.92rem;">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in QUELLEN) +
         '<li>Lyra Alm Schirmbar und Obere Firstalm: Angaben der Obere Firstalm (Stand November 2026), Öffnungszeiten der Schirmbar laut Google</li></ul>'
         '<p style="font-size:.82rem;color:#4b5563;">Stand: 19. Dezember 2026. Alle Angaben ohne Gewähr – Liftbetrieb, Preise und Öffnungszeiten vor Ort prüfen.</p>')
b.append('</article></main>')

s = open(F, encoding='utf-8').read()
a = s.find('<main'); z = s.find('</main>') + 7
head, tail = s[:a], s[z:]
DESC = 'Skigebiet Spitzingsee-Tegernsee: Pisten, Snowpark, Nachtskilauf, Skipass 2026/27, Lyra Alm Schirmbar am Pistenende – dazu Sudelfeld, Wendelstein, Brauneck, Wallberg, Kreuth, Oedberg, Hocheck und Christlum. Mit Quellen.'
head = re.sub(r'<title>.*?</title>', '<title>Skigebiete am Spitzingsee &amp; Tegernsee – Pisten, Skipass 2026/27, Einkehr | alpenexperte.de</title>', head, count=1, flags=re.S)
for prop in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    head = re.sub(r'(<meta ' + prop + r'\s+content=")[^"]*(")', lambda m: m.group(1) + html.escape(DESC) + m.group(2), head)
open(F, 'w', encoding='utf-8').write(head + '\n'.join(b) + tail)
print('ok')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
