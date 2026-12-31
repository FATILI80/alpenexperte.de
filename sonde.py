import requests,re,json,time
from concurrent.futures import ThreadPoolExecutor
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; B='https://alpenexperte.de'
def g(u):
    for i in range(2):
        try: r=requests.get(u,headers=H,timeout=40); return u,r.status_code,len(r.content),r
        except Exception as e: err=repr(e)[:80]
    return u,0,0,err
S=re.findall(r'<loc>(.*?)</loc>',requests.get(B+'/sitemap.xml',headers=H,timeout=40).text)
with ThreadPoolExecutor(6) as p: E=list(p.map(g,S))
print('LIVE Seiten',len(E),'davon 200:',sum(e[1]==200 for e in E),'schlecht:',[(e[0],e[1]) for e in E if e[1]!=200][:10],'klein:',[(e[0],e[2]) for e in E if e[2]<4000][:5])
for a in ('brecherspitz','firstalm','seetemp','seetemp?see=tegernsee','dwd','lawine','rodelstatus','jetzt','tle?gruppe=hell','wetter?latitude=47.6701&longitude=11.854&hourly=temperature_2m&forecast_days=1','wetter?latitude=47.7072&longitude=11.7565&hourly=temperature_2m&forecast_days=1','wetter?latitude=47.7363&longitude=11.8597&hourly=temperature_2m&forecast_days=1','wetter?spanne=1'):
    u,c,n,r=g(B+'/api/'+a); t=r.text if c else r; z=re.findall(r'"(?:zeit|erzeugt|t|stand)":"([^"]{10,22})"',t); print('LIVE API',c,a[:44],n,z[:2])
r=requests.get('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/messlog/messlog.csv',headers=H,timeout=40).text.strip().split('\n'); print('LIVE messlog',r[-1][:120])
