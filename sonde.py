import urllib.request,re,json
def g(u,b=False,t=40):
    try:
        d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de sonde'}),timeout=t).read();return d if b else d.decode('utf8','replace')
    except Exception as e: return b'' if b else 'ERR %s'%e
B='https://opendata.dwd.de/weather/'
def ls(u): return [x for x in re.findall(r'href="([^"?][^"]*)"',g(u)) if not x.startswith('..')]
def baum(u,t):
    l=ls(B+u); print('  '*(5-t)+u,len(l),l[:6],l[-2:])
    if t:
        for x in ([y for y in l if y.endswith('/')])[:(14 if t>=4 else 2)]: baum(u+x,t-1)
baum('nwp/snow4/',2)
print('v1',ls(B+'nwp/v1/'))
for m in ls(B+'nwp/v1/'):
    if m.endswith('/'): baum('nwp/v1/'+m,3)
print('webcam',ls(B+'webcam/')[:40]); print('sat',ls(B+'satellite/')[:40]); print('crowd',ls(B+'crowdsourcing/')[:20])
for u in ['radar/composite/hymecng/','radar/composite/rv/','radar/composite/hg/','radar/composite/rs/','radar/radvor/']: l=ls(B+u); print(u,len(l),l[:2],l[-2:])
print(g('https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=3000&format=plain')[:1500])
