from playwright.sync_api import sync_playwright as P
import requests,re
with P() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':780}).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100])); g.on('response',lambda r: er.append(f'{r.status} {r.url[:90]}') if r.status>=400 else None)
    g.goto('https://alpenexperte.de/'); g.wait_for_timeout(3000); print('LIVE Vorgabe',g.evaluate('document.documentElement.dataset.modus'))
    for m in ('sommer','nacht','winter'):
        g.click(f'button[data-modus={m}]'); g.evaluate("document.querySelector('.raus:not([hidden])').parentElement.lastElementChild.scrollIntoView()"); g.wait_for_timeout(1500)
        print('LIVE',m,g.evaluate("[...document.querySelectorAll('.raus')].filter(n=>n.offsetParent).map(n=>[...n.querySelectorAll('a')].map(a=>a.querySelector('b').textContent+' '+a.pathname+(a.querySelector('img').naturalWidth?'':' BILD FEHLT')))"),er); g.evaluate('scrollTo(0,0)')
    print('LIVE Grat',g.evaluate("getComputedStyle(document.querySelector('.kopf>div[aria-hidden]')).clipPath.length"))
    g.goto('https://alpenexperte.de/huetten.html'); g.wait_for_timeout(2000); print('LIVE Hütten',g.evaluate("[document.documentElement.className,document.querySelector('link[href*=neu.css]').href]"),er)
    b.close()
