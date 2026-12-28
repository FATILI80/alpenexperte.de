#!/usr/bin/env python3
"""„Was machen wir heute?“ – Entscheidungshelfer ab der Oberen Firstalm.
Nur Daten, die schon auf der Seite stehen: Wandertouren (BRouter/DAV-Formel), Winter-Seiten (Rodeln, Schneeschuh, Skitour, Langlauf).
Wetter nur nach Klick über /api/wetter (DWD-Modellwerte). Baut content/heute/index.html."""
import json, os, sys
sys.path.insert(0, 'routing')
from kern import seite, H2, P, BOX

T = json.load(open('routing/heute_touren.json', encoding='utf-8'))
for x in T:
    x['url'] = f"/content/wandern/touren/{x['id']}.html"
W = [  # Winter – Angaben wie auf den verlinkten Seiten
    dict(t='Mondscheinrodeln an der Oberen Firstalm', url='/content/winter/firstalm-rodelbahn.html', min=90, art='rodeln', kinder=True, sport=False,
         info='Aufstieg ca. 45 min, 2,5 km Abfahrt zum Spitzingsattel, beleuchtet bis 22:30 Uhr, Leihschlitten 7 €'),
    dict(t='Spitzingsee-Runde im Winter', url='/content/winter/schneeschuh/spitzingsee-runde.html', min=60, art='wandern', kinder=True, sport=False,
         info='ca. 3 km, flach, rund 1 Std. – Winterschuhe und Grödel reichen meist'),
    dict(t='Winterwanderung zur Oberen Firstalm', url='/content/winter/schneeschuh/firstalm.html', min=90, art='wandern', kinder=True, sport=False,
         info='ca. 250 Hm, Aufstieg rund 45 min, leicht – oben Einkehr'),
    dict(t='Rotwand im Winter', url='/content/winter/schneeschuh/rotwand.html', min=300, art='wandern', kinder=False, sport=True,
         info='660–800 Hm, Aufstieg 2:30–2:45 Std., mittel; bis zum Rotwandhaus breite Forststraße'),
    dict(t='Langlauf: Valepper-Almen-Loipe', url='/content/winter/langlauf/index.html', min=120, art='langlauf', kinder=False, sport=False,
         info='6,5 km, klassisch und Skating, Start am Spitzingsee'),
    dict(t='Skitour Brecherspitz-Westgipfel', url='/content/winter/skitouren/brecherspitz.html', min=180, art='skitour', kinder=False, sport=True,
         info='ca. 500 Hm, leicht – nur mit LVS, Sonde, Schaufel und nach Lawinenlagebericht'),
    dict(t='Skitour Taubenstein', url='/content/winter/skitouren/taubenstein.html', min=210, art='skitour', kinder=False, sport=True,
         info='ca. 600 Hm, leicht – nur mit LVS, Sonde, Schaufel und nach Lawinenlagebericht'),
    dict(t='Skifahren im Skigebiet Spitzingsee-Tegernsee', url='/content/skigebiete/index.html', min=300, art='ski', kinder=True, sport=True,
         info='Tageskarte Hauptsaison 53 €, Kids-Parks am Lyralift und Bayernhanglift'),
]
DATA = json.dumps(dict(s=T, w=W), ensure_ascii=False, separators=(',', ':'))

CSS = ('<style>.hw-f{margin:0 0 14px}.hw-f h3{font-size:1rem;color:#14532d;margin:0 0 8px}.hw-c{display:flex;flex-wrap:wrap;gap:8px}'
       '.hw-c button{border:2px solid #2e7d32;background:#fff;color:#14532d;border-radius:999px;padding:9px 14px;font:600 .95rem system-ui,sans-serif;min-height:44px;cursor:pointer}'
       '.hw-c button[aria-pressed="true"]{background:#14532d;color:#fff}'
       '.hw-go{background:#ea580c;color:#fff;border:0;border-radius:12px;padding:13px 18px;font:700 1.05rem system-ui,sans-serif;width:100%;max-width:420px;min-height:48px;cursor:pointer}'
       '.hw-k{background:#fff;border:1px solid #d1e7d6;border-left:6px solid #2e7d32;border-radius:12px;padding:12px 14px;margin:10px 0}'
       '.hw-k h4{margin:0 0 4px;font-size:1.05rem}.hw-k h4 a{color:#14532d}.hw-k .m{font-size:.9rem;color:#4b5563}.hw-k .w{font-size:.9rem;margin-top:6px}'
       '.hw-wx{background:#eff6ff;border:1px solid #bfdbfe;border-radius:12px;padding:10px 14px;margin:12px 0;font-size:.95rem}'
       '.hw-h{background:#fff7ed;border:1px solid #fed7aa;border-radius:12px;padding:10px 14px;margin:12px 0;font-size:.92rem}</style>')

UI = ('<div id="hw">'
      '<div class="hw-f"><h3>📅 Jahreszeit</h3><div class="hw-c" data-q="z"><button data-v="sommer">🥾 Sommer</button><button data-v="winter">❄️ Winter</button></div></div>'
      '<div class="hw-f"><h3>👥 Wer kommt mit?</h3><div class="hw-c" data-q="wer"><button data-v="kinder">Mit Kindern</button><button data-v="gem">Gemütlich</button><button data-v="sport">Sportlich</button></div></div>'
      '<div class="hw-f"><h3>⏱️ Wie viel Zeit?</h3><div class="hw-c" data-q="zeit"><button data-v="kurz">bis 2 Std.</button><button data-v="halb">halber Tag</button><button data-v="ganz">ganzer Tag</button></div></div>'
      '<div class="hw-f"><h3>🐕 Hund dabei?</h3><div class="hw-c" data-q="hund"><button data-v="nein">Nein</button><button data-v="ja">Ja</button></div></div>'
      '<div class="hw-f"><label style="font-size:.95rem;"><input type="checkbox" id="hw-wetter" checked> Wetter für heute an der Oberen Firstalm einbeziehen '
      '<span style="color:#4b5563;">(lädt beim Klick Modellwerte des Deutschen Wetterdienstes, <a href="/datenschutz.html">Datenschutz</a>)</span></label></div>'
      '<button class="hw-go" id="hw-go">Zeig mir Vorschläge</button>'
      '<div id="hw-out" aria-live="polite"></div></div>')

JS = '<script>(function(){var D=' + DATA + r''';
var st={z:(function(){var m=new Date().getMonth()+1;return (m==12||m<=3)?'winter':'sommer'})(),wer:'gem',zeit:'halb',hund:'nein'};
function mark(){document.querySelectorAll('#hw .hw-c').forEach(function(g){var q=g.getAttribute('data-q');g.querySelectorAll('button').forEach(function(b){b.type='button';b.setAttribute('aria-pressed',b.getAttribute('data-v')===st[q]?'true':'false')})})}
document.querySelectorAll('#hw .hw-c button').forEach(function(b){b.addEventListener('click',function(){st[b.parentNode.getAttribute('data-q')]=b.getAttribute('data-v');mark()})});mark();
function h(m){var s=Math.floor(m/60),r=m%60;return s+':'+(r<10?'0':'')+r+' Std.'}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var GR={kurz:[0,150],halb:[120,300],ganz:[270,600]};
function wahl(wx){var g=GR[st.zeit],L=[],gruende=[];
 var sturm=wx&&wx.boe>=60,gew=wx&&wx.code>=95,nass=wx&&(wx.reg>=8||wx.p>=70);
 if(st.z==='sommer'){
  L=D.s.filter(function(t){if(t.min<g[0]||t.min>g[1])return false;
   if(st.wer==='kinder'&&(t.t3||t.hm>450||t.min>240))return false;
   if(st.wer==='gem'&&(t.t3||t.hm>900))return false;
   if((sturm||gew)&&(t.t3||t.hoch>=1700))return false;return true});
  var ziel=(g[0]+g[1])/2;L.sort(function(a,b){var sa=Math.abs(a.min-ziel)-(st.wer==='sport'?a.hm/8:0),sb=Math.abs(b.min-ziel)-(st.wer==='sport'?b.hm/8:0);return sa-sb});
  L=L.slice(0,nass?2:3).map(function(t){return{t:t.t,url:t.url,m:t.km.toString().replace('.',',')+' km · '+t.hm.toLocaleString('de-DE')+' Hm · ca. '+h(t.min)+(t.t3?' · Trittsicherheit nötig (T3-Abschnitte)':''),w:t.strecke?'Streckentour – zurück mit Bus oder Bahn':''}});
 }else{
  L=D.w.filter(function(t){if(st.wer==='kinder'&&!t.kinder)return false;if(st.wer==='gem'&&t.art==='skitour')return false;if((sturm||gew)&&(t.sport||t.art==='skitour'))return false;
   if(st.zeit==='kurz'&&t.min>150)return false;if(st.zeit==='ganz'&&t.min<120&&st.wer==='sport')return false;return true});
  L.sort(function(a,b){return (st.wer==='sport'?(b.sport-a.sport):(a.sport-b.sport))||(a.min-b.min)});
  L=L.slice(0,3).map(function(t){return{t:t.t,url:t.url,m:t.info,w:''}});
 }
 if(gew)gruende.push('⛈️ Laut Modell sind heute Gewitter möglich: früh los, Gipfel und Grate meiden, rechtzeitig zurück.');
 if(sturm)gruende.push('🌬️ Böen bis '+Math.round(wx.boe)+' km/h im Modell: '+(st.z==='winter'?'Skitouren, Rotwand und Skigebiet sind weggelassen.':'ausgesetzte Grate und hohe Gipfel sind weggelassen.'));
 if(nass)gruende.push('🌧️ Viel Niederschlag angesagt: lieber kürzer – und eine Einkehr einplanen (<a href="/huetten.html">Hüttenführer</a>).');
 if(st.z==='winter')gruende.push('❄️ Abseits präparierter Wege vor jeder Tour den <a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">Lawinenlagebericht</a> lesen. Vom 1.12. bis 14.7. gilt in den Wildschutzgebieten im Rotwandgebiet Betretungsverbot.');
 if(st.hund==='ja')gruende.push(st.z==='winter'?'🐕 Mit Hund: Wild im Winter in Ruhe lassen und den Hund an die Leine nehmen – mehr in der <a href="/content/natur/index.html#waldkrank">Natur</a>.':'🐕 Mit Hund: an Weiden kurz anleinen und Abstand zu Mutterkühen halten – mehr in der <a href="/content/almwirtschaft/index.html">Almwirtschaft</a>.');
 return{L:L,g:gruende}}
function zeig(wx){var r=wahl(wx),o='';
 if(wx)o+='<div class="hw-wx">🌤️ <strong>Heute an der Oberen Firstalm (Modell):</strong> '+Math.round(wx.tmin)+' bis '+Math.round(wx.tmax)+' °C, Niederschlag '+wx.reg.toFixed(1).replace('.',',')+' mm (Wahrscheinlichkeit bis '+Math.round(wx.p)+' %), Böen bis '+Math.round(wx.boe)+' km/h. <a href="/wetter-webcams.html">Webcams &amp; Messwerte</a></div>';
 if(!r.L.length)o+='<div class="hw-k"><h4>Heute passt nichts genau</h4><div class="m">Probier eine andere Zeit – oder geh gemütlich einkehren: <a href="/huetten.html">Hüttenführer</a>.</div></div>';
 r.L.forEach(function(t,i){o+='<div class="hw-k"><h4>'+(i+1)+'. <a data-u="1" hr'+'ef="'+t.url+'">'+esc(t.t)+'</a></h4><div class="m">'+esc(t.m)+'</div>'+(t.w?'<div class="w">'+esc(t.w)+'</div>':'')+'</div>'});
 if(r.g.length)o+='<div class="hw-h">'+r.g.join('<br>')+'</div>';
 o+='<p style="font-size:.85rem;color:#4b5563;">Gehzeiten nach DAV-Formel aus den Tourenseiten; Wetter sind Modellwerte, keine Messung. Vor Ort zählt dein eigener Blick.</p>';
 var el=document.getElementById('hw-out');el.innerHTML=o;el.scrollIntoView({behavior:'smooth',block:'start'})}
document.getElementById('hw-go').addEventListener('click',function(){
 if(!document.getElementById('hw-wetter').checked){zeig(null);return}
 var u='/api/wetter?latitude=47.6705&longitude=11.8544&elevation=1375&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max,wind_gusts_10m_max&timezone=Europe%2FBerlin&forecast_days=1';
 fetch(u).then(function(r){return r.json()}).then(function(j){var d=j.daily;zeig({code:d.weather_code[0],tmax:d.temperature_2m_max[0],tmin:d.temperature_2m_min[0],reg:d.precipitation_sum[0]||0,p:d.precipitation_probability_max[0]||0,boe:d.wind_gusts_10m_max[0]||0})}).catch(function(){zeig(null)})});
})();</script>'''

body = (H2('fragen', '🤔 Vier kurze Fragen') + CSS + UI + JS
        + H2('so', 'ℹ️ So entstehen die Vorschläge')
        + P('Die Vorschläge kommen aus den Seiten von alpenexperte.de: 36 Wanderungen ab der Oberen Firstalm mit Länge, Höhenmetern und Gehzeit nach DAV-Formel, '
            'dazu im Winter Rodelbahn, Winterwanderungen, Langlauf, Skitouren und das Skigebiet. Mit Kindern erscheinen nur Touren bis 450 Hm ohne anspruchsvolle Abschnitte. '
            'Bei Sturm oder Gewitter im Modell fallen ausgesetzte Grate und Gipfel ab 1.700 m weg.')
        + P('Das Wetter holt die Seite erst, wenn du auf „Zeig mir Vorschläge“ tippst – aus dem Modell des Deutschen Wetterdienstes, für die Höhe der Alm. Ohne Häkchen wird nichts geladen.'))

seite('content/heute/index.html', 'Was machen wir heute? Tour-Vorschläge ab der Oberen Firstalm', '🤔 Was machen wir heute?',
      'Vier Fragen – und du bekommst passende Touren ab der Oberen Firstalm, mit dem Wetter von heute.', '',
      [('fragen', '🤔 Fragen'), ('so', 'ℹ️ So funktioniert’s')], body,
      'Tour-Vorschläge ab der Oberen Firstalm: Wandern, Rodeln, Winterwandern und Skitouren – passend zu Begleitung, Zeit und Wetter.',
      'Was machen wir heute?', 'Alle Touren: <a href="/content/wandern/index.html">Wandern</a> · <a href="/content/winter/index.html">Winter-Guide</a> · <a href="/huetten.html">Hütten</a>')
