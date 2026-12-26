import requests,zipfile,io
B='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/precipitation/'
for f in ['now/10minutenwerte_nieder_04617_now.zip','recent/10minutenwerte_nieder_04617_akt.zip']:
    r=requests.get(B+f); print('LIVE',f,r.status_code,r.headers.get('last-modified')); 
    if r.ok:
        z=zipfile.ZipFile(io.BytesIO(r.content)); n=[x for x in z.namelist() if x.startswith('produkt')][0]; L=z.read(n).decode('latin1').strip().split('\n'); print('LIVE',L[0]); print('LIVE',L[1]); print('LIVE',L[-1]); g=[x for x in L[1:] if not x.split(';')[4].strip().startswith('-999')]; print('LIVE gueltig',len(g),'von',len(L)-1,g[-1:] )
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':800}).new_page()
    g.route('**/js/winter-wetter2.js*',lambda r:(lambda f:r.fulfill(response=f,body=f.text().replace(".catch(function () { $('fo-out')",".catch(function (e) { console.log('FOE '+e.stack); $('fo-out')")))(r.fetch())); g.on('console',lambda m:print('LIVE K',m.text[:500]) if 'FOE' in m.text else None)
    g.goto('https://alpenexperte.de/content/winter/index.html'); 
    for y in range(20): g.mouse.wheel(0,1500); g.wait_for_timeout(200)
    g.wait_for_timeout(5000); b.close()
