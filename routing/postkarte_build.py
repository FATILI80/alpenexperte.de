#!/usr/bin/env python3
"""Digitale Alm-Postkarte: läuft komplett im Browser (Canvas), nichts wird hochgeladen oder gespeichert.
Hintergründe nur eigene Fotos von Fatih (Bildnachweis) oder das eigene Foto des Besuchers. Baut content/postkarte/index.html."""
import json, sys
sys.path.insert(0, 'routing')
from kern import seite, H2, P

BILDER = [('AusblickWinterunterfirst.jpg', 'Winter unter der Firstalm', 'Liebe Grüße vom Berg!'),
          ('hero-winter-sonnwendjoch.webp', 'Blick zum Sonnwendjoch über dem Nebel', 'Über den Wolken ist die Welt in Ordnung – liebe Grüße!'),
          ('nebelmeer-mondnacht-firstalm-2026-12.jpg', 'Mondnacht über dem Nebelmeer', 'Frohe Weihnachten von der Alm!'),
          ('alm-notiz-2026-12-22-sterne.webp', 'Fichten unter dem Sternenhimmel', 'Schnee, Sterne, Stille – herzliche Grüße!'),
          ('postkarte-schneemaenner-sternennacht.jpg', 'Schneemänner unter Sternen', 'Die Schneemänner und wir grüßen euch!'),
          ('postkarte-mondnacht-baenke.jpg', 'Verschneite Bänke in der Mondnacht', 'Guten Rutsch ins neue Jahr!'),
          ('alm-notiz-2026-12-14.webp', 'Tief verschneite Alm', 'Hier liegt Schnee bis zum Dach – wir denken an euch!'),
          ('alm-notiz-2026-12-12.webp', 'Terrasse im Schnee', 'Bis bald auf der Alm!'),
          ('abendblick-mangfallgebirge.jpg', 'Abendblick', 'Schöne Grüße vom Abendlicht am Berg!'),
          ('Bergaussicht.jpg', 'Almwiese im Sommer', 'Sonnige Grüße von der Almwiese!')]
GRUESSE = ['Liebe Grüße vom Berg!', 'Frohe Weihnachten von der Alm!', 'Guten Rutsch ins neue Jahr!', 'Wir denken an euch!',
           'Bis bald auf der Alm!', 'Alles Gute zum Geburtstag!', 'Schnee, Sterne, Stille – herzliche Grüße!']
CSS = ('<style>.pk-w{display:grid;gap:16px}.pk-w>div{min-width:0}@media(min-width:820px){.pk-w{grid-template-columns:1fr 1fr;align-items:start}}'
       '.pk-b{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px}.pk-b button{border:3px solid transparent;padding:0;border-radius:10px;overflow:hidden;flex:0 0 84px;height:84px;cursor:pointer;background:#e5e7eb}'
       '.pk-b button[aria-pressed="true"]{border-color:#ea580c}.pk-b img{width:100%;height:100%;object-fit:cover;display:block}'
       '.pk-b label{flex:0 0 84px;height:84px;border:2px dashed #2e7d32;border-radius:10px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:.8rem;color:#14532d;font-weight:700;cursor:pointer}'
       '.pk-f label.t{display:block;font-weight:700;color:#14532d;margin:12px 0 6px}.pk-f input[type=text]{width:100%;box-sizing:border-box;font-size:1rem;padding:11px 12px;border:2px solid #cbd5e1;border-radius:10px}'
       '.pk-a{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.pk-a button{border:0;border-radius:12px;padding:13px 18px;font:700 1rem system-ui,sans-serif;min-height:48px;cursor:pointer}'
       '#pk-teilen{background:#ea580c;color:#fff}#pk-laden{background:#14532d;color:#fff}'
       '#pk-c{width:100%;max-width:440px;height:auto;border-radius:14px;box-shadow:0 6px 24px rgba(0,0,0,.18);display:block;margin:0 auto}</style>')
UI = ('<div class="pk-w"><div><canvas id="pk-c" width="1080" height="1350" aria-label="Vorschau deiner Postkarte"></canvas></div><div class="pk-f">'
      '<label class="t">1. Bild wählen</label><div class="pk-b" id="pk-b"><label>📷 Eigenes Foto<input type="file" id="pk-file" accept="image/*" hidden></label>'
      + ''.join(f'<button type="button" data-src="/images/{f}" data-gruss="{g}" aria-label="{a}"><img src="/images/{f.rsplit(".",1)[0]}-400.webp" alt="{a}" loading="lazy"></button>' for f, a, g in BILDER)
      + '</div>'
      '<label class="t" for="pk-gruss">2. Dein Gruß</label><input type="text" id="pk-gruss" maxlength="60" value="Liebe Grüße vom Berg!">'
      '<div class="pk-g" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">' + ''.join(f'<button type="button" class="pk-gc" style="border:1px solid #f9a8d4;background:#fdf2f8;color:#9d174d;border-radius:999px;padding:7px 11px;font:600 .85rem system-ui,sans-serif;min-height:38px;cursor:pointer">{g}</button>' for g in GRUESSE) + '</div>'
      '<label class="t" for="pk-name">3. Von (optional)</label><input type="text" id="pk-name" maxlength="30" placeholder="z. B. Familie Huber">'
      '<div class="pk-a"><button type="button" id="pk-teilen">📤 Teilen</button><button type="button" id="pk-laden">⬇️ Speichern</button></div>'
      '<p style="font-size:.85rem;color:#4b5563;margin-top:10px;">Die Karte entsteht nur auf deinem Handy. Es wird kein Foto hochgeladen und nichts gespeichert.</p>'
      '</div></div>')
JS = r'''<script>(function(){var c=document.getElementById('pk-c'),x=c.getContext('2d'),img=new Image(),eigen=false;
function datum(){return new Date().toLocaleDateString('de-DE',{day:'numeric',month:'long',year:'numeric'})}
function rr(X,Y,W,H,r){x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+W,Y,X+W,Y+H,r);x.arcTo(X+W,Y+H,X,Y+H,r);x.arcTo(X,Y+H,X,Y,r);x.arcTo(X,Y,X+W,Y,r);x.closePath()}
function mal(){var W=1080,H=1350;x.fillStyle='#14532d';x.fillRect(0,0,W,H);
 if(img.complete&&img.naturalWidth){var s=Math.max(W/img.naturalWidth,H/img.naturalHeight),w=img.naturalWidth*s,h=img.naturalHeight*s;x.drawImage(img,(W-w)/2,(H-h)/2,w,h)}
 var g=x.createLinearGradient(0,H*.42,0,H);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.45,'rgba(0,0,0,.45)');g.addColorStop(1,'rgba(0,0,0,.82)');x.fillStyle=g;x.fillRect(0,H*.42,W,H*.58);
 x.fillStyle='rgba(255,255,255,.92)';rr(48,48,300,96,48);x.fill();x.fillStyle='#14532d';x.font='700 40px system-ui,sans-serif';x.textBaseline='middle';x.fillText('⛰️ 1.375 m',82,97);
 x.fillStyle='#fff';x.textBaseline='alphabetic';x.shadowColor='rgba(0,0,0,.55)';x.shadowBlur=12;x.font='800 78px Georgia,serif';x.fillText('Grüße von der',60,H-330);x.fillText('Oberen Firstalm',60,H-245);
 var t=document.getElementById('pk-gruss').value.trim(),n=document.getElementById('pk-name').value.trim();
 x.font='500 46px system-ui,sans-serif';var zeilen=[],z='';t.split(/\s+/).forEach(function(w){var p=z?z+' '+w:w;if(x.measureText(p).width>960){zeilen.push(z);z=w}else z=p});if(z)zeilen.push(z);
 zeilen.slice(0,2).forEach(function(l,i){x.fillText(l,60,H-165+i*56)});
 x.font='400 34px system-ui,sans-serif';x.fillStyle='rgba(255,255,255,.88)';x.fillText((n?n+' · ':'')+datum()+' · Spitzingsee',60,H-48);
 x.font='600 28px system-ui,sans-serif';x.textAlign='right';x.fillStyle='#fff';x.fillText('alpenexperte.de',W-48,72+40);x.textAlign='left';x.shadowBlur=0}
function lade(src){img=new Image();img.onload=mal;img.src=src}
var gr=document.getElementById('pk-gruss'),selbst=false;gr.addEventListener('input',function(){selbst=true});
document.querySelectorAll('.pk-gc').forEach(function(k){k.addEventListener('click',function(){gr.value=k.textContent;selbst=true;mal()})});
var bs=document.querySelectorAll('#pk-b button');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(o){o.setAttribute('aria-pressed','false')});b.setAttribute('aria-pressed','true');if(!selbst&&b.getAttribute('data-gruss'))gr.value=b.getAttribute('data-gruss');lade(b.getAttribute('data-src'))})});
bs[0].setAttribute('aria-pressed','true');lade(bs[0].getAttribute('data-src'));
document.getElementById('pk-file').addEventListener('change',function(e){var f=e.target.files[0];if(!f)return;bs.forEach(function(o){o.setAttribute('aria-pressed','false')});var u=URL.createObjectURL(f);lade(u)});
['pk-gruss','pk-name'].forEach(function(i){document.getElementById(i).addEventListener('input',mal)});
function blob(cb){c.toBlob(cb,'image/jpeg',.9)}
document.getElementById('pk-laden').addEventListener('click',function(){blob(function(b){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='gruesse-obere-firstalm.jpg';document.body.appendChild(a);a.click();a.remove()})});
document.getElementById('pk-teilen').addEventListener('click',function(){blob(function(b){var f=new File([b],'gruesse-obere-firstalm.jpg',{type:'image/jpeg'});
 if(navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f],text:'Grüße von der Oberen Firstalm!'}).catch(function(){})}
 else{var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f.name;document.body.appendChild(a);a.click();a.remove()}})});
})();</script>'''
body = H2('karte', '💌 Deine Postkarte') + CSS + UI + JS + H2('info', 'ℹ️ Gut zu wissen') + P(
    'Die zehn Bilder sind eigene Aufnahmen von der Oberen Firstalm und aus der Umgebung (Foto: Fatih Özhan) – du darfst die Karte privat verschicken und posten. '
    'Mit „Eigenes Foto“ nimmst du dein Bild vom Tag; es bleibt auf deinem Gerät. „Teilen“ öffnet auf dem Handy direkt WhatsApp, Signal, Mail und Co.')
seite('content/postkarte/index.html', 'Alm-Postkarte: Grüße von der Oberen Firstalm verschicken', '💌 Grüße von der Oberen Firstalm',
      'Bild wählen, Gruß schreiben, teilen – deine digitale Postkarte vom Spitzingsee.', '', [('karte', '💌 Postkarte'), ('info', 'ℹ️ Info')], body,
      'Digitale Postkarte von der Oberen Firstalm (1.375 m) am Spitzingsee: Bild wählen, Gruß schreiben und per WhatsApp oder Mail teilen.',
      'Alm-Postkarte', 'Mehr von der Alm: <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn</a> · <a href="/wetter-webcams.html">Webcams</a>')
