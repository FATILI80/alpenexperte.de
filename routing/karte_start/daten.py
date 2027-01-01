import json,math,glob,re,numpy as np
from PIL import Image,ImageDraw
Z=13;X0,Y0=4365,2857;N=1536
H=np.zeros((N,N),np.float32)
for f in glob.glob('d/t_*.webp'):
    x,y=map(int,re.match(r'd/t_\d+_(\d+)_(\d+)',f).groups()); a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
    H[(y-Y0)*512:(y-Y0)*512+512,(x-X0)*512:(x-X0)*512+512]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
def px(lon,lat): n=2**Z*512; return ((lon+180)/360*n-X0*512, (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n-Y0*512)
m=156543.034*math.cos(math.radians(47.67))/2**Z/2
E=json.load(open('d/osm.json'))['elements']
wald=Image.new('L',(N,N),0);see=Image.new('L',(N,N),0);dw=ImageDraw.Draw(wald);ds=ImageDraw.Draw(see)
def ringe(ms):
    S=[[(p['lon'],p['lat']) for p in x['geometry'] if p] for x in ms if x.get('geometry')]; R=[]
    while S:
        r=S.pop(0); ok=True
        while r[0]!=r[-1] and ok:
            ok=False
            for i,s in enumerate(S):
                if s[0]==r[-1]: r=r+s[1:]
                elif s[-1]==r[-1]: r=r+s[::-1][1:]
                elif s[-1]==r[0]: r=s[:-1]+r
                elif s[0]==r[0]: r=s[::-1][:-1]+r
                else: continue
                S.pop(i); ok=True; break
        R.append(r)
    return R
haus=[];lift=[];str_=[];gip=[];halt=[];loch=[];seen=[]
R=lambda q:[[round(a,2),round(b,2)] for a,b in q]
for e in E:
    t=e.get('tags',{}); w=t.get('natural')=='wood' or t.get('landuse')=='forest'; s=t.get('natural')=='water'
    if e['type']=='relation' and (w or s):
        for rolle in('outer','inner'):
            for r in ringe([x for x in e['members'] if x.get('role')==rolle]):
                q=[px(*p) for p in r]
                if len(q)>2:
                    if rolle=='outer': (dw if w else ds).polygon(q,fill=255)
                    else: loch.append((w,q))
    elif e['type']=='way':
        q=[px(p['lon'],p['lat']) for p in e['geometry']]
        if w and len(q)>2: dw.polygon(q,fill=255)
        elif s and len(q)>2: ds.polygon(q,fill=255); seen.append([t.get('name'),len(q)])
        elif 'building' in t: haus.append(R(q))
        elif 'aerialway' in t and t['aerialway'] not in('station','pylon'): lift.append([R(q),t.get('name'),t['aerialway']])
        elif t.get('highway') in('tertiary','secondary','primary','unclassified','residential','service'): str_.append([t['highway'],R(q),t.get('name')])
    elif e['type']=='node':
        (gip if t.get('natural')=='peak' else halt).append([t.get('name'),t.get('ele'),*px(e['lon'],e['lat'])])
for w,q in loch: (dw if w else ds).polygon(q,fill=0)
for h,q,_ in str_: dw.line([tuple(p) for p in q],fill=0,width=3)
route=[px(*p[:2]) for p in json.load(open('/tmp/wt/content/winter/geojson/rodel-obere-firstalm.geojson'))['features'][0]['geometry']['coordinates']]
dw.line(route,fill=0,width=5)
for h in haus: dw.polygon([tuple(p) for p in h],fill=0)
H.tofile('d/h.f32'); np.asarray(wald).tofile('d/wald.u8'); np.asarray(see).tofile('d/see.u8')
json.dump(dict(m=m,haus=haus,lift=lift,str=str_,gip=gip,halt=halt,route=R(route)),open('d/geo.json','w'))
print(len(haus),len(str_),len(lift),seen[:8]); print([(h[0],round(h[2]),round(h[3])) for h in halt]); print([(g[0],g[1],round(g[2]),round(g[3])) for g in gip])
print('Route',route[0],route[-1],[float(H[int(y),int(x)]) for x,y in(route[0],route[-1])])
Image.fromarray(np.asarray(wald)//2+np.asarray(see)//4).resize((700,700)).save('d/maske.png')
