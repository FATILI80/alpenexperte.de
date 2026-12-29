import requests
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; B='https://alpenexperte.de'
for u in ('/content/tegernsee/index.html','/content/schliersee/index.html'):
    r=requests.get(B+u,headers=H,timeout=40); print('LIVE',r.status_code,u,'scroll-margin-top:122px' in r.text,'Was sich heute noch ausgeht' in r.text,'id="ka-k"' in r.text)
for q in ('latitude=47.7072&longitude=11.7565','latitude=47.7363&longitude=11.8597','latitude=47.6701&longitude=11.854'):
    r=requests.get(B+'/api/wetter?'+q+'&hourly=temperature_2m&forecast_days=1',headers=H,timeout=40); j=r.json(); print('LIVE',r.status_code,j.get('ort'),j.get('erzeugt'))
