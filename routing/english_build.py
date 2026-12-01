#!/usr/bin/env python3
"""English guide: Spitzingsee & Obere Firstalm -> content/en/index.html
Only facts already verified on the German pages; sources linked."""
import sys, os, re
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG

os.makedirs('content/en', exist_ok=True)
q = Q('As of 1 December 2026. Prices, timetables and rules can change – check the linked sources before you go.')
FA = q('firstalm.de – rooms, prices and notes (29 Nov 2026)', 'https://www.firstalm.de/')
MVV = q('MVV – Munich transport and tariff association (district of Miesbach since 10 Dec 2023)', 'https://www.mvv-muenchen.de/')
BRB = q('Bayerische Regiobahn (BRB) – RB 55 Munich – Schliersee – Fischhausen-Neuhaus', 'https://www.brb.de/')
BNS = q('Bavarian Nature Conservation Act, Art. 28 – use of paths (in German)', 'https://www.gesetze-bayern.de/Content/Document/BayNatSchG-28')
BML = q('Austrian Ministry of Agriculture: Is cycling or mountain biking allowed in forests?', 'https://www.bmluk.gv.at/en/topics/forests/forests-and-leisure/behaviour-in-the-forest/is-cycling-or-mountainbiking-allowed-in-forests.html')
TIR = q('Land Tirol press release: 630 official MTB routes, open 1 April – 31 October (in German)', 'https://www.tirol.gv.at/presse/meldungen/meldung/mountainbike-saison-startet-mit-erhoehter-abgeltung-fuer-wegehalter/')
RR = q('radrouting.tirol – official Tyrolean route network', 'https://radrouting.tirol/')
COW = q('Austrian Ministry of Agriculture: 10 rules for dealing with grazing cattle (in German)', 'https://www.bmluk.gv.at/service/presse/landwirtschaft/2025/10-regeln-fuer-sicheren-umgang-mit-weidevieh-auf-almen-beachten.html')

b = []
b.append(BOX('<strong>Transparency:</strong> I live and work at the Obere Firstalm. Links to the Firstalm are not affiliate links – you book directly with the hut. Most detail pages on this site are in German; this page sums up the essentials in English.', '#fff7ed', '#ef6c00'))

b.append(H2('where', '📍 Where is it?'))
b.append(P('The Obere Firstalm (1,375 m) is a mountain inn above the Spitzingsattel pass, about an hour south-east of Munich in the Mangfall Mountains (district of Miesbach, Upper Bavaria). The lake Spitzingsee lies just below the pass. All tours on this site start at the Firstalm.'))

b.append(H2('getting', '🚆 Getting there'))
b.append(UL([
    f'<strong>By train and bus:</strong> BRB regional train RB 55 from Munich Central Station to Schliersee or Fischhausen-Neuhaus,{BRB} then bus 362 to the stop „Spitzingsattel“. Since December 2023 the whole district is part of the Munich MVV tariff – one ticket for train and bus.{MVV}',
    'From the Spitzingsattel it is about 40 minutes and 246 m of ascent on foot to the Obere Firstalm. <strong>Day visitors cannot drive up to the hut.</strong> Overnight guests may drive from May to October via the Kurvenlift car park, past the HVB hut, to the Untere Firstalm (about 200 m below).',
    'By car: A8 Munich – Salzburg, exit Weyarn or Irschenberg, then via Schliersee to the Spitzingsattel. Parking at the pass: about 8 € per day (Nov 2026). In winter, snow chains are recommended.',
    '<a href="/anreise.html">Full details in German: Anreise &amp; Parken →</a>',
]))

b.append(H2('stay', '🛏 Staying at the Obere Firstalm', 'Book directly – the Firstalm is not on booking platforms.'))
b.append(TAB(['Room', 'Price per night', 'Notes'], [
    ['Double room', '159 € incl. breakfast', '30 % off when used as a single room'],
    ['Four-bed / family room', 'from 163 € incl. breakfast for 2', 'each extra adult 51.50 €, each extra child 33 €'],
    ['Holiday flat (Untere Firstalm, ~200 m below)', 'from 110 € for 2', '1 bedroom with double bed, kitchen-living room, shower/WC; extra adult 20 €, child 15 €'],
]))
b.append(P(f'Plus local tourist tax of 2 € per adult and 1 € per child per night. Dogs: 15 € per night. Rooms have shower/WC, TV and Wi-Fi. Kitchen open daily until 9 pm. Rooms are not let for stag or hen parties.{FA}'))
b.append(P(f'<strong>Events:</strong> a renovated meeting room for up to 25 people (projector, screen, flipchart, pinboard, Wi-Fi), groups up to 50 in separate dining rooms; company events, weddings, Christmas parties and hut evenings with music – organised by the Firstalm on request.{FA}'))
b.append(P('<a href="https://www.firstalm.de/" target="_blank" rel="noopener"><strong>Book on firstalm.de</strong></a> · phone +49 8026 7302 · info@firstalm.de'))

b.append(H2('hiking', '🥾 Hiking'))
b.append(P('Our hiking page lists 35 round trips from the Firstalm, each with a map and a <strong>GPX download</strong>. Walking times follow the German Alpine Club formula (4 km/h, 300 m/h up, 500 m/h down, no breaks) – deliberately cautious. Tracks are calculated with BRouter, not recorded with GPS. <a href="/content/wandern/index.html">To the hiking tours (German) →</a>'))

b.append(P('<strong>Five classics straight from the door</strong> (times without breaks):'))
b.append(TAB(['Tour', 'Distance', 'Ascent', 'Time'], [
    ['<a href="/content/wandern/touren/w26.html">Stümpfling (1,506 m) &amp; Suttenstein</a>', '3.4 km', '237 m', 'approx. 1:40 h'],
    ['<a href="/content/wandern/touren/w02.html">Bodenschneid (1,669 m)</a>', '3.4 km', '296 m', 'approx. 2:00 h'],
    ['<a href="/content/wandern/touren/w01.html">Brecherspitz (1,683 m)</a>', '3.6 km', '373 m', 'approx. 2:25 h'],
    ['<a href="/content/wandern/touren/w05.html">Spitzingsee lake loop &amp; Wurzhütte</a>', '8.2 km', '281 m', 'approx. 2:50 h'],
    ['<a href="/content/wandern/touren/w23.html">Rotwand (1,884 m) via Rotwandhaus</a>', '18.6 km', '1,129 m', 'approx. 8:20 h'],
]))
b.append(P('One-way walks down to a train or bus stop are also listed, e.g. <a href="/content/wandern/touren/w29.html">Firstalm → Bodenschneidhaus → Neuhaus station</a> (7.0 km, approx. 2:40 h). Tour pages are in German, but the map, elevation profile and GPX work in any language.'))

b.append(H2('huts', '🏠 Huts nearby'))
b.append(TAB(['Hut', 'Altitude', 'Note'], [
    ['Untere Firstalm', '1,318 m', '10 minutes below, in the middle of the ski area, no overnight stay'],
    ['Bodenschneidhaus', '1,365 m', 'on the Bodenschneid side, about 45 minutes'],
    ['Albert-Link-Hütte', '1,053 m', 'Alpine Club hut in the Valepp valley'],
    ['Schönfeldhütte', '1,410 m', 'on the way to Jägerkamp and Rotwand'],
    ['Rotwandhaus', '1,737 m', 'just below the Rotwand summit'],
]))
b.append(P('<a href="/huetten.html">All 50+ huts with filters (German) →</a>'))
b.append(H2('gravel', '🚴 Gravel and mountain biking'))
b.append(P('71 gravel tours and corridors start at the Firstalm – into Bavaria, across the border into Tyrol and four long tours to Italy. Every calculated tour has a GPX file. <a href="/gravel.html">To the gravel tours (German) →</a>'))
b.append(BOX(f'<strong>Bavaria vs. Tyrol – the rules are opposite:</strong> In Bavaria you may cycle on private paths in the countryside as long as they are suitable.{BNS} In Austria, cycling on forest roads is generally forbidden unless the owner allows it.{BML} Tyrol opens about 630 official routes from 1 April to 31 October.{TIR} Check your route on radrouting.tirol before crossing the border.{RR} <a href="/content/gravel/rechtslage-bayern-tirol.html">More (German) →</a>', '#e8f5e9', '#2e7d32'))

b.append(H2('winter', '🛷 Winter'))
b.append(P('The access road to the Firstalm doubles as a floodlit toboggan run of about 2.5 km; in the evening you can toboggan by moonlight until 10.30 pm. Sledge hire at the hut costs 7 €. Tobogganing outside opening hours is not allowed while the run is groomed. Current status: <a href="https://mondscheinrodeln.de/" target="_blank" rel="noopener">mondscheinrodeln.de</a>. When walking up, keep to the edge of the run. <a href="/content/winter/firstalm-rodelbahn.html">Toboggan run (German) →</a>'))

b.append(UL([
    'At the Obere Firstalm there are about <strong>1,000 sledges</strong> for hire – they do not run out even on busy days. Tickets from the staff at the till or at two QR self-service machines (at the sledge hand-out and on the sun terrace). (Information from the hut, 1 Dec 2026)',
    'Weekends with good snow are busy and the atmosphere is great; weekdays are quieter.',
    'More toboggan runs in the region – Hirschberg, Wallberg, Blomberg, Rotwand and across the border in Tyrol – with difficulty, length and mini maps: <a href="/content/winter/rodeln-familie.html">Rodelbahnen (German) →</a>',
]))
b.append(H2('dogs', '🐕 Dogs and cows'))
b.append(P(f'Mother cows defend their calves and see dogs as predators. Keep your dog on a short lead on alpine pastures, avoid cows with calves – and if a cow attacks, let the dog off the lead at once.{COW} In Tyrol a short lead on alpine pastures is mandatory during the grazing season. <a href="/content/wandern/mit-hund.html">Dog rules for Bavaria and Tyrol (German) →</a>'))

b.append(P('Dogs are welcome at the Obere Firstalm – there is always water and a treat for them.'))

b.append(H2('food', '🍽 Eating in the valley – my tips'))
b.append(UL([
    '<strong>Ratskeller Schliersee</strong> (Augustiner beer) – my favourite inn in the valley; <strong>Schlierseer Glöckerl</strong>, Seestraße – highly recommended.',
    '<strong>Bräustüberl Tegernsee</strong> – the best potato salad and roast chicken far and wide, worth the trip.',
    '<strong>Klosterstüberl Fischbachau</strong> – Augustiner inn with a vaulted dining room; <strong>Klosterhof zur Post</strong>, Bayrischzell – the best spare ribs.',
    '<strong>Kebap am See</strong>, Rottach-Egern (Tegernsee) – new döner restaurant with real veal. Highly recommended.',
    '<strong>Pizzeria Pinocchio</strong>, Hausham; <strong>Zum Griechen</strong>, Hausham (Greek); <strong>Miesbacher Obst &amp; Gemüse &amp; Feinkost</strong>, Miesbach – a greengrocer with excellent döner and pide.',
    '<strong>Bäckerei Gritscher</strong>, Josefsthal near Neuhaus – the best cheesecake and mandarin-sour-cream cake.',
    '<strong>Sapori Italiani</strong>, Neuhaus – pizzeria; <strong>Aqua Bistro &amp; Bar</strong>, Schliersee.',
    '<strong>M1 food &amp; drinks</strong>, Schliersee – food, drinks and a party in the evening.',
    '<strong>Spinnradl</strong> at the Spitzingsee – the legendary disco, worth the trip.',
    'Supermarkets: REWE in Neuhaus, EDEKA and Netto in Schliersee; sports shop: Intersport Schliersee.',
]))
b.append(P('<a href="/restaurants.html">Addresses and more places (German) →</a>'))

b.append(H2('history', '📜 A bit of history'))
b.append(P('The name comes from the roof-ridge (German <em>First</em>) shape of the Bodenschneid above the pasture. Old postcards call the house the „Unterkunftshaus Obere Firstalm“; the Firstalm ski carnival, one of the oldest in Upper Bavaria, began between 1925 and 1930 (the sources differ). In 2018 the hut was renovated from the ground up instead of being replaced. <a href="/content/kultur_geschichte/firstalm-geschichte.html">Full history with sources (German) →</a>'))
b.append(H2('safety', '🆘 Emergency'))
b.append(UL(['Emergency number in Germany and Austria: <strong>112</strong>.', 'Check the avalanche bulletin for the Bavarian Alps in winter: <a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">lawinenwarndienst.bayern.de</a>.', 'It gets dark early: in December around 5 pm at the Firstalm. <a href="/content/sternenhimmel/sonne-licht.html">Sunrise and sunset times →</a>']))
b.append(q.liste())

seite('content/en/index.html',
      'Spitzingsee & Obere Firstalm – English guide',
      '🇬🇧 Spitzingsee & Obere Firstalm – the English guide',
      'Getting there without a car, staying at the hut, hiking and gravel tours from the door, and the rules that differ between Bavaria and Tyrol – the essentials in English, with sources.',
      FIG('obere-firstalm-terrasse.jpg', 'Terrace of the Obere Firstalm', 'The Obere Firstalm (1,375 m) above the Spitzingsattel.'),
      [('where', '📍 Where'), ('getting', '🚆 Getting there'), ('stay', '🛏 Stay'), ('hiking', '🥾 Hiking'), ('huts', '🏠 Huts'), ('gravel', '🚴 Gravel'), ('winter', '🛷 Winter'), ('dogs', '🐕 Dogs'), ('food', '🍽 Food'), ('history', '📜 History'), ('safety', '🆘 Emergency'), ('quellen', '📚 Sources')],
      ''.join(b),
      'English guide to Spitzingsee and the Obere Firstalm (1,375 m): train and bus from Munich, room prices and direct booking, 35 hikes and 71 gravel tours with GPX, Bavaria vs. Tyrol cycling rules.',
      'English guide', 'More: <a href="/content/uebernachten/index.html">Übernachten (German)</a> · <a href="/gravel.html">Gravel</a> · <a href="/content/wandern/index.html">Wandern</a>')

p = 'content/en/index.html'
s = open(p, encoding='utf-8').read()
s = re.sub(r'<html lang="de"', '<html lang="en"', s, count=1)
s = s.replace('📚 Quellen</h2>', '📚 Sources</h2>')
s = s.replace('<a href="/">Home</a> › ', '<a href="/">alpenexperte.de</a> › ')
open(p, 'w', encoding='utf-8').write(s)
print('lang en ok' if 'lang="en"' in s else 'lang?')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
