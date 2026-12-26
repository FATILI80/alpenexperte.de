from playwright.sync_api import sync_playwright as P
import requests,re,json,csv,io,collections,datetime
B='https://alpenexperte.de'
with P() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':800}).new_page(); R=[]; g.on('response',lambda r: R.append((r.status,r.url[:230])) if '/api/' in r.url or 'open-meteo' in r.url else None); g.on('requestfailed',lambda r:R.append(('FAIL',r.url[:200],r.failure))); C=[]; g.on('console',lambda m:C.append(m.text[:200]) if m.type in('error','warning') else None)
    for u in ['/content/winter/index.html','/content/winter/index.html','/content/sternenhimmel/index.html','/content/status/index.html']:
        R.clear();C.clear(); g.goto(B+u); 
        for y in range(0,20): g.mouse.wheel(0,1500); g.wait_for_timeout(300)
        g.wait_for_timeout(6000); print('LIVE ##',u); 
        for x in R: print('LIVE  ',x)
        print('LIVE  C',C[:6]); print('LIVE  X',g.evaluate("[...document.querySelectorAll('main *')].filter(e=>e.children.length<3&&/nicht erreichbar|Wird geladen/.test(e.textContent)).map(e=>e.tagName+'#'+(e.id||e.closest('[id]')?.id)+' sichtbar:'+!!e.offsetParent+' '+e.textContent.trim().slice(0,90))"))
    b.close()
