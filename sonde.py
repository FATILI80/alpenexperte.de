import requests
for u in ['downloads/gpx-wandern-alle.zip','downloads/gpx-gravel-alle.zip']:
    r=requests.get('https://alpenexperte.de/'+u,headers={'User-Agent':'Mozilla/5.0'},timeout=40); print('LIVE',r.status_code,len(r.content),u)
