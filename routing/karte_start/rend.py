import sys,json
from playwright.sync_api import sync_playwright
aus,w,h,q=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':w,'height':h}); pg.on('console',lambda m:print(m.type,m.text[:200]) if m.type=='error' else 0); pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    pg.goto('http://localhost:8790/szene.html?'+q); pg.wait_for_function('window.fertig',timeout=560000)
    import base64; d=pg.evaluate("document.querySelector('canvas').toDataURL('image/png')"); open(aus+'.png','wb').write(base64.b64decode(d.split(',')[1]))
    e=pg.evaluate('window.erg'); json.dump(e,open(aus+'.json','w')); print(aus,pg.evaluate('window.baeume'),e['sattel'],e['alm'],e['see'],[g for g in e['gipfel'] if 0<g[2]<1 and 0<g[3]<1 and g[5]]); b.close()
