import requests,re,html
H={'User-Agent':'Mozilla/5.0 Chrome/126 Safari/537.36','Accept-Language':'de'}
def T(u):
    r=requests.get(u,headers=H,timeout=30); t=r.content.decode('utf8','replace'); L=re.findall(r'href="([^"]+)"',t)
    t=re.sub(r'(?s)<(script|style|nav|header|footer)[^>]*>.*?</\1>',' ',t); return r.status_code,re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))),L
s,t,L=T('https://www.tegernsee.com/aktiv/wintersport/rodeln')
R=sorted(set(x for x in L if '/touren/rodel' in x)); print('LIVE',R)
for u in R:
    s,t,_=T(u if u.startswith('http') else 'https://www.tegernsee.com'+u); i=t.find('Strecke'); print('LIVE ##',s,u); print('LIVE  ',t[:200],'...',' | '.join(t[m.start()-60:m.start()+140] for m in list(re.finditer(r'Höchster|Abstieg|Aufstieg',t))[:4]))
for u in ['https://firstalm.de/wegbeschreibung','https://www.rotwandhaus.de/zustieg','https://www.aueralm.de/winter.html']:
    s,t,_=T(u); print('LIVE ##',s,u,t[:2600])
