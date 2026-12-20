"""DWD 04617: Metadaten der Tageswerte und Proben der 10-Minuten-/Stundenwerte sichern."""
import io, os, urllib.request, zipfile
UA = {'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)'}
B = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180) as r: return r.read()
os.makedirs('dwd/meta', exist_ok=True)
for pfad, name, tag in [('daily/more_precip/historical/', 'tageswerte_RR_04617_19510101_20251231_hist.zip', 'tag'),
                        ('hourly/precipitation/recent/', 'stundenwerte_RR_04617_akt.zip', 'std'),
                        ('10_minutes/precipitation/now/', '10minutenwerte_nieder_04617_now.zip', 'zehn')]:
    try:
        b = get(B + pfad + name); z = zipfile.ZipFile(io.BytesIO(b)); print(name, len(b), z.namelist())
        for n in z.namelist():
            t = z.read(n)
            if n.startswith('produkt'):
                s = t.decode('latin-1').strip().split('\n'); open(f'dwd/meta/{tag}_produkt_probe.txt', 'w').write('\n'.join(s[:3] + ['...'] + s[-10:]))
            elif n.endswith('.txt') or n.endswith('.html'):
                open(f'dwd/meta/{tag}_{n}', 'wb').write(t)
    except Exception as e: print('fehlgeschlagen', name, e)
