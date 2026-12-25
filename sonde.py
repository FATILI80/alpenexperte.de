import urllib.request,re,datetime,time
for k in range(12):
    x=urllib.request.urlopen(urllib.request.Request('https://view.eumetsat.int/geoserver/wms?service=WMS&version=1.3.0&request=GetCapabilities&k=%d'%k,headers={'User-Agent':'Mozilla/5.0'}),timeout=90).read().decode('utf8','replace')
    n=datetime.datetime.now(datetime.timezone.utc); o=[]
    for m in re.finditer(r'<Layer[^>]*queryable[^>]*>.*?</Layer>',x,re.S):
        b=m.group(0); q=re.search('<Name>(.*?)</Name>',b)[1]
        if q in('mtg_fd:rgb_geocolour','mtg_fd:li_afa','mtg_fd:rgb_fog'):
            d=re.search(r'<Dimension name="time"[^>]*default="([^"]*)"',b)[1]; o.append(q[7:]+' '+d[11:16]+' alt %.0f'%((n-datetime.datetime.fromisoformat(d.replace('Z','+00:00'))).total_seconds()/60))
    print('LIVE',n.strftime('%H:%M'),o,flush=True); time.sleep(150)
