import urllib.request,json,time
for k in range(3):
    j=json.loads(urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/api/warnung',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()); print('LIVE',time.strftime('%H:%M:%S'),j['stand']['zeit'],j['stand']['fehler'],flush=True)
    if k<2: time.sleep(310)
