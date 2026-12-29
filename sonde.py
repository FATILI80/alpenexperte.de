import math,requests,ephem
LA,LO=47.67,11.88
S=[('26.12.26',46.709438,11.635065,'2026/12/26 19:02:06'),('13.11.26',47.11,10.27,'2026/11/13 19:11:34'),('18.10.26',49.55,13.41,'2026/10/18 18:58:49'),('12.10.26',47.95,11.36,'2026/10/12 19:09:30'),('09.03.26',47.96,11.62,'2026/03/09 19:28:42'),('04.03.26',49.57,13.07,'2026/03/04 19:21:24'),('15.02.26',47.30,11.67,'2026/02/15 19:31:06'),('29.12.25',47.79,14.40,'2025/12/29 19:23:30'),('28.12.25',47.00,10.27,'2025/12/28 19:41:00')]
ref=(46.709438,11.635065); C=[(47.923116,9.019676),(48.610563,13.171863),(45.672544,14.054235),(45.014473,10.118825)]
off=[((a-ref[0])*111.2,(o-ref[1])*111.2*math.cos(math.radians(a))) for a,o in C]
for n,a,o,t in S:
    p=((LA-a)*111.2,(LO-o)*111.2*math.cos(math.radians(LA))); d=[]
    for i in range(4):
        (y1,x1),(y2,x2)=off[i],off[(i+1)%4]; d.append(-((x2-x1)*(p[0]-y1)-(y2-y1)*(p[1]-x1))/math.hypot(x2-x1,y2-y1))
    ob=ephem.Observer(); ob.lat,ob.lon,ob.elevation,ob.date=str(LA),str(LO),1375,t; m=ephem.Moon(ob); s=ephem.Sun(ob)
    print('LIVE',n,'Abstand Rand km (N,O,S,W; + = innen)',[round(x) for x in d],'Mond %d%% Höhe %.0f° Sonne %.0f°'%(m.phase,math.degrees(m.alt),math.degrees(s.alt)))
    D=t[:10].replace('/','-'); H=int(t[11:13])
    for host in('archive-api.open-meteo.com/v1/archive','historical-forecast-api.open-meteo.com/v1/forecast'):
        try:
            h=requests.get(f'https://{host}',params=dict(latitude=LA,longitude=LO,start_date=D,end_date=D,hourly='cloud_cover,cloud_cover_low,cloud_cover_mid,cloud_cover_high,snow_depth'),timeout=40).json()['hourly']; print('LIVE   ',host[:12],{k:v[H:H+2] for k,v in h.items()})
        except Exception as e: print('LIVE   ',host[:12],repr(e)[:100])
