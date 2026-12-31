import requests,re
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
print('LIVE',requests.get('https://alpenexperte.de/api/seetemp?see=tegernsee',headers=H,timeout=40).text[:420])
r=requests.get('https://www.gkd.bayern.de/de/seen/wassertemperatur/isar/gmund-tegernsee-18201303/messwerte/tabelle',headers=H,timeout=40)
print('LIVE',r.status_code,re.findall(r'\d\d\.\d\d\.\d{4} \d\d:\d\d',r.text)[:4])
