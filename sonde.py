import os
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
from playwright.sync_api import sync_playwright as P
B='https://alpenexperte.de'
with P() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':360,'height':800},locale='de-DE'); g=c.new_page(); F=[]; g.on('pageerror',lambda e:F.append(str(e)[:160]))
    r=g.goto(B+'/content/klima/region.html',wait_until='networkidle'); print('LIVE Seite',r.status,g.title(),g.evaluate("[document.documentElement.scrollWidth,document.querySelectorAll('.kd').length,(document.querySelector('meta[name=robots]')||{}).content||'kein noindex',!!document.querySelector('#mitmachen')]"))
    g.click('.neu-kopf button'); g.wait_for_timeout(500); print('LIVE Menü',g.evaluate("[...document.querySelectorAll('#menue a')].filter(a=>/Langzeit/.test(a.textContent)).map(a=>a.href)"))
    r=g.goto(B+'/content/vorschau/forschung.html',wait_until='domcontentloaded'); print('LIVE Vorschau-Adresse →',g.url,r.status)
    g.goto(B+'/',wait_until='networkidle'); print('LIVE Start',g.evaluate("[...document.querySelectorAll('a[href*=\"klima/region\"]')].map(a=>a.textContent.trim().slice(0,60))"))
    for u,t in (('/content/klima/','Was sich am Spitzingsee'),('/content/daten/','74 Quellen'),('/content/schule/','Langzeitdaten'),('/content/methodik/','Langzeitdaten'),('/neuigkeiten.html','Was sich am Spitzingsee'),('/sitemap.xml','klima/region.html')):
        x=c.request.get(B+u); print('LIVE',u,x.status,t in x.text())
    j=c.request.get(B+'/data/reihen/datapackage.json').json(); print('LIVE Paket',j['homepage'],len(j['resources']),[c.request.get(B+'/data/reihen/'+r['path']).status for r in j['resources']],c.request.get(B+'/data/reihen/rechenweg.txt').status)
    print('LIVE Fehler',F); b.close()
