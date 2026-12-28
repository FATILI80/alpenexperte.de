import subprocess,sys,os
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
os.makedirs('daten',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':360,'height':740},has_touch=True,is_mobile=True,color_scheme='dark',locale='de-DE',timezone_id='Europe/Berlin'); 
    c.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='html{font-size:150%!important}';document.head.appendChild(s)})")
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:300]))
    g.goto('https://alpenexperte.de/content/heute/index.html',timeout=60000); g.wait_for_timeout(3000)
    for t in ['Sommer','Winter','Mit Kindern','Sportlich','bis 2 Std.','ganzer Tag','Ja','Nein']:
        x=g.locator('#hw button',has_text=t).first
        try: x.tap(timeout=5000); g.wait_for_timeout(300); r=x.get_attribute('aria-pressed'); col=x.evaluate("b=>getComputedStyle(b).backgroundColor+' '+getComputedStyle(b).color")
        except Exception as e: r='TAP FEHLER '+str(e)[:300]; col=''
        print('LIVE',t,r,col)
    g.screenshot(path='daten/h1.png')
    try: g.locator('#hw-go').tap(timeout=5000); g.wait_for_timeout(6000); print('LIVE Ergebnis',g.evaluate("[document.querySelector('#hw-out').innerText.slice(0,900),scrollY,document.querySelector('#hw-out').getBoundingClientRect().top].join(' | ')"))
    except Exception as e: print('LIVE GO FEHLER',str(e)[:400])
    g.screenshot(path='daten/h2.png'); g.evaluate("scrollTo(0,0)"); g.wait_for_timeout(800); g.screenshot(path='daten/h3.png'); print('LIVE Fehler',E)
