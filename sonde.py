import urllib.request as u
for q in ['latitude=47.6701&longitude=11.854&hourly=temperature_2m,snowfall&daily=snowfall_sum&forecast_days=7&timezone=Europe%2FBerlin','lat=47.6701&lon=11.854']:
    try:
        r=u.urlopen(u.Request('https://alpenexperte.de/api/wetter?'+q,headers={'User-Agent':'Mozilla/5.0'}),timeout=25);print('LIVE wetter',r.status,r.read()[:160])
    except Exception as e: print('LIVE wetter',e,q[:20])
