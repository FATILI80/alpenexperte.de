import urllib.request,json
def g(u):
    try: return urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode()
    except Exception as e: return str(e)
print('LIVE JETZT',g('/api/jetzt')[:2600]); print('LIVE WARN',g('/api/warnung')[:900]); print('LIVE FIRST',g('/api/firstalm')[:700]); print('LIVE LAW',g('/api/lawine')[:500])
