import urllib.request,re
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
x=g('https://opendata.dwd.de/weather/radar/konrad3d/KONRAD3D_20261224T050000.xml').decode(); i=x.find('<cells')
for z in x[i:i+26000].splitlines()[:420]: print('LIVE K',z.replace('\t',' ')[:190])
