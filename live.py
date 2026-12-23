import urllib.request,re,json
def g(u):
    r=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'alpenexperte.de Test'}),timeout=60); return r.status,r.headers.get('x-vercel-cache'),r.read().decode()
s,c,b=g('/api/wetter?latitude=47.6701&longitude=11.854&elevation=1375&current=temperature_2m,weather_code,wind_gusts_10m&daily=temperature_2m_max,rain_sum,snowfall_sum,wind_gusts_10m_max,precipitation_probability_max&forecast_days=5'); print('LIVE',s,c,b)
for u in ['/','/wetter-webcams.html','/content/winter/index.html','/content/sternenhimmel/index.html','/gravel.html','/content/heute/index.html','/content/werkzeuge/index.html']:
    h=g(u)[2]; js=[x if x.startswith('/') else '/'+x for x in re.findall(r'src="(/?js/[^"]+)"',h)]; n=sum('api.open-meteo' in g(j)[2] for j in set(js) if 'vendor' not in j); print('LIVE',u,'Open-Meteo in HTML',h.count('api.open-meteo'),'in JS',n)
j=json.loads(g('/api/messlog')[2]); print('LIVE messlog',{k:len(v) for k,v in j.items() if isinstance(v,list)},j['temp'][-1])
