import requests
for p in ('','neuigkeiten.html','wetter-webcams.html'):
    r=requests.get('https://alpenexperte.de/'+p+'?y=7',timeout=40); print('LIVE',p,r.status_code,'Regenradar und Schneekarte' in r.content.decode())
