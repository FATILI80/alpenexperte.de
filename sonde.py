from playwright.sync_api import sync_playwright as P
import requests,re
U=re.findall(r'<loc>(https://alpenexperte.de/[^<]*)',requests.get('https://alpenexperte.de/sitemap.xml').text); U=[u for u in U if '/touren/' not in u]+[u for u in U if '/touren/' in u][::9]
with P() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':800}).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100])); g.on('response',lambda r: er.append(f'{r.status} {r.url[:110]}') if r.status>=400 else None)
    g.goto('https://alpenexperte.de/content/winter/index.html')
    for y in range(20): g.mouse.wheel(0,1500); g.wait_for_timeout(200)
    g.wait_for_timeout(4000); print('LIVE Föhn',g.inner_text('#fo-out')[:200])
    n=0
    for u in U:
        er.clear()
        try:
            g.goto(u,timeout=30000); g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
            for y in range(12): g.mouse.wheel(0,2500); g.wait_for_timeout(90)
            g.wait_for_timeout(2500); n+=1; m=g.evaluate("[...document.querySelectorAll('main *')].filter(e=>e.offsetParent&&e.children.length<3&&/(nicht|Keine Daten).{0,20}(erreichbar|abrufbar|geladen)|gerade kein|Wird geladen/i.test(e.textContent)&&e.textContent.length<200).map(e=>(e.id||e.closest('[id]')?.id||'')+': '+e.textContent.trim().slice(0,110))")
            if m or er: print('LIVE',u[24:],m[:3],er[:3])
        except Exception as e: print('LIVE',u,str(e)[:90])
    print('LIVE Seiten',n); b.close()
