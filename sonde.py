# wie n8, aber jede Teilaufgabe fuer sich und mit Zeitgrenze
import urllib.request,urllib.parse,json,os,re,time,threading,datetime as dt
os.makedirs('daten/n10',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Datenauswertung (Kontakt siehe Impressum)'}
def get(u,t=60,h=None,v=2):
    for i in range(v):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=dict(UA,**(h or {}))),timeout=t).read()
        except Exception as e: err=e; time.sleep(2)
    raise err
def lfu():
    def fi(dienst,layer,la,lo,r=.0006):
        q={'SERVICE':'WMS','VERSION':'1.3.0','REQUEST':'GetFeatureInfo','LAYERS':layer,'QUERY_LAYERS':layer,'STYLES':'','CRS':'EPSG:4326','BBOX':f'{la-r},{lo-r*1.5},{la+r},{lo+r*1.5}','WIDTH':101,'HEIGHT':101,'I':50,'J':50,'INFO_FORMAT':'application/geo+json','FEATURE_COUNT':5}
        return get(f'https://www.lfu.bayern.de/gdi/wms/{dienst}?'+urllib.parse.urlencode(q),40).decode('utf8','replace')
    for n,(la,lo) in {'firstalm':(47.6701,11.8540),'spitzingsattel':(47.6735,11.8875),'freudenreichsattel':(47.67354,11.85402),'rotwand':(47.6514,11.9314),'brecherspitz':(47.6790,11.8725)}.items():
        for d,l in (('geologie/dgk25','geoleinheit_dgk25'),('geologie/georisiken','ghk_rutschanf'),('geologie/georisiken','ghk_tief_rutsch'),('geologie/georisiken','ghk_sturz_m_wald')):
            try:
                b=fi(d,l,la,lo)
                try: j=json.loads(b); print('LIVE lfu',n,l,[{k:v for k,v in f['properties'].items() if v not in(None,'','Null')} for f in j['features']][:2],flush=True)
                except Exception: print('LIVE lfu',n,l,b[:160].replace('\n',' '),flush=True)
            except Exception as e: print('LIVE lfu',n,l,'FEHLER',repr(e)[:100],flush=True)
def geotope():
    s=get('https://www.lfu.bayern.de/gdi/wms/geologie/geotope?SERVICE=WMS&REQUEST=GetCapabilities',40).decode('utf8','replace'); print('LIVE geotop-layer',re.findall(r'<Name>([^<]+)</Name>',s)[:8],re.findall(r'<Format>([^<]+)</Format>',s)[-6:],flush=True)
    G={}
    for la in (47.62,47.65,47.68,47.71):
        for lo in (11.80,11.84,11.88,11.92,11.96):
            q={'SERVICE':'WMS','VERSION':'1.3.0','REQUEST':'GetFeatureInfo','LAYERS':'geotoplage','QUERY_LAYERS':'geotoplage','STYLES':'','CRS':'EPSG:4326','BBOX':f'{la-.015},{lo-.02},{la+.015},{lo+.02}','WIDTH':15,'HEIGHT':15,'I':7,'J':7,'INFO_FORMAT':'application/geo+json','FEATURE_COUNT':50}
            try:
                for f in json.loads(get('https://www.lfu.bayern.de/gdi/wms/geologie/geotope?'+urllib.parse.urlencode(q),20,v=1))['features']: G[json.dumps(f['properties'],sort_keys=True)]=f
            except Exception as e: print('LIVE geotop',la,lo,repr(e)[:80],flush=True); 
    json.dump(list(G.values()),open('daten/n10/geotope.json','w'),ensure_ascii=False); print('LIVE geotope',len(G),[ {k:v for k,v in f['properties'].items() if v}for f in list(G.values())[:6]],flush=True)
def gaia():
    def q(s): return get('https://gea.esac.esa.int/tap-server/tap/sync?'+urllib.parse.urlencode({'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'csv','QUERY':s}),120,v=1).decode()
    print('LIVE gaia tabellen',q("SELECT TOP 30 table_name FROM tap_schema.tables WHERE table_name LIKE 'gaiadr4%'").replace('\n',' ')[:900],flush=True)
    for n,(ra,de) in {'Schwan':(305,40),'Zenit Sommer':(277,47.67),'Grosser Baer':(183,57)}.items():
        for t in ('gaiadr4.gaia_source','gaiadr3.gaia_source'):
            try: print('LIVE gaia',t,n,q(f"SELECT COUNT(*) FROM {t} WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.25))").replace('\n',' '),flush=True)
            except Exception as e: print('LIVE gaia',t,n,repr(e)[:140],flush=True)
    # Sterne, die man an der Alm mit blossem Auge sehen kann (Naeherung: G < 6.5, Deklination > -42.3)
    for t in ('gaiadr4.gaia_source','gaiadr3.gaia_source'):
        try: print('LIVE gaia hell',t,q(f"SELECT COUNT(*) FROM {t} WHERE phot_g_mean_mag<6.5 AND dec>-42.3").replace('\n',' '),flush=True)
        except Exception as e: print('LIVE gaia hell',t,repr(e)[:140],flush=True)
def nacht():
    T=os.environ.get('EARTHDATA_TOKEN','')
    for p in ('VNP46A4','VJ146A4','VJ246A4','VNP46A3','VJ146A3','VJ246A3'):
        try:
            j=json.loads(get(f'https://cmr.earthdata.nasa.gov/search/granules.json?short_name={p}&point=11.854,47.67&page_size=5&sort_key=-start_date',40,v=2))['feed']['entry']; print('LIVE nachtlicht',p,[(e['title'],e['time_start'][:10]) for e in j],flush=True)
            c=json.loads(get(f'https://cmr.earthdata.nasa.gov/search/collections.json?short_name={p}',40,v=2))['feed']['entry']; print('LIVE   sammlung',p,[(e['version_id'],e.get('time_start','')[:10],e.get('time_end','')[:10]) for e in c],flush=True)
        except Exception as e: print('LIVE nachtlicht',p,repr(e)[:140],flush=True)
def spart():
    b=get('https://dataset.api.hub.geosphere.at/v1/timeseries/historical/spartacus-v2-1d-1km?parameters=TN,TX,SA&start=1961-01-01&end=2026-12-20&lat_lon=47.6701,11.854&output_format=csv',300,v=1); open('daten/n10/spartacus_alm.csv','wb').write(b); print('LIVE spartacus',len(b),b[:200],flush=True)
def gbif():
    for n,k in (('Voegel',212),('Saeuger',359),('Schmetterlinge',797),('Gefaesspflanzen',7707728),('Pilze',5),('Amphibien',131),('Reptilien',358)):
        j=json.loads(get(f'https://api.gbif.org/v1/occurrence/search?geoDistance=47.6701,11.854,5km&taxonKey={k}&limit=0&facet=speciesKey&facetLimit=5000')); print('LIVE gbif',n,j['count'],'Meldungen',len(j['facets'][0]['counts']) if j['facets'] else 0,'Arten',flush=True)
def gruen():
    o=[]
    for a,b in ((2001,2010),(2011,2020),(2021,2024)):
        j=json.loads(get(f'https://modis.ornl.gov/rst/api/v1/MCD12Q2/subset?latitude=47.6701&longitude=11.854&band=Greenup.Num_Modes_01&startDate=A{a}001&endDate=A{b}001&kmAboveBelow=1&kmLeftRight=1',120,h={'Accept':'application/json'})); o+=[(x['calendar_date'],x['data']) for x in j['subset']]
    json.dump(o,open('daten/n10/greenup.json','w')); print('LIVE greenup',len(o),o[:1],flush=True)
def inca():
    u='https://dataset.api.hub.geosphere.at/v1/timeseries/historical/inca-v1-1h-1km?parameters=T2M,RR&start=2026-07-01T00:00&end=2026-07-03T00:00&lat_lon=47.6701,11.854&output_format=csv'; b=get(u,60); print('LIVE inca',b[:200],flush=True)
def lauf(f):
    try: f(); print('LIVE fertig',f.__name__,flush=True)
    except Exception as e: print('LIVE',f.__name__,'FEHLER',repr(e)[:200],flush=True)
Th=[threading.Thread(target=lauf,args=(f,),daemon=True) for f in (lfu,geotope,gaia,nacht,spart,gbif,gruen,inca)]
[t.start() for t in Th]; E=time.time()+420
while time.time()<E and any(t.is_alive() for t in Th): time.sleep(2)
print('LIVE noch offen',[f.__name__ for f,t in zip((lfu,geotope,gaia,nacht,spart,gbif,gruen,inca),Th) if t.is_alive()]); open('daten/n10/ok.txt','w').write('ok'); os._exit(0)
