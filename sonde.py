import urllib.request,json
def g(u): return json.loads(urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/api/'+u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=40).read())
f=g('firstalm?x=772')['zehn']; print('LIVE summe',round(sum(x['mm'] or 0 for x in f),1),'bis',f[-1]['t'],'nass',[(x['t'][11:16],x['mm']) for x in f if x['mm']])
b=g('brecherspitz?x=772'); print('LIVE schnee',[(x['zeit'][11:],x['wert']) for x in b['schnee']],[(k) for k in b]); print('LIVE wind',b['wind'][:3], b.get('einheiten'))
