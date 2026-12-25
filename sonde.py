import urllib.request as u
for x in ['content/skigebiete/index.html','content/winter/firstalm-rodelbahn.html','content/winter/rodeln-familie.html','content/winter/schneeschuh/firstalm.html','huetten.html']:
    h=u.urlopen(u.Request('https://alpenexperte.de/'+x,headers={'User-Agent':'Mozilla/5.0'})).read().decode();print('LIVE',x,'18,50 €' in h,'17,50 €' in h)
