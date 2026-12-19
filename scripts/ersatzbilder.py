"""Sucht freie Commons-Bilder als Ersatz für Stockfotos ohne belegten Urheber. Lädt nur Vorschaubilder + Metadaten."""
import json, os, re, time, urllib.parse, urllib.request
UA = {'User-Agent': 'alpenexperte.de Bildrecherche (Kontakt: siehe Impressum alpenexperte.de)'}
OUT = 'ersatz'; os.makedirs(OUT, exist_ok=True)
SLOTS = {
 'steinadler': ['Aquila chrysaetos flight', 'Steinadler Alpen', 'Golden eagle Aquila chrysaetos adult'],
 'auerhahn-portrait': ['Tetrao urogallus male', 'Auerhahn'],
 'birkhahn-balz': ['Lyrurus tetrix lek', 'Birkhahn Balz', 'Black grouse male'],
 'gaemse': ['Rupicapra rupicapra Bayern', 'Gämse Alpen', 'Rupicapra rupicapra'],
 'rothirsch-und-almen': ['Cervus elaphus stag', 'Rothirsch Hirsch'],
 'sperlingskauz': ['Glaucidium passerinum'],
 'uhu': ['Bubo bubo', 'Uhu Eurasian eagle-owl'],
 'alm-wirtschaft': ['Alm Spitzingsee', 'Almwirtschaft Oberbayern Kühe', 'Valepper Almen', 'Schönfeldalm'],
 'wandern-alpen': ['Rotwand Mangfallgebirge', 'Wanderweg Rotwand', 'Mangfallgebirge Wanderer'],
 'wandern-bergweg': ['Brecherspitz', 'Bergweg Mangfallgebirge', 'Bodenschneid'],
 'wandern-motiv': ['Spitzingsee Wandern', 'Stümpfling', 'Taubenstein Mangfallgebirge'],
 'Nordic Walking': ['Nordic walking', 'Nordic Walking Stöcke'],
 'geologie': ['Hausham Förderturm', 'Klenze-Schacht Hausham', 'Bergwerk Hausham'],
 'ausruestung-schuhe': ['hiking boots', 'Wanderschuhe'],
 'Klettern': ['Klettern Kalkalpen Bayern', 'Rock climbing Bavarian Alps', 'Ruchenköpfe Klettern'],
 'bergpanorama-see': ['Spitzingsee', 'Spitzingsee Panorama'],
 'MTB Touren': ['Mountainbike Alpen Bayern', 'Mountain biking Alps'],
 'panorama-sommer': ['Rotwand Panorama Sommer', 'Mangfallgebirge Panorama', 'Jägerkamp'],
 'Rodelpisten': ['Rodelbahn Bayern', 'Rodeln Schlitten Bayern', 'Tobogganing Bavaria'],
 'felsformation': ['Ruchenköpfe', 'Felsen Mangfallgebirge', 'Rotwand Felsen'],
 'kultur-kirche': ['St. Sixtus Schliersee', 'St. Leonhard Fischhausen', 'Birkenstein Wallfahrtskapelle'],
 'limnologie': ['Schliersee See', 'Schliersee Insel Wörth', 'Spitzingsee Ufer'],
}
OK = re.compile(r'^(CC BY(-SA)? [0-9.]+( de| at)?|CC0|Public domain|PD.*)$', re.I)
def get(url, n=0):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r: return r.read()
    except Exception:
        if n < 4: time.sleep(15); return get(url, n + 1)
        raise
def api(**p):
    p['format'] = 'json'; return json.loads(get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)))
def strip(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h or '')).strip()
alle = {}
for slot, qs in SLOTS.items():
    seen, kand = set(), []
    for q in qs:
        d = api(action='query', generator='search', gsrnamespace=6, gsrsearch=q + ' filetype:bitmap', gsrlimit=20,
                prop='imageinfo', iiprop='url|size|extmetadata|mime', iiurlwidth=520,
                iiextmetadatafilter='Artist|LicenseShortName|LicenseUrl|ImageDescription|DateTimeOriginal|Credit')
        pages = sorted(d.get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 99))
        for p in pages:
            t = p['title']
            if t in seen or 'imageinfo' not in p: continue
            seen.add(t); ii = p['imageinfo'][0]; em = {k: v.get('value') for k, v in ii.get('extmetadata', {}).items()}
            lic = strip(em.get('LicenseShortName'))
            if not OK.match(lic) or ii['width'] < 1600 or ii['mime'] not in ('image/jpeg', 'image/png'): continue
            kand.append(dict(titel=t, seite=ii['descriptionurl'], url=ii['url'], b=ii['width'], h=ii['height'], thumb=ii.get('thumburl'),
                             autor=strip(em.get('Artist')), lizenz=lic, lizenzurl=em.get('LicenseUrl'),
                             beschr=strip(em.get('ImageDescription'))[:300], datum=strip(em.get('DateTimeOriginal')), suche=q))
            if len(kand) >= 9: break
        time.sleep(1)
        if len(kand) >= 9: break
    os.makedirs(f'{OUT}/{slot}', exist_ok=True)
    for i, k in enumerate(kand):
        if k['thumb']:
            fn = f'{OUT}/{slot}/{i}.jpg'; open(fn, 'wb').write(get(k['thumb'])); k['datei'] = fn; time.sleep(0.5)
    alle[slot] = kand; print(slot, len(kand))
json.dump(alle, open(f'{OUT}/meta.json', 'w'), ensure_ascii=False, indent=1)
