import os,json,urllib.request,urllib.parse,io,zipfile,re,time,urllib.error,http.cookiejar
os.makedirs('daten/swot',exist_ok=True)
TOKEN=os.environ.get('EARTHDATA_TOKEN','').strip()
class K(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
OP=urllib.request.build_opener(K,urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
def nasa(u):
    for _ in range(10):
        H={'User-Agent':'alpenexperte'}
        if 'earthdata' in u and 'cloudfront' not in u and 'X-Amz' not in u: H['Authorization']='Bearer '+TOKEN
        try: return OP.open(urllib.request.Request(u,headers=H),timeout=300).read()
        except urllib.error.HTTPError as e:
            if e.code in(301,302,303,307,308): u=urllib.parse.urljoin(u,e.headers['Location']); continue
            print('NASA',e.code,u[:100],e.read()[:200]); raise
import shapefile
S='https://cmr.earthdata.nasa.gov/search/granules.json?short_name=SWOT_L2_HR_LakeSP_D&point=11.887,47.663&page_size=200&sort_key=-start_date&options[producer_granule_id][pattern]=true&producer_granule_id=*Prior*'
j=json.load(urllib.request.urlopen(S,timeout=60)); E=j['feed']['entry']; ges={}; n=0; stand={}
for e in E:
    p=e['title'].split('_')[6]; stand[p]=stand.get(p,0)+1
print('LIVE paesse',stand)
fertig=set()
for e in E:
    p=e['title'].split('_')[6]
    if p in fertig: continue
    fertig.add(p)
    u=[l['href'] for l in e['links'] if l['href'].endswith('.zip') and l['href'].startswith('https')][0]
    z=zipfile.ZipFile(io.BytesIO(nasa(u))); nn=[x[:-4] for x in z.namelist() if x.endswith('.shp')][0]
    r=shapefile.Reader(shp=io.BytesIO(z.read(nn+'.shp')),dbf=io.BytesIO(z.read(nn+'.dbf')),shx=io.BytesIO(z.read(nn+'.shx')),encoding='latin1',encodingErrors='replace'); f=[x[0] for x in r.fields[1:]]
    if n==0: print('LIVE felder',f)
    n+=1; la=[]; 
    for rec in r.records():
        d=dict(zip(f,rec))
        try: lo,l=float(d.get('p_lon')),float(d.get('p_lat'))
        except Exception: continue
        la.append((l,lo))
        if 47.50<l<47.82 and 11.60<lo<12.15: ges.setdefault(str(d['lake_id']),[]).append((p,round(l,4),round(lo,4),d.get('lake_name'),d.get('p_ref_area'),d.get('wse'),d.get('wse_u'),d.get('area_total'),d.get('quality_f'),d.get('partial_f'),d.get('p_ref_wse')))
    print('LIVE pass',p,e['title'][26:],len(la),'lat',round(min(x[0] for x in la),1),round(max(x[0] for x in la),1),'Treffer',len(ges),flush=True)
for k,v in ges.items(): print('LIVE see',k,v)
json.dump(ges,open('daten/swot/seen.json','w'),default=str)
for k in ges:
    u=f'https://soto.podaac.earthdatacloud.nasa.gov/hydrocron/v1/timeseries?feature=PriorLake&feature_id={k}&start_time=2023-01-01T00:00:00Z&end_time=2026-12-24T00:00:00Z&fields=lake_id,time_str,wse,wse_u,wse_std,area_total,quality_f,partial_f,xovr_cal_q,ice_clim_f,dark_frac,pass_id,cycle_id,crid,collection_shortname&output=csv'
    try: q=json.load(urllib.request.urlopen(u,timeout=60)); open(f'daten/swot/{k}.csv','w').write(q['results']['csv']); print('LIVE hydrocron',k,q.get('hits'))
    except Exception as x: print('LIVE hydrocron',k,x)
