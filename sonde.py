import requests,re,io,time,urllib.robotparser,html,json,os,pdfplumber
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
def T(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',h,flags=re.S))))
aus=[]
for dom in('https://www.tegernsee-schliersee.de','https://www.tegernsee.com'):
    r=requests.get(dom+'/robots.txt',headers=H,timeout=40); rp=urllib.robotparser.RobotFileParser(); rp.parse(r.text.splitlines()); print('LIVE',dom,'robots',r.status_code,'darf',rp.can_fetch(H['User-Agent'],dom+'/a-parkplatz-x'),re.findall(r'(?i)sitemap: *(\S+)',r.text)[:5])
    L=set(); todo=re.findall(r'(?i)sitemap: *(\S+)',r.text) or [dom+'/sitemap.xml']; seen=set()
    while todo and len(seen)<40:
        u=todo.pop(); 
        if u in seen: continue
        seen.add(u)
        try: x=requests.get(u,headers=H,timeout=60).text
        except Exception as e: print('LIVE sm',u,repr(e)[:60]); continue
        for loc in re.findall(r'<loc>\s*(.*?)\s*</loc>',x):
            loc=html.unescape(loc)
            if loc.endswith('.xml') or 'sitemap' in loc: todo.append(loc)
            elif re.search(r'park(platz|haus|en|deck)|tiefgarage|toilette|wc-|ueberfuehrer|gaestekarte',loc): L.add(loc)
    print('LIVE',dom,'Sitemaps',len(seen),'Treffer',len(L))
    for u in ('/a-parkplatz-bahnhof-zufahrt-gartenstrasse','/a-parkplatz-gebuehrenpflichtig-m-parkschein-gaesteinfo','/a-parkplatz-frei-und-zeitl-unbegrenzt-an-d-schlierach','/a-parkplatz-zeitl-frei-u-unbegrenzt-an-d-seestr-festplatz') if 'schliersee' in dom else ('/a-parkplatz-seeglas','/a-parkplatz-am-see','/a-parkplatz-wiesseer-strasse','/a-parkplatz-seestrasse-1','/a-parkplatz-bahnhof-1','/a-parkplatz-aquadome','/a-parkplatz-tiefgarage-fuerstenstrasse','/pois/parkplatz-freizeitanlage-point','/pois/parkplatz-klosterwachtstrasse','/pois/parkplatz-riederstein'): L.add(dom+u)
    for u in sorted(L)[:110]:
        if not rp.can_fetch(H['User-Agent'],u): print('LIVE gesperrt',u); continue
        try: r=requests.get(u,headers=H,timeout=60)
        except Exception as e: print('LIVE',u,repr(e)[:60]); continue
        t=T(r.text); g=re.findall(r'"latitude":\s*"?([\d.]+)"?,\s*"longitude":\s*"?([\d.]+)',r.text) or re.findall(r'destination=([\d.]+)(?:%2C|,)([\d.]+)',r.text) or re.findall(r'data-lat="([\d.]+)"[^>]*data-l(?:ng|on)="([\d.]+)"',r.text)
        ti=(re.search(r'<h1[^>]*>(.*?)</h1>',r.text,re.S) or [None,''])[1]; i=max(t.find('Parkgebühren'),t.find('Gebührenpflichtige Parkzeit'),t.find('kostenpflichtig'))
        aus.append(dict(u=u,code=r.status_code,titel=T(ti).strip(),geo=g[:1],text=t[max(0,i-150):i+700] if i>0 else t[:400])); time.sleep(.7)
json.dump(aus,open('daten/parken.json','w'),ensure_ascii=False,indent=0)
for a in aus: print('LIVE P',a['code'],a['u'].split('/',3)[3][:70],'|',a['titel'][:60],'|',a['geo'],'|',a['text'][150:330].replace('LIVE',''))
q=requests.get('https://www.alpenverein-muenchen-oberland.de/uploads/images/bNwTvBzKKrd1lPjvRbvmAg/netz-oberland-winter-2026-12-13.pdf',headers=H,timeout=90); print('LIVE DAV',q.status_code)
if q.ok:
    with pdfplumber.open(io.BytesIO(q.content)) as d:
        for n,x in enumerate(d.pages):
            for z in (x.extract_text() or '').split('\n'):
                if re.search(r'Fischhausen|Schliersee|Bayrischzell|Hausham',z): print('LIVE DAV',n+1,z[:300])
