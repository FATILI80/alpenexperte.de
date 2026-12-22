#!/usr/bin/env python3
"""Satellit live -> content/satellit/index.html
Bilder: EUMETSAT View (WMS, frei, ohne Anmeldung), Meteosat Third Generation (MTG-I1) und Meteosat (MSG).
Ebenen laut GetCapabilities 22.12.2026: mtg_fd:rgb_geocolour (10 min), mtg_fd:rgb_fog (10 min), mtg_fd:li_afa (Blitze, Lightning Imager)."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL

q = Q('Stand: 22. Dezember 2026.')
EV = ('EUMETSAT View – frei zugängliche Satellitenbilder (WMS-Dienst)', 'https://view.eumetsat.int/')
MTG = ('EUMETSAT – Meteosat Third Generation (MTG): Imager und Lightning Imager', 'https://www.eumetsat.int/meteosat-third-generation')
LI = ('EUMETSAT – Lightning Imager: Blitze vom geostationären Orbit', 'https://www.eumetsat.int/mtg-lightning-imager')

KN = 'padding:8px 12px;border:1px solid #0c4a6e;border-radius:8px;background:#fff;color:#0c4a6e;font-size:.92rem;font-weight:700;cursor:pointer;min-height:40px;'
KARTE = (
    '<link rel="stylesheet" href="/vendor/leaflet-1.9.4/leaflet.css"/>'
    '<div style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:12px;margin:12px 0;">'
    '<div role="group" aria-label="Ebene wählen" style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:8px;">'
    f'<button type="button" class="sat-eb" data-eb="wolken" aria-pressed="true" style="{KN}">☁️ Wolken</button>'
    f'<button type="button" class="sat-eb" data-eb="nebel" aria-pressed="false" style="{KN}">🌫️ Nebel</button>'
    f'<button type="button" class="sat-eb" data-eb="blitze" aria-pressed="false" style="{KN}">⚡ Blitze</button></div>'
    '<div id="sat-karte" style="height:420px;border-radius:10px;background:#0b1530;" role="region" aria-label="Satellitenbild der Alpen"></div>'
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
var EB={wolken:{l:'mtg_fd:rgb_geocolour',s:10,t:'Wolken: Tagsüber Echtfarben, nachts Infrarot (weiß = hohe, kalte Wolken). Neues Bild alle 10 Minuten.'},
        nebel:{l:'mtg_fd:rgb_fog',s:10,t:'Nebel-Ansicht: Nebel und tiefe Wolken erscheinen nachts hell grünlich bis gelblich, hohe Wolken rot bis violett.'},
        blitze:{l:'mtg_fd:li_afa',s:10,t:'Blitze (Lightning Imager): farbige Flecken = Fläche, auf der in den letzten Minuten Blitze gezählt wurden. Darunter das Wolkenbild.'}};
var m=L.map('sat-karte',{center:[47.4,11.6],zoom:7,minZoom:4,maxZoom:10});
m.attributionControl.setPrefix('');
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:10,opacity:.35,attribution:'© OpenStreetMap'}).addTo(m);
L.circleMarker([47.6701,11.8540],{radius:7,color:'#0b1530',weight:2,fillColor:'#facc15',fillOpacity:1}).bindTooltip('Obere Firstalm').addTo(m);
var eb='wolken',schichten=[],slider=document.getElementById('sat-zeit'),uhr=document.getElementById('sat-uhr'),info=document.getElementById('sat-info'),lauf=null;
function zeiten(){var t=Date.now()-30*60000;t=Math.floor(t/600000)*600000;var a=[];for(var i=18;i>=0;i--)a.push(new Date(t-i*600000));return a;}
var Z=zeiten();
function iso(d){return d.toISOString().slice(0,16)+':00Z';}
function hm(d){return d.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit',timeZone:'Europe/Berlin'})+' Uhr';}
function lage(i){
 schichten.forEach(function(s){m.removeLayer(s);});schichten=[];
 var opt={format:'image/png',transparent:true,version:'1.3.0',time:iso(Z[i]),attribution:'EUMETSAT'};
 if(eb==='blitze')schichten.push(L.tileLayer.wms(W,Object.assign({},opt,{layers:EB.wolken.l,transparent:false})).addTo(m));
 schichten.push(L.tileLayer.wms(W,Object.assign({},opt,{layers:EB[eb].l})).addTo(m));
 uhr.textContent=hm(Z[i]);info.textContent=EB[eb].t;
}
document.querySelectorAll('.sat-eb').forEach(function(b){b.addEventListener('click',function(){eb=b.getAttribute('data-eb');
 document.querySelectorAll('.sat-eb').forEach(function(x){var an=x===b;x.setAttribute('aria-pressed',an);x.style.background=an?'#0c4a6e':'#fff';x.style.color=an?'#fff':'#0c4a6e';});lage(+slider.value);});});
slider.addEventListener('input',function(){lage(+slider.value);});
var ruhig=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
document.getElementById('sat-play').addEventListener('click',function(){
 if(lauf){clearInterval(lauf);lauf=null;this.textContent='▶ Letzte 3 Stunden abspielen';return;}
 var i=0,b=this;b.textContent='⏸ Anhalten';
 lauf=setInterval(function(){slider.value=i;lage(i);i++;if(i>18){clearInterval(lauf);lauf=null;b.textContent='▶ Letzte 3 Stunden abspielen';}},ruhig?2500:1200);
});
document.querySelector('.sat-eb').click();
})();
</script>''')

b = []
b.append(BOX('<b>Kurz gesagt:</b> Der europäische Wettersatellit Meteosat steht in 36.000 km Höhe fest über Afrika und fotografiert Europa alle 10 Minuten – Tag und Nacht. '
             'Hier siehst du, wo gerade Wolken, Nebel oder Gewitter sind, und wie sie sich in den letzten drei Stunden bewegt haben.', '#e0f2fe', '#0369a1'))
b.append(H2('karte', '🛰️ Das Satellitenbild'))
b.append(KARTE)
b.append(H2('lesen', '🔎 So nutzt du die Bilder'))
b.append(UL([
    '<b>Sonne über dem Nebel?</b> Liegt im Tal von Schliersee und Miesbach eine graue Fläche, aber über den Bergen um den gelben Punkt ist es klar, dann hängt der Nebel unten – oben an der Alm scheint oft die Sonne. Ob es dazu oben wärmer ist, zeigt die <a href="/content/winter/index.html">Inversions-Messung im Winter-Guide</a>.',
    '<b>Nebel-Ansicht:</b> Sie ist für die Nacht und den frühen Morgen gemacht. Tagsüber sind die Farben schwerer zu deuten.',
    '<b>Gewitter im Sommer:</b> Mit „Blitze“ siehst du, wo es gerade blitzt. Ziehen die Flecken in den letzten Bildern auf die Alpen zu, rechtzeitig absteigen. Für die Entfernung eines Gewitters, das du hörst, gibt es den <a href="/content/werkzeuge/index.html#wz-gewitter">Blitz-Donner-Rechner</a>.',
    '<b>Abspielen:</b> Der Knopf zeigt die letzten drei Stunden in 10-Minuten-Schritten. So erkennst du, wohin Wolken und Gewitter ziehen.',
]))
b.append(H2('wie', '🔬 Woher die Bilder kommen'))
b.append(P('Die Bilder kommen von Meteosat der dritten Generation (MTG), dem neuen europäischen Wettersatelliten. Sein Kamera-Instrument liefert für Europa alle 10 Minuten ein Bild, '
           'sein Lightning Imager zählt Blitze fast ohne Verzögerung.' + q(*MTG) + q(*LI)
           + ' Wir zeigen die frei zugänglichen Bilder aus dem Kartendienst von EUMETSAT, ohne sie zu verändern.' + q(*EV)))
b.append(H2('grenzen', '⚠️ Was die Bilder nicht können'))
b.append(UL([
    'Ein Bildpunkt ist über den Alpen etwa 2 bis 3 km groß. Einzelne Hänge siehst du nicht, wohl aber, ob das Tal im Nebel liegt.',
    'Nachts zeigt „Wolken“ ein Wärmebild: Hohe, kalte Wolken sind hell, tiefer Nebel ist darin kaum zu sehen – dafür ist die Nebel-Ansicht da.',
    'Die Blitz-Ebene ist ein Hinweis, keine Unwetterwarnung. Amtliche Warnungen gibt der Deutsche Wetterdienst heraus.',
    'Die Bilder erscheinen mit etwa 20 bis 30 Minuten Verzögerung.',
]))
b.append(H2('weiter', '🔗 Weiter'))
b.append(UL(['<a href="/wetter-webcams.html">Wetter, Webcams & Lawinenlage</a>',
             '<a href="/content/winter/schneekarte.html">Schneekarte vom Satelliten</a> (einmal am Tag, bis 2003 zurück)',
             '<a href="/content/sternenhimmel/index.html">Sternenhimmel</a>: klare Nacht? Erst hier die Wolken prüfen.']))
b.append(q.liste())

seite('content/satellit/index.html', 'Satellit live: Wolken, Nebel und Blitze über Spitzingsee und Alpen',
      '🛰️ Satellit live: Wolken, Nebel, Blitze',
      'Das aktuelle Meteosat-Bild der Alpen alle 10 Minuten: Liegt Nebel im Tal und oben scheint die Sonne? Ziehen Gewitter heran? Mit Rückblick auf die letzten drei Stunden.',
      '', [('karte', 'Karte'), ('lesen', 'Nutzen'), ('wie', 'Woher'), ('grenzen', 'Grenzen'), ('quellen', 'Quellen')],
      ''.join(b),
      'Live-Satellitenbild (Meteosat, alle 10 Minuten) für Spitzingsee, Schliersee und Tegernsee: Wolken, Nebel und Blitze, mit Rückblick auf drei Stunden. Daten: EUMETSAT.',
      '<a href="/wetter-webcams.html">Wetter</a> › Satellit live',
      '← <a href="/wetter-webcams.html">Wetter & Webcams</a> · <a href="/content/winter/schneekarte.html">Schneekarte</a>')
import seo_inject; seo_inject.main()
