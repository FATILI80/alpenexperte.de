import io, re, urllib.request, zipfile, os
B = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'alpenexperte.de'}), timeout=120).read()
for p in ('10_minutes/air_temperature/now/', '10_minutes/solar/now/', '10_minutes/wind/now/'):
    idx = get(B + p).decode('latin-1'); f = re.findall(r'href="([^"]*_02738_[^"]*)"', idx); print(p, f)
    if f:
        z = zipfile.ZipFile(io.BytesIO(get(B + p + f[0])))
        for n in z.namelist():
            if n.startswith('produkt'): t = z.read(n).decode('latin-1').split('\n'); print(t[0]); print('\n'.join(t[-4:]))
os.makedirs('dwd/ae', exist_ok=True)
for sid in ('02319', '06295'):
    for teil in ('historical/', 'recent/'):
        idx = get(B + 'daily/more_precip/' + teil).decode('latin-1')
        for f in set(re.findall(r'href="([^"]*_%s_[^"]*\.zip)"' % sid, idx)):
            z = zipfile.ZipFile(io.BytesIO(get(B + 'daily/more_precip/' + teil + f)))
            for n in z.namelist():
                if n.startswith('produkt'): open('dwd/ae/daily_more_precip_%s_%s.txt' % (sid, teil.strip('/')), 'wb').write(z.read(n)); print('ok', sid, f)
                if n.startswith('Metadaten_Geographie'): print(z.read(n).decode('latin-1'))
