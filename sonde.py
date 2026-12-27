import requests,os
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
for u in ('/content/vorschau/forschung.html','/data/reihen/rechenweg.txt','/data/reihen/datapackage.json','/data/reihen/pflanzen-jahreswerte.csv'):
    r=requests.get('https://alpenexperte.de'+u,timeout=40); print('LIVE',u,r.status_code,len(r.content),r.headers.get('content-type'),'overflow-wrap:anywhere' in r.text)
