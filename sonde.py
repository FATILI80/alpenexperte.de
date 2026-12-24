# Dokumente/Verzeichnisse, die JavaScript brauchen, plus SWOT-See-Nummern
import os,json,urllib.request,urllib.parse,io,zipfile,re,time,urllib.error
os.makedirs('daten/d',exist_ok=True)
TOKEN=os.environ.get('EARTHDATA_TOKEN','').strip()
import http.cookiejar
class K(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
OP=urllib.request.build_opener(K,urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
def nasa(u):
    for _ in range(10):
        H={'User-Agent':'alpenexperte'}; 
        if 'earthdata' in u and 'cloudfront' not in u and 'X-Amz' not in u: H['Authorization']='Bearer '+TOKEN
        try: return OP.open(urllib.request.Request(u,headers=H),timeout=300).read()
        except urllib.error.HTTPError as e:
            if e.code in(301,302,303,307,308): u=urllib.parse.urljoin(u,e.headers['Location']); continue
            print('NASA',e.code,u[:100],e.read()[:200]); raise
import shapefile
from datetime import datetime
S='https://cmr.earthdata.nasa.gov/search/granules.json?short_name=SWOT_L2_HR_LakeSP_D&point=11.887,47.663&page_size=60&sort_key=-start_date&options[producer_granule_id][pattern]=true&producer_granule_id=*Prior*'
try:
    j=json.load(urllib.request.urlopen(S,timeout=60)); E=j['feed']['entry']; print('LIVE swot',len(E),[e['title'] for e in E[:8]])
    ges={}
    paesse=set()
    for e in E:
        p=e['title'].split('_')[6]
        if p in paesse: continue
        paesse.add(p); u=[l['href'] for l in e['links'] if l['href'].endswith('.zip') and l['href'].startswith('https')][0]
        z=zipfile.ZipFile(io.BytesIO(nasa(u))); n=[x[:-4] for x in z.namelist() if x.endswith('.shp')][0]
        r=shapefile.Reader(shp=io.BytesIO(z.read(n+'.shp')),dbf=io.BytesIO(z.read(n+'.dbf')),shx=io.BytesIO(z.read(n+'.shx'))); f=[x[0] for x in r.fields[1:]]
        if not ges: print('LIVE felder',f)
        for rec in r.records():
            d=dict(zip(f,rec)); 
            try: lo,la=float(d.get('p_lon')),float(d.get('p_lat'))
            except Exception: continue
            if 47.55<la<47.80 and 11.60<lo<12.10: ges.setdefault(d['lake_id'],[]).append((p,e['title'][-45:-22],round(la,4),round(lo,4),d.get('lake_name'),d.get('p_ref_area'),d.get('wse'),d.get('wse_u'),d.get('area_total'),d.get('quality_f'),d.get('partial_f'),d.get('p_ref_wse')))
        print('LIVE pass',p,e['title'],len(ges),flush=True)
    for k,v in ges.items(): print('LIVE see',k,v)
    json.dump(ges,open('daten/d/swot_seen.json','w'),default=str)
    for k in ges:
        u=f'https://soto.podaac.earthdatacloud.nasa.gov/hydrocron/v1/timeseries?feature=PriorLake&feature_id={k}&start_time=2023-01-01T00:00:00Z&end_time=2026-12-24T00:00:00Z&fields=lake_id,time_str,wse,wse_u,wse_std,area_total,quality_f,partial_f,xovr_cal_q,ice_clim_f,dark_frac,pass_id,cycle_id,crid&output=csv'
        try: q=json.load(urllib.request.urlopen(u,timeout=60)); open(f'daten/d/swot_{k}.csv','w').write(q['results']['csv']); print('LIVE hydrocron',k,q.get('hits'))
        except Exception as x: print('LIVE hydrocron',k,x)
except Exception as x: print('LIVE swot FEHLER',repr(x)[:500])
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(locale='de-DE',viewport={'width':1300,'height':1800})
    for k,u in {'ldbv_download':'https://geodaten.bayern.de/opengeodata/OpenDataProdukte.html','ldbv_dienste':'https://geodaten.bayern.de/opengeodata/OpenDataServices.html','ldbv_wege':'https://geodaten.bayern.de/opengeodata/OpenDataDetail.html?pn=freizeitwege','ldbv_start':'https://geodaten.bayern.de/opengeodata/','unfall':'https://unfallatlas.statistikportal.de/','unfall_od':'https://unfallatlas.statistikportal.de/_opendata2024.html','bbd':'https://bodenbewegungsdienst.bgr.de/','egms_doc':'https://land.copernicus.eu/en/products/european-ground-motion-service','hrsi':'https://land.copernicus.eu/en/products/snow','hrvpp':'https://land.copernicus.eu/en/products/vegetation','baysis_od':'https://www.baysis.bayern.de/internet/geodaten/index.html','baysis_svz':'https://www.baysis.bayern.de/internet/verdat/svz/kennwerte/index.html','lwf':'https://www.lwf.bayern.de/boden-klima/umweltmonitoring/index.php','wendel_wetter':'https://www.wendelstein-observatorium.de/','gan':'https://globeatnight.org/maps-data/','euclid':'https://www.cosmos.esa.int/web/euclid/euclid-dr1','bcloud':'https://bayerncloud.digital/','digitize':'https://content.digitizetheplanet.org/','ufz':'https://www.ufz.de/index.php?de=37937'}.items():
        try:
            g=c.new_page(); g.goto(u,wait_until='load',timeout=60000); g.wait_for_timeout(5000); t=g.inner_text('body'); L=g.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.innerText.trim().slice(0,80)+' | '+a.href)"); open(f'daten/d/{k}.txt','w').write(t+'\n\n#LINKS\n'+'\n'.join(L)); print('LIVE seite',k,len(t),len(L),flush=True); g.close()
        except Exception as x: print('LIVE seite',k,'FEHLER',str(x)[:150],flush=True)
    b.close()
