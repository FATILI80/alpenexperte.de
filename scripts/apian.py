"""Holt Philipp Apians Bairische Landtafel 22 (1568) von Wikimedia Commons samt Metadaten."""
import json, os, time, urllib.parse, urllib.request
UA = {'User-Agent': 'alpenexperte.de Kartenbezug (Kontakt: siehe Impressum alpenexperte.de)'}
OUT = 'apian'; os.makedirs(OUT, exist_ok=True)
DATEIEN = ['File:Philipp Apian - Bairische Landtafeln von 1568 - Tafel 22.jpg',
           'File:Philipp Apian - Bairische Landtafeln von 1568 - Tafel 22 Miesbach Tegernsee Schliersee.jpg',
           'File:Philipp Apian-Landtafeln-Blattschnitt.png']
def get(url, n=0):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r: return r.read()
    except Exception as e:
        if n < 4: time.sleep(20); return get(url, n + 1)
        raise
meta = {}
for i, t in enumerate(DATEIEN):
    q = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'titles': t, 'prop': 'imageinfo|revisions', 'rvprop': 'content', 'rvslots': 'main',
                                'iiprop': 'url|size|extmetadata|sha1'})
    d = json.loads(get('https://commons.wikimedia.org/w/api.php?' + q))
    p = list(d['query']['pages'].values())[0]
    ii = p['imageinfo'][0]
    wikitext = p.get('revisions', [{}])[0].get('slots', {}).get('main', {}).get('*', '')
    endung = os.path.splitext(ii['url'])[1]
    datei = f'{OUT}/apian_{i}{endung}'
    open(datei, 'wb').write(get(ii['url']))
    meta[t] = dict(datei=datei, url=ii['url'], seite=ii['descriptionurl'], breite=ii['width'], hoehe=ii['height'], sha1=ii.get('sha1'),
                   extmetadata={k: v.get('value') for k, v in ii.get('extmetadata', {}).items()}, wikitext=wikitext)
    print(t, ii['width'], ii['height'], os.path.getsize(datei))
    time.sleep(3)
json.dump(meta, open(f'{OUT}/meta.json', 'w'), ensure_ascii=False, indent=1)
