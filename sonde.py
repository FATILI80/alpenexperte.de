import urllib.request
g=lambda u:urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'})).read().decode()
t=g('/content/winter/rodeln-familie.html'); print('LIVE rodeln','keinen Anfängerhang' in t,'nur an der Talstation' in t,'Familienabfahrt' in t,'karwendel-urlaub' in t)
t=g('/content/skigebiete/index.html'); print('LIVE ski','täglich bis 19 Uhr' in t,'mountvacation' in t); print('LIVE fehlerbuch','Riederstein' in g('/content/methodik/index.html'))
