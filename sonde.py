import os,io,csv,zipfile,urllib.request,json,re,math,collections,time,datetime as dt
os.makedirs('daten/verkehr',exist_ok=True)
UA={'User-Agent':'Mozilla/5.0 (alpenexperte.de Datenauswertung)'}
def get(u,t=180,h=None,data=None):
    return urllib.request.urlopen(urllib.request.Request(u,headers=dict(UA,**(h or {})),data=data),timeout=t).read()
# 1) Fahrplan MVV (GTFS)
try:
    b=get('https://www.mvv-muenchen.de/fileadmin/mediapool/developer/opendata/gesamt_gtfs.zip',300); z=zipfile.ZipFile(io.BytesIO(b)); print('LIVE gtfs',len(b)/1e6,z.namelist())
    T=lambda n:csv.DictReader(io.TextIOWrapper(z.open(n),'utf-8-sig'))
    for n in ('feed_info.txt','agency.txt'):
        if n in z.namelist(): print('LIVE',n,list(T(n))[:12])
    S={r['stop_id']:r for r in T('stops.txt')}; print('LIVE stops',len(S))
    rx=re.compile(r'rottach|spitzing|schliersee|tegernsee|valepp|enterrottach|neuhaus|fischhausen|bayrischzell|firstalm|kreuth',re.I)
    nah={k:r for k,r in S.items() if rx.search(r['stop_name']) or (47.55<float(r['stop_lat'] or 0)<47.80 and 11.65<float(r['stop_lon'] or 0)<12.05)}
    json.dump(list(nah.values()),open('daten/verkehr/halte.json','w'),ensure_ascii=False); print('LIVE nahe Halte',len(nah),sorted({r['stop_name'] for r in nah.values()})[:150])
    C=list(T('calendar.txt')) if 'calendar.txt' in z.namelist() else []; print('LIVE kalender',len(C),min((c['start_date'] for c in C),default=None),max((c['end_date'] for c in C),default=None))
    R={r['route_id']:r for r in T('routes.txt')}; trips={}; 
    for r in T('trips.txt'): trips[r['trip_id']]=r
    print('LIVE trips',len(trips)); nahtrips=collections.defaultdict(list)
    treff=set()
    for r in T('stop_times.txt'):
        if r['stop_id'] in nah: treff.add(r['trip_id'])
    print('LIVE trips nahe',len(treff))
    with open('daten/verkehr/stop_times.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['trip_id','route','service_id','dep','arr','stop_id','stop_name','seq','kopf'])
        for r in T('stop_times.txt'):
            if r['trip_id'] in treff:
                t=trips[r['trip_id']]; q=R[t['route_id']]; w.writerow([r['trip_id'],q.get('route_short_name') or q.get('route_long_name'),t['service_id'],r['departure_time'],r['arrival_time'],r['stop_id'],S[r['stop_id']]['stop_name'],r['stop_sequence'],t.get('trip_headsign','')])
    sv={trips[t]['service_id'] for t in treff}
    json.dump({'calendar':[c for c in C if c['service_id'] in sv],'dates':[c for c in T('calendar_dates.txt') if c['service_id'] in sv] if 'calendar_dates.txt' in z.namelist() else []},open('daten/verkehr/kalender.json','w'))
    if 'transfers.txt' in z.namelist(): json.dump([r for r in T('transfers.txt') if r['from_stop_id'] in nah or r['to_stop_id'] in nah],open('daten/verkehr/umstieg.json','w'))
except Exception as e: print('LIVE gtfs FEHLER',repr(e)[:400])
# 2) Seepegel GKD
for u in ('https://www.gkd.bayern.de/de/seen/wasserstand/tabellen','https://www.gkd.bayern.de/de/seen/wasserstand/isar/schliersee-18222008/messwerte/tabelle'):
    try: s=get(u,60).decode('utf8','replace'); print('LIVE gkd',u,len(s),sorted(set(re.findall(r'href="([^"]*(?:schliersee|tegernsee|gmund|spitzing)[^"]*)"',s)))[:20])
    except Exception as e: print('LIVE gkd',u,repr(e)[:120])
# 3) Verkehrszaehlung Miesbach
from pypdf import PdfReader
for j in (2021,2015):
    try: t='\n'.join(p.extract_text() for p in PdfReader(io.BytesIO(get(f'https://www.baysis.bayern.de/media/internet/verdat/svz/kk/{j}/dtv/lkr/svz_{j}_mw_mb.pdf',60))).pages); open(f'daten/verkehr/svz_{j}.txt','w').write(t); print('LIVE svz',j,t[:1500].replace('\n',' / '))
    except Exception as e: print('LIVE svz',j,repr(e)[:150])
# 4) Unfallatlas: Netzwerkzugriffe der amtlichen Karte ansehen
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); g=br.new_page(); U=[]
    g.on('request',lambda r:U.append(r.url)); 
    try:
        g.goto('https://unfallatlas.statistikportal.de/?BL=BY&Jhr=2025&Beteiligung=Fahrrad&scl=24000&E=713800&N=5284500',wait_until='load',timeout=90000); g.wait_for_timeout(15000)
    except Exception as e: print('LIVE karte',e)
    print('LIVE karte Anfragen',len(U)); [print('LIVE url',u[:400]) for u in dict.fromkeys(U) if any(s in u.lower() for s in ('arcgis','rest','query','mapserver','featureserver','wms'))][:0]
    json.dump(U,open('daten/verkehr/unfall_urls.json','w')); g.screenshot(path='daten/verkehr/unfall.png')
    # BAYSIS Zaehlstellen: Links
    try:
        g.goto('https://www.baysis.bayern.de/internet/verdat/svz/zaehlstellenauswahl/index.html',timeout=60000); g.wait_for_timeout(3000); open('daten/verkehr/baysis_wahl.txt','w').write(g.inner_text('body')+'\n'+'\n'.join(g.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.innerText.trim()+' | '+a.href)")))
    except Exception as e: print('LIVE baysis',str(e)[:100])
    br.close()
for u in ('http://www.opengeodata.nrw.de/produkte/transport_verkehr/unfallatlas/','https://www.opengeodata.nrw.de/produkte/transport_verkehr/unfallatlas/Unfallorte2025_EPSG25832_CSV.zip'):
    try: b=get(u,40); print('LIVE unfall',u,len(b),b[:200])
    except Exception as e: print('LIVE unfall',u,repr(e)[:120])
