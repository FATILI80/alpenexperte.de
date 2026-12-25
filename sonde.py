import urllib.request as u,time
H={'User-Agent':'Mozilla/5.0'}
def g(x):
    r=u.urlopen(u.Request('https://alpenexperte.de'+x,headers=H),timeout=25);return r,r.read().decode('utf8','ignore')
for x in ['/ueber-uns.html','/ueber-uns','/touren.html','/touren']:
    try: r,b=g(x);print('LIVE',x,r.status,r.geturl())
    except Exception as e: print('LIVE',x,e)
for f in ['tour-rechner','wandern-werkzeuge','winter-paket4']:
    print('LIVE',f,'Europe/Berlin' in g('/js/%s.js?v=20261225'%f)[1])
b=g('/entdecken.html')[1];print('LIVE knopf','Geologie erkunden' in b,'Anreise ansehen' in b)
for x in ['wetter','jetzt','brecherspitz','lawine','messlog','dwd','seetemp']:
    Z=[]
    for i in range(3):
        t=time.time()
        try: r,b=g('/api/'+x+('?ort=firstalm' if 0 else ''));Z.append((r.status,round(time.time()-t,2),len(b)))
        except Exception as e: Z.append(str(e)[:40])
    print('LIVE api',x,Z)
