import subprocess,sys,os,json
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
import requests,re
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True); B='https://alpenexperte.de'
for u in ('/content/tegernsee/index.html','/content/schliersee/index.html','/bildnachweis.html','/neuigkeiten.html','/js/seetag.js','/images/satellit-tegernsee-2026-01-30.webp','/images/satellit-schliersee-2026-01-30.webp','/images/tegernsee-berge.webp','/images/schliersee-berge.webp','/tegernsee','/schliersee','/sitemap.xml'):
    r=requests.get(B+u,headers=H,timeout=40); print('LIVE',r.status_code,u,len(r.content),r.url[len(B):] if r.url!=B+u else '')
with sync_playwright() as p:
    b=p.chromium.launch()
    for see in ('tegernsee','schliersee'):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Berlin',locale='de-DE',is_mobile=True,has_touch=True); g=c.new_page(); E=[]
        g.on('pageerror',lambda e:E.append('JS '+str(e)[:200])); g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        g.goto(f'{B}/content/{see}/index.html',wait_until='load'); g.wait_for_timeout(5000)
        print('LIVE',see,'Fehler:',E,'Breite',g.evaluate('document.documentElement.scrollWidth'))
        for z in g.evaluate("[...document.querySelectorAll('.sh>div')].map(d=>d.innerText.replace(/\\n+/g,' / '))"): print('LIVE  ',z)
        print('LIVE   ZEIT',g.inner_text('#st-satz'),'|',g.evaluate("[...document.querySelectorAll('#st li')].map(l=>l.querySelector('b').textContent).join(' | ')"))
        print('LIVE   SONNE',g.inner_text('#so-satz'),g.evaluate("document.querySelectorAll('.so-r').length"))
        for k in g.query_selector_all('#ka-k button'): k.tap(); g.wait_for_timeout(80); print('LIVE   Karte',k.inner_text(),g.evaluate("[...document.querySelectorAll('.ka-m')].filter(m=>!m.hasAttribute('hidden')).length"))
        g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(2500); print('LIVE   Bilder kaputt:',g.evaluate("[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)")); print('LIVE   Punkt in Kurve sichtbar:',g.evaluate("!document.getElementById('wa-p').hasAttribute('hidden')"),'Tag',g.input_value('#so-t'))
        g.evaluate("scrollTo(0,0)"); g.wait_for_timeout(400); g.screenshot(path=f'daten/{see}.png'); g.evaluate("document.querySelector('#jetzt').scrollIntoView()"); g.wait_for_timeout(400); g.screenshot(path=f'daten/{see}_2.png'); c.close()
    b.close()
