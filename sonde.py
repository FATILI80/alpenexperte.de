from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); pg=b.new_page(viewport={'width':412,'height':900},locale='de-DE',timezone_id='Europe/Berlin'); pg.goto('https://alpenexperte.de/?x=5'); pg.wait_for_timeout(9000)
    print('LIVE '+pg.evaluate("document.querySelector('.lage').outerHTML").replace('\n',' ')); b.close()
