import urllib.request as u,urllib.error,concurrent.futures as cf,collections,re,urllib.parse as q
class N(u.HTTPRedirectHandler):
    def redirect_request(*a): return None
O=u.build_opener(N)
def g(x,mehr=False):
    try:
        r=O.open(u.Request(x,headers={'User-Agent':'Mozilla/5.0 (alpenexperte.de Pruefung)'}),timeout=25);b=r.read().decode('utf8','ignore');c=re.search(r'rel="canonical" href="([^"]+)"',b);return r.status,(c.group(1) if c else ''),'noindex' in (r.headers.get('x-robots-tag') or '')+' '.join(re.findall(r'<meta name="robots"[^>]*>',b))
    except urllib.error.HTTPError as e: return e.code,e.headers.get('location') or '',False
    except Exception as e: return 0,str(e)[:60],False
B='https://alpenexperte.de/'
P=[l.strip() for l in open('alle_html.txt') if l.strip()]
with cf.ThreadPoolExecutor(12) as ex: R=dict(zip(P,ex.map(lambda p:g(B+q.quote(p)),P)))
z=collections.Counter(r[0] for r in R.values());print('LIVE Status aller je vorhandenen',dict(z))
for s in (200,404,0,410):
    X=[p for p in P if R[p][0]==s]
    if s==200: X=[p+' -> '+R[p][1] for p in X if R[p][1].replace('index.html','').rstrip('/')!=(B+p).replace('index.html','').rstrip('/')]
    print('LIVE',s,'auffaellig',len(X),X[:25])
ziel=collections.Counter(R[p][1] for p in P if R[p][0] in(301,307,308));print('LIVE Ziele',ziel.most_common(12))
print('LIVE Umleitungsarten',[ (p,R[p]) for p in P if R[p][0] in (302,307)][:5])
for x in ['http://alpenexperte.de/','https://www.alpenexperte.de/','http://www.alpenexperte.de/gravel.html','https://www.alpenexperte.de/gravel.html','https://alpenexperte.de/gravel','https://alpenexperte.de/index.html','https://alpenexperte.de/content/klima','https://alpenexperte.de/content/klima/','https://alpenexperte.de/content/klima/index.html','https://alpenexperte.de/content/klima/index','https://alpenexperte.de/gravel.html?utm_source=x','https://alpenexperte.de/gibtsnicht-xyz','https://alpenexperte.vercel.app/','https://alpenexperte-de.vercel.app/']: print('LIVE V',x,g(x))
