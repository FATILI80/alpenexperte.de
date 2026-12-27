import requests,re,time,json,os,html
os.makedirs('daten',exist_ok=True)
H={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)','Cache-Control':'no-cache'}
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de,en;q=0.7'}
def hol(u,name=None,n=2,to=45):
    for i in range(n):
        try:
            r=requests.get(u,headers=UA,timeout=to,allow_redirects=True); break
        except Exception as e:
            r=None; f=type(e).__name__; time.sleep(3)
    if r is None: print('LIVE XX',f,u); return None
    ct=r.headers.get('content-type','')
    if name:
        if 'pdf' in ct or r.content[:4]==b'%PDF': open('daten/'+name+'.pdf','wb').write(r.content)
        else:
            t=r.text; x=re.sub(r'(?s)<(script|style|noscript)[^>]*>.*?</\1>',' ',t); L=re.findall(r'href="([^"]+)"',t); x=html.unescape(re.sub(r'<[^>]+>',' ',x)); open('daten/'+name+'.txt','w',encoding='utf8').write(u+'\n'+re.sub(r'\s+',' ',x)+'\nLINKS\n'+'\n'.join(sorted(set(L))))
    ti=re.search(r'(?s)<title[^>]*>(.*?)</title>',r.text) if 'html' in ct else None
    print('LIVE',r.status_code,len(r.content),u,('-> '+r.url) if r.url!=u else '','|',re.sub(r'\s+',' ',ti.group(1)).strip()[:90] if ti else ct[:30])
    return r
B='https://alpenexperte.de'
S={'/anreise.html':['Vom 1. Mai bis 31. Oktober fährt samstags','19365___H_s27_1'],'/gravel.html':['3,1 km und 400 Hm'],'/huetten.html':['19360___H_s27_1','1.285 m'],'/content/almkultur/index.html':['seit 1599 belegt'],'/content/ausruestung/index.html':['mit beiden Stöcken zugleich'],'/content/botanik/index.html':['de8336371_k_karte2_04'],'/content/fauna/index.html':['Amphibienschutz im Wald'],'/content/freizeit/index.html':['Wallberg-Kircherl'],'/content/gravel/funk-schaltungen.html':['ekar-gt-gruppe'],'/content/gravel/rechtslage-bayern-tirol.html':['nicht beschlossen','21. Oktober 2026'],'/content/gravel/touren/gg-at-02.html':['3,1 km und 400 Hm'],'/content/klettern/uiaa-skala.html':['EN 958:2024-10'],'/content/kultur_geschichte/bergbau-hausham.html':['zurzeit nicht abrufbar'],'/content/kultur_geschichte/index.html':['bsb00105818'],'/content/layering/index.html':['kanadischer Wetterdienst'],'/content/limnologie/index.html':['usgs.gov/landsat-missions'],'/content/methodik/index.html':['36 Links führten ins Leere'],'/content/mtb/index.html':['aber nicht beschlossen'],'/content/natur/index.html':['29,3 %','Moorrenaturierungen'],'/content/nordic-walking/index.html':['Helsana'],'/content/regional/index.html':['gibt es keinen Bus'],'/content/sicherheit/index.html':['im August 2024','ils-rosenheim.de'],'/content/skigebiete/index.html':['wallbergbahn.de/de/skirouten'],'/content/sternenhimmel/index.html':['earth-night.info'],'/content/wandern/mit-hund.html':['20000831'],'/content/winter/index.html':['notruf-und-rettung-in-den-alpen_3802c636'],'/content/winter/rodeln-familie.html':['Naturrodelbahn Kala Alm'],'/index.html':['neu.css?v=20261227c'],'/css/neu.css?v=20261227c':['margin-top:.75em'],'/js/suche-index.json':['1599']}
TOT=['aussiedlerbote','checkyeti','mountvacation','news.at/gesundheit','lsb-brandenburg','woergl.at/de/content','jkamlah','biblissima','tirol.lko.at','linie-9562','netz-oberland','hoehenrausch']
f=0
for u,T in S.items():
    r=requests.get(B+u,headers=H,timeout=40); t=r.text; fehlt=[x for x in T if x not in t and x.replace('&','&amp;') not in t]; alt=[x for x in TOT if x in t.lower()]
    if r.status_code!=200 or fehlt or alt: f+=1; print('LIVE !!',r.status_code,u,'fehlt',fehlt,'alt',alt)
print('LIVE Seiten',len(S),'Fehler',f)
sm=requests.get(B+'/sitemap.xml',headers=H,timeout=40).text; U=re.findall(r'<loc>(.*?)</loc>',sm); b=0
for u in U:
    try:
        c=requests.get(u,headers=H,timeout=40).status_code
        if c!=200: b+=1; print('LIVE Karte',c,u)
    except Exception as e: b+=1; print('LIVE Karte',type(e).__name__,u)
print('LIVE Sitemap',len(U),'auffaellig',b)
