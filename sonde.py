import requests,re
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
T={'wetter-webcams.html':['75 Jahre Bergwetter an einem Ort','content/methodik/index.html#guete'],'content/freizeit/index.html':['08026 922786','für Tagesgäste offen'],'content/regional/index.html':['für Tagesgäste offen'],'content/schliersee/index.html':['08026 922786','für Tagesgäste offen'],'huetten.html':['in 4 bis 5 Minuten'],'content/methodik/index.html':['08026 922786']}
for p,W in T.items():
    r=requests.get('https://alpenexperte.de/'+p,headers=H,timeout=40); print('LIVE',r.status_code,p,[(w[:30],w in r.text) for w in W],'4640' in re.sub(r'<script.*?</script>','',r.text,flags=re.S))
r=requests.get('https://alpenexperte.de/api/wetter?latitude=47.7363&longitude=11.8597&elevation=784&hourly=temperature_2m,precipitation,snowfall,weather_code,cloud_cover,wind_gusts_10m&forecast_days=2',headers=H,timeout=40); j=r.json(); h=j['hourly']; print('LIVE API',r.status_code,j.get('ort'),j.get('erzeugt'),h['time'][0],h['time'][-1],[h['temperature_2m'][i] for i in range(0,48,4)],sum(x is None for x in h['temperature_2m']),sum(x is None for x in h['cloud_cover']),sum(x is None for x in h['snowfall']))
r=requests.get('https://alpenexperte.de/api/seetemp?see=tegernsee',headers=H,timeout=40); print('LIVE SEE',r.status_code,r.text[:160])
