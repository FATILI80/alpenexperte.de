import urllib.request
g=lambda u:urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
for u in ('/about.html','/','/gravel.html','/huetten.html','/content/winter/firstalm-rodelbahn.html'):
    t=g(u); print('LIVE',u,[w for w in ('meiner Frau','Ich heiße','Ich bin Kellner','Über mich','Euer Fatih','jobTitle','lebt und arbeitet','Steckenpferd') if w in t],'Extra-Service' in t)
