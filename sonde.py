import urllib.request as u,time
s=u.urlopen(u.Request('https://alpenexperte.de/content/panorama/index.html?x=%d'%time.time(),headers={'User-Agent':'alpenexperte Pruefung'}),timeout=40).read().decode();print('LIVE','function vollEin' in s,'#pa-voll{' in s)
