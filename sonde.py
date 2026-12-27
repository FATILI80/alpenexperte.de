import requests,re,os,html,time
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de-DE,de;q=0.9'}
EU={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
def hol(u,n=None):
    n=n or re.sub(r'[^a-z0-9]+','_',u.lower().replace('https://',''))[-120:]
    try:
        r=requests.get(u,headers=UA,timeout=40); t=r.text; ti=re.search(r'<title[^>]*>(.*?)</title>',t,flags=re.S)
        x=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)))
        open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+x+'\n\nLINKS\n'+'\n'.join(dict.fromkeys(html.unescape(l) for l in re.findall(r'href="([^"#]+)"',t))))
        print('LIVE',r.status_code,len(x),u,('-> '+r.url) if r.url!=u else '','|',(html.unescape(ti[1]).strip()[:70] if ti else ''))
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__)
for u,n in (('https://www.schliersee.de/winter/schliersee-erleben/wintersport/','sch_wintersport'),('https://www.schliersee.de/winter/ihre-gastgeber/gastronomie/','sch_gastro'),('https://www.schliersee.de/sommer/schliersee-erleben/wandern-und-berge/','sch_wandern'),('https://www.schliersee.de/sommer/schliersee-erleben/unsere-seen/','sch_seen'),('https://www.schliersee.de/winter/schliersee-erleben/','sch_winter'),('https://www.schliersee.de/sommer/schliersee-erleben/familie/','sch_familie'),
  ('https://powo.science.kew.org/taxon/50426485-2',None),('https://www.skijuwel.com/en/info-service/ski-juwel-a-z/Jausenstation-Erzherzog-Johann-Klause_isd_37435',None),('https://www.skijuwel.com/de/info-service/ski-juwel-a-z/Jausenstation-Erzherzog-Johann-Klause_isd_37435',None),('https://www.kaiserhaus.eu/',None),('https://www.achensee.com/en/map-detail/gasthaus-kaiserhaus',None),('https://www.brandenberg.gv.at/',None),('https://www.gemeinde-brandenberg.at/',None),('https://www.tt.com/artikel/15704696/beliebtes-ausflugsgasthaus-in-brandenberg-bleibt-heuer-geschlossen',None),('https://www.alpenverein.de/artikel/das-alpen-edelweiss_249617f9-e31c-4f8c-98bd-f9f4b81c9dcf',None),('https://bodenschneidhaus.de/','bodenschneidhaus')): hol(u,n)
def br(n,pkt,profil='hiking-mountain'):
    l='|'.join(f'{b},{a}' for a,b in pkt)
    for fmt in ('geojson','csv'):
        for v in range(4):
            try:
                r=requests.get('https://brouter.de/brouter',params={'lonlats':l,'profile':profil,'alternativeidx':0,'format':fmt},headers=EU,timeout=90)
                if r.status_code==200 and len(r.text)>400 and '<html' not in r.text[:200]: break
            except Exception as x: pass
            time.sleep(6)
        open(f'daten/br_{n}.{fmt}','w').write(r.text)
        try:
            if fmt=='geojson': p=r.json()['features'][0]['properties']; print('LIVE BR',n,p['track-length'],'m',p['filtered ascend'],'Hm, netto',p['plain-ascend'])
        except Exception as x: print('LIVE BR !!',n,r.status_code,r.text[:100])
        time.sleep(3)
K=(47.6617,11.8871); R=(47.64615,11.93514); G=(47.65021,11.93442); BF=(47.73558,11.85976); S=(47.74091,11.87377)
br('kirche_rotwandhaus',[K,R]); br('rotwandhaus_rotwand',[R,G]); br('kirche_rotwand',[K,R,G]); br('kirche_rotwandhaus_rad',[K,R],'trekking')
br('sch_bf_alm_hike',[BF,S]); br('sch_bf_alm_rad',[BF,S],'trekking'); br('sch_bf_alm_kurz',[BF,S],'shortest')
br('sattel_obere',[(47.67263,11.8867),(47.67008,11.85401)])
br('obere_brecherwest',[(47.67008,11.85401),(47.67516,11.86456)])
br('kurven_untere',[(47.66634,11.8764),(47.66775,11.85057)])
