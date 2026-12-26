import requests,json
B='https://alpenexperte.de/'
for u in ['api/dwd','api/warnungen','api/lawine','api/rodel','api/messlog','api/blick','api/jetzt','api/schnee']:
    r=requests.get(B+u,timeout=40); print('LIVE',u,r.status_code,len(r.text),r.text[:1500].replace('\n',' '))
