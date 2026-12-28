import requests,time,re
H={'User-Agent':'Mozilla/5.0'}
for u in ['/api/messwerte','/api/wetter?reihe=messwerte','/api/lawine','/api/heute']:
    for k in range(2):
        t=time.time()
        try: r=requests.get('https://alpenexperte.de'+u,headers=H,timeout=60); print('LIVE',u,r.status_code,round(time.time()-t,1),r.headers.get('cache-control'),r.headers.get('x-vercel-cache'),r.headers.get('age'),r.text[:300].replace('\n',' '))
        except Exception as e: print('LIVE',u,e)
