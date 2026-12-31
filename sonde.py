import requests,re,html,json
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def g(u):
    try: r=requests.get(u,headers=H,timeout=40); return r.status_code,r
    except Exception as e: return 0,None
for a in ('firstalm','dwd','brecherspitz','jetzt','wetter?spanne=1'):
    c,r=g('https://alpenexperte.de/api/'+a); print('LIVE',a,c,r.text[:1500] if r else '')
for u in ('https://opendata.dwd.de/weather/text_forecasts/html/VHDL13_DWMG_LATEST_html','https://opendata.dwd.de/weather/text_forecasts/txt/','https://opendata.dwd.de/weather/text_forecasts/html/VHDL54_DWMG_LATEST_html','https://opendata.dwd.de/weather/text_forecasts/html/VHDL50_DWMG_LATEST_html'):
    c,r=g(u); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',r.content.decode('latin-1')))) if r else ''; print('LIVE T',c,u[-34:],t[:1800] if 'txt/' not in u else t[:200])
c,r=g('https://api.brightsky.dev/current_weather?lat=47.70&lon=11.87'); print('LIVE bs',c,r.text[:700] if r else '')
c,r=g('https://api.brightsky.dev/radar?lat=47.683&lon=11.86&distance=8000&format=plain'); 
if c==200:
    j=r.json()['radar']; print('LIVE radar',[(x['timestamp'][5:16],max(max(z) for z in x['precipitation_5'])) for x in j][::3])
else: print('LIVE radar',c)
c,r=g('https://api.brightsky.dev/weather?lat=47.68&lon=11.86&date=2026-12-31&max_dist=25000')
if c==200:
    j=r.json(); S={s['id']:(s['station_name'],s['distance'],s['observation_type']) for s in j['sources']}
    for w in j['weather'][5:18]: print('LIVE w',w['timestamp'][8:16],w['precipitation'],w['temperature'],w['wind_direction'],w['wind_speed'],w['condition'],S[w['source_id']])
