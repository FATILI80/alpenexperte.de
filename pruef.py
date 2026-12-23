import json,urllib.request,collections,re
def g(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=60); return r.status,r.read().decode()
    except Exception as e: return str(e),''
s,t=g('https://celestrak.org/NORAD/elements/gp.php?GROUP=last-30-days&FORMAT=JSON'); j=json.loads(t) if s==200 else []
print('LIVE',s,len(t),len(j),collections.Counter(re.split(r'[-\s]',x['OBJECT_NAME'])[0] for x in j).most_common(12),j[:1])
S=[x for x in j if 'STARLINK' in x['OBJECT_NAME']]; print('LIVE ST',collections.Counter((x['OBJECT_ID'][:8]) for x in S))
print('LIVE_NEU '+json.dumps(j))
