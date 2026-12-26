#!/usr/bin/env python3
"""Schneekarte vom Satelliten -> content/winter/schneekarte.html
Kartenbilder: NASA GIBS (frei, ohne Anmeldung). Ab 2018 VIIRS auf NOAA-20, davor MODIS auf Aqua (ab 2003).
Getestet 21.12.2026: Kacheln für beide Satelliten abrufbar, CORS erlaubt."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL
import schneegrenze_grafik

q = Q('Stand: 21. Dezember 2026.')
GIBS = ('NASA Global Imagery Browse Services (GIBS) – Kartenbilder der Erdbeobachtungssatelliten', 'https://nasa-gibs.github.io/gibs-api-docs/')
WV = ('NASA Worldview – dieselben Bilder in voller Auswahl', 'https://worldview.earthdata.nasa.gov/')
VSNOW = ('NASA – VIIRS-Schneeprodukt (NDSI, aus dem MODIS-Verfahren abgeleitet)', 'https://viirsland.gsfc.nasa.gov/Products/NASA/SnowESDR.html')
NSIDC = ('NSIDC – MODIS/VIIRS Snow Cover Daily (Datenbeschreibung)', 'https://nsidc.org/data/vnp10a1')

FELD = 'padding:8px 12px;border:1px solid #94a3b8;border-radius:8px;background:#fff;font-size:1rem;color:#0f172a;'
KN = 'padding:8px 12px;border:1px solid #0c4a6e;border-radius:8px;background:#0c4a6e;color:#fff;font-size:.95rem;font-weight:700;cursor:pointer;'
KN2 = 'padding:8px 12px;border:1px solid #0c4a6e;border-radius:8px;background:#fff;color:#0c4a6e;font-size:.95rem;font-weight:700;cursor:pointer;'
LEG = ('<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:.85rem;color:#1f2933;margin:6px 0 2px;">'
       '<span>Schnee:</span><span style="display:inline-flex;border-radius:4px;overflow:hidden;border:1px solid #cbd5e1;">'
       + ''.join(f'<span style="width:28px;height:12px;background:{c};display:inline-block;"></span>' for c in ('#f0f08c', '#f0d28c', '#f0b48c', '#f0968a', '#f07a80'))
       + '</span><span>wenig → geschlossen</span><span style="margin-left:6px;">Kein Farbfleck = kein Schnee <b>oder</b> Wolken</span></div>')

KARTE = (
    '<link rel="stylesheet" href="/vendor/leaflet-1.9.4/leaflet.css"/>'
    '<div style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:12px;margin:12px 0;">'
    '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:8px;">'
    f'<button type="button" id="sk-zur" style="{KN2}" aria-label="Einen Tag zurück">◀ Tag</button>'
    '<strong id="sk-datum" style="min-width:150px;text-align:center;font-size:1.05rem;color:#0c4a6e;"></strong>'
    f'<button type="button" id="sk-vor" style="{KN2}" aria-label="Einen Tag vor">Tag ▶</button>'
    f'<button type="button" id="sk-heute" style="{KN}">Neuestes Bild</button></div>'
    '<div id="sk-a" style="height:340px;border-radius:10px;" role="region" aria-label="Schneekarte für den gewählten Tag"></div>'
    '<p id="sk-a-info" style="font-size:.8rem;color:#475569;margin:4px 0 12px;"></p>'
    '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:8px;">'
    '<label for="sk-jahr" style="font-weight:700;color:#0c4a6e;">Vergleich: derselbe Tag im Jahr</label>'
    f'<select id="sk-jahr" style="{FELD}width:auto;"></select></div>'
    '<div id="sk-b" style="height:340px;border-radius:10px;" role="region" aria-label="Schneekarte für denselben Tag in einem anderen Jahr"></div>'
    '<p id="sk-b-info" style="font-size:.8rem;color:#475569;margin:4px 0 0;"></p>'
    + LEG +
    '<p style="font-size:.78rem;color:#64748b;margin:6px 0 0;">Kartenbilder: NASA GIBS / Worldview. Hintergrund ist das echte Satellitenfoto desselben Tages – so siehst du, ob Wolken die Sicht verdecken.</p>'
    '</div>'
    '<style id="karte-ebene">.leaflet-container{position:relative;isolation:isolate}</style><script src="/vendor/leaflet-1.9.4/leaflet.js"></script>'
    r'''<script>
(function(){
if(!window.L)return;
var G='https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/';
function berlin(d){return new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Berlin'}).format(d);}
function sat(t){return t>='2018-01-01'?{n:'VIIRS auf NOAA-20',f:'VIIRS_NOAA20_CorrectedReflectance_TrueColor',s:'VIIRS_NOAA20_NDSI_Snow_Cover'}:{n:'MODIS auf Aqua',f:'MODIS_Aqua_CorrectedReflectance_TrueColor',s:'MODIS_Aqua_NDSI_Snow_Cover'};}
function hell(t){var p=t.split('-');return p[2]+'.'+p[1]+'.'+p[0];}
function plus(t,n){var d=new Date(t+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10);}
var ORTE=[['Obere Firstalm',47.6701,11.8540],['Spitzingsee',47.6620,11.8906],['Schliersee',47.7360,11.8600],['Tegernsee',47.7090,11.7580],['Bayrischzell',47.6740,12.0130],['Miesbach',47.7890,11.8330]];
function karte(id){
 var m=L.map(id,{center:[47.70,11.87],zoom:10,minZoom:7,maxZoom:11,attributionControl:true,zoomControl:true});
 m.attributionControl.setPrefix('');
 ORTE.forEach(function(o){L.circleMarker([o[1],o[2]],{radius:o[0]=='Obere Firstalm'?6:4,color:'#0c4a6e',weight:2,fillColor:o[0]=='Obere Firstalm'?'#facc15':'#fff',fillOpacity:1}).bindTooltip(o[0],{permanent:o[0]=='Obere Firstalm',direction:'right'}).addTo(m);});
 return {m:m,f:null,s:null};
}
function setz(k,t,info){
 var a=sat(t);
 if(k.f)k.m.removeLayer(k.f); if(k.s)k.m.removeLayer(k.s);
 k.f=L.tileLayer(G+a.f+'/default/'+t+'/GoogleMapsCompatible_Level9/{z}/{y}/{x}.jpg',{maxNativeZoom:9,maxZoom:11,attribution:'NASA GIBS'}).addTo(k.m);
 k.s=L.tileLayer(G+a.s+'/default/'+t+'/GoogleMapsCompatible_Level8/{z}/{y}/{x}.png',{maxNativeZoom:8,maxZoom:11,opacity:.85}).addTo(k.m);
 k.f.bringToBack();
 document.getElementById(info).textContent=hell(t)+' · Satellit: '+a.n+' · ein Bildpunkt Schnee ≈ 500 m';
}
var A=karte('sk-a'),B=karte('sk-b'),jetzt=new Date(),heute=berlin(jetzt),sperr=false;
var stunde=+new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Berlin',hour:'2-digit',hour12:false}).format(jetzt);
// Das Bild von heute liegt meist erst am Nachmittag vor: vorher mit gestern starten
var start=stunde<15?plus(heute,-1):heute, tag=start;
function sync(x,y){x.m.on('moveend',function(){if(sperr)return;sperr=true;y.m.setView(x.m.getCenter(),x.m.getZoom(),{animate:false});sperr=false;});}
sync(A,B);sync(B,A);
var J=document.getElementById('sk-jahr'),j0=+heute.slice(0,4);
for(var j=j0-1;j>=2003;j--){var o=document.createElement('option');o.value=j;o.textContent=j;J.appendChild(o);}
function zeig(){
 document.getElementById('sk-datum').textContent=hell(tag);
 document.getElementById('sk-vor').disabled=(tag>=heute);
 setz(A,tag,'sk-a-info');
 if(tag===heute&&stunde<15)document.getElementById('sk-a-info').textContent+=' · Das Bild von heute kommt meist erst am Nachmittag – bis dahin bleibt die Karte dunkel.';
 var t2=J.value+tag.slice(4); if(t2.slice(5)=='02-29')t2=J.value+'-02-28';
 setz(B,t2,'sk-b-info');
}
document.getElementById('sk-zur').onclick=function(){tag=plus(tag,-1);zeig();};
document.getElementById('sk-vor').onclick=function(){if(tag<heute){tag=plus(tag,1);zeig();}};
document.getElementById('sk-heute').onclick=function(){tag=start;zeig();};
J.onchange=zeig;
zeig();
})();
</script>''')

b = []
b.append(BOX('<b>Kurz gesagt:</b> Zwei Wettersatelliten der NASA fotografieren die Alpen jeden Tag. Aus dem Bild wird berechnet, wo Schnee liegt. '
             'Oben wählst du den Tag, unten vergleichst du ihn mit demselben Tag in einem anderen Jahr – zurück bis 2003.', '#e0f2fe', '#0369a1'))
b.append(H2('karte', '🛰️ Die Schneekarte'))
b.append(KARTE)
S2 = ('Copernicus Sentinel-2 L2A, Szenenklassifikation (SCL) – über Earth Search (Element 84)', 'https://registry.opendata.aws/sentinel-2-l2a-cogs/')
GLO = ('Copernicus DEM GLO-30 – Höhenmodell (ESA, AWS Open Data)', 'https://registry.opendata.aws/copernicus-dem/')
_sg, _n = schneegrenze_grafik.grafik()
b.append(H2('schneegrenze', '📉 Schneegrenze vom Satelliten'))
b.append(P('Ab welcher Höhe ist es rund um die Alm weiß? Das wird aus jeder klaren Aufnahme der Sentinel-2-Satelliten berechnet – '
           'auf 20 Meter genau, für Brecherspitz, Bodenschneid, Rotwand und den Spitzingsee. Die gestrichelte Linie ist die Höhe der Oberen Firstalm.' + q(*S2)))
b.append('<div style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:12px 14px;margin:8px 0 6px;">' + _sg + '</div>')
b.append(BOX('<strong>So wird gerechnet:</strong> Für jede 50-Meter-Höhenstufe wird gezählt, welcher Anteil der Flächen als Schnee erkannt wird (Höhen aus dem Copernicus-Höhenmodell).'
             ' Schneegrenze ist die unterste Stufe, ab der alle höheren Stufen zu mindestens der Hälfte weiß sind. Wald zählt nicht mit, weil der Satellit dort nur die Baumkronen sieht – nur Wiesen, Almen, Pisten und Fels.'
             ' Eine Aufnahme zählt nur, wenn mindestens 60 % dieser Flächen frei von Wolken und Schatten sind. Deshalb gibt es bei trübem Wetter oft tagelang keinen neuen Punkt.'
             f' Bisher {_n} gültige Aufnahmen seit Herbst 2017; jeden Tag wird geprüft, ob eine neue dazukommt.' + q(*GLO)))
b.append(H2('lesen', '🔎 So liest du die Karte'))
b.append(UL([
    '<b>Gelb bis Rot</b> ist Schnee. Je röter, desto geschlossener die Schneedecke im Bildpunkt.' + q(*GIBS),
    '<b>Kein Farbfleck</b> heißt: dort hat der Satellit keinen Schnee erkannt <b>oder</b> er konnte wegen Wolken nicht hinsehen. Deshalb liegt darunter das echte Satellitenfoto vom selben Tag: Weiße, flauschige Flächen ohne Farbe sind Wolken.',
    '<b>Ein Bildpunkt ist etwa 500 m groß.</b> Die Rodelbahn oder ein einzelner Hang sind darauf nicht zu sehen, wohl aber, ob der Spitzingkessel, das Tal von Schliersee oder die Hänge über dem Tegernsee weiß sind.',
    '<b>Das Bild entsteht gegen Mittag</b>, wenn der Satellit über Bayern fliegt. Das Bild von heute erscheint meist erst am Nachmittag. Deshalb zeigt die Karte vor 15 Uhr zuerst das Bild von gestern.',
]))
b.append(H2('wie', '🔬 Wie der Satellit Schnee erkennt'))
b.append(P('Schnee ist im sichtbaren Licht sehr hell, schluckt aber kurzwelliges Infrarot fast vollständig. Wolken sind in beiden Bereichen hell. '
           'Aus diesem Unterschied rechnet der Satellit einen Schneeindex (NDSI, Normalized Difference Snow Index): Er ist hoch, wo es im sichtbaren Licht hell und im Infrarot dunkel ist.'
           + q(*VSNOW) + q(*NSIDC)))
b.append(P('Bis Ende 2017 zeigt die Karte Bilder des MODIS-Instruments auf dem Satelliten Aqua, ab 2018 die des Nachfolgers VIIRS auf NOAA-20. '
           'Beide arbeiten nach demselben Verfahren; ganz genau gleich sind die Werte trotzdem nicht. Für den Blick „weiß oder nicht“ reicht das gut.' + q(*VSNOW)))
b.append(H2('grenzen', '⚠️ Was die Karte nicht kann'))
b.append(UL([
    'Sie misst <b>keine Schneehöhe</b>. Wie viel Schnee liegt, steht im <a href="/content/winter/index.html">Winter-Guide</a> mit den Messwerten von Brecherspitz und Spitzingsee.',
    'Im <b>Wald</b> sieht der Satellit oft nur die grünen Baumkronen und erkennt den Schnee am Boden schlechter.',
    'Bei <b>Nebel oder Hochnebel</b> im Tal sieht er nur die Wolkendecke. Dann hilft der Blick auf die Webcams.',
]))
b.append(H2('weiter', '🔗 Weiter'))
b.append(UL(['<a href="/content/winter/index.html">Winter-Guide</a> mit Messwerten, Ampel und Touren.',
             '<a href="/content/klima/index.html#langzeit-schnee">20 Winter Schneemessung am Spitzingsee</a>.',
             'Alle Satellitenbilder in voller Auswahl: <a href="https://worldview.earthdata.nasa.gov/" target="_blank" rel="noopener">NASA Worldview</a>.' + q(*WV)]))
b.append(q.liste())

seite('content/winter/schneekarte.html', 'Schneekarte vom Satelliten – Spitzingsee, Schliersee, Tegernsee',
      '🛰️ Schneekarte vom Satelliten',
      'Wo liegt heute Schnee rund um den Spitzingsee – und wie war es am selben Tag vor einem, fünf oder zwanzig Jahren? Tägliche Satellitenbilder der NASA, zurück bis 2003.',
      '', [('karte', 'Karte'), ('schneegrenze', 'Schneegrenze'), ('lesen', 'Lesen'), ('wie', 'Wie'), ('grenzen', 'Grenzen'), ('quellen', 'Quellen')],
      ''.join(b),
      'Tägliche Schneekarte vom Satelliten für Spitzingsee, Schliersee und Tegernsee: Tag wählen, mit demselben Tag in früheren Jahren vergleichen (ab 2003). Daten: NASA GIBS.',
      '<a href="/content/winter/index.html">Winter</a> › Schneekarte',
      '← <a href="/content/winter/index.html">Winter-Guide</a> · <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn Obere Firstalm</a>')
import seo_inject; seo_inject.main()
