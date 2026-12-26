import urllib.request,re,html,ssl
from urllib.parse import urljoin
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/130','Accept-Language':'de'}),timeout=25).read().decode('utf8','ignore')
def tx(h): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>',' ',h,flags=re.S))))
for b in ('https://www.forsthausvalepp.de/','https://www.winklstueberl.de/'):
    h=g(b); t=tx(h)
    L=[urljoin(b,x) for x in re.findall(r'href="([^"#]+)"',h) if re.search('ffnung|kontakt|gast|ueber',x,re.I) and not re.search('css|js',x)]
    for u in [b]+list(dict.fromkeys(L))[:7]:
        try: t=tx(g(u))
        except Exception as e: continue
        for m in list(re.finditer(r'\d{1,2}[:.]?\d{0,2} ?(?:–|-|bis) ?\d{1,2}[:.]?\d{0,2} ?Uhr|Ruhetag|Betriebsferien|geschlossen',t))[:6]: print('LIVE',u,'::',t[max(0,m.start()-120):m.end()+90])
