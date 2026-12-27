import requests,re,os,gzip,html,concurrent.futures as C
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def g(u,t=40):
    try: r=S.get(u,timeout=t); return r
    except Exception as e: return None
def karte(u,tiefe=0):
    r=g(u); 
    if not r or not r.ok: return []
    b=r.content
    if u.endswith('.gz'): 
        try: b=gzip.decompress(b)
        except Exception: pass
    L=re.findall(r'<loc>\s*([^<]+?)\s*</loc>',b.decode('utf8','replace'))
    if '<sitemapindex' in b.decode('utf8','replace')[:2000] and tiefe<2:
        o=[]
        for x in L[:60]: o+=karte(html.unescape(x),tiefe+1)
        return o
    return [html.unescape(x) for x in L]
W=re.compile(r'rodel|kreuzbergalm|buchstein|rossstein|tegernseer-h|neureuth|riederstein|galaun|wallberghaus|spitzingsee|albert-link|kesselalm|bodenschneid|prinzenweg|blecksteinhaus|trautwein|firstalm',re.I)
for d in ('https://www.tegernsee.com','https://www.schliersee.de','https://www.fischbachau.de','https://www.kala-alm.at','https://www.kufstein.com','https://firstalm.de','https://www.tegernseer-huette.de','https://www.bodenschneidhaus.de','https://www.tegernsee-schliersee.de'):
    r=g(d+'/robots.txt'); sm=re.findall(r'(?im)^sitemap:\s*(\S+)',r.text) if r and r.ok else []; sm=sm or [d+'/sitemap.xml',d+'/sitemap_index.xml']; A=[]
    for x in sm[:8]: A+=karte(x)
    T=sorted({x for x in A if W.search(x)}); print('LIVE ##',d,r.status_code if r else None,len(A),'Treffer',len(T))
    for x in T[:45]: print('LIVE   ',x[:170])
for u in ('https://www.blecksteinhaus.de','https://blecksteinhaus.de','https://www.kreuzbergalm.de','https://www.kesselalm.de','https://www.kesselalm.com','https://www.altes-wallberghaus.de','https://altes-wallberghaus.de','https://www.wallberghaus.de','https://www.kala-alm.at','https://firstalm.de/wegbeschreibung','https://www.tegernseerhuette.de','https://www.tegernseer-huette.de','https://bodenschneidhaus.de','https://www.albertlinkhuette.de'):
    r=g(u); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',r.text)))) if r else ''; print('LIVE @@',u,(r.status_code,r.url) if r else 'keine Antwort','|',t[:260])
