"""Holt Messreihen fuer die Auswertungen (einmalig, Branch auswertung)."""
import io, json, math, os, re, sys, time, zipfile, urllib.request
UA = {'User-Agent': 'alpenexperte.de Auswertung (Kontakt: siehe Impressum)'}
OUT = 'daten'; os.makedirs(OUT, exist_ok=True)

def hole(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return r.read()
        except Exception as e:
            print('  Fehler', url, e); time.sleep(5)
    return b''

RE = re.compile(r'(\d{2})\.(\d{2})\.(\d{4})(?!\s+\d{2}:\d{2})(?:(?!\d{2}\.\d{2}\.\d{4})[\s\S]){0,250}?<td[^>]*>\s*(-?\d+(?:,\d+)?)\s*<')
def tabelle(html):
    return [(f'{m[2]}-{m[1]}-{m[0]}', float(m[3].replace(',', '.'))) for m in RE.findall(html)]

def gkd(name, basis, start, ende):
    werte = {}
    for j in range(start, ende + 1):
        for b, e in ((f'01.01.{j}', f'30.06.{j}'), (f'01.07.{j}', f'31.12.{j}')):
            url = f'{basis}/jahreswerte/tabelle?beginn={b}&ende={e}'
            h = hole(url).decode('utf-8', 'replace')
            t = tabelle(h)
            if j == start and b.startswith('01.01'):
                open(f'{OUT}/{name}_probe.html', 'w').write(h)
            for d, w in t: werte[d] = w
            print(name, b, e, len(t)); time.sleep(1)
    with open(f'{OUT}/{name}.csv', 'w') as f:
        f.write('datum,wert\n')
        for d in sorted(werte): f.write(f'{d},{werte[d]}\n')
    print(name, 'gesamt', len(werte))

gkd('schnee_spitzingsee', 'https://www.gkd.bayern.de/de/meteo/schnee/bayern/spitzingsee-freiland-1-42712000', 2005, 2026)
gkd('wasser_schliersee', 'https://www.gkd.bayern.de/de/seen/wassertemperatur/inn/schliersee-18222008', 2004, 2026)

# DWD Tageswerte KL
D = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/kl/'
st = hole(D + 'historical/KL_Tageswerte_Beschreibung_Stationen.txt').decode('latin-1')
open(f'{OUT}/dwd_stationen.txt', 'w').write(st)
lat0, lon0 = 47.67, 11.86
kand = []
for z in st.splitlines()[2:]:
    p = z.split()
    if len(p) < 7 or not p[0].isdigit(): continue
    sid, von, bis, hoehe, la, lo = p[0], p[1], p[2], float(p[3]), float(p[4]), float(p[5])
    dist = math.hypot((la - lat0) * 111, (lo - lon0) * 75)
    if dist < 45 and bis >= '20260101' and von <= '20060101':
        kand.append((dist, sid, hoehe, ' '.join(p[6:-2] if len(p) > 8 else p[6:])))
kand.sort()
print('Kandidaten:'); [print(' ', k) for k in kand]
ids = {k[1] for k in kand} | {'05467'}
print('Wendelstein:', [z for z in st.splitlines() if 'Wendelstein' in z or z.startswith('05467')])
idx_h = hole(D + 'historical/').decode(); idx_r = hole(D + 'recent/').decode()
for sid in sorted(ids):
    for idx, sub in ((idx_h, 'historical/'), (idx_r, 'recent/')):
        for fn in re.findall(r'href="(tageswerte_KL_%s_[^"]+\.zip)"' % sid, idx):
            b = hole(D + sub + fn)
            if not b: continue
            with zipfile.ZipFile(io.BytesIO(b)) as zf:
                for n in zf.namelist():
                    if n.startswith('produkt_klima_tag'):
                        open(f'{OUT}/dwd_{sid}_{sub[:-1]}.txt', 'wb').write(zf.read(n))
            print('DWD', sid, sub, fn)
json.dump(kand, open(f'{OUT}/dwd_kandidaten.json', 'w'), ensure_ascii=False, indent=1)
