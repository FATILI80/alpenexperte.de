import math,requests,ephem
LA,LO=47.67,11.88
S=[('12.12.25a',47.87,10.86,'2025/12/12 19:38:58'),('12.12.25b',45.93,11.51,'2025/12/12 19:38:27'),('04.11.25',47.58,12.23,'2025/11/04 19:36:45'),('17.09.25',48.23,12.43,'2025/09/17 19:38:39'),('17.03.25',47.53,11.76,'2025/03/17 19:54:17'),('06.03.25',47.64,10.46,'2025/03/06 19:59:59'),('18.02.25',47.43,11.55,'2025/02/18 19:56:48'),('08.02.25',47.78,14.43,'2025/02/08 19:45:25'),('07.02.25',47.54,9.95,'2025/02/07 20:03:38'),('18.01.25',47.21,14.35,'2025/01/18 19:47:27')]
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
