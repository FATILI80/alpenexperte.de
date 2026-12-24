import urllib.request as u,os
os.makedirs('daten',exist_ok=True)
for n,c in(('hip2','-source=I/311/hip2&-out=HIP,Plx,e_Plx&Hpmag=%3C5.0'),('main','-source=I/239/hip_main&-out=HIP,Vmag,B-V&Vmag=%3C4.7')):
    t=u.urlopen(u.Request('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+c+'&-out.max=5000',headers={'User-Agent':'alpenexperte.de'}),timeout=120).read().decode();open('daten/'+n+'.tsv','w').write(t);print('LIVE',n,t.count('\n'),flush=True)
