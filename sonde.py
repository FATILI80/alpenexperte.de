import requests,re,html,json,os,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
g=lambda u: requests.get(u,headers=H,timeout=60)
r=g('https://www.tegernsee.com/robots.txt'); print('LIVE ROBOTS',r.status_code,r.text[:600].replace('\n',' | '))
S=re.findall(r'(?i)sitemap:\s*(\S+)',r.text) or ['https://www.tegernsee.com/sitemap.xml']; A=[]; seen=set()
while S and len(seen)<40:
    s=S.pop(0)
    if s in seen: continue
    seen.add(s)
    try: r=g(s)
    except Exception as e: print('LIVE',s,e); continue
    L=[html.unescape(x) for x in re.findall(r'<loc>(.*?)</loc>',r.text)]
    for l in L: (S if '.xml' in l or 'sitemap' in l else A).append(l)
print('LIVE Anzahl',len(A))
for w in ('card','mvv','sicher','gaestekarte','sturm','landkreis','bus','wissenswert'):
    print('LIVE',w,[a for a in A if w in a.lower()][:25])
r=g('https://www.tegernsee.com/'); F=sorted(set(re.findall(r'href="([^"]+)"',r.text))); print('LIVE FUSS',[f for f in F if re.search('card|mvv|sicher|gast|anreise|mobil',f,re.I)][:40])
json.dump(A,open('daten/teg_sitemap.json','w'))
