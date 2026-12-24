import urllib.request,os
os.makedirs('daten',exist_ok=True);open('daten/ok.txt','w').write('ok')
for u in ('/content/wandern/index.html','/gravel.html','/index.html','/neuigkeiten.html'):
    t=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'alpenexperte Pruefung'}),timeout=60).read().decode(); print('LIVE',u,'Kasten',t.count('id="tagesuhr"'),'Neu-Eintrag',t.count('#tagesuhr'),'Gruss','GRUSS-START' in t)
