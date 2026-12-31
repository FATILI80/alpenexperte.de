import requests,datetime as d
j=requests.get('https://alpenexperte.de/api/jetzt?karte=1&x=3',timeout=60).json(); print('LIVE',d.datetime.fromtimestamp(j['gemessen_bis']+3600,d.timezone.utc).strftime('%H:%M'),[(d.datetime.fromtimestamp(t+3600,d.timezone.utc).strftime('%H:%M'),a) for t,a in zip(j['zeiten'],j['alm'])][9:])
z=requests.get('https://alpenexperte.de/api/firstalm',timeout=60).json()['zehn'][-6:]; print('LIVE',z)
b=requests.get('https://alpenexperte.de/api/brecherspitz',timeout=60).json(); print('LIVE',b['temperatur'][:2],b['wind'][:2])
