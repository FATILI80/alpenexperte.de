"""Rohdaten für A–E: DWD Kreuth, Wendelstein, Brünnsteinhaus, Firstalm; Discovery LWD/HD Tirol (Ackernalm)."""
import io, json, os, re, subprocess, urllib.request, zipfile
UA = {'User-Agent': 'alpenexperte.de'}
def get(u, t=120):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t) as r: return r.read()
B = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
os.makedirs('dwd/ae', exist_ok=True)
def zips(prod, sid):
    out = []
    for teil in ('historical/', 'recent/'):
        try:
            idx = get(B + prod + '/' + teil).decode('latin-1')
            for f in sorted(set(re.findall(r'href="([^"]*_%s_[^"]*\.zip)"' % sid, idx))):
                out.append((teil, f, get(B + prod + '/' + teil + f)))
        except Exception as ex: print('x', prod, teil, ex)
    return out
JOBS = [('monthly/kl', '05467'), ('monthly/kl', '02738'), ('daily/kl', '05467'), ('daily/more_precip', '02738'), ('daily/more_precip', '00745'),
        ('daily/more_precip', '04617'), ('daily/kl', '02738'), ('daily/more_precip', '05467'), ('monthly/more_precip', '04617'), ('monthly/more_precip', '00745'), ('monthly/more_precip', '02738')]
for prod, sid in JOBS:
    for teil, f, b in zips(prod, sid):
        z = zipfile.ZipFile(io.BytesIO(b)); tag = prod.replace('/', '_') + '_' + sid + '_' + teil.strip('/')
        for n in z.namelist():
            if n.startswith('produkt_'): open('dwd/ae/' + tag + '.txt', 'wb').write(z.read(n))
            elif n.startswith('Metadaten_Geographie') or n.startswith('Metadaten_Geraete'):
                open('dwd/ae/' + tag + '__' + n, 'wb').write(z.read(n))
        print('ok', tag, f, len(b))
# Discovery Tirol
for u in ['https://wiski.tirol.gv.at/lawine/produkte/ogd.geojson']:
    try:
        g = json.loads(get(u)); n = [f for f in g['features'] if 'cker' in json.dumps(f['properties'])]
        print('OGD', len(g['features']), json.dumps(n, ensure_ascii=False)[:1500]); json.dump(g, open('stationen/tirol_ogd.geojson', 'w'))
    except Exception as ex: print('x ogd', ex)
try:
    subprocess.run(['git', 'clone', '-q', '--depth', '1', 'https://git.uibk.ac.at/rslab/lwdmeteo', '/tmp/lwdm'], check=True, timeout=120)
    out = subprocess.run('grep -rnE "https?://" /tmp/lwdm --include=*.py | head -40', shell=True, capture_output=True, text=True).stdout
    print('LWDMETEO\n' + out)
except Exception as ex: print('x clone', ex)
