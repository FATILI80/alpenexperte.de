"""Prüft Bildnachweis-Einträge gegen Commons: Datei, Urheber, Lizenz, Bildähnlichkeit (dHash). Sucht Herkunft für Bilder ohne Urheber."""
import json, io, time, urllib.parse, urllib.request, re
from PIL import Image
UA = {'User-Agent': 'alpenexperte.de Bildnachweis-Pruefung (Kontakt: siehe Impressum alpenexperte.de)'}
def get(u, n=0):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120) as r: return r.read()
    except Exception:
        if n < 4: time.sleep(30); return get(u, n + 1)
        raise
def api(**p): p['format'] = 'json'; return json.loads(get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)))
def dh(im, s=16):
    im = im.convert('L').resize((s + 1, s)); px = list(im.getdata())
    return [px[r*(s+1)+c] > px[r*(s+1)+c+1] for r in range(s) for c in range(s)]
def dist(a, b): return sum(x != y for x, y in zip(a, b))
def strip(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h or '')).strip()
def info(titles):
    d = api(action='query', titles='|'.join(titles), prop='imageinfo', iiprop='url|extmetadata', iiurlwidth=330,
            iiextmetadatafilter='Artist|LicenseShortName')
    out = {}
    norm = {n['from']: n['to'] for n in d['query'].get('normalized', [])}
    for p in d['query']['pages'].values():
        if 'imageinfo' not in p: out[p['title']] = None; continue
        ii = p['imageinfo'][0]; em = {k: v.get('value') for k, v in ii.get('extmetadata', {}).items()}
        out[p['title']] = dict(autor=strip(em.get('Artist')), lizenz=strip(em.get('LicenseShortName')), thumb=ii.get('thumburl'), seite=ii['descriptionurl'])
    return out, norm
def hash_url(u): return dh(Image.open(io.BytesIO(get(u))))
PRUEF = json.load(open('pruef/liste.json'))
res = {}
for eigen, titel in PRUEF['bekannt'].items():
    out, norm = info([titel]); t = norm.get(titel, titel); i = out.get(t)
    r = dict(titel=titel, gefunden=bool(i))
    if i:
        r.update(i); r['abstand'] = dist(dh(Image.open(f'pruef/{eigen}.jpg')), hash_url(i['thumb']))
    res[eigen] = r; print(eigen, r.get('abstand'), r.get('autor'), r.get('lizenz')); time.sleep(2)
for eigen, suchen in PRUEF['suchen'].items():
    h0 = dh(Image.open(f'pruef/{eigen}.jpg')); best = []
    for q in suchen:
        for off in (0, 50):
            d = api(action='query', generator='search', gsrnamespace=6, gsrsearch=q + ' filetype:bitmap', gsrlimit=50, gsroffset=off,
                    prop='imageinfo', iiprop='url|extmetadata', iiurlwidth=330, iiextmetadatafilter='Artist|LicenseShortName')
            for p in d.get('query', {}).get('pages', {}).values():
                if 'imageinfo' not in p: continue
                ii = p['imageinfo'][0]; em = {k: v.get('value') for k, v in ii.get('extmetadata', {}).items()}
                try: a = dist(h0, hash_url(ii['thumburl']))
                except Exception: continue
                best.append((a, p['title'], strip(em.get('Artist')), strip(em.get('LicenseShortName')), ii['descriptionurl']))
                time.sleep(0.3)
            time.sleep(2)
    best.sort(); res[eigen] = dict(kandidaten=best[:5]); print(eigen, best[:3])
json.dump(res, open('pruef/ergebnis.json', 'w'), ensure_ascii=False, indent=1)
