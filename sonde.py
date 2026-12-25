import urllib.request as u
for x in ['brecherspitz','lawine','dwd','jetzt','seetemp','rodelstatus','firstalm','wetter?spanne=1','wetter?latitude=47.6701&longitude=11.854&elevation=1375&current=temperature_2m']:
    try: print('LIVE',x,u.urlopen(u.Request('https://alpenexperte.de/api/'+x,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read().decode()[:650].replace('\n',' '))
    except Exception as e: print('LIVE',x,e)
