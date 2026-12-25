import subprocess
from playwright.sync_api import sync_playwright
import urllib.request as u
for x in ['downloads/aushang-heimweg.pdf','data/schule-schnee.csv','llms.txt']:
    r=u.urlopen(u.Request('https://alpenexperte.de/'+x,headers={'User-Agent':'Mozilla/5.0'}));b=r.read();print('LIVE',x,r.status,len(b),b'36 Touren' in b if 'llms' in x else '')
with sync_playwright() as pw:
    b=pw.chromium.launch();p=b.new_page(viewport={'width':360,'height':780},timezone_id='Europe/Berlin',locale='de-DE');E=[];p.on('pageerror',lambda e:E.append(str(e)[:100]))
    for q,s in [('','#blick'),('content/heimweg/index.html','#hw-jetzt'),('content/status/index.html','#status-box'),('content/methodik/index.html','#guete-box'),('content/schule/index.html','h1'),('content/wandern/touren/w35.html','#melden')]:
        r=p.goto('https://alpenexperte.de/'+q);p.wait_for_timeout(5000);print('LIVE',q or 'start',r.status,p.inner_text(s).replace('\n',' | ')[:1100],E)
    p.goto('https://alpenexperte.de/content/heimweg/index.html');print('LIVE tel',p.evaluate("[...document.querySelectorAll('main a[href^=\"tel:\"]')].map(a=>a.href.slice(4)+' '+a.innerText.replace(/[^0-9]/g,'')).join(', ')"))
