import requests,re,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
S={'schliersee':'schliersee-18222008','tegernsee':'gmund_tegernsee-18201303'}
for n,s in S.items():
    for pfad in ('messwerte/tabelle?beginn=01.07.2015&ende=31.07.2015','messwerte/tabelle?zr=gesamt','jahreswerte/tabelle','monatswerte/tabelle','tageswerte/tabelle?beginn=01.01.2015&ende=31.12.2015','messwerte?zr=jahr','gesamtzeitraum/tabelle','statistik','stammdaten','download'):
        u=f'https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/{s}/{pfad}'
        try:
            r=requests.get(u,headers=H,timeout=60); t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',r.text,flags=re.S)))
            z=re.findall(r'\d{2}\.\d{2}\.\d{4}(?: \d{2}:\d{2})?\s+-?\d+,\d',t); i=t.find('Wassertemperatur')
            print('LIVE',n,pfad,r.status_code,len(r.text),len(z),z[:2],z[-1:],'|',t[i:i+160])
            if n=='schliersee' and pfad in('stammdaten','messwerte?zr=jahr'): print('LIVE LINKS',sorted(set(re.findall(r'href="([^"]*18222008[^"]*)"',r.text)))[:40]); j=t.find('Stammdaten'); print('LIVE TXT',t[j:j+900])
        except Exception as e: print('LIVE',n,pfad,repr(e)[:100])
        time.sleep(1.5)
