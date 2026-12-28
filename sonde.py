import subprocess,sys,os
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
os.makedirs('daten',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':360,'height':740},has_touch=True,is_mobile=True,color_scheme='dark',locale='de-DE',timezone_id='Europe/Berlin'); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:300])); g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None); g.on('response',lambda r:E.append(f'{r.status} {r.url[:90]}') if r.status>=400 else None)
    g.goto('https://alpenexperte.de/content/heute/index.html',timeout=60000); g.wait_for_timeout(6000); g.screenshot(path='daten/h0.png',full_page=True)
    print('LIVE Fehler',E)
    B=g.locator('main button, article button, body button'); n=B.count(); print('LIVE Knöpfe',n)
    for i in range(n):
        x=B.nth(i)
        if not x.is_visible(): continue
        t=x.inner_text().replace('\n',' ')[:40]
        d=x.evaluate("b=>{b.scrollIntoView({block:'center'});const r=b.getBoundingClientRect(),e=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return [b.disabled,b===e||b.contains(e)?'frei':'verdeckt von '+(e&&e.outerHTML.slice(0,120)),b.getAttribute('aria-pressed'),getComputedStyle(b).backgroundColor,getComputedStyle(b).pointerEvents].join(' ; ')}")
        print('LIVE',i,t,'|',d)
