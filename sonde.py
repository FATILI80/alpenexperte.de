import urllib.request as u,re
L=re.findall('<loc>(.*?)</loc>',u.urlopen('https://alpenexperte.de/sitemap.xml').read().decode());n=0;F=[]
for x in L:
    b=u.urlopen(u.Request(x,headers={'User-Agent':'Mozilla/5.0'})).read().decode('utf8','ignore');c=re.search(r'rel="canonical" href="([^"]+)"',b)
    if c and c.group(1).replace('index.html','').rstrip('/')==x.replace('index.html','').rstrip('/') and 'noindex' not in b: n+=1
    else: F.append((x,c and c.group(1)))
print('LIVE',len(L),'ok',n,F[:5])
