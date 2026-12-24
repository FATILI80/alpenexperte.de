import urllib.request,urllib.parse,json,os,time
os.makedirs('daten/n11',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Datenauswertung'}
def get(u,t=300): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
B='https://dataset.api.hub.geosphere.at/v1/timeseries/historical/apolis-v2-1d-100m'
m=json.loads(get(B+'/metadata',60)); print('LIVE meta',m['start_time'],m['end_time'],m.get('license'),m.get('citation'),str(m)[:300])
P={'firstalm':(47.6701,11.8540),'spitzingsee_ort':(47.6660,11.8900),'brecherspitz':(47.6790,11.8725),'rotwand':(47.6514,11.9314),'freudenreichalm':(47.6790,11.8560),'schliersee':(47.7360,11.8600),'untere_firstalm':(47.6640,11.8660)}
for n,(la,lo) in P.items():
    try:
        b=get(B+f'?parameters=SSD,RSSD,DIR_real&start=2012-06-11&end=2026-12-22&lat_lon={la},{lo}&output_format=csv'); open(f'daten/n11/apolis_{n}.csv','wb').write(b); L=b.decode().splitlines(); print('LIVE',n,len(L),L[0],L[1],L[-1],flush=True)
    except Exception as e: print('LIVE',n,repr(e)[:150], getattr(e,'read',lambda:b'')()[:200],flush=True)
    time.sleep(2)
