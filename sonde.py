import urllib.request as u,time
s=u.urlopen(u.Request('https://alpenexperte.de/content/daten/index.html?x=%d'%time.time(),headers={'User-Agent':'alpenexperte Pruefung'}),timeout=40).read().decode()
print('LIVE',[x in s for x in('4 bis 12 von 100 Nächten','40 Sturmnächten','Für einen langen Trend an der Alm')])
