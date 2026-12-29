import requests,re,html,json,os,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
def T(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',h,flags=re.S)))).strip()
A={}
B='https://www.tegernsee.com/'
U=[B+p for p in '''pois/bootsverleih-josef-grieblinger-gbr pois/bootsverleih-malerwinkel pois/bootsverleih-michael-reiffenstuel pois/bootsverleih-rixner pois/bootsverleih-seewirt gastronomie/marina-tegernsee-bootsverleih pois/segel-u-surfschule-stickl pois/see-strandbad-ringsee pois/see-und-warmbad-rottach-egern pois/freizeit-und-seeanlage-freibadgelaende-mit-sandstrand-point pois/strandbad-monte-mare-tegernsee pois/notrufsaeule-freizeitgelaende-point'''.split()]
U+=['https://www.gesetze-bayern.de/Content/Document/BaySchiffO-55','https://www.gesetze-bayern.de/Content/Document/BaySchiffO','https://tsv-schliersee-eishockey.de/Eisstadion-Schliersee/Aktuelles/','https://www.milchhaeusl-schliersee.de/','https://www.stoeger-schliersee.de/','https://www.schliersee.de/']
for u in U:
    try: r=requests.get(u,headers=H,timeout=60)
    except Exception as e: print('LIVE FEHLER',u,repr(e)[:120]); continue
    t=T(r.text); i=t.find('Suche Startseite'); 
    if i<0: i=t.find('Startseite')
    geo=re.findall(r'(47\.[67]\d{2,})\D{1,40}?(11\.[78]\d{2,})',r.text)[:2]; A[u]=[r.status_code,r.url,geo,t]
    print('LIVE',r.status_code,u,'' if r.url==u else '-> '+r.url,geo); print('LIVE TEXT',re.split('Cookie-Einstellungen|Weitere Empfehlungen|Post vom',t[max(i,0):])[0][:900]); time.sleep(.5)
json.dump(A,open('daten/seen_q5.json','w'),ensure_ascii=False)
