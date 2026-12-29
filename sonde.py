import requests,re,html,json,time,os,io
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
U='''https://www.seenschifffahrt.de/fileadmin/user_upload/Fahrplaene/TS/TS_timetable_winter_2026-27.pdf
https://www.seenschifffahrt.de/fileadmin/user_upload/Preislisten/TS_prices.pdf
https://www.wallbergbahn.de/winter/betriebszeiten/
https://www.alpenverein-muenchen-oberland.de/uploads/images/bNwTvBzKKrd1lPjvRbvmAg/netz-oberland-winter-2026-12-13.pdf
https://efa.mvv-muenchen.de/ttb2/mvv_19360___H_s27_1.pdf
https://www.tegernsee.com/a-der-ueberfuehrer-ruderfaehre-von-der-point-zur-ueberfahrt
https://www.tegernsee.com/mvv-beitritt-des-landkreises
https://www.tegernsee.com/tegernseecard-wissenswertes
https://www.tegernsee.com/sicherheit-am-und-auf-dem-see
https://www.gesetze-bayern.de/Content/Document/BayVwV239433/true
https://www.gesetze-bayern.de/Content/Pdf/BayVwV239433?all=True
https://www.landkreis-miesbach.de/media/custom/221_590_1.PDF
https://sentiwiki.copernicus.eu/web/s2-processing
https://www.tegernsee-schliersee.de/a-natureisstadion-am-freudenberg
https://www.tegernsee-schliersee.de/a-spielplatz-am-kurpark
https://www.tegernsee-schliersee.de/a-schliersee-schifffahrt
https://www.tegernsee-schliersee.de/a-insel-im-see
https://www.tegernsee-schliersee.de/a-b307-schliersee-ostufer
https://www.tegernsee-schliersee.de/gaestekarte
https://www.tegernsee-schliersee.de/kostenfrei-leistungen-mit-der-gaestekarte
https://www.tegernsee-schliersee.de/kostenfreies-parken-1
https://barrierefrei.tegernsee-schliersee.de/aktiv-sein/rundweg-um-den-schliersee
https://schliersbergalm.com/kontakt/
https://schliersbergalm.com/
https://schliersbergalm.com/preise/
https://schliersbergalm.com/seilbahn/
https://www.monte-mare.de/schliersee/
https://www.monte-mare.de/de/schliersee.html
https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27_1.pdf
https://www.tegernsee.com/pois/parkplatz-feldstrasse
https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/gmund_tegernsee-18201303/messwerte
https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/schliersee-18222008/messwerte'''.split()
def T(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',h,flags=re.S)))).strip()
A={}
for u in U:
    try:
        r=requests.get(u,headers=H,timeout=60); typ=r.headers.get('content-type','')
        if 'pdf' in typ or r.content[:4]==b'%PDF':
            import pdfplumber; t='\n'.join((p.extract_text() or '') for p in pdfplumber.open(io.BytesIO(r.content)).pages)
        else: t=T(r.text)
        A[u]=[r.status_code,r.url,t]; print('LIVE',r.status_code,len(t),u,'' if r.url==u else '-> '+r.url)
        if u=='https://schliersbergalm.com/': 
            L=sorted(set(re.findall(r'href="(https?://schliersbergalm\.com/[^"#?]+)"',r.text))); print('LIVE LINKS',' '.join(L)[:3000]); A['links']=L
    except Exception as e: print('LIVE FEHLER',u,repr(e)[:120])
    time.sleep(.6)
json.dump(A,open('daten/quellen_seen.json','w'),ensure_ascii=False)
