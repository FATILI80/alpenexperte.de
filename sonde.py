import urllib.request as u
g=lambda x:u.urlopen(u.Request('https://alpenexperte.de/'+x,headers={'User-Agent':'Mozilla/5.0'})).read()
h=g('content/heimweg/index.html').decode();print('LIVE',h.count('href="tel:'),'tel:+498026920246' in h,len(g('downloads/aushang-heimweg.pdf')))
