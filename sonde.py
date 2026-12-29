import requests,re,html,json,os,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
def T(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',h,flags=re.S)))).strip()
A={}
U=['https://www.tegernsee.com/pois/'+p for p in '''notrufsaeule-stadt-tegernsee-dlrg notrufsaeule-freizeitgelaende-point notrufsaeule-schwaighofanlage-tegernsee-sued notrufsaeule-seeanlage-laend trinkbrunnen-am-kurpark-abwinkl trinkbrunnen-am-moenchsboot-am-lindenplatz trinkwasserbrunnen-an-der-riedler-bruecke trinkwasserbrunnen-an-der-seeuferanlage liegewiese-seeglas bayerische-seenschifffahrt-tegernsee'''.split()]
U+=['https://www.tegernsee.com/gastronomie/liegewiese-kaltenbrunn']
for u in U:
    r=requests.get(u,headers=H,timeout=60); t=T(r.text); i=t.find('Startseite POIs'); i=max(i,t.find('Startseite Gastronomie'))
    geo=re.findall(r'(47\.[67]\d{2,})\D{1,40}?(11\.[78]\d{2,})',r.text)[:1]; A[u]=[r.status_code,r.url,geo,t]
    print('LIVE',r.status_code,u,geo); print('LIVE TEXT',re.split('Impressionen|Cookie-Einstellungen|Weitere Empfehlungen|Post vom',t[max(i,0):])[0][:600]); time.sleep(.5)
json.dump(A,open('daten/seen_q6.json','w'),ensure_ascii=False)
