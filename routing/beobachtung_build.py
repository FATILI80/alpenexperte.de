#!/usr/bin/env python3
"""Baut content/beobachtung/index.html: Eingabe für Fatihs tägliche Beobachtung an der Oberen Firstalm (nicht öffentlich verlinkt, noindex).
Kopf/Fuß von restaurants.html. Speichert über /api/beobachtung (Schreiben nur mit Schlüssel)."""
import re, os
SRC, F = 'restaurants.html', 'content/beobachtung/index.html'
s = open(SRC, encoding='utf-8').read()
a = s.find('<main'); z = s.find('</main>') + 7
fix = lambda t: re.sub(r'((?:href|src)=")(?![a-z]+:|/|#|data:)', r'\1/', t)
head, tail = fix(s[:a]), fix(s[z:])
head = re.sub(r'<title>.*?</title>', '<title>Beobachtung an der Alm eintragen | alpenexperte.de</title>', head, count=1, flags=re.S)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
head = re.sub(r'<link rel="canonical"[^>]*>', '', head)
head = re.sub(r'<meta name="robots"[^>]*>', '', head)
head = head.replace('</head>', '<meta name="robots" content="noindex, nofollow">\n</head>', 1)
F_ = 'display:block;font-weight:700;color:#14532d;margin:14px 0 6px;'
IN = 'width:100%;box-sizing:border-box;padding:11px 12px;border:1px solid #94a3b8;border-radius:10px;font-size:1rem;min-height:44px;'
def wahl(name, opts):
    return '<div style="display:flex;flex-wrap:wrap;gap:8px;">' + ''.join(
        f'<label style="display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:6px 14px;border:1px solid #94a3b8;border-radius:999px;background:#fff;cursor:pointer;"><input type="radio" name="{name}" value="{v}"> {t}</label>' for v, t in opts) + '</div>'
body = f'''<main id="main"><article class="container" style="max-width:640px;margin:0 auto;padding:24px 16px 48px;">
<h1 style="color:#14532d;margin:0 0 8px;">📝 Beobachtung an der Alm</h1>
<p style="margin:0 0 6px;">Ein Eintrag pro Tag, am besten morgens. Das dauert eine halbe Minute. Ein späterer Eintrag für denselben Tag ersetzt den früheren.</p>
<p style="margin:0 0 6px;color:#475569;font-size:.92rem;">Die Einträge sind öffentlich lesbar (für die Auswertung „Wie gut war die Prognose?“). Bitte keine Namen in die Notiz.</p>
<form id="bo" novalidate>
<label for="bo-datum" style="{F_}">Datum</label><input id="bo-datum" type="date" style="{IN}">
<span style="{F_}">🌫️ Nebel an der Alm?</span>{wahl("nebel", [("nein","nein"),("teilweise","teilweise"),("ja","ja")])}
<label for="bo-ns" style="{F_}">❄️ Neuschnee seit gestern, geschätzt (cm)</label><input id="bo-ns" type="number" inputmode="numeric" min="0" max="150" step="1" value="0" style="{IN}">
<span style="{F_}">🛷 Rodelbahn</span>{wahl("rodel", [("gut","gut"),("mittel","mittel"),("schlecht","schlecht"),("geschlossen","geschlossen"),("","weiß nicht")])}
<label for="bo-notiz" style="{F_}">Notiz (freiwillig, kurz)</label><input id="bo-notiz" type="text" maxlength="160" placeholder="z. B. Raureif, Sonne über dem Nebelmeer" style="{IN}">
<label for="bo-key" style="{F_}">Schlüssel</label><input id="bo-key" type="password" autocomplete="current-password" style="{IN}">
<p style="margin:4px 0 0;color:#475569;font-size:.88rem;">Wird nur auf diesem Handy gespeichert, damit du ihn nicht jedes Mal eintippen musst.</p>
<button type="submit" style="margin-top:18px;width:100%;min-height:48px;background:#14532d;color:#fff;border:0;border-radius:12px;font-size:1.05rem;font-weight:700;">Speichern</button>
<p id="bo-msg" aria-live="polite" style="margin:12px 0 0;font-weight:700;"></p>
</form>
<h2 style="color:#14532d;font-size:1.15rem;margin:28px 0 8px;">Letzte Einträge</h2><div id="bo-liste" style="font-size:.95rem;">Lade …</div>
</article></main>
<script>(function(){{
var $=function(i){{return document.getElementById(i);}};
var heute=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10);$('bo-datum').value=heute;
try{{var k=localStorage.getItem('bo-key');if(k)$('bo-key').value=k;}}catch(e){{}}
function liste(){{fetch('/api/beobachtung').then(function(r){{return r.json();}}).then(function(d){{var L=(d.beobachtungen||[]).slice(-7).reverse();
$('bo-liste').innerHTML=L.length?L.map(function(e){{return '<div style="padding:8px 0;border-bottom:1px solid #e2e8f0;"><strong>'+e.datum.split('-').reverse().join('.')+'</strong>: Nebel '+e.nebel+', Neuschnee '+e.neuschnee+' cm'+(e.rodel?', Rodelbahn '+e.rodel:'')+(e.notiz?' – '+e.notiz.replace(/[<>&]/g,''):'')+'</div>';}}).join(''):'Noch keine Einträge.';}}).catch(function(){{$('bo-liste').textContent='Liste gerade nicht erreichbar.';}});}}
liste();
$('bo').addEventListener('submit',function(ev){{ev.preventDefault();var m=$('bo-msg'),n=document.querySelector('input[name=nebel]:checked'),r=document.querySelector('input[name=rodel]:checked');
if(!n){{m.style.color='#b91c1c';m.textContent='Bitte Nebel ja/nein auswählen.';return;}}
var ns=Number($('bo-ns').value);if(!(ns>=0&&ns<=150)){{m.style.color='#b91c1c';m.textContent='Neuschnee bitte zwischen 0 und 150 cm.';return;}}
if(!$('bo-key').value){{m.style.color='#b91c1c';m.textContent='Bitte den Schlüssel eintragen.';return;}}
m.style.color='#334155';m.textContent='Speichere …';
fetch('/api/beobachtung',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{schluessel:$('bo-key').value,datum:$('bo-datum').value,nebel:n.value,neuschnee:ns,rodel:r?r.value:'',notiz:$('bo-notiz').value}})}})
.then(function(x){{return x.json().then(function(j){{return [x.status,j];}});}}).then(function(a){{if(a[0]===200){{try{{localStorage.setItem('bo-key',$('bo-key').value);}}catch(e){{}}m.style.color='#14532d';m.textContent='✅ Gespeichert. Danke!';liste();}}else{{m.style.color='#b91c1c';m.textContent=a[1].fehler||'Fehler beim Speichern.';}}}})
.catch(function(){{m.style.color='#b91c1c';m.textContent='Keine Verbindung – bitte später nochmal.';}});}});
}})();</script>'''
os.makedirs('content/beobachtung', exist_ok=True)
open(F, 'w', encoding='utf-8').write(head + body + tail)
print('ok', F)
