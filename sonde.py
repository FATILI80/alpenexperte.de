import math,requests,ephem
LA,LO=47.67,11.88
S=[('GIU 26.12.',46.71,11.64,'2026/12/26 19:02:06'),('GIU 24.11.',49.76,10.60,'2026/11/24 19:06:03'),('GIU 14.11.',48.25,14.30,'2026/11/14 18:54:05'),('GIU 13.11.',47.11,10.27,'2026/11/13 19:11:34')]
ref=(49.762757,10.59809); C=[(50.989389,7.805714),(51.674589,12.179799),(48.686022,13.166227),(48.035057,9.044371)]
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
