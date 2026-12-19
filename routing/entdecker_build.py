#!/usr/bin/env python3
"""Alm-Entdeckerpass für Kinder: abhaken am Handy (bleibt nur im Browser) oder ausdrucken.
Nur Dinge, die es rund um die Obere Firstalm wirklich gibt; Schutzregeln aus Pflanzen- und Tierwelt. Baut content/entdecker/index.html."""
import json, sys
sys.path.insert(0, 'routing')
from kern import seite, H2, P

SOMMER = [('⛰️', 'Ein Gipfelkreuz', 'von unten sehen zählt auch'), ('🪧', 'Einen gelben Wegweiser mit Gehzeit', 'Wie lange steht drauf?'),
          ('🔴', 'Eine rot-weiß-rote Markierung', 'an einem Stein oder Baum'), ('🐄', 'Eine Kuh mit Glocke', 'Abstand halten, nicht streicheln'),
          ('🌸', 'Eine Alpenrose', 'nur anschauen, nicht abreißen'), ('💙', 'Einen Enzian', 'geschützt – nur anschauen'),
          ('💧', 'Einen Bergbach', 'Hör mal, wie er rauscht'), ('🐜', 'Einen Ameisenhaufen', 'nicht hineinstechen'),
          ('🌲', 'Einen Zapfen am Boden', 'Wie groß ist deiner?'), ('🦅', 'Einen Vogel, der hoch oben kreist', 'ganz ruhig schauen'),
          ('🏞️', 'Den Spitzingsee von oben', 'Wo ist das Wasser am dunkelsten?'), ('👂', 'Einen Murmeltier-Pfiff hören', 'am besten morgens – ganz leise sein')]
WINTER = [('⛰️', 'Ein Gipfelkreuz im Schnee', 'von unten sehen zählt auch'), ('🐾', 'Tierspuren im Schnee', 'Wer ist hier gelaufen?'),
          ('🧊', 'Einen Eiszapfen', 'nicht abbrechen, wo er über dem Weg hängt'), ('❄️', 'Eine Schneeflocke auf dem Handschuh', 'Wie viele Zacken hat sie?'),
          ('🛷', 'Eine Fahrt auf der Rodelbahn', 'immer auf der Bahn bleiben'), ('⛄', 'Einen Schneemann – gebaut oder entdeckt', ''),
          ('🪧', 'Einen gelben Wegweiser', 'Wohin zeigt er?'), ('🌲', 'Einen Baum mit Schneemütze', ''),
          ('🌬️', 'Deinen Atem als Wölkchen', 'Wie weit kommt er?'), ('🔦', 'Ein Licht im Dunkeln', 'abends an der Rodelbahn'),
          ('🏞️', 'Den Spitzingsee unter Schnee', 'Ist er zugefroren?'), ('☕', 'Einen heißen Kakao auf der Alm', 'den hast du dir verdient')]
DATA = json.dumps(dict(sommer=SOMMER, winter=WINTER), ensure_ascii=False)
CSS = ('<style>.ep-s{display:flex;gap:8px;margin:0 0 12px}.ep-s button{border:2px solid #2e7d32;background:#fff;color:#14532d;border-radius:999px;padding:9px 16px;font:700 .95rem system-ui;min-height:44px;cursor:pointer}'
       '.ep-s button[aria-pressed="true"]{background:#14532d;color:#fff}'
       '.ep-g{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}@media(min-width:720px){.ep-g{grid-template-columns:repeat(3,1fr)}}'
       '.ep-k{position:relative;background:#fff;border:2px solid #d1e7d6;border-radius:14px;padding:12px;text-align:left;cursor:pointer;font:inherit;color:#1f2933;min-height:120px}'
       '.ep-k .i{font-size:2rem;line-height:1}.ep-k .t{font-weight:700;margin:6px 0 2px;color:#14532d}.ep-k .h{font-size:.82rem;color:#4b5563}'
       '.ep-k[aria-pressed="true"]{background:#ecfdf5;border-color:#16a34a}.ep-k[aria-pressed="true"]::after{content:"✓";position:absolute;top:8px;right:10px;background:#16a34a;color:#fff;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;font-weight:800}'
       '.ep-z{background:#fff7ed;border:1px solid #fed7aa;border-radius:12px;padding:10px 14px;margin:12px 0;font-weight:700;color:#9a3412}'
       '.ep-u{display:none;background:linear-gradient(135deg,#fef3c7,#ecfdf5);border:3px solid #16a34a;border-radius:16px;padding:18px;margin:14px 0;text-align:center}'
       '.ep-u.an{display:block}.ep-u h3{margin:0 0 6px;color:#14532d;font-size:1.3rem}.ep-u input{font-size:1.1rem;padding:9px 12px;border:2px solid #cbd5e1;border-radius:10px;text-align:center;width:min(100%,320px)}'
       '.ep-a{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}.ep-a button{border:0;border-radius:12px;padding:12px 16px;font:700 1rem system-ui;min-height:46px;cursor:pointer;background:#14532d;color:#fff}'
       '.ep-a button.neu{background:#e5e7eb;color:#1f2933}'
       '@media print{body>header,.site-header,nav,footer,.kat-nav,.ep-s,.ep-a,#ep-tipps,#ep-z,#langPick,[class*="cookie"],[id*="cookie"]{display:none!important}.ep-k{background:#fff!important}.ep-k::after{display:none!important}'
       '.ep-g{grid-template-columns:repeat(3,1fr)!important}.ep-k{min-height:0;break-inside:avoid;border:2px solid #000}.ep-k::before{content:"☐ ";font-size:1.4rem}.ep-u{display:block!important;border:2px solid #000}}</style>')
UI = ('<div class="ep-s" id="ep-s"><button type="button" data-z="sommer">🌸 Sommer</button><button type="button" data-z="winter">❄️ Winter</button></div>'
      '<div class="ep-z" id="ep-z" aria-live="polite"></div><div class="ep-g" id="ep-g"></div>'
      '<div class="ep-u" id="ep-u"><div style="font-size:2.4rem;">🏅</div><h3>Urkunde: Echte Alm-Entdeckerin / echter Alm-Entdecker</h3>'
      '<p style="margin:6px 0;">hat alle 12 Dinge rund um die Obere Firstalm (1.375 m) gefunden.</p>'
      '<input type="text" id="ep-name" maxlength="30" placeholder="Dein Name" aria-label="Dein Name"><p id="ep-datum" style="margin:8px 0 0;color:#4b5563;"></p></div>'
      '<div class="ep-a"><button type="button" id="ep-druck">🖨️ Ausdrucken</button><button type="button" class="neu" id="ep-reset">↺ Neu anfangen</button></div>')
JS = '<script>(function(){var D=' + DATA + r''';var m=new Date().getMonth()+1,z=(m==12||m<=4)?'winter':'sommer',hat={};
function lad(){try{hat=JSON.parse(localStorage.getItem('ep-'+z)||'{}')}catch(e){hat={}}}function spei(){try{localStorage.setItem('ep-'+z,JSON.stringify(hat))}catch(e){}}
function zeig(){var g=document.getElementById('ep-g');g.innerHTML='';var n=0;D[z].forEach(function(it,i){var b=document.createElement('button');b.type='button';b.className='ep-k';
 b.setAttribute('aria-pressed',hat[i]?'true':'false');if(hat[i])n++;b.innerHTML='<div class="i" aria-hidden="true">'+it[0]+'</div><div class="t">'+it[1]+'</div><div class="h">'+it[2]+'</div>';
 b.addEventListener('click',function(){hat[i]=!hat[i];spei();zeig()});g.appendChild(b)});
 document.getElementById('ep-z').textContent=n===12?'🎉 Alle 12 gefunden!':'Gefunden: '+n+' von 12';
 document.getElementById('ep-u').classList.toggle('an',n===12);
 document.querySelectorAll('#ep-s button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-z')===z?'true':'false')})}
document.querySelectorAll('#ep-s button').forEach(function(b){b.addEventListener('click',function(){z=b.getAttribute('data-z');lad();zeig()})});
document.getElementById('ep-datum').textContent=new Date().toLocaleDateString('de-DE',{day:'numeric',month:'long',year:'numeric'});
document.getElementById('ep-druck').addEventListener('click',function(){window.print()});
document.getElementById('ep-reset').addEventListener('click',function(){hat={};spei();zeig()});lad();zeig()})();</script>'''
TIPPS = ('<div id="ep-tipps">' + H2('regeln', '🌱 Entdecker-Regeln')
         + '<ul style="line-height:1.8;color:#1f2933;"><li>Blumen bleiben stehen – Enzian und Orchideen sind geschützt. Mehr in der <a href="/content/botanik/index.html">Pflanzenwelt</a>.</li>'
         '<li>Kühen nicht zu nahe kommen und Kälber in Ruhe lassen. Mehr in der <a href="/content/almwirtschaft/index.html">Almwirtschaft</a>.</li>'
         '<li>Tiere nur aus der Ferne beobachten, besonders im Winter. Mehr in der <a href="/content/fauna/index.html">Tierwelt</a>.</li>'
         '<li>Auf den Wegen bleiben – und bei den Großen bleiben.</li></ul>'
         + P('Die Häkchen bleiben nur auf deinem Gerät. Zum Ausdrucken einfach „Ausdrucken“ tippen – dann gibt es Kästchen zum Ankreuzen mit dem Stift.') + '</div>')
body = H2('pass', '🔎 Dein Entdeckerpass') + CSS + UI + JS + TIPPS
seite('content/entdecker/index.html', 'Alm-Entdeckerpass für Kinder an der Oberen Firstalm', '🔎 Alm-Entdeckerpass',
      'Zwölf Dinge rund um die Obere Firstalm – wer findet alle? Mit Urkunde zum Ausdrucken. Für Sommer und Winter.', '',
      [('pass', '🔎 Pass'), ('regeln', '🌱 Regeln')], body,
      'Alm-Entdeckerpass für Kinder: zwölf Dinge rund um die Obere Firstalm am Spitzingsee finden und abhaken – für Sommer und Winter, mit Urkunde.',
      'Entdeckerpass', 'Für Familien: <a href="/content/winter/rodeln-familie.html">Rodeln mit Kindern</a> · <a href="/content/heute/index.html">Was machen wir heute?</a>')
