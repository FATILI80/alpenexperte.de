#!/usr/bin/env python3
"""Baut den Inhalt von content/winter/index.html neu (Gravel-Schema: Sprungmenü, Bildkarten, Quellen).
Kopf und Footer der Seite bleiben erhalten. Alle Zahlen mit Quelle."""
import re, html
F='content/winter/index.html'
E=lambda t: html.escape(t, quote=False)

KAPITEL=[
 ('k-live','❄️ Heute &amp; live','Ampel, Messwerte Brecherspitz, Schneefallgrenze, Neuschnee, Föhn, bester Tag, Schneehöhen, Countdown',['heute','wetter-plus','countdown'],True),
 ('k-rechner','🧮 Rechner für den Wintertag','Kälte, Aufstieg, Umkehrzeit, Packliste, Hütten heute, Rodelwetter',['rechner'],False),
 ('k-touren','🎿 Touren, Pisten &amp; Loipen','Skitouren, Schneeschuh, Rodeln, Skigebiet, Langlauf',['skitouren','schneeschuh','rodeln','skigebiet','langlauf'],False),
 ('k-erleben','🦌 Erleben &amp; Natur','Schaufütterung, Ruhezeiten der Wildtiere, Spuren bestimmen, Abendhimmel, Fotolicht',['schaufuetterung','ruhezeiten','spuren','winterhimmel','fotolicht'],False),
 ('k-familie','⛄ Familie &amp; Winterabend','Winterabend planen, Schneemann-Rechner, Winter-Bingo',['abendplan','familie','bingo'],False),
 ('k-alltag','🧰 Winter-Alltag','Schneelast, Handy-Akku in der Kälte, Wachs-Wahl',['alltag'],False),
 ('k-labor','🔬 Winter-Labor','Schneekristall, Kunstschnee, Carving, Schneeschuh, Rodel-Physik, Rodelbahnen, Schneewinter',['labor'],False),
 ('k-sicher','⚠️ Sicherheit &amp; Ausrüstung','Kälte-Notfall, Hangneigung, Schneedecke, Lawine und Notruf, Ausrüstung',['notfallkarte','lawinenwissen','lawine','ausruestung','mehr'],False),
]
NAV=[('#'+k[0],k[1].replace('&amp;','&')) for k in KAPITEL]+[('#quellen','📚 Quellen')]

def card(img, alt, kopf, titel, text, href):
    return (f'<a href="{href}" style="display:block;background:#fff;border:1px solid #2e7d32;border-radius:12px;overflow:hidden;text-decoration:none;color:#0f2942;">'
            f'<img src="/images/{img}" alt="{E(alt)}" loading="lazy" style="width:100%;height:150px;object-fit:cover;display:block;">'
            f'<div style="padding:12px 14px;"><div style="font-size:.8rem;color:#1d4ed8;font-weight:700;">{E(kopf)}</div>'
            f'<h3 style="margin:4px 0 6px;color:#14532d;font-size:1.05rem;">{E(titel)}</h3>'
            f'<p style="margin:0;font-size:.9rem;line-height:1.45;">{E(text)}</p>'
            '<span style="display:inline-block;margin-top:8px;color:#14532d;font-weight:700;font-size:.88rem;">Tour ansehen →</span></div></a>')

GRID='<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;">'
H2=lambda id_,t: f'<h2 id="{id_}" style="color:#14532d;margin:34px 0 10px;scroll-margin-top:140px;">{t}</h2>'
P=lambda t: f'<p style="color:#1f2933;line-height:1.6;">{t}</p>'

ski=[card('rotwand-ausblick-im-winter.jpg','Rotwand im Winter','1.884 m · ca. 800 Hm direkt · Reibn 1.200–1.300 Hm · mittel','Rotwand & Rotwand-Reibn',
          'Über die Forststraße zum Rotwandhaus – oder die große Runde über Auerspitz und Miesingsattel.','/content/winter/skitouren/rotwand.html'),
     card('AusblickWinterunterfirst.jpg','Verschneite Hänge am Taubenstein','1.692 m · ca. 600 Hm · leicht','Taubenstein',
          'Auf der stillgelegten Taubenstein-Piste zum Sattel; der Gipfel ist ein kurzer Felsaufbau.','/content/winter/skitouren/taubenstein.html'),
     card('AusblickWinterunterfirst.jpg','Winterblick von der Unteren Firstalm','ca. 1.630 m Westgipfel · ca. 500 Hm · leicht','Brecherspitz-Westgipfel',
          'Die kurze Tour über Untere und Obere Firstalm – ab unserer Alm nur rund 255 Hm.','/content/winter/skitouren/brecherspitz.html'),
     card('winter-1.jpeg','Winterwald','1.669 m · 560–810 Hm · mittel bis steil','Bodenschneid',
          'Klassisch von Neuhaus übers Bodenschneidhaus oder steil über Firstalm und Bital.','/content/winter/skitouren/bodenschneid.html')]
schuh=[card('rotwand-ausblick-im-winter.jpg','Schneeschuhwanderer','ca. 3 km · 20–30 Hm · 1 h · leicht','Spitzingsee-Runde',
            'Flach um den See, gut mit Kindern – Schneeschuhe nur nach viel Neuschnee nötig.','/content/winter/schneeschuh/spitzingsee-runde.html'),
       card('rodelpiste.jpg','Weg zur Oberen Firstalm','ca. 250 Hm · 45 min · leicht','Obere Firstalm',
            'Vom Spitzingsattel auf dem Trautweinweg – Verlängerung zum Brecherspitz-Westgipfel möglich.','/content/winter/schneeschuh/firstalm.html'),
       card('rotwandhaus-winter.jpg','Rotwandhaus im Winter','660 Hm Rotwandhaus · 800 Hm Gipfel · 2:30–2:45 h','Rotwand im Winter',
            'Breite, meist gespurte Forststraße zum Rotwandhaus, zum Gipfel deutlich anspruchsvoller.','/content/winter/schneeschuh/rotwand.html')]

LAW=('<div style="background:#fef2f2;border-left:5px solid #b91c1c;padding:16px 18px;border-radius:10px;color:#1f2933;">'
     '<p style="margin:0 0 8px;"><strong style="color:#991b1b;">Kein Hang ist „lawinensicher“.</strong> Der Lawinenlagebericht für die Bayerischen Alpen erscheint im Winter täglich um 18 Uhr und gilt als Prognose für die nächsten 24 Stunden – er ersetzt nicht die eigene Einschätzung vor Ort.</p>'
     '<ul style="margin:0 0 8px 18px;line-height:1.6;"><li>LVS-Gerät (eingeschaltet), Sonde und Schaufel bei jeder Skitour und jeder Schneeschuhtour abseits geräumter Wege.</li>'
     '<li>Notruf: <strong>112</strong> – die Leitstelle alarmiert die Bergwacht. (Die 140 ist der Alpin-Notruf in Österreich.)</li>'
     '<li>Notfall-App <strong>SOS EU ALP</strong>: übermittelt beim Notruf den GPS-Standort an die Leitstelle in Bayern, Tirol oder Südtirol.</li></ul>'
     '<p style="margin:0;"><a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">→ Lawinenwarndienst Bayern</a> · '
     '<a href="/content/winter/lawinenkunde-grundlagen.html">Lawinenkunde-Grundlagen</a> · <a href="/content/winter/wildschutzgebiete.html"><strong>Wildschutzgebiete: Betretungsverbot 1.12.–14.7.</strong></a></p></div>')

SKIG=[('Höhe','983–1.570 m'),('Lifte','10 Bahnen und Lifte (manche Portale zählen 11)'),
      ('Pisten','je nach Quelle 14–20 km (schneehoehen.de 14,2 km, planetoutdoor 14,7 km, wetteronline 20 km)'),
      ('Bereiche','Spitzingsee/Firstalm, Stümpfling, Roßkopf, Sutten (Tegernseer Seite)'),
      ('Bahnen','zwei kuppelbare 4er-Sesselbahnen mit Wetterschutzhauben auf den Stümpfling – von Spitzingsee und vom Tegernseer Tal (Sutten)'),
      ('Taubenstein','Skibetrieb 2015 eingestellt, heute Tourengebiet'),
      ('Tageskarte','51 € Erwachsene (laut skiresort.info / schneehoehen.de – aktuellen Preis beim Betreiber prüfen)')]
tab='<table style="width:100%;border-collapse:collapse;font-size:.95rem;margin:8px 0;">'+''.join(
    f'<tr><th style="text-align:left;padding:7px 10px;border-bottom:1px solid #e5e7eb;width:28%;color:#14532d;vertical-align:top;">{E(k)}</th><td style="padding:7px 10px;border-bottom:1px solid #e5e7eb;color:#1f2933;">{E(v)}</td></tr>' for k,v in SKIG)+'</table>'

QUELLEN=[('Bayerische Staatsforsten – Schaufütterung Spitzingsee (Faltblatt, PDF)','https://www.baysf.de/system/files/doc/schaufuetterung-spitzingsee.pdf'),('skiresort.info – Skigebiet Spitzingsee-Tegernsee','https://www.skiresort.info/ski-resort/spitzingsee-tegernsee'),
 ('skiresort.info – Taubensteinbahn, geschlossen 2015','https://skiresort.info/ski-resort/spitzingsee-tegernsee/ski-lifts/l1847'),
 ('muenchen.de – Skigebiet Spitzingsee: zehn Bahnen und Lifte','https://www.muenchen.de/freizeit/skigebiete/skigebiet-spitzingsee'),
 ('wetteronline.de – Spitzingsee-Tegernsee: 983–1.570 m, 10 Lifte, 20 km','https://www.wetteronline.de/schneehoehen-gebiet/deutschland/bayerische-voralpen-spitzingsee-tegernsee'),
 ('schneehoehen.de – Spitzingsee-Tegernsee: 14,2 km Pisten','https://www.schneehoehen.de/skigebiete/info/spitzingsee-stuempfling-taubenstein'),
 ('planetoutdoor.de – Pistenplan 14,7 km','https://planetoutdoor.de/wissen/winterwissen/skigebiet-spitzingsee-tegernsee'),
 ('destination.one / Alpenregion Tegernsee Schliersee – Valepper-Almen-Loipe 6,5 km','https://web.destination.one/en/tour/valepper-almen-trails'),
 ('skiresort.info – Langlauf an den Valepper Almen, Langlaufzentrum an der Albert-Link-Hütte','https://www.skiresort.info/ski-resort/spitzingsee-tegernsee/test-result/cross-country'),
 ('snowtrex – rund 33 km Loipen um Schliersee und Spitzingsee','https://snowtrex.co.uk/germany/schliersee/cross-country.html'),
 ('hoehenrausch.de – Winterwandern und Rodeln an der Oberen Firstalm','https://www.hoehenrausch.de/wandern/kinder/obere-firstalm'),
 ('hoehenrausch.de – Rotwandhaus: Forstweg nicht als Rodelbahn präpariert','https://www.hoehenrausch.de/wandern/rodeln/rotwandhaus-spitzingsee'),
 ('alpinwelt 1/24 – Lagebericht täglich 18 Uhr (Lawinenwarndienst Bayern, PDF)','https://lawinenwarndienst.bayern.de/wp-content/uploads/2024/03/Beitrag_alpinwelt_01-24_Reisner.pdf'),
 ('DAV – Notfall-App SOS EU ALP','https://www.alpenverein.de/artikel/notfall-app-sos-eu-alp_69098d79-169b-40df-8bca-daa419eeced6'),
 ('DAV – Notrufnummern in den Alpen (112, Österreich 140)','https://www.alpenverein.de/services/dav-services/gut-informiert-in-den-bergen-unterwegs-notruf-und-rettung-in-den-alpen_aid_10705.html')]

HEUTE=('<section id="heute" style="scroll-margin-top:140px;margin:22px 0 8px;">'
 '<div style="position:relative;overflow:hidden;background:linear-gradient(135deg,#0c4a6e,#1e3a8a 60%,#312e81);border-radius:16px;padding:20px 20px 16px;color:#fff;">'
 '<canvas id="wh-flocken" aria-hidden="true" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;"></canvas>'
 '<h2 style="position:relative;margin:0 0 6px;color:#fff;">❄️ Heute am Spitzing</h2>'
 '<p style="position:relative;margin:0;color:#e0f2fe;">Rodeln, Winterwandern oder Skitour? Live aus dem Wettermodell für drei Höhen: Schliersee (784 m), unsere Obere Firstalm (1.375 m) und die Rotwand (1.884 m).</p></div>'
 '<div id="winter-heute" style="margin-top:12px;">'
 '<p id="wh-status" style="font-size:.85rem;color:#475569;margin:0 0 10px;">Lade Modelldaten …</p>'
 '<div id="wh-ampel" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;"></div>'
 '<h3 style="color:#0c4a6e;margin:20px 0 8px;">📡 Gemessen am Brecherspitz – jetzt</h3><div id="wh-mess"><p style="font-size:.9rem;">Lade Messwerte …</p></div>'
 '<h3 style="color:#0c4a6e;margin:20px 0 8px;">📅 Heute, morgen oder übermorgen?</h3><div id="wh-drei"></div>'
 '<h3 style="color:#0c4a6e;margin:22px 0 8px;">🌨️ Schnee oder Regen? Die Schneefallgrenze heute</h3><div id="wh-grenze"></div>'
 '<h3 style="color:#0c4a6e;margin:22px 0 8px;">📊 Neuschnee in den nächsten 7 Tagen</h3><div id="wh-neuschnee"></div>'
 '<h3 style="color:#0c4a6e;margin:22px 0 8px;">🔁 Inversions-Check: oben Sonne, unten Nebel?</h3>'
 '<p style="margin:0 0 8px;color:#1f2933;">Im Winter liegt oft kalte Luft im Tal, während es an der Alm milder und sonnig ist. Hier siehst du die Temperatur jetzt in drei Höhen.</p><div id="wh-inversion"></div>'
 '<details style="margin-top:14px;background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:10px 14px;"><summary style="cursor:pointer;font-weight:700;">Wie die Ampel rechnet (Faustregeln)</summary>'
 '<ul style="font-size:.9rem;line-height:1.6;margin:8px 0 0;">'
 '<li><strong>Rodeln:</strong> rot unter 10 cm Schnee an der Firstalm, gelb unter 20 cm, bei Regen ab 1 mm, ab 5 °C oder Böen ab 60 km/h.</li>'
 '<li><strong>Winterwandern &amp; Schneeschuh:</strong> gelb bei Böen ab 50 km/h, Regen ab 3 mm, ab 15 cm Neuschnee oder gefühlt −15 °C; rot bei Böen ab 70 km/h.</li>'
 '<li><strong>Skitour:</strong> Schnee und Wind am Rotwandgipfel; rot unter 30 cm Schnee oder bei Böen ab 70 km/h. Nie grün – über Lawinengefahr entscheidet allein der <a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">Lawinenwarndienst Bayern</a>.</li>'
 '<li>Schneehöhen sind <strong>Modellwerte</strong>, keine Messung. Ob die Bahn präpariert und der Lift offen ist, steht bei den <a href="https://www.alpenbahnen-spitzingsee.de" target="_blank" rel="noopener">Alpenbahnen Spitzingsee</a>.</li>'
 '<li>Schneefallgrenze: wenn das Modell keine liefert, schätzen wir sie 250 m unter der Nullgradgrenze – Wetterdienste nennen dafür meist 200 bis 300 m, bei trockener Luft auch mehr.</li>'
 '<li>Inversion: „Normal“ heißt rund 0,65 °C Abkühlung je 100 Höhenmeter.</li>'
 '</ul><p style="font-size:.82rem;color:#475569;margin:6px 0 0;">Die Grenzwerte sind unsere eigenen Faustregeln aus dem Alltag an der Alm, keine amtliche Einstufung.</p></details>'
 '</div><script src="/js/winter-heute.js?v=20261211b" defer></script></section>')

import json as _json, winter_huetten_daten as _whd
_HD=_json.dumps(_whd.lade(), ensure_ascii=False).replace('</','<\\/')
FELD='padding:8px 10px;border:1px solid #94a3b8;border-radius:8px;font-size:1rem;width:100%;box-sizing:border-box;'
LBL='display:block;font-size:.85rem;font-weight:700;color:#334155;margin-bottom:4px;'
KASTEN='background:#fff;border:1px solid #cbd5e1;border-radius:14px;padding:16px;box-shadow:0 2px 8px rgba(15,23,42,.06);'
def feld(id_,lbl,typ='number',wert='',extra=''): return f'<label style="{LBL}" for="{id_}">{lbl}</label><input id="{id_}" type="{typ}" value="{wert}" {extra} style="{FELD}">'
RECHNER=('<section id="rechner" style="scroll-margin-top:140px;">'+H2('rechner-titel','🧮 Rechner für den Wintertag')+
 P('Alles rechnet direkt in deinem Browser. Die Formeln und Quellen stehen jeweils darunter.')+
 '<style>body.nur-packliste *{visibility:hidden}body.nur-packliste #p-box,body.nur-packliste #p-box *{visibility:visible}body.nur-packliste #p-box{position:absolute;left:0;top:0;width:100%}'
 '#k-bar{height:14px;border-radius:7px;background:linear-gradient(90deg,#7f1d1d 0%,#dc2626 11%,#ea580c 23%,#ca8a04 42%,#16a34a 69%,#16a34a 100%);position:relative;margin:10px 0 4px}'
 '#k-pfeil{position:absolute;top:-6px;width:14px;height:26px;border-radius:4px;background:#0f172a;border:2px solid #fff;transition:left .3s}</style>'
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;">'
 # Kälte
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#1e3a8a;">🥶 Kälte-Rechner</h3>'
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">'
 '<div>'+feld('k-temp','Temperatur (°C)',wert='-8',extra='step="1"')+'</div><div>'+feld('k-wind','Wind (km/h)',wert='30',extra='step="1" min="0"')+'</div></div>'
 '<button type="button" id="k-jetzt" style="margin-top:8px;padding:7px 12px;border:0;border-radius:8px;background:#1e3a8a;color:#fff;font-weight:700;cursor:pointer;">Jetzt an der Firstalm übernehmen</button>'
 '<div id="k-bar"><div id="k-pfeil"></div></div><div style="display:flex;justify-content:space-between;font-size:.72rem;color:#64748b;"><span>−55</span><span>−40</span><span>−28</span><span>−10</span><span>+10 °C</span></div>'
 '<div id="k-out" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Windchill-Formel des kanadischen Wetterdienstes und des US-Wetterdienstes (2001), gültig bis 10 °C und ab 4,8 km/h Wind. Risikostufen nach Environment Canada. Sonne kann die Kälte deutlich abmildern.</p></div>'
 # Aufstieg
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#1e3a8a;">⛰️ Aufstiegs-Rechner</h3>'
 f'<label style="{LBL}" for="a-art">Unterwegs mit</label><select id="a-art" style="{FELD}"><option value="ski">Tourenski</option><option value="schuh">Schneeschuhen / zu Fuß</option></select>'
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px;"><div>'+feld('a-hm','Höhenmeter bergauf',wert='800',extra='min="0" step="10"')+'</div><div>'+feld('a-km','Strecke bis Gipfel (km)',wert='5',extra='min="0" step="0.5"')+'</div></div>'
 f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px;"><div><label style="{LBL}" for="a-tempo">Tempo</label><select id="a-tempo" style="{FELD}"><option value="0.8">gemütlich</option><option value="1" selected>normal (Richtwert)</option><option value="1.33">sportlich</option></select></div>'
 f'<div><label style="{LBL}" for="a-neu">Spur</label><select id="a-neu" style="{FELD}"><option value="0">gespurt</option><option value="1">etwas Neuschnee</option><option value="2">selbst spuren</option></select></div></div>'
 '<div id="a-out" style="margin-top:12px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Richtwerte: 300 Hm pro Stunde bergauf, dazu 4 km/h mit Ski oder 3 km/h mit Schneeschuhen; der kleinere Zeitwert zählt halb. Abfahrt mit Ski etwa ein Drittel der Aufstiegszeit, Abstieg zu Fuß 500 Hm pro Stunde. Pausen: 15 Minuten alle zwei Stunden plus 30 Minuten am Gipfel. Der Neuschnee-Zuschlag ist unsere eigene Schätzung.</p></div>'
 # Umkehrzeit
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#1e3a8a;">⏱️ Umkehrzeit-Rechner</h3>'
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;"><div>'+feld('u-datum','Datum','date')+'</div><div>'+feld('u-ab','Rückweg (Minuten)',wert='60',extra='min="0" step="5"')+'</div></div>'
 '<div style="margin-top:8px;">'+feld('u-puffer','Puffer (Minuten)',wert='30',extra='min="0" step="5"')+'</div>'
 '<label style="display:flex;gap:8px;align-items:center;margin-top:8px;font-size:.9rem;"><input type="checkbox" id="u-schatten" checked> Im Tal oder Nordhang: Sonne verschwindet etwa 30 Minuten früher</label>'
 '<div id="u-out" style="margin-top:10px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Sonnenzeiten für die Obere Firstalm, berechnet mit der Bibliothek astronomy-engine. Der Rückweg übernimmt automatisch den Wert aus dem Aufstiegs-Rechner, bis du selbst etwas einträgst. Die 30 Minuten Bergschatten sind eine grobe Annahme.</p></div>'
 '</div>'
 # Packliste
 f'<div id="p-box" style="{KASTEN}margin-top:14px;"><h3 style="margin:0 0 10px;color:#1e3a8a;">🎒 Winter-Packliste</h3>'
 f'<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;"><select id="p-art" style="{FELD}width:auto;"><option value="rodeln">Rodeln</option><option value="wandern" selected>Winterwandern</option><option value="schneeschuh">Schneeschuh</option><option value="ski">Skitour</option></select>'
 '<label style="display:flex;gap:6px;align-items:center;"><input type="checkbox" id="p-kalt"> unter −10 °C</label>'
 '<button type="button" id="p-druck" style="padding:7px 12px;border:0;border-radius:8px;background:#14532d;color:#fff;font-weight:700;cursor:pointer;">🖨️ Drucken</button>'
 '<button type="button" id="p-reset" style="padding:7px 12px;border:1px solid #94a3b8;border-radius:8px;background:#fff;cursor:pointer;">Haken zurücksetzen</button></div>'
 '<p id="p-stand" style="font-weight:700;color:#14532d;margin:10px 0 6px;"></p>'
 '<div id="p-liste" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:6px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Deine Haken merkt sich nur dein Browser auf diesem Gerät.</p></div>'
 # Hütten
 f'<div style="{KASTEN}margin-top:14px;"><h3 style="margin:0 0 10px;color:#1e3a8a;">🏠 Welche Hütte hat heute offen?</h3>'
 f'<div style="display:flex;flex-wrap:wrap;gap:10px;"><input type="date" id="h-datum" style="{FELD}width:auto;"><select id="h-bereich" style="{FELD}width:auto;"></select></div>'
 '<p id="h-stand" style="font-weight:700;color:#14532d;margin:10px 0 6px;"></p>'
 '<div id="h-liste" style="display:grid;gap:6px;max-height:460px;overflow-y:auto;padding-right:4px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Alle Hütten aus unserem <a href="/huetten.html">Hüttenführer</a>, die auch im Winter offen haben. Grundlage sind die dort genannten Ruhetage – Feiertage, Betriebsurlaub und Wetter kann der Rechner nicht kennen. Vorher anrufen.</p></div>'
 # Rodelwetter
 f'<div style="{KASTEN}margin-top:14px;"><h3 style="margin:0 0 10px;color:#1e3a8a;">🌙 Rodelwetter heute Abend an der Firstalm</h3>'
 '<div id="rodelwetter" style="line-height:1.6;"><div id="rw-mond">Mond wird berechnet …</div><button type="button" id="rw-laden" style="margin-top:8px;padding:8px 14px;border-radius:8px;border:0;background:#14532d;color:#fff;font-weight:700;cursor:pointer;">Wetter 17–22 Uhr laden</button><div id="rw-wetter" style="margin-top:8px;"></div></div>'
 '<p style="font-size:.85rem;margin:8px 0 0;">Mehr zur Bahn: <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn Obere Firstalm</a> · Wildtiere: <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete und offizielle Karten</a></p></div>'
 '<script>window.WINTER_HUETTEN='+_HD+';</script>'
 '<script src="/js/vendor/astronomy-2.1.19.min.js" defer></script><script src="/js/rodel-wetter.js?v=20261211" defer></script><script src="/js/winter-rechner.js?v=20261211" defer></script>'
 '</section>')

import ast as _ast
_src=open('routing/winter_info_build.py',encoding='utf-8').read()
_RF=_ast.literal_eval(_src[_src.index('RF={')+3:_src.index('\n}',_src.index('RF={'))+2])
_RB=_json.dumps([{'name':k,'km':a[0],'tal':a[1],'hm':a[2],'auf':a[3],'ab':a[4],'lift':a[5],'licht':a[6],'huette':a[7]} for k,a in _RF.items()],ensure_ascii=False)
def regler(id_,lbl,mn,mx,st,wert): return f'<label style="{LBL}" for="{id_}">{lbl}: <span id="{id_}-w" style="color:#1d4ed8;"></span></label><input type="range" id="{id_}" min="{mn}" max="{mx}" step="{st}" value="{wert}" style="width:100%;">'
LABOR=('<section id="labor" style="scroll-margin-top:140px;">'
 '<div style="background:linear-gradient(135deg,#312e81,#0f172a);border-radius:16px;padding:18px 20px;color:#fff;margin:34px 0 12px;"><h2 style="margin:0 0 6px;color:#fff;">🔬 Winter-Labor: Schneephysik zum Ausprobieren</h2>'
 '<p style="margin:0;color:#c7d2fe;">Schieberegler bewegen, Ergebnis sofort sehen. Die Physik dahinter steht unter jedem Versuch.</p></div>'
 '<style>.x-wachsen{transform-origin:center;animation:xw .9s ease-out}@keyframes xw{from{transform:scale(.2) rotate(-30deg);opacity:0}to{transform:none;opacity:1}}@media (prefers-reduced-motion:reduce){.x-wachsen{animation:none}}</style>'
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;">'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#312e81;">❄️ Schneekristall-Former</h3>'+regler('x-t','Temperatur in der Wolke',-35,0,1,-15)+regler('x-s','Luftfeuchte (Übersättigung)',0,2,1,2)+
 '<div id="x-grafik" style="margin-top:10px;"></div><div id="x-out" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Nach dem Morphologie-Diagramm von Nakaya, wie es der Physiker Kenneth Libbrecht (Caltech) beschreibt: Plättchen um −2 °C, Säulen und Nadeln um −5 °C, Plättchen und Sterne um −15 °C, Säulen unter −30 °C. Die Zeichnung ist vereinfacht.</p></div>'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#312e81;">🏭 Geht Kunstschnee? Die Feuchtkugel</h3>'+regler('b-t','Lufttemperatur',-15,6,1,-1)+regler('b-rh','Relative Luftfeuchte',10,100,5,80)+
 '<button type="button" id="b-jetzt" style="margin:6px 0;padding:7px 12px;border:0;border-radius:8px;background:#312e81;color:#fff;font-weight:700;cursor:pointer;">Jetzt an der Firstalm übernehmen</button>'
 '<div id="b-grafik"></div><div id="b-out" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Schneeerzeuger brauchen nicht nur Kälte, sondern trockene Luft: Verdunstung kühlt die Tropfen. Maß dafür ist die Feuchtkugeltemperatur – hier berechnet mit der Psychrometer-Gleichung und der Magnus-Formel für den Luftdruck auf 1.375 m. Laut Hersteller TechnoAlpin reichen bei 20 % Luftfeuchte schon +3 °C, bei 90 % braucht es −2 °C; um 0 °C Feuchtkugel schalten die meisten Anlagen ab (SLF). Unsere Farbstufen sind Richtwerte.</p></div>'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#312e81;">⛷️ Carving: Kräfte in der Kurve</h3>'+regler('c-v','Geschwindigkeit',10,90,1,40)+regler('c-r','Kurvenradius',5,40,1,14)+
 '<div id="c-grafik" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Schulphysik: Querbeschleunigung a = v²/r, Kurvenlage aus dem Verhältnis zur Erdbeschleunigung. Ein Slalomski hat oft einen Radius um 12–14 m. Reibung und Schnee bleiben außen vor.</p></div>'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#312e81;">🥾 Warum Schneeschuhe tragen</h3>'+regler('s-kg','Gewicht mit Rucksack',30,130,1,85)+
 '<div id="s-grafik" style="margin-top:8px;"></div><p id="s-out" style="margin:8px 0 0;"></p>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Druck = Gewichtskraft ÷ Auflagefläche, beim Gehen auf einem Fuß. Flächen grob geschätzt (Sohle ca. 300 cm², Schneeschuh ca. 1.000 cm², Tourenski ca. 1.600 cm²). Wie tief du wirklich einsinkst, hängt stark vom Schnee ab – die Grafik zeigt nur das Verhältnis.</p></div>'
 '</div>'
 f'<div style="{KASTEN}margin-top:14px;"><h3 style="margin:0 0 10px;color:#312e81;">🚀 Rodel-Physik: Wie schnell wird man?</h3>'
 f'<label style="{LBL}" for="rp-bahn">Bahn</label><select id="rp-bahn" style="{FELD}margin-bottom:8px;"></select>'
 +regler('rp-gef','Gefälle',3,40,1,12)+regler('rp-kg','Gewicht mit Rodel',20,130,1,80)+
 f'<label style="{LBL}" for="rp-mu">Untergrund</label><select id="rp-mu" style="{FELD}"><option value="0.02">hart / vereist</option><option value="0.05" selected>griffiger Schnee</option><option value="0.1">weicher, nasser Schnee</option></select>'
 '<div id="rp-out" style="margin-top:10px;"></div><div id="rp-grafik" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Hangabtrieb minus Reibung minus Luftwiderstand, ohne Bremsen und Kurven. Reibungszahlen als grobe Richtwerte (Physik-Lehrbücher nennen für Kufen und Ski auf Schnee Werte um 0,02–0,1), Luftwiderstand eines sitzenden Rodlers geschätzt (c<sub>w</sub>·A ≈ 0,4 m²). Das Gefälle der Bahnen ist ein Mittelwert.</p></div>'
 f'<div style="{KASTEN}margin-top:14px;"><h3 style="margin:0 0 10px;color:#312e81;">🛷 Rodelbahnen im Vergleich</h3>'
 f'<div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center;"><label><input type="checkbox" id="r-licht"> 💡 beleuchtet</label><label><input type="checkbox" id="r-lift"> 🚡 mit Lift</label>'
 f'<select id="r-sort" style="{FELD}width:auto;"><option value="km">längste zuerst</option><option value="hm">meiste Höhenmeter</option><option value="gef">steilste zuerst</option><option value="auf">kürzester Aufstieg</option></select></div>'
 '<div style="margin-top:8px;max-width:360px;">'+regler('r-auf','Aufstieg',20,140,10,140)+'</div>'
 '<p id="r-stand" style="font-weight:700;color:#312e81;margin:8px 0 4px;"></p><div id="r-liste" style="max-height:520px;overflow-y:auto;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Daten: rodelfuehrer.de, Übersicht „Rodelbahnen in Bayern und Österreich“ (Stand November 2026). Gefälle = Höhenmeter ÷ Länge, ein Mittelwert – einzelne Stellen sind steiler. Zustand und Betrieb vorher prüfen. Mehr auf <a href="/content/winter/rodeln-familie.html">Rodeln mit Familie</a>.</p></div>'
 f'<div style="{KASTEN}margin-top:14px;"><h3 style="margin:0 0 10px;color:#312e81;">📈 Schneewinter im Vergleich seit 2010</h3>'
 '<p style="margin:0 0 8px;">Wie viel Neuschnee fiel in den letzten Wintern an der Oberen Firstalm – und wie kalt war es? Lädt rund 16 Jahre Wetterarchiv.</p>'
 '<button type="button" id="w-laden" style="padding:8px 14px;border:0;border-radius:8px;background:#312e81;color:#fff;font-weight:700;cursor:pointer;">Archiv laden</button><div id="w-grafik" style="margin-top:10px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Daten: Open-Meteo Historical Weather API (ERA5-Reanalyse von Copernicus/ECMWF). Das Modellraster ist grob (rund 10–25 km), Berge werden geglättet – die Werte zeigen Jahr-zu-Jahr-Unterschiede, keine exakte Messung an der Alm.</p></div>'
 '<script>window.RODELBAHNEN='+_RB+';</script><script src="/js/winter-labor.js?v=20261211" defer></script><script src="/js/winter-plus.js?v=20261211" defer></script><script src="/js/winter-paket3.js?v=20261211" defer></script></section>')

ALLTAG=('<section id="alltag" style="scroll-margin-top:140px;">'+H2('alltag-titel','🧰 Winter-Alltag: Schneelast, Handy-Akku, Wachs')+
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;">'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#1e3a8a;">🏠 Wie schwer ist der Schnee?</h3>'+regler('sl-cm','Schneehöhe',5,200,5,40)+
 f'<label style="{LBL}" for="sl-art">Schnee</label><select id="sl-art" style="{FELD}"><option value="neu">Neuschnee (locker)</option><option value="alt" selected>gesetzter Altschnee</option><option value="nass">nasser Schnee</option></select>'
 +regler('sl-m2','Fläche (Dach, Auto, Terrasse)',2,200,1,40)+'<div id="sl-grafik" style="margin-top:8px;"></div><div id="sl-out" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Mittlere Dichten nach der Anleitung des Lawinenwarndienstes Bayern zum Abschätzen der Schneelast: Neuschnee etwa 100 kg/m³, gesetzter Altschnee 300, stark durchnässter Schnee 500. 1 kg pro m² entspricht 1 mm Wasser. Für die Statik eines Daches zählt nur der Fachmann.</p></div>'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#1e3a8a;">📱 Hält der Handy-Akku?</h3>'+regler('ak-t','Temperatur am Handy',-25,20,1,-10)+regler('ak-pro','Akkustand jetzt',5,100,5,80)+
 '<div style="margin-top:6px;">'+feld('ak-std','Laufzeit bei voller Ladung im Warmen (Stunden)',wert='10',extra='min="1" step="1"')+'</div><div id="ak-out" style="margin-top:10px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Grobe Näherung: Laut Battery University (Cadex) liefert ein Lithium-Ionen-Akku bei −18 °C nur noch etwa die Hälfte; dazwischen rechnen wir linear. Hersteller wie Apple nennen 0–35 °C als Betriebsbereich. Echte Werte hängen von Handy und Akku-Alter ab.</p></div>'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#1e3a8a;">🎿 Welches Wachs?</h3>'+regler('wx-t','Lufttemperatur',-25,8,1,-5)+
 '<label style="display:flex;gap:8px;align-items:center;margin-top:6px;"><input type="checkbox" id="wx-neu"> frischer Neuschnee</label><div id="wx-out" style="margin-top:10px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Wachse sind nach Schneetemperatur eingeteilt – meist warm/nass, mittel (etwa 0 bis −8 °C) und kalt (ab etwa −10 °C). Die Farben unterscheiden sich je nach Hersteller; maßgeblich ist die Angabe auf der Packung.</p></div>'
 '</div></section>')
FAMILIE=('<section id="familie" style="scroll-margin-top:140px;">'+H2('familie-titel','⛄ Für Familien: Schneemann-Rechner')+
 f'<div style="{KASTEN}">'+regler('sm-d','Durchmesser der untersten Kugel',30,150,5,80)+
 f'<label style="{LBL}" for="sm-art">Schnee</label><select id="sm-art" style="{FELD}"><option value="300">gut gepappt (ca. 300 kg/m³)</option><option value="500" selected>nasser Pappschnee (ca. 500 kg/m³)</option><option value="150">lockerer Schnee – hält kaum</option></select>'
 '<div id="sm-grafik" style="margin-top:10px;"></div><p id="sm-out" style="margin:8px 0 0;"></p>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Kugelvolumen mal Schneedichte, Kugeln im Verhältnis 1 : 0,72 : 0,5. Gerollter Pappschnee ist meist nass und schwer – deshalb wiegt schon ein mittlerer Schneemann mehr als ein Erwachsener.</p></div></section>')

WETTER2=('<section id="wetter-plus" style="scroll-margin-top:140px;">'+H2('wetter-plus-titel','🌦️ Wetter-Extras: Föhn, bester Tag, Tauwetter, Schneehöhen')+
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;">'
 f'<div id="fo-box" style="{KASTEN}"><h3 style="margin:0 0 10px;color:#7c3aed;">🌬️ Föhn-Check</h3><div id="fo-grafik"></div><div id="fo-out" style="margin-top:8px;">Lade …</div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Luftdruck-Unterschied zwischen Bozen und Innsbruck (Modellprognose Open-Meteo). Als Faustregel für Föhn am bayerischen Alpenrand gelten etwa 4 hPa, ab 8 hPa wird es heftig; schon ab 3–4 hPa kann es örtlich föhnig sein (DHV, Meteorologe Michael Sachweh).</p></div>'
 f'<div id="bt-box" style="{KASTEN}"><h3 style="margin:0 0 10px;color:#15803d;">🏆 Bester Wintertag der Woche</h3><div id="bt-liste"></div><p id="bt-out" style="margin:8px 0 0;">Lade …</p>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Unsere eigene Punkte-Regel für die Obere Firstalm: Sonnenstunden zählen positiv, Böen über 30 km/h, Regen, starker Schneefall am Tag und Wärme über 4 °C negativ; Neuschnee vom Vortag gibt Bonus, unter 10 cm Schnee Abzug.</p></div>'
 f'<div id="tw-box" style="{KASTEN}"><h3 style="margin:0 0 10px;color:#b45309;">💧 Tauwetter &amp; Dachlawinen</h3><div id="tw-out">Lade …</div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Hinweis, wenn laut Modell an der Oberen Firstalm Schnee liegt und es über 2 °C warm wird, Regen auf Schnee fällt oder nach Tauwetter Nachtfrost folgt.</p></div>'
 f'<div id="sh-box" style="{KASTEN}"><h3 style="margin:0 0 10px;color:#0369a1;">❄️ Schneehöhen im Vergleich – jetzt</h3><div id="sh-grafik">Lade …</div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Modellwerte von Open-Meteo für die angegebene Höhe, keine Pistenmeldung. Das Modell kennt weder Kunstschnee noch Präparierung; echte Pistenwerte melden die Bergbahnen.</p></div>'
 '</div><script src="/js/winter-wetter2.js?v=20261211" defer></script></section>')
RUHE=('<section id="ruhezeiten" style="scroll-margin-top:140px;">'+H2('ruhezeiten-titel','🦊 Ruhezeiten für Wildtiere – heute')+
 f'<div id="wr-box" style="{KASTEN}"><div id="wr-grafik"></div><p id="wr-out" style="margin:8px 0 0;"></p>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Die Kampagne „Natürlich auf Tour“ des Alpenvereins rät, die Dämmerungsstunden zu meiden. Wir markieren dafür je 90 Minuten vor und nach Sonnenauf- und -untergang an der Oberen Firstalm (unsere Festlegung). Mehr: <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>.</p></div></section>')

LAWWISSEN=('<section id="lawinenwissen" style="scroll-margin-top:140px;">'+H2('lawinenwissen-titel','📐 Lawinenwissen zum Anschauen: Hangneigung und Schneedecke')+
 P('<strong>Zum Verstehen, nicht zum Entscheiden:</strong> Ob ein Hang an einem Tag gefährlich ist, steht im Lawinenlagebericht und lernt man in einem Kurs.')+
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;">'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#b91c1c;">📐 Wie steil ist steil?</h3><label style="{LBL}" for="hn-w">Hangneigung</label><input type="range" id="hn-w" min="5" max="50" step="1" value="32" style="width:100%;">'
 '<div id="hn-grafik" style="margin-top:8px;"></div><div id="hn-out" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Nach der Lawinen-Checkliste des DAV: Vorsicht bei Hängen über 30° – je steiler ein Hang, desto höher die Gefahr einer Auslösung. Einteilung steil / sehr steil / extrem steil wie im Lawinenlagebericht üblich.</p></div>'
 f'<div style="{KASTEN}"><h3 style="margin:0 0 10px;color:#b91c1c;">🧊 Schneedecke im Querschnitt</h3><p style="margin:0 0 6px;font-size:.9rem;">Auf eine Schicht tippen:</p><div id="sd-grafik"></div><p id="sd-out" style="margin:8px 0 0;"></p>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Vereinfachtes Beispiel – in Wirklichkeit ist jede Schneedecke anders. Dauer der Probleme nach der DAV-Lawinen-Checkliste.</p></div>'
 '</div></section>')
SPUREN=('<section id="spuren" style="scroll-margin-top:140px;">'+H2('spuren-titel','🐾 Wer war das? Spuren im Schnee bestimmen')+
 f'<div style="{KASTEN}"><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;">'
 f'<div><label style="{LBL}" for="sp-typ">Abdruck</label><select id="sp-typ" style="{FELD}"><option value="">egal</option><option value="pfote">Pfote</option><option value="huf">Huf (zwei Schalen)</option></select></div>'
 f'<div><label style="{LBL}" for="sp-kr">Krallen sichtbar?</label><select id="sp-kr" style="{FELD}"><option value="">weiß nicht</option><option value="ja">ja</option><option value="nein">nein</option></select></div>'
 f'<div><label style="{LBL}" for="sp-cm">Länge eines Abdrucks: <span id="sp-cm-w" style="color:#1d4ed8;"></span></label><input type="range" id="sp-cm" min="0" max="10" step="0.5" value="0" style="width:100%;"></div></div>'
 '<div id="sp-liste" style="display:grid;gap:8px;margin-top:12px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Größen nach den Bestimmungshilfen der Bayerischen Akademie für Naturschutz (ANL) und der Deutschen Wildtier Stiftung; Zeichnungen vereinfacht, nicht maßstäblich. Bitte beim Spurenlesen auf den Wegen bleiben.</p></div></section>')
HIMMELP=('<section id="winterhimmel" style="scroll-margin-top:140px;">'+H2('winterhimmel-titel','✨ Was steht heute Abend über der Alm?')+
 f'<div style="{KASTEN}"><label style="{LBL}" for="hp-std">Zeit: <span id="hp-std-w" style="color:#1d4ed8;"></span></label><input type="range" id="hp-std" min="0" max="18" step="1" value="4" style="width:100%;">'
 '<div id="hp-grafik" style="margin-top:8px;"></div><p id="hp-out" style="margin:8px 0 0;"></p>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Rundumblick von der Oberen Firstalm: links Osten, Mitte Süden, rechts Westen. Positionen berechnet mit astronomy-engine, die Bergsilhouette ist nur angedeutet. Mehr auf unserer Seite <a href="/content/sternenhimmel/index.html">Sternenhimmel</a>.</p></div></section>')

NOTFALL=('<section id="notfallkarte" style="scroll-margin-top:140px;">'+H2('notfallkarte-titel','🆘 Kälte-Notfall: Unterkühlung und Erfrierung')+
 '<style>body.nur-notfall *{visibility:hidden}body.nur-notfall #nk-karte,body.nur-notfall #nk-karte *{visibility:visible}body.nur-notfall #nk-karte{position:absolute;left:0;top:0;width:100%}'
 'body.nur-bingo *{visibility:hidden}body.nur-bingo #bg-box,body.nur-bingo #bg-box *{visibility:visible}body.nur-bingo #bg-box{position:absolute;left:0;top:0;width:100%}</style>'
 '<div id="nk-karte" style="background:#fff;border:3px solid #b91c1c;border-radius:14px;padding:16px;">'
 '<div style="font-size:1.4rem;font-weight:900;color:#b91c1c;">📞 Notruf 112</div>'
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin-top:10px;">'
 '<div><h3 style="margin:0 0 6px;color:#1e3a8a;">🥶 Unterkühlung – erste Anzeichen</h3><ul style="margin:0;padding-left:18px;line-height:1.6;"><li>kalte Hände und Füße, Zittern</li><li>Blässe, schneller Puls und schnelle Atmung</li><li>langsame, zittrige Stimme, Müdigkeit</li></ul>'
 '<h3 style="margin:10px 0 6px;color:#1e3a8a;">Was tun</h3><ul style="margin:0;padding-left:18px;line-height:1.6;"><li>Windschutz, nasse gegen trockene Kleidung tauschen, warm einpacken, Rettungsdecke</li><li>bei Bewusstsein: warme, gezuckerte Getränke – <strong>kein Alkohol</strong></li><li>stark Unterkühlte <strong>nicht bewegen</strong> und Arme und Beine nicht reiben oder bewegen</li><li>Unterkühlung geht vor Erfrierung – sie ist lebensbedrohlich</li></ul></div>'
 '<div><h3 style="margin:0 0 6px;color:#1e3a8a;">🖐️ Erfrierung</h3><ul style="margin:0;padding-left:18px;line-height:1.6;"><li>Haut weiß, wachsartig, taub – oft Finger, Zehen, Nase, Ohren</li><li>langsam mit Körperwärme wärmen, z. B. Hände in die Achseln</li><li><strong>nicht mit Schnee abreiben</strong>, nicht massieren, keine heiße Wärmflasche direkt auf die Haut</li><li>Blasen nicht öffnen, locker und trocken abdecken</li></ul>'
 '<p style="margin:10px 0 0;font-size:.9rem;"><strong>Notruf-App SOS EU ALP</strong> sendet den Standort mit. Bergwacht über 112.</p></div></div>'
 '<p style="font-size:.75rem;color:#64748b;margin:10px 0 0;">Kurzfassung nach ADAC, Deutschem Alpenverein und der Broschüre „Erste Hilfe für Bergsportler“ von DAV und Bergwacht Bayern. Ersetzt keinen Erste-Hilfe-Kurs.</p></div>'
 '<button type="button" id="nk-druck" style="margin-top:8px;padding:8px 14px;border:0;border-radius:8px;background:#b91c1c;color:#fff;font-weight:700;cursor:pointer;">🖨️ Karte drucken (für den Rucksack)</button></section>')
FOTO=('<section id="fotolicht" style="scroll-margin-top:140px;">'+H2('fotolicht-titel','📸 Fotolicht: goldene und blaue Stunde')+
 f'<div style="{KASTEN}">'+feld('fl-datum','Datum','date')+'<div id="fl-grafik" style="margin-top:10px;"></div><div id="fl-out" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Berechnet für die Obere Firstalm mit astronomy-engine. Blaue Stunde: Sonne 4–8° unter dem Horizont; goldenes Licht: bis 6° darüber (übliche Fotografen-Faustregel).</p></div></section>')
ABENDPLAN=('<section id="abendplan" style="scroll-margin-top:140px;">'+H2('abendplan-titel','🌙 Winterabend an der Oberen Firstalm planen')+
 f'<div style="{KASTEN}"><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;">'
 '<div>'+feld('wa-an','Start am Spitzingsattel','time','18:00')+'</div><div>'+feld('wa-pers','Personen',wert='4',extra='min="1" step="1"')+'</div><div>'+feld('wa-leih','Leihschlitten',wert='2',extra='min="0" step="1"')+'</div></div>'
 '<div id="wa-grafik" style="margin-top:10px;"></div><div id="wa-out" style="margin-top:8px;"></div>'
 '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Mit unseren eigenen Angaben: Aufstieg rund 45 Minuten, Küche bis 21 Uhr, Bahn bis 22:30 Uhr beleuchtet, Schlitten 7 €, Parken am Spitzingsattel 8 € pro Tag (Stand Winter 2026/27). Fürs Essen rechnen wir 90 Minuten. Menü-Tipp: <a href="/content/winter/firstalm-rodelbahn.html#abend">Winterabend-Box</a>.</p></div></section>')
BINGO=('<section id="bingo" style="scroll-margin-top:140px;">'+H2('bingo-titel','🎲 Winter-Bingo für Kinder')+
 f'<div id="bg-box" style="{KASTEN}"><p style="margin:0 0 8px;">Gefunden? Feld antippen. Eine volle Reihe ist Bingo.</p><div id="bg-feld" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px;max-width:460px;"></div>'
 '<p id="bg-stand" style="font-weight:700;color:#15803d;margin:8px 0;"></p>'
 '<button type="button" id="bg-neu" style="padding:7px 12px;border:0;border-radius:8px;background:#14532d;color:#fff;font-weight:700;cursor:pointer;margin-right:6px;">🔀 Neue Karte</button><button type="button" id="bg-druck" style="padding:7px 12px;border:1px solid #94a3b8;border-radius:8px;background:#fff;cursor:pointer;">🖨️ Drucken</button></div></section>')
COUNTDOWN=('<section id="countdown" style="scroll-margin-top:140px;">'+H2('countdown-titel','⏳ Wie lange noch? Termine im Winter')+
 '<div id="cd-liste" style="display:grid;gap:6px;"></div><p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">Aktualisiert sich jeden Tag von selbst. Termine aus unseren Seiten zu Sternenhimmel, Skigebiet, Schaufütterung und Wildschutz.</p>'
 '<script src="/js/winter-paket4.js?v=20261211" defer></script></section>')

body=[]
body.append('<main id="main"><article class="container" style="max-width:1100px;margin:0 auto;padding:24px 16px 48px;">')
body.append('<nav aria-label="Breadcrumb" style="font-size:.9rem;margin-bottom:12px;"><a href="/">Home</a> › <span aria-current="page">Winter-Guide</span></nav>')
body.append('<header style="margin-bottom:14px;"><h1 style="color:#14532d;margin:0 0 8px;">❄️ Winter am Spitzingsee</h1>'
            '<p style="font-size:1.08rem;color:#1f2933;margin:0;">Skitouren, Schneeschuh- und Winterwanderungen, Rodeln, Pisten und Loipen rund um den Spitzingsee – mit Tourdaten aus nachprüfbaren Quellen. Geschrieben von der Oberen Firstalm (1.375 m), mitten im Gebiet.</p></header>')
body.append('<img src="/images/winter-guide-fackel.jpg" alt="Fackel und Flasche im Schnee vor verschneiten Bäumen" style="width:100%;max-height:300px;object-fit:cover;object-position:center 40%;border-radius:12px;display:block;margin:10px 0 14px;">')
body.append('<nav class="kat-nav" aria-label="Winter-Bereiche" style="background:#e8f5e9;border:1px solid #2e7d32;border-radius:10px;padding:10px;margin:12px 0 16px;display:flex;flex-wrap:wrap;gap:8px;z-index:50;">'+
            ''.join(f'<a href="{h}" style="background:#14532d;color:#fff;padding:6px 10px;border-radius:6px;text-decoration:none;font-size:.84rem;font-weight:700;">{t}</a>' for h,t in NAV)+'</nav>')
body.append('<div style="background:#fef2f2;border-left:5px solid #b91c1c;padding:10px 14px;border-radius:10px;color:#1f2933;margin-bottom:8px;"><strong style="color:#991b1b;">Vor jeder Tour:</strong> <a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">Lawinenlagebericht Bayern</a> lesen · Notruf 112 · <a href="#lawine">mehr zu Lawine &amp; Notruf</a></div>')
body.append(HEUTE)
body.append(WETTER2)
body.append(COUNTDOWN)
body.append(RECHNER)
body.append(H2('skitouren','🎿 Skitouren')+P('Vier Gipfel, alle mit Start am Spitzingsee oder an den Firstalmen. Schwierigkeiten nach den angegebenen Tourenportalen; Höhenmeter jeweils vom genannten Startpunkt.')+GRID+''.join(ski)+'</div>')
body.append('<p style="margin-top:10px;"><a href="/content/winter/skitouren/index.html">→ Skitouren-Übersicht</a> · <a href="/content/winter/skitouren-anfaenger.html">Skitouren für Einsteiger</a></p>')
body.append(H2('schneeschuh','👣 Schneeschuh &amp; Winterwandern')+P('Bei festgetretener Spur reichen oft Winterschuhe mit Grödeln; Schneeschuhe lohnen sich nach Neuschnee und abseits der Wege.')+GRID+''.join(schuh)+'</div>')
body.append('<p style="margin-top:10px;"><a href="/content/winter/schneeschuh/index.html">→ Schneeschuh-Übersicht</a> · <a href="/content/winter/winterwandern-groedel.html">Winterwandern mit Grödeln</a></p>')
body.append(H2('rodeln','🛷 Rodeln')+P('Die bekannteste Rodelbahn am Spitzingsee führt vom Spitzingsattel zur <strong>Oberen Firstalm</strong>: hinauf etwa 45 Minuten und 250 Hm auf dem für Autos gesperrten Trautweinweg, hinunter auf derselben Bahn. '
            'Zum <strong>Rotwandhaus</strong> führt eine breite Forststraße, die aber nicht als Rodelbahn präpariert ist – mit eigenem Schlitten nur bei passender Schneelage.')+
            '<p><a href="/content/winter/firstalm-rodelbahn.html">→ Rodelbahn Obere Firstalm</a> · <a href="/content/winter/rodeln-familie.html">Rodeln mit Familie</a></p>')
body.append(H2('skigebiet','⛷️ Skigebiet Spitzingsee-Tegernsee')+P('Das Skigebiet reicht vom Spitzingsee über die Firstalmen, Stümpfling und Roßkopf bis zum Sutten auf der Tegernseer Seite. Die Portale zählen unterschiedlich – deshalb hier die Spanne mit Quelle:')+tab+
            '<p><a href="/content/skigebiete/index.html">→ Skigebiet-Guide</a> · Saisonzeiten und Liftstatus tagesaktuell bei den <a href="https://www.alpenbahnen-spitzingsee.de" target="_blank" rel="noopener">Alpenbahnen Spitzingsee</a>.</p>')
body.append(H2('langlauf','🎿 Langlauf')+P('Am Spitzingsee liegen die Loipen an den <strong>Valepper Almen</strong>: die Valepper-Almen-Loipe ist rund 6,5 km lang, startet am Roßkopfweg (ca. 1.100 m), ist klassisch und für Skating gespurt und läuft teils entlang der Roten Valepp. Das Langlaufzentrum liegt an der Albert-Link-Hütte. '
            'Rund um Schliersee und Spitzingsee kommen je nach Portal etwa 22–33 km Loipen zusammen.')+'<p><a href="/content/winter/langlauf/index.html">→ Langlauf-Guide</a></p>')
body.append(H2('schaufuetterung','🦌 Rotwild-Schaufütterung')+P('Im Wintergatter der Bayerischen Staatsforsten am Spitzingsee überwintern rund 50 Stück Rotwild. Zuschauen kann man ab 15 Uhr – laut Faltblatt der Staatsforsten vom 22. Dezember bis 6. Januar täglich, danach bis zur Faschingswoche donnerstags bis sonntags und in der Faschingswoche (2027: etwa 4.–9. Februar) wieder täglich. Treffpunkt ist an der Roten Valepp südlich des Sees; die Valepper Straße ist für Autos gesperrt. Das Faltblatt nennt kein Jahr – Termine vorher beim Forstbetrieb Schliersee erfragen (08026 9293-0). Gut mit Kindern; rund ums Gatter gilt im Winter ein Wildschutzgebiet, also auf den Wegen bleiben.')+'<p><a href="https://www.baysf.de/system/files/doc/schaufuetterung-spitzingsee.pdf" target="_blank" rel="noopener">Faltblatt der Staatsforsten (PDF)</a> · <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a></p>')
body.append('<p id="sf-heute" style="font-weight:700;background:#fef3c7;border-radius:10px;padding:10px 12px;"></p><script>(function(){var h=new Date(),d=new Date(h.getFullYear(),h.getMonth(),h.getDate()),w=d.getDay(),e=document.getElementById("sf-heute");function D(y,m,t){return new Date(y,m-1,t);}var t="";if(d>=D(2026,12,22)&&d<=D(2027,1,6))t="🟢 Heute ist Schaufütterung – ab 15 Uhr (in den Weihnachtsferien täglich).";else if(d>D(2027,1,6)&&d<D(2027,2,4))t=(w===0||w>=4)?"🟢 Heute ist Schaufütterung – ab 15 Uhr (Donnerstag bis Sonntag).":"⚪ Heute keine Schaufütterung – sie ist bis Fasching nur Donnerstag bis Sonntag.";else if(d>=D(2027,2,4)&&d<=D(2027,2,9))t="🟢 Faschingswoche: Schaufütterung täglich ab 15 Uhr.";else if(d<D(2026,12,22))t="⏳ Die Schaufütterung beginnt am 22. Dezember – noch "+Math.round((D(2026,12,22)-d)/864e5)+" Tage.";else t="⚪ Die Schaufütterung ist für diesen Winter vorbei.";e.textContent=t+" Laut Faltblatt der Staatsforsten, ohne Gewähr – vorher erfragen.";})();</script>')
body.append(RUHE)
body.append(SPUREN)
body.append(HIMMELP)
body.append(FOTO)
body.append(ABENDPLAN)
body.append(FAMILIE)
body.append(BINGO)
body.append(ALLTAG)
body.append(LABOR)
body.append(NOTFALL)
body.append(LAWWISSEN)
body.append(H2('lawine','⚠️ Lawine &amp; Notruf')+LAW)
body.append(H2('mehr','📖 Weitere Winterthemen')+'<ul style="line-height:1.8;">'
            '<li><a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn Obere Firstalm</a> · <a href="/content/winter/rodeln-familie.html">Rodeln mit Familie</a></li>'
            '<li><a href="/content/winter/skitouren-anfaenger.html">Skitouren für Einsteiger</a> · <a href="/content/winter/ausruestung-winter.html">Winter-Ausrüstung</a></li>'
            '<li><a href="/anreise.html">Anreise &amp; Parken</a></li></ul>')
body.append(H2('ausruestung','🎒 Ausrüstung')+'<ul style="line-height:1.7;color:#1f2933;">'
            '<li><strong>Lawinen-Notfallausrüstung</strong> – LVS, Sonde, Schaufel</li><li><strong>Felle und Harscheisen</strong> für Skitouren</li>'
            '<li><strong>Schneeschuhe</strong> mit Steighilfe oder <strong>Grödel</strong> für gespurte Wege</li><li><strong>Stöcke mit Schneetellern</strong></li>'
            '<li><strong>Zwiebelprinzip</strong> – Funktionsunterwäsche, Fleece, winddichte Jacke, Mütze, Handschuhe</li><li><strong>Thermoskanne, Stirnlampe, geladenes Handy</strong></li></ul>'
            '<aside style="border:1px solid #e5e7eb;border-radius:10px;padding:12px 16px;font-size:.95rem;color:#1f2933;"><span style="font-size:.75rem;text-transform:uppercase;color:#6b7280;">Anzeige</span><br>'
            '<a href="https://www.amazon.de/s?k=LVS+Set+Sonde+Schaufel&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">LVS-Sets</a> · '
            '<a href="https://www.amazon.de/s?k=Schneeschuhe+Wandern&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Schneeschuhe</a> · '
            '<a href="https://www.amazon.de/s?k=Gr%C3%B6del&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Grödel</a> bei Amazon · '
            '<a href="/content/winter/ausruestung-winter.html">Ausführliche Winter-Ausrüstung</a></aside>')
body.append(H2('quellen','📚 Quellen')+'<ul style="line-height:1.7;font-size:.92rem;">'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a></li>' for t,u in QUELLEN)+
            '</ul><p style="font-size:.82rem;color:#4b5563;">Stand: 27. November 2026. Alle Angaben ohne Gewähr – Verhältnisse, Liftbetrieb und Hütten-Öffnungszeiten vor Ort prüfen.</p>')
body.append('</article></main>')

import kapitel
body=kapitel.gliedern(body,KAPITEL)
s=open(F,encoding='utf-8').read()
a=s.find('<main'); b=s.find('</main>')+7
head,tail=s[:a],s[b:]
tail=re.sub(r'<!-- ===== BRB ECHTZEIT-FAHRPLAN.*?</div>\s*','',tail,flags=re.S)
tail=re.sub(r'<section class="quellen-section".*?</section>\s*','',tail,flags=re.S)
tail=re.sub(r'(<!-- ===== PARTNER-HUB-BOX \(Allgemein\) ===== -->)+','',tail)
tail=re.sub(r'<section class="section section--alt" id="schnee-labor".*?</section>\s*','',tail,flags=re.S)
tail=re.sub(r'<!-- URWAHN-AFFILIATE -->.*?<!-- /URWAHN-AFFILIATE -->\s*','',tail,flags=re.S)
_items=[('🦶 Grödel','Halt auf vereisten Wegen und der Rodelbahn','Gr%C3%B6del+Schuhspikes'),('🔦 Stirnlampe','Für den Rückweg nach Sonnenuntergang','Stirnlampe+wiederaufladbar'),
        ('🫖 Thermoskanne','Heißer Tee für unterwegs','Thermoskanne+1+Liter'),('📡 LVS-Set','LVS-Gerät, Sonde, Schaufel für Touren','LVS+Set+Sonde+Schaufel')]
WERB=('<div style="background:linear-gradient(135deg,#0c4a6e,#1e3a8a);border-radius:16px;padding:24px;color:#f0f9ff;margin:32px auto;max-width:1100px;box-shadow:0 8px 24px rgba(0,0,0,0.2);">'
 '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;flex-wrap:wrap;gap:10px;"><h3 style="margin:0;color:#fff;font-size:1.2rem;">❄️ Winter-Ausrüstung für den Spitzing</h3>'
 '<span style="background:rgba(255,255,255,0.15);color:#fff;padding:3px 10px;border-radius:12px;font-size:.75rem;font-weight:700;">Anzeige / Affiliate</span></div>'
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;">'+''.join(
 f'<a href="https://www.amazon.de/s?k={q}&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener nofollow" style="background:rgba(255,255,255,0.08);padding:14px;border-radius:10px;text-decoration:none;color:#fff;display:block;border:1px solid rgba(255,255,255,0.12);"><strong>{t}</strong><br><span style="font-size:.78rem;color:rgba(255,255,255,0.75);display:block;margin:4px 0 8px;">{d}</span><span style="color:#fde68a;font-weight:700;font-size:.85rem;">Bei Amazon ansehen →</span></a>' for t,d,q in _items)+
 '</div><p style="margin:12px 0 0;font-size:.8rem;color:rgba(255,255,255,0.75);">Als Amazon-Partner verdienen wir an qualifizierten Verkäufen. Für dich ändert sich der Preis nicht.</p></div>\n')
tail=re.sub(r'<div style="background:linear-gradient\(135deg,#1c2826,#283835\).*?(?=<footer)',lambda m:WERB,tail,count=1,flags=re.S)
head=re.sub(r'(<meta name="description"\s+content=")[^"]*(")',lambda m:m.group(1)+'Winter am Spitzingsee: Skitouren, Schneeschuh- und Winterwanderungen, Rodeln, Skigebiet und Loipen – Tourdaten mit Quellen, geschrieben von der Oberen Firstalm.'+m.group(2),head,count=1)
open(F,'w',encoding='utf-8').write(head+'\n'.join(body)+tail)
print('ok', len(head+''.join(body)+tail))

import seo_inject; seo_inject.main()

import affiliate_inject; affiliate_inject.main()
import webp_inject; webp_inject.main()
