from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); pg=b.new_page(viewport={'width':412,'height':900}); pg.goto('https://alpenexperte.de/wetter-webcams.html?x=77'); pg.wait_for_timeout(9000); print('LIVE',pg.evaluate("document.getElementById('sw-box')?.textContent")); b.close()
