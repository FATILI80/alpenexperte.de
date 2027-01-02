import urllib.request
from playwright.sync_api import sync_playwright
q=urllib.request.Request('https://alpenexperte.de/medien/rodelbahn-firstalm.mp4?v=1',headers={'Range':'bytes=0-99'}); r=urllib.request.urlopen(q); print('LIVE Datei',r.status,r.headers.get('Content-Type'),r.headers.get('Content-Range'))
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); pg=b.new_page(viewport={'width':412,'height':860}); pg.on('pageerror',lambda e:print('LIVE ERR',e)); pg.goto('https://alpenexperte.de/content/winter/firstalm-rodelbahn.html#film'); pg.wait_for_timeout(2000)
    print('LIVE',pg.evaluate("(async()=>{const v=document.querySelector('#film video');v.muted=true;await v.play();await new Promise(r=>setTimeout(r,4000));return [v.currentTime,v.duration,v.videoWidth,v.videoHeight,v.error]})()"))
