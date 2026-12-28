import subprocess,sys,os
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':360,'height':740},has_touch=True,is_mobile=True); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:200])); g.on('response',lambda r:E.append(f'{r.status} {r.url[:90]}') if r.status>=400 else None)
    g.goto('https://alpenexperte.de/',timeout=60000); g.wait_for_timeout(2500)
    print('LIVE Links',g.evaluate("[...document.querySelectorAll('a')].filter(a=>/machen wir heute/i.test(a.textContent)).map(a=>a.getAttribute('href'))"),E)
