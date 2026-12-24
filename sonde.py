import urllib.request
for u in ('https://alpenexperte.de/content/klima/index.html','https://alpenexperte.de/content/methodik/index.html'):
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte Pruefung'}),timeout=60).read().decode(); print('LIVE',u,len(t),'87 cm' in t,'266 cm</title>' in t,'153 Tagen' in t)
import os; os.makedirs('daten',exist_ok=True); open('daten/ok.txt','w').write('ok')
