import requests
B='https://alpenexperte.de/'
for u,k in [('content/warnung/index.html','Regenwarnung für die Terrasse'),('js/warnung.js?v=20261226','Eingeschaltet bis'),('content/faq/index.html','5 € am Tag'),('content/winter/rodeln-familie.html','rodelbahn-hirschberg'),('content/obere-firstalm/index.html','rund 45 Minuten'),('content/uebernachten/index.html','45 Minuten')]:
    r=requests.get(B+u,timeout=30); r.encoding='utf8'; print('LIVE',r.status_code,u,k in r.text)
