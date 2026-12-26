from playwright.sync_api import sync_playwright as P
import requests,re,json
B='https://alpenexperte.de'
for a in ['jetzt','wetter?latitude=47.6701&longitude=11.854&elevation=1375&current=temperature_2m,weather_code,wind_gusts_10m','brecherspitz','lawine','rodelstatus']:
    r=requests.get(B+'/api/'+a,timeout=40); print('LIVE API',a[:14],r.status_code,re.sub(r'\s+',' ',r.text)[:260])
with P() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':800},timezone_id='Europe/Berlin').new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100])); g.on('response',lambda r: er.append(f'{r.status} {r.url[:90]}') if r.status>=400 else None)
    g.goto(B+'/'); g.wait_for_timeout(5000); print('LIVE Start',re.sub(r'\s+',' ',g.inner_text('.lage')),er)
    er.clear(); g.goto(B+'/content/status/index.html'); g.wait_for_timeout(9000); t=re.sub(r'\s+',' ',g.inner_text('main'));
    for i in range(0,min(len(t),6500),650): print('LIVE S',t[i:i+650])
    print('LIVE Fehler',er)
    for u in ['/wetter-webcams.html','/content/winter/index.html','/content/klima/index.html','/content/daten/index.html','/content/satellit/index.html','/content/sternenhimmel/index.html','/content/warnung/index.html']:
        er.clear(); g.goto(B+u); g.wait_for_timeout(6000); x=g.inner_text('main'); print('LIVE',u,len(x),'nicht abrufbar:',len(re.findall(r'nicht (?:abrufbar|erreichbar|verfügbar|geladen)|Wird geladen|Lade …',x)),re.findall(r'.{0,50}(?:nicht (?:abrufbar|erreichbar|verfügbar)|Wird geladen).{0,30}',x)[:4],er[:4])
    b.close()
