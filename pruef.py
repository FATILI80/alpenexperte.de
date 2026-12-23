import glob,json,urllib.request,re,collections
from playwright.sync_api import sync_playwright
B='https://alpenexperte.de'
S=urllib.request.urlopen(urllib.request.Request(B+'/sitemap.xml',headers={'User-Agent':'alpenexperte.de Pruefung'})).read().decode()
U=[u.replace(B,'') or '/' for u in re.findall(r'<loc>([^<]+)</loc>',S) if '.xml' not in u]; print('LIVE Seiten',len(U))
A=['/api/wetter?latitude=47.6701&longitude=11.854&current=temperature_2m','/api/jetzt','/api/tle','/api/tle?gruppe=hell','/api/tle?gruppe=neu','/api/messlog','/api/brecherspitz','/api/firstalm','/api/dwd','/api/lawine','/api/rodelstatus','/api/seetemp','/api/beobachtung','/api/wetter?spanne=1']+['/api/messlog?reihe='+x for x in 'messlog modelllog spanne dwdlog inversion schneewasser sonne staub schneegrenze seetemp seeeis'.split()]
F=collections.defaultdict(list)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':400,'height':860},timezone_id='Europe/Berlin',locale='de-DE'); g=c.new_page(); akt=['']
    for a in A:
        r=c.request.get(B+a); t=r.text(); print('LIVE API',a,r.status,len(t),t[:260].replace('\n',' '))
    g.on('pageerror',lambda e:F['JS-Fehler: '+str(e)[:140]].append(akt[0]))
    g.on('response',lambda r:F[f'{r.status} {r.url[:130]}'].append(akt[0]) if r.status>=400 else None)
    g.on('requestfailed',lambda r:F[f'abgebrochen {r.url[:110]} {r.failure}'].append(akt[0]) if 'ERR_ABORTED' not in str(r.failure) else None)
    g.on('request',lambda r:F['OPEN-METEO'].append(akt[0]) if 'open-meteo' in r.url else None)
    for u in U:
        akt[0]=u
        try:
            g.goto(B+u,wait_until='load',timeout=45000); g.wait_for_timeout(700)
            if g.evaluate("document.documentElement.scrollWidth>innerWidth+2"): F['zu breit'].append(u)
            for x in g.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.currentSrc).map(i=>i.currentSrc)"): F['Bild kaputt '+x[:110]].append(u)
        except Exception as e: F['Laden: '+str(e)[:100]].append(u)
    g.set_viewport_size({'width':1280,'height':900})
    for u in ['/','/wetter-webcams.html','/content/winter/index.html','/content/sternenhimmel/index.html','/gravel.html','/content/limnologie/index.html','/content/winter/schneekarte.html','/content/satellit/index.html']:
        akt[0]=u+' (Desktop)'; g.goto(B+u); g.wait_for_timeout(1500)
        if g.evaluate('document.documentElement.scrollWidth>innerWidth+2'): F['zu breit'].append(akt[0])
    g.set_viewport_size({'width':400,'height':860})
    def t(u,s,js=None,w=2500,n=450):
        akt[0]=u; g.goto(B+u,wait_until='load')
        if js: g.evaluate(js)
        g.wait_for_timeout(w)
        try: print('LIVE TEXT',u,s,'→',(g.text_content(s,timeout=3000) or '')[:n].replace('\n',' | '))
        except Exception as e: print('LIVE TEXT',u,s,'FEHLT')
    t('/wetter-webcams.html','#jetzt-box'); t('/wetter-webcams.html','#spanne-box',n=700); t('/content/winter/schneekarte.html','#sg-letzte'); t('/wetter-webcams.html','#wx'); t('/wetter-webcams.html','#ns-sum'); t('/wetter-webcams.html','#ms-out')
    for s in ['#wh-status','#wh-ampel','#wh-drei','#fo-out','#wh-mess']: t('/content/winter/index.html',s,n=330)
    t('/content/winter/schneekarte.html','#schneegrenze ~ div'); t('/gravel.html','#am-ergebnis',"document.getElementById('am-pruefen').click()"); t('/content/mtb/index.html','#am-ergebnis',"document.getElementById('am-pruefen').click()")
    t('/content/sternenhimmel/index.html','#sat-o',"document.getElementById('sat-knopf').click()",4000,1500); t('/content/sternenhimmel/index.html','#hn-drei')
    t('/content/heute/index.html','.hw-wx',"document.getElementById('hw-wetter').checked=true;document.getElementById('hw-go').click()"); t('/content/winter/firstalm-rodelbahn.html','#rw-wetter',"document.getElementById('rw-laden').click()"); t('/content/klettern/index.html','#gc-out',"document.querySelector('#gc-out').parentElement.querySelector('button').click()")
    akt[0]='/content/werkzeuge/index.html'; g.goto(B+akt[0]); g.wait_for_timeout(800)
    n=g.evaluate("document.querySelectorAll('.wz-b').length"); g.evaluate("document.querySelectorAll('.wz-b').forEach(b=>b.click())"); g.wait_for_timeout(15000); print('LIVE Werkzeuge',n,'Nochmal:',g.evaluate("[...document.querySelectorAll('.wz-b')].filter(b=>b.offsetParent&&/Nochmal|lädt/.test(b.textContent)).map(b=>b.outerHTML.slice(0,120))"),'nicht geladen:',g.evaluate("[...document.querySelectorAll('p')].filter(p=>/konnten gerade nicht geladen/.test(p.textContent)).map(p=>p.closest('[id]')?.id)"))
for k,v in sorted(F.items(),key=lambda x:-len(x[1])): print('LIVE BEFUND',len(v),k,sorted(set(v))[:4])
print('LIVE FERTIG', len(U), 'Seiten, Befunde', len(F))
