import urllib.request,json,os,sys
os.makedirs('daten',exist_ok=True)
def hol(u): 
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte Pruefung'}),timeout=60); return r.status,r.headers.get('content-type'),r.read()
B='https://alpenexperte.de'
for u in ('/content/daten/index.html','/data/kompendium.json','/content/daten/','/sitemap.xml','/js/navi-index.json?v=2026-12-24','/js/suche-index.json?v=20261224b'):
    try: s,c,b=hol(B+u); print('LIVE',u,s,c,len(b),b'content/daten' in b)
    except Exception as e: print('LIVE',u,repr(e)[:120])
j=json.loads(hol(B+'/data/kompendium.json')[2]); print('LIVE json',list(j)[:14])
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='de-DE',timezone_id='Europe/Berlin'); p=c.new_page(); F=[]; p.on('pageerror',lambda e:F.append(str(e)[:150]))
    p.goto(B+'/content/daten/index.html',wait_until='load'); p.wait_for_timeout(2500)
    if p.locator('#cookieDecline:visible').count(): p.locator('#cookieDecline').click()
    g=p.locator('.kd').nth(5).locator('[data-t]').nth(12); g.scroll_into_view_if_needed(); g.dispatch_event('click'); print('LIVE Gewitter',p.locator('.kd').nth(5).locator('.kd-w').inner_text())
    p.locator('.kf button').nth(1).click(); print('LIVE Filter',[d.evaluate('e=>[e.id,e.querySelector(".kn").textContent]') for d in p.locator('.kk').all()]); print('LIVE Breite',p.evaluate('document.documentElement.scrollWidth'),'Fehler',F)
    p.evaluate("window.scrollTo(0,document.getElementById('sterne').getBoundingClientRect().top+scrollY-130)"); p.wait_for_timeout(600); p.screenshot(path='daten/live1.png')
    p.goto(B+'/index.html',wait_until='load'); p.wait_for_timeout(2000); print('LIVE Start',p.locator('a[href="/content/daten/index.html"]').count(),'Gruss',p.locator('#weihnachtsgruss').count())
    p.locator('#neu').scroll_into_view_if_needed(); p.wait_for_timeout(700); p.screenshot(path='daten/live2.png'); b.close()
# Nachtlicht-Skript: Nachfolger wird gefunden?
sys.path.insert(0,'.'); open('nl.py','wb').write(hol('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/main/scripts/nachtlicht.py')[2]); import nl
nl.NEU_AB=2025
try: print('LIVE nachtlicht',nl.datei(2025),nl.produkt(2024))
except Exception as e: print('LIVE nachtlicht',repr(e)[:200])
