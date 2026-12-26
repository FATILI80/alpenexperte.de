import requests,re
B='https://alpenexperte.de/'; n=0
for u in ['','content/daten/index.html','content/methodik/index.html','content/sternenhimmel/index.html','restaurants.html','huetten.html','kontakt.html','content/winter/index.html','content/satellit/index.html','js/winter-rechner.js?v=20261226w','js/wz/prognose.js?v=20261226w']:
    r=requests.get(B+u,timeout=30); r.encoding='utf8'; t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>','',r.text) if not u.startswith('js') else r.text
    print('LIVE',r.status_code,u,re.findall(r'.{25}\b(?:[Ww]ir|[Uu]nsere?[mnrs]?)\b.{20}',re.sub('<[^>]+>',' ',t))[:3])
