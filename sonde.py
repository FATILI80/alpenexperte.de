import urllib.request,urllib.parse,json,os,re,time,html,bz2,csv,io,concurrent.futures as cf,datetime as dt,math
os.makedirs('daten/n8',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Datenauswertung (Kontakt siehe Impressum)'}
def get(u,t=120,data=None,h=None,v=3):
    for i in range(v):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=dict(UA,**(h or {})),data=data),timeout=t).read()
        except Exception as e: err=e; time.sleep(3+5*i)
    raise err
def teil(n,f):
    try: f()
    except Exception as e: print('LIVE',n,'FEHLER',repr(e)[:300],flush=True)
# a) LfU-Karten am Punkt
def lfu():
    def fi(dienst,layer,la,lo,r=.0006,feld=''):
        q={'SERVICE':'WMS','VERSION':'1.3.0','REQUEST':'GetFeatureInfo','LAYERS':layer,'QUERY_LAYERS':layer,'STYLES':'','CRS':'EPSG:4326','BBOX':f'{la-r},{lo-r*1.5},{la+r},{lo+r*1.5}','WIDTH':101,'HEIGHT':101,'I':50,'J':50,'INFO_FORMAT':'application/geo+json','FEATURE_COUNT':50}
        b=get(f'https://www.lfu.bayern.de/gdi/wms/{dienst}?'+urllib.parse.urlencode(q)).decode('utf8','replace'); return b
    for n,(la,lo) in {'firstalm':(47.6701,11.8540),'spitzingsee':(47.6690,11.8860),'freudenreichsattel':(47.67354,11.85402),'rotwand':(47.6514,11.9314)}.items():
        for d,l in (('geologie/dgk25','geoleinheit_dgk25'),('geologie/georisiken','ghk_rutschanf'),('geologie/georisiken','ghk_tief_rutsch'),('geologie/georisiken','ghk_sturz_m_wald')):
            b=fi(d,l,la,lo); 
            try: j=json.loads(b); print('LIVE lfu',n,l,[{k:v for k,v in f['properties'].items() if v not in(None,'','Null')} for f in j['features']][:2],flush=True)
            except Exception: print('LIVE lfu',n,l,b[:200].replace('\n',' '))
    s=get('https://www.lfu.bayern.de/gdi/wms/wasser/lawinenkataster?SERVICE=WMS&REQUEST=GetCapabilities').decode('utf8','replace'); s=re.sub(r'<!\[CDATA\[(.*?)\]\]>',r'\1',s,flags=re.S); print('LIVE lawinenkataster',re.findall(r'<Name>(.*?)</Name>\s*<Title>(.*?)</Title>',s)[:10],re.findall(r'<Abstract>(.*?)</Abstract>',s,re.S)[:1])
    # Geotope im Kasten
    q={'SERVICE':'WMS','VERSION':'1.3.0','REQUEST':'GetFeatureInfo','LAYERS':'geotoplage','QUERY_LAYERS':'geotoplage','STYLES':'','CRS':'EPSG:4326','BBOX':'47.60,11.67,47.74,12.02','WIDTH':700,'HEIGHT':420,'INFO_FORMAT':'application/geo+json','FEATURE_COUNT':50}
    G={}
    for i in range(10,700,20):
        for j in range(10,420,20):
            pass
    # statt vieler Klicks: groesserer Fangradius ueber kleine Kaesten
    la=47.60
    while la<47.74:
        lo=11.67
        while lo<12.02:
            q2=dict(q,BBOX=f'{la},{lo},{la+.02},{lo+.03}',WIDTH=15,HEIGHT=15,I=7,J=7)
            try:
                for f in json.loads(get('https://www.lfu.bayern.de/gdi/wms/geologie/geotope?'+urllib.parse.urlencode(q2),60,v=2))['features']: G[json.dumps(f['properties'],sort_keys=True)]=f
            except Exception as e: pass
            lo+=.03
        la+=.02
    json.dump(list(G.values()),open('daten/n8/geotope.json','w'),ensure_ascii=False); print('LIVE geotope',len(G),[list(f['properties'].items())[:6] for f in list(G.values())[:4]])
teil('lfu',lfu)
# d) Gaia DR4
def gaia():
    def q(s): return get('https://gea.esac.esa.int/tap-server/tap/sync?'+urllib.parse.urlencode({'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'csv','QUERY':s}),300,v=2).decode()
    for n,(ra,de) in {'Schwan (Milchstrasse, RA 305 De +40)':(305,40),'Zenit Alm im Sommer (RA 277 De +47.67)':(277,47.67),'Grosser Baer (RA 183 De +57)':(183,57)}.items():
        try: print('LIVE gaia4',n,q(f"SELECT COUNT(*) FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{de},0.25))").replace('\n',' '),flush=True)
        except Exception as e: print('LIVE gaia4',n,repr(e)[:200])
        try: print('LIVE gaia3',n,q(f"SELECT COUNT(*) FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.25))").replace('\n',' '),flush=True)
        except Exception as e: print('LIVE gaia3',n,repr(e)[:200])
teil('gaia',gaia)
# e) Beginn der Vegetation MODIS
def gruen():
    o=[]
    for a,b in ((2001,2010),(2011,2020),(2021,2024)):
        j=json.loads(get(f'https://modis.ornl.gov/rst/api/v1/MCD12Q2/subset?latitude=47.6701&longitude=11.854&band=Greenup.Num_Modes_01&startDate=A{a}001&endDate=A{b}001&kmAboveBelow=1&kmLeftRight=1',180,h={'Accept':'application/json'})); o+=[(x['calendar_date'],x['data']) for x in j['subset']]
    json.dump(o,open('daten/n8/greenup.json','w')); print('LIVE greenup',len(o),[(d,[ (v-(dt.date.fromisoformat(d)-dt.date(1970,1,1)).days+1) if v<32767 else None for v in w][:9]) for d,w in o][:3])
teil('gruen',gruen)
# f) Black-Marble-Jahreswerte: welche Satelliten
def nacht():
    for p in ('VNP46A4','VJ146A4','VJ246A4','VNP46A3','VJ146A3','VJ246A3','VNP46A2','VJ146A2'):
        o=[]
        for c in ('5200','5000','5201','5400'):
            try:
                j=json.loads(get(f'https://ladsweb.modaps.eosdis.nasa.gov/archive/allData/{c}/{p}.json',40,v=1)); L=j.get('content',j); o.append((c,sorted(x['name'] for x in L)[:2],sorted(x['name'] for x in L)[-2:]))
            except Exception as e: o.append((c,str(e)[:30]))
        print('LIVE nachtlicht',p,o,flush=True)
teil('nacht',nacht)
# m) WarnWetter-Nutzermeldungen im Umkreis
def crowd():
    W='https://opendata.dwd.de/weather/crowdsourcing/warnwetter/'; F=[]
    for y in range(2020,2027): F+=[f'{y}/{f}' for f in re.findall(r'href="(opendata_wettermeldung_\d+\.geojson\.bz2)"',get(W+f'{y}/').decode())]
    def eins(f):
        o=[]
        try:
            for x in json.loads(bz2.decompress(get(W+f)))['features']:
                lo,la=x['geometry']['coordinates'][:2]
                if 47.45<la<47.90 and 11.45<lo<12.25: p=x['properties']; o.append([p.get('timestamp'),la,lo,p.get('place'),p.get('category'),p.get('auspraegung'),'|'.join(map(str,p.get('zusatzAttribute') or [])),p.get('positionSource'),bool(p.get('imageWebpUrl'))])
        except Exception as e: o.append(['FEHLER',f,str(e)[:60]])
        return o
    with cf.ThreadPoolExecutor(6) as ex: A=[z for o in ex.map(eins,F) for z in o]
    with open('daten/n8/crowd.csv','w',newline='') as fh: w=csv.writer(fh); w.writerow('ts lat lon ort kategorie auspraegung zusatz quelle bild'.split()); w.writerows(A)
    print('LIVE crowd',len(F),len(A),A[:3])
teil('crowd',crowd)
# u) SPARTACUS Alm 1961-heute
def spart():
    b=get('https://dataset.api.hub.geosphere.at/v1/timeseries/historical/spartacus-v2-1d-1km?parameters=TN,TX,SA&start=1961-01-01&end=2026-12-20&lat_lon=47.6701,11.854&output_format=csv',300); open('daten/n8/spartacus_alm.csv','wb').write(b); print('LIVE spartacus',len(b),b[:200])
teil('spartacus',spart)
def spart3():
    for n in ('spartacus-v3-1d-1km','winfore-v2-1d-1km','apolis-v2-1d-100m','inca-v2-1h-1km'):
        try: m=json.loads(get(f'https://dataset.api.hub.geosphere.at/v1/timeseries/historical/{n}/metadata',60)); print('LIVE geo',n,m.get('title'),[(p['name'],p['long_name']) for p in m['parameters']],m['start_time'][:10],m['end_time'][:10],[round(x,2) for x in m['bbox']])
        except Exception as e: print('LIVE geo',n,repr(e)[:100])
teil('geo',spart3)
# j) GBIF Gruppen, l) Bodenbewegung, b) LDBV-Dienste
def gbif():
    for n,k in (('Voegel',212),('Saeuger',359),('Tagfalter und Falter',797),('Gefaesspflanzen',7707728),('Pilze',5),('Amphibien',131),('Reptilien',358)):
        j=json.loads(get(f'https://api.gbif.org/v1/occurrence/search?geoDistance=47.6701,11.854,5km&taxonKey={k}&limit=0&facet=speciesKey&facetLimit=5000')); print('LIVE gbif',n,j['count'],'Meldungen',len(j['facets'][0]['counts']) if j['facets'] else 0,'Arten',flush=True)
teil('gbif',gbif)
