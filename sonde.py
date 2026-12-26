import requests
for u in ['/gibtesnicht.html','/content/quatsch/','/ueber-uns','/content/vorschau/heute.html','/','/datenschutz.html']:
    r=requests.get('https://alpenexperte.de'+u); r.encoding='utf8'; print('LIVE',u,r.status_code,r.url,r.text[r.text.find('<title>')+7:][:45])
r=requests.get('https://alpenexperte.de/api/firstalm').json(); print('LIVE Station',len(r['zehn']))
