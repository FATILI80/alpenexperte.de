import urllib.request as u,re
t=u.urlopen(u.Request('https://www.gkd.bayern.de/de/meteo/wind/bayern/brecherspitz-42711000/messwerte/tabelle',headers={'User-Agent':'alpenexperte.de'}),timeout=60).read().decode('utf8','ignore')
t=re.sub(r'<[^>]+>','|',re.sub(r'(?s)<(script|style).*?</\1>','',t));t=re.sub(r'[|\s]*\|[|\s]*',' | ',t)
for m in list(re.finditer(r'km/h|m/s',t))[:5]: print('LIVE wind',t[max(0,m.start()-80):m.end()+90])
