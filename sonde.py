from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); pg=b.new_page(viewport={'width':412,'height':900},locale='de-DE',timezone_id='Europe/Berlin'); pg.goto('https://alpenexperte.de/wetter-webcams.html'); pg.wait_for_timeout(9000)
    t=pg.evaluate("document.body.innerText"); import re
    for k in ('Liter','20 Vorhersagen','Modell-Lauf','Stand'): print('LIVE',k,[re.sub(r'\s+',' ',t[max(0,m.start()-160):m.end()+200]) for m in re.finditer(k,t)][:2])
    print('LIVE Menüs sichtbar',pg.evaluate("[...document.querySelectorAll('nav,header,.megamenu')].filter(e=>e.offsetHeight>0).map(e=>e.tagName+'.'+e.className+' '+e.offsetHeight)")); b.close()
