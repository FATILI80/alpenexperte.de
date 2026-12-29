import requests,re,io,time,urllib.robotparser,pdfplumber,html
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def T(u):
    r=requests.get(u,headers=H,timeout=60); return r.status_code,re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',r.text,flags=re.S)))),r.text
r=requests.get('https://www.tegernsee.com/robots.txt',headers=H,timeout=40); print('LIVE robots',r.status_code,r.text[:500].replace('\n',' | '))
rp=urllib.robotparser.RobotFileParser(); rp.parse(r.text.splitlines())
L=set()
for u in('https://www.tegernsee.com/a-parkplatz-aquadome','https://www.tegernsee.com/a-parkplatz-tiefgarage-fuerstenstrasse','https://www.tegernsee.com/a-parkplatz-bahnhof-1','https://www.tegernsee.com/mvv-beitritt-des-landkreises','https://www.tegernsee.com/sitemap.xml'):
    if not rp.can_fetch('*',u): print('LIVE gesperrt',u); continue
    c,t,h=T(u); L|=set(re.findall(r'(?:https://www\.tegernsee\.com)?/((?:pois/|a-)[a-z0-9-]*park[a-z0-9-]*|[a-z0-9-]*park(?:en|platz|plaetze)[a-z0-9-]*)["<]',h)); time.sleep(1)
L={x for x in L if 'stadtpark' not in x and 'kurpark' not in x}; print('LIVE Seiten',len(L),sorted(L)[:80])
for x in sorted(L)[:60]:
    u='https://www.tegernsee.com/'+x
    if not rp.can_fetch('*',u): continue
    try:
        c,t,h=T(u); i=t.find('Gebührenpflichtige Parkzeit'); j=t.find('Parkplatz in ')
        print('LIVE P',x,c,'|',t[j:j+60] if j>0 else '','|',t[i:i+420] if i>0 else t[t.find('Parkplatz'):][:260])
    except Exception as e: print('LIVE P',x,repr(e)[:60])
    time.sleep(1)
for u in('https://www.seenschifffahrt.de/fileadmin/user_upload/Preislisten/TS_prices.pdf','https://www.seenschifffahrt.de/fileadmin/user_upload/Fahrplaene/TS/TS_Fahrplan_Winter.pdf'):
    q=requests.get(u,headers=H,timeout=60)
    with pdfplumber.open(io.BytesIO(q.content)) as d:
        for x in d.pages[:3]:
            for z in (x.extract_text() or '').split('\n')[:70]: print('LIVE PDF',u[-14:],z[:230])
