import requests,re,os,html,json
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de-DE,de;q=0.9'}
S=requests.Session()
def hol(u,n=None):
    n=n or re.sub(r'[^a-z0-9]+','_',u.lower().replace('https://',''))[-120:]
    try:
        r=S.get(u,headers=UA,timeout=40)
        t=r.text; ti=re.search(r'<title[^>]*>(.*?)</title>',t,flags=re.S); L=list(dict.fromkeys(html.unescape(x) for x in re.findall(r'href="([^"#]+)"',t)))
        x=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)))
        open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+x+'\n\nLINKS\n'+'\n'.join(L))
        print('LIVE',r.status_code,len(x),u,('-> '+r.url) if r.url!=u else '','|',(html.unescape(ti[1]).strip()[:70] if ti else '')); return x,L
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__); return '',[]
T='https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/'
for k in '''rotwandreibn_skitour rotwand_bergwanderung bodenschneid_bergwanderung taubenstein_bikehike rosskopf_skitour ruchenkoepfe_alpinklettern siebenhuetten_wanderung ross-und-buchstein_bergwanderung gindelalmschneid_winterbergwanderung neureuth-gindelalmschneid_winterbergwanderung schlierseeumrundung_wanderung riederstein-winterwanderung blaubergkamm-halserspitz_bergwanderung schildenstein_bergwanderung dav-haus_spitzingsee_bergwanderung jaegerkamp_bergwanderung stolzenberg_bergwanderung baumgartenschneid_bergwanderung winterwanderung-zur-aueralm-tourentipps-alpenverein-muenchen-oberland'''.split(): hol(T+'bayerische-voralpen-mitte/'+k,'mo_'+k)
for k in '14-skitouren-ohne-stress zehn-tipps-fuer-schneeschuhtouren-mit-oeffentlicher-anreise zehn-winterwandertouren-tipps'.split(): hol(T+'tourenlisten/'+k,'mo_'+k)
for u in '''https://www.landkreis-miesbach.de/WildschutzgebietRotwand
https://www.brandenberg.tirol.gv.at/
https://www.kaiserhaus.at/
https://www.gasthof-kaiserhaus.at/
https://www.schliersbergalm.de/oeffnungszeiten
https://www.schliersbergalm.de/preise
https://www.dalfazalm.at/bergtouren-und-wanderziele
https://www.achensee.com/en/map-detail/dalfaz-alm-1/
https://www.floraweb.de/php/pflanzenarten.php?suche=Rhododendron+hirsutum
https://www.floraweb.de/pflanzensuche.html?suchtext=Rhododendron%20hirsutum
https://powo.science.kew.org/api/2/search?q=Leontopodium%20nivale%20alpinum
https://daten.bayernflora.de/de/info_pflanzen.php?name=Rhododendron+hirsutum
https://daten.bayernflora.de/de/karten_pflanzen.php'''.split('\n'): hol(u)
# Links der Dalfazalm
x,L=hol('https://www.dalfazalm.at/'); print('LIVE D',[l for l in L if 'dalfaz' in l or l.startswith('/')][:30])
# Alpenvereinaktiv-Touren
for u in ('https://www.alpenvereinaktiv.com/de/tour/klassische-rotwand-reibn/1405782/','https://www.alpenvereinaktiv.com/de/tour/rotwand-und-hochmiesing-die-klassiche-rotwandreibe/5924228/'): hol(u)
