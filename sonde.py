import requests,os,json
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
U={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
for n,la,lo in (('Kala Alm',47.5671406,12.0914573),('Gasthof Schneeberg',47.5753,12.0795),('Pendling Gipfel',47.5779,12.1127)):
    for u,p in (('https://voibos.rechenraum.com/voibos/voibos',{'name':'hoehenservice','Koordinate':f'{la},{lo}','CRS':'4326'}),('https://voibos.rechenraum.com/voibos/voibos',{'name':'hoehenservice','Koordinate':f'{lo},{la}','CRS':'4326'}),('https://api.opentopodata.org/v1/eudem25m',{'locations':f'{la},{lo}'}),('https://api.open-meteo.com/v1/elevation',{'latitude':la,'longitude':lo})):
        try: r=requests.get(u,params=p,headers=U,timeout=40); print('LIVE',n,u.split('/')[2],r.status_code,r.text[:260].replace('\n',' '))
        except Exception as e: print('LIVE !!',n,u.split('/')[2],type(e).__name__)
