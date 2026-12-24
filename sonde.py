import urllib.request as u,urllib.parse as p,json,os
os.makedirs('daten',exist_ok=True)
H=[54061,53910,58001,59774,62956,65378,67301,11767,72607,75097,3179,746,4427,6686,8886,27989,24436,25336,25930,26311,26727,27366,32349,33579,34444,30324,21421,25428,17702,17847,17499,17573,17608,17531,17851,36850,37826,31681,24608,28360,49669,57632,50583,69673,72105,91262,102098,100453,95947,97649,97278,113963,113881,1067,107315,677,37279,15863,14576,5447,9640]
L=','.join(map(str,H))
def q(s):
    b=p.urlencode({'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'json','QUERY':s}).encode()
    for U in('https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync','https://tapvizier.u-strasbg.fr/TAPVizieR/tap/sync'):
        try:return json.loads(u.urlopen(u.Request(U,b,{'User-Agent':'alpenexperte.de'}),timeout=90).read())
        except Exception as e: print('LIVE',U,repr(e)[:150],flush=True)
a=q(f'SELECT HIP,Plx,e_Plx FROM "I/311/hip2" WHERE HIP IN ({L})');b=q(f'SELECT HIP,Vmag,"B-V",SpType,RAICRS,DEICRS FROM "I/239/hip_main" WHERE HIP IN ({L})')
json.dump({'hip2':a,'main':b},open('daten/hip.json','w'));print('LIVE',len(a['data']),len(b['data']),a['data'][:2],b['data'][:2])
