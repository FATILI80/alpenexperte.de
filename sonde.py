import urllib.request,re
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
U='https://opendata.dwd.de/weather/radar/konrad3d/'
b=g(U).decode(); r=[(int(m[1]),m[0]) for m in re.findall(r'href="(KONRAD3D_[^"]+)".*?(\d+)\s*\n',b)]
r.sort(reverse=True); print('LIVE',len(r),r[:5])
x=g(U+r[0][1]).decode(); i=x.find('<cells'); c=x[i:]; j=c.find('</cell>')
for z in c[:min(j+10,24000)].splitlines(): print('LIVE K',z[:260])
print('LIVE zellen',x.count('<cell '),x.count('<cell>'))
for n in sorted(set(re.findall(r'<([a-zA-Z_0-9]*hail[a-zA-Z_0-9]*)',x))): print('LIVE H',n,set(re.findall('<'+n+r'[^>]*>([^<]{0,60})',x)))
