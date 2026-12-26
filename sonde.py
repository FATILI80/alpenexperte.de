import requests,re,json
from playwright.sync_api import sync_playwright as P
B='https://alpenexperte.de/'
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':360,'height':780}); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100])); g.on('response',lambda r: er.append(f'{r.status} {r.url}') if r.status>=400 else None)
    g.goto(B+'content/vorschau/heute.html'); g.wait_for_timeout(6000)
    print('LIVE',g.evaluate("[...document.querySelectorAll('.lage a:not([hidden]) span')].map(e=>e.innerText.replace(/\\n/g,' | '))"),g.evaluate('document.documentElement.scrollWidth'),er)
    g.click('#menue-auf'); print('LIVE Menü offen',g.evaluate("document.getElementById('menue').open"))
    L=sorted(set(g.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href.split('#')[0])")));
    for u in L:
        s=requests.get(u,timeout=30).status_code
        if s!=200: print('LIVE Link',s,u)
    print('LIVE Links',len(L))
    g.goto(B); g.wait_for_timeout(4000); print('LIVE Start',g.evaluate("document.getElementById('bl-bus').innerText"),er)
    b.close()
r=requests.get(B+'api/wetter?latitude=47.6701,47.6514&longitude=11.854,11.9314&elevation=1375,1884&hourly=temperature_2m,cloud_cover_low,cloud_cover&forecast_days=3&timezone=Europe%2FBerlin').json()
a,c=r[0]['hourly'],r[1]['hourly']
for i in range(9,len(a['time']),3): print('LIVE',a['time'][i],'Alm',a['temperature_2m'][i],'Rotwand',c['temperature_2m'][i],'tief',a['cloud_cover_low'][i],'ges',a['cloud_cover'][i])
for la,lo,h in ((47.72,11.86,780),(47.66,11.885,1090)):
    q=requests.get(B+f'api/wetter?latitude={la}&longitude={lo}&elevation={h}&hourly=temperature_2m&forecast_days=3&timezone=Europe%2FBerlin'); print('LIVE Tal',la,q.status_code,(q.json().get('hourly',{}).get('temperature_2m') or [q.text[:100]])[9::3])
