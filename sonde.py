import urllib.request,urllib.parse,json,os,re,csv,time,html,concurrent.futures as cf,datetime as dt
os.makedirs('daten/n5',exist_ok=True)
UA={'User-Agent':'Mozilla/5.0 (alpenexperte.de Datenauswertung)'}
def get(u,t=120,data=None):
    for v in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA,data=data),timeout=t).read()
        except Exception as e: err=e; time.sleep(2)
    raise err
# Unfallatlas (amtlicher Kartendienst der Statistischen Aemter)
M='https://www.gis-idmz.nrw.de/arcgis/rest/services/stba/unfallstatistik/MapServer'
try:
    j=json.loads(get(M+'?f=json')); print('LIVE dienst',j.get('copyrightText'),j.get('maxRecordCount'),j.get('capabilities'),[(l['id'],l['name'],l.get('parentLayerId')) for l in j['layers']][:60])
    l=json.loads(get(M+'/100?f=json')); print('LIVE layer100',l['name'],l.get('capabilities'),[(f['name'],f.get('alias')) for f in l['fields']])
    # 25 km um die Alm in UTM32
    X,Y=714300,5283700; R=30000
    alle=[]
    for jahr in range(2016,2026):
        off=0
        while True:
            q={'where':f'UJAHR={jahr}','geometry':f'{X-R},{Y-R},{X+R},{Y+R}','geometryType':'esriGeometryEnvelope','inSR':25832,'outSR':4326,'spatialRel':'esriSpatialRelIntersects','outFields':'*','returnGeometry':'true','resultOffset':off,'resultRecordCount':1000,'f':'json'}
            d=json.loads(get(M+'/100/query',data=urllib.parse.urlencode(q).encode()))
            if 'error' in d: print('LIVE fehler',jahr,d['error']); break
            F=d.get('features',[]); alle+=[dict(f['attributes'],lon=f['geometry']['x'],lat=f['geometry']['y']) for f in F]; off+=len(F)
            if not d.get('exceededTransferLimit') or not F: break
        print('LIVE',jahr,len(alle),flush=True)
    json.dump(alle,open('daten/n5/unfaelle.json','w'))
    if alle: print('LIVE beispiel',alle[0])
except Exception as e: print('LIVE unfall FEHLER',repr(e)[:300])
# GKD Seepegel
def tab(s): return [[re.sub('<[^>]+>','',html.unescape(c)).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S)]
G='https://www.gkd.bayern.de/de/seen/wasserstand/isar/schliersee-18222008/'
for u in ('gesamtzeitraum','gesamtzeitraum/tabelle','monatswerte','monatswerte/tabelle?beginn=01.06.2026&ende=30.06.2026','messwerte/tabelle?beginn=01.06.2026&ende=30.06.2026','download'):
    try: s=get(G+u).decode('utf8','replace'); T=tab(s); print('LIVE gkd',u,len(s),len(T),T[:4],T[-2:]); open('daten/n5/gkd_'+re.sub(r'\W+','_',u)+'.html','w').write(s)
    except Exception as e: print('LIVE gkd',u,repr(e)[:100])
s=get('https://www.gkd.bayern.de/de/seen/wasserstand/tabellen').decode('utf8','replace'); print('LIVE seen',[(x) for x in re.findall(r'/seen/wasserstand/([a-z_]+/[a-z0-9-]+)/messwerte',s)])
