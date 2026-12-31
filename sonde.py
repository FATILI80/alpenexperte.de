import requests,datetime as d
j=requests.get('https://alpenexperte.de/api/jetzt?karte=1&x=4',timeout=60).json(); print('LIVE',d.datetime.fromtimestamp(j['gemessen_bis']+3600,d.timezone.utc).strftime('%H:%M'),[(d.datetime.fromtimestamp(t+3600,d.timezone.utc).strftime('%H:%M'),a) for t,a in zip(j['zeiten'],j['alm'])][9:])
z=requests.get('https://alpenexperte.de/api/firstalm',timeout=60).json()['zehn'][-13:]; print('LIVE',z)
b=requests.get('https://alpenexperte.de/api/brecherspitz',timeout=60).json(); print('LIVE',b['temperatur'][:2],b['wind'][:2],b.get('boe',[])[:2])
for a in ('wetter?latitude=47.6701&longitude=11.854&hourly=precipitation,wind_gusts_10m,temperature_2m&forecast_days=1',):
    h=requests.get('https://alpenexperte.de/api/'+a,timeout=60).json()['hourly']; print('LIVE',[(h['time'][i][11:16],h['precipitation'][i],h['wind_gusts_10m'][i],h['temperature_2m'][i]) for i in range(12,19)])
