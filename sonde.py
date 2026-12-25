import urllib.request,re
t=urllib.request.urlopen(urllib.request.Request('https://www.lgl.bayern.de/gesundheit/hygiene/wasserhygiene/badeseen/eu_badestellen_bayern_links.htm',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf8','replace')
x=re.sub(r'<[^>]+>','|',t); print('LIVE len',len(x)); print('LIVE',[re.sub(r'\s+',' ',m) for m in re.findall(r'[^|\n]*(?:pitzing|chliersee|egernsee|eehamer)[^|\n]*',x)])
