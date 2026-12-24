import urllib.request
def h(u):
    r=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40); return r.status,r.read().decode()
s,b=h('/content/advent/index.html'); print('LIVE advent',s,'sind vorbei' in b,'alt noch da:',[x for x in('19./20. Dezember','5./6.','Termine</title>') if x in b])
s,b=h('/suche.html'); print('LIVE suche',s,'v=20261224' in b)
s,b=h('/js/suche-index.json?v=20261224'); print('LIVE index',s,'Weihnachtsmärkte 2026 am' in b)
