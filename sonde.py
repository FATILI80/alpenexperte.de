import urllib.request
for u in ('https://alpenexperte.de/api/brecherspitz?x=771','https://alpenexperte.de/api/firstalm?x=771'):
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=40).read().decode(); print('LIVE',u[28:40],t[:1500].replace('\n',' '))
