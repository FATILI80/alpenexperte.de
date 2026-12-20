"""Was misst die DWD-Station 04617 Obere Firstalm? Tageswerte (Niederschlag, Schneehöhe) aus dem Climate Data Center."""
import io, os, re, urllib.request, zipfile, json
UA = {'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)'}
B = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120) as r: return r.read()
os.makedirs('dwd', exist_ok=True); bericht = {}
for pfad in ['daily/more_precip/recent/', 'daily/more_precip/historical/', 'daily/kl/recent/', 'daily/water_equiv/recent/', 'daily/water_equiv/historical/', 'hourly/precipitation/recent/', '10_minutes/precipitation/now/']:
    try:
        idx = get(B + pfad).decode('latin-1'); namen = sorted(set(re.findall(r'href="([^"]*04617[^"]*)"', idx)))
        bericht[pfad] = namen; print(pfad, namen)
    except Exception as e: print('fehlgeschlagen', pfad, e); bericht[pfad] = 'fehler'
def lies(pfad, name, ziel):
    z = zipfile.ZipFile(io.BytesIO(get(B + pfad + name)))
    for n in z.namelist():
        if n.startswith('produkt'):
            t = z.read(n).decode('latin-1'); open('dwd/' + ziel, 'w').write(t); return t
for pfad, ziel in [('daily/more_precip/recent/', 'rr_recent.txt'), ('daily/more_precip/historical/', 'rr_hist.txt'), ('daily/water_equiv/recent/', 'we_recent.txt'), ('daily/water_equiv/historical/', 'we_hist.txt')]:
    n = [x for x in (bericht.get(pfad) or []) if isinstance(bericht.get(pfad), list) and x.endswith('.zip')]
    if n:
        t = lies(pfad, n[-1], ziel); z = t.strip().split('\n')
        print('==', ziel, len(z) - 1, 'Tage'); print(z[0]); print('\n'.join(z[1:4])); print('...'); print('\n'.join(z[-5:]))
json.dump(bericht, open('dwd/verzeichnis.json', 'w'), indent=1)
