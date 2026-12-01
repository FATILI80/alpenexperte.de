#!/usr/bin/env python3
"""English guide: Spitzingsee & Obere Firstalm -> content/en/index.html
Only facts already verified on the German pages; sources linked."""
import sys, os, re
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB, FIG

os.makedirs('content/en', exist_ok=True)
q = Q('As of 30 November 2026. Prices, timetables and rules can change – check the linked sources before you go.')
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

b.append(H2('gravel', '🚴 Gravel and mountain biking'))
b.append(P('71 gravel tours and corridors start at the Firstalm – into Bavaria, across the border into Tyrol and four long tours to Italy. Every calculated tour has a GPX file. <a href="/gravel.html">To the gravel tours (German) →</a>'))
b.append(BOX(f'<strong>Bavaria vs. Tyrol – the rules are opposite:</strong> In Bavaria you may cycle on private paths in the countryside as long as they are suitable.{BNS} In Austria, cycling on forest roads is generally forbidden unless the owner allows it.{BML} Tyrol opens about 630 official routes from 1 April to 31 October.{TIR} Check your route on radrouting.tirol before crossing the border.{RR} <a href="/content/gravel/rechtslage-bayern-tirol.html">More (German) →</a>', '#e8f5e9', '#2e7d32'))

b.append(H2('winter', '🛷 Winter'))
b.append(P('The access road to the Firstalm doubles as a floodlit toboggan run of about 2.5 km; in the evening you can toboggan by moonlight until 10.30 pm. Sledge hire at the hut costs 7 €. Tobogganing outside opening hours is not allowed while the run is groomed. Current status: <a href="https://mondscheinrodeln.de/" target="_blank" rel="noopener">mondscheinrodeln.de</a>. When walking up, keep to the edge of the run. <a href="/content/winter/firstalm-rodelbahn.html">Toboggan run (German) →</a>'))

b.append(H2('dogs', '🐕 Dogs and cows'))
b.append(P(f'Mother cows defend their calves and see dogs as predators. Keep your dog on a short lead on alpine pastures, avoid cows with calves – and if a cow attacks, let the dog off the lead at once.{COW} In Tyrol a short lead on alpine pastures is mandatory during the grazing season. <a href="/content/wandern/mit-hund.html">Dog rules for Bavaria and Tyrol (German) →</a>'))

b.append(H2('safety', '🆘 Emergency'))
b.append(UL(['Emergency number in Germany and Austria: <strong>112</strong>.', 'Check the avalanche bulletin for the Bavarian Alps in winter: <a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">lawinenwarndienst.bayern.de</a>.', 'It gets dark early: in December around 5 pm at the Firstalm. <a href="/content/sternenhimmel/sonne-licht.html">Sunrise and sunset times →</a>']))
b.append(q.liste())

seite('content/en/index.html',
      'Spitzingsee & Obere Firstalm – English guide',
      '🇬🇧 Spitzingsee & Obere Firstalm – the English guide',
      'Getting there without a car, staying at the hut, hiking and gravel tours from the door, and the rules that differ between Bavaria and Tyrol – the essentials in English, with sources.',
      FIG('obere-firstalm-terrasse.jpg', 'Terrace of the Obere Firstalm', 'The Obere Firstalm (1,375 m) above the Spitzingsattel.'),
      [('where', '📍 Where'), ('getting', '🚆 Getting there'), ('stay', '🛏 Stay'), ('hiking', '🥾 Hiking'), ('gravel', '🚴 Gravel'), ('winter', '🛷 Winter'), ('dogs', '🐕 Dogs'), ('safety', '🆘 Emergency'), ('quellen', '📚 Sources')],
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
