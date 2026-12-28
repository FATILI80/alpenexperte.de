import subprocess,sys,os
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
os.makedirs('daten',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for k,(u,wahl) in enumerate([('gravel.html','F19'),('content/mtb/index.html',''),('content/wandern/index.html',''),('content/nordic-walking/index.html',''),('content/klettern/index.html',''),('content/winter/rodeln-familie.html',''),('content/gravel/touren/f01.html','seite'),('content/wandern/touren/r25.html','seite'),('content/winter/firstalm-rodelbahn.html','seite')]):
        g=b.new_page(viewport={'width':360,'height':700}); E=[]; F=[]; g.on('pageerror',lambda e:E.append(str(e)[:100])); g.on('requestfailed',lambda r:F.append(r.url[:80])); g.on('response',lambda r:F.append(f'{r.status} {r.url[:80]}') if r.status>=400 else None); T=[]; g.on('response',lambda r:T.append(r.status) if 'mapterhorn' in r.url else None)
        try:
            g.goto('https://alpenexperte.de/'+u,timeout=60000); g.wait_for_timeout(2500)
            n=g.evaluate("[...document.querySelectorAll('button')].filter(b=>/3D/.test(b.textContent)&&b.checkVisibility()).length")
            g.evaluate("""w=>{const B=[...document.querySelectorAll('button')].filter(b=>/3D/.test(b.textContent));let b=B[0];if(w==='F19')b=document.querySelector('#tour-F19 button');b.click()}""",wahl)
            if wahl!='seite': g.wait_for_timeout(500); g.evaluate("[...document.querySelectorAll('.flug3d button')].filter(b=>/laden/.test(b.textContent)).pop().click()")
            g.wait_for_selector('.f3-play',timeout=20000); g.wait_for_timeout(15000)
            a=g.evaluate("document.querySelector('.f3-wert').textContent+' / '+document.querySelector('.f3-eck').textContent"); g.evaluate("document.querySelector('.f3-play').click()"); g.wait_for_timeout(9000)
            z=g.evaluate("document.querySelector('.f3-wert').textContent"); c=g.evaluate("!!document.querySelector('.maplibregl-canvas')")
            print('LIVE',u,'Knöpfe sichtbar',n,'| Karte',c,'| Gelände',len(T),'Kacheln',set(T),'|',a,'=> nach Start:',z,'| Fehler',E[:2],[f for f in F if 'mapterhorn' in f or 'vendor' in f or 'geojson' in f][:3])
            if k in(0,1): g.screenshot(path=f'daten/b{k}.png',timeout=60000)
        except Exception as e: print('LIVE FEHLER',u,str(e)[:200],E)
        g.close()
