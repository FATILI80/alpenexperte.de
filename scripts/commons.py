import json, os, re, time, urllib.parse, urllib.request
UA = {'User-Agent': 'alpenexperte.de Bildsuche (Kontakt: siehe Impressum alpenexperte.de)'}
OUT = 'commons'; os.makedirs(OUT, exist_ok=True)
SUCHE = {
 'almabtrieb': ['Almabtrieb Bayern', 'Viehscheid Allgäu', 'Almabtrieb Kühe Kopfschmuck'],
 'almvieh': ['Braunvieh Alm', 'Kühe Alm Oberbayern', 'Murnau-Werdenfelser Rind'],
 'alpenrose': ['Rhododendron ferrugineum', 'Rhododendron hirsutum'],
 'enzian': ['Gentiana clusii', 'Gentiana acaulis'],
 'klettersteig': ['Klettersteig Bayern', 'via ferrata Bavarian Alps', 'Klettersteig Drahtseil'],
 'nordicwalking': ['Nordic walking', 'Nordic Walking Wald'],
 'fuchs': ['Vulpes vulpes Germany', 'Rotfuchs'],
}
FREI = re.compile(r'^(CC BY(-SA)? [0-9.]+( de| at)?|CC0|Public domain|PD.*)$', re.I)
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read()
erg = {}
for k, terme in SUCHE.items():
    erg[k] = []
    for t in terme:
        q = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'generator': 'search', 'gsrnamespace': 6, 'gsrsearch': t + ' filetype:bitmap', 'gsrlimit': 12,
                                    'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'iiurlwidth': 480})
        try: d = json.loads(get('https://commons.wikimedia.org/w/api.php?' + q))
        except Exception as e: print('Fehler', t, e); continue
        for p in (d.get('query', {}).get('pages', {}) or {}).values():
            ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
            lic = m.get('LicenseShortName', {}).get('value', '')
            if not FREI.match(lic.strip()) or ii['width'] < 1200: continue
            art = re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', '')).strip()
            erg[k].append(dict(titel=p['title'], lizenz=lic, lizenz_url=m.get('LicenseUrl', {}).get('value', ''), urheber=art,
                               breite=ii['width'], hoehe=ii['height'], seite=ii['descriptionurl'], original=ii['url'], thumb=ii['thumburl'], suche=t))
        time.sleep(1)
    seen = set(); erg[k] = [x for x in erg[k] if not (x['titel'] in seen or seen.add(x['titel']))][:16]
    for i, x in enumerate(erg[k]):
        try: open(f'{OUT}/{k}_{i:02d}.jpg', 'wb').write(get(x['thumb'])); x['datei'] = f'{k}_{i:02d}.jpg'
        except Exception as e: print('thumb', e)
        time.sleep(0.5)
    print(k, len(erg[k]))
json.dump(erg, open(f'{OUT}/kandidaten.json', 'w'), ensure_ascii=False, indent=1)
