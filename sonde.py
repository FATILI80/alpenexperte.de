import requests,json,os,time,urllib.parse,re
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
def probe(u,**k):
    try: r=requests.get(u,headers=H,timeout=90,**k); return r
    except Exception as e: print('LIVE Fehler',u[:90],repr(e)[:90])
for u in ('https://water.discomap.eea.europa.eu/arcgis/rest/services/BathingWater?f=json','https://water.discomap.eea.europa.eu/arcgis/rest/services?f=json'):
    r=probe(u)
    if r is not None: print('LIVE',u,r.status_code,r.text[:900].replace('\n',' '))
q="SELECT TOP 5 * FROM [WISE_BWD].[latest].[assessment_BathingWaterStatus]"
r=probe('https://discodata.eea.europa.eu/sql?query='+urllib.parse.quote(q)+'&p=1&nrOfHits=5&mail=null&schema=null')
if r is not None: print('LIVE disco',r.status_code,r.text[:1500])
q="SELECT bathingWaterIdentifier,nameText,season,quality,lon,lat FROM [WISE_BWD].[latest].[assessment_BathingWaterStatus] WHERE countryCode='DE' AND lat BETWEEN 47.6 AND 47.78 AND lon BETWEEN 11.65 AND 11.95"
r=probe('https://discodata.eea.europa.eu/sql?query='+urllib.parse.quote(q)+'&p=1&nrOfHits=500&mail=null&schema=null')
if r is not None: print('LIVE disco2',r.status_code,r.text[:3000])
r=probe('https://www.lgl.bayern.de/gesundheit/hygiene/wasser/badeseen/linkliste.htm'); 
if r is not None: print('LIVE lgl',r.status_code,[z for z in re.findall(r'>([^<>]*(?:Tegernsee|Schliersee|Miesbach)[^<>]*)<',r.text)][:30],re.findall(r'href="([^"]*miesbach[^"]*)"',r.text)[:10])
# MOSMIX-Stationen
r=probe('https://www.dwd.de/DE/leistungen/met_verfahren_mosmix/mosmix_stationskatalog.cfg?view=nasPublication')
if r is not None:
    L=[]
    for z in r.text.split('\n'):
        m=re.match(r'\s*(\S+)\s+(\S+)\s+(.+?)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+)\s*$',z)
        if m:
            la,lo=float(m[4]),float(m[5]); la=int(la)+(la-int(la))/.6; lo=int(lo)+(lo-int(lo))/.6
            if 47.6<la<47.8 and 11.6<lo<11.95: L.append((m[1],m[3],round(la,3),round(lo,3),m[6]))
    print('LIVE MOSMIX',r.status_code,L)
