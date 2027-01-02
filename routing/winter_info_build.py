#!/usr/bin/env python3
"""Baut content/winter/skigebiet/index.html und content/winter/langlauf/index.html neu (nur <main>), mit Quellen."""
import re, html
E=lambda t: html.escape(t, quote=False)
def tab(rows, kopf=None):
    h='<table style="width:100%;border-collapse:collapse;font-size:.95rem;margin:8px 0 14px;">'
    if kopf: h+='<tr>'+''.join(f'<th style="text-align:left;padding:7px 10px;background:#e8f5e9;color:#14532d;">{E(k)}</th>' for k in kopf)+'</tr>'
    for r in rows:
        h+='<tr>'+''.join((f'<th style="text-align:left;padding:7px 10px;border-bottom:1px solid #e5e7eb;color:#14532d;vertical-align:top;width:30%;">{E(c)}</th>' if (i==0 and not kopf) else
                            f'<td style="padding:7px 10px;border-bottom:1px solid #e5e7eb;color:#1f2933;">{E(c)}</td>') for i,c in enumerate(r))+'</tr>'
    return h+'</table>'
H2=lambda t: f'<h2 style="color:#14532d;margin:30px 0 10px;">{t}</h2>'
P=lambda t: f'<p style="color:#1f2933;line-height:1.6;">{t}</p>'
H2i=lambda i,t: f'<h2 id="{i}" style="color:#14532d;margin:30px 0 10px;scroll-margin-top:90px;">{t}</h2>'
def _lvl(a):
    a=a.lower()
    if 'ohne einstufung' in a: return 'ka','#6b7280','#f3f4f6'
    if any(w in a for w in ('geübt','fortgeschr','anspruchsvoll','sportlich')): return 'schwer','#b91c1c','#fee2e2'
    if 'mittel' in a and 'leicht' not in a: return 'mittel','#b45309','#fef3c7'
    if 'mittel' in a: return 'leicht mittel','#1d4ed8','#dbeafe'
    return 'leicht','#15803d','#dcfce7'
OSM_KM={'rotwandhaus':'4,7','kala-alm':'3,1','obere-firstalm':'2,6','hirschberg':'3,9','wallberg':'5,7','blomberg':'3,7'}
EXTRA={
 'Obere Firstalm':{'f':[('📏','ca. 2,5 km'),('⛰️','ca. 240–250 Hm'),('🔝','1.375 m'),('🥾','Aufstieg 45 min bis 1 h ab Spitzingsattel'),('💡','Dez.–Mitte März bis 22:30 Uhr beleuchtet'),('🛷','Verleih an der Alm, 7 €')],'map':'obere-firstalm','link':('/content/winter/firstalm-rodelbahn.html','Alles zum Mondscheinrodeln an der Oberen Firstalm →')},
 'Rotwandhaus':{'f':[('🔝','1.737 m'),('⛰️','rund 650 Hm'),('🥾','Aufstieg ca. 2:30 h ab Spitzingsee'),('⚠️','Forstweg wird nicht als Rodelbahn präpariert')],'map':'rotwandhaus'},
 'Kala Alm (Thiersee)':{'f':[],'map':'kala-alm'},
 'Riederstein':{'f':[]},
 'Neureuth → Tegernsee':{'f':[('🔝','1.264 m'),('⬇️','bis 900 m')]},
 'Aueralm (Bad Wiessee)':{'f':[('🔝','1.260 m'),('⛰️','rund 450 Hm bergab')]},
 'Hirschberg (Kreuth)':{'f':[('⛰️','rund 530 Hm bergab'),('🥾','Aufstieg ca. 1:30 h ab Scharling'),('⚠️','nur für versierte Rodler')],'map':'hirschberg'},
 'Wallberg (Rottach-Egern)':{'f':[('🔝','Start 1.620 m (Bergstation)'),('⛰️','825 Hm'),('🚡','Auffahrt mit der Wallbergbahn'),('🛷','Leihschlitten nur an der Talstation, 8:45–15:30 Uhr'),('⏱️','Bahn 9–16 Uhr offen, Abfahrt laut Betreiber ca. 30 min'),('🐕','Hunde auf der Bahn nicht erlaubt'),('⚠️','17–9 Uhr gesperrt: Dann fahren die Pistenraupen')],'map':'wallberg'},
 'Blomberg (Bad Tölz-Wackersberg)':{'f':[('🛷','Leihrodel an der Talstation'),('💡','Nachtrodeln bei genug Schnee in der Regel samstags; Stirnlampe mitnehmen'),('⚠️','Oberer Abschnitt gesperrt. Nicht auf der Rodelbahn gehen, dafür gibt es einen eigenen Winterwanderweg'),('👨‍👩‍👧','Für Kinder: Übungshang an der Talstation, Zielhanglift im Tal und Rodellift am Blomberghaus')]},
}
RODEL_ENDE = {'obere-firstalm': ('Obere Firstalm', 'Spitzingsattel')}
def KNOPF3D(m, name):
    oben, unten = RODEL_ENDE.get(m, (re.sub(r'\s*\(.*?\)', '', name), 'Tal'))
    return (f'<button type="button" class="flug3d-knopf" data-geojson="/content/winter/geojson/rodel-{m}.geojson" data-titel="Rodelbahn {E(re.sub(r"\s*\(.*?\)", "", name))}" '
            f'data-start="{E(oben)}" data-ziel="{E(unten)}" data-quelle="OpenStreetMap-Linie, Daten" data-richtung="runter" '
            'style="margin:8px 0 0;background:#fde047;color:#0f172a;border:0;border-radius:8px;padding:6px 12px;font:800 .85rem system-ui,sans-serif;cursor:pointer">🏔️ 3D-Flug</button>')
def _details(name):
    x=dict(EXTRA.get(name,{'f':[]}))
    if name in RF and name in EXTRA: x['f']=list(x['f'])+[rf_fakt(name)]
    if not x['f'] and not x.get('map'): return ''
    h=('<details style="margin-top:10px;border-top:1px dashed #d1d5db;padding-top:8px;"><summary style="cursor:pointer;font-weight:700;color:#14532d;">'
       +('🗺️ Details &amp; Karte' if x.get('map') else 'ℹ️ Details')+'</summary>'
       +('<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:8px 0;">'
       +''.join(f'<div style="background:#f8fafc;border:1px solid #e5e7eb;border-radius:8px;padding:6px 8px;font-size:.85rem;color:#1f2933;'+('grid-column:1/-1;' if i=='📊' else '')+f'">{i} {E(t)}</div>' for i,t in x['f'])+'</div>' if x['f'] else '<div style="height:8px"></div>'))
    m=x.get('map')
    if m:
        h+=(f'<div class="mini-karte" data-rodel="{m}" style="height:210px;border-radius:8px;background:#e5e7eb;"></div>'
            f'<p style="margin:6px 0 0;font-size:.78rem;color:#4b5563;">Linie laut OpenStreetMap (ca. {OSM_KM[m]} km) – kann vom präparierten Verlauf abweichen. Karte &amp; Daten © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap-Mitwirkende</a>. '
            f'<a href="/content/winter/gpx/rodel-{m}.gpx" download style="font-weight:700;color:#0369a1;">⬇ GPX</a></p>'
            + KNOPF3D(m, name))
    if x.get('link'): h+=f'<p style="margin:8px 0 0;"><a href="{x["link"][0]}" style="font-weight:700;color:#c2410c;">{x["link"][1]}</a></p>'
    return h+'</details>'
MINIJS=('<link rel="stylesheet" href="/vendor/leaflet-1.9.4/leaflet.css"/>'
 '<style>.mini-karte{position:relative;isolation:isolate;overflow:hidden;}.mini-karte img,.mini-karte .leaflet-tile{max-width:none!important;max-height:none!important;width:256px!important;height:256px!important;}</style>'
 '<script src="/vendor/leaflet-1.9.4/leaflet.js"></script>'
 '<script>document.addEventListener("DOMContentLoaded",function(){document.querySelectorAll(".mini-karte[data-rodel]").forEach(function(el){var d=el.closest("details"),ok=false;d.addEventListener("toggle",function(){if(!d.open||ok)return;ok=true;var m=L.map(el,{attributionControl:false});L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:18}).addTo(m);fetch("/content/winter/geojson/rodel-"+el.dataset.rodel+".geojson").then(function(r){return r.json();}).then(function(g){var l=L.geoJSON(g,{style:{color:"#dc2626",weight:5}}).addTo(m);m.fitBounds(l.getBounds(),{padding:[12,12]});setTimeout(function(){m.invalidateSize();},60);}).catch(function(){el.innerHTML="<div style=\\"padding:8px;font-size:.8rem\\">Karte konnte nicht geladen werden.</div>";});});});});</script>')
# Daten aus rodelfuehrer.de (Übersicht „Rodelbahnen in Bayern und Oesterreich“, Stand Nov. 2026):
# Länge km, Talhöhe m, Höhenmeter, Aufstieg min, Abfahrt min, Lift, Beleuchtung, Hütte
RF={
 'Obere Firstalm':(2.5,1130,240,40,10,0,1,1),'Rotwandhaus':(4.5,1100,620,120,20,0,0,1),
 'Neureuth → Tegernsee':(2,900,360,60,15,0,0,1),'Riederstein':(1.9,780,280,45,10,0,0,1),'Aueralm (Bad Wiessee)':(4.2,830,470,90,25,0,0,1),
 'Hirschberg (Kreuth)':(4.5,790,460,90,20,0,0,1),'Wallberg (Rottach-Egern)':(6.5,780,830,0,40,1,0,1),
 'Kala Alm (Thiersee)':(3.5,950,420,75,10,0,1,1),
 'Bodenschneidhaus (Neuhaus)':(3.8,855,490,90,20,0,0,1),'Schliersbergalm (Schliersee)':(2.2,830,250,45,5,1,0,1),'Huberspitz (Hausham)':(2.5,810,250,45,10,0,0,1),
 'Kesselalm (Fischbachau)':(2.8,850,430,70,15,0,0,1),'Alte Spitzingseestraße (Josefsthal)':(1.5,820,180,25,5,0,0,0),
 'Setzberg (Kreuth)':(2.6,790,320,50,10,0,0,0),'Klamm (Kreuth)':(1.4,830,190,20,2,0,1,0),'Buchsteinhütte (Kreuth)':(5.8,840,420,120,20,0,0,1),
 'Schwaigeralm (Gaißach)':(4.5,680,450,90,15,0,0,0),
 'Wendelstein – Wildalpjoch':(3.5,1070,410,90,30,0,0,0),'Hocheck (Oberaudorf)':(3,500,300,60,15,1,1,1),'Brünnsteinhaus (Oberaudorf)':(5,620,720,135,25,0,0,1),'Hohe Asten (Flintsbach)':(4.3,490,610,105,25,0,0,1),
 'Christlum (Achenkirch)':(3.5,950,350,0,15,1,1,1),'Rodelhütte Pertisau (Achensee)':(1.4,980,150,30,5,0,1,1),'Aschenbrenner (Kufstein)':(5.2,503,625,100,20,0,0,1),
 'Zahmer Kaiser (Durchholzen)':(3.1,691,321,0,10,1,0,1),'Ottenalm (Walchsee)':(2.1,700,260,45,10,0,0,1),'Mariandlalm / Trockenbachalm (Ursprung)':(2.9,830,400,75,15,0,0,1),
 'Söll – Hexenritt (Wilder Kaiser)':(3.8,725,410,0,None,1,1,1),
}
def _m(x): return f'{x:,}'.replace(',','.')
def _km(x): return (f'{x:.1f}'.rstrip('0').rstrip('.')).replace('.',',')
def rf_fakt(n):
    l,t,h,a,b,lift,licht,hut=RF[n]
    auf='Auffahrt mit Lift' if a==0 else (f'Lift oder Aufstieg ca. {a} min' if lift else f'Aufstieg ca. {a} min')
    return ('📊',f'rodelfuehrer.de: {_km(l)} km, Start im Tal {_m(t)} m, {h} Hm, {auf}, Abfahrt ca. {b} min')
def rf_neu(n):
    l,t,h,a,b,lift,licht,hut=RF[n]
    teile=[f'Start im Tal auf {_m(t)} m, {h} Hm', 'Auffahrt mit Lift' if a==0 else (f'Lift oder Aufstieg ca. {a} min' if lift else f'Aufstieg ca. {a} min'), f'Abfahrt ca. {b} min']
    if licht: teile.append('beleuchtet')
    teile.append('Einkehr an der Strecke' if hut else 'keine Hütte an der Strecke')
    return (n,f'ca. {_km(l)} km','ohne Einstufung',', '.join(teile)+'.')
NEU={'spitzing':['Bodenschneidhaus (Neuhaus)','Schliersbergalm (Schliersee)','Huberspitz (Hausham)','Kesselalm (Fischbachau)','Alte Spitzingseestraße (Josefsthal)'],
     'tegernsee':['Setzberg (Kreuth)','Klamm (Kreuth)','Buchsteinhütte (Kreuth)'],
     'toelz':['Schwaigeralm (Gaißach)'],
     'inntal':['Wendelstein – Wildalpjoch','Hocheck (Oberaudorf)','Brünnsteinhaus (Oberaudorf)','Hohe Asten (Flintsbach)'],
     'tirol':['Christlum (Achenkirch)','Rodelhütte Pertisau (Achensee)','Aschenbrenner (Kufstein)','Zahmer Kaiser (Durchholzen)','Ottenalm (Walchsee)','Mariandlalm / Trockenbachalm (Ursprung)','Söll – Hexenritt (Wilder Kaiser)']}
NEUR={k:[rf_neu(n) for n in v] for k,v in NEU.items()}
# Söll: Daten vom Betreiber SkiWelt (nicht rodelfuehrer.de), Abfahrtszeit nicht angegeben; Satz von Fatih (15.12.2026)
NEUR['tirol'][-1]=('Söll – Hexenritt (Wilder Kaiser)','ca. 3,8 km','mittel (laut Betreiber)','Präparierte Piste, Nachtrodeln. Hoch nur mit der Hexenwasser-Gondel, Aufstieg zu Fuß entlang der Bahn nicht erlaubt. Start Bergstation auf 1.140 m, 410 Hm bis Söll (725 m), beleuchtet und beschneit, Einkehr Stöcklalm. Daten: SkiWelt Wilder Kaiser – Brixental.')
# Hocheck: Angaben des Betreibers (26.12.2026); Aufstieg auf der Bahn ist verboten
NEUR['inntal'][1]=('Hocheck (Oberaudorf)','ca. 3 km','ohne Einstufung','Start am Berggasthof Hocheck, 300 Hm, Auffahrt mit der 4er-Sesselbahn. Zu Fuß nur über die geräumte Fahrstraße, auf der Rodelbahn ist Bergaufgehen verboten. Beschneit und beleuchtet, Verleih an der Talstation 11 €.')
# Alte Spitzingseestraße: Angaben des Markts Schliersee (27.12.2026)
NEUR['spitzing'][-1]=('Alte Spitzingseestraße (Josefsthal)','ca. 1,3 km','leicht','von 986 m hinunter auf 821 m, gut für Familien. Aufstieg rund 30 min, kein Rodelverleih und keine Hütte an der Strecke.')
def bahnen(rows):
    h='<div class="rodel-grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:8px 0 16px;">'
    for name,laenge,anspruch,hinweis in rows:
        lv,fg,bg=_lvl(anspruch)
        h+=(f'<div class="rodel-card" data-lvl="{lv}" style="background:#fff;border:1px solid #e5e7eb;border-top:5px solid {fg};border-radius:14px;padding:14px 16px;box-shadow:0 2px 8px rgba(0,0,0,.06);">'
            f'<h3 style="margin:0 0 8px;font-size:1.08rem;color:#14532d;">🛷 {E(name)}</h3>'
            f'<div style="display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px;">'
            f'<span style="background:#f1f5f9;color:#0f172a;border-radius:999px;padding:3px 10px;font-size:.85rem;font-weight:600;">📏 {E(laenge)}</span>'
            f'<span style="background:{bg};color:{fg};border-radius:999px;padding:3px 10px;font-size:.85rem;font-weight:700;">{E(anspruch)}</span></div>'
            f'<p style="margin:0;color:#1f2933;font-size:.93rem;line-height:1.55;">{E(hinweis)}</p>'+_details(name)+'</div>')
    return h+'</div>'
_chip='display:inline-block;padding:7px 12px;border-radius:999px;background:#e8f5e9;color:#14532d;font-weight:600;font-size:.9rem;text-decoration:none;border:1px solid #bbf7d0;'
RNAV=('<p style="font-size:.88rem;color:#4b5563;margin:0 0 10px;">Längen, Höhenmeter und Gehzeiten in den Details stammen überwiegend aus der Übersicht von <a href="https://www.rodelfuehrer.de/" target="_blank" rel="noopener">rodelfuehrer.de</a>, dort gibt es auch aktuelle Zustandsmeldungen. Grau markierte Bahnen haben hier <b>keine eigene Schwierigkeitseinstufung</b> – Länge und Höhenmeter geben einen Anhaltspunkt.</p>'
 '<nav aria-label="Regionen" style="display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px;">'
 +''.join(f'<a href="#{i}" style="{_chip}">{t}</a>' for i,t in [('spitzing','🏔️ Spitzingsee'),('tegernsee','🌊 Tegernsee'),('toelz','🏞️ Tölzer Land'),('inntal','⛰️ Inntal'),('tirol','🇦🇹 Tirol'),('wildkogel','🏆 Wildkogel')])+'</nav>'
 '<div id="rodelFilter" style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 6px;"><span style="font-weight:700;color:#14532d;">Anspruch:</span>'
 +''.join(f'<button type="button" data-f="{f}" style="cursor:pointer;padding:6px 12px;border-radius:999px;border:2px solid {c};background:{"%s"%c if f=="alle" else "#fff"};color:{"#fff" if f=="alle" else c};font-weight:700;font-size:.88rem;">{t}</button>' for f,t,c in [('alle','Alle','#14532d'),('leicht','🟢 Leicht','#15803d'),('mittel','🟠 Mittel','#b45309'),('schwer','🔴 Sportlich','#b91c1c')])+'</div>'
 '<script>document.addEventListener("DOMContentLoaded",function(){var b=document.querySelectorAll("#rodelFilter button");b.forEach(function(x){x.addEventListener("click",function(){var f=x.dataset.f;b.forEach(function(y){var c=y.style.borderColor;y.style.background=y===x?c:"#fff";y.style.color=y===x?"#fff":c;});document.querySelectorAll(".rodel-card").forEach(function(k){var l=k.dataset.lvl.split(" ");k.style.display=(f==="alle"||l.indexOf(f)>-1)?"":"none";});document.querySelectorAll(".rodel-grid").forEach(function(g){var v=[].some.call(g.children,function(k){return k.style.display!=="none";});g.style.display=v?"":"none";var h=g.previousElementSibling;if(h&&h.tagName==="H2")h.style.display=v?"":"none";});});});});</script>')
LAW=('<div style="background:#fef2f2;border-left:5px solid #b91c1c;padding:12px 16px;border-radius:10px;margin:0 0 20px;color:#1f2933;">'
     'Abseits der Pisten gilt der <a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">Lawinenlagebericht</a>. Notruf <strong>112</strong>.</div>')
def quellen(q, stand='27. November 2026'): return H2('📚 Quellen')+'<ul style="line-height:1.7;font-size:.92rem;">'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a></li>' for t,u in q)+'</ul>'+f'<p style="font-size:.82rem;color:#4b5563;">Stand: {stand}. Alle Angaben ohne Gewähr.</p>'
def page(crumb, h1, lead, inner):
    return ('<main id="main"><article class="container" style="max-width:900px;margin:0 auto;padding:24px 16px 48px;">'
            f'<nav aria-label="Breadcrumb" style="font-size:.9rem;margin-bottom:12px;"><a href="/">Home</a> › <a href="/content/winter/index.html">Winter-Guide</a> › <span aria-current="page">{E(crumb)}</span></nav>'
            f'<header style="margin-bottom:16px;"><h1 style="color:#14532d;margin:0 0 8px;">{h1}</h1><p style="font-size:1.06rem;color:#1f2933;margin:0;">{lead}</p></header>'
            + LAW + inner + '<p style="margin-top:20px;"><a href="/content/winter/index.html">← Zurück zum Winter-Guide</a></p></article></main>')

SKI = page('Skigebiet', '⛷️ Skigebiet Spitzingsee-Tegernsee',
 'Kleines, übersichtliches Familienskigebiet zwischen Spitzingsee und Tegernseer Tal – vom Spitzingsee über die Firstalmen, Stümpfling und Roßkopf bis zum Sutten. Die Portale zählen Lifte und Pistenkilometer unterschiedlich; angegeben ist deshalb die Spanne mit Quelle.',
 H2('📊 Kennzahlen')+tab([
   ('Höhe','983–1.570 m'),('Lifte','10 Bahnen und Lifte (muenchen.de, wetteronline); schneehoehen.de zählt 11, davon 3 Sessellifte und 6 Schlepplifte'),
   ('Pisten','14–20 km je nach Quelle; schneehoehen.de: 1,7 km leicht, 8,2 km mittel, 4,3 km schwer'),
   ('Hauptbahnen','zwei kuppelbare 4er-Sesselbahnen mit Wetterschutzhauben auf den Stümpfling – vom Spitzingsee und von der Tegernseer Seite (Sutten)'),
   ('Nachtskilauf','Donnerstag und Freitag 18:30–21:30 Uhr auf der über 2 km langen Stümpflingabfahrt'),
   ('Betriebszeit','08:30–16:15 Uhr (bergfex)'),
   ('Saison 2026/27','geplant ab 28.11.2026 (skiinfo, schneehoehen.de) bzw. 05.12.2026 (bergfex) bis Ende März/Anfang April – schneeabhängig'),
   ('Taubenstein','Skibetrieb 2015 eingestellt; die Taubensteinbahn fährt nur im Sommer. Die alte Piste ist heute Tourengelände.')])+
 H2('💶 Skipass')+P('Preise der Saison 2025/26 laut schneehoehen.de; für 2026/27 bitte beim Betreiber prüfen. Ab zwei Tagen gilt der Verbundskipass <strong>Alpen Plus</strong> (Spitzingsee-Tegernsee, Brauneck-Wegscheid, Sudelfeld, Wallberg).')+
 tab([('Halber Tag','43 €','21 €','41 €'),('1 Tag','51 €','24 €','48 €')], kopf=['Gültigkeit','Erwachsene','Kinder','Senioren'])+
 P('Familienskipass laut gleicher Quelle 124 €. Mit Gästekarte gibt es in den Alpen-Plus-Gebieten Ermäßigungen.')+
 H2('🚌 Anreise &amp; Parken')+P('Ohne Auto: BRB bis Fischhausen-Neuhaus oder Schliersee, weiter mit dem MVV-Bus <strong>362</strong> zum Spitzingsee. Parkplätze gibt es am Spitzingsattel, am Kurvenlift und im Ort; an schönen Wochenenden wird es voll, einen Platz findet man meist trotzdem am Sattel oder am Kurvenlift. Details auf der <a href="/anreise.html">Anreise-Seite</a>.')+
 H2('🎿 Tourengehen im Skigebiet')+P('Pistentouren sind am Spitzingsee beliebt – die Liftbetreiber geben dafür eigene Regeln und Routen vor. Ruhigere Alternative ist die ehemalige Taubenstein-Piste: <a href="/content/winter/skitouren/taubenstein.html">Taubenstein-Skitour</a>. Mehr in der <a href="/content/winter/skitouren/index.html">Skitouren-Übersicht</a>.')+
 '<aside style="border:1px solid #e5e7eb;border-radius:10px;padding:12px 16px;font-size:.95rem;color:#1f2933;margin-top:16px;"><span style="font-size:.75rem;text-transform:uppercase;color:#6b7280;">Anzeige</span><br>'
 '<a href="https://www.amazon.de/s?k=Skihelm&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Skihelme</a> · <a href="https://www.amazon.de/s?k=Skibrille&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Skibrillen</a> bei Amazon</aside>'+
 quellen([('skiresort.info – Spitzingsee-Tegernsee (Sesselbahnen mit Wetterschutzhauben, Ausdehnung)','https://www.skiresort.info/ski-resort/spitzingsee-tegernsee/test-result/summary'),
          ('skiresort.info – Taubensteinbahn, geschlossen 2015','https://skiresort.info/ski-resort/spitzingsee-tegernsee/ski-lifts/l1847'),
          ('muenchen.de – Skigebiet Spitzingsee: zehn Bahnen und Lifte','https://www.muenchen.de/freizeit/skigebiete/skigebiet-spitzingsee'),
          ('wetteronline.de – 983–1.570 m, 10 Lifte, 20 km','https://www.wetteronline.de/schneehoehen-gebiet/deutschland/bayerische-voralpen-spitzingsee-tegernsee'),
          ('schneehoehen.de – Skigebietsinfo (11 Lifte, 14,2 km, Saison)','https://www.schneehoehen.de/skigebiete/info/spitzingsee-stuempfling-taubenstein'),
          ('schneehoehen.de – Skipasspreise 2025/26','https://www.schneehoehen.de/skigebiete/preise/spitzingsee-stuempfling-taubenstein'),
          ('bergfex – Betriebszeiten, Nachtskilauf, Taubensteinbahn nur im Sommer','https://www.bergfex.com/spitzingsee-tegernsee/'),
          ('bahn.de – Nachtskilauf auf der über zwei Kilometer langen Stümpflingabfahrt','https://www.bahn.de/angebot/urlaub/bahnreisen/winterrail/deutschland/alpenregion-tegernsee-schliersee-by'),
          ('onthesnow – Alpen Plus Verbund','https://www.onthesnow.co.uk/oberbayern/spitzingsee-tegernsee/skipass')]))

LL = page('Langlauf', '🎿 Langlauf am Spitzingsee &amp; Schliersee',
 'Die Loipen am Spitzingsee liegen auf gut 1.000 m an den Valepper Almen und gelten als schneesicher; weitere Loipen gibt es rund um Schliersee und Neuhaus. Insgesamt nennt muenchen.de rund 20 km in Schliersee und Spitzingsee.',
 H2('📋 Loipen im Überblick')+tab([
   ('Valepper-Almen-Loipe','6,5 km','klassisch & Skating','Spitzingsee, Roßkopfweg (ca. 1.100 m) – abwechslungsreich, teils an der Roten Valepp; schwer'),
   ('Loipe Valepp–Spitzing','5 km','–','Spitzingsee'),
   ('Loipe Heimatsau–Spitzing','2 km','–','Spitzingsee'),
   ('Loipe Neuhaus–Geitau','8 km','–','Neuhaus'),
   ('Beleuchtete Loipe Schliersee–Hausham','4,5 km','–','Schliersee'),
   ('Fischhausen-Loipe','2,6 km','–','Fischhausen-Neuhaus, ca. 800 m, familienfreundlich')],
   kopf=['Loipe','Länge','Stil','Start / Charakter'])+
 P('„–“ = Stil in der Quelle nicht angegeben. Die Namen der Loipen unterscheiden sich je nach Portal; die Valepper-Almen-Loipe und die Loipe Valepp–Spitzing beschreiben dasselbe Gebiet.')+
 H2('📍 Am Spitzingsee')+P('Das Langlaufzentrum mit Ski- und Wachsservice liegt an der <strong>Albert-Link-Hütte</strong>. Die Valepper-Almen-Loipe hat eine schwarze Schleife (Blecksteinloipe) mit einer recht steilen, mehrstufigen Abfahrt am Umkehrpunkt. Den aktuellen Spurzustand meldet der Loipenbericht der Alpenregion Tegernsee Schliersee.')+
 H2('🚌 Anreise')+P('BRB bis Fischhausen-Neuhaus – die Fischhausen-Loipe beginnt direkt im Ort. Zum Spitzingsee weiter mit dem MVV-Bus <strong>362</strong>. <a href="/anreise.html">Anreise &amp; Parken</a>')+
 '<aside style="border:1px solid #e5e7eb;border-radius:10px;padding:12px 16px;font-size:.95rem;color:#1f2933;margin-top:16px;"><span style="font-size:.75rem;text-transform:uppercase;color:#6b7280;">Anzeige</span><br>'
 '<a href="https://www.amazon.de/s?k=Langlaufski+Set&amp;linkCode=ll2&amp;tag=bb8ozi-21" target="_blank" rel="sponsored noopener">Langlauf-Sets bei Amazon</a></aside>'+
 quellen([('destination.one / Alpenregion Tegernsee Schliersee – Valepper-Almen-Loipe 6,5 km','https://web.destination.one/en/tour/valepper-almen-trails'),
          ('destination.one – Fischhausen-Loipe 2,56 km','https://web.destination.one/en/tour/fischhausen-trail'),
          ('muenchen.de – Loipen in Schliersee und Spitzingsee (20 km)','https://www.muenchen.de/freizeit/berge-uebersicht/skigebiete/tegernseer-tal.html'),
          ('skiresort.info – Langlaufzentrum mit Ski- und Wachsservice an der Albert-Link-Hütte','https://www.skiresort.info/ski-resort/spitzingsee-tegernsee/test-result/cross-country'),
          ('DAV München & Oberland – Tourenbericht Loipe Valepper Almen (Blecksteinloipe)','https://www.alpenverein-muenchen-oberland.de/seniorenkreis/2025-tourenberichte2/12.02.2025-loipe-valepper-almen')]))

RODEL = page('Rodelbahn Obere Firstalm', '🛷 Rodelbahn Obere Firstalm',
 'Die Familien-Rodelbahn am Spitzingsee: vom Spitzingsattel hinauf zur Oberen Firstalm (1.375 m), oben einkehren, auf rund 2,5 km wieder hinunter. Keine scharfen Kurven, keine Steilstücke – und abends beleuchtet. Öffnungszeiten und Preise kommen direkt von der Hütte, die Streckendaten aus den unten genannten Quellen.',
 H2('📋 Eckdaten')+tab([
   ('Länge','ca. 2,5–2,6 km'),('Höhe','Spitzingsattel 1.127 m → Obere Firstalm 1.375 m (rund 245 Hm)'),
   ('Aufstieg','45 min (Angabe der Alm) bis 1 h (Tourist-Info) zu Fuß auf der Bahn, einem für Autos gesperrten Fahrweg'),
   ('Schwierigkeit','leicht, gut mit Kindern'),('Beleuchtung','Mondscheinrodeln: Dezember bis Mitte März täglich bis 22:30 Uhr beleuchtet (Saisonstart 2026: 27.11.)'),
   ('Rodelverleih','an der Oberen Firstalm, 7 € pro Schlitten; Rückgabe am Ende der Rodelstrecke'),
   ('Alternative','vom Parkplatz Kurvenlift über die Untere Firstalm (1.318 m) hinauf. Von der Unteren Firstalm wird nicht gerodelt.'),
   ('Anreise','Bus 362 bis Haltestelle Spitzingsattel; Parkplatz am Sattel 8 € pro Tag')])+
 H2('🎬 Mitfahren: die Bahn im Film')+'''<div id="film" style="scroll-margin-top:140px;margin:0 0 18px;"><video controls playsinline preload="none" poster="/images/rodelbahn-film.webp?v=2" width="720" height="1280" style="display:block;width:100%;max-width:420px;height:auto;aspect-ratio:9/16;border-radius:14px;background:#16324a;margin:0 auto;" aria-label="Berechneter Film: Abfahrt auf der Rodelbahn von der Oberen Firstalm durch den verschneiten Wald bis kurz vor den Spitzingsattel"><source src="/medien/rodelbahn-firstalm.mp4?v=2" type="video/mp4">Dein Browser kann den Film nicht abspielen. <a href="/medien/rodelbahn-firstalm.mp4?v=2">Film öffnen</a></video><p style="font-size:.9rem;line-height:1.6;color:#374151;margin:10px 0 0;"><strong>Berechnetes Bild, kein Foto, und nicht die aktuelle Schneelage.</strong> Der Film zeigt die Abfahrt ohne Schnitt, von kurz nach der Oberen Firstalm bis kurz vor den Spitzingsattel: rund 2,5 Kilometer in knapp drei Minuten. Das ist schneller, als man dort rodeln sollte. Gelände, Standorte und Höhen der Bäume stammen aus amtlichen Messdaten, einzelne Bäume stehen für die freie Sicht bis zu 2 Meter weiter vom Weg weg. Schnee, Spuren und Licht sind gerechnet, der Ton ist künstlich. Der Film lädt erst beim Antippen, ganz angesehen sind es rund 53 MB, unterwegs also besser im WLAN.</p><p style="font-size:.8rem;color:#4b5563;margin:6px 0 0;">Daten: <a href="https://geodaten.bayern.de/opengeodata/" target="_blank" rel="noopener">Bayerische Vermessungsverwaltung – www.geodaten.bayern.de</a> (CC BY 4.0), <a href="https://mapterhorn.com/attribution" target="_blank" rel="noopener">© Mapterhorn</a>, <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap-Mitwirkende</a>, bearbeitet. Baummodelle: <a href="https://polyhaven.com/a/fir_tree_01" target="_blank" rel="noopener">Poly Haven</a> (CC0).</p></div>'''+
 H2('🏔️ Die Bahn in 3D')+'<div class="flug3d" data-geojson="/content/winter/geojson/rodel-obere-firstalm.geojson" data-titel="Rodelbahn Obere Firstalm" data-start="Obere Firstalm" data-ziel="Spitzingsattel" data-quelle="OpenStreetMap-Linie, Daten" data-richtung="runter"></div>'
 '<p style="font-size:.85rem;color:#4b5563;margin:6px 0 0;">Die Linie der Bahn aus OpenStreetMap über dem echten Gelände (amtliches Höhenmodell, leicht überhöht). Hinauf geht es zu Fuß auf derselben Strecke – „Tour abfliegen“ zeigt die Abfahrt.</p>'+
 H2('🕒 Öffnungszeiten (Winter 2026/27)')+'<div style="background:#f0fdf4;border-left:5px solid #2d8a56;padding:12px 16px;border-radius:10px;color:#1f2933;"><strong>Aus erster Hand – Obere Firstalm, Stand 1.12.2026 (mondscheinrodeln.de und Angaben der Alm):</strong>''<ul style="margin:8px 0 0 18px;line-height:1.7;"><li>Obere Firstalm täglich 8–22 Uhr, ab 22 Uhr Hüttenruhe</li><li>Küche bis 21 Uhr</li><li>Untere Firstalm täglich bis 17 Uhr</li>''<li>Frühstück 8–10 Uhr, 18,50 € pro Person</li><li>Mondscheinrodeln ab 27.11.2026, Bahn bis 22:30 Uhr beleuchtet</li><li>Schlitten-Verleih 7 € – rund tausend Schlitten, sie gehen auch an vollen Wochenenden nicht aus</li><li><strong>Neu:</strong> Rodeltickets beim Kellner an der Kasse oder selbst an einem der zwei neuen QR-Automaten (oben bei der Schlittenausgabe und draußen auf der Liegeterrasse)</li><li><strong>Neu:</strong> Toiletten erneuert, bei den Damen eine zusätzliche Toilette gegen Wartezeiten</li><li>Hunde ausdrücklich willkommen – Wasser und Leckerlis sind immer da</li><li>An Wochenenden ist viel los und die Stimmung super; ruhiger wird es unter der Woche</li><li>Ab Januar jeden Montagabend Livemusik auf der Oberen Firstalm</li><li>Gruppen (Weihnachtsfeier, Rodelabend) über firstalm.de reservieren</li></ul>''<p style="margin:8px 0 0;">Telefon <strong>08026 7302</strong> · <a href="https://mondscheinrodeln.de/" target="_blank" rel="noopener">mondscheinrodeln.de</a> (aktueller Bahnzustand) · <a href="/content/uebernachten/index.html#feiern">Feiern &amp; Tagen</a></p></div>'+
 H2('🌙 Rodelwetter heute Abend')+'<div id="rodelwetter" style="background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px 14px;margin:6px 0 18px;color:#1f2933;line-height:1.6;"><div id="rw-mond">Mond wird berechnet …</div><button type="button" id="rw-laden" style="margin-top:8px;padding:8px 14px;border-radius:8px;border:0;background:#14532d;color:#fff;font-weight:700;cursor:pointer;">Wetter 17–22 Uhr laden</button><div id="rw-wetter" style="margin-top:8px;"></div><small style="display:block;color:#4b5563;margin-top:6px;">Die Bahn ist abends beleuchtet; der Mond ist nur fürs Gefühl. Mondphase für einen anderen Tag: <a href="/content/werkzeuge/index.html#wz-mond">Mondschein-Planer</a>. Wetter: Modellwerte des Deutschen Wetterdienstes für 1.375 m, erst nach Klick geladen (<a href="/datenschutz.html#wetter">Datenschutz</a>). Ob die Bahn offen ist, steht auf <a href="https://mondscheinrodeln.de/" target="_blank" rel="noopener">mondscheinrodeln.de</a>. <a href="/downloads/rodeln-aushang.pdf">🖨️ Aushang mit QR-Code</a></small></div>'+'<script src="/js/vendor/astronomy-2.1.19.min.js" defer></script><script src="/js/rodel-wetter.js?v=20261225" defer></script>'+
 __import__('abend_box').ABEND('rodel')+
 H2('⚠️ Hinweise')+'<ul style="line-height:1.7;color:#1f2933;"><li><strong>Außerhalb der Öffnungszeiten ist Rodeln nicht erlaubt</strong> – dann wird die Bahn präpariert.</li><li>Rodeln auf eigene Gefahr.</li><li>Bergauf am Rand gehen – die Bahn ist gleichzeitig Aufstiegsweg.</li><li>Bei harter, vereister Bahn langsam fahren; Grödel für den Aufstieg helfen.</li><li>Den aktuellen Zustand der Bahn vorab prüfen – auf <a href="https://mondscheinrodeln.de/" target="_blank" rel="noopener">mondscheinrodeln.de</a> steht, ob die Bahn geöffnet ist.</li></ul>'+
 '<p><a href="/content/winter/schneeschuh/firstalm.html">Obere Firstalm als Winterwanderung</a> · <a href="/content/winter/rodeln-familie.html">Rodeln mit Familie</a></p>'+
 quellen([('mondscheinrodeln.de – Seite der Oberen Firstalm: Bahnstatus, Öffnungszeiten, Verleih 7 €, Beleuchtung Dezember bis Mitte März, Stand 30.11.2026','https://mondscheinrodeln.de/'),('Alpenregion Tegernsee Schliersee – Berggasthof Obere Firstalm: 2,6 km, 245 Hm, rund 1 h','https://www.tegernsee-schliersee.de/a-berggasthof-obere-firstalm'),
          ('Markt Schliersee – Rodeln an der Oberen Firstalm: 2,5 km, 1.127 bis 1.372 m','https://www.schliersee.de/winter/schliersee-erleben/wintersport/'),
          ('DAV München & Oberland – Mit Schlitten zur Oberen Firstalm: 240 Hm, Rodelstrecke leicht','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/obere-firstalm_winter-bergwanderung'),
          ('Obere Firstalm – Wegbeschreibung: 2,4 km, ca. 45 min ab Spitzingsattel','https://firstalm.de/wegbeschreibung')]))

RODELN = page('Rodeln', '🛷 Rodeln am Schliersee, Spitzingsee und Tegernsee',
 'Die Familien-Rodelbahn am Spitzingsee ist die an der Oberen Firstalm – leicht und abends beleuchtet. Darunter alle weiteren belegten Bahnen der Region, von kurzen Familienbahnen bis zur 6,5 km langen Wallberg-Bahn.',
 '<div style="background:linear-gradient(135deg,#14532d,#2d8a56);color:#fff;border-radius:14px;padding:20px 22px;margin:0 0 22px;">'
 '<div style="font-size:.8rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;opacity:.9;">Hausbahn der Oberen Firstalm · Familien-Tipp</div>'
 '<h2 style="color:#fff;margin:6px 0 8px;">⭐ Rodelbahn Obere Firstalm</h2>'
 '<ul style="margin:0 0 12px 18px;line-height:1.7;"><li>ca. 2,5 km, leicht – auch mit kleinen Kindern</li><li>Aufstieg ca. 40–45 min vom Spitzingsattel, rund 250 Hm</li>'
 '<li>Mondscheinrodeln: Dezember bis Mitte März bis 22:30 Uhr beleuchtet</li><li>Schlitten-Verleih an der Alm: 7 €</li>'
 '<li>Hütte täglich 8–22 Uhr, Küche bis 21 Uhr, Frühstück 8–10 Uhr (18,50 € p. P.)</li><li>Aktueller Bahnstatus: <a href="https://mondscheinrodeln.de/" target="_blank" rel="noopener" style="color:#fff;text-decoration:underline;">mondscheinrodeln.de</a></li><li>Bus 362 bis Spitzingsattel · Parken am Sattel 8 €</li></ul>'
 '<a href="/content/winter/firstalm-rodelbahn.html" style="display:inline-block;background:#fff;color:#14532d;font-weight:700;padding:9px 16px;border-radius:8px;text-decoration:none;">Alle Infos zur Firstalm-Rodelbahn →</a></div>'+
 RNAV+MINIJS+H2i('spitzing','🏔️ Weitere Bahnen am Spitzingsee &amp; Schliersee')+bahnen([
   ('Obere Firstalm','ca. 2,5 km','leicht','Die Hausbahn vom Berggasthof Obere Firstalm zum Spitzingsattel – präpariert und abends beleuchtet.'),
   ('Rotwandhaus','ca. 4,5 km','mittel','keine offizielle Rodelbahn, Forststraße nicht präpariert, kein Verleih – nur mit eigenem Schlitten bei guter Schneelage')]+NEUR['spitzing'])+
 '<div style="background:#fff7ed;border-left:5px solid #ea580c;border-radius:10px;padding:12px 16px;margin:4px 0 18px;color:#1f2933;line-height:1.6;">⚠️ <strong>Richtigstellung Untere Firstalm:</strong> Manche Rodelführer und Tourenportale nennen eine Rodelbahn von der Unteren Firstalm Richtung Spitzingsee. Das stimmt nicht – von der Unteren Firstalm wird nicht gerodelt, und es ist von den Wirtsleuten auch nicht gewünscht. Die Rodelbahn ist die der <a href="/content/winter/firstalm-rodelbahn.html">Oberen Firstalm</a> zum Spitzingsattel; die Untere Firstalm ist eine Einkehr am Weg.</div>'+
 H2i('tegernsee','🌊 Tegernseer Tal')+bahnen([
   ('Am Sibli (Sutten)','ca. 1,1 km','leicht','von der Sibli-Winterstube hinunter zum Parkplatz Kistenwinterstube, 116 Hm, gut für Familien. Aufstieg ca. 30 min; die Winterstube ist nicht bewirtschaftet, Einkehr in der Nähe, zum Beispiel in der Moni-Alm'),
   ('Neureuth → Tegernsee','ca. 2,5 km','für Fortgeschrittene','vom Berggasthof Neureuth (1.264 m) auf der Forststraße zum Parkplatz Neureuthstraße (900 m), rund 360 Hm, stellenweise sehr steil. Auf derselben Straße sind Fußgänger und Lieferfahrzeuge unterwegs. Aufstieg ca. 1 h'),
   ('Neureuth → Gmund (Oberbuchberg)','ca. 3,7 km','nur für Geübte','schnelle Geraden, enge Kurven'),
   ('Riederstein','ca. 2 km','mittel','auf dem Winterwanderweg vom Berggasthaus am Galaun (1.060 m) zum Parkplatz in Tegernsee, streckenweise schnell, eher für Familien mit älteren Kindern; kein Rodelverleih. Der Tegernseer Tal Tourismus führt die Strecke nicht unter seinen Rodelbahnen, also vorher im Berggasthaus nachfragen'),
   ('Aueralm (Bad Wiessee)','ca. 4,3 km','mittel','Aufstieg ca. 1,5 h'),
   ('Hirschberg (Kreuth)','ca. 4,4 km','anspruchsvoll','Start Ortsteil Scharling, für geübte Rodler'),
   ('Wallberg (Rottach-Egern)','ca. 6,5 km','sportlich','mit der Wallbergbahn auf 1.620 m, rund 825 Hm; nicht für Kleinkinder')]+NEUR['tegernsee'])+
 H2i('toelz','🏞️ Tölzer Land')+bahnen([
   ('Blomberg (Bad Tölz-Wackersberg)','gut 2 km','mittel, für Geübte','offen ist die Bahn von der Mittelstation ins Tal, rund 220 Hm. Der Betreiber nennt sie mittelschwer und keinen Anfängerhang. Hinauf mit der Seilbahn; Bus 9612/9591 ab Bahnhof Bad Tölz bis „Blombergbahn“'),
   ('Blomberg Blitz','Ganzjahres-Rodelbahn (Schienenbahn)','leicht','läuft auch im Winter – keine Naturrodelbahn')]+NEUR['toelz'])+
 P('Viele Portale nennen für den Blomberg noch 5,5 km. Das war die ganze Strecke vom Berg; der obere Abschnitt ist gesperrt. Den aktuellen Zustand meldet die Bergbahn auf <a href="https://www.der-blomberg.de/winterrodeln" target="_blank" rel="noopener">der-blomberg.de</a>.')+
 H2i('inntal','⛰️ Inntal &amp; Wendelstein')+bahnen(NEUR['inntal'])+
 H2i('tirol','🇦🇹 Grenzgänger: Tirol')+bahnen([
   ('Kala Alm (Thiersee)','ca. 3 km','leicht bis mittel','ab Alpengasthof Schneeberg, rund 400 Hm, Aufstieg ca. 1 h auf der Bahn. Licht und Rodelverleih an der Alm nur Mittwoch bis Sonntag – Details im Hüttenführer')]+NEUR['tirol'])+
 P('Die <a href="/huetten.html#kala-alm">Kala Alm</a> wird von Gästen der Oberen Firstalm immer wieder empfohlen. Anfahrt mit dem Auto über Kufstein und Thiersee; im Sommer erreichst du Thiersee ab der Firstalm auch mit dem Gravelbike über die <a href="/gravel.html#sec-tirol">Grenzgänger-Touren</a>.')+
 H2i('wildkogel','🏆 Ausflugstipp: Wildkogel – längste beleuchtete Rodelbahn der Welt')+bahnen([
   ('Wildkogel → Bramberg (Salzburger Pinzgau)','14 km','mittel, lang','Start auf rund 2.100 m an der Bergstation der Smaragdbahn (Bramberg), ca. 1.300 Hm bergab, Fahrzeit laut Bergbahnen etwa 30–50 Min.; bis 22 Uhr beleuchtet (montags bis 18 Uhr)')])+
 '<figure style="margin:8px 0 12px;max-width:420px;"><img src="/images/rodel-wildkogel-2026-12-18.jpg" alt="Präparierte Rodelbahn am Wildkogel zwischen Lärchen, im Hintergrund verschneite Berge des Pinzgaus" width="1080" height="1350" loading="lazy" style="width:100%;height:auto;display:block;border-radius:12px;">'
 '<figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Auf der Rodelbahn A5 am 18.12.2026 (Standbild aus einem eigenen Video). Foto: Fatih Özhan.</figcaption></figure>'
 '<div style="background:#e8f5e9;border-left:5px solid #2e7d32;padding:12px 16px;border-radius:10px;margin:8px 0 12px;color:#1f2933;line-height:1.6;">'
 '<b>Selbst gefahren am 18.12.2026:</b> Die Bahn war hervorragend, nur zum Ende hin stellenweise aper und sulzig. Bei mittlerem Tempo dauert die Abfahrt etwa 30 Minuten. '
 'Der Schlitten kostete unten 10 € für den ganzen Tag, die Bergfahrt 24 € pro Person. '
 'Mit dem Auto von der Oberen Firstalm: etwa 2,5 Stunden über Landstraße, mit einer Pause.</div>'
 '<ul style="line-height:1.7;color:#1f2933;">'
 '<li><b>Auffahrt:</b> Smaragdbahn in Bramberg; alternativ Wildkogelbahn in Neukirchen, von deren Bergstation sind es rund 15 Minuten zum Start der Rodelbahn.</li>'
 '<li><b>Zeiten (Flyer Winter 2026/27):</b> letzte Bergfahrt 16:15 Uhr, freitags bei guter Witterung mit der Smaragdbahn bis 18:30 Uhr. Die Bahn ist täglich bis 22 Uhr beleuchtet und geöffnet, montags nur bis 18 Uhr – danach gesperrt.</li>'
 '<li><b>Saison:</b> Die Bergbahnen sind vom 11.12.2026 bis 04.04.2027 in Betrieb; Rodeln wird laut Flyer bis nach Ostern garantiert. Abendauffahrten sind in der Rodel-Tageskarte enthalten, nicht im Skipass.</li>'
 '<li><b>Preise 2026/27 (Flyer):</b> Einzelfahrt Rodeln 24 € (Kind 12 €), Tageskarte Rodeln 58 € (Kind 29 €), Hund 7 €. Aktuell im <a href="https://bergbahnen-wildkogel.skiperformance.com/en/product/sledging-tickets/day-pass-tobogganing/1682/6522" target="_blank" rel="noopener">Ticketshop der Bergbahnen Wildkogel</a>.</li>'
 '<li><b>Zurück:</b> Am Ende der Rodelbahn fährt laut Flyer um 17:15 Uhr ein Gratis-Skibus zurück; Leihrodel kann man unten in Schlüsselkästchen absperren. Rodel-Hotline der Bergbahnen: +43 6565 39800.</li></ul>'+
 P('Zur Einordnung: Der Wildkogel liegt nicht am Spitzingsee, sondern im Salzburger Pinzgau (Anfahrt z.\u00a0B. über Kufstein, Kitzbühel und den Pass Thurn) – das ist eher ein Ausflug mit Übernachtung als eine Feierabend-Runde. Für den Abend direkt am Spitzingsee: das <a href="/content/winter/firstalm-rodelbahn.html">Mondscheinrodeln an der Oberen Firstalm</a>.')+
 H2('⚠️ Sicher rodeln')+'<ul style="line-height:1.7;color:#1f2933;"><li><b>Tempo unterschätzt:</b> Auf hartem Schnee oder Eis erreicht ein Rodel schnell 50–60 km/h – nur so schnell fahren, dass du jederzeit bremsen kannst.</li><li><b>Aufstieg:</b> am Rand und in der Innenkurve gehen, an unübersichtlichen Stellen hintereinander; den Schlitten nicht mitten über die Bahn ziehen. Beim Hochgehen die Bahn anschauen – Eisplatten in Kurven merkst du dir so für die Abfahrt.</li><li><b>Nicht in der Außenkurve stehen:</b> Wer zuschauen will, geht neben die Bahn oder auf einen erhöhten Schneehaufen.</li><li><b>Sturz:</b> die Bahn sofort freimachen, auch wenn es wehtut – und nie dicht hintereinander fahren.</li><li><b>Gegenverkehr:</b> Viele Rodelbahnen sind zugleich Zufahrt zu den Hütten – mit Fahrzeugen rechnen.</li><li><b>Hund:</b> nur mit, wenn er zuverlässig folgt, lieber auf ruhigen Bahnen und nicht bei Eis. Bei der Abfahrt nicht an die Leine nehmen – sonst fährst du ihm über die Pfoten oder er reißt dich mit.</li><li><b>Nachts auf unbeleuchteten Bahnen:</b> Stirnlampe, fest am Kopf, schon beim Aufstieg einschalten, damit dich Abfahrende sehen. Ersatzbatterien mitnehmen.</li><li><b>Ausrüstung:</b> Helm (vor allem für Kinder), feste Winterschuhe – keine Skischuhe –, stabile Ski- oder Snowboardhandschuhe statt Wolle, bei Schneefall eine Skibrille.</li><li><b>Kein Alkohol vor der Abfahrt</b> – du gefährdest nicht nur dich.</li><li>Zustand der Bahn vorab beim Betreiber, bei der Hütte oder bei <a href="https://www.rodelfuehrer.de/" target="_blank" rel="noopener">rodelfuehrer.de</a> (Meldungen von Rodlern) prüfen.</li></ul>'+
 quellen([('Obere Firstalm – Öffnungszeiten, Preise, Mondscheinrodeln (Angabe der Hütte, 27.11.2026)','/content/winter/firstalm-rodelbahn.html'),
          ('mondscheinrodeln.de – Seite der Oberen Firstalm: 2,5 km, Dezember bis Mitte März bis 22:30 Uhr beleuchtet, Verleih 7 €','https://mondscheinrodeln.de/'),
          ('Markt Schliersee – Rodeln: Obere Firstalm (2,5 km, 1.127 bis 1.372 m) und Alte Spitzingstraße (1,3 km, leicht, kein Verleih)','https://www.schliersee.de/winter/schliersee-erleben/wintersport/'),
          ('Tegernseer Tal Tourismus – Rodelbahnen im Überblick','https://www.tegernsee.com/aktiv/wintersport/rodeln'),
          ('Tegernseer Tal Tourismus – Rodelbahn Am Sibli: 1,1 km, 116 Hm, leicht','https://www.tegernsee.com/touren/rodelbahn-am-sibli'),
          ('Berggasthof Neureuth – Wege ab Tegernsee (PDF): Forststraße 2,5 km, rund 360 Hm, im Winter mit Schlittenfahrern und Lieferverkehr','https://www.neureuth.com/media/Tegernsee.pdf'),
          ('Tegernseer Tal Tourismus – Rodelbahn Gmund-Neureuth: 3,7 km, 441 Hm','https://www.tegernsee.com/touren/rodelbahn-gmund-neureuth'),
          ('muenchen.de – Riederstein: Winterwanderweg und Rodelstrecke, rund 2 km','https://www.muenchen.de/freizeit/ausflugsziele/riederstein'),
          ('Tegernseer Tal Tourismus – Rodelbahn Aueralm: 4,3 km, 448 Hm','https://www.tegernsee.com/touren/rodelbahn-aueralm'),
          ('Kufsteinerland – Naturrodelbahn Kala Alm: 3,1 km, 400 Hm','https://www.kufstein.com/de/tours/naturrodelbahn-kala-alm.html'),
          ('Kala Alm – Rodelbahn: Licht und Verleih nur an den Öffnungstagen','https://www.kala-alm.at/de/auffi-zu-fuss-owi-mit-schwung.html'),
          ('Kufsteinerland – Naturrodelbahn Kala Alm: 3,1 km, 400 Hm','https://www.kufstein.com/de/tours/naturrodelbahn-kala-alm.html'),
          ('Tegernseer Tal Tourismus – Rodelbahn Hirschberg: 4,4 km, 533 Hm, Aufstieg ca. 1,5 h','https://www.tegernsee.com/touren/rodelbahn-hirschberg'),
          ('DAV – Schlemmen und Rodeln (Rotwandhaus nicht präpariert)','https://www.alpenverein.de/artikel/schlemmen-und-rodeln_0248a1d2-9810-4987-8e1c-ad83a741c8e8'),
          ('Wallbergbahn – Die Rodelbahn: 6,5 km, 825 m, Start 1.620 m, Verleih an der Talstation, Regeln','https://www.wallbergbahn.de/de/die-rodelbahn.html'),
          ('muenchen.de – Blomberg: Abschnitt Mitte bis Tal geöffnet, Bus 9612/9591','https://www.muenchen.de/freizeit/skigebiete/blombergbahn'),
          ('Der Blomberg (Betreiber) – Winterrodeln: vier Bereiche, Mittelstation ins Tal für geübte Rodler','https://www.der-blomberg.de/winterrodeln'),
          ('rodelfuehrer.de – Übersicht „Rodelbahnen in Bayern und Oesterreich“: Länge, Talhöhe, Höhenmeter, Auf-/Abfahrtszeit, Lift, Beleuchtung, Hütte','https://www.rodelfuehrer.de/'),
          ('rodelfuehrer.de – Rodel-Tipps: Verhaltensregeln und Ausrüstung','https://www.rodelfuehrer.de/'),
          ('DAV München & Oberland – Mit Schlitten zur Oberen Firstalm: 2,5 km, 240 Hm, rund 1 h, leicht','https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/obere-firstalm_winter-bergwanderung'),
          ('alpenverein.de – Obere Firstalm: beleuchtet Dez.–Mitte März bis 22:30, Verleih 7 €','https://www.alpenverein.de/artikel/schlemmen-und-rodeln_0248a1d2-9810-4987-8e1c-ad83a741c8e8'),
          ('Rotwandhaus – Aufstieg: Normalweg ab Alter Wurzhütte 2,5 h','https://www.rotwandhaus.de/Aufstieg'),
          ('Der Blomberg (Betreiber) – Nachtrodeln: Winterrodelbahn über 2 km, 220 Hm; Blomberg-Blitz ganzjährig','https://www.der-blomberg.de/nachtrodeln'),
          ('OpenStreetMap (ODbL) – Streckenlinien der Rodelbahnen (piste:type=sled)','https://www.openstreetmap.org/copyright'),
          ('Bergbahnen Wildkogel (Ticketshop) – letzte Auffahrt 16:15, Fr bis 18:30, beleuchtet bis 22 Uhr, Abendauffahrt nur mit Rodelticket','https://bergbahnen-wildkogel.skiperformance.com/en/product/sledging-tickets/day-pass-tobogganing/1682/6522'),
          ('Bergbahnen Wildkogel – Faltblatt Winter 2026/2027 (gedruckt): Zeiten, Preise, Rodeltipps','https://www.bergbahnen-wildkogel.at'),
          ('SalzburgerLand – längste beleuchtete Rodelbahn der Welt, Smaragdbahn auf 2.100 m','https://www.salzburgerland.com/de/magazin/rodelvergnuegen-in-bramberg-am-wildkogel'),
          ('SalzburgerLand-Magazin – Rodelregeln: Sperre 22 Uhr, montags 18 Uhr','https://www.salzburgerland.com/de/magazin/?p=182119'),
          ('Wildkogel-Arena – Rodeln: 14 km, ca. 1.300 Hm, Zeiten und Preise','https://www.wildkogel-arena.at/de/aktivitaeten-erleben/rodeln.html'),
          ('Hocheck Bergbahnen – Winterrodelbahn: 3 km, beschneit, Bergaufgehen verboten','https://www.hocheck.com/angebote/winter-angebote/winterrodelbahn/')], '27. Dezember 2026'))

EINSTEIGER = page('Skitouren für Einsteiger', '🎿 Skitouren für Einsteiger am Spitzingsee',
 'Wer sicher Parallelschwung fährt, kann am Spitzingsee mit kurzen, leichten Touren beginnen. Lawinenwissen und Notfallausrüstung gehören von Anfang an dazu – am besten lernt man beides in einem Kurs, etwa bei einer DAV-Sektion.',
 H2('🟢 Leichte Einstiegstouren')+tab([
   ('Brecherspitz-Westgipfel','rund 520 Hm','leicht bis mittel','Kurvenlift – Firstalmen – Westgipfel; freier Südwesthang'),
   ('Taubenstein / Taubensteinsattel','rund 510–600 Hm','leicht','ehemalige Taubenstein-Piste; am Sattel ist Schluss, der Gipfel ist eine Felsrinne'),
   ('Rotwand (direkt)','rund 800 Hm','mittel','Forststraße zum Rotwandhaus – lang; Querung vor dem Haus und Gipfelhang können lawinengefährdet sein')],
   kopf=['Tour','Höhenmeter','Schwierigkeit','Charakter'])+
 '<p><a href="/content/winter/skitouren/brecherspitz.html">Brecherspitz</a> · <a href="/content/winter/skitouren/taubenstein.html">Taubenstein</a> · <a href="/content/winter/skitouren/rotwand.html">Rotwand</a></p>'+
 H2('✅ Vor der ersten Tour')+'<ul style="line-height:1.7;color:#1f2933;"><li>Lawinenlagebericht lesen – er erscheint im Winter täglich um 18 Uhr für den Folgetag.</li>'
 '<li>LVS-Gerät, Sonde, Schaufel mitnehmen und die Verschüttetensuche vorher üben.</li><li>Felle, Harscheisen, Stöcke, warme Wechselkleidung, Stirnlampe.</li>'
 '<li>Pistentouren nur nach den Regeln der Liftbetreiber; die alte Taubenstein-Piste ist die ruhige Alternative.</li><li>Notruf 112, Notfall-App SOS EU ALP.</li></ul>'+
 '<p><a href="/content/winter/lawinenkunde-grundlagen.html">Lawinenkunde-Grundlagen</a> · <a href="/content/winter/ausruestung-winter.html">Winter-Ausrüstung</a></p>'+
 quellen([('Markt Schliersee – Skitour vom Kurvenlift zum Brecherspitz-Westgipfel: 3 h hin und zurück, mittel','https://www.schliersee.de/winter/schliersee-erleben/wintersport/'),
          ('DAV München & Oberland – Pistentouren Taubenstein (PDF)','https://www.alpenverein-muenchen-oberland.de/uploads/images/quXDtdW8KTYAmijoMd1CJQ/pistentouren_taubenstein.pdf'),
          ('DAV – Klassiker Rotwand-Reib’n (2026): 800 Hm bis zur Rotwand, Hinweise zu Lawinen','https://www.alpenverein.de/artikel/klassiker-rotwand-reibn_bc7eb889-8a3c-4d7c-b38c-c0e48ee299d8'),
          ('DAV – Natürlich auf Tour: Karte der empfohlenen Ski- und Schneeschuhrouten (PDF)','https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf'),
          ('alpinwelt 1/24 – Lagebericht täglich 18 Uhr (PDF)','https://lawinenwarndienst.bayern.de/wp-content/uploads/2024/03/Beitrag_alpinwelt_01-24_Reisner.pdf'),
          ('DAV – Notfall-App SOS EU ALP','https://www.alpenverein.de/artikel/notfall-app-sos-eu-alp_69098d79-169b-40df-8bca-daa419eeced6')]))

LAWINE = page('Lawinenkunde', '⚠️ Lawinenkunde – die Grundlagen',
 'Der Lawinenlagebericht ist die wichtigste Planungsgrundlage für jede Wintertour abseits gesicherter Pisten. Hier steht, wie er aufgebaut ist und was die Gefahrenstufen bedeuten – ein Kurs ersetzt das nicht.',
 H2('📊 Die fünf Gefahrenstufen (europaweit einheitlich)')+tab([
   ('1','gering','Schneedecke allgemein gut verfestigt; Auslösung vor allem bei großer Zusatzbelastung an sehr wenigen, extremen Steilhängen'),
   ('2','mäßig','an einigen Steilhängen nur mäßig verfestigt; schon deutlich gefährlicher als Stufe 1'),
   ('3','erheblich','an vielen Steilhängen mäßig bis schwach verfestigt; Auslösung bereits bei geringer Zusatzbelastung möglich – laut DAV etwa viermal so viele Gefahrenstellen wie bei Stufe 2'),
   ('4','groß','an den meisten Steilhängen schwach verfestigt; Auslösung schon bei geringer Zusatzbelastung wahrscheinlich, spontane Lawinen'),
   ('5','sehr groß','Katastrophenfall – auf Touren im Gelände unbedingt verzichten')], kopf=['Stufe','Bezeichnung','Bedeutung (verkürzt)'])+
 H2('🧭 So liest man den Lagebericht')+'<ol style="line-height:1.7;color:#1f2933;"><li><strong>Gefahrenstufe</strong> – wie groß ist die Gefahr?</li><li><strong>Lawinenproblem</strong> – was ist das Problem (z. B. Triebschnee, Altschnee, Nassschnee, Gleitschnee)?</li>'
 '<li><strong>Gefahrenstellen</strong> – wo: Höhenlage und Exposition (Windrose).</li><li><strong>Details</strong> – warum: Schneedeckenaufbau und Wetter.</li></ol>'+
 P('Der Bericht für die Bayerischen Alpen erscheint im Winter täglich um 18 Uhr und gilt als Prognose für die folgenden 24 Stunden; gültig ist er jeweils von 17 bis 17 Uhr.')+
 H2('🎒 Notfallausrüstung &amp; Notruf')+'<ul style="line-height:1.7;color:#1f2933;"><li>LVS-Gerät (beim Losgehen Gruppencheck), Sonde, Schaufel – jede Person.</li><li>Notruf <strong>112</strong>; die App <strong>SOS EU ALP</strong> übermittelt den Standort an die Leitstelle in Bayern, Tirol oder Südtirol.</li></ul>'+
 '<p><a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">→ Aktueller Lawinenlagebericht Bayern</a></p>'+
 quellen([('EAWS – Europäische Lawinengefahrenskala (PDF)','https://www.avalanches.org/wp-content/uploads/2022/09/Europaische_Lawinengefahrenskala-EAWS.pdf'),
          ('DAV – Was steckt hinter dem Lawinenlagebericht?','https://www.alpenverein.de/artikel/was-steckt-hinter-dem-lawinenlagebericht_bb0542ff-585f-48f5-bdc6-1476865386f6'),
          ('Panorama 6/2019 – Der optimierte Lawinenlagebericht (Wie? Was? Wo? Warum?, PDF)','https://lawinenwarndienst.bayern.de/wp-content/uploads/2023/08/Panorama-6-2019-LLB.pdf'),
          ('alpinwelt 1/24 – Veröffentlichung täglich 18 Uhr (PDF)','https://lawinenwarndienst.bayern.de/wp-content/uploads/2024/03/Beitrag_alpinwelt_01-24_Reisner.pdf'),
          ('DAV – Notfall-App SOS EU ALP','https://www.alpenverein.de/artikel/notfall-app-sos-eu-alp_69098d79-169b-40df-8bca-daa419eeced6')]))

for f,body,title,desc in [
  ('content/winter/firstalm-rodelbahn.html',RODEL,'Rodelbahn Obere Firstalm: heute offen? Zeiten, Schlitten leihen','Rodelbahn Obere Firstalm am Spitzingsee: ca. 2,5 km, 250 Hm, abends beleuchtet, Rodelverleih an der Alm – Eckdaten mit Quellen.'),
  ('content/winter/rodeln-familie.html',RODELN,'Rodeln Schliersee, Spitzingsee, Tegernsee: Bahnen im Überblick','Rodeln am Schliersee, Spitzingsee und Tegernsee: Obere Firstalm (2,5 km, abends beleuchtet), Neureuth, Riederstein, Hirschberg, Wallberg und Blomberg.'),
  ('content/winter/skitouren-anfaenger.html',EINSTEIGER,'Skitouren für Einsteiger am Spitzingsee','Leichte Einstiegs-Skitouren am Spitzingsee: Brecherspitz-Westgipfel, Taubenstein, Rotwand – plus Checkliste vor der ersten Tour, mit Quellen.'),
  ('content/winter/lawinenkunde-grundlagen.html',LAWINE,'Lawinenkunde – Gefahrenstufen und Lagebericht','Lawinenkunde-Grundlagen: die fünf europäischen Gefahrenstufen, Aufbau des Lawinenlageberichts Bayern, Notfallausrüstung und Notruf – mit Quellen.'),
  ('content/winter/langlauf/index.html',LL,'Langlauf am Spitzingsee & Schliersee – Loipen','Loipen am Spitzingsee und Schliersee: Valepper-Almen-Loipe 6,5 km, Langlaufzentrum Albert-Link-Hütte, Loipen in Neuhaus und Schliersee – mit Quellen.')]:
    s=open(f,encoding='utf-8').read(); a=s.find('<main'); b=s.find('</main>')+7
    head,tail=s[:a],s[b:]
    head=re.sub(r'<title>.*?</title>',f'<title>{E(title)} | alpenexperte.de</title>',head,count=1,flags=re.S)
    head=re.sub(r'(<meta name="description"\s+content=")[^"]*(")',lambda m:m.group(1)+html.escape(desc)+m.group(2),head,count=1)
    head=re.sub(r'(<meta property="og:title" content=")[^"]*(")',lambda m:m.group(1)+html.escape(title)+m.group(2),head)
    head=re.sub(r'(<meta property="og:description" content=")[^"]*(")',lambda m:m.group(1)+html.escape(desc)+m.group(2),head)
    for pat in [r'<!-- ===== BRB ECHTZEIT-FAHRPLAN.*?</div>\s*',r'<section class="quellen-section".*?</section>\s*',r'<!-- URWAHN-AFFILIATE -->.*?<!-- /URWAHN-AFFILIATE -->\s*']:
        tail=re.sub(pat,'',tail,flags=re.S)
    tail=re.sub(r'(<!-- ===== PARTNER-HUB-BOX \(Allgemein\) ===== -->)+','',tail)
    open(f,'w',encoding='utf-8').write(head+body+tail); print('ok',f)

import affiliate_inject; affiliate_inject.main()

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
