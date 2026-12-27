import requests,json,re,time
H={'User-Agent':'Mozilla/5.0 (alpenexperte.de, Datenpruefung)'}
def g(u,n=300,**k):
    try:
        t=time.time(); r=requests.get(u,headers=H,timeout=60,**k); print('LIVE ##',r.status_code,len(r.content),r.headers.get('last-modified'),u[:150],f'{time.time()-t:.1f}s'); return r
    except Exception as e: print('LIVE ##',u[:120],repr(e)[:100])
# Starlink live
r=g('https://alpenexperte.de/api/tle?gruppe=neu'); j=r.json(); print('LIVE neu',j['ok'],j['anzahl'],[ (t['name'],t['n'],t['hoehe'],t['laenge']) for t in j['tle']],j['starts'])
r=g('https://alpenexperte.de/api/tle?gruppe=hell'); j=r.json(); print('LIVE hell',j['ok'],j['anzahl'])
r=g('https://alpenexperte.de/api/firstalm'); j=r.json(); print('LIVE Firstalm zehn',len(j['zehn']))
# IGRA
r=g('https://www.ncei.noaa.gov/pub/data/igra/igra2-station-list.txt'); 
if r is not None and r.ok:
    for l in r.text.split('\n'):
        if l.startswith(('GMM000108','GMM000109','AUM00011120','AUM000111')): print('LIVE',l)
for u in ['https://www.ncei.noaa.gov/pub/data/igra/derived/derived-por/GMM00010868-drvd.txt.zip','https://www.ncei.noaa.gov/pub/data/igra/data/data-por/GMM00010868-data.txt.zip']:
    try: r=requests.head(u,headers=H,timeout=40,allow_redirects=True); print('LIVE HEAD',r.status_code,r.headers.get('content-length'),r.headers.get('last-modified'),u)
    except Exception as e: print('LIVE',u,repr(e)[:80])
# EAWS Archiv
for d in ['2019-01-10','2020-01-15','2021-01-15','2021-12-15','2022-01-15','2023-01-15','2024-01-15','2025-01-15','2026-01-15','2026-12-26']:
    for s in ('DE-BY.json',):
        try: r=requests.get(f'https://static.avalanche.report/eaws_bulletins/{d}/{d}-{s}',headers=H,timeout=30); print('LIVE EAWS',d,r.status_code,len(r.content))
        except Exception as e: print('LIVE',d,repr(e)[:80])
    try: r=requests.get(f'https://static.avalanche.report/eaws_bulletins/{d}/{d}.ratings.json',headers=H,timeout=30); print('LIVE  ratings',d,r.status_code,len(r.content), [k for k in (r.json().get('maxDangerRatings',{}) if r.ok else {}) if k.startswith('DE-BY')][:12])
    except Exception as e: print('LIVE',d,repr(e)[:80])
# BfS
W='https://www.imis.bfs.de/ogc/opendata/ows'
r=g(W+'?service=WFS&version=1.1.0&request=GetFeature&typeName=opendata:odlinfo_odl_1h_latest&outputFormat=application/json')
if r is not None and r.ok:
    F=r.json()['features']; import math
    def km(a): return math.hypot((a[0]-11.8544)*74.9,(a[1]-47.6701)*111.2)
    F.sort(key=lambda f:km(f['geometry']['coordinates'])); 
    for f in F[:8]: p=f['properties']; print('LIVE ODL',round(km(f['geometry']['coordinates']),1),{k:p.get(k) for k in ('id','kenn','name','site_status_text','value','unit','height_above_sea','start_measure')})
r=g(W+'?service=WFS&version=1.1.0&request=GetCapabilities')
if r is not None and r.ok: print('LIVE',re.findall(r'<Name>(opendata:[^<]*odl[^<]*)</Name>',r.text)); print('LIVE',re.findall(r'<ows:AccessConstraints>[^<]*',r.text)[:2],re.findall(r'<ows:Fees>[^<]*',r.text)[:2])
