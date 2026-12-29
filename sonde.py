import requests,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
U='https://alpenexperte.de/api/wetter?latitude=47.7072&longitude=11.7565&elevation=731&hourly=temperature_2m,precipitation,snowfall,weather_code,cloud_cover,wind_gusts_10m&forecast_days=2'
for i in range(12):
    r=requests.get(U,headers=H,timeout=40); v=requests.get('https://alpenexperte.de/api/wetter?latitude=47.7363&longitude=11.8597&hourly=temperature_2m&forecast_days=1',headers=H,timeout=40).json()
    print('LIVE',time.strftime('%H:%M:%S'),r.status_code,{k:r.headers.get(k) for k in('cache-control','age','x-vercel-cache')},r.text[:120] if r.status_code!=200 else (r.json().get('ort'),r.json().get('erzeugt'),r.json()['hourly']['temperature_2m'][12:30]),'| Schliersee erzeugt',v.get('erzeugt'),flush=True)
    if r.status_code==200: break
    time.sleep(45)
raw=requests.get('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/vorhersage/vorhersage.json',headers=H,timeout=40); d=raw.json(); print('LIVE raw',d['erzeugt'],'tegernsee' in d['punkte'],raw.headers.get('cache-control'),raw.headers.get('age'))
