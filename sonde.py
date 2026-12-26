import requests,re,html
H={'User-Agent':'Mozilla/5.0 Chrome/126 Safari/537.36','Accept-Language':'de'}
r=requests.get('https://www.fischbachau.de/',headers=H,timeout=30).text
L=sorted(set(x for x in re.findall(r'href="([^"]+)"',r) if 'irkenstein' in x)); print('LIVE',L)
for u in L[:3]:
    u=u if u.startswith('http') else 'https://www.fischbachau.de'+u
    t=requests.get(u,headers=H,timeout=30); s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',t.text))))
    print('LIVE ##',t.status_code,u)
    for m in re.finditer('1673|1710|Loreto|Gnadenbild',s): print('LIVE >',s[max(0,m.start()-150):m.start()+250])
r=requests.get('https://www.tegernsee.com/adventszauber',headers=H,timeout=30); print('LIVE',r.status_code,r.url)
s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',r.text)))
for m in re.finditer('Pendel|Schiff',s): print('LIVE >',s[max(0,m.start()-150):m.start()+250])
