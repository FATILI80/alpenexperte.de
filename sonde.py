import requests,re,os,html
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de-DE,de;q=0.9'}
def hol(u,n):
    try:
        r=requests.get(u,headers=UA,timeout=40); t=r.text; ti=re.search(r'<title[^>]*>(.*?)</title>',t,flags=re.S)
        x=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)))
        open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+x+'\n\nLINKS\n'+'\n'.join(dict.fromkeys(html.unescape(l) for l in re.findall(r'href="([^"#]+)"',t))))
        print('LIVE',r.status_code,len(x),u,('-> '+r.url) if r.url!=u else '','|',(html.unescape(ti[1]).strip()[:70] if ti else ''))
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__)
for u,n in (('https://bavaria.travel/accessible-holidays/wanderweg-um-den-spitzingsee','bay_see'),('https://www.bayern.by/barrierefrei-reisen/wanderweg-um-den-spitzingsee/','bay_see_de'),('https://web.destination.one/en/tour/accessible-hiking-trail-around-spitzingsee','dest_see'),('https://web.destination.one/de/tour/barrierefreier-wanderweg-um-den-spitzingsee','dest_see_de'),
 ('https://www.alpenverein.de/artikel/seen-mit-bergblick-die-schoensten-barrierefreien-wege_0a6c08dc-b7a3-402d-8653-5b3fed53000c','dav_see'),('https://www.bahn.de/angebot/urlaub/bahnreisen/summerrail/obere-firstalm-am-spitzingsee','bahn_firstalm'),
 ('https://www.tegernsee-schliersee.de/a-kreuzbergalm','tts_kreuzberg'),('https://www.erfurterhuette.at/uebernachten','erf_ueb'),('https://www.tegernsee.com/gastronomie/berggasthaus-riederstein-am-galaun-1','tt_rieder'),('https://www.berggasthaus-riederstein-am-galaun.de/','rieder'),('https://www.obere-maxlraineralm.com/','maxl'),
 ('https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/schoenfeldhuette','mo_schoenfeld'),('https://www.alpenverein-muenchen-oberland.de/schoenfeldhuette','mo_schoenfeld2'),('https://www.alpenverein.de/artikel/schlemmen-und-rodeln_0248a1d2-9810-4987-8e1c-ad83a741c8e8','dav_rodeln'),
 ('https://geodaten.bayern.de/opengeodata/OpenDataDetail.html?pn=dgm1','ldbv'),('https://www.schliersee.de/winter/schliersee-erleben/wintersport/','sch_w'),('https://www.schliersee.de/winter/ihre-gastgeber/gastronomie/','sch_g'),('https://www.schliersee.de/sommer/schliersee-erleben/wandern-und-berge/','sch_s'),
 ('https://www.schliersee.de/sommer/ihre-gastgeber/gastronomie/','sch_g_sommer'),('https://www.infoflora.ch/de/flora/rhododendron-hirsutum.html','info'),('https://www.alpenbahnen-spitzingsee.de/taubensteinbahn','ab_tb'),('https://www.alpenbahnen-spitzingsee.de/skitouren','ab_ski'),('https://www.alpenbahnen-spitzingsee.de/winter','ab_winter')): hol(u,n)
x=open('daten/ab_winter.txt').read() if os.path.exists('daten/ab_winter.txt') else ''
r=requests.get('https://www.alpenbahnen-spitzingsee.de/',headers=UA,timeout=30); L=sorted(set(re.findall(r'href="(/[^"#]*)"',r.text))); print('LIVE AB',L[:60])
