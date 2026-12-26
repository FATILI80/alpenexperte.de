import requests
B='https://alpenexperte.de'
for u,j,n in [('/','aus 1.375 m Höhe am Spitzingsee','Extra-Service'),('/impressum.html','lebt und arbeitet auf der Oberen Firstalm','xxxx'),('/about.html','unabhängiges, privates Projekt','Extra-Service'),('/huetten.html','aus 1.375 m Höhe','Aus erster Hand von'),('/content/daten/index.html','nur für Forschung','Kurz gesagt'),('/content/wandern/mit-hund.html','Das gilt','Kurz gesagt'),('/content/satellit/index.html','Meteosat','Kurz gesagt')]:
    r=requests.get(B+u); r.encoding='utf8'; print('LIVE',u,r.status_code,j in r.text,'alt weg:',n not in r.text)
