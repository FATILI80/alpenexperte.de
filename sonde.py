import requests,json
B='https://alpenexperte.de/api/'
r=requests.get(B+'wetter?latitude=46.4983,47.2692&longitude=11.3548,11.4041&hourly=pressure_msl&forecast_days=4&timezone=Europe%2FBerlin').json()
for x in (r if isinstance(r,list) else [r]): h=x.get('hourly',{}); print('LIVE',x.get('ort'),x.get('laeufe'),len(h.get('time',[])),h.get('time',[])[:2],h.get('pressure_msl',[])[:80])
r=requests.get(B+'firstalm').json(); print('LIVE FA',{k:(v if not isinstance(v,list) else (len(v),v[-3:])) for k,v in r.items()})
u='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/precipitation/now/'
t=requests.get(u).text; import re; L=re.findall(r'href="([^"]*_(\d{5})_now[^"]*)".*?(\d\d-\w{3}-\d{4} \d\d:\d\d)',t); print('LIVE DWD now',len(L),L[:1])
