import urllib.request,re
from playwright.sync_api import sync_playwright
U='https://alpenexperte.de/medien/rodelbahn-firstalm.mp4?v=2'
r=urllib.request.urlopen(urllib.request.Request(U,headers={'Range':'bytes=0-99'})); print('LIVE Datei',r.status,r.headers.get('Content-Type'),r.headers.get('Content-Range'))
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); pg=b.new_page(viewport={'width':412,'height':860}); pg.on('pageerror',lambda e:print('LIVE ERR',e)); pg.goto('https://alpenexperte.de/content/winter/firstalm-rodelbahn.html#film'); pg.wait_for_timeout(2500)
    print('LIVE Text',pg.evaluate("document.querySelector('#film').innerText.slice(0,330)")); print('LIVE Quelle',pg.evaluate("document.querySelector('#film video').outerHTML.slice(0,300)"))
    print('LIVE Spiel',pg.evaluate("(async()=>{const v=document.querySelector('#film video');v.muted=true;await v.play();await new Promise(r=>setTimeout(r,4000));const a=v.currentTime;v.currentTime=150;await new Promise(r=>setTimeout(r,4000));return [a,v.currentTime,v.duration,v.videoWidth,v.videoHeight,v.error]})()"))
    pg.goto('https://alpenexperte.de/neuigkeiten.html'); print('LIVE Neu','die Abfahrt als berechneter Film' in pg.content())
