import urllib.request,os
os.makedirs('daten',exist_ok=True);open('daten/ok.txt','w').write('ok')
for u in ('/content/daten/index.html',):
    t=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'alpenexperte Pruefung'}),timeout=60).read().decode(); print('LIVE',u,'15. April' in t,len(t))
