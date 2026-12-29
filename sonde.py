import requests,re,io,pdfplumber
H={'User-Agent':'Mozilla/5.0'}
r=requests.get('https://www.mvv-muenchen.de/fahrt-planen/fahrtinformationen/fahrplanwechsel/',headers=H,timeout=40); L=sorted(set(re.findall(r'href="([^"]+\.pdf[^"]*)"',r.text))); print('LIVE',r.status_code,len(L),[l[-80:] for l in L if re.search('2027|27',l)][:25])
n=0
for l in L:
    if n>4: break
    if not re.search(r'(?i)neuerung|gesamt|linien|miesbach|region',l): continue
    u=l if l.startswith('http') else 'https://www.mvv-muenchen.de'+l; q=requests.get(u,headers=H,timeout=60); n+=1
    try:
        with pdfplumber.open(io.BytesIO(q.content)) as p:
            for i,x in enumerate(p.pages[:90]):
                t=x.extract_text() or ''
                for z in t.split('\n'):
                    if re.search(r'^(35[4-9]|360|366)\b|Moni-Alm|Ringlinie|Tegernsee.*(Schliersee|Bad Wiessee)',z): print('LIVE',l[-50:],i,z[:180])
    except Exception as e: print('LIVE',l[-60:],e)
for l in('355','356','359','360','362'):
    for v in('2027/%s-j27-1-MFP.pdf','2027/%s-s26-1-MFP_M.pdf','2027/%s-s27-1-MFP.pdf','2027/%s.pdf','2027/%s-MFP_M.pdf'):
        q=requests.head('https://www.mvv-muenchen.de/fileadmin/mediapool/downloads/fahrplanmedien/'+v%l,headers=H,timeout=30)
        if q.status_code==200: print('LIVE GEFUNDEN',v%l)
for u in('https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/gmund_tegernsee-18201303/messwerte','https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/schliersee-18222008/messwerte'):
    q=requests.get(u,headers=H,timeout=40); print('LIVE',q.status_code,len(q.text),re.findall(r'(\d\d\.\d\d\.\d{4} \d\d:\d\d)(?:(?!\d\d\.\d\d\.\d{4})[\s\S]){0,250}?<td[^>]*>\s*(-?\d+(?:,\d+)?)\s*<',q.text)[:2],q.text[:120].replace('\n',' '))
q=requests.get('https://www.nid.bayern.de/wassertemperatur/bayern/gmund_tegernsee-18201303/letzteZweiMonate',headers=H,timeout=40).text; i=q.find('28.12.2026'); i=q.find('<td',q.find('<tbody')); print('LIVE NID',q[i-60:i+420].replace('\n',' '))
