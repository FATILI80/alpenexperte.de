import requests,re
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
for u in('https://schliersbergalm.com/kontakt/','https://www.tegernsee-schliersee.de/a-schliersee-schifffahrt','https://barrierefrei.tegernsee-schliersee.de/aktiv-sein/rundweg-um-den-schliersee'):
    r=requests.get(u,headers=H,timeout=40); t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',r.text,flags=re.S))); print('LIVE',r.status_code,u,[t[max(0,m.start()-150):m.start()+330] for m in re.finditer(r'Live Info|Wichtige Informationen|Seilbahn ist|7 km lang|Revision',t)][:4])
