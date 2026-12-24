import urllib.request,re,os,html,csv,json,time
os.makedirs('daten/n7',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Datenauswertung (Kontakt siehe Impressum)'}
def get(u,t=180):
    for v in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read().decode('utf8','replace')
        except Exception as e: err=e; time.sleep(3)
    raise err
def tab(s,ziel):
    n=0
    with open(ziel,'w',newline='') as f:
        w=csv.writer(f)
        for r in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S):
            c=[re.sub('<[^>]+>','',html.unescape(x)).strip() for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)]
            if len(c)>=2: w.writerow(c); n+=1
    return n
for k,u in {'schnee_spitzingsee':'https://www.gkd.bayern.de/de/meteo/schnee/isar/spitzingsee-freiland-1-42712000/gesamtzeitraum/tabelle','temp_brecherspitz':'https://www.gkd.bayern.de/de/meteo/lufttemperatur/isar/brecherspitz-42711000/gesamtzeitraum/tabelle','temp_spitzingsee':'https://www.gkd.bayern.de/de/meteo/lufttemperatur/isar/spitzingsee-freiland-1-42712000/gesamtzeitraum/tabelle','pegel_tegernsee':'https://www.gkd.bayern.de/de/seen/wasserstand/isar/st-quirin-18201008/gesamtzeitraum/tabelle'}.items():
    try: s=get(u); n=tab(s,f'daten/n7/{k}.csv'); print('LIVE',k,len(s),n,flush=True)
    except Exception as e: print('LIVE',k,repr(e)[:150])
s=get('https://www.gkd.bayern.de/de/meteo/schnee/tabellen'); print('LIVE schnee-stationen',sorted(set(re.findall(r'/meteo/schnee/([a-z_]+/[a-z0-9-]+)/messwerte',s))))
s=get('https://www.gkd.bayern.de/de/meteo/lufttemperatur/tabellen'); print('LIVE temp-stationen',[x for x in sorted(set(re.findall(r'/meteo/lufttemperatur/([a-z_]+/[a-z0-9-]+)/messwerte',s))) if any(w in x for w in ('brecher','spitzing','sudelfeld','osterfelder','tegern','roth','wendel','valepp'))])
s=get('https://www.gkd.bayern.de/de/fluesse/abfluss/tabellen'); print('LIVE abfluss',[x for x in sorted(set(re.findall(r'/fluesse/abfluss/([a-z_]+/[a-z0-9-]+)/messwerte',s))) if any(w in x for w in ('valepp','schlierach','rottach','weissach','leitzach','kreuth','schliersee','spitzing','mangfall','stolzenberg','oberach'))])
