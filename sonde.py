import json,os,time,urllib.parse,requests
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
    bb='%s,%s,%s,%s'%b
    q=f'''[out:json][timeout:280];(
 nwr["amenity"~"^(toilets|drinking_water|parking|ferry_terminal|water_point|shower|boat_rental|bicycle_rental|charging_station|kiosk|fountain|public_bath|townhall|theatre|place_of_worship)$"]({bb});
 nwr["leisure"~"^(playground|bathing_place|swimming_area|beach_resort|swimming_pool|water_park|park|marina|slipway|picnic_table|miniature_golf)$"]({bb});
 nwr["natural"~"^(beach|water|peninsula)$"]({bb});
 nwr["railway"~"^(station|halt)$"]({bb});
 nwr["public_transport"~"^(station|platform)$"]({bb});
 nwr["highway"="bus_stop"]({bb});
 nwr["man_made"="pier"]({bb});
 nwr["tourism"~"^(viewpoint|information|museum|picnic_site|attraction|artwork)$"]({bb});
 nwr["historic"]({bb});
 nwr["emergency"~"^(lifeguard|lifeguard_base|defibrillator|water_rescue|life_ring)$"]({bb});
 nwr["place"~"^(island|islet|village|hamlet|town|suburb|neighbourhood|locality)$"]({bb});
 nwr["aerialway"="station"]({bb});
);out tags center geom;'''
    d=op(q); json.dump(d,open(f'daten/osm_{n}.json','w'),ensure_ascii=False); print('LIVE',n,len(d['elements']))
    q=f'''[out:json][timeout:280];(way["highway"]({bb});way["railway"="rail"]({bb});way["route"="ferry"]({bb});relation["route"~"hiking|foot|ferry|walking"]({bb});way["waterway"~"river|stream"]({bb}););out body geom;'''
    d=op(q); json.dump(d,open(f'daten/wege_{n}.json','w'),ensure_ascii=False); print('LIVE wege',n,len(d['elements']))
# Gegenprobe Horizont: PVGIS (JRC)
for v in ('v5_3','v5_2'):
    for n,la,lo in (('vitalwelt',47.7331,11.8603),('fischhausen',47.7131,11.8692),('rathaus',47.7089,11.7529),('wiessee',47.7133,11.7271),('rottach',47.6952,11.7681)):
        try:
            r=requests.get(f'https://re.jrc.ec.europa.eu/api/{v}/printhorizon',params=dict(lat=la,lon=lo,outputformat='json',browser=0),headers=H,timeout=60)
            if r.ok and r.text.strip().startswith('{'): P=r.json()['outputs']['horizon_profile']; json.dump(P,open(f'daten/pvgis_{n}.json','w')); print('LIVE PVGIS',v,n,len(P),P[:2])
            else: print('LIVE PVGIS',v,n,r.status_code,r.text[:160].replace('\n',' '))
        except Exception as e: print('LIVE PVGIS',n,repr(e)[:90])
        time.sleep(1)
