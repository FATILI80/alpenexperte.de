import requests,re,os,html,time
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de-DE,de;q=0.9'}
EU={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
def hol(u,n):
    try:
        r=requests.get(u,headers=UA,timeout=40); t=r.text; ti=re.search(r'<title[^>]*>(.*?)</title>',t,flags=re.S)
        x=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))); L=list(dict.fromkeys(html.unescape(l) for l in re.findall(r'href="([^"#]+)"',t)))
        open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+x+'\n\nLINKS\n'+'\n'.join(L)); print('LIVE',r.status_code,len(x),u,('-> '+r.url) if r.url!=u else '','|',(html.unescape(ti[1]).strip()[:70] if ti else '')); return L
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__); return []
hol('https://www.alpenverein-prien.de/unsere-standorte/priener-huette','priener')
# Ersatz für tote Links: Kandidaten
for u,n in (('https://www.mvv-muenchen.de/fahrplanauskunft/fuer-linien/linie-362','mvv1'),('https://www.mvv-muenchen.de/plaene-bahnhoefe/minifahrplaene/index.html','mvv2'),('https://www.mvv-muenchen.de/fileadmin/mediapool/03-Plaene_Bahnhoefe/Minifahrplaene/2027/RegionalBus/362-s27-1-MFP_M.pdf','mvv3'),('https://www.mvv-muenchen.de/fileadmin/mediapool/03-Plaene_Bahnhoefe/Minifahrplaene/2027/RegionalBus/362-j27-MFP_M.pdf','mvv4'),
 ('https://www.alpenverein.de/artikel/notruf-in-den-alpen','not1'),('https://www.alpenverein.de/bergsport/sicherheit/notruf','not2'),('https://www.alpenverein.de/notruf','not3'),('https://www.tegernsee.com/aktiv/veranstaltungen/leonhardi','leo'),('https://www.tegernsee.com/kultur-tradition/museen','mus'),('https://www.tegernsee.com/en/leonhardi','leo2'),
 ('https://www.ruebezahlalm.at/','rueb'),('https://www.skiwelt.at/de/ruebezahl-alm.html','rueb2'),('https://www.tyrol.com/activities/sports/tobogganing/toboggan-runs/a-kala-alm-toboggan-run','kala1'),('https://www.tirol.at/aktivitaeten/sport/rodeln/rodelbahnen/a-rodelbahn-kala-alm','kala2'),('https://www.alpenverein.de/artikel/notfall-app-sos-eu-alp_69098d79-169b-40df-8bca-daa419eeced6','sos')): hol(u,n)
def br(n,pkt,profil='hiking-mountain'):
    l='|'.join(f'{b},{a}' for a,b in pkt)
    for v in range(5):
        try:
            r=requests.get('https://brouter.de/brouter',params={'lonlats':l,'profile':profil,'alternativeidx':0,'format':'geojson'},headers=EU,timeout=90); p=r.json()['features'][0]['properties']; print('LIVE BR',n,p['track-length'],'m',p['filtered ascend'],'Hm, netto',p['plain-ascend']); return
        except Exception as x: time.sleep(8)
    print('LIVE BR !!',n)
br('kaiserhaus_ejk',[(47.53648,11.91367),(47.5814,11.88812)],'trekking'); br('kaiserhaus_ejk_fuss',[(47.53648,11.91367),(47.5814,11.88812)])
