import requests,re,html,json,os,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
def T(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',h,flags=re.S)))).strip()
A={}
def g(u,n=0):
    try: r=requests.get(u,headers=H,timeout=60); A[u]=[r.status_code,r.url,T(r.text)]; print('LIVE',r.status_code,u,'->',r.url,len(A[u][2])); return r
    except Exception as e: print('LIVE FEHLER',u,repr(e)[:150])
for u in ('https://www.tegernsee-schliersee.de/a-schliersee-schifffahrt','https://www.tegernsee-schliersee.de/a-natureisstadion-am-freudenberg'):
    r=g(u); L=[l for l in re.findall(r'href="(https?://[^"]+)"',r.text) if 'tegernsee-schliersee' not in l and not re.search('facebook|instagram|youtube|google|infomax|bayerncloud',l)]; print('LIVE LINKS',sorted(set(L))[:14])
    for l in sorted(set(L)):
        if re.search('schiff|eisst|eisplatz|freudenberg|lauber',l): 
            x=g(l)
            if x is not None: print('LIVE TEXT',A[l][2][:1500]); print('LIVE TEL',sorted(set(re.findall(r'(?:\+49|0)[\d\s/()-]{7,18}\d',A[l][2])))[:10])
for u in ('https://www.schlierseeschifffahrt.de/','https://www.schliersee-schifffahrt.de/','https://schliersee-schifffahrt.de/preise','https://www.monte-mare.de/schliersee/besuch-planen/preise-zeiten','https://www.monte-mare.de/schliersee/preise-zeiten/','https://www.monte-mare.de/schliersee/besuch-planen/preise-zeiten/'):
    r=g(u)
    if r is not None and r.status_code==200: print('LIVE TEXT',A[u][2][:1800])
r=g('https://www.monte-mare.de/schliersee/'); print('LIVE MM',[l for l in sorted(set(re.findall(r'href="([^"]+)"',r.text))) if re.search('preis|zeiten|therme',l)][:20])
for u in ('https://www.gesetze-bayern.de/Content/Document/BaySchiffV/true','https://www.gesetze-bayern.de/Content/Document/BaySchiffV?AspxAutoDetectCookieSupport=1','https://www.gesetze-bayern.de/Content/Document/BaySchiffO/true'):
    r=g(u)
    if r is not None:
        t=A[u][2]
        for w in ('Schwimm','Badend','100 m','50 m','Landestell','Surf'):
            for m in list(re.finditer(w,t))[:4]: print('LIVE G',w,'|',t[max(0,m.start()-160):m.start()+260])
json.dump(A,open('daten/seen_q2.json','w'),ensure_ascii=False)
