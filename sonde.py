import requests,re,html
B='https://alpenexperte.de'; H={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'}
s=requests.get(B+'/content/werkzeuge/index.html',headers=H).text
L=re.findall(r'<li class="wl-i"><a href="([^"]+)">.*?data-a="([^"]+)" data-n="([^"]+)".*?<img src="([^"]+)"',s); print('LIVE Einträge',len(L),'QR-Knöpfe',s.count('class="wl-q"'))
f=[]
for u,a,n,i in L+[('/content/werkzeuge/index.html','werkzeuge','','/images/qr/werkzeuge.svg')]:
    r=requests.get(B+i,headers=H); z=requests.get(B+'/'+a,headers=H,allow_redirects=False).headers.get('location','').replace(B,'')
    if r.status_code!=200 or 'svg' not in r.headers['content-type'] or z!=u: f.append((a,r.status_code,z,u))
print('LIVE Abweichungen',f)
