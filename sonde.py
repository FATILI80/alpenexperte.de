import json,os,time,requests
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
def op(q):
    for ep in ('https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter','https://overpass.private.coffee/api/interpreter'):
        for n in range(3):
            try:
                r=requests.post(ep,data={'data':q},headers=H,timeout=300)
                if r.ok: return r.json()
                print('LIVE',ep,r.status_code)
            except Exception as e: print('LIVE',ep,repr(e)[:80])
            time.sleep(15)
B={'schliersee':(47.697,11.835,47.752,11.895),'tegernsee':(47.675,11.690,47.765,11.785)}
for n,b in B.items():
    bb='%s,%s,%s,%s'%b; N={'schliersee':'Schliersee','tegernsee':'Tegernsee'}[n]
    d=op(f'[out:json][timeout:200];(way["natural"="water"]["name"="{N}"]({bb});relation["natural"="water"]["name"="{N}"]({bb}););out body geom;'); json.dump(d,open(f'daten/see_{n}.json','w')); print('LIVE',n,[(e['type'],e['id'],e['tags'].get('name'),e['tags'].get('water')) for e in d['elements']])
    d=op(f'[out:json][timeout:200];(way["landuse"~"^(residential|commercial|retail)$"]({bb});way["natural"="wood"]({bb});way["landuse"="forest"]({bb});relation["landuse"="forest"]({bb});relation["natural"="wood"]({bb});way["place"~"island|islet"]({bb});relation["place"~"island|islet"]({bb}););out body geom;'); json.dump(d,open(f'daten/flaechen_{n}.json','w')); print('LIVE Flächen',n,len(d['elements']))
