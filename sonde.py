import requests,time,datetime as d
from playwright.sync_api import sync_playwright
import os; os.makedirs('daten',exist_ok=True)
for u in ('wetter?karte=1','jetzt?karte=1','jetzt','wetter?spanne=1'):
    s=time.time(); r=requests.get('https://alpenexperte.de/api/'+u,timeout=60); j=r.json(); print('LIVE',u,r.status_code,len(r.content)//1024,'KB',round(time.time()-s,1),'s',j.get('lauf'),len(j.get('bilder',[])),d.datetime.utcfromtimestamp(j['gemessen_bis']) if 'gemessen_bis' in j else '',(j.get('alm') or [])[:30],j.get('fehler'))
import subprocess; subprocess.run('python3 -m playwright install --with-deps chromium >/dev/null 2>&1',shell=True)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':412,'height':1000},device_scale_factor=2); e=[]; g.on('pageerror',lambda x:e.append(str(x))); g.goto('https://alpenexperte.de/wetter-webcams.html'); g.wait_for_timeout(5000); g.evaluate("document.querySelector('#niederschlag').scrollIntoView()"); g.screenshot(path='daten/l1.png'); print('LIVE',g.inner_text('.nk-zeit'),'|',g.inner_text('.nk-alm'))
    g.click('.nk-wahl button[data-art=r]'); g.wait_for_timeout(5000); g.screenshot(path='daten/l2.png'); print('LIVE',g.inner_text('.nk-zeit'),'|',g.inner_text('.nk-alm'),e)
