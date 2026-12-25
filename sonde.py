import urllib.request,json
def g(u,d=None):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(d).encode() if d else None,headers={'User-Agent':'Mozilla/5.0','Content-Type':'application/json'}),timeout=60); return r.status,r.read().decode('utf8','replace')
    except urllib.error.HTTPError as e: return e.code,e.read().decode()[:200]
B='https://alpenexperte.de'
for p in ['/content/warnung/index.html','/warnung-sw.js','/warnung.webmanifest','/images/push-192.png','/js/warnung.js']: s,t=g(B+p); print('LIVE',p,s,len(t))
s,t=g(B+'/api/warnung?aktion=schluessel'); print('LIVE schluessel',s,len(t))
print('LIVE pruefen',g(B+'/api/warnung?aktion=pruefen')); print('LIVE stand',g(B+'/api/warnung'))
print('LIVE falscher code',g(B+'/api/warnung',{'aktion':'an','code':'x','abo':{'endpoint':'https://fcm.googleapis.com/x'}}))
s,t=g(B+'/api/beobachtung'); print('LIVE beobachtung',s,t[:90]); s,t=g(B+'/api/wetter?latitude=47.6701&longitude=11.854&current=temperature_2m'); print('LIVE wetter',s,t[-60:])
