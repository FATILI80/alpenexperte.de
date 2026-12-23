import json,urllib.request,collections,re,time
from playwright.sync_api import sync_playwright
def g(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=60); return r.status,r.read().decode()
    except Exception as e: return str(e),getattr(e,'read',lambda:b'')().decode()[:300]
s,t=g('https://celestrak.org/NORAD/elements/gp.php?GROUP=last-30-days&FORMAT=TLE'); n=[l.strip() for l in t.split('\n')[::3]]
print('LIVE 30d',s,len(t),len(n),collections.Counter(re.split(r'[-\s]',x)[0] for x in n).most_common(12), t[:200] if len(n)<5 else '')
s,t=g('https://celestrak.org/NORAD/elements/index.php'); print('LIVE grp',re.findall(r'GROUP=([\w-]+)',t)[:60])
s,b=g('https://alpenexperte.de/api/tle?gruppe=hell'); json.dump(json.loads(b),open('hell.json','w'))
print('LIVE_HELL '+b)
with sync_playwright() as p:
    pg=p.chromium.launch().new_page(viewport={'width':400,'height':860},timezone_id='Europe/Berlin',locale='de-DE')
    pg.on('console',lambda m:print('LIVE K',m.text[:200])); pg.on('response',lambda r:print('LIVE R',r.status,r.url[:90]) if 'wz/' in r.url or 'api/tle' in r.url or 'vendor/s' in r.url else None)
    pg.goto('https://alpenexperte.de/content/sternenhimmel/index.html'); pg.evaluate("document.getElementById('sat-knopf').click()")
    for i in range(12):
        t0=time.time(); r=pg.evaluate("[document.getElementById('sat-knopf').textContent,document.getElementById('sat-knopf').style.display,document.getElementById('sat-o').textContent.slice(0,1200)]"); print('LIVE Z',i,round(time.time()-t0,1),r); pg.wait_for_timeout(2500)
        if 'Bahndaten' in r[2] or 'hellsten' in r[2]: break
