import requests,re,html,json,os,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
def T(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',h,flags=re.S)))).strip()
def g(u):
    try: r=requests.get(u,headers=H,timeout=60); print('LIVE',r.status_code,u,'->',r.url,len(T(r.text))); return r
    except Exception as e: print('LIVE FEHLER',u,repr(e)[:150])
r=g('https://www.schlierseeschifffahrt.de/'); L=sorted(set(re.findall(r'href="(https?://www\.schlierseeschifffahrt\.de[^"]*|[^"]+\.pdf[^"]*)"',r.text))); print('LIVE LINKS',L)
r=g('https://www.schlierseeschifffahrt.de/h%C3%A4ufige-fragen'); t=T(r.text)
for i in range(0,len(t),1700): print('LIVE FAQ',t[i:i+1700])
for l in L:
    if re.search('preis|schifffahrt$|fahrplan|tarif|boot|kiosk',l):
        x=g(l)
        if x is None: continue
        if 'pdf' in x.headers.get('content-type',''):
            import pdfplumber,io; print('LIVE PDF',' / '.join((p.extract_text() or '') for p in pdfplumber.open(io.BytesIO(x.content)).pages).replace('\n',' / ')[:1800])
        else:
            t=T(x.text); print('LIVE TEXT',t[:1800]); P=sorted(set(re.findall(r'href="([^"]*(?:pdf|preis)[^"]*)"',x.text))); print('LIVE P',P[:12]); B=sorted(set(re.findall(r'https://static\.wixstatic\.com/media/[^"\s\\,)]+',x.text))); print('LIVE B',len(B),B[:12])
r=g('https://www.monte-mare.de/schliersee/preise-zeiten'); t=T(r.text)
for i in range(0,len(t),1700): print('LIVE MM',t[i:i+1700])
