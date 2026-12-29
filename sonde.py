import subprocess,sys,requests,time
H={'User-Agent':'Mozilla/5.0'}
for u in ['brecherspitz','seetemp','firstalm','dwd','lawine','rodelstatus','messlog','jetzt','tle','wetter?latitude=47.67&longitude=11.86&hourly=temperature_2m']:
    r=requests.get('https://alpenexperte.de/api/'+u,headers=H,timeout=60); d=r.json(); print('LIVE',u[:14],r.status_code,r.headers.get('x-vercel-cache'),{k:(len(v) if isinstance(v,(list,dict)) else str(v)[:30]) for k,v in d.items()} if isinstance(d,dict) else len(d))
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':360,'height':740},timezone_id='Europe/Berlin'); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:100])); g.goto('https://alpenexperte.de/wetter-webcams.html',timeout=60000); g.wait_for_timeout(5000); print('LIVE Seite',g.evaluate("(()=>{const t=document.querySelector('main').innerText,i=t.search(/Temperatur Brecherspitz/);return t.slice(i,i+260).replace(/\\n+/g,' / ')})()"),E,'nicht abrufbar:',g.evaluate("/nicht abrufbar/.test(document.body.innerText)"))
import re
from concurrent.futures import ThreadPoolExecutor
S=re.findall('<loc>(.*?)</loc>',requests.get('https://alpenexperte.de/sitemap.xml',headers=H).text)
with ThreadPoolExecutor(6) as e: C=list(e.map(lambda u:(requests.get(u,headers=H,timeout=40).status_code,u),S))
print('LIVE Seiten',len(C),'fehlerhaft',[x for x in C if x[0]!=200])
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':360,'height':740},timezone_id='Europe/Berlin'); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:100])); g.goto('https://alpenexperte.de/',timeout=60000); g.wait_for_timeout(6000); print('LIVE Start',g.evaluate("(()=>{const t=document.body.innerText,i=t.indexOf('Heute am Spitzingsee');return t.slice(i,i+650).replace(/\\n+/g,' / ')})()"),E)
