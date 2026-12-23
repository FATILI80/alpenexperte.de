import urllib.request,re,json
def g(u,b=False,t=40):
    try:
        d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de sonde'}),timeout=t).read();return d if b else d.decode('utf8','replace')
    except Exception as e: return b'' if b else 'ERR %s'%e
B='https://opendata.dwd.de/weather/'
def ls(u): return [x for x in re.findall(r'href="([^"?][^"]*)"',g(u)) if not x.startswith('..')]
print(ls(B+'nwp/v1/m/'))
for m in ['icon-d2','icon-d2-ruc','icon-eu','icon-art-eu','icon-art','icon-d2-eps']:
    P=ls(B+f'nwp/v1/m/{m}/p/'); print('###',m,len(P),' '.join(P))
def kette(u,n=7):
    for _ in range(n):
        l=ls(u); print('   ',u.replace(B,''),len(l),l[:3],l[-3:])
        d=[x for x in l if x.endswith('/')]
        if not d: break
        u+=d[-1]
for m,p in [('icon-d2','SNOWLMT'),('icon-d2','H_SNOW'),('icon-d2','TOT_PREC'),('icon-eu','T_2M'),('icon-art-eu',None),('icon-d2-ruc','TOT_PREC'),('icon-d2','VMAX_10M')]:
    b=B+f'nwp/v1/m/{m}/p/'; 
    if not p: p=ls(b)[0].strip('/')
    print('--',m,p); kette(b+p+'/')
r=urllib.request.urlopen(B+'nwp/snow4/grid/snow4_grid_germany.dat.bz2').read()
import bz2; t=bz2.decompress(r); print('SNOW4',len(t),t[:900])
for d in ['gdn','gwn','obdn','obwn']: print(d,ls(B+f'nwp/snow4/{d}/'))
import io,zipfile
n=ls(B+'nwp/snow4/gdn/')[-1]; z=zipfile.ZipFile(io.BytesIO(g(B+'nwp/snow4/gdn/'+n,True)))
for i in z.infolist()[:6]: print(i.filename,i.file_size, z.read(i)[:700])
kette(B+'satellite/clouds/',4);kette(B+'satellite/radiation/',4)
print(re.search(r'"/radar".{0,3500}',g('https://api.brightsky.dev/openapi.json')).group(0))
