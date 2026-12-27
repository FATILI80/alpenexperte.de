import requests,re,os,html
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de-DE,de;q=0.9'}
U='''https://www.gindelalm.de/
https://www.tegernsee-schliersee.de/a-ankelalm
https://www.tegernsee-schliersee.de/a-ankelalm-1
https://www.ankelalm.de/
https://www.buchsteinhuette.com/
https://www.buchsteinhuette.com/lage
https://tegernseerhuette.de/
https://tegernseerhuette.de/bleiben
https://www.tegernsee.com/gastronomie/siebenhuetten
https://www.tegernsee.com/gastronomie/tegernseer-huette
https://www.blaubergalm.at/
https://www.blaubergalm.com/
https://www.alpenverein-muenchen-oberland.de/uploads/images/tcS7233ibeQMmade4jtI0A/blaubergalm.pdf
https://www.alpbachtal.at/en/summer/hiking/huts/erzherzog-johann-klause_az_9110
https://www.alpbachtal.at/de/sommer/wandern/huetten/erzherzog-johann-klause_az_9110
https://www.achensee.com/en/map-detail/jausenstation-erzherzog-johann-klause-122258381/
https://www.gufferthuette.at/
https://www.dalfazalm.at/
https://www.dalfazalm.at/de/
https://www.erfurterhuette.at/
https://www.prienerhuette.de/
https://www.alpenverein-prien.de/priener-huette
https://www.hochrieshuette.de/
https://www.unterefirstalm.de/
https://unterefirstalm.de/
https://firstalm.de/
https://firstalm.de/wegbeschreibung
https://mondscheinrodeln.de/
https://www.schliersbergalm.de/
https://www.schliersbergalm.de/anfahrt
https://www.schliersbergalm.de/lage-anfahrt
https://www.schliersbergalm.de/seilbahn
https://www.schliersee.de/sommer/schliersee-erleben/erlebenswert/
https://www.tegernsee-schliersee.de/a-schliersbergalm1
https://www.tegernsee-schliersee.de/winterwandern
https://www.tegernsee-schliersee.de/schneeschuhwandern
https://www.tegernsee-schliersee.de/skitouren
https://www.alpenverein.de/artikel/klassiker-rotwand-reibn_bc7eb889-8a3c-4d7c-b38c-c0e48ee299d8
https://www.alpenverein-muenchen-oberland.de/taubensteinhaus
https://www.alpenverein-muenchen-oberland.de/uploads/images/quXDtdW8KTYAmijoMd1CJQ/pistentouren_taubenstein.pdf
https://www.infoflora.ch/de/flora/rhododendron-hirsutum.html
https://www.infoflora.ch/de/flora/leontopodium-alpinum.html
https://daten.bayernflora.de/de/info_pflanzen.php?taxnr=4804
https://www.floraweb.de/webkarten/karte.html?taxnr=4804
https://lawinenwarndienst.bayern.de/res/messstation/liste.php'''.split('\n')
S=requests.Session()
for u in U:
    n=re.sub(r'[^a-z0-9]+','_',u.lower().replace('https://',''))[:110]
    try:
        r=S.get(u,headers=UA,timeout=35)
        if u.endswith('.pdf') or 'pdf' in r.headers.get('content-type',''): open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE',r.status_code,'PDF',len(r.content),u); continue
        t=r.text; ti=re.search(r'<title[^>]*>(.*?)</title>',t,flags=re.S); L=re.findall(r'href="([^"#]+)"',t)
        x=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S); x=html.unescape(re.sub(r'<[^>]+>',' ',x)); x=re.sub(r'\s+',' ',x)
        open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+x+'\n\nLINKS\n'+'\n'.join(dict.fromkeys(L)))
        print('LIVE',r.status_code,len(x),u,'->',r.url if r.url!=u else '','|',(html.unescape(ti[1]).strip()[:70] if ti else ''))
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__)
