import requests
B='https://alpenexperte.de/'; H={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'}
for u,w in {'content/sternenhimmel/index.html':'sternatlas.js?v=20261228a','js/sternatlas.js?v=20261228a':'Frei schauen','js/flug3d.js?v=20261228c':'var ae = Math.min','gravel.html':'flug3d.js?v=20261228c','content/winter/rodeln-familie.html':'flug3d.js?v=20261228c','content/wandern/index.html':'flug3d.js?v=20261228c','content/mtb/index.html':'flug3d.js?v=20261228c'}.items():
    r=requests.get(B+u,headers=H,timeout=40); r.encoding='utf-8'; print('LIVE','OK' if w in r.text else 'FEHLER',r.status_code,u)
import subprocess,sys,os
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
JS=''
os.makedirs('daten',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':360,'height':740},has_touch=True,is_mobile=True,device_scale_factor=1); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:150]))
    if JS: g.route('**/js/flug3d.js*',lambda r:r.fulfill(body=JS,content_type='application/javascript; charset=utf-8'))
    g.goto('https://alpenexperte.de/gravel.html',timeout=60000); g.wait_for_timeout(2500)
    g.evaluate("[...document.querySelectorAll('button')].filter(b=>/3D-Flug/.test(b.textContent))[0].click()"); g.wait_for_timeout(500)
    g.evaluate("[...document.querySelectorAll('.flug3d button')].filter(b=>/laden/.test(b.textContent)).pop().click()"); g.wait_for_selector('.maplibregl-ctrl-fullscreen',timeout=30000); g.wait_for_timeout(12000)
    g.evaluate("document.querySelector('.maplibregl-ctrl-fullscreen').scrollIntoView({block:'center'})"); g.locator('.maplibregl-ctrl-fullscreen').click(); g.wait_for_timeout(3000)
    st=lambda:g.evaluate("[document.querySelector('.f3-play').textContent,document.querySelector('.f3-wert').textContent,document.querySelector('.maplibregl-ctrl-compass .maplibregl-ctrl-icon').style.transform].join(' | ')")
    s=c.new_cdp_session(g)
    def wisch(P):
        s.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':P[0]})
        for q in P[1:]: s.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':q}); g.wait_for_timeout(20)
        s.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    g.evaluate("document.querySelector('.f3-play').click()"); g.wait_for_timeout(9000); print('LIVE Flug',st())
    wisch([[{'x':80+i*40,'y':300,'id':0}] for i in range(6)]); print('LIVE nach Drehen',st()); g.wait_for_timeout(2500); print('LIVE 2,5 s später',st())
    wisch([[{'x':180-20-i*16,'y':350,'id':0},{'x':180+20+i*16,'y':350,'id':1}] for i in range(5)]); g.wait_for_timeout(800); print('LIVE nach Zoomen',st())
    g.evaluate("document.querySelector('.maplibregl-ctrl-compass').click()"); g.wait_for_timeout(800); print('LIVE Kompass',st())
    g.evaluate("document.querySelector('.f3-play').click()"); g.wait_for_timeout(300); a=st(); g.wait_for_timeout(6000); print('LIVE Pause',a,'=>',st()); g.screenshot(path='daten/v1.png',timeout=90000)
    wisch([[{'x':80+i*20,'y':300,'id':0}] for i in range(8)]); g.evaluate("document.querySelector('.f3-play').click()"); g.wait_for_timeout(3000); print('LIVE Weiter',st()); g.screenshot(path='daten/v2.png',timeout=90000)
    print('LIVE Fehler',E)
