import requests,json
j=requests.get('https://alpenexperte.de/api/firstalm',timeout=40).json(); print('LIVE',[(x['t'][11:16],x['mm']) for x in j['zehn'][-16:]])
for m in ('icon_d2','icon_eu','ecmwf_ifs025','meteofrance_arome_france_hd','gfs_seamless'):
    r=requests.get('https://api.open-meteo.com/v1/forecast',params=dict(latitude=47.6701,longitude=11.854,hourly='precipitation,snowfall,wind_direction_850hPa,wind_speed_850hPa,temperature_850hPa',models=m,timezone='Europe/Berlin',start_date='2026-12-31',end_date='2026-12-31'),timeout=40).json()
    h=r.get('hourly',{}); print('LIVE',m,'mm',h.get('precipitation'),'dir',(h.get('wind_direction_850hPa') or [])[::3],'v',(h.get('wind_speed_850hPa') or [])[::3])
for d in ('2026-12-30','2026-12-31'):
    pass
r=requests.get('https://opendata.dwd.de/weather/text_forecasts/txt/',timeout=40).text
import re
L=sorted(set(re.findall(r'href="([^"]+)"',r)),key=lambda x:x)
c=[x for x in L if 'MG' in x or 'MUC' in x or 'SXDL31' in x or 'AV' in x]; print('LIVE',c[-12:])
x=[y for y in L if y.startswith('SXDL31') or y.startswith('SXDL33')]
for y in x[-2:]:
    t=requests.get('https://opendata.dwd.de/weather/text_forecasts/txt/'+y,timeout=40).content.decode('latin-1'); i=t.find('Alpen'); print('LIVE',y,re.sub(r'\s+',' ',t)[:2600])
