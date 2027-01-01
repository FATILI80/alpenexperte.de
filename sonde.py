from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':360,'height':780},timezone_id='Europe/Berlin',service_workers='block'); pg=c.new_page(); pg.on('pageerror',lambda e:print('LIVE FEHLER',e))
    pg.goto('https://alpenexperte.de/'); pg.wait_for_timeout(3000); print('LIVE',pg.evaluate("document.querySelector('.zahl').innerText.replace(/\\n+/g,' | ')"))
    pg.click('.ruf'); pg.wait_for_timeout(2500); print('LIVE',pg.url,pg.evaluate("[...document.querySelectorAll('a[href^=\"tel:\"]')].slice(0,3).map(a=>a.innerText+' '+Math.round(a.getBoundingClientRect().top))"))
