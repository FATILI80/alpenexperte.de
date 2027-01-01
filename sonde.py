import os
from playwright.sync_api import sync_playwright
os.makedirs('daten',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    for n,w,h in(('handy',412,860),('laptop',1360,800)):
        c=b.new_context(viewport={'width':w,'height':h},timezone_id='Europe/Berlin',service_workers='block'); pg=c.new_page(); pg.on('pageerror',lambda e:print('LIVE FEHLER',e)); pg.on('response',lambda r:r.status>=400 and print('LIVE',r.status,r.url[:120]))
        pg.goto('https://alpenexperte.de/',wait_until='load'); pg.wait_for_timeout(3500)
        t="[document.querySelector('.zahl').innerText,document.querySelector('.blatt').innerText,document.querySelector('.lage').innerText].map(x=>x.replace(/\\n+/g,' | '))"
        print('LIVE',n,pg.evaluate(t),pg.evaluate("Math.round(performance.getEntriesByType('resource').reduce((a,r)=>a+r.transferSize,0)/1024)+' KB, LCP-Bild '+performance.getEntriesByType('resource').filter(r=>/karte\\//.test(r.name)).map(r=>Math.round(r.responseEnd)+'ms')"))
        pg.screenshot(path=f'daten/{n}.png')
        pg.click('.modus button[data-modus=nacht]'); pg.wait_for_timeout(5000); print('LIVE',n,pg.evaluate(t)[:2]); pg.screenshot(path=f'daten/{n}-nacht.png')
    c=b.new_context(viewport={'width':360,'height':780},service_workers='block'); pg=c.new_page(); pg.on('pageerror',lambda e:print('LIVE FEHLER',e))
    pg.goto('https://alpenexperte.de/content/gravel/touren/f15.html'); pg.wait_for_timeout(3000)
    print('LIVE gravel',pg.evaluate("(()=>{const p=document.querySelector('main svg polyline[fill=none]');p.ownerSVGElement.scrollIntoView({block:'center'});return [...document.scripts].map(s=>s.src).filter(s=>/bewegung|neu\\.js/.test(s))})()")); pg.wait_for_timeout(700); print('LIVE unterwegs',pg.evaluate("document.querySelector('main svg polyline[fill=none]').getAttribute('stroke-dasharray')")); pg.wait_for_timeout(2500); print('LIVE danach',pg.evaluate("document.querySelector('main svg polyline[fill=none]').getAttribute('stroke-dasharray')"))
    pg.goto('https://alpenexperte.de/'); print('LIVE start',pg.evaluate("[...document.scripts].map(s=>s.src).filter(s=>/karte-start|bewegung/.test(s))"))
