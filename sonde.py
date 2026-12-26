import requests
B='https://alpenexperte.de/'
for u,k in [('content/ausruestung/index.html','St. Gallen'),('content/layering/index.html','mindestens 4.000 mm'),('content/schlechtwetter/index.html','Das Museum ist geschlossen'),('content/schlechtwetter/index.html','Mi–Sa 14–16'),('content/limnologie/index.html','Mangfallbrücke'),('content/faq/index.html','Preis am Automaten'),('content/fauna/index.html','zweiten Maihälfte'),('content/familie/index.html','West- und Nordufer gewalzt'),('content/methodik/index.html','Bergbaumuseum'),('content/kultur_geschichte/index.html','fischbachau.de/wallfahrtskapelle'),('content/advent/index.html','Pendelbetrieb'),('content/freizeit/index.html','im September bis 18 Uhr')]:
    r=requests.get(B+u,timeout=30); print('LIVE',r.status_code,u,k in r.text)
    for w in ('tourispo','alpen-guide','phototravellers','bergzeit','familienausflug'):
        if w in r.text: print('LIVE   noch da:',w)
