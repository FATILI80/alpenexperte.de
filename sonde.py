from playwright.sync_api import sync_playwright as P
import requests,re
B='https://alpenexperte.de'
with P() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':800}).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100])); g.on('response',lambda r: er.append(f'{r.status} {r.url[:110]}') if r.status>=400 else None)
    g.goto(B+'/'); g.wait_for_timeout(3000); print('LIVE Start',g.evaluate("[...document.querySelectorAll('.sprachzeile a')].map(a=>a.textContent)"),re.sub(r'\s+',' ',g.inner_text('.lage'))[:300],er)
    M=g.evaluate("[...new Set([...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>h.startsWith(location.origin)).map(h=>h.split('#')[0]))]"); print('LIVE Links Start+Menü',len(M),[u for u in M if requests.get(u).status_code!=200])
    for u in ['/huetten.html','/content/en/index.html','/content/winter/index.html#rechner','/content/warnung/index.html']:
        er.clear(); g.goto(B+u); g.wait_for_timeout(3500); print('LIVE',u,g.evaluate("[document.querySelectorAll('.sprachzeile a').length,location.hash&&Math.round(document.getElementById(location.hash.slice(1)).getBoundingClientRect().top)]"),er)
    print('LIVE LCP',g.evaluate("1"))
    for l,u in [('en','/'),('tr','/huetten.html')]:
        er.clear(); g.goto(f'https://alpenexperte-de.translate.goog{u}?_x_tr_sl=de&_x_tr_tl={l}&_x_tr_hl={l}&_x_tr_pto=wapp',timeout=60000); g.wait_for_timeout(8000); g.mouse.wheel(0,600); g.wait_for_timeout(3000); print('LIVE Übersetzt',l,g.evaluate("[document.querySelector('h1').innerText,[...document.querySelectorAll('.sprachzeile a')].map(a=>a.textContent+' '+a.href),document.documentElement.className]"),er[:4])
    b.close()
