from playwright.sync_api import sync_playwright
B='https://alpenexperte.de'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':412,'height':900}); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:150]))
    bad=[]; g.on('response',lambda r: bad.append((r.status,r.url[:120])) if r.status>=400 else None)
    r=g.goto(B+'/content/wandern/touren/w35.html'); g.wait_for_timeout(5000)
    print('LIVE w35',r.status,g.inner_text('#tr2-out').replace('\n',' '),'|',g.inner_text('#tl-box')[:60].replace('\n',' '))
    g.locator('#tourkarte').scroll_into_view_if_needed(); g.wait_for_timeout(3000)
    print('LIVE Kacheln',g.locator('#tourkarte img.leaflet-tile-loaded').count(),'Linie',g.locator('#tourkarte path').count())
    k=g.locator('.flug3d button').first; k.scroll_into_view_if_needed(); k.click(); g.wait_for_timeout(25000)
    print('LIVE 3D canvas',g.locator('canvas').count(),'Text:',g.evaluate("(document.querySelector('.flug3d').innerText||'').slice(0,300)").replace('\n',' '))
    f=g.get_by_text('abfliegen').locator('visible=true'); print('LIVE Flugknopf',f.count())
    r=g.request.get(B+'/content/wandern/gpx/W35.gpx'); print('LIVE gpx',r.status,len(r.body()))
    for u in ('/content/wandern/touren/w30.html','/content/wandern/index.html','/content/heute/index.html','/','/neuigkeiten.html'):
        r=g.goto(B+u); g.wait_for_timeout(2500); print('LIVE',u,r.status,'w35-Links',g.locator('a[href*="w35.html"]').count(), g.inner_text('#tr2-out')[:60] if 'w30' in u else '')
    print('LIVE Fehler',er,bad[:8]); b.close()
