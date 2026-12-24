import urllib.request,urllib.parse,os
os.makedirs('daten',exist_ok=True)
p=urllib.parse.quote('11.854,47.6701|11.85231,47.67736|11.7705,47.6886')
for f in ('geojson','gpx'):
    u=f'https://brouter.de/brouter?lonlats={p}&profile=hiking-mountain&alternativeidx=0&format={f}'
    b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=90).read(); open('daten/w35.'+f,'wb').write(b); print('LIVE',f,len(b))
