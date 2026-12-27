import requests,re,os,json,csv,time,io,zipfile,gzip
os.makedirs('daten',exist_ok=True); H={'User-Agent':'Mozilla/5.0 (alpenexperte.de Datenauswertung)','Accept-Language':'de'}
S=requests.Session(); S.headers.update(H)
def g(u,**k):
    for _ in range(3):
        try: return S.get(u,timeout=120,**k)
        except Exception as e: print('LIVE wdh',u[:90],repr(e)[:90]); time.sleep(3)
# 1 BfS ODL Tageswerte + Stundenwerte
B='https://www.imis.bfs.de/ogc/opendata/ows'
for k,n in (('091821242','kreuth'),('091821141','fischbachau')):
    for t in ('24h','1h'):
        r=g(B,params={'service':'WFS','version':'1.1.0','request':'GetFeature','typeName':f'opendata:odlinfo_timeseries_odl_{t}','outputFormat':'application/json','viewparams':f'kenn:{k}'})
        try:
            F=[f['properties'] for f in r.json()['features']]; json.dump(F,open(f'daten/odl_{n}_{t}.json','w')); print('LIVE ODL',n,t,len(F),F[0] if F else '')
        except Exception as e: print('LIVE ODL Fehler',n,t,r.status_code,r.text[:200])
# 2 GKD Gewässernamen + Seepegel
for p in ('fluesse/abfluss/isar/bad-kreuth-18214000','fluesse/abfluss/isar/oberach-18212004','fluesse/abfluss/isar/stauden-18242005','fluesse/abfluss/isar/rottach-18216005','fluesse/abfluss/isar/miesbach-18226009'):
    r=g('https://www.gkd.bayern.de/de/'+p); t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',r.text)); i=t.find('Messstellen-Nr'); print('LIVE',p,re.findall(r'<title>([^<]+)',r.text)[:1],t[i-250:i+420])
r=g('https://www.gkd.bayern.de/de/seen/wasserstand/isar'); print('LIVE Seen',r.status_code,sorted(set(re.findall(r'/de/seen/wasserstand/[a-z_]+/([a-z0-9-]+)',r.text)))[:60])
r=g('https://www.gkd.bayern.de/de/seen/wasserstand'); print('LIVE Seen2',r.status_code,[x for x in sorted(set(re.findall(r'/de/seen/wasserstand/([a-z_]+/[a-z0-9-]+)',r.text))) if re.search('schlier|tegern|gmund|spitz|rottach',x)])
# 3 eHYD Brandenberger Ache
for i in ('201525','201541','201517'):
    for f in range(1,9):
        r=g(f'https://ehyd.gv.at/eHYD/MessstellenExtraData/owf?id={i}&file={f}'); 
        if r is None: break
        print('LIVE eHYD',i,f,r.status_code,len(r.content),r.headers.get('content-disposition'),r.content[:160])
r=g('https://ehyd.gv.at/'); print('LIVE eHYD start',None if r is None else (r.status_code,len(r.content)))
# 4 DWD Wendelstein Tageswerte
D='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/kl/'
for sub in ('historical/','recent/'):
    for f in re.findall(r'href="(tageswerte_KL_05467[^"]+)"',g(D+sub).text):
        z=zipfile.ZipFile(io.BytesIO(g(D+sub+f).content)); n=[x for x in z.namelist() if x.startswith('produkt')][0]; b=z.read(n); print('LIVE',f,len(b),b[:200]); open(f'daten/KL_05467_{sub[:-1]}.txt.gz','wb').write(gzip.compress(b))
# 5 GBIF: Funde nach Lizenz, Monat, Art
Q={'geoDistance':'47.6701,11.8544,5km','hasCoordinate':'true','hasGeospatialIssue':'false','limit':0}
r=g('https://api.gbif.org/v1/occurrence/search',params={**Q,'facet':['license','class','year','datasetKey'],'facetLimit':60}); J=r.json(); print('LIVE GBIF',J['count'],[(f['field'],[(c['name'],c['count']) for c in f['counts']][:14]) for f in J['facets']]); json.dump(J,open('daten/gbif.json','w'))
