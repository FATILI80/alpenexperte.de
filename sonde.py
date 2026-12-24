import urllib.request as u,urllib.parse as p,json,os,re
os.makedirs('daten',exist_ok=True)
H=[54061,53910,58001,59774,62956,65378,67301,11767,72607,75097,3179,746,4427,6686,8886,27989,24436,25336,25930,26311,26727,27366,32349,33579,34444,30324,21421,25428,17702,17847,17499,17573,17608,17531,17851,36850,37826,31681,24608,28360,49669,57632,50583,69673,72105,91262,102098,100453,95947,97649,97278,113963,113881,1067,107315,677,37279,15863,14576,5447,9640]
L=','.join(map(str,H))
def hol(n,url,data=None):
    try:
        t=u.urlopen(u.Request(url,data,{'User-Agent':'alpenexperte.de'}),timeout=60).read().decode('utf8','replace');open('daten/'+n,'w').write(t);print('LIVE',n,len(t),repr(t[:120]),flush=True)
    except Exception as e: print('LIVE FEHLER',n,repr(e)[:150],flush=True)
for h in('vizier.cfa.harvard.edu','vizier.nao.ac.jp','vizier.cds.unistra.fr'):
    for n,c in(('hip2','-source=I/311/hip2&-out=HIP,Plx,e_Plx'),('main','-source=I/239/hip_main&-out=HIP,Vmag,B-V,SpType')):
        hol(h.split('.')[1]+'_'+n+'.tsv',f'https://{h}/viz-bin/asu-tsv?{c}&-out.max=200&HIP={L}')
b=lambda t,c:p.urlencode({'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'csv','QUERY':f'SELECT {c} FROM {t} WHERE hip_number IN ({L})'}).encode()
hol('nasa_hip2.csv','https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync',b('hipnewcat','hip_number,parallax,parallax_error'))
hol('nasa_main.csv','https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync',b('hipparcos','hip_number,vmag,spect_type,parallax'))
