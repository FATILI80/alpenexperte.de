#!/usr/bin/env python3
"""„Welcher Berg ist das?“ – Rundumblick von der Oberen Firstalm (Augenhöhe 1,7 m über Gelände).
Horizont aus Copernicus GLO-30 DEM mit Erdkrümmung und Refraktion (k=0,13), Gipfel aus OpenStreetMap (natural=peak) – Berechnung: scripts/panorama.py (Branch auswertung).
Baut content/panorama/index.html."""
import json, sys
sys.path.insert(0, 'routing')
from kern import seite, H2, P

d = json.load(open('routing/panorama_firstalm.json', encoding='utf-8'))
hz = d['horizont']; st = d['schritt']; k = int(round(0.25 / st))
H = [round(max(hz[i:i + k]), 2) for i in range(0, len(hz), k)]   # 0,25°-Raster, Maximum je Zelle
import math
G = [dict(n=g['n'], e=g['e'], az=g['az'], w=g['w'], d=g['d'], knapp=g['frei'] < 0.1, weg=0) for g in d['gipfel']]
for g in d['alle']:   # knapp verdeckt: weniger als 80 m fehlen (Wald und Standort auf der Alm machen hier den Unterschied)
    fehl = -g['frei'] * math.pi / 180 * g['d'] * 1000
    if not g['sicht'] and fehl < 80 and g['e'] >= 1300:
        G.append(dict(n=g['n'], e=g['e'], az=g['az'], w=g['w'], d=g['d'], knapp=False, weg=round(fehl)))
DATA = json.dumps(dict(h=H, s=0.25, g=G), ensure_ascii=False, separators=(',', ':'))
CSS = ('<style>.pa-w{position:relative;border-radius:14px;overflow:hidden;border:1px solid #cbd5e1;background:#0f2942}'
       '.pa-s{overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;scroll-behavior:smooth}.pa-s svg{display:block}'
       '.pa-c{position:absolute;left:50%;top:0;bottom:0;width:2px;background:rgba(234,88,12,.9);pointer-events:none;display:none}'
       '.pa-r{position:absolute;left:50%;transform:translateX(-50%);bottom:40px;background:rgba(15,41,66,.85);color:#fff;border-radius:999px;padding:4px 12px;font:700 .9rem system-ui;pointer-events:none}'
       '.pa-a{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.pa-a button{border:2px solid #2e7d32;background:#fff;color:#14532d;border-radius:999px;padding:9px 14px;font:700 .92rem system-ui;min-height:44px;cursor:pointer}'
       '.pa-a button.an{background:#14532d;color:#fff}#pa-info{background:#fff;border:1px solid #d1e7d6;border-left:6px solid #2e7d32;border-radius:12px;padding:10px 14px;margin:10px 0;min-height:24px}</style>')
UI = ('<div class="pa-w"><div class="pa-s" id="pa-s"></div><div class="pa-c" id="pa-c"></div><div class="pa-r" id="pa-r">Richtung</div></div>'
      '<div class="pa-a"><button type="button" data-go="0">N</button><button type="button" data-go="90">O</button><button type="button" data-go="180">S</button><button type="button" data-go="270">W</button>'
      '<button type="button" id="pa-komp">🧭 Mit dem Handy drehen</button></div><div id="pa-info" aria-live="polite">Tippe auf einen Gipfelnamen.</div>')
JS = '<script>(function(){var D=' + DATA + r''';
var PX=9,TOP=170,BASE=60,MIN=-2,W=360*PX,Hmax=Math.max.apply(null,D.h),HH=TOP+(Hmax-MIN)*PX+BASE;
function y(a){return TOP+(Hmax-a)*PX}
var pts=[];D.h.forEach(function(a,i){pts.push((i*D.s*PX).toFixed(1)+','+y(Math.max(a,MIN)).toFixed(1))});
function poly(off){return '<polygon points="'+off+',' +HH+' '+pts.map(function(p){var q=p.split(',');return (parseFloat(q[0])+off).toFixed(1)+','+q[1]}).join(' ')+' '+(W+off)+','+HH+'" fill="url(#pa-berg)"/>'}
var s='<svg xmlns="http://www.w3.org/2000/svg" width="'+(W*2)+'" height="'+HH+'" viewBox="0 0 '+(W*2)+' '+HH+'" role="img" aria-label="Rundumblick von der Oberen Firstalm mit Gipfelnamen">'
 +'<defs><linearGradient id="pa-himmel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e3a8a"/><stop offset=".55" stop-color="#7dd3fc"/><stop offset="1" stop-color="#e0f2fe"/></linearGradient>'
 +'<linearGradient id="pa-berg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b6b4f"/><stop offset="1" stop-color="#1f3a28"/></linearGradient></defs>'
 +'<rect width="'+(W*2)+'" height="'+HH+'" fill="url(#pa-himmel)"/>'+poly(0)+poly(W);
var R=['N','NO','O','SO','S','SW','W','NW'];
for(var o=0;o<2;o++){for(var a=0;a<360;a+=15){var x=o*W+a*PX;s+='<line x1="'+x+'" y1="'+(HH-22)+'" x2="'+x+'" y2="'+HH+'" stroke="#fff" stroke-opacity=".6"/>';
 if(a%45===0)s+='<text x="'+x+'" y="'+(HH-28)+'" fill="#fff" font-size="22" font-weight="700" text-anchor="middle" font-family="system-ui">'+R[a/45]+'</text>'}}
var G=D.g.slice().sort(function(a,b){return a.az-b.az}),EB=[[],[],[],[],[]];
function hor(az){return D.h[Math.round(az/D.s)%D.h.length]}
G.forEach(function(g){g.lw=g.n.length*8.6+62;g.yy=y(Math.min(g.w,hor(g.az)));g.lv=-1});
G.slice().sort(function(a,b){return b.e-a.e}).forEach(function(g){var x0=g.az*PX-4,x1=x0+g.lw;
 for(var k=0;k<EB.length;k++){var frei=EB[k].every(function(r){var a0=r[0],a1=r[1];return x1+6<a0||x0>a1+6||x1+6<a0+W*0||false});
  if(frei&&EB[k].every(function(r){return x1+6<r[0]||x0>r[1]+6})){EB[k].push([x0,x1]);g.lv=k;break}}});
for(var o=0;o<2;o++)G.forEach(function(g,i){var x=o*W+g.az*PX,yy=g.yy,ty=24+g.lv*28;
 if(g.lv>=0)s+='<line x1="'+x+'" y1="'+(ty+6)+'" x2="'+x+'" y2="'+(yy-2)+'" stroke="#fff" stroke-width="1.2" stroke-opacity=".75"/>'
  +'<g class="pa-g" data-i="'+i+'" style="cursor:pointer"><rect x="'+(x-4)+'" y="'+(ty-17)+'" width="'+g.lw+'" height="25" rx="6" fill="'+(g.weg?'rgba(100,116,139,.75)':'rgba(15,41,66,.8)')+'"/>'
  +'<text x="'+(x+4)+'" y="'+ty+'" fill="#fff" font-size="15" font-family="system-ui" font-weight="600">'+g.n.replace(/&/g,'&amp;').replace(/</g,'&lt;')+' · '+g.e+'</text></g>';
 s+='<g class="pa-g" data-i="'+i+'" style="cursor:pointer"><circle cx="'+x+'" cy="'+yy+'" r="13" fill="transparent"/><circle cx="'+x+'" cy="'+yy+'" r="4.5" fill="'+(g.weg?'#94a3b8':'#ea580c')+'" stroke="#fff" stroke-width="1.5"/></g>'});
s+='</svg>';var sc=document.getElementById('pa-s');sc.innerHTML=s;
sc.querySelectorAll('.pa-g').forEach(function(el){el.addEventListener('click',function(){var g=G[+el.getAttribute('data-i')];
 document.getElementById('pa-info').innerHTML='<strong>'+g.n+'</strong> · '+g.e.toLocaleString('de-DE')+' m · '+g.d.toString().replace('.',',')+' km entfernt · Richtung '+Math.round(g.az)+'°'+(g.knapp?' · nur knapp sichtbar':'')+(g.weg?' · rechnerisch knapp verdeckt (es fehlen rund '+g.weg+' m) – je nach Standort auf der Alm vielleicht zu sehen':'')})});
var R2=['Nord','Nordost','Ost','Südost','Süd','Südwest','West','Nordwest'];
function mitte(){var a=((sc.scrollLeft+sc.clientWidth/2)/PX)%360;document.getElementById('pa-r').textContent=R2[Math.round(a/45)%8]+' · '+Math.round(a)+'°'}
function geh(a,glatt){sc.style.scrollBehavior=glatt?'smooth':'auto';var x=((a%360)+360)%360*PX-sc.clientWidth/2;if(x<0)x+=W;sc.scrollLeft=x}
sc.addEventListener('scroll',function(){if(sc.scrollLeft>W+W/2)sc.scrollLeft-=W;else if(sc.scrollLeft<W/4&&sc.scrollLeft<1)sc.scrollLeft+=W;mitte()});
document.querySelectorAll('[data-go]').forEach(function(b){b.addEventListener('click',function(){geh(+b.getAttribute('data-go'),true)})});
var komp=false;function ori(e){var h=(e.webkitCompassHeading!=null)?e.webkitCompassHeading:(e.absolute&&e.alpha!=null?360-e.alpha:null);if(h==null)return;
 var sw=(screen.orientation&&screen.orientation.angle)||0;geh(h+sw,false)}
document.getElementById('pa-komp').addEventListener('click',function(){var b=this;if(komp){window.removeEventListener('deviceorientationabsolute',ori);window.removeEventListener('deviceorientation',ori);komp=false;b.classList.remove('an');b.textContent='🧭 Mit dem Handy drehen';document.getElementById('pa-c').style.display='none';return}
 function an(){window.addEventListener('deviceorientationabsolute',ori);window.addEventListener('deviceorientation',ori);komp=true;b.classList.add('an');b.textContent='🧭 Drehen beenden';document.getElementById('pa-c').style.display='block'}
 if(window.DeviceOrientationEvent&&typeof DeviceOrientationEvent.requestPermission==='function'){DeviceOrientationEvent.requestPermission().then(function(r){if(r==='granted')an()}).catch(function(){})}else an()});
geh(105,false);mitte();})();</script>'''
body = (H2('blick', '🏔️ Rundumblick') + CSS + UI + JS
        + P('<small>Wische nach links und rechts, um dich einmal im Kreis zu drehen. Mit „Mit dem Handy drehen“ folgt das Bild deinem Handy-Kompass – der ist oft ein paar Grad ungenau, deshalb lieber am Gipfel orientieren, den du sicher kennst.</small>')
        + H2('wie', '🧮 So ist das berechnet')
        + P('Von der Oberen Firstalm aus (1.375 m, Augenhöhe 1,7 m) haben wir für jede Richtung in 0,1°-Schritten bis 155 km Entfernung den Horizont aus einem Geländemodell berechnet – mit Erdkrümmung und der üblichen Lichtbrechung in der Luft. '
            'Ein Gipfel steht im Bild, wenn er über allem liegt, was davor steht. Nach Westen und Norden steigen die Hänge direkt neben der Alm steil an, im Nordosten steht der Brecherspitz. Weit sieht man deshalb vor allem nach Osten und Südosten: zur Rotwand-Gruppe und bis zum Hinteren Sonnwendjoch und zum Guffert in Tirol.')
        + P('Gipfelnamen und Höhen stammen aus OpenStreetMap. „Nur knapp sichtbar“ heißt: Der Gipfel ragt rechnerisch weniger als 0,1° über das Gelände davor. Das Geländemodell enthält den Wald; für die Verdeckung ziehen wir deshalb 20 m ab, und die ersten 300 m rund um die Alm lassen wir weg. Grau stehen Gipfel, denen rechnerisch weniger als 80 m fehlen – zum Beispiel Aiplspitz und Brecherspitz-Hauptgipfel. Ob man sie sieht, hängt davon ab, wo genau du auf der Alm stehst.')
        + P('<small>Gelände: Copernicus GLO-30 DEM (© DLR e.V. 2010–2014 und © Airbus Defence and Space GmbH 2014–2018, bereitgestellt unter COPERNICUS durch die Europäische Union und die ESA). '
            'Gipfel: © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>-Mitwirkende (ODbL). Berechnung: eigene Auswertung, Dezember 2026.</small>'))
seite('content/panorama/index.html', 'Welcher Berg ist das? Rundumblick von der Oberen Firstalm', '🏔️ Welcher Berg ist das?',
      'Der Rundumblick von der Oberen Firstalm (1.375 m) mit den sichtbaren Gipfeln – berechnet aus Geländedaten, zum Wischen oder mit dem Handy-Kompass.', '',
      [('blick', '🏔️ Rundumblick'), ('wie', '🧮 Berechnung')], body,
      'Welcher Berg ist das? Rundumblick von der Oberen Firstalm mit Rotwand, Hochmiesing, Sonnwendjoch und Guffert – berechnet aus Geländedaten und OpenStreetMap.',
      'Welcher Berg ist das?', 'Mehr zur Alm: <a href="/wetter-webcams.html">Webcams</a> · <a href="/content/wandern/index.html">Touren ab der Firstalm</a>')
