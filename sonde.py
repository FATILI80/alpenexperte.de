import urllib.request as u, json, time
H={'User-Agent':'alpenexperte Pruefung'}
g=lambda x:u.urlopen(u.Request(x,headers=H),timeout=40).read().decode()
s=g('https://alpenexperte.de/wetter-webcams.html?x=%d'%time.time())
print('LIVE neu:', 'kein nennenswerter Niederschlag' in s,'alt weg:','repeat(7,1fr)' not in s,'Regen Karte:','snowfall_sum,rain_sum&forecast_days=3' in s, flush=True)
for n,e,h in((47.6701,11.854,1375),(47.6497,11.9283,1884),(47.736,11.86,784)):
    d=json.loads(g(f'https://alpenexperte.de/api/wetter?latitude={n}&longitude={e}&elevation={h}&daily=snowfall_sum,rain_sum,temperature_2m_max,temperature_2m_min&forecast_days=7&timezone=Europe%2FBerlin'))
    print('LIVE',d['ort'],d['erzeugt'],json.dumps(d['daily']),flush=True)
