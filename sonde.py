import subprocess,sys,re,json,time
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
import requests
from playwright.sync_api import sync_playwright
U=re.findall('<loc>(.*?)</loc>',requests.get('https://alpenexperte.de/sitemap.xml').text)
JS="""async()=>{for(const d of document.querySelectorAll('details'))d.open=true;for(let y=0;y<document.body.scrollHeight;y+=1500){scrollTo({top:y,behavior:'instant'});await new Promise(r=>setTimeout(r,60))}await new Promise(r=>setTimeout(r,1500));
const I=[...document.images].filter(i=>i.offsetParent&&i.complete&&!i.naturalWidth).map(i=>(i.currentSrc||i.src).slice(0,110));
const T=document.body.innerText;const F=(T.match(/.{0,50}(nicht erreichbar|nicht verfügbar|nicht laden|konnte nicht|Fehler beim|undefined|NaN|Wird geladen|wird geladen|Lädt).{0,60}/g)||[]).slice(0,6);
const W=document.documentElement.scrollWidth;return {I:[...new Set(I)].slice(0,5),F,W}}"""
from concurrent.futures import ThreadPoolExecutor
def teil(L):
    A=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader']); c=b.new_context(viewport={'width':360,'height':740},has_touch=True,is_mobile=True,locale='de-DE',timezone_id='Europe/Berlin',color_scheme='dark')
        for u in L:
            g=c.new_page(); E=[]; H=[]; g.on('pageerror',lambda e:E.append(str(e)[:140])); g.on('response',lambda r:H.append(f'{r.status} {r.url[:110]}') if r.status>=400 else None); g.on('dialog',lambda d:d.dismiss())
            try:
                g.goto(u,timeout=60000,wait_until='load'); g.wait_for_timeout(1800); r=g.evaluate(JS); o=[]
                if E: o.append('JS '+str(sorted(set(E))[:3]))
                if H: o.append('HTTP '+str(sorted(set(H))[:4]))
                if r['I']: o.append('BILD '+str(r['I']))
                if r['F']: o.append('TEXT '+str(r['F']))
                if r['W']>364: o.append(f"BREITE {r['W']}")
                if o: A.append('LIVE '+u[23:]+' | '+' | '.join(o))
            except Exception as e: A.append('LIVE ABBRUCH '+u+str(e)[:150])
            g.close()
    return A
with ThreadPoolExecutor(3) as e:
    for A in e.map(teil,[U[i::3] for i in range(3)]): print('\n'.join(A))
print('LIVE Seiten',len(U))
