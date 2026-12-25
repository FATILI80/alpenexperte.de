import urllib.request
g=lambda u:urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'})).read().decode()
t=g('/content/sternenhimmel/index.html'); print('LIVE stern','terngucker.de' in t,'eidelberg24' in t,'0:13 Uhr' in t,'BBC Sky' in t,'20261226' in t)
print('LIVE js','BAND' in g('/js/himmel-heute.js?v=20261226')); print('LIVE methodik','Andromedagalaxie im Winter' in g('/content/methodik/index.html')); print('LIVE kultur','dewiki' in g('/content/kultur_geschichte/index.html'))
