import requests
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
for u in ('https://alpenexperte.de/api/seetemp?see=tegernsee','https://alpenexperte.de/api/seetemp'):
    j=requests.get(u,headers=H,timeout=40).json(); print('LIVE',u[-14:],[(w['zeit'],w['wert']) for w in j['werte'][:12]])
