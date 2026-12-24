#!/usr/bin/env python3
"""„Welcher Berg ist das?“ – Rundumblick von der Oberen Firstalm (Augenhöhe 1,7 m über Gelände).
Horizont aus Copernicus GLO-30 DEM mit Erdkrümmung und Refraktion (k=0,13), Gipfel aus OpenStreetMap (natural=peak) – Berechnung: scripts/panorama.py (Branch auswertung).
Baut content/panorama/index.html."""
import json, sys
sys.path.insert(0, 'routing')
from kern import FIG, FIGV, seite, H2, P

d = json.load(open('routing/panorama_firstalm.json', encoding='utf-8'))
hz = d['horizont']; st = d['schritt']; k = int(round(0.25 / st))
H = [round(max(hz[i:i + k]), 2) for i in range(0, len(hz), k)]   # 0,25°-Raster, Maximum je Zelle
import math
G = [dict(n=g['n'], e=g['e'], az=g['az'], w=g['w'], d=g['d'], knapp=g['frei'] < 0.1, weg=0) for g in d['gipfel']]
for g in d['alle']:   # knapp verdeckt: weniger als 80 m fehlen (Wald und Standort auf der Alm machen hier den Unterschied)
    fehl = -g['frei'] * math.pi / 180 * g['d'] * 1000
    if not g['sicht'] and fehl < 80 and g['e'] >= 1300:
        G.append(dict(n=g['n'], e=g['e'], az=g['az'], w=g['w'], d=g['d'], knapp=False, weg=round(fehl)))
HU = json.load(open('routing/panorama_huetten.json', encoding='utf-8'))['huetten']
DATA = json.dumps(dict(h=H, s=round(k * st, 4), g=G, hu=HU), ensure_ascii=False, separators=(',', ':'))
CSS = ('<style>.pa-w{position:relative;border-radius:14px;overflow:hidden;border:1px solid #cbd5e1;background:#0f2942}'
       '.pa-s{overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;scroll-behavior:smooth}.pa-s svg{display:block}'
       '.pa-c{position:absolute;left:50%;top:0;bottom:0;width:2px;background:rgba(234,88,12,.9);pointer-events:none;display:none}'
       '.pa-r{position:absolute;left:50%;transform:translateX(-50%);bottom:40px;background:rgba(15,41,66,.85);color:#fff;border-radius:999px;padding:4px 12px;font:700 .9rem system-ui;pointer-events:none}'
       '.pa-a{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.pa-a button{border:2px solid #2e7d32;background:#fff;color:#14532d;border-radius:999px;padding:9px 14px;font:700 .92rem system-ui;min-height:44px;cursor:pointer}'
       '#pa-voll{position:fixed;inset:0;z-index:2147483000;background:#0a1a2b;color:#fff;display:flex;flex-direction:column;padding:8px 8px calc(8px + env(safe-area-inset-bottom));box-sizing:border-box;overscroll-behavior:none;touch-action:none}#pa-voll .pa-w{flex:1 1 0;min-height:0}#pa-voll .pa-s{height:100%;overflow:hidden;touch-action:none}#pa-voll #pa-ziel{flex:0 0 auto;height:6.2em;overflow:hidden;font-size:min(1rem,20px)!important;line-height:1.4;margin-bottom:6px}#pa-voll #pa-ziel small{font-size:.8em;line-height:1.3}#pa-voll #pa-ziel span{font-size:.88em!important}#pa-voll #pa-stop{margin-top:6px;background:#1b2f47!important;color:#fff!important;border:1px solid #64748b!important;min-height:46px;font-size:min(1rem,20px)}#pa-voll #pa-eich{min-height:46px;font-size:min(1rem,20px)}#pa-voll #pa-sel{min-height:46px;font-size:min(1rem,20px);background:#1b2f47;color:#fff;border:1px solid #64748b}@media (max-height:480px){#pa-voll #pa-ziel{height:2.9em}#pa-voll #pa-ziel small{display:none}}.pa-a button.an{background:#14532d;color:#fff}#pa-ziel a{color:#fde68a}#pa-info{background:#fff;border:1px solid #d1e7d6;border-left:6px solid #2e7d32;border-radius:12px;padding:10px 14px;margin:10px 0;min-height:24px}</style>')
UI = ('<div class="pa-w"><div class="pa-s" id="pa-s"></div><div class="pa-c" id="pa-c"></div><div class="pa-r" id="pa-r">Richtung</div></div>'
      '<div class="pa-a"><button type="button" data-go="0">N</button><button type="button" data-go="90">O</button><button type="button" data-go="180">S</button><button type="button" data-go="270">W</button>'
      '<button type="button" id="pa-komp">📱 Handy auf den Berg halten</button></div>'
      '<div id="pa-handy" style="display:none;background:#0f2942;color:#fff;border-radius:12px;padding:12px 14px;margin:10px 0;">'
      '<div id="pa-ziel" aria-live="polite" style="font-size:1.05rem;min-height:26px;">Halte das Handy hochkant vor dich, die Rückseite zum Berg.</div>'
      '<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;align-items:center;"><select id="pa-sel" aria-label="Bekannter Gipfel zum Eichen" style="padding:9px;border-radius:8px;max-width:100%;"></select>'
      '<button type="button" id="pa-eich" style="padding:9px 14px;border-radius:8px;border:0;background:#ea580c;color:#fff;font-weight:700;">Eichen</button>'
      '<button type="button" id="pa-stop" style="padding:9px 14px;border-radius:8px;border:0;background:#fff;color:#0f2942;font-weight:700;">Beenden</button></div>'
      '<small style="display:block;margin-top:8px;color:#cbd5e1;">Die Sensordaten bleiben auf deinem Handy, es wird kein Kamerabild verwendet. Der Handy-Kompass liegt oft 5–15° daneben – deshalb einmal auf einen bekannten Gipfel eichen.</small></div>'
      '<div id="pa-info" aria-live="polite">Tippe auf einen Gipfelnamen oder einen Punkt.</div>')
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
var HU=D.hu;HU.forEach(function(h,i){h.lv=i%2});
for(var o=0;o<2;o++)HU.forEach(function(h,i){var x=o*W+h.az*PX,yy=HH-64-h.lv*18;
 s+='<g class="pa-h" data-h="'+i+'" style="cursor:pointer"><rect x="'+(x-11)+'" y="'+(yy-11)+'" width="22" height="22" fill="transparent"/><path d="M'+(x-6)+' '+(yy+5)+'V'+(yy-1)+'L'+x+' '+(yy-7)+'L'+(x+6)+' '+(yy-1)+'V'+(yy+5)+'Z" fill="#fde68a" stroke="#78350f" stroke-width="1.3"/></g>'});
s+='</svg>';var sc=document.getElementById('pa-s');sc.innerHTML=s;
sc.querySelectorAll('.pa-g').forEach(function(el){el.addEventListener('click',function(){var g=G[+el.getAttribute('data-i')];
 document.getElementById('pa-info').innerHTML='<strong>'+g.n+'</strong> · '+g.e.toLocaleString('de-DE')+' m · '+g.d.toString().replace('.',',')+' km entfernt · Richtung '+Math.round(g.az)+'°'+(g.knapp?' · nur knapp sichtbar':'')+(g.weg?' · rechnerisch knapp verdeckt (es fehlen rund '+g.weg+' m) – je nach Standort auf der Alm vielleicht zu sehen':'')})});
function hinfo(h){return '🏠 <a href="/huetten.html#'+h.id+'"><strong>'+h.n+'</strong></a> · Luftlinie '+h.d.toFixed(1).replace('.',',')+' km · '+h.hg.toLocaleString('de-DE')+' m · Richtung '+Math.round(h.az)+'°'}
sc.querySelectorAll('.pa-h').forEach(function(el){el.addEventListener('click',function(){var h=HU[+el.getAttribute('data-h')];
 document.getElementById('pa-info').innerHTML=hinfo(h)+'<br><small>Die meisten Hütten liegen hinter einem Bergrücken – das Häuschen zeigt nur die Richtung.</small>'})});
var R2=['Nord','Nordost','Ost','Südost','Süd','Südwest','West','Nordwest'];
var F=1;function mass(f){F=f;var g=sc.querySelector('svg');g.setAttribute('width',W*2*F);g.setAttribute('height',HH*F)}
function mitte(){var a=((sc.scrollLeft+sc.clientWidth/2)/PX/F)%360;document.getElementById('pa-r').textContent=R2[Math.round(a/45)%8]+' · '+Math.round(a)+'°'}
function geh(a,glatt){sc.style.scrollBehavior=glatt?'smooth':'auto';var x=((a%360)+360)%360*PX*F-sc.clientWidth/2;if(x<0)x+=W*F;sc.scrollLeft=x}
sc.addEventListener('scroll',function(){if(sc.scrollLeft>(W+W/2)*F)sc.scrollLeft-=W*F;else if(sc.scrollLeft<W/4&&sc.scrollLeft<1)sc.scrollLeft+=W*F;mitte()});
document.querySelectorAll('[data-go]').forEach(function(b){b.addEventListener('click',function(){geh(+b.getAttribute('data-go'),true)})});
var RAD=Math.PI/180,an=false,v=null,off=0,gesehen=false,geeicht=false,letzt=0,verlauf=[],manuell=false,tippZeit=0,bar=null;
function zeiger(a,b,g){a*=RAD;b*=RAD;g*=RAD;var sA=Math.sin(a),cA=Math.cos(a),sB=Math.sin(b),cB=Math.cos(b),sG=Math.sin(g),cG=Math.cos(g);return[-(cG*sA*sB+cA*sG),-(sA*sG-cA*cG*sB),-cB*cG]}
function roh(){return Math.atan2(v[0],v[1])/RAD}
function ziel(az){var best=null;G.forEach(function(g){var d=Math.abs(((g.az-az+540)%360)-180)+(g.weg?1.5:0);if(d<3.5&&(!best||d<best.d||(Math.abs(d-best.d)<.6&&g.e>best.g.e)))best={d:d,g:g}});return best}
function ereignis(e){if(e.alpha==null||e.beta==null||e.gamma==null)return;gesehen=true;var z=zeiger(e.alpha,e.beta,e.gamma);
 v=v?[v[0]*.8+z[0]*.2,v[1]*.8+z[1]*.2,v[2]*.8+z[2]*.2]:z;var t=Date.now();verlauf.push([t,roh()]);while(verlauf.length&&verlauf[0][0]<t-2000)verlauf.shift();if(t-letzt<80)return;letzt=t;
 var az=((roh()+off)%360+360)%360;geh(az,false);var b=ziel(az),info=document.getElementById('pa-ziel'),hb=null;HU.forEach(function(h){var dd=Math.abs(((h.az-az+540)%360)-180);if(dd<4&&(!hb||dd<hb.dd||(Math.abs(dd-hb.dd)<1&&h.d<hb.h.d)))hb={dd:dd,h:h}});
 info.innerHTML=b?'🎯 <strong>'+b.g.n+'</strong> · '+b.g.e.toLocaleString('de-DE')+' m · '+b.g.d.toString().replace('.',',')+' km'+(b.g.weg?' · eher verdeckt':''):'Kein Gipfel auf der Linie, langsam weiterdrehen';
 if(hb)info.innerHTML+='<br><span style="font-size:.95rem">In dieser Richtung: '+hinfo(hb.h)+'</span>';
 if(!geeicht)info.innerHTML+='<br><small>Noch nicht geeicht: bekannten Gipfel auf die orange Linie halten, unten wählen, „Eichen“ tippen.</small>';
 if(b&&!manuell&&document.activeElement!==sel){var ix=String(G.indexOf(b.g));for(var k=0;k<sel.options.length;k++)if(sel.options[k].value===ix){sel.value=ix;break}}}
var sel=document.getElementById('pa-sel');G.filter(function(g){return !g.weg}).slice().sort(function(a,b){return b.e-a.e}).forEach(function(g){var o=document.createElement('option');o.value=G.indexOf(g);o.textContent=g.n+' ('+g.e+' m)';sel.appendChild(o)});
function kreismittel(w){var x=0,y=0;w.forEach(function(a){x+=Math.cos(a*RAD);y+=Math.sin(a*RAD)});return Math.atan2(y,x)/RAD}
document.getElementById('pa-eich').addEventListener('pointerdown',function(){tippZeit=Date.now()});
sel.addEventListener('change',function(){manuell=true});
document.getElementById('pa-eich').addEventListener('click',function(){if(!v||!verlauf.length)return;var g=G[+sel.value],t=tippZeit||Date.now();var w=verlauf.filter(function(x){return x[0]>=t-800&&x[0]<=t-120}).map(function(x){return x[1]});if(!w.length)w=[verlauf[verlauf.length-1][1]];off=((g.az-kreismittel(w))%360+540)%360-180;tippZeit=0;geeicht=true;manuell=false;document.getElementById('pa-ziel').innerHTML='✅ Geeicht auf <strong>'+g.n+'</strong> (Korrektur '+(off>=0?'+':'')+Math.round(off)+'°).'+(Math.abs(off)>45?' Das ist viel – stimmt der gewählte Gipfel?':'')});
function leiste(){if(bar)return bar;bar=document.createElement('div');bar.style.cssText='display:flex;gap:6px;align-items:center;margin-top:6px;color:#e2e8f0;font:600 .9rem system-ui,sans-serif';var l=document.createElement('span');l.textContent='Ziel:';sel.style.maxWidth='none';sel.style.flex='1';sel.style.minWidth='0';sel.style.padding='6px';var e=document.getElementById('pa-eich');e.textContent='✔ Eichen';bar.appendChild(l);bar.appendChild(sel);bar.appendChild(e);return bar}
// Vollbild im Handy-Modus: Der Rundumblick füllt den Bildschirm, die Seite dahinter kann nicht wegrutschen
var voll=null,platz=null,wach=null,wrap=document.querySelector('.pa-w'),hd=document.getElementById('pa-handy'),alt=0;
function passe(){if(!voll)return;mass(Math.max(.4,sc.clientHeight/HH))}
function vollEin(){if(voll)return;alt=((sc.scrollLeft+sc.clientWidth/2)/PX/F)%360;platz=document.createElement('div');platz.style.height=wrap.offsetHeight+'px';wrap.parentNode.insertBefore(platz,wrap);
 voll=document.createElement('div');voll.id='pa-voll';voll.appendChild(document.getElementById('pa-ziel'));voll.appendChild(wrap);voll.appendChild(leiste());voll.appendChild(document.getElementById('pa-stop'));document.body.appendChild(voll);document.documentElement.style.overflow='hidden';passe();geh(alt,false);
 try{history.pushState({pa:1},'')}catch(e){}if(navigator.wakeLock)navigator.wakeLock.request('screen').then(function(w){if(voll)wach=w;else w.release()}).catch(function(){})}
function vollAus(zur){if(!voll)return;var a=((sc.scrollLeft+sc.clientWidth/2)/PX/F)%360,v0=voll;voll=null;platz.parentNode.insertBefore(wrap,platz);platz.remove();hd.insertBefore(document.getElementById('pa-ziel'),hd.firstChild);hd.children[1].appendChild(document.getElementById('pa-stop'));v0.remove();mass(1);document.documentElement.style.overflow='';geh(a,false);if(wach){wach.release();wach=null}
 if(!zur&&history.state&&history.state.pa)history.back();setTimeout(function(){wrap.scrollIntoView({block:'center'})},60)}
window.addEventListener('popstate',function(){if(voll)aus(true)});window.addEventListener('resize',passe);

function ein(){an=true;gesehen=false;verlauf=[];manuell=false;
 if('ondeviceorientationabsolute' in window){window.addEventListener('deviceorientationabsolute',ereignis,true);setTimeout(function(){if(an&&!gesehen)window.addEventListener('deviceorientation',ereignis,true)},1000)}else window.addEventListener('deviceorientation',ereignis,true);
 vollEin();
 document.getElementById('pa-c').style.display='block';document.getElementById('pa-komp').style.display='none';
 setTimeout(function(){if(an&&!gesehen)document.getElementById('pa-ziel').textContent='Dein Gerät liefert keine Sensordaten. Das geht nur mit einem Handy mit Kompass – und der Erlaubnis im Browser.'},2500)}
function aus(zur){vollAus(zur===true);an=false;v=null;off=0;geeicht=false;window.removeEventListener('deviceorientationabsolute',ereignis,true);window.removeEventListener('deviceorientation',ereignis,true);
 document.getElementById('pa-handy').style.display='none';document.getElementById('pa-c').style.display='none';document.getElementById('pa-komp').style.display=''}
document.getElementById('pa-komp').addEventListener('click',function(){var Dv=window.DeviceOrientationEvent;
 if(Dv&&typeof Dv.requestPermission==='function'){Dv.requestPermission().then(function(r){if(r==='granted')ein();else document.getElementById('pa-info').textContent='Ohne Erlaubnis für Bewegungssensoren geht das nicht.'}).catch(function(){})}else ein()});
document.getElementById('pa-stop').addEventListener('click',function(){aus()});
window.PA={D:D,G:G,y:y,PX:PX,W:W,HH:HH,Hmax:Hmax,MIN:MIN,svg:sc.querySelector('svg'),geh:geh};geh(105,false);mitte();})();</script>'''

SONNE_UI = ('<div id="so-box" style="background:#fff;border:1px solid #fed7aa;border-left:6px solid #ea580c;border-radius:12px;padding:12px 14px;margin:12px 0;">'
            '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:8px;">'
            '<button type="button" id="so-zur" aria-label="Einen Tag zurück" style="border:2px solid #ea580c;background:#fff;color:#9a3412;border-radius:999px;min-width:44px;min-height:40px;font-weight:700;">◀</button>'
            '<input type="date" id="so-tag" aria-label="Datum" style="padding:8px;border:2px solid #cbd5e1;border-radius:10px;font-size:1rem;">'
            '<button type="button" id="so-vor" aria-label="Einen Tag weiter" style="border:2px solid #ea580c;background:#fff;color:#9a3412;border-radius:999px;min-width:44px;min-height:40px;font-weight:700;">▶</button>'
            '<button type="button" id="so-heute" style="border:0;background:#ea580c;color:#fff;border-radius:999px;padding:8px 14px;min-height:40px;font-weight:700;">Heute</button></div>'
            '<div id="so-txt" aria-live="polite">Wird berechnet …</div></div>')
SONNE_JS = r"""<script src="/js/vendor/astronomy-2.1.19.min.js" defer></script><script>window.addEventListener('load',function(){if(typeof Astronomy==='undefined'||!window.PA)return;var P=window.PA,D=P.D,ob=new Astronomy.Observer(47.6705,11.8544,1377),NS='http://www.w3.org/2000/svg';
function hor(az){return D.h[Math.round(((az%360)+360)%360/D.s)%D.h.length]}
function pos(k,t){var e=Astronomy.Equator(k,t,ob,true,true),h=Astronomy.Horizon(t,ob,e.ra,e.dec,'normal');return{az:h.azimuth,alt:h.altitude}}
function uhr(t){return t.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit',timeZone:'Europe/Berlin'})}
function dauer(m){return Math.floor(m/60)+' Std. '+(m%60)+' Min.'}
var R=['Norden','Nordosten','Osten','Südosten','Süden','Südwesten','Westen','Nordwesten'];function ri(az){return R[Math.round(az/45)%8]}
function gipfel(az){var b=null;P.G.forEach(function(g){if(g.weg)return;var d=Math.abs(((g.az-az+540)%360)-180);if(d<4&&(!b||d<b.d))b={d:d,g:g}});return b?b.g:null}
function tag(){var v=document.getElementById('so-tag').value.split('-'),u=Date.UTC(+v[0],+v[1]-1,+v[2],12),h=+new Intl.DateTimeFormat('en-GB',{hour:'2-digit',hourCycle:'h23',timeZone:'Europe/Berlin'}).format(new Date(u));return new Date(Date.UTC(+v[0],+v[1]-1,+v[2],0)-(h-12)*3600000)}
var gr=null;
function rechne(){var t0=tag(),L={sun:[],moon:[]};
 for(var m=0;m<=1440;m+=4){var t=new Date(t0.getTime()+m*60000);['sun','moon'].forEach(function(k){var p=pos(k==='sun'?Astronomy.Body.Sun:Astronomy.Body.Moon,t);p.t=t;p.m=m;p.frei=p.alt>hor(p.az);L[k].push(p)})}
 function fenster(A){var auf=null,ab=null,min=0;for(var i=0;i<A.length;i++){if(A[i].frei){min+=4;if(!auf)auf=A[i];ab=A[i]}}return{auf:auf,ab:ab,min:min}}
 var S=fenster(L.sun),M=fenster(L.moon),txt='';
 var flach=L.sun.filter(function(p){return p.alt>-0.83}),mit=L.sun.reduce(function(a,b){return b.alt>a.alt?b:a});
 if(S.auf){var ga=gipfel(S.auf.az),gb=gipfel(S.ab.az);
  txt+='<p style="margin:0 0 6px;">☀️ <strong>Sonne an der Oberen Firstalm: '+uhr(S.auf.t)+' bis '+uhr(S.ab.t)+' Uhr</strong> ('+dauer(S.min)+').</p>'
  +'<p style="margin:0 0 6px;">Sie kommt im '+ri(S.auf.az)+(ga?' über '+ga.n:'')+' hinter dem Berg hervor und verschwindet im '+ri(S.ab.az)+(gb?' hinter '+gb.n:'')+'.</p>';
  if(flach.length)txt+='<p style="margin:0 0 6px;color:#4b5563;font-size:.92rem;">Am flachen Horizont wäre Sonnenaufgang um '+uhr(flach[0].t)+' und Sonnenuntergang um '+uhr(flach[flach.length-1].t)+' Uhr – die Berge kosten hier '+dauer(flach.length*4-S.min)+' Sonne. Mittags steht sie '+mit.alt.toFixed(0)+'° hoch.</p>'}
 else txt+='<p style="margin:0 0 6px;">☀️ An diesem Tag schafft es die Sonne rechnerisch nicht über die Berge um die Alm.</p>';
 var ill=Astronomy.Illumination(Astronomy.Body.Moon,new Date(t0.getTime()+720*60000));
 var ev=[];for(var i=1;i<L.moon.length;i++){if(L.moon[i].frei&&!L.moon[i-1].frei)ev.push('kommt um '+uhr(L.moon[i].t)+' über die Berge');if(!L.moon[i].frei&&L.moon[i-1].frei)ev.push('verschwindet um '+uhr(L.moon[i].t)+' hinter den Bergen')}
 txt+='<p style="margin:0;">🌙 Mond ('+Math.round(ill.phase_fraction*100)+' % beleuchtet): '+(ev.length?ev.join(', '):(M.min?'den ganzen Tag über den Bergen':'an diesem Tag nicht über den Bergen'))+'.</p>';
 document.getElementById('so-txt').innerHTML=txt;zeichne(L)}
function el(n,a){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);return e}
function zeichne(L){if(gr)gr.remove();gr=el('g',{'pointer-events':'none'});
 [['moon','#e2e8f0','5 6'],['sun','#fbbf24','']].forEach(function(z){for(var o=0;o<2;o++){var pts=[],pfad=[];L[z[0]].forEach(function(p,i){if(p.alt<P.MIN||p.alt>P.Hmax+3){if(pts.length>1)pfad.push(pts);pts=[];return}
  var x=o*P.W+p.az*P.PX,yy=P.y(p.alt);if(pts.length&&Math.abs(x-pts[pts.length-1][0])>P.W/2){pfad.push(pts);pts=[]}pts.push([x,yy]);
  if(z[0]==='sun'&&p.m%60===0){gr.appendChild(el('circle',{cx:x,cy:yy,r:p.frei?6:4,fill:p.frei?'#fbbf24':'#94a3b8',stroke:'#fff','stroke-width':1.5}));var tx=el('text',{x:x,y:yy-11,'font-size':13,'font-family':'system-ui','font-weight':700,fill:'#fff','text-anchor':'middle'});tx.textContent=(p.m/60)+' Uhr';gr.appendChild(tx)}});
  if(pts.length>1)pfad.push(pts);pfad.forEach(function(q){gr.appendChild(el('polyline',{points:q.map(function(a){return a[0].toFixed(1)+','+a[1].toFixed(1)}).join(' '),fill:'none',stroke:z[1],'stroke-width':z[0]==='sun'?3:2,'stroke-dasharray':z[2],'stroke-opacity':.9}))})}});
 P.svg.appendChild(gr)}
var inp=document.getElementById('so-tag');function setz(d){inp.value=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Berlin',year:'numeric',month:'2-digit',day:'2-digit'}).format(d);rechne()}
setz(new Date());inp.addEventListener('change',rechne);document.getElementById('so-heute').addEventListener('click',function(){setz(new Date())});
document.getElementById('so-vor').addEventListener('click',function(){setz(new Date(tag().getTime()+36*3600000))});document.getElementById('so-zur').addEventListener('click',function(){setz(new Date(tag().getTime()-12*3600000))});
});</script>"""

from kern import TAB
RI = ['N', 'NO', 'O', 'SO', 'S', 'SW', 'W', 'NW']
HUETTEN = (P('Tippe im Bild auf ein Häuschen, oder halte das Handy in eine Richtung: Unter dem Gipfelnamen steht dann die Hütte, die in dieser Richtung liegt. '
             'Die meisten Hütten liegen hinter einem Bergrücken und sind von der Alm aus nicht zu sehen – das Häuschen zeigt nur, wohin es geht. '
             'Die Entfernung ist Luftlinie; wie lange man geht, steht beim jeweiligen Eintrag im Hüttenführer.')
           + '<ul style="list-style:none;padding:0;margin:8px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:4px 16px;">'
           + ''.join(f'<li style="padding:6px 0;border-bottom:1px solid #e5e7eb;">🏠 <a href="/huetten.html#{h["id"]}">{h["n"]}</a><br><small style="color:#4b5563;">{RI[round(h["az"]/45) % 8]} ({round(h["az"])}°) · {h["d"]:.1f} km Luftlinie · {h["hg"]:,} m</small></li>'.replace(',', '§').replace('.', ',').replace('§', '.').replace('/huetten,html', '/huetten.html') for h in sorted(HU, key=lambda h: h['d']))
           + '</ul>')
body = (H2('blick', '🏔️ Rundumblick') + CSS + UI + JS
        + FIGV('sonnwendjoch-firstalm-2026-12.jpg', 'Verschneites Bergmassiv hinter Fichten, darunter Nebel im Tal, rechts ein verschneites Hüttendach', 'Das Hintere Sonnwendjoch (Tirol) von der Oberen Firstalm aus – im Rundumblick oben in Richtung Südost (138°, 10,7 km Luftlinie). Unten links liegt Nebel über dem Spitzingsee. Aufgenommen am 22.12.2026 gegen 19:45 Uhr im Licht des fast vollen Mondes (97 % beleuchtet, berechnet). Foto: Fatih Özhan.')
        + H2('sonne', '☀️ Sonne und Mond an der Alm', 'Wann die Sonne wirklich hinter den Bergen hervorkommt und verschwindet – die gelbe Linie im Panorama ist ihre Bahn.') + SONNE_UI + SONNE_JS
        + P('<small>Wische nach links und rechts, um dich einmal im Kreis zu drehen. Mit „Handy auf den Berg halten“ zeigt das Bild, wohin die Rückseite deines Handys zeigt, und nennt den Gipfel im Fadenkreuz – wie bei den Sternen.</small>')
        + H2('huetten', '🏠 Wo liegt welche Hütte?', 'Die gelben Häuschen im Rundumblick zeigen die Richtung zu den Hütten aus unserem Hüttenführer.') + HUETTEN
        + H2('wie', '🧮 So ist das berechnet')
        + P('Von der Oberen Firstalm aus (1.375 m, Augenhöhe 1,7 m) haben wir für jede Richtung in 0,1°-Schritten bis 155 km Entfernung den Horizont aus einem Geländemodell berechnet – mit Erdkrümmung und der üblichen Lichtbrechung in der Luft. '
            'Ein Gipfel steht im Bild, wenn er über allem liegt, was davor steht. Nach Westen und Norden steigen die Hänge direkt neben der Alm steil an, im Nordosten steht der Brecherspitz. Weit sieht man deshalb vor allem nach Osten und Südosten: zur Rotwand-Gruppe und bis zum Hinteren Sonnwendjoch und zum Guffert in Tirol.')
        + P('Gipfelnamen und Höhen stammen aus OpenStreetMap. „Nur knapp sichtbar“ heißt: Der Gipfel ragt rechnerisch weniger als 0,1° über das Gelände davor. Das Geländemodell enthält den Wald; für die Verdeckung ziehen wir deshalb 20 m ab, und die ersten 300 m rund um die Alm lassen wir weg. Grau stehen Gipfel, denen rechnerisch weniger als 80 m fehlen – zum Beispiel Aiplspitz und Brecherspitz-Hauptgipfel. Ob man sie sieht, hängt davon ab, wo genau du auf der Alm stehst.')
        + P('<small>Gelände: Copernicus GLO-30 DEM (© DLR e.V. 2010–2014 und © Airbus Defence and Space GmbH 2014–2018, bereitgestellt unter COPERNICUS durch die Europäische Union und die ESA). '
            'Gipfel und Lage der Hütten: © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>-Mitwirkende (ODbL); Höhe der Hütten aus dem Geländemodell, auf wenige Meter genau. Sonne und Mond: Astronomy Engine (Don Cross, MIT-Lizenz), mit Lichtbrechung; Zeiten beziehen sich auf die Mitte der Sonne, in 4-Minuten-Schritten. Berechnung: eigene Auswertung, Dezember 2026.</small>'))
seite('content/panorama/index.html', 'Welcher Berg ist das? Rundumblick von der Oberen Firstalm', '🏔️ Welcher Berg ist das?',
      'Der Rundumblick von der Oberen Firstalm (1.375 m) mit den sichtbaren Gipfeln – berechnet aus Geländedaten, zum Wischen oder mit dem Handy-Kompass.', '',
      [('blick', '🏔️ Rundumblick'), ('sonne', '☀️ Sonne & Mond'), ('huetten', '🏠 Hütten'), ('wie', '🧮 Berechnung')], body,
      'Welcher Berg ist das? Rundumblick von der Oberen Firstalm mit Rotwand, Hochmiesing, Sonnwendjoch und Guffert – berechnet aus Geländedaten und OpenStreetMap.',
      'Welcher Berg ist das?', 'Mehr zur Alm: <a href="/wetter-webcams.html">Webcams</a> · <a href="/content/wandern/index.html">Touren ab der Firstalm</a>')
