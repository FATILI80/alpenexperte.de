import subprocess,sys
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
B='https://alpenexperte.de/'
def t(name,f):
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:120]))
    try: print('LIVE',name,'|',f(g),'|',E)
    except Exception as e: print('LIVE FEHLER',name,str(e)[:250],E)
    g.close()
def karten(u):
    def f(g):
        g.goto(B+u,timeout=60000); g.wait_for_timeout(1500); g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        n=g.evaluate("document.querySelectorAll('.mini-karte').length"); 
        for i in range(n): g.evaluate("i=>document.querySelectorAll('.mini-karte')[i].scrollIntoView({behavior:'instant',block:'center'})",i); g.wait_for_timeout(130)
        g.wait_for_timeout(2500); return f"Karten {n}, geladen {g.evaluate('document.querySelectorAll(`.mini-karte.leaflet-container,.mini-karte .leaflet-container`).length')}, mit Strecke {g.evaluate('[...document.querySelectorAll(`.mini-karte`)].filter(k=>k.querySelector(`path,canvas`)).length')}, 3D {g.evaluate('[...document.querySelectorAll(`button`)].filter(b=>/3D/.test(b.textContent)).length')}"
    return f
def werk(g):
    g.goto(B+'content/werkzeuge/index.html',timeout=60000); g.wait_for_timeout(2000); R=[]
    n=g.evaluate("document.querySelectorAll('main button').length")
    for i in range(n):
        x=g.evaluate("i=>{const b=document.querySelectorAll('main button')[i];if(!b||b.closest('dialog')||/wl-q/.test(b.className)||!b.offsetParent||!/laden|prüfen|zeigen|berechnen|Messwert|aktualis/i.test(b.textContent))return null;const k=b.closest('[id^=wz]')||b.parentElement;window.K=k;const v=k.innerText;b.click();window.V=v;return b.textContent.trim().slice(0,30)+' @'+k.id}",i)
        if not x: continue
        g.wait_for_timeout(3500); r=g.evaluate("[K.innerText!==V,(K.innerText.match(/.{0,30}(nicht erreichbar|nicht laden|nicht verfügbar|Fehler|undefined|NaN).{0,40}/)||[''])[0]]"); R.append((x,'reagiert' if r[0] else 'KEINE ÄNDERUNG',r[1]))
    return f"{len(R)} Knöpfe, auffällig: {[r for r in R if r[2] or r[1]!='reagiert']}"
def start(g):
    g.goto(B,timeout=60000); g.wait_for_timeout(5000); a=g.evaluate("document.body.innerText.slice(0,900).replace(/\\n+/g,' / ')")
    k=g.evaluate("[...document.querySelectorAll('button')].map(b=>b.textContent.trim()+(b.offsetParent?'':' (zu)'))"); return a+' ## '+str(k)
def klima(g):
    g.goto(B+'content/klima/region.html',timeout=60000); g.wait_for_timeout(2500); o=[]; b=g.locator('#blick-feld .db-c button')
    for i in range(b.count()): b.nth(i).click(); g.wait_for_timeout(1200); o.append(b.nth(i).inner_text()+':'+str(g.evaluate("document.querySelectorAll('#blick-feld .kd svg').length")))
    return o
def sterne(g):
    g.goto(B+'content/sternenhimmel/index.html',timeout=60000); g.wait_for_timeout(3000); return g.evaluate("[document.querySelectorAll('#lern-knoepfe button').length,!!document.querySelector('#lern-handy'),document.querySelectorAll('main canvas,main svg').length]")
def suche(g):
    g.goto(B+'suche.html?q=rodeln',timeout=60000); g.wait_for_timeout(1500); g.fill('#q','rodeln'); g.wait_for_timeout(700); return g.inner_text('#anz')
def sprache(g):
    r=g.goto(B+'content/en/index.html',timeout=60000); return r.status
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader']); c=b.new_context(viewport={'width':360,'height':740},has_touch=True,is_mobile=True,locale='de-DE',timezone_id='Europe/Berlin')
    t('Startseite',start)
    for u in('gravel.html','content/mtb/index.html','content/wandern/index.html','content/klettern/index.html','content/nordic-walking/index.html'): t(u,karten(u))
    t('Werkzeuge',werk); t('Klima',klima); t('Sterne',sterne); t('Suche',suche); t('Englisch',sprache)
