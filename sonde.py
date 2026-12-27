import requests
U=['https://arxiv.org/abs/2109.04328', 'https://celestrak.org/', 'https://creativecommons.org/licenses/by/4.0/deed.de', 'https://doi.org/10.1007/s10584-021-03027-x', 'https://lawinenwarndienst.bayern.de/', 'https://opendata.dwd.de/climate_environment/CDC/', 'https://opendata.dwd.de/climate_environment/CDC/grids_germany/return_periods/precipitation/KOSTRA/KOSTRA_DWD_2020/', 'https://www.dwd.de/DE/klimaumwelt/klimaueberwachung/phaenologie/phaenologie_node.html', 'https://www.gkd.bayern.de/', 'https://www.lfu.bayern.de/wasser/klimawandel_wasserhaushalt/auswirkung_auf_wasserhaushalt/hochwasserabfluesse/index.htm', 'https://www.meteoswiss.admin.ch/dam/jcr:57054a03-32b5-4f0c-b0bb-858ce6500c4a/klimawandel_DFIE_v2026.pdf', 'https://www.ncei.noaa.gov/products/weather-balloon/integrated-global-radiosonde-archive']
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
import os; os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
import re
for u in U:
    try: r=S.get(u,timeout=40,stream=True); t=next(r.iter_content(60000),b''); print('LIVE',r.status_code,u[:130],'|',(re.findall(rb'<title[^>]*>([^<]{0,90})',t) or [b''])[0].decode('utf8','replace').strip())
    except Exception as e: print('LIVE FEHLER',u[:120],repr(e)[:80])
