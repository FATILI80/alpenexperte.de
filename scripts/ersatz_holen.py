import json, os, time, urllib.parse, urllib.request
UA = {'User-Agent': 'alpenexperte.de Bildbezug (Kontakt: siehe Impressum alpenexperte.de)'}
A = json.load(open('ersatz/auswahl.json')); os.makedirs('ersatz/voll', exist_ok=True)
def get(u, n=0):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180) as r: return r.read()
    except Exception:
        if n < 4: time.sleep(20); return get(u, n + 1)
        raise
for alt, k in A.items():
    q = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'titles': k['titel'], 'prop': 'imageinfo', 'iiprop': 'url', 'iiurlwidth': 3000})
    ii = list(json.loads(get('https://commons.wikimedia.org/w/api.php?' + q))['query']['pages'].values())[0]['imageinfo'][0]
    u = ii.get('thumburl') if k['b'] > 3000 else ii['url']
    fn = 'ersatz/voll/' + alt.replace(' ', '_') + '.jpg'; open(fn, 'wb').write(get(u)); print(alt, os.path.getsize(fn)); time.sleep(2)
