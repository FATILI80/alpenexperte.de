import urllib.request, os
os.makedirs('dwd/ae', exist_ok=True)
u='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/solar/recent/10minutenwerte_SOLAR_02738_akt.zip'
open('dwd/ae/solar_02738_akt.zip','wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de'}),timeout=120).read()); print('ok')
