import requests,re,html,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
for s in ('a-parkplatz-bahnhof-zufahrt-gartenstrasse','a-parkplatz-bahnhof-zufahrt-gartenstrasse-schranke','a-parkplatz-gebuehrenpflichtig-m-parkschein-gaesteinfo','a-parkplatz-frei-und-zeitl-unbegrenzt-an-d-schlierach','a-parkplatz-gebuehrenpflichtig-m-parkschein-seepromenade-minigolf','a-parkplatz-zeitl-frei-u-unbegrenzt-an-d-seestr-festplatz','a-parkplatz-zeitl-frei-und-unbegrenzt-unterleiten','a-parkplatz-zeitl-frei-und-unbegrenzt-carl-schwarz-strasse','a-wander-und-badeparkplatz-fischhausen','a-parkplatz-neuhaus-bahnhof','a-wanderparkplatz-duernbach','a-parkplatz-bahnhofstrasse-zufahrt','a-schliersee-schifffahrt','a-oeffentliche-toilette-friedhof'):
    r=requests.get('https://www.tegernsee-schliersee.de/'+s,headers=H,timeout=60); t=html.unescape(r.text)
    print('LIVE',s,r.status_code,set(re.findall(r'https?://[^"\s]*(?:maps|route)[^"\s]*',t)) , re.findall(r'(47\.[67]\d{2,}).{0,60}?(11\.\d{3,})',t)[:3], re.findall(r'(?i)(?:lat|lng|lon)[a-z]*["\s:=]+["\']?(\d{2}\.\d+)',t)[:4]); time.sleep(.8)
L=requests.get('https://www.tegernsee-schliersee.de/data/_ats/sitemaps/de.xml',headers=H,timeout=60).text
U=[]
for x in re.findall(r'<loc>\s*(.*?)\s*</loc>',L):
    if x.endswith('.xml'): U+=re.findall(r'<loc>\s*(.*?)\s*</loc>',requests.get(html.unescape(x),headers=H,timeout=60).text)
    else: U.append(x)
print('LIVE Seiten',len(U)); print('LIVE',[u.split('/',3)[3] for u in U if re.search(r'(?i)schliersee.*(rund|see|bade|strand|spiel)|toilette|spielplatz|badeplatz|strandbad|westerberg|fischhausen|insel|woerth|erlebnispfad|barfuss|boot|sup|eis',u)][:90])
