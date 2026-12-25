import urllib.request
U='''https://de.wikipedia.org/wiki/Paul_Kiem
https://de.wikipedia.org/wiki/Bergwerk_Hausham
https://de.wikipedia.org/wiki/Rottach-Egern
https://de.wikipedia.org/wiki/Rotwand_(Bayern)
https://de.wikipedia.org/wiki/Georg_Jennerwein
https://de.wikipedia.org/wiki/Wallfahrtskirche_Wilparting
https://de.wikipedia.org/wiki/Kloster_Tegernsee
https://en.wikipedia.org/wiki/Schliersee
https://en.wikipedia.org/wiki/Lake_Tegernsee
https://www.spektrum.de/lexikon/geowissenschaften/daemmerung/2874
https://www.spektrum.de/lexikon/optik/daemmerungserscheinungen/579
https://eclipse.gsfc.nasa.gov/LEdecade/LEdecade2021.html
https://www.planetary.org/articles/night-sky-photography-for-beginners
https://www.skyatnightmagazine.com/advice/winter-milky-way
https://www.dlr.de/de/aktuelles/nachrichten/2025/polarlichter-in-norddeutschland-aktuell-moeglich
https://www.dlr.de/de/forschung-und-transfer/themen/weltraumwetter/polarlichter-die-besonderheit-der-polregionen'''.split()
import re
for u in U:
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (linkcheck alpenexperte.de)'}),timeout=40); b=r.read().decode('utf8','ignore'); t=re.search(r'<title[^>]*>(.*?)</title>',b,re.S)
        x=re.findall(r'2027 Feb 20[^\n]*',b)[:1]; print('LIVE',r.status,u,'|',t and t[1].strip()[:70],x)
    except Exception as e: print('LIVE',u,repr(e)[:80])
