from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch()
    for w in (360,1200):
        g=b.new_context(viewport={'width':w,'height':800}).new_page(); er=[]; g.on('response',lambda r: er.append(f'{r.status} {r.url[:90]}') if r.status>=400 else None); g.goto('https://alpenexperte.de/'); g.wait_for_timeout(3000); print('LIVE',w,g.evaluate("[document.documentElement.dataset.modus,document.querySelector('.kopf picture[data-m=winter] img').currentSrc,document.querySelector('.kopf picture[data-m=winter] img').naturalWidth]"),er)
    b.close()
