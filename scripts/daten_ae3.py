import re, urllib.request
B = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'alpenexperte.de'}), timeout=120).read().decode('latin-1')
for p in ('10_minutes/air_temperature/now/', '10_minutes/air_temperature/recent/', '10_minutes/solar/now/', '10_minutes/solar/recent/', '10_minutes/precipitation/now/'):
    idx = get(B + p); a = re.findall(r'href="([^"]+\.zip)"', idx); print(p, len(a), a[:2], [x for x in a if '2738' in x or '4617' in x])
    m = re.search(r'2738[^\n]{0,120}', idx); print('  ', m.group(0) if m else None)
