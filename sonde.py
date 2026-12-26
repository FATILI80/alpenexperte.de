import requests
r=requests.get('https://alpenexperte.de/api/firstalm').json(); print('LIVE',len(r['zehn']),r['zehn'][-2:],r['tage'][-3:])
