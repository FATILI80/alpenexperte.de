import urllib.request as u,time
g=lambda x:u.urlopen(u.Request('https://alpenexperte.de/'+x+'?x=%d'%time.time(),headers={'User-Agent':'alpenexperte Pruefung'}),timeout=40).read().decode()
for f in ('content/skigebiete/index.html','content/winter/lawinenkunde-grundlagen.html','haftungsausschluss.html','produktvergleich.html'):
    s=g(f);print('LIVE',f,s.count('id="navToggle"'),s.count('/js/main.js'))
s=g('index.html');print('LIVE Start','>alpenexperte.de</h1>' in s,'63 Tourenseiten' in s,'weihnachtsgruss' in s)
