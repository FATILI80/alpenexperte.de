#!/usr/bin/env python3
"""Satellit live -> content/satellit/index.html
Bilder: EUMETSAT View (WMS, frei, ohne Anmeldung), Meteosat Third Generation (MTG-I1) und Meteosat (MSG).
Ebenen laut GetCapabilities 22.12.2026: mtg_fd:rgb_geocolour (10 min), mtg_fd:rgb_fog (10 min), mtg_fd:li_afa (Blitze, Lightning Imager)."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL

q = Q('Stand: 25. Dezember 2026.')
EV = ('EUMETSAT View – frei zugängliche Satellitenbilder (WMS-Dienst)', 'https://view.eumetsat.int/')
MTG = ('EUMETSAT – Meteosat Third Generation (MTG): Imager und Lightning Imager', 'https://www.eumetsat.int/meteosat-third-generation')
M12 = ('EUMETSAT – Meteosat-12 übernimmt den Dienst über dem Golf von Guinea', 'https://www.eumetsat.int/node/4375')
GC = ('RGB Satellite Community – GeoColour: Farben bei Tag und Nacht', 'https://rgb-satellite-community.github.io/RGB-Composite-Recipes/latest/other-visualisations/')
LI = ('EUMETSAT – Lightning Imager: Blitze vom geostationären Orbit', 'https://www.eumetsat.int/mtg-lightning-imager')

KN = 'padding:8px 12px;border:1px solid #0c4a6e;border-radius:8px;background:#fff;color:#0c4a6e;font-size:.92rem;font-weight:700;cursor:pointer;min-height:40px;'
KARTE = (
    '<link rel="stylesheet" href="/vendor/leaflet-1.9.4/leaflet.css"/>'
    '<div style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:12px;margin:12px 0;">'
    '<div role="group" aria-label="Ebene wählen" style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:8px;">'
    f'<button type="button" class="sat-eb" data-eb="wolken" aria-pressed="true" style="{KN}">☁️ Wolken</button>'
    f'<button type="button" class="sat-eb" data-eb="nebel" aria-pressed="false" style="{KN}">🌫️ Nebel</button>'
    f'<button type="button" class="sat-eb" data-eb="blitze" aria-pressed="false" style="{KN}">⚡ Blitze</button></div>'
    '<div id="sat-karte" style="position:relative;isolation:isolate;height:420px;border-radius:10px;background:#0b1530;" role="region" aria-label="Satellitenbild der Alpen"></div>'
    '<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:8px;">'
    f'<button type="button" id="sat-play" style="{KN}">▶ Letzte 3 Stunden abspielen</button>'
    '<label for="sat-zeit" style="font-size:.85rem;color:#334155;">Zeit:</label>'
    '<input id="sat-zeit" type="range" min="0" max="18" value="18" style="flex:1;min-width:140px;accent-color:#0c4a6e;">'
    '<strong id="sat-uhr" style="font-size:.95rem;color:#0c4a6e;min-width:90px;"></strong></div>'
    '<p id="sat-info" style="font-size:.82rem;color:#475569;margin:6px 0 0;"></p>'
    '<p style="font-size:.78rem;color:#64748b;margin:4px 0 0;">Bilder: EUMETSAT (Meteosat). Gelber Punkt: Obere Firstalm.</p>'
    '</div>'
    '<script src="/vendor/leaflet-1.9.4/leaflet.js"></script>'
    r'''<script>
(function(){
if(!window.L)return;
var W='https://view.eumetsat.int/geoserver/ows';
var EB={wolken:{l:'mtg_fd:rgb_geocolour',s:10,t:'Wolken: Tagsüber Echtfarben, nachts Wärmebild: hohe Wolken weißlich, tiefe Wolken und Nebel bläulich. Neues Bild alle 10 Minuten.'},
        nebel:{l:'mtg_fd:rgb_fog',s:10,t:'Nebel-Ansicht: Nebel und tiefe Wolken erscheinen nachts hell grünlich bis gelblich, hohe Wolken rot bis violett.'},
        blitze:{l:'mtg_fd:li_afa',s:10,t:'Blitze (Lightning Imager): farbige Flecken = Fläche, auf der in den letzten Minuten Blitze gezählt wurden. Darunter das Wolkenbild.'}};
var m=L.map('sat-karte',{center:[47.4,11.6],zoom:7,minZoom:4,maxZoom:10});
m.attributionControl.setPrefix('');
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:10,opacity:.35,attribution:'© OpenStreetMap'}).addTo(m);
L.circleMarker([47.6701,11.8540],{radius:7,color:'#0b1530',weight:2,fillColor:'#facc15',fillOpacity:1}).bindTooltip('Obere Firstalm').addTo(m);
var eb='wolken',slider=document.getElementById('sat-zeit'),uhr=document.getElementById('sat-uhr'),info=document.getElementById('sat-info'),knopf=document.getElementById('sat-play'),lauf=0,wunsch=0,sicht=null,lager={};
function zeiten(){var t=Date.now()-30*60000;t=Math.floor(t/600000)*600000;var a=[];for(var i=18;i>=0;i--)a.push(new Date(t-i*600000));return a;}
var Z=zeiten();
function iso(d){return d.toISOString().slice(0,16)+':00Z';}
function hm(d){return d.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit',timeZone:'Europe/Berlin'})+' Uhr';}
/* Ein ganzes Bild je Zeitpunkt (eine Anfrage statt vieler Kacheln). Gezeigt wird es erst, wenn es fertig geladen ist; bis dahin bleibt das vorige stehen. */
function bild(e,i){
 var k=e+iso(Z[i]);if(lager[k])return lager[k];
 var g=m.getBounds().pad(.25),P=L.CRS.EPSG3857,sw=P.project(g.getSouthWest()),no=P.project(g.getNorthEast()),q=m.getSize();
 var url=W+'?service=WMS&request=GetMap&version=1.3.0&styles=&format=image/jpeg&crs=EPSG:3857&layers='+(e==='blitze'?EB.wolken.l+',':'')+EB[e].l+'&width='+Math.round(q.x*1.5)+'&height='+Math.round(q.y*1.5)+'&time='+iso(Z[i])+'&bbox='+[sw.x,sw.y,no.x,no.y].map(Math.round).join(',');
 var b=lager[k]={k:k,s:[]};
 function versuch(n){return new Promise(function(ok){
  var im=new Image(),t=setTimeout(function(){ok(false);},20000);
  im.onload=function(){clearTimeout(t);if(lager[k]!==b){ok(false);return;}var o=L.imageOverlay(im.src,g,{opacity:0,attribution:'EUMETSAT'});b.s=[o];o.once('load',function(){ok(true);});o.addTo(m);};
  im.onerror=function(){clearTimeout(t);if(n)setTimeout(function(){versuch(n-1).then(ok);},800);else ok(false);};
  im.src=url+(n?'':'&n=2');});}
 b.fertig=versuch(1).then(function(r){if(!r&&lager[k]===b)weg(k);return r;});
 return b;}
function weg(k){var b=lager[k];if(!b||b===sicht)return;b.s.forEach(function(s){m.removeLayer(s);});delete lager[k];}
function raeumen(){Object.keys(lager).forEach(weg);}
function zeige(b,i){if(sicht&&sicht!==b)sicht.s.forEach(function(s){s.setOpacity(0);});b.s.forEach(function(s){s.setOpacity(1);});sicht=b;slider.value=i;uhr.textContent=hm(Z[i]);}
function lage(i){var w=++wunsch,b=bild(eb,i);info.textContent=EB[eb].t;uhr.textContent=hm(Z[i])+' …';
 return b.fertig.then(function(g){if(w!==wunsch)return;if(g)zeige(b,i);else uhr.textContent=hm(Z[i])+': Bild fehlt';});}
function stopp(){lauf=0;knopf.textContent='▶ Letzte 3 Stunden abspielen';}
m.on('movestart zoomstart',function(){stopp();raeumen();});
m.on('moveend',function(){lage(+slider.value);});
document.querySelectorAll('.sat-eb').forEach(function(b){b.addEventListener('click',function(){eb=b.getAttribute('data-eb');stopp();raeumen();
 document.querySelectorAll('.sat-eb').forEach(function(x){var an=x===b;x.setAttribute('aria-pressed',an);x.style.background=an?'#0c4a6e':'#fff';x.style.color=an?'#fff':'#0c4a6e';});lage(+slider.value);});});
slider.addEventListener('input',function(){stopp();lage(+slider.value);});
var ruhig=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
knopf.addEventListener('click',function(){
 if(lauf){stopp();return;}
 var nr=lauf=Date.now(),i=0;wunsch++;knopf.textContent='⏸ Anhalten';
 (function weiter(){
  if(lauf!==nr)return;if(i>18){stopp();return;}
  for(var j=i;j<Math.min(19,i+6);j++)bild(eb,j);                 /* fünf Bilder vorausladen */
  var n=i++,b=bild(eb,n),pause=new Promise(function(ok){setTimeout(ok,n?(ruhig?2500:700):0);});
  if(!n)uhr.textContent='lädt …';
  Promise.all([b.fertig,pause]).then(function(r){if(lauf!==nr)return;if(r[0])zeige(b,n);weiter();});
 })();
});
document.querySelector('.sat-eb').click();
})();
</script>''')

b = []
b.append(BOX('Der europäische Wettersatellit Meteosat steht in 36.000 km Höhe fest über dem Äquator, vor der Küste Westafrikas, und fotografiert Europa alle 10 Minuten – Tag und Nacht. '
             'Hier siehst du, wo gerade Wolken, Nebel oder Gewitter sind, und wie sie sich in den letzten drei Stunden bewegt haben.', '#e0f2fe', '#0369a1'))
b.append(H2('karte', '🛰️ Das Satellitenbild'))
b.append(KARTE)
TD = 'padding:7px 8px;border-top:1px solid #e2e8f0;vertical-align:top;'
def _zeile(*z):
    return '<tr>' + ''.join(f'<td style="{TD}">{x}</td>' for x in z) + '</tr>'
SAT = [
    ('<b>Meteosat-12</b> (MTG-I1)<br><small>EUMETSAT</small>', 'Wolken, Nebel und Blitze über Europa, alle 10 Minuten', '<a href="#karte">Satellit live</a> (diese Seite)', 'nur Anzeige, nichts wird gespeichert'),
    ('<b>NOAA-20</b> und <b>Aqua</b><br><small>NOAA / NASA</small>', 'Schneebedeckung, einmal am Tag (Aqua bis 2017, NOAA-20 ab 2018)', '<a href="/content/winter/schneekarte.html">Schneekarte</a>, Vergleich bis 2003', 'nur Anzeige'),
    ('<b>Suomi NPP</b> (bis November 2026), danach <b>NOAA-20</b><br><small>NASA / NOAA</small>', 'nächtliche Helligkeit der Erde („Black Marble“)', '<a href="/content/sternenhimmel/index.html#satellit">Lichtverschmutzung</a> 2012 bis heute', 'Jahreswerte gespeichert, jedes Jahr im März ergänzt'),
    ('<b>Sentinel-2</b> (2A, 2B, 2C)<br><small>ESA / Copernicus</small>', 'Farb- und Infrarotbilder mit 10 bis 20 m Auflösung', '<a href="/content/natur/index.html#waldkrank">Wald von oben</a> (Grünwert seit 2018) und <a href="/content/limnologie/index.html#eis">Eis auf dem Spitzingsee</a> (seit 2016), <a href="/content/winter/schneekarte.html#schneegrenze">Schneegrenze</a>', 'Wald: einmal im Jahr; Seeeis: zweimal pro Woche; Schneegrenze: täglich geprüft, neue Werte bei klarem Himmel'),
    ('<b>Landsat 8</b> und <b>9</b><br><small>NASA / USGS</small>', 'Wärmestrahlung der Oberfläche', '<a href="/content/limnologie/index.html#seetemp">Wassertemperatur von Schliersee und Spitzingsee</a>', 'täglich geprüft, neue Werte bei klarem Himmel'),
    ('<b>Sentinel-1</b> (1C, 1D)<br><small>ESA / Copernicus</small>', 'Radar, sieht durch Wolken und bei Nacht', 'nasser Schnee an den Hängen um die Alm', 'täglich automatisch, <b>noch nicht veröffentlicht</b> (Prüfphase bis zur Schneeschmelze)'),
]
b.append(H2('unsere-satelliten', '📡 Welche Satelliten genutzt werden', 'Daten von elf Satelliten, alle kostenlos zugänglich. Suomi NPP ist seit November 2026 außer Dienst.'))
b.append(P('Alles, was auf alpenexperte.de vom Satelliten kommt, auf einen Blick: woher die Daten stammen, wofür sie dienen und was dauerhaft aufgezeichnet wird. '
           'Die Rohdaten gehören den Betreibern; ausgewertet werden sie hier für die Gegend um die Obere Firstalm, die Quelle steht bei jeder Grafik. Was es sonst noch gibt und was die Daten zeigen, steht im <a href="/content/daten/index.html">Daten-Kompendium</a>.'))
b.append('<div style="overflow-x:auto;margin:8px 0 12px;"><table style="width:100%;border-collapse:collapse;font-size:.9rem;background:#fff;border:1px solid #cbd5e1;">'
         '<thead><tr style="background:#e0f2fe;text-align:left;"><th style="padding:7px 8px;">Satellit</th><th style="padding:7px 8px;">misst</th><th style="padding:7px 8px;">wofür hier</th><th style="padding:7px 8px;">aufgezeichnet?</th></tr></thead><tbody>'
         + ''.join(_zeile(*z) for z in SAT) + '</tbody></table></div>')
b.append(P('<b>Dazu die Raumstation ISS:</b> Messdaten von ihr werden nicht genutzt. Aus ihren öffentlichen Bahndaten wird berechnet, wann sie über der Alm zu sehen ist (<a href="/content/sternenhimmel/index.html#ueberfluege">ISS-Überflüge</a>). Genauso berechnet sind die hellsten anderen Satelliten und frisch gestartete Starlink-Ketten.'))
b.append(H2('aufzeichnungen', '🗂️ Was sonst noch aufgezeichnet wird', 'Messwerte vom Boden – die Grundlage, um Modelle und Satelliten zu prüfen.'))
b.append(UL([
    '<b>Stündlich:</b> Schnee, Temperatur und Wind der Messstationen Brecherspitz und Spitzingsee (Bayerisches Landesamt für Umwelt) neben der Wettermodell-Vorhersage; Niederschlag der DWD-Station an der Oberen Firstalm neben der DWD-Vorhersage; Temperatur unten am See und oben am Gipfel, um Inversionen zu erkennen.',
    '<b>Täglich:</b> Lawinengefahrenstufe der Region und die Sonnenscheindauer laut Wettermodell, dazu Schneehöhe, Wasser im Schnee und Saharastaub laut Modellen des Deutschen Wetterdienstes.',
    '<b>Von Hand:</b> eigene Beobachtungen an der Alm – Nebel, Neuschnee, Zustand der Rodelbahn.',
    'Wozu das alles? Die Frage ist, wie gut Vorhersagen und Satelliten hier oben wirklich treffen. Erste Zwischenstände zur Vorhersage stehen schon auf der Seite. Ein Urteil gibt es erst nach einem ganzen Winter. Welche Fragen geprüft werden und wo du die Daten laden kannst, steht auf der <a href="/content/methodik/index.html">Methodenseite</a>.',
]))
b.append(H2('lesen', '🔎 So nutzt du die Bilder'))
b.append(UL([
    '<b>Sonne über dem Nebel?</b> Liegt im Tal von Schliersee und Miesbach eine graue Fläche, aber über den Bergen um den gelben Punkt ist es klar, dann hängt der Nebel unten – oben an der Alm scheint oft die Sonne. Ob es dazu oben wärmer ist, zeigt die <a href="/content/winter/index.html">Inversions-Messung im Winter-Guide</a>. Wie oft das im Winter vorkommt, steht in den <a href="/content/klima/region.html#inversion">Langzeit-Auswertungen</a>.',
    '<b>Nebel-Ansicht:</b> Sie ist für die Nacht und den frühen Morgen gemacht. Tagsüber sind die Farben schwerer zu deuten.',
    '<b>Gewitter im Sommer:</b> Mit „Blitze“ siehst du, wo es gerade blitzt. Das Bild ist aber schon mindestens eine halbe Stunde alt, ein Gewitter kann inzwischen viel näher sein. Warte unterwegs nicht auf das nächste Bild: Bei dunklen Wolken oder Donner sofort absteigen. Für die Entfernung eines Gewitters, das du hörst, gibt es den <a href="/content/werkzeuge/index.html#wz-gewitter">Blitz-Donner-Rechner</a>.',
    '<b>Abspielen:</b> Der Knopf zeigt die letzten drei Stunden in 10-Minuten-Schritten. So erkennst du, wohin Wolken und Gewitter ziehen.',
]))
b.append(H2('wie', '🔬 Woher die Bilder kommen'))
b.append(P('Die Bilder kommen von Meteosat der dritten Generation (MTG), dem neuen europäischen Wettersatelliten. Sein Kamera-Instrument liefert für Europa alle 10 Minuten ein Bild, '
           'sein Lightning Imager erfasst Blitze.' + q(*MTG) + q(*LI) + q(*M12)
           + ' Zu sehen sind die frei zugänglichen Bilder aus dem Kartendienst von EUMETSAT, unverändert.' + q(*EV)))
b.append(H2('grenzen', '⚠️ Was die Bilder nicht können'))
b.append(UL([
    'Ein Bildpunkt ist über den Alpen etwa 2 bis 3 km groß. Einzelne Hänge siehst du nicht, wohl aber, ob das Tal im Nebel liegt.',
    'Nachts zeigt „Wolken“ ein Wärmebild: Hohe Wolken sind weißlich, tiefe Wolken und Nebel bläulich. Die gelben Lichter der Städte sind eine feste Karte, kein Livebild.' + q(*GC) + ' Dünner Nebel fällt darin leicht durch, besser siehst du ihn in der Nebel-Ansicht.',
    'Die Blitz-Ebene ist keine Unwetterwarnung. Amtliche Warnungen gibt der <a href="https://www.dwd.de/warnungen" target="_blank" rel="noopener">Deutsche Wetterdienst</a> heraus.',
    'Das neueste Bild ist hier 30 bis 40 Minuten alt, denn so lange brauchen Aufnahme und Aufbereitung. Das gilt auch für die Blitze.',
]))
b.append(H2('weiter', '🔗 Weiter'))
b.append(UL(['<a href="/wetter-webcams.html">Wetter, Webcams & Lawinenlage</a>',
             '<a href="/content/winter/schneekarte.html">Schneekarte vom Satelliten</a> (einmal am Tag, bis 2003 zurück)',
             '<a href="/content/sternenhimmel/index.html">Sternenhimmel</a>: klare Nacht? Erst hier die Wolken prüfen.']))
b.append(q.liste())

seite('content/satellit/index.html', 'Satellit live: Wolken, Nebel und Blitze über Spitzingsee und Alpen',
      '🛰️ Satellit live: Wolken, Nebel, Blitze',
      'Das aktuelle Meteosat-Bild der Alpen alle 10 Minuten: Liegt Nebel im Tal und oben scheint die Sonne? Ziehen Gewitter heran? Mit Rückblick auf die letzten drei Stunden.',
      '', [('karte', 'Karte'), ('unsere-satelliten', 'Die Satelliten'), ('aufzeichnungen', 'Aufzeichnungen'), ('lesen', 'Nutzen'), ('wie', 'Woher'), ('grenzen', 'Grenzen'), ('quellen', 'Quellen')],
      ''.join(b),
      'Live-Satellitenbild (Meteosat, alle 10 Minuten) für Spitzingsee, Schliersee und Tegernsee: Wolken, Nebel und Blitze, mit Rückblick auf drei Stunden. Daten: EUMETSAT.',
      '<a href="/wetter-webcams.html">Wetter</a> › Satellit live',
      '← <a href="/wetter-webcams.html">Wetter & Webcams</a> · <a href="/content/winter/schneekarte.html">Schneekarte</a>')
import seo_inject; seo_inject.main()
