import time,base64
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':400,'height':860},timezone_id='Europe/Berlin',locale='de-DE'); f={}
    g.on('response',lambda r:f.__setitem__(r.status,f.get(r.status,0)+1) if 'eumetsat' in r.url else None)
    g.goto('https://alpenexperte.de/content/satellit/index.html'); g.wait_for_timeout(6000); print('LIVE Start',g.inner_text('#sat-uhr'))
    for eb in (2,0,1):
        g.evaluate(f"document.querySelectorAll('.sat-eb')[{eb}].click()"); g.wait_for_timeout(4000); g.evaluate("document.getElementById('sat-play').click()"); t=time.time(); z=[]
        while time.time()-t<150:
            u=g.inner_text('#sat-uhr')
            if not z or z[-1][0]!=u: z.append((u,round(time.time()-t,1)))
            if 'abspielen' in g.inner_text('#sat-play'): break
            g.wait_for_timeout(100)
        print('LIVE',eb,round(time.time()-t),'s',len(z),z)
    print('LIVE Status',f)
    g.locator('#sat-karte').screenshot(path='k.jpg',type='jpeg',quality=60); b=base64.b64encode(open('k.jpg','rb').read()).decode()
    for i in range(0,len(b),3000): print('BILD'+b[i:i+3000])
