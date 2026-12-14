import os, re, io, zipfile, time
exec(open('scripts/datenholen.py').read().split("gkd('schnee")[0])
gkd('temp_brecherspitz', 'https://www.gkd.bayern.de/de/meteo/lufttemperatur/bayern/brecherspitz-42711000', 2005, 2026)
gkd('temp_spitzingsee', 'https://www.gkd.bayern.de/de/meteo/lufttemperatur/bayern/spitzingsee-freiland-1-42712000', 2005, 2026)
H = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/air_temperature/'
st = hole(H + 'recent/TU_Stundenwerte_Beschreibung_Stationen.txt').decode('latin-1')
print('TU Wendelstein:', [z for z in st.splitlines() if 'Wendelstein' in z or 'Zugspitze' in z])
for sub in ('historical/', 'recent/'):
    idx = hole(H + sub).decode()
    for fn in re.findall(r'href="(stundenwerte_TU_05467_[^"]+\.zip)"', idx):
        b = hole(H + sub + fn)
        with zipfile.ZipFile(io.BytesIO(b)) as zf:
            for n in zf.namelist():
                if n.startswith('produkt_tu'):
                    open(f'{OUT}/tu_05467_{sub[:-1]}.txt', 'wb').write(zf.read(n))
        print('TU', sub, fn)
