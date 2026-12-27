import os,json,time
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
from playwright.sync_api import sync_playwright as P
B='https://alpenexperte.de'
with P() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':360,'height':800},locale='de-DE'); g=c.new_page(); F=[]; g.on('pageerror',lambda e:F.append(str(e)[:160]))
    r=g.goto(B+'/content/vorschau/forschung.html',wait_until='networkidle'); print('LIVE Vorschau',r.status,g.title(),g.evaluate("[document.documentElement.scrollWidth,document.querySelectorAll('.kd').length,document.querySelector('meta[name=robots]').content,getComputedStyle(document.querySelector('#q1')).listStyleType]"))
    g.click('#sat-knopf'); g.wait_for_timeout(9000); print('LIVE Satelliten',g.evaluate("document.querySelector('#sat-o').innerText")[:900].replace('\n',' | '))
    g.screenshot(path='daten/v.png',clip={'x':0,'y':0,'width':360,'height':800})
    for u in ('/data/reihen/regenanteil-winter.csv','/data/reihen/rechenweg.txt','/data/reihen/satelliten-nacht.csv'):
        r=c.request.get(B+u); print('LIVE',u,r.status,len(r.body()),r.headers.get('content-type'))
    g.goto(B+'/content/werkzeuge/index.html#wz-satelliten',wait_until='networkidle'); g.wait_for_timeout(9000); print('LIVE Werkzeug',g.evaluate("document.querySelector('#wz-satelliten').innerText")[:500].replace('\n',' | '))
    for u in ('/content/methodik/','/content/daten/','/content/sternenhimmel/','/content/winter/schneeschuh/firstalm.html','/anreise.html'):
        g.goto(B+u,wait_until='domcontentloaded'); g.wait_for_timeout(1500); print('LIVE',u,g.evaluate("""()=>{const o=document.querySelector('main ol:not(.breadcrumb ol)'),u=document.querySelector('main ul[style*="line-height"]');return [o&&getComputedStyle(o).listStyleType,u&&getComputedStyle(u).listStyleType,document.documentElement.scrollWidth]}"""))
    s=c.request.get(B+'/sitemap.xml').text(); print('LIVE sitemap enthält Vorschau:','vorschau' in s); print('LIVE Fehler',F); b.close()
