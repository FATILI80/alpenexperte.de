import requests,re,html,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def T(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style|nav|header|footer).*?</\1>','',h,flags=re.S)))).strip()
for s in ('a-natureisstadion-am-freudenberg','a-spielplatz-am-kurpark','a-spielplatz-ostseite','a-spielplatz-neuhaus','a-strandbad-schliersee-1','a-strandbad-schliersee','a-insel-im-see','a-b307-schliersee-ostufer','a-schliersee','a-kiosk-mit-seeterrasse','a-bahnhof-schliersee'):
    r=requests.get('https://www.tegernsee-schliersee.de/'+s,headers=H,timeout=60); i=r.text.find('<h1'); t=re.split(r'Sprache wählen|Das könnte',T(r.text[i:]))[0]; print('LIVE',s,r.status_code,re.findall(r'dir//([\d.]+),([\d.]+)',r.text)[:1],'|',t[:1100]); time.sleep(.8)
