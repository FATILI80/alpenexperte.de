#!/usr/bin/env python3
"""Seitensuche rein im Browser: Index aus Titel, Beschreibung und Überschriften aller veröffentlichten Seiten -> js/suche-index.json, Seite /suche.html"""
import html, json, re, subprocess, sys
sys.path.insert(0, 'routing')
from kern import seite
files = [f for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True).stdout.split()
         if not f.startswith(('_', 'docs/', 'templates/', 'content/en/', 'routing/', 'content/beobachtung/', 'content/warnung/', 'content/vorschau/')) and f not in ('offline.html', '404.html', 'suche.html')]
idx = []
for f in sorted(files):
    s = open(f, encoding='utf-8', errors='ignore').read()
    t = re.search(r'<title>(.*?)</title>', s, re.S); d = re.search(r'<meta name="description"\s+content="([^"]*)"', s)
    h = [re.sub(r'<[^>]+>|\s+', ' ', x).strip() for x in re.findall(r'<h[23][^>]*>(.*?)</h[23]>', s, re.S)][:25]
    titel = html.unescape(re.sub(r'\s*\|\s*alpenexperte\.de\s*$', '', t.group(1).strip())) if t else f
    idx.append({'u': '/' + ('' if f == 'index.html' else (f[:-10] if f.endswith('/index.html') else f)), 't': titel,
                'd': html.unescape(d.group(1)) if d else '', 'h': html.unescape(' · '.join(x for x in h if x))[:600]})
json.dump(idx, open('js/suche-index.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
body = ('<div style="background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">'
        '<input id="q" type="search" aria-label="Suche auf alpenexperte.de" placeholder="z. B. Rodeln, Brecherspitz, Gravel Tirol, Gams …" autofocus style="width:100%;padding:11px;border-radius:8px;border:1px solid #94a3b8;font-size:1.05rem;">'
        '<p id="anz" style="font-size:.88rem;color:#334155;margin:8px 0 0;"></p></div><div id="treffer" style="margin-top:12px;"></div>'
        '<p style="font-size:.8rem;color:#4b5563;">Die Suche läuft komplett in deinem Browser; deine Eingabe wird nicht verschickt.</p>'
        '<script>(function(){var I=[],q=document.getElementById("q"),out=document.getElementById("treffer"),anz=document.getElementById("anz");'
        'function norm(s){return s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"")}'
        'function esc(s){return s.replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
        'function such(){var w=norm(q.value).split(/\\s+/).filter(Boolean);if(!w.length){out.innerHTML="";anz.textContent=I.length+" Seiten durchsuchbar";return}'
        'var R=I.map(function(e){var t=norm(e.t),d=norm(e.d),h=norm(e.h),p=0;for(var i=0;i<w.length;i++){var x=w[i],k=(t.indexOf(x)>=0?5:0)+(d.indexOf(x)>=0?2:0)+(h.indexOf(x)>=0?1:0);if(!k)return null;p+=k}return[p,e]}).filter(Boolean).sort(function(a,b){return b[0]-a[0]}).slice(0,40);'
        'anz.textContent=R.length+" Treffer";out.innerHTML=R.map(function(r){var e=r[1];return \'<a href=\\\'\'+e.u+\'\\\' style="display:block;text-decoration:none;background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:10px 12px;margin:0 0 8px;color:#1f2933;"><strong style="color:#14532d;">\'+esc(e.t)+\'</strong><br><span style="font-size:.88rem;">\'+esc(e.d)+\'</span></a>\'}).join("")}'
        'fetch("/js/suche-index.json?v=' + __import__('hashlib').sha256(open('js/suche-index.json', 'rb').read()).hexdigest()[:10] + '").then(function(r){return r.json()}).then(function(d){I=d;var u=new URLSearchParams(location.search).get("q");if(u)q.value=u;such()});q.addEventListener("input",such)})();</script>')
seite('suche.html', 'Suche – alle Seiten von alpenexperte.de', '🔎 Suche', 'Alle Seiten zu Touren, Hütten, Natur und Wissen durchsuchen.', '', [], body,
      'Alle Seiten von alpenexperte.de durchsuchen: Touren, Hütten, Natur, Sterne und Wissen.', 'Suche', 'Zurück zur <a href="/">Startseite</a>')
print('Suchindex:', len(idx), 'Seiten')
