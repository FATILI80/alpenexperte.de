import requests
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
j=requests.get('https://alpenexperte.de/api/firstalm',headers=H,timeout=40).json(); print('LIVE',{k:(len(v) if isinstance(v,(list,dict)) else v) for k,v in j.items()})
z=j.get('zehn') or []; print('LIVE zehn',len(z),z[:1],z[-2:])
for k,v in j.items():
    if k!='zehn': print('LIVE',k,str(v)[:300])
w=requests.get('https://alpenexperte.de/api/wetter?latitude=47.6701&longitude=11.854&hourly=temperature_2m&forecast_days=1',headers=H,timeout=40).json(); print('LIVE erzeugt',w['erzeugt'],w['laeufe'])
